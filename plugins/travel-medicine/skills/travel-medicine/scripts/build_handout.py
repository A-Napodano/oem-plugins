#!/usr/bin/env python3
"""Draft and render the interactive patient travel handout.

Two steps, so a clinician (or Claude) can review the words in between:

  draft   trip profile + fetched data  ->  handout JSON (plain-language sections)
  render  handout JSON                 ->  one self-contained HTML file

  build_handout.py draft --trip trip.json --data trip-data.json --out handout.json
  build_handout.py render handout.json --out travel-plan.html

The trip profile format is in assets/trip-profile-example.json. The data file
comes from `fetch_travel_data.py all ... --out trip-data.json`. The handout
format (sections made of p, list, callout, checklist, table, vaccines,
malaria_calc and sources blocks) is described in references/handout-format.md.

Standard library only. The draft never invents a recommendation: vaccine and
malaria content comes from the fetched CDC data, and everything else is
general prevention advice that the clinician can edit or switch off.
"""
import argparse
import json
import os
import re
import sys
from datetime import date, datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, "..", "assets", "handout-template.html")
PLACEHOLDER = '/*HANDOUT_DATA*/{"title":"Travel Health Plan","sections":[]}'

STATE_LEVELS = {1: "Level 1: Exercise normal precautions", 2: "Level 2: Exercise increased caution",
                3: "Level 3: Reconsider travel", 4: "Level 4: Do not travel"}


def first_sentence(text, limit=260):
    t = " ".join(ln.lstrip("- ").strip() for ln in (text or "").split("\n") if ln.strip())
    m = re.match(r"(.+?[.!?])(\s|$)", t)
    s = m.group(1) if m else t
    return s if len(s) <= limit else s[:limit].rsplit(" ", 1)[0] + "…"


def bullets(text):
    return [ln[2:].strip() for ln in (text or "").split("\n") if ln.startswith("- ")]


def fmt_date(iso):
    try:
        d = datetime.strptime(iso, "%Y-%m-%d")
        return f"{d:%b} {d.day}, {d:%Y}"
    except (ValueError, TypeError):
        return iso or ""


def has(trip, flag):
    return bool((trip.get("traveler") or {}).get(flag))


def acts(trip):
    return {a.lower() for a in trip.get("activities", [])}


# ------------------------------------------------------------------ draft ---

def vaccine_rows(dests):
    """Merge CDC vaccine rows across destinations, keyed by disease."""
    rows, order = {}, []
    for d in dests:
        cdc = d.get("cdc") or {}
        for v in cdc.get("vaccines_and_medicines", []):
            name = v["disease"].strip()
            if name.lower().startswith("malaria"):
                continue
            rec = v["recommendation"]
            if name not in rows:
                rows[name] = {"name": name, "why": [], "status": None, "countries": []}
                order.append(name)
            r = rows[name]
            r["countries"].append(d["country"])
            low = rec.lower()
            yf_status_text = ""
            if name.lower().startswith("routine"):
                why = "Make sure all your routine shots (MMR, tetanus/Tdap, chickenpox, polio, flu, and others) are up to date before every trip."
            elif name.lower().startswith("yellow fever"):
                b = [re.sub(r"(?<=[.)])[a-z0-9]$", "", x).rstrip(".") for x in bullets(rec)]
                entry = [x for x in b if "required" in x.lower()]
                recs = [x for x in b if x not in entry]
                why = (recs[0] if recs else first_sentence(rec)).replace(" except as follows", "") + "."
                yf_status_text = why
                if len(recs) > 1:
                    why += " " + "; ".join(recs[1:3]) + "."
                if entry:
                    why += " **Entry rules:** " + "; ".join(entry[:2]) + "."
            else:
                # Prefer the sentence that actually says something about the vaccine.
                sents = re.split(r"(?<=[.!?])\s+", " ".join(
                    ln.lstrip("- ").strip() for ln in rec.split("\n") if ln.strip()))
                pick = next((x for x in sents if re.search(r"vaccin|recommend", x, re.I)), sents[0] if sents else "")
                why = first_sentence(pick)
                if name.lower().startswith("rabies"):
                    why = first_sentence(rec) + " Whether you need shots before the trip depends on your activities and how quickly you could reach care after a bite."
            if why and why not in r["why"]:
                r["why"].append(why)
            # Status comes from the sentence shown (for yellow fever, CDC's first bullet),
            # so an exception clause does not flip the whole row.
            low = (yf_status_text if name.lower().startswith("yellow fever") else why).lower()
            if re.search(r"generally not recommended|is not recommended", low):
                st = "notneeded"
            elif re.search(r"recommended for (all|most|unvaccinated)", low):
                st = "recommended"
            else:
                st = "consider"
            if name.lower().startswith(("routine", "measles")):
                st = "recommended"
            rank = {"recommended": 3, "consider": 2, "notneeded": 1, None: 0}
            r["status"] = st if rank[st] > rank[r["status"]] else r["status"]
    out = []
    for n in order:
        r = rows[n]
        why = " ".join(r["why"]) if len(set(r["countries"])) == 1 else \
            " ".join(f"**{c}:** {w}" for c, w in zip(r["countries"], r["why"])) if len(r["why"]) > 1 else r["why"][0]
        out.append({"name": r["name"], "why": why, "status": r["status"], "note": ""})
    return out


def malaria_block(dests):
    blocks, any_prophylaxis = [], False
    for d in dests:
        m = (d.get("cdc") or {}).get("malaria")
        if not m:
            continue
        chemo = m.get("recommended_chemoprophylaxis") or []
        areas = m.get("transmission_areas") or []
        if any("no chemoprophylaxis" not in c.lower() for c in chemo):
            any_prophylaxis = True
        if areas:
            blocks.append({"type": "p", "text": f"**{d['country']}:** malaria is found in these areas:"})
            blocks.append({"type": "list", "items": areas})
    return any_prophylaxis, blocks


def draft(trip, data):
    dests = data.get("destinations", [])
    t = trip.get("traveler") or {}
    A = acts(trip)
    countries = [d["country"] for d in dests] or [x["country"] for x in trip.get("destinations", [])]
    tdests = {x["country"]: x for x in trip.get("destinations", [])}
    starts = [x.get("arrive") for x in trip.get("destinations", []) if x.get("arrive")]
    ends = [x.get("leave") for x in trip.get("destinations", []) if x.get("leave")]
    dates = f"{fmt_date(min(starts))} to {fmt_date(max(ends))}" if starts and ends else trip.get("dates", "")
    clinic = trip.get("clinic") or {}
    other = {od["disease"].split(" (")[0].lower(): od for d in dests
             for od in ((d.get("cdc") or {}).get("other_diseases") or [])}
    vrows = vaccine_rows(dests)
    vnames = {v["name"].lower() for v in vrows}

    facts = [{"label": "Destinations", "value": ", ".join(countries)},
             {"label": "Travel dates", "value": dates or "—"},
             {"label": "Purpose", "value": trip.get("purpose", "—")}]
    for d in dests:
        adv = d.get("advisory") or {}
        if adv.get("found"):
            facts.append({"label": f"State Dept: {d['country']}",
                          "value": STATE_LEVELS.get(adv.get("level"), adv.get("title", ""))})

    S = []

    # Alerts ------------------------------------------------------------------
    alert_blocks, seen = [], set()
    for d in dests:
        cdc, adv = d.get("cdc") or {}, d.get("advisory") or {}
        if cdc.get("alert_banner"):
            alert_blocks.append({"type": "callout", "tone": "warn", "title": f"CDC alert for {d['country']}",
                                 "text": first_sentence(cdc["alert_banner"], 400)})
        for n in cdc.get("travel_notices", []):
            if n["url"] in seen:
                continue
            seen.add(n["url"])
            alert_blocks.append({"type": "p", "text": f"**[{n['title']}]({n['url']})** ({n['level']}). {n['summary']}"})
        if adv.get("found"):
            tone = "danger" if (adv.get("level") or 0) >= 3 else "warn" if adv.get("level") == 2 else ""
            alert_blocks.append({"type": "callout", "tone": tone,
                                 "title": f"U.S. State Department: {d['country']}, {STATE_LEVELS.get(adv.get('level'), '')}",
                                 "text": first_sentence(adv.get("summary", ""), 350) +
                                 f" [Read the full advisory]({adv['url']})."})
    alert_blocks.append({"type": "p", "text": "Enroll your trip in the [Smart Traveler Enrollment Program (STEP)](https://step.state.gov/) so the U.S. embassy can reach you in an emergency."})
    S.append({"id": "alerts", "title": "Current health and safety alerts", "icon": "!", "blocks": alert_blocks})

    # Vaccines ----------------------------------------------------------------
    S.append({"id": "vaccines", "title": "Vaccines for this trip", "icon": "💉", "blocks": [
        {"type": "p", "text": "Your clinician reviewed your vaccine record and marked a plan for each one. Some vaccines need more than one dose or take about 2 weeks to work, so finish the plan before you leave if you can."},
        {"type": "vaccines", "rows": vrows},
        {"type": "p", "text": "Bring your vaccine record with you. If you got a yellow fever vaccine, carry the signed yellow card (International Certificate of Vaccination) with your passport."
         if "yellow fever" in vnames else "Bring a copy of your vaccine record with you."}]})

    # Malaria -----------------------------------------------------------------
    prophy, mblocks = malaria_block(dests)
    if mblocks:
        mal_dest = next((x for x in trip.get("destinations", []) if x.get("arrive")), {})
        blocks = [{"type": "callout", "tone": "danger", "title": "Malaria can kill, and it can start up to a year after you get home.",
                   "text": "If you get a fever during your trip or in the year after you return, see a doctor the same day and say you were in a malaria area."}]
        blocks += mblocks
        if prophy:
            blocks += [{"type": "p", "text": "**Your malaria medicine.** Take every dose, including the doses after you leave. Most people who get malaria stopped their pills early or skipped doses."},
                       {"type": "malaria_calc", "drug": trip.get("malaria_drug", ""),
                        "arrive": mal_dest.get("arrive", ""), "leave": mal_dest.get("leave", "")}]
        blocks += [{"type": "list", "items": ["Pills are not 100% protective. Also prevent mosquito bites, especially from dusk to dawn.",
                                              "Take the medicine with food and water to help an upset stomach."]}]
        S.append({"id": "malaria", "title": "Malaria prevention", "icon": "🦟", "blocks": blocks})

    # Food, water, diarrhea ---------------------------------------------------
    S.append({"id": "food", "title": "Food, water, and travelers' diarrhea", "icon": "🍽", "blocks": [
        {"type": "list", "items": [
            "Eat food that is cooked and served hot. Avoid food that has been sitting out at room temperature.",
            "Drink bottled water with an unbroken seal, or water that has been boiled or disinfected. Use it for brushing teeth too.",
            "Skip ice unless it was made from safe water. Avoid raw salads, peeled fruit you did not peel yourself, and unpasteurized milk.",
            "Wash hands with soap and water before eating. Carry hand sanitizer with at least 60% alcohol."]},
        {"type": "callout", "title": "If you get diarrhea",
         "text": "Drink plenty of safe fluids. Oral rehydration salts help most. For mild diarrhea, loperamide (Imodium) can ease symptoms. If your clinician gave you an antibiotic, use it only for severe diarrhea or diarrhea with fever or blood, and follow the label."},
        {"type": "p", "text": "Get medical care if you have a high fever, blood in your stool, you cannot keep fluids down, or you are not better after 2 to 3 days."}]})

    # Bugs --------------------------------------------------------------------
    bug_dz = [n for n in ("dengue", "zika", "chikungunya", "leishmaniasis", "chagas disease", "african tick-bite fever",
                          "crimean-congo hemorrhagic fever", "japanese encephalitis", "tick-borne encephalitis") if any(k.startswith(n) for k in list(other) + list(vnames))]
    bug_blocks = [{"type": "list", "items": [
        "Use an EPA-registered insect repellent on exposed skin: DEET (20% or more), picaridin, IR3535, oil of lemon eucalyptus (OLE) or PMD, or 2-undecanone. Put sunscreen on first, then repellent.",
        "Wear long sleeves and long pants. Treat clothing and gear with permethrin (do not put permethrin on skin).",
        "Stay in rooms with air conditioning or window screens, or sleep under a bed net.",
        "Check yourself for ticks every day after being outdoors."]}]
    if bug_dz:
        bug_blocks.insert(0, {"type": "p", "text": "Insects in this area can spread " + ", ".join(sorted({b.title() for b in bug_dz})) + ". There is no vaccine or medicine for most of these, so bite prevention is your main protection."})
    if t.get("pregnant") and any(k.startswith("zika") for k in other):
        bug_blocks.append({"type": "callout", "tone": "danger", "title": "Zika and pregnancy",
                           "text": "Zika can cause serious birth defects. Talk with your clinician about whether to make this trip, and about using condoms or not having sex during and after travel."})
    S.append({"id": "bugs", "title": "Prevent bug bites", "icon": "🛡", "blocks": bug_blocks})

    # Animals and rabies ------------------------------------------------------
    if "rabies" in vnames:
        S.append({"id": "animals", "title": "Animals and rabies", "icon": "🐕", "blocks": [
            {"type": "p", "text": "Rabies is in animals here, including dogs, bats, and monkeys. It is almost always fatal once symptoms start, but it can be prevented if treated right away."},
            {"type": "list", "items": ["Do not pet, feed, or handle animals, even ones that look friendly or tame.",
                                       "Supervise children around animals."]},
            {"type": "callout", "tone": "warn", "title": "If an animal bites or scratches you",
             "text": "Wash the wound with soap and water for 15 minutes. Then get medical care **the same day**, even if you had rabies shots before. You may need more shots, and they can be hard to find in some places."}]})

    # Water and soil ----------------------------------------------------------
    ws = [k for k in other if k.startswith(("schistosomiasis", "leptospirosis", "melioidosis"))]
    if ws or "freshwater" in A:
        S.append({"id": "water", "title": "Swimming, water, and soil", "icon": "🌊", "blocks": [
            {"type": "list", "items": [
                "Do not swim, wade, or bathe in fresh water such as lakes, rivers, and streams. Chlorinated pools and the ocean are safer.",
                "Stay out of floodwater and mud. Cover cuts and scrapes with waterproof bandages.",
                "Wear shoes outdoors to avoid worms and parasites in soil."]}]})

    # Altitude ----------------------------------------------------------------
    alt = trip.get("max_altitude_m") or 0
    if alt >= 2500 or "high altitude" in A or "altitude" in A:
        S.append({"id": "altitude", "title": "High altitude", "icon": "⛰", "blocks": [
            {"type": "p", "text": f"You will be at about {alt:,} m ({round(alt*3.281):,} ft)." if alt else "Part of your trip is at high altitude."},
            {"type": "list", "items": [
                "Go up slowly. Above 3,000 m (about 10,000 ft), try not to raise your sleeping altitude more than 500 m (about 1,600 ft) a night, and rest a day every 3 to 4 days.",
                "Headache, nausea, tiredness, and poor sleep are signs of altitude sickness. Do not go higher until they are gone.",
                "Avoid alcohol for the first 48 hours at altitude. Drink enough water."]},
            {"type": "callout", "tone": "danger", "title": "Go down right away if you have",
             "text": "confusion, trouble walking straight, shortness of breath at rest, or a cough with pink or frothy spit. These are emergencies."},
            {"type": "p", "text": "Medicine to prevent altitude sickness (if prescribed): ______. Start it ______."}]})

    # Other risks -------------------------------------------------------------
    rest = [od for k, od in other.items() if not k.startswith(tuple(bug_dz) + ("schistosomiasis", "leptospirosis", "melioidosis"))]
    if rest:
        S.append({"id": "other", "title": "Other illnesses to know about", "icon": "ℹ", "blocks": [
            {"type": "table", "columns": ["Illness", "How you catch it", "How to protect yourself"],
             "rows": [[od["disease"], "; ".join(bullets(od["how_it_spreads"]) or [od["how_it_spreads"]]),
                       "; ".join(bullets(od["advice"]) or [od["advice"]])] for od in rest]}]})

    # Safety ------------------------------------------------------------------
    S.append({"id": "safety", "title": "Staying safe", "icon": "🚗", "blocks": [
        {"type": "list", "items": [
            "Road crashes are a leading cause of death in travelers. Wear a seat belt, avoid riding at night in rural areas, and wear a helmet on motorbikes and bicycles.",
            "Protect yourself from sun and heat: sunscreen SPF 15 or higher, a hat, shade, and plenty of fluids.",
            "If you have sex with a new partner, use a latex condom every time.",
            "Avoid tattoos, piercings, and injections with equipment that may not be sterile."]}]})

    # Health care and insurance ----------------------------------------------
    care = ["Check whether your health insurance covers you abroad. Consider travel health insurance and medical evacuation coverage.",
            "Know where to find good medical care at your destination. The U.S. embassy lists local doctors and hospitals."]
    if t.get("military") or trip.get("tricare"):
        care.append("TRICARE beneficiaries: read [TRICARE's guide to overseas travel](https://newsroom.tricare.mil/News/TRICARE-News/Article/3850001/your-tricare-guide-to-overseas-travel) and save the TRICARE Overseas call center number for your region before you go.")
    S.append({"id": "care", "title": "Getting medical care abroad", "icon": "🏥", "blocks": [{"type": "list", "items": care}]})

    # Military / official travel ----------------------------------------------
    if t.get("military"):
        S.append({"id": "military", "title": "Official travel requirements", "icon": "★", "blocks": [
            {"type": "callout", "tone": "warn", "title": "Check before you go",
             "text": "Official and leave travel may have extra medical requirements set by DoD and the combatant command for your destination (for example in the [DoD Foreign Clearance Guide](https://www.fcg.pentagon.mil/)). Your unit or travel office can confirm what applies to you."},
            {"type": "checklist", "items": ["Theater or country medical requirements confirmed with my unit or travel office",
                                            "Immunizations documented in my military health record",
                                            "Enough prescription medicine for the trip plus extra, with copies of prescriptions",
                                            "Medical readiness items current (for example dental, hearing, eyewear) if required"]}]})

    # Packing -----------------------------------------------------------------
    kit = ["Your regular prescription medicines, in original labeled bottles, plus a few extra days' supply",
           "Copies of prescriptions and a list of your medicines and allergies",
           "Insect repellent and permethrin for clothing",
           "Sunscreen and lip balm with SPF",
           "Hand sanitizer (at least 60% alcohol)",
           "Diarrhea medicine (loperamide) and oral rehydration salts",
           "Pain or fever reducer (acetaminophen or ibuprofen)",
           "Basic first-aid supplies and a digital thermometer",
           "Condoms", "Health insurance card and emergency contacts",
           "Vaccine record" + (" and yellow fever certificate" if "yellow fever" in vnames else "")]
    if mblocks and prophy:
        kit.insert(1, "Malaria pills, enough for the whole course including after you leave")
    if alt >= 2500:
        kit.append("Altitude medicine if prescribed")
    S.append({"id": "packing", "title": "Travel health kit checklist", "icon": "🎒", "blocks": [
        {"type": "checklist", "items": kit},
        {"type": "p", "text": "CDC's packing list for your destination: " + ", ".join(
            f"[{d['country']}]({(d.get('cdc') or {}).get('packing_list_url')})" for d in dests if (d.get("cdc") or {}).get("packing_list_url")) or "see wwwnc.cdc.gov/travel"}]})

    # After travel ------------------------------------------------------------
    after = ["Fever, especially in the first 3 months after you return (up to 1 year for malaria)",
             "Diarrhea that lasts more than 2 weeks",
             "A rash, skin sore, or wound that is not healing",
             "Cough or trouble breathing", "Any animal bite or scratch you did not get treated"]
    S.append({"id": "after", "title": "After you get home", "icon": "🏠", "blocks": [
        {"type": "p", "text": "See a doctor and **tell them where you traveled** if you have:"},
        {"type": "list", "items": after},
        {"type": "p", "text": "Finish all doses of malaria medicine and any vaccine series you started." if mblocks and prophy else "Finish any vaccine series you started."}]})

    S.append({"id": "notes", "title": "Notes from your clinician", "icon": "✎", "blocks": [
        {"type": "p", "text": "_______________________________________________"}]})

    srcs = []
    for d in dests:
        if (d.get("cdc") or {}).get("url"):
            srcs.append({"label": f"CDC Travelers' Health: {d['country']}", "url": d["cdc"]["url"], "retrieved": d["cdc"].get("retrieved", "")})
        if (d.get("advisory") or {}).get("found"):
            srcs.append({"label": f"U.S. State Department travel advisory: {d['country']}", "url": d["advisory"]["url"], "retrieved": d["advisory"].get("retrieved", "")})
    srcs.append({"label": "CDC Yellow Book (Health Information for International Travel)", "url": "https://www.cdc.gov/yellow-book/"})
    S.append({"id": "sources", "title": "Where this information comes from", "icon": "🔗", "blocks": [{"type": "sources", "items": srcs}]})

    contact = clinic.get("phone") and f"Questions? Call {clinic.get('name', 'the clinic')} at {clinic['phone']}." or \
        "Questions? Call the travel medicine clinic."
    if clinic.get("after_hours"):
        contact += f" After hours: {clinic['after_hours']}."
    return {
        "id": "handout-" + re.sub(r"[^a-z0-9]+", "-", "-".join(countries).lower()) + "-" + date.today().isoformat(),
        "filename": "travel-health-plan-" + re.sub(r"[^a-z0-9]+", "-", "-".join(countries).lower()),
        "title": trip.get("title") or f"Your Travel Health Plan: {', '.join(countries)}",
        "subtitle": trip.get("subtitle") or f"Prepared for {t.get('label', 'you')} · {dates}",
        "clinic": {"name": clinic.get("name", "Travel Medicine Clinic")},
        "generated": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "prepared_by": clinic.get("prepared_by", ""),
        "facts": facts,
        "sections": S,
        "footer": {"contact": contact},
    }


# ----------------------------------------------------------------- render ---

def render(handout, template=TEMPLATE):
    with open(template, encoding="utf-8") as f:
        tpl = f.read()
    if PLACEHOLDER not in tpl:
        raise SystemExit("template placeholder not found; is this the right template?")
    for s in handout.get("sections", []):
        if not s.get("id") or not s.get("title"):
            raise SystemExit(f"every section needs an id and a title: {s}")
    payload = json.dumps(handout, ensure_ascii=False).replace("<", "\\u003c")
    return tpl.replace(PLACEHOLDER, "/*HANDOUT_DATA*/" + payload)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("draft")
    p.add_argument("--trip", required=True, help="trip profile JSON")
    p.add_argument("--data", required=True, help="output of fetch_travel_data.py all")
    p.add_argument("--out", required=True)
    p = sub.add_parser("render")
    p.add_argument("handout")
    p.add_argument("--out", required=True)
    p.add_argument("--template", default=TEMPLATE)
    a = ap.parse_args(argv)
    if a.cmd == "draft":
        with open(a.trip, encoding="utf-8") as f:
            trip = json.load(f)
        with open(a.data, encoding="utf-8") as f:
            data = json.load(f)
        errs = [f"{d['country']} {k}: {d[k]['error']}" for d in data.get("destinations", [])
                for k in ("cdc", "advisory") if isinstance(d.get(k), dict) and d[k].get("error")]
        for e in errs:
            print("WARNING: missing data, " + e, file=sys.stderr)
        h = draft(trip, data)
        with open(a.out, "w", encoding="utf-8") as f:
            json.dump(h, f, indent=2, ensure_ascii=False)
        print(f"wrote {a.out}: {len(h['sections'])} sections", file=sys.stderr)
    else:
        with open(a.handout, encoding="utf-8") as f:
            h = json.load(f)
        html = render(h, a.template)
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"wrote {a.out} ({len(html)//1024} KB)", file=sys.stderr)


if __name__ == "__main__":
    main()
