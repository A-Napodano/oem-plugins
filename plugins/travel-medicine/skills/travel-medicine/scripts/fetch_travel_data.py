#!/usr/bin/env python3
"""Pull current public travel health data for one or more destinations.

Sources (all public, no key needed):
  cdc       CDC Travelers' Health destination page (vaccines and medicines,
            malaria, yellow fever, other diseases, travel notices on the page)
            https://wwwnc.cdc.gov/travel/destinations/traveler/none/<slug>
  notices   CDC Travel Health Notices RSS feed
            https://wwwnc.cdc.gov/travel/rss/notices.xml
  advisory  U.S. Department of State travel advisory (level and summary)
            https://travel.state.gov/_res/rss/TAsTWs.xml (JSON API as fallback)
  all       cdc + advisory for each country, plus notices filtered to them

Standard library only. Output is JSON (default) or a short Markdown digest
(--format md). Every record carries its source URL and the time it was pulled.

CDC's robots.txt asks for 20 seconds between requests, so `all` with several
countries waits between CDC pages. If a page cannot be reached, the script says
so and returns nothing for that source: never fill a gap from memory.

Offline or blocked network: save the CDC page from a browser and parse it with
  fetch_travel_data.py cdc peru --html-file peru.html

Examples:
  fetch_travel_data.py cdc peru
  fetch_travel_data.py advisory "South Korea"
  fetch_travel_data.py notices --country Peru --country Bolivia
  fetch_travel_data.py all Peru Bolivia --format md --out trip-data.json
"""
import argparse
import html
import json
import os
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from html.parser import HTMLParser

UA = "travel-medicine-skill/0.1 (+https://github.com/A-Napodano/oem-plugins)"
CDC_BASE = "https://wwwnc.cdc.gov"
CDC_DEST = CDC_BASE + "/travel/destinations/traveler/none/{slug}"
CDC_LIST = CDC_BASE + "/travel/destinations/list"
CDC_RSS = CDC_BASE + "/travel/rss/notices.xml"
STATE_RSS = "https://travel.state.gov/_res/rss/TAsTWs.xml"
STATE_API = "https://cadataapi.state.gov/api/TravelAdvisories"
CDC_DELAY_S = 20  # wwwnc.cdc.gov robots.txt Crawl-delay

# CDC slugs come from a snapshot of the CDC destinations list (assets/).
DEST_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets",
                         "cdc-destinations.json")
# Common names that the CDC list spells differently.
SLUG_ALIASES = {
    "usa": "united-states", "us": "united-states", "uk": "united-kingdom",
    "england": "united-kingdom", "scotland": "united-kingdom", "wales": "united-kingdom",
    "northern ireland": "united-kingdom", "great britain": "united-kingdom",
    "korea": "south-korea", "republic of korea": "south-korea", "rok": "south-korea",
    "drc": "democratic-republic-of-congo", "congo kinshasa": "democratic-republic-of-congo",
    "congo brazzaville": "congo", "ivory coast": "ivory-coast", "myanmar": "burma",
    "turkiye": "turkey", "uae": "united-arab-emirates", "east timor": "east-timor",
    "swaziland": "eswatini", "holland": "netherlands", "west bank": "israel", "gaza": "israel",
    "micronesia": "micronesia", "us virgin islands": "usvirgin-islands",
    "macao": "macau-sar", "hong kong": "hong-kong-sar", "okinawa": "japan",
}

# State Department advisory titles use these names (keys and values are fold()ed).
STATE_ALIASES = {
    "korea": "south korea", "republic of korea": "south korea", "rok": "south korea",
    "uk": "united kingdom", "england": "united kingdom", "great britain": "united kingdom",
    "myanmar": "burma", "burma myanmar": "burma", "turkiye": "turkey",
    "ivory coast": "cote divoire", "kyrgyzstan": "kyrgyz republic",
    "east timor": "timor leste", "drc": "democratic republic of the congo",
    "congo kinshasa": "democratic republic of the congo",
    "congo brazzaville": "republic of the congo", "congo": "republic of the congo",
    "uae": "united arab emirates", "czech republic": "czechia", "swaziland": "eswatini",
    "macao": "macau", "holland": "netherlands", "okinawa": "japan",
    "israel the west bank and gaza": "israel", "gaza": "israel", "west bank": "the west bank",
}

class FetchError(Exception):
    pass


def stamp():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def fold(s):
    """Lower-case, strip accents and punctuation, for matching names."""
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return " ".join(re.sub(r"[^a-z0-9 ]+", " ", s.lower().replace("'", "")).split())


def _name_keys(name):
    """'Bahamas, The' -> {'bahamas the', 'the bahamas', 'bahamas'}; drops '(U.K.)'."""
    keys = {fold(name)}
    base = re.sub(r"\s*\([^)]*\)", "", name)
    paren = re.findall(r"\(([^)]*)\)", name)
    keys.add(fold(base))
    if "," in base:
        a, b = [x.strip() for x in base.split(",", 1)]
        keys.update({fold(f"{b} {a}"), fold(a)})
    for p in paren:  # 'Burma (Myanmar)' also answers to 'Myanmar'
        if p.strip().lower() not in ("u.k.", "u.s.", "france", "spain", "denmark", "china",
                                     "australia", "new zealand", "portugal", "chile"):
            keys.add(fold(p))
    return keys


def cdc_slug(country):
    """Map a place name to its CDC destination slug, or raise with suggestions."""
    key = fold(country)
    if key in SLUG_ALIASES:
        return SLUG_ALIASES[key]
    try:
        with open(DEST_FILE, encoding="utf-8") as f:
            dests = json.load(f)["destinations"]
    except (OSError, ValueError, KeyError):
        dests = {}
    for name, slug in dests.items():
        if key in _name_keys(name) or key == slug.replace("-", " "):
            return slug
    close = [n for n in dests if key and (key.split()[0] in fold(n))][:5]
    guess = re.sub(r"[^a-z0-9]+", "-", key).strip("-")
    if dests:
        raise FetchError(f"'{country}' is not on the CDC destinations list"
                         + (f" (close: {', '.join(close)})" if close else "")
                         + f". Check {CDC_LIST} and pass --slug. Regions and cities map to "
                           "their country page.")
    return guess


def get(url, accept="text/html"):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            final = r.geturl()
            return r.read().decode("utf-8", "replace"), final
    except urllib.error.HTTPError as e:
        raise FetchError(f"the server answered HTTP {e.code} for {url}")
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        raise FetchError(f"could not reach {url} ({e}). Nothing was retrieved; "
                         "do not fill this in from memory")


# ---------------------------------------------------------------- tiny DOM ---

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
        "meta", "param", "source", "track", "wbr"}
BLOCK = {"p", "li", "div", "br", "tr", "h1", "h2", "h3", "h4", "h5", "h6",
         "ul", "ol", "table", "section", "td", "th"}


class Node:
    __slots__ = ("tag", "attrs", "children", "parent")

    def __init__(self, tag, attrs, parent):
        self.tag, self.attrs, self.children, self.parent = tag, dict(attrs), [], parent

    def cls(self):
        return (self.attrs.get("class") or "").split()

    def iter(self):
        yield self
        for c in self.children:
            if isinstance(c, Node):
                yield from c.iter()

    def find_all(self, tag=None, cls=None, id=None):
        for n in self.iter():
            if tag and n.tag != tag:
                continue
            if cls and cls not in n.cls():
                continue
            if id and n.attrs.get("id") != id:
                continue
            yield n

    def find(self, **kw):
        return next(self.find_all(**kw), None)

    def text(self):
        """Readable text: block elements become line breaks, li gets a bullet."""
        out = []

        def walk(n):
            if isinstance(n, str):
                out.append(n)
                return
            if n.tag in ("script", "style", "noscript"):
                return
            if n.tag in BLOCK:
                out.append("\n")
            if n.tag == "li":
                out.append("- ")
            for c in n.children:
                walk(c)
            if n.tag in BLOCK:
                out.append("\n")
        walk(self)
        lines = [re.sub(r"[ \t\r\f\v\u00a0]+", " ", ln).strip() for ln in "".join(out).split("\n")]
        txt, prev_blank = [], True
        for ln in lines:
            if not ln:
                if not prev_blank:
                    txt.append("")
                prev_blank = True
                continue
            if ln == "-":
                continue
            txt.append(ln)
            prev_blank = False
        return "\n".join(txt).strip()

    def links(self):
        res = []
        for a in self.find_all(tag="a"):
            href = a.attrs.get("href") or ""
            label = a.text().replace("\n", " ").strip()
            if href and label and not href.startswith(("#", "javascript")):
                if href.startswith("/"):
                    href = CDC_BASE + href
                res.append({"label": label, "url": href.split("?")[0]})
        return res


class TreeBuilder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("root", {}, None)
        self.cur = self.root

    def handle_starttag(self, tag, attrs):
        n = Node(tag, attrs, self.cur)
        self.cur.children.append(n)
        if tag not in VOID:
            self.cur = n

    def handle_startendtag(self, tag, attrs):
        self.cur.children.append(Node(tag, attrs, self.cur))

    def handle_endtag(self, tag):
        n = self.cur
        while n is not None and n.tag != tag:
            n = n.parent
        if n is not None and n.parent is not None:
            self.cur = n.parent

    def handle_data(self, data):
        self.cur.children.append(data)


def parse_html(s):
    tb = TreeBuilder()
    tb.feed(s)
    tb.close()
    return tb.root


# ------------------------------------------------------------- CDC parsing ---

NOTICE_RE = re.compile(r"/travel/notices/(level\d)/([a-z0-9\-]+)")
DATE_RE = re.compile(r"(January|February|March|April|May|June|July|August|September|"
                     r"October|November|December) \d{1,2}, \d{4}")
LEVEL_NAMES = {"level1": "Level 1 - Practice Usual Precautions",
               "level2": "Level 2 - Practice Enhanced Precautions",
               "level3": "Level 3 - Reconsider Nonessential Travel",
               "level4": "Level 4 - Avoid Nonessential Travel"}


def parse_cdc_destination(page, url):
    root = parse_html(page)
    title = root.find(tag="title")
    name = title.text().split(" - ")[0].strip() if title else ""
    out = {"source": "CDC Travelers' Health destination page", "url": url,
           "retrieved": stamp(), "destination": name, "alert_banner": "",
           "travel_notices": [], "vaccines_and_medicines": [], "malaria": None,
           "yellow_fever": None, "other_diseases": [],
           "packing_list_url": None, "warnings": []}

    # Notices: links to /travel/notices/levelN/... anywhere in the main content.
    seen = set()
    for a in root.find_all(tag="a"):
        m = NOTICE_RE.search(a.attrs.get("href") or "")
        if not m or m.group(0) in seen:
            continue
        seen.add(m.group(0))
        label = a.text().replace("\n", " ").strip()
        # Walk up to a container that holds the date and summary.
        box, date, summary = a.parent, "", ""
        for _ in range(4):
            if box is None:
                break
            t = box.text()
            if DATE_RE.search(t) and len(t) > len(label) + 20:
                date = DATE_RE.search(t).group(0)
                summary = t.split(date, 1)[-1].strip().split("\n")[0]
                break
            box = box.parent
        out["travel_notices"].append({
            "level": LEVEL_NAMES.get(m.group(1), m.group(1)), "title": label,
            "date": date, "summary": summary, "url": CDC_BASE + m.group(0)})

    # Alert banner: content between the destination's <h3> and "On This Page".
    for h in root.find_all(tag="h3"):
        if h.text() != name or h.parent is None:
            continue
        sibs = [c for c in h.parent.children if isinstance(c, Node)]
        parts = []
        for sib in sibs[sibs.index(h) + 1:]:
            t = sib.text()
            if "On This Page" in t or sib.tag in ("h2", "h3") or sib.find(tag="table"):
                break
            if t:
                parts.append(t)
        out["alert_banner"] = "\n".join(parts)[:2000]
        break

    vm = root.find(tag="table", id="dest-vm-a")
    if vm is None:
        out["warnings"].append("Vaccines and Medicines table (id dest-vm-a) not found: "
                               "the page layout may have changed. Read the page directly.")
    else:
        for tr in vm.find_all(tag="tr"):
            tds = [c for c in tr.children if isinstance(c, Node) and c.tag == "td"]
            if len(tds) < 2:
                continue
            disease = tds[0].text()
            rec = tds[1].text()
            guide = tds[2].links() if len(tds) > 2 else []
            row = {"disease": disease, "recommendation": rec, "clinical_guidance": guide,
                   "links": tds[1].links()}
            out["vaccines_and_medicines"].append(row)
            if disease.lower().startswith("malaria"):
                out["malaria"] = parse_malaria(rec)
            if disease.lower().startswith("yellow fever"):
                out["yellow_fever"] = rec

    od = root.find(tag="table", id="dest-od-a")
    if od is None:
        out["warnings"].append("Non-vaccine-preventable diseases table (id dest-od-a) not found.")
    else:
        group = ""
        for tr in od.find_all(tag="tr"):
            cells = [c for c in tr.children if isinstance(c, Node) and c.tag in ("td", "th")]
            if not cells or (tr.parent is not None and tr.parent.tag == "thead"):
                continue
            if len(cells) == 1:
                group = cells[0].text()
                continue
            if all(c.tag == "th" for c in cells):
                continue
            out["other_diseases"].append({
                "group": group, "disease": cells[0].text(),
                "how_it_spreads": cells[1].text() if len(cells) > 1 else "",
                "advice": cells[2].text() if len(cells) > 2 else "",
                "clinical_guidance": cells[3].links() if len(cells) > 3 else []})

    for a in root.find_all(tag="a"):
        href = (a.attrs.get("href") or "").split("?")[0]
        if "/packing-list" in href:
            out["packing_list_url"] = CDC_BASE + href if href.startswith("/") else href
            break
    if not out["vaccines_and_medicines"]:
        out["warnings"].append("No vaccine rows parsed. Check the URL and slug.")
    return out


def parse_malaria(text):
    """Split CDC's malaria cell into its labelled parts (best effort)."""
    labels = ["Transmission areas", "Drug resistance", "Species",
              "Recommended chemoprophylaxis"]
    res = {"full_text": text}
    idx = sorted((text.find(l), l) for l in labels if text.find(l) >= 0)
    for i, (pos, lab) in enumerate(idx):
        end = idx[i + 1][0] if i + 1 < len(idx) else len(text)
        chunk = text[pos + len(lab):end].strip()
        chunk = re.sub(r"^\d\s*", "", chunk)  # footnote markers like "Drug resistance1"
        key = lab.lower().replace(" ", "_")
        chunk = re.split(r"\n(?:Updated|See footnotes)", chunk)[0].strip()
        items = [re.sub(r"^- ", "", ln).strip() for ln in chunk.split("\n") if ln.strip()]
        # Drop CDC footnote markers glued to words ("tafenoquine2", "only)4").
        res[key] = [re.sub(r"(?<=[a-z\)])\d\b", "", i) for i in items]
    m = re.search(r"Updated ([A-Z][a-z]+ \d{1,2}, \d{4})", text)
    res["cdc_updated"] = m.group(1) if m else ""
    res["note"] = ("Footnote markers were removed; read CDC's footnotes (linked on the page) "
                   "for drug-specific cautions such as tafenoquine and G6PD testing.")
    return res


def fetch_cdc(country, html_file=None, slug=None):
    slug = slug or cdc_slug(country)
    url = CDC_DEST.format(slug=slug)
    if html_file:
        with open(html_file, encoding="utf-8", errors="replace") as f:
            page = f.read()
        final = url
    else:
        page, final = get(url)
        if "/destinations/traveler/" not in final:
            raise FetchError(f"CDC redirected {url} to {final}: the slug '{slug}' is probably "
                             f"wrong. Find the right one on {CDC_LIST} and pass --slug")
    res = parse_cdc_destination(page, final)
    if html_file:
        res["retrieved"] += f" (parsed from saved file {html_file})"
    return res


# ---------------------------------------------------------- CDC notices RSS ---

def fetch_notices(countries=None):
    xml_text, _ = get(CDC_RSS, accept="application/rss+xml, application/xml, text/xml")
    try:
        root = ET.fromstring(xml_text.encode("utf-8"))
    except ET.ParseError as e:
        raise FetchError(f"CDC notices feed did not parse as XML ({e})")
    items = []
    for it in root.iter("item"):
        g = lambda t: (it.findtext(t) or "").strip()
        items.append({"title": g("title"), "url": g("link"), "date": g("pubDate"),
                      "summary": re.split(r"\s*Country List\s*:", html.unescape(
                          re.sub(r"<[^>]+>", "", g("description"))))[0].strip()})
    if countries:
        keys = [fold(c) for c in countries]
        def hit(i):
            t = fold(i["title"] + " " + i["summary"])
            return "global" in fold(i["title"]) or any(k and k in t for k in keys)
        items = [i for i in items if hit(i)]
    return {"source": "CDC Travel Health Notices RSS", "url": CDC_RSS,
            "retrieved": stamp(), "filter": countries or [], "notices": items,
            "note": "Global notices are always kept. Regional notices (for example "
                    "'in Africa' or 'in the Americas') may apply but are matched only "
                    "if the country is named; scan the full list on "
                    "https://wwwnc.cdc.gov/travel/notices."}


# --------------------------------------------------------- State advisory ---

def _state_key(name):
    k = fold(name)
    k = STATE_ALIASES.get(k, k)
    return k[4:] if k.startswith("the ") and k != "the west bank" else k


def _load_advisories(_cache={}):
    """RSS first (a static file); the JSON API is a fallback. Both list ~220 places."""
    if "data" in _cache:
        return _cache["data"]
    errors = []
    try:
        txt, _ = get(STATE_RSS, accept="application/rss+xml, application/xml, text/xml")
        root = ET.fromstring(txt.encode("utf-8"))
        data = []
        for it in root.iter("item"):
            g = lambda t: (it.findtext(t) or "").strip()
            data.append({"Title": g("title"), "Link": g("link"), "Updated": g("pubDate"),
                         "Summary": g("description")})
        if data:
            _cache["data"] = (data, STATE_RSS)
            return _cache["data"]
        errors.append("RSS had no items")
    except (FetchError, ET.ParseError) as e:
        errors.append(f"RSS: {e}")
    try:
        txt, _ = get(STATE_API, accept="application/json")
        _cache["data"] = (json.loads(txt), STATE_API)
        return _cache["data"]
    except FetchError as e:
        errors.append(f"API: {e}")
    except ValueError:
        errors.append("API: did not return JSON (the site may be showing a bot check; "
                      "open travel.state.gov in a browser instead)")
    raise FetchError("State Department advisories not retrieved. " + " | ".join(errors))


def fetch_advisory(country):
    data, src = _load_advisories()
    key = _state_key(country)
    best = None
    for rec in data:
        name = _state_key(rec.get("Title", "").split(" - ")[0])
        if name == key:
            best = rec
            break
        if best is None and key and (key in name.split(" ") or name.startswith(key + " ")):
            best = rec
    if best is None:
        return {"source": "U.S. Department of State Travel Advisory", "url": src,
                "retrieved": stamp(), "country": country, "found": False,
                "note": "No advisory title matched this name. Check "
                        "https://travel.state.gov/content/travel/en/traveladvisories/traveladvisories.html"}
    title = best.get("Title", "")
    m = re.search(r"Level (\d)", title)
    summary = html.unescape(re.sub(r"<[^>]+>", " ", html.unescape(best.get("Summary", ""))))
    summary = re.sub(r"[ \t]+", " ", re.sub(r"\n\s*\n+", "\n", summary)).strip()
    summary = re.sub(r" +([,.;:])", r"\1", summary)
    return {"source": "U.S. Department of State Travel Advisory", "url": best.get("Link"),
            "feed": src, "retrieved": stamp(), "country": country, "found": True,
            "title": title, "level": int(m.group(1)) if m else None,
            "updated": best.get("Updated"), "summary": summary[:4000]}


# ----------------------------------------------------------------- output ---

def to_md(bundle):
    L = []
    for c in bundle.get("destinations", []):
        cdc, adv = c.get("cdc"), c.get("advisory")
        L.append(f"## {c['country']}")
        if adv and adv.get("found"):
            L.append(f"**State Dept:** {adv['title']} (updated {adv.get('updated','')}) <{adv['url']}>")
        elif adv and adv.get("error"):
            L.append(f"**State Dept:** not retrieved: {adv['error']}")
        if cdc and not cdc.get("error"):
            L.append(f"**CDC page:** <{cdc['url']}> pulled {cdc['retrieved']}")
            if cdc["alert_banner"]:
                L.append(f"> {cdc['alert_banner'].splitlines()[0]}")
            for n in cdc["travel_notices"]:
                L.append(f"- Notice: {n['title']} ({n['level']}, {n['date']})")
            L.append("\n**Vaccines and medicines**")
            for v in cdc["vaccines_and_medicines"]:
                first = v["recommendation"].split("\n")[0]
                L.append(f"- **{v['disease']}**: {first}")
            if cdc["malaria"]:
                m = cdc["malaria"]
                L.append("\n**Malaria**")
                for k in ("transmission_areas", "drug_resistance", "species",
                          "recommended_chemoprophylaxis"):
                    if m.get(k):
                        L.append(f"- {k.replace('_',' ').capitalize()}: " + "; ".join(m[k]))
            if cdc.get("packing_list_url"):
                L.append(f"\n**Packing list:** <{cdc['packing_list_url']}>")
            if cdc["other_diseases"]:
                L.append("\n**Other diseases (no vaccine)**: " +
                         ", ".join(d["disease"] for d in cdc["other_diseases"]))
            for w in cdc["warnings"]:
                L.append(f"- WARNING: {w}")
        elif cdc:
            L.append(f"**CDC page:** not retrieved: {cdc['error']}")
        L.append("")
    nt = bundle.get("notices")
    if nt and not nt.get("error"):
        L.append("## CDC travel health notices that name these places (plus global)")
        for n in nt["notices"]:
            L.append(f"- {n['title']} ({n['date']}) <{n['url']}>")
    elif nt:
        L.append(f"## CDC notices: not retrieved: {nt['error']}")
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("cdc", help="CDC destination page")
    p.add_argument("country")
    p.add_argument("--slug", help="CDC URL slug if the default guess is wrong")
    p.add_argument("--html-file", help="parse a saved copy of the page instead of fetching")
    p = sub.add_parser("notices", help="CDC travel health notices feed")
    p.add_argument("--country", action="append", help="keep notices naming this place (repeatable)")
    p = sub.add_parser("advisory", help="State Department travel advisory")
    p.add_argument("country")
    p = sub.add_parser("all", help="cdc + advisory per country, plus filtered notices")
    p.add_argument("countries", nargs="+")
    for sp in sub.choices.values():
        sp.add_argument("--format", choices=["json", "md"], default="json")
        sp.add_argument("--out", help="write here instead of stdout")
    a = ap.parse_args(argv)

    def safe(fn, *args, **kw):
        try:
            return fn(*args, **kw)
        except FetchError as e:
            return {"error": str(e)}

    if a.cmd == "cdc":
        res = safe(fetch_cdc, a.country, a.html_file, a.slug)
        bundle = {"destinations": [{"country": a.country, "cdc": res}]}
    elif a.cmd == "notices":
        res = safe(fetch_notices, a.country)
        bundle = {"notices": res}
    elif a.cmd == "advisory":
        res = safe(fetch_advisory, a.country)
        bundle = {"destinations": [{"country": a.country, "advisory": res}]}
    else:
        dests = []
        for i, c in enumerate(a.countries):
            if i:
                print(f"waiting {CDC_DELAY_S}s between CDC pages (CDC robots.txt)...", file=sys.stderr)
                time.sleep(CDC_DELAY_S)
            dests.append({"country": c, "cdc": safe(fetch_cdc, c),
                          "advisory": safe(fetch_advisory, c)})
        res = bundle = {"generated": stamp(), "destinations": dests,
                        "notices": safe(fetch_notices, a.countries)}
    if a.format == "md":
        text = to_md(bundle)
    else:
        text = json.dumps(res if a.cmd != "all" else bundle, indent=2, ensure_ascii=False)
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"wrote {a.out}", file=sys.stderr)
    else:
        print(text)
    errs = [d for d in bundle.get("destinations", []) for k in ("cdc", "advisory")
            if isinstance(d.get(k), dict) and d[k].get("error")]
    if isinstance(bundle.get("notices"), dict) and bundle["notices"].get("error"):
        errs.append(bundle["notices"])
    return 2 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
