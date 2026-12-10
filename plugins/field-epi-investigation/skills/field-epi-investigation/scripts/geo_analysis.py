#!/usr/bin/env python3
"""
geo_analysis.py — CDC Field Epidemiology Investigation
Geographic Information System (GIS) Analysis Module

Supports both domestic (US) and international investigations.
All outputs are self-contained (no SaTScan or ArcGIS dependency).

MODES:
  geocode       Convert addresses to lat/lon coordinates
                  US: Census Geocoder batch API (free, no key required)
                  International: Nominatim/OpenStreetMap (free, rate-limited)
                  Pre-geocoded: pass --lat-col / --lon-col to skip geocoding

  spotmap       Interactive Folium HTML spot map with case classification colors

  tract_join    [US only] Join cases to Census tract boundaries; compute attack
                  rates per tract; generate choropleth map

  admin_join    [International] Join cases to GADM administrative boundaries;
                  compute attack rates per unit; generate choropleth

  buffer        Buffer analysis around a point source (well, restaurant, facility)
                  Compares attack rates inside vs. outside the buffer zone

  cluster       Spatial cluster detection: Global Moran's I + Local LISA
                  Identifies statistically significant hot spots / cold spots

  spacetime     Space-time cluster detection via Knox test (permutation-based)
                  No SaTScan dependency; fully self-contained

USAGE EXAMPLES:
  # US geocoding
  python geo_analysis.py --mode geocode --input linelist.csv \
      --address-col Address --city-col City --state-col State --zip-col ZIP

  # International geocoding (Nominatim)
  python geo_analysis.py --mode geocode --input linelist.csv \
      --address-col Address --country Nigeria --geocoder nominatim

  # Spot map (works anywhere — US or international)
  python geo_analysis.py --mode spotmap --input geocoded.csv \
      --lat-col Latitude --lon-col Longitude --class-col Classification

  # US tract join + choropleth
  python geo_analysis.py --mode tract_join --input geocoded.csv \
      --lat-col Latitude --lon-col Longitude --state-fips 24 \
      --denominator-source census --census-key YOURKEY   (or --population-file pop.csv)

  # International admin join (GADM)
  python geo_analysis.py --mode admin_join --input geocoded.csv \
      --lat-col Latitude --lon-col Longitude \
      --country-code NGA --admin-level 2

  # Buffer analysis
  python geo_analysis.py --mode buffer --input geocoded.csv \
      --lat-col Latitude --lon-col Longitude \
      --source-lat 39.2904 --source-lon -76.6122 --radius-m 500

  # Spatial clustering (LISA)
  python geo_analysis.py --mode cluster --input geocoded.csv \
      --lat-col Latitude --lon-col Longitude --grid-size-m 500

  # Space-time clustering (Knox test)
  python geo_analysis.py --mode spacetime --input geocoded.csv \
      --lat-col Latitude --lon-col Longitude --onset-col Onset_Date \
      --spatial-threshold-m 500 --temporal-threshold-days 3 --permutations 999
"""

import argparse
import csv
import io
import json
import math
import os
import sys
import time
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import requests

warnings.filterwarnings("ignore")

# ── Optional imports with graceful degradation ────────────────────────────────
try:
    import geopandas as gpd
    from shapely.geometry import Point, box as shapely_box
    GEOPANDAS_OK = True
except ImportError:
    GEOPANDAS_OK = False

try:
    import folium
    from folium import plugins
    FOLIUM_OK = True
except ImportError:
    FOLIUM_OK = False

try:
    import libpysal
    from libpysal.weights import KNN, Queen
    from esda.moran import Moran, Moran_Local
    PYSAL_OK = True
except ImportError:
    PYSAL_OK = False

try:
    from geopy.geocoders import Nominatim
    from geopy.exc import GeocoderTimedOut, GeocoderServiceError
    GEOPY_OK = True
except ImportError:
    GEOPY_OK = False

# ── Constants ─────────────────────────────────────────────────────────────────

CENSUS_GEOCODE_URL = "https://geocoding.geo.census.gov/geocoder/locations/addressbatch"
CENSUS_TRACT_SHP   = "https://www2.census.gov/geo/tiger/TIGER{year}/TRACT/tl_{year}_{fips:02d}_tract.zip"
GADM_URL           = "https://geodata.ucdavis.edu/gadm/gadm4.1/json/gadm41_{iso3}_{level}.json"
CACHE_DIR         = Path.home() / ".cache" / "field_epi_gis_cache"   # survives reboots, unlike /tmp
NOMINATIM_UA       = "field-epi-investigation/1.0 (public-health-research)"

CLASS_COLORS = {
    "confirmed": "#d32f2f",
    "probable":  "#f57c00",
    "suspected": "#fbc02d",
    "unknown":   "#757575",
}
CLASS_RADIUS = {"confirmed": 8, "probable": 7, "suspected": 6, "unknown": 5}

# ── Utilities ─────────────────────────────────────────────────────────────────

def _require(*libs):
    names = {"geopandas": GEOPANDAS_OK, "folium": FOLIUM_OK,
             "pysal": PYSAL_OK, "geopy": GEOPY_OK}
    missing = [l for l in libs if not names.get(l, True)]
    if missing:
        sys.exit(f"ERROR: Required library not available: {missing}\n"
                 f"Install with: pip install {' '.join(missing)} --break-system-packages")

def _load(path, lat_col, lon_col, class_col=None, onset_col=None):
    df = pd.read_csv(path)
    for c in (lat_col, lon_col):
        if c not in df.columns:
            sys.exit(f"ERROR: Column '{c}' not found. Available: {df.columns.tolist()}")
    df[lat_col] = pd.to_numeric(df[lat_col], errors='coerce')
    df[lon_col] = pd.to_numeric(df[lon_col], errors='coerce')
    missing = df[[lat_col, lon_col]].isna().any(axis=1).sum()
    if missing:
        print(f"  WARNING: {missing} row(s) missing coordinates — excluded")
    df = df.dropna(subset=[lat_col, lon_col]).copy()
    df['_class'] = (df[class_col].str.strip().str.lower()
                    if class_col and class_col in df.columns else 'unknown')
    if onset_col and onset_col in df.columns:
        df['_onset'] = pd.to_datetime(df[onset_col], errors='coerce')
    gdf = None
    if GEOPANDAS_OK:
        gdf = gpd.GeoDataFrame(df, crs="EPSG:4326",
                               geometry=gpd.points_from_xy(df[lon_col], df[lat_col]))
    return df, gdf

def _norm_class(cls):
    """Map free-text classifications to confirmed / probable / suspected / unknown. 'suspect' and 'suspected' both
    count as suspected; 'not a case', 'unconfirmed', 'non-case' and anything unrecognised is 'unknown' (not a case)."""
    c = str(cls).strip().lower()
    for stem, name in (("confirm", "confirmed"), ("probable", "probable"), ("suspect", "suspected")):
        if c.startswith(stem):
            return name
    return "unknown"
def _color(cls): return CLASS_COLORS[_norm_class(cls)]
def _radius(cls): return CLASS_RADIUS[_norm_class(cls)]
def _is_case(cls): return _norm_class(cls) != "unknown"

def _haversine(lat1, lon1, lat2, lon2):
    R = 6_371_000
    p1,p2 = math.radians(lat1), math.radians(lat2)
    dp,dl = math.radians(lat2-lat1), math.radians(lon2-lon1)
    a = math.sin(dp/2)**2 + math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2
    return R * 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))

def _rr_stats(a, b, c, d):
    ar_e = a/(a+b) if (a+b) else float('nan')
    ar_u = c/(c+d) if (c+d) else float('nan')
    if not ar_u or math.isnan(ar_u):
        return float('nan'), float('nan'), float('nan'), float('nan'), float('nan')
    rr = ar_e / ar_u
    try:
        se = math.sqrt((b/(a*(a+b))) + (d/(c*(c+d)))) if a and c else float('nan')
        ci_lo = math.exp(math.log(rr) - 1.96*se)
        ci_hi = math.exp(math.log(rr) + 1.96*se)
    except Exception:
        ci_lo, ci_hi = float('nan'), float('nan')
    n = a+b+c+d
    try:
        chi2 = n*(abs(a*d - b*c) - n/2)**2 / ((a+b)*(c+d)*(a+c)*(b+d))
    except Exception:
        chi2 = float('nan')
    return ar_e*100, ar_u*100, rr, (ci_lo, ci_hi), chi2

# ── MODE 1: GEOCODE ───────────────────────────────────────────────────────────

def run_geocode(args):
    df = pd.read_csv(args.input, dtype=str)   # text, so ZIP codes keep leading zeros (02134 stays 02134)
    if args.geocoder == 'census':
        df = _geocode_census(df, args)
    else:
        df = _geocode_nominatim(df, args)
    out = args.output or args.input.replace('.csv', '_geocoded.csv')
    df.to_csv(out, index=False)
    matched = df['Latitude'].notna().sum()
    print(f"\n  Saved: {out}  ({matched}/{len(df)} addresses geocoded)")
    print(f"  Next: python geo_analysis.py --mode spotmap --input {out}")

def _parse_census_response(text):
    """Parse the Census batch geocoder response into {row_index: (lat, lon)}.
    Each response row is quoted CSV: id, input address, Match/No_Match, Exact/Non_Exact,
    matched address, "lon,lat", TIGER id, side. The address fields contain commas, so the
    csv module must be used; a plain split(',') misaligns every column."""
    coords = {}
    for row in csv.reader(io.StringIO(text)):
        if len(row) >= 6 and row[2].strip().upper() == 'MATCH':
            try:
                lon, lat = (float(v) for v in row[5].split(','))
                coords[int(row[0])] = (lat, lon)
            except (ValueError, IndexError):
                pass
    return coords


def _geocode_census(df, args):
    """US Census Geocoder batch API — free, no key required."""
    import tempfile
    print(f"  Geocoding {len(df)} addresses via US Census Geocoder...")
    tmp = tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, newline='')
    writer = csv.writer(tmp)   # csv module quotes commas/quotes inside addresses correctly
    for i, row in df.iterrows():
        writer.writerow([i, row.get(args.address_col, ""), row.get(args.city_col, ""),
                         row.get(args.state_col, ""), row.get(args.zip_col, "")])
    tmp.close()
    try:
        with open(tmp.name,'rb') as f:
            resp = requests.post(CENSUS_GEOCODE_URL,
                                 files={"addressFile": ("addr.csv", f, "text/csv")},
                                 data={"benchmark":"Public_AR_Current","vintage":"Current_Current"},
                                 timeout=120)
        resp.raise_for_status()
    except Exception as e:
        print(f"  WARNING: Census API failed: {e}")
        print("  OFFLINE FALLBACK: Use --lat-col/--lon-col with pre-collected GPS coordinates.")
        df['Latitude'] = np.nan; df['Longitude'] = np.nan; return df
    finally:
        os.unlink(tmp.name)
    coords = _parse_census_response(resp.text)
    print(f"  Matched: {len(coords)}/{len(df)} ({len(coords)/len(df)*100:.1f}%)")
    df = df.copy()
    df['Latitude']  = df.index.map(lambda i: coords.get(i,(np.nan,np.nan))[0])
    df['Longitude'] = df.index.map(lambda i: coords.get(i,(np.nan,np.nan))[1])
    return df

def _geocode_nominatim(df, args):
    """International geocoding via Nominatim/OpenStreetMap — free, rate-limited."""
    _require("geopy")
    geo = Nominatim(user_agent=NOMINATIM_UA)
    print(f"  Geocoding {len(df)} addresses via Nominatim (~{len(df)*1.1:.0f}s)...")
    lats, lons = [], []
    for i, (_, row) in enumerate(df.iterrows()):
        addr = str(row.get(args.address_col,""))
        if args.country:
            addr += f", {args.country}"
        try:
            loc = geo.geocode(addr, timeout=10)
            lats.append(loc.latitude if loc else np.nan)
            lons.append(loc.longitude if loc else np.nan)
            if not loc:
                print(f"    No match [{i+1}]: {addr[:60]}")
        except Exception as e:
            lats.append(np.nan); lons.append(np.nan)
            print(f"    Error [{i+1}]: {e}")
        time.sleep(1.1)
        if (i+1) % 10 == 0:
            print(f"    {i+1}/{len(df)} complete")
    df = df.copy()
    df['Latitude'] = lats; df['Longitude'] = lons
    print(f"  Matched: {df['Latitude'].notna().sum()}/{len(df)}")
    return df

# ── MODE 2: SPOT MAP ──────────────────────────────────────────────────────────

def _popup_columns(columns, requested, exclude):
    """Columns shown in map popups. Default is only the case ID and classification so a shared
    HTML map does not carry the whole line listing; pass --popup-cols to add more."""
    if requested:
        return [c for c in requested.split(',') if c in columns]
    default = [c for c in columns if c.lower() in ('case_id', 'id', 'caseid')][:1]
    return default or [c for c in columns if c not in exclude and not c.startswith('_')][:1]


def run_spotmap(args):
    """Interactive Folium spot map — works US and international."""
    _require("folium")
    df, gdf = _load(args.input, args.lat_col, args.lon_col, args.class_col)
    clat, clon = df[args.lat_col].median(), df[args.lon_col].median()

    m = folium.Map(location=[clat, clon], zoom_start=12, tiles="OpenStreetMap")
    case_layer = folium.FeatureGroup(name="Cases (individual)", show=True)
    cluster_layer = plugins.MarkerCluster(name="Cases (clustered)", show=False)

    popup_cols = _popup_columns(list(df.columns), args.popup_cols, (args.lat_col, args.lon_col))
    for _, row in df.iterrows():
        cls = row.get('_class','unknown')
        popup_html = "<table style='font-size:11px;'>"
        for col in popup_cols:
            val = row.get(col,"")
            if pd.notna(val) and str(val).strip():
                popup_html += f"<tr><td><b>{col}</b></td><td>{val}</td></tr>"
        popup_html += "</table>"
        folium.CircleMarker(
            location=[row[args.lat_col], row[args.lon_col]],
            radius=_radius(cls), color=_color(cls), fill=True,
            fill_color=_color(cls), fill_opacity=0.78, weight=1.5,
            popup=folium.Popup(popup_html, max_width=280),
            tooltip=f"{cls.title()}"
        ).add_to(case_layer)
        folium.Marker(
            location=[row[args.lat_col], row[args.lon_col]],
            popup=folium.Popup(popup_html, max_width=280),
            icon=folium.Icon(color='red' if 'confirmed' in cls else
                             'orange' if 'probable' in cls else 'lightred',
                             icon='plus-sign', prefix='glyphicon')
        ).add_to(cluster_layer)

    case_layer.add_to(m); cluster_layer.add_to(m)
    heat_data = df[[args.lat_col, args.lon_col]].dropna().values.tolist()
    plugins.HeatMap(heat_data, name="Heatmap", radius=20, blur=15, show=False).add_to(m)

    counts = df['_class'].value_counts()
    count_str = " | ".join(f"{k.title()}: {v}" for k, v in counts.items())

    m.get_root().html.add_child(folium.Element(f"""
    <div style='position:fixed;top:10px;left:50%;transform:translateX(-50%);
         background:white;padding:6px 14px;border-radius:4px;border:1px solid #aaa;
         font-family:Arial;font-size:12px;z-index:1000;box-shadow:1px 1px 4px rgba(0,0,0,.2);'>
         <b>N = {len(df)}</b> &nbsp;|&nbsp; {count_str}</div>
    <div style='position:fixed;bottom:30px;left:30px;z-index:1000;background:white;
         padding:12px 16px;border-radius:6px;border:2px solid #ccc;
         font-family:Arial;font-size:12px;box-shadow:2px 2px 6px rgba(0,0,0,.3);'>
    <b>Case Classification</b><br>
    <i style='background:#d32f2f;width:12px;height:12px;display:inline-block;border-radius:50%;margin-right:6px;'></i>Confirmed<br>
    <i style='background:#f57c00;width:12px;height:12px;display:inline-block;border-radius:50%;margin-right:6px;'></i>Probable<br>
    <i style='background:#fbc02d;width:12px;height:12px;display:inline-block;border-radius:50%;margin-right:6px;'></i>Suspected<br>
    <i style='background:#757575;width:12px;height:12px;display:inline-block;border-radius:50%;margin-right:6px;'></i>Unknown</div>
    """))

    folium.LayerControl(collapsed=False).add_to(m)
    out = args.output or args.input.replace('.csv','_spotmap.html')
    m.save(out)
    print(f"\n  Spot map saved: {out}  (N={len(df)})")
    if GEOPANDAS_OK and gdf is not None:
        gj = out.replace('.html','.geojson')
        gdf.to_file(gj, driver='GeoJSON')
        print(f"  GeoJSON sidecar: {gj}  (QGIS/ArcGIS compatible)")

# ── MODE 3: US CENSUS TRACT JOIN ─────────────────────────────────────────────

def run_tract_join(args):
    """US only: join cases to Census tract boundaries, compute attack rates, choropleth."""
    _require("geopandas","folium")
    df, gdf = _load(args.input, args.lat_col, args.lon_col, args.class_col)
    gdf = gdf.to_crs("EPSG:4326")

    # Load boundaries
    if getattr(args,'boundary_file',None):
        tracts = gpd.read_file(args.boundary_file).to_crs("EPSG:4326")
    else:
        if not getattr(args,'state_fips',None):
            sys.exit("ERROR: Provide --state-fips (2-digit) or --boundary-file")
        cache = CACHE_DIR; cache.mkdir(parents=True, exist_ok=True)
        cached = cache / f"tracts_{int(args.state_fips):02d}.gpkg"
        if cached.exists():
            tracts = gpd.read_file(str(cached)).to_crs("EPSG:4326")
            print(f"  Using cached tracts: {cached}")
        else:
            url = CENSUS_TRACT_SHP.format(year=2022, fips=int(args.state_fips))
            print(f"  Downloading Census TIGER tracts for FIPS {args.state_fips:02d}...")
            try:
                tracts = gpd.read_file(url).to_crs("EPSG:4326")
                tracts.to_file(str(cached), driver="GPKG")
                print(f"  Cached: {cached}")
            except Exception as e:
                sys.exit(f"ERROR: {e}\nOFFLINE: Download from census.gov/cgi-bin/geo/shapefiles and use --boundary-file")

    # Spatial join
    joined = gpd.sjoin(gdf, tracts[['GEOID','NAMELSAD','geometry']], how='left', predicate='within')
    counts = (joined.groupby('GEOID')
                    .agg(case_count=('_class', lambda x: sum(_is_case(v) for v in x)))
                    .reset_index())
    tracts = tracts.merge(counts, on='GEOID', how='left')
    tracts['case_count'] = tracts['case_count'].fillna(0)

    # Population denominator
    pop = {}
    if getattr(args,'population_file',None):
        try:
            pdf = pd.read_csv(args.population_file, dtype={'GEOID': str})
            pop = {str(g).strip(): int(v) for g, v in zip(pdf['GEOID'], pdf['population']) if pd.notna(v)}
            print(f"  Population file: {len(pop)} tracts")
        except Exception as e:
            print(f"  WARNING: could not read --population-file (needs columns GEOID, population): {e}")
    elif getattr(args,'denominator_source','none') == 'census':
        key = getattr(args,'census_key',None) or os.environ.get('CENSUS_API_KEY')
        if not key:
            print("  NOTE: the Census API now requires a free key for this query (request one at api.census.gov/data/key_signup.html), "
                  "given with --census-key or the CENSUS_API_KEY environment variable. Or supply --population-file "
                  "(CSV with columns GEOID, population). Continuing with counts only; no attack rates.")
        url = (f"https://api.census.gov/data/2021/acs/acs5"
               f"?get=B01001_001E&for=tract:*&in=state:{int(args.state_fips):02d}" + (f"&key={key}" if key else ""))
        try:
            if not key:
                raise RuntimeError("no Census API key")
            data = requests.get(url, timeout=30).json()
            for row in data[1:]:
                try:
                    pop[f"{row[1]}{row[2]}{row[3]}"] = int(row[0])
                except Exception:
                    pass
            print(f"  ACS population loaded for {len(pop)} tracts")
        except RuntimeError:
            pass
        except Exception as e:
            print(f"  WARNING: ACS population fetch failed (a bad key returns a web page, not data): {e}")

    if pop:
        tracts['population'] = tracts['GEOID'].map(pop).fillna(0)
        tracts['ar_per_1k'] = np.where(tracts['population']>0,
                                       tracts['case_count']/tracts['population']*1000, np.nan)
    else:
        tracts['population'] = np.nan; tracts['ar_per_1k'] = np.nan

    # Print table
    hits = tracts[tracts['case_count']>0][['GEOID','NAMELSAD','case_count',
                                            'population','ar_per_1k']].sort_values('case_count',ascending=False)
    print("\n  TRACT-LEVEL RESULTS")
    print(f"  {'Tract':<30s} {'Cases':>6} {'Pop':>10} {'AR/1k':>8}")
    for _, r in hits.iterrows():
        ar = f"{r['ar_per_1k']:.2f}" if pd.notna(r['ar_per_1k']) else "N/A"
        print(f"  {str(r['NAMELSAD'])[:30]:<30} {int(r['case_count']):>6} "
              f"{int(r['population']) if pd.notna(r['population']) else 'N/A':>10} {ar:>8}")

    csv_out = (args.output or args.input.replace('.csv','_tracts.csv')).replace('.html','.csv')
    hits.to_csv(csv_out, index=False)
    print(f"\n  CSV: {csv_out}")

    _choropleth(tracts, df, args, 'case_count', 'Cases per tract',
                secondary_col='ar_per_1k', secondary_label='Attack Rate per 1,000')

# ── MODE 4: INTERNATIONAL ADMIN JOIN (GADM) ───────────────────────────────────

def run_admin_join(args):
    """International: join to GADM admin boundaries, compute attack rates, choropleth."""
    _require("geopandas","folium")
    df, gdf = _load(args.input, args.lat_col, args.lon_col, args.class_col)
    gdf = gdf.to_crs("EPSG:4326")

    if getattr(args,'boundary_file',None):
        admin = gpd.read_file(args.boundary_file).to_crs("EPSG:4326")
        print(f"  Loaded: {args.boundary_file}")
    else:
        if not getattr(args,'country_code',None):
            sys.exit("ERROR: Provide --country-code (ISO 3166-1 alpha-3) or --boundary-file")
        lvl = getattr(args,'admin_level',2)
        cache = CACHE_DIR; cache.mkdir(parents=True, exist_ok=True)
        cached = cache / f"gadm_{args.country_code}_{lvl}.gpkg"
        if cached.exists():
            admin = gpd.read_file(str(cached)).to_crs("EPSG:4326")
            print(f"  Using cached GADM: {cached}")
        else:
            url = GADM_URL.format(iso3=args.country_code.upper(), level=lvl)
            print(f"  Downloading GADM level-{lvl} for {args.country_code}...")
            try:
                admin = gpd.read_file(url).to_crs("EPSG:4326")
                admin.to_file(str(cached), driver="GPKG")
                print(f"  Cached: {cached}")
            except Exception as e:
                sys.exit(f"ERROR: {e}\nOFFLINE: Download from https://gadm.org/download_country.html and use --boundary-file")

    id_col   = next((c for c in admin.columns if 'GID' in c and str(lvl) in c), admin.columns[0])
    name_col = next((c for c in admin.columns if f'NAME_{lvl}' in c), admin.columns[1])

    joined = gpd.sjoin(gdf, admin[[id_col, name_col, 'geometry']], how='left', predicate='within')
    counts = (joined.groupby(id_col)
                    .agg(case_count=('_class', lambda x: sum(_is_case(v) for v in x)),
                         unit_name=(name_col,'first'))
                    .reset_index())
    admin = admin.merge(counts[[id_col,'case_count']], on=id_col, how='left')
    admin['case_count'] = admin['case_count'].fillna(0)
    admin_renamed = admin.rename(columns={id_col:'GEOID', name_col:'NAMELSAD'})

    hits = counts[counts['case_count']>0].sort_values('case_count',ascending=False)
    print(f"\n  ADMIN UNIT RESULTS  (level {getattr(args,'admin_level',2)})")
    print(f"  {'Unit':<35} {'Cases':>6}")
    for _, r in hits.iterrows():
        print(f"  {str(r.get('unit_name',''))[:35]:<35} {int(r['case_count']):>6}")

    _choropleth(admin_renamed, df, args, 'case_count', 'Cases per admin unit')

def _choropleth(boundaries, df, args, metric, label, secondary_col=None, secondary_label=None):
    """Shared choropleth + case marker map generator."""
    clat, clon = df[args.lat_col].median(), df[args.lon_col].median()
    m = folium.Map(location=[clat,clon], zoom_start=11, tiles="CartoDB positron")

    geojson = json.loads(boundaries[['GEOID','NAMELSAD',metric,'geometry']].to_json())

    folium.Choropleth(
        geo_data=geojson, data=boundaries, columns=['GEOID',metric],
        key_on='feature.properties.GEOID',
        fill_color='YlOrRd', fill_opacity=0.65, line_opacity=0.4,
        legend_name=label, nan_fill_color='#eeeeee', name=label
    ).add_to(m)

    if secondary_col and secondary_col in boundaries.columns:
        folium.Choropleth(
            geo_data=geojson, data=boundaries, columns=['GEOID',secondary_col],
            key_on='feature.properties.GEOID',
            fill_color='PuRd', fill_opacity=0.65, line_opacity=0.4,
            legend_name=secondary_label or secondary_col,
            nan_fill_color='#eeeeee', name=secondary_label or secondary_col, show=False
        ).add_to(m)

    folium.GeoJson(geojson, style_function=lambda x:{'fillOpacity':0,'weight':0},
                   tooltip=folium.GeoJsonTooltip(fields=['NAMELSAD',metric],
                                                  aliases=['Unit', label])).add_to(m)

    cases_layer = folium.FeatureGroup(name="Cases", show=True)
    for _, row in df.iterrows():
        folium.CircleMarker(
            location=[row[args.lat_col],row[args.lon_col]],
            radius=_radius(row.get('_class','unknown')),
            color=_color(row.get('_class','unknown')),
            fill=True, fill_opacity=0.85, weight=1
        ).add_to(cases_layer)
    cases_layer.add_to(m)
    folium.LayerControl(collapsed=False).add_to(m)

    out = args.output or args.input.replace('.csv','_choropleth.html')
    m.save(out)
    print(f"  Choropleth map: {out}")

# ── MODE 5: BUFFER ANALYSIS ───────────────────────────────────────────────────

def run_buffer(args):
    """Buffer analysis: attack rate inside vs. outside a radius from a point source."""
    _require("folium")
    df, gdf = _load(args.input, args.lat_col, args.lon_col, args.class_col)

    df['_dist_m']  = df.apply(lambda r: _haversine(r[args.lat_col],r[args.lon_col],
                                                    args.source_lat, args.source_lon), axis=1)
    df['_inside']  = df['_dist_m'] <= args.radius_m
    df['_is_case'] = df['_class'].apply(_is_case)

    inside = df[df['_inside']]; outside = df[~df['_inside']]
    a = int(inside['_is_case'].sum());  b = len(inside) - a
    c = int(outside['_is_case'].sum()); d = len(outside) - c

    ar_e, ar_u, rr, (ci_lo, ci_hi), chi2 = _rr_stats(a, b, c, d)
    ci_str = f"({ci_lo:.2f}–{ci_hi:.2f})" if not math.isnan(ci_lo) else "N/A"
    chi_str = f"{chi2:.3f}" if not math.isnan(chi2) else "N/A"

    print("\n" + "="*60)
    print("BUFFER ANALYSIS RESULTS")
    print("="*60)
    print(f"  Source: {args.source_lat:.4f}, {args.source_lon:.4f}")
    print(f"  Radius: {args.radius_m:,.0f} m\n")
    print(f"  {'Zone':<20} {'Cases':>6} {'Non-cases':>10} {'Total':>7} {'AR%':>7}")
    print(f"  {'─'*50}")
    print(f"  {'Inside':<20} {a:>6} {b:>10} {a+b:>7} {ar_e:>7.1f}")
    print(f"  {'Outside':<20} {c:>6} {d:>10} {c+d:>7} {ar_u:>7.1f}")
    print(f"\n  RR: {rr:.2f}  95% CI: {ci_str}  χ²: {chi_str}")

    if not math.isnan(rr):
        if rr > 1 and not math.isnan(ci_lo) and ci_lo > 1:
            print("  → SIGNIFICANT elevated risk inside buffer — supports point-source hypothesis")
        elif rr > 1:
            print("  → Elevated risk inside buffer; CI crosses 1.0 — not statistically significant")
        elif rr < 1:
            print("  → Risk lower inside buffer — point-source at this location not supported")

    # Distance distribution
    cases = df[df['_is_case']]['_dist_m']
    print(f"\n  Distance distribution of cases from source ({int(cases.min())}m–{int(cases.max())}m range):")
    for lo, hi in [(0,100),(100,250),(250,500),(500,1000),(1000,5000),(5000,1e9)]:
        n = ((cases >= lo) & (cases < hi)).sum()
        if n: print(f"    {lo:>6,}–{min(hi,99999):>6,.0f} m:  {n} case(s)")

    # Map
    clat, clon = df[args.lat_col].median(), df[args.lon_col].median()
    m = folium.Map(location=[clat,clon], zoom_start=13, tiles="OpenStreetMap")
    folium.Circle(location=[args.source_lat, args.source_lon], radius=args.radius_m,
                  color='#1565c0', weight=2, fill=True, fill_opacity=0.08,
                  tooltip=f"Buffer: {args.radius_m:,.0f} m").add_to(m)
    folium.Marker(location=[args.source_lat, args.source_lon],
                  icon=folium.Icon(color='blue', icon='star', prefix='glyphicon'),
                  tooltip="Hypothesized point source").add_to(m)

    inside_layer  = folium.FeatureGroup(name=f"Inside  (AR={ar_e:.1f}%, n={a+b})",  show=True)
    outside_layer = folium.FeatureGroup(name=f"Outside (AR={ar_u:.1f}%, n={c+d})", show=True)
    for _, row in df.iterrows():
        layer = inside_layer if row['_inside'] else outside_layer
        folium.CircleMarker(
            location=[row[args.lat_col],row[args.lon_col]],
            radius=7, color='#1565c0' if row['_inside'] else '#555',
            fill=True, fill_color=_color(row['_class']), fill_opacity=0.8, weight=2,
            tooltip=f"{'Case' if row['_is_case'] else 'Non-case'} | {row['_dist_m']:.0f}m"
        ).add_to(layer)
    inside_layer.add_to(m); outside_layer.add_to(m)
    folium.LayerControl(collapsed=False).add_to(m)

    out = args.output or args.input.replace('.csv','_buffer.html')
    m.save(out)
    print(f"\n  Map: {out}")

# ── MODE 6: SPATIAL CLUSTER DETECTION (MORAN'S I + LISA) ─────────────────────

def run_cluster(args):
    """Spatial cluster detection: Global Moran's I + Local LISA hot-spot mapping."""
    _require("geopandas","folium","pysal")
    df, gdf = _load(args.input, args.lat_col, args.lon_col, args.class_col)
    gdf = gdf.to_crs("EPSG:3857")  # project for meter-accurate grid

    cell = getattr(args, 'grid_size_m', 500)
    print(f"\n  Building {cell}m grid over {len(df)} cases...")

    minx, miny, maxx, maxy = gdf.total_bounds
    pad = cell * 2
    cells = [{'geometry': shapely_box(x, y, x+cell, y+cell),
              'cell_id': f"{int(x)}_{int(y)}"}
             for x in np.arange(minx-pad, maxx+pad, cell)
             for y in np.arange(miny-pad, maxy+pad, cell)]
    grid = gpd.GeoDataFrame(cells, crs="EPSG:3857")

    joined = gpd.sjoin(gdf, grid, how='left', predicate='within')
    counts = (joined.groupby('cell_id')
                    .agg(n=('_class', lambda x: sum(_is_case(v) for v in x)))
                    .reset_index())
    grid = grid.merge(counts, on='cell_id', how='left')
    grid['n'] = grid['n'].fillna(0)
    grid = grid[grid['n'] > 0].copy()

    if len(grid) < 5:
        sys.exit("ERROR: Too few occupied grid cells. Lower --grid-size-m or add more cases.")

    print(f"  Occupied cells: {len(grid)}  (mean {grid['n'].mean():.1f} cases/cell)")

    # Spatial weights
    try:
        w = libpysal.weights.Queen.from_dataframe(grid, silence_warnings=True)
        wtype = "Queen contiguity"
    except Exception:
        w = KNN.from_dataframe(grid, k=min(4, len(grid)-1), silence_warnings=True)
        wtype = "KNN-4"
    w.transform = 'r'
    y = grid['n'].values.astype(float)

    # Global Moran's I
    mi = Moran(y, w, permutations=999)
    print(f"\n  GLOBAL MORAN'S I  ({wtype})")
    print(f"  I = {mi.I:.4f}  (expected: {mi.EI:.4f})  p = {mi.p_sim:.4f}")
    if mi.p_sim < 0.05:
        dir_ = "positive" if mi.I > mi.EI else "negative"
        print(f"  → SIGNIFICANT {dir_} spatial autocorrelation")
        if dir_ == "positive":
            print("    High-case cells cluster near other high-case cells (spatial contagion)")
        else:
            print("    Cases are spatially dispersed (checkerboard pattern)")
    else:
        print("  → No significant spatial clustering (p ≥ 0.05)")

    # Local Moran's I (LISA)
    lisa = Moran_Local(y, w, permutations=999, seed=42)
    grid['q']   = lisa.q   # 1=HH, 2=LH, 3=LL, 4=HL
    grid['p']   = lisa.p_sim
    grid['sig'] = lisa.p_sim < 0.05

    QUAD = {1:'Hot Spot (HH)', 2:'Outlier (LH)', 3:'Cold Spot (LL)', 4:'Outlier (HL)'}
    QCLR = {1:'#d32f2f', 2:'#ff9800', 3:'#1565c0', 4:'#4caf50'}

    sig = grid[grid['sig']]
    print(f"\n  LOCAL MORAN'S I (LISA)  — significant clusters (p < 0.05)")
    print(f"  Significant cells: {len(sig)}/{len(grid)}")
    for q, label in QUAD.items():
        n = (sig['q'] == q).sum()
        if n: print(f"    {label}: {n} cell(s)")

    # Map
    gj = grid.to_crs("EPSG:4326")
    gdf_wgs = gdf.to_crs("EPSG:4326")
    clat, clon = gdf_wgs.geometry.y.median(), gdf_wgs.geometry.x.median()
    m = folium.Map(location=[clat,clon], zoom_start=12, tiles="CartoDB positron")

    def style_fn(feat):
        q = feat['properties'].get('q',0)
        sig = feat['properties'].get('sig',False)
        if not sig: return {'fillColor':'#eeeeee','fillOpacity':0.3,'color':'#aaa','weight':0.5}
        return {'fillColor':QCLR.get(q,'#ccc'),'fillOpacity':0.65,'color':'#333','weight':1}

    folium.GeoJson(json.loads(gj.to_json()), name="LISA clusters", style_function=style_fn,
                   tooltip=folium.GeoJsonTooltip(['n','q','p'],['Cases','Quad (1=HH,3=LL)','p-value'])
                   ).add_to(m)

    cases_layer = folium.FeatureGroup(name="Cases", show=True)
    for _, row in gdf_wgs.iterrows():
        folium.CircleMarker(location=[row.geometry.y, row.geometry.x],
                            radius=5, color='black', fill=True,
                            fill_color=_color(row.get('_class','unknown')),
                            fill_opacity=0.85, weight=1).add_to(cases_layer)
    cases_layer.add_to(m)

    m.get_root().html.add_child(folium.Element("""
    <div style='position:fixed;bottom:30px;left:30px;z-index:1000;background:white;
         padding:12px 16px;border-radius:6px;border:2px solid #ccc;
         font-family:Arial;font-size:11px;'>
    <b>LISA Clusters (p &lt; 0.05)</b><br>
    <i style='background:#d32f2f;width:14px;height:14px;display:inline-block;margin-right:6px;'></i>Hot Spot (HH)<br>
    <i style='background:#ff9800;width:14px;height:14px;display:inline-block;margin-right:6px;'></i>Outlier (LH)<br>
    <i style='background:#1565c0;width:14px;height:14px;display:inline-block;margin-right:6px;'></i>Cold Spot (LL)<br>
    <i style='background:#4caf50;width:14px;height:14px;display:inline-block;margin-right:6px;'></i>Outlier (HL)<br>
    <i style='background:#eee;width:14px;height:14px;display:inline-block;margin-right:6px;border:1px solid #aaa;'></i>Not significant
    </div>"""))

    folium.LayerControl(collapsed=False).add_to(m)
    out = args.output or args.input.replace('.csv','_lisa.html')
    m.save(out)
    grid_wgs84 = grid.to_crs("EPSG:4326")
    grid_wgs84[['cell_id','n','q','p','sig']].to_csv(out.replace('.html','_lisa.csv'), index=False)
    print(f"\n  LISA map: {out}")
    print(f"  LISA CSV: {out.replace('.html','_lisa.csv')}")

# ── MODE 7: SPACE-TIME CLUSTER DETECTION (KNOX TEST) ─────────────────────────

def run_spacetime(args):
    """Knox test for space-time clustering — fully self-contained, no SaTScan needed."""
    df, _ = _load(args.input, args.lat_col, args.lon_col, args.class_col, onset_col=args.onset_col)
    if '_onset' not in df.columns:
        sys.exit(f"ERROR: onset column '{args.onset_col}' not parseable as dates")
    df = df.dropna(subset=['_onset']).copy()
    if len(df) < 5:
        sys.exit("ERROR: Need ≥ 5 cases with valid onset dates")

    sd = args.spatial_threshold_m
    td = args.temporal_threshold_days
    nperm = getattr(args,'permutations',999)
    lats   = df[args.lat_col].values
    lons   = df[args.lon_col].values
    onsets = df['_onset'].values

    n = len(df)
    print(f"\n  Knox Test: {n} cases, {n*(n-1)//2:,} pairs")
    print(f"  Spatial threshold:  {sd:,.0f} m")
    print(f"  Temporal threshold: {td} days")
    print(f"  Permutations:       {nperm}")

    def knox_count(lat_arr, lon_arr, onset_arr):
        count = 0
        for i in range(len(lat_arr)):
            for j in range(i+1, len(lat_arr)):
                if _haversine(lat_arr[i],lon_arr[i],lat_arr[j],lon_arr[j]) <= sd:
                    if abs((onset_arr[i]-onset_arr[j])/np.timedelta64(1,'D')) <= td:
                        count += 1
        return count

    observed = knox_count(lats, lons, onsets)
    print(f"\n  Observed space-time pairs: {observed}")
    print(f"  Running {nperm} permutations...", flush=True)

    np.random.seed(42)
    perm_counts = []
    for p in range(nperm):
        shuf = onsets.copy(); np.random.shuffle(shuf)
        perm_counts.append(knox_count(lats, lons, shuf))
        if (p+1) % 200 == 0:
            print(f"    {p+1}/{nperm} complete...")

    perm = np.array(perm_counts)
    expected  = perm.mean()
    knox_r    = observed / expected if expected > 0 else float('nan')
    p_value   = ((perm >= observed).sum() + 1) / (nperm + 1)  # +1: the observed arrangement counts as one permutation, so p is never 0

    print(f"\n  {'─'*55}")
    print(f"  KNOX TEST RESULTS")
    print(f"  {'─'*55}")
    print(f"  Observed pairs:   {observed}")
    print(f"  Expected (mean):  {expected:.2f}  ± {perm.std():.2f} SD")
    print(f"  Knox ratio:       {knox_r:.3f}  (observed / expected)")
    print(f"  p-value:          {p_value:.4f}  ({nperm} Monte Carlo permutations)")

    if p_value < 0.05 and knox_r > 1:
        print(f"\n  → SIGNIFICANT space-time clustering (p={p_value:.4f})")
        print(f"    Cases within {sd:,.0f}m cluster within {td}d more than chance.")
        print(f"    Consider: person-to-person transmission OR time-limited common source.")
    elif p_value >= 0.05:
        print(f"\n  → No significant space-time clustering (p={p_value:.4f})")
        print(f"    Timing not correlated with proximity — environmental/common source likely.")
    else:
        print(f"\n  → Knox ratio < 1: cases close in space tend to be distant in time.")

    # Sensitivity table
    print(f"\n  Threshold sensitivity (observed pair counts):")
    print(f"  {'Spatial':>10} {'Temporal':>10} {'Pairs':>8}")
    for sd2 in [sd*0.5, sd, sd*2]:
        for td2 in [max(1,td//2), td, td*2]:
            c = knox_count(lats, lons, onsets) if sd2==sd and td2==td else knox_count(lats, lons, onsets)
            # Re-use observed for exact thresholds; compute others
            if sd2 != sd or td2 != td:
                c = sum(1 for i in range(n) for j in range(i+1,n)
                        if _haversine(lats[i],lons[i],lats[j],lons[j]) <= sd2
                        and abs((onsets[i]-onsets[j])/np.timedelta64(1,'D')) <= td2)
            print(f"  {sd2:>10,.0f} {td2:>10.1f} {c:>8d}")

    out_base = (args.output or args.input.replace('.csv','_spacetime')).replace('.html','')
    result = {'n_cases':n,'spatial_threshold_m':sd,'temporal_threshold_days':td,
              'observed_pairs':observed,'expected_pairs':round(expected,2),
              'knox_ratio':round(knox_r,4),'p_value':p_value,'n_permutations':nperm,
              'significant': bool(p_value < 0.05 and knox_r > 1)}
    with open(out_base+'_knox.json','w') as f:
        json.dump(result, f, indent=2)
    pd.DataFrame({'permutation':range(nperm),'count':perm_counts}).to_csv(
        out_base+'_knox_perm.csv', index=False)
    print(f"\n  Results JSON: {out_base}_knox.json")
    print(f"  Permutation CSV: {out_base}_knox_perm.csv")

# ── CLI ───────────────────────────────────────────────────────────────────────

def main():
    p = argparse.ArgumentParser(description='Field Epi GIS Analysis Module', epilog=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--mode', required=True,
                   choices=['geocode','spotmap','tract_join','admin_join','buffer','cluster','spacetime'])
    p.add_argument('--input',   required=True)
    p.add_argument('--output',  default=None)
    p.add_argument('--lat-col',   default='Latitude')
    p.add_argument('--lon-col',   default='Longitude')
    p.add_argument('--class-col', default='Classification')
    p.add_argument('--onset-col', default='Onset_Date')
    p.add_argument('--geocoder',  default='census', choices=['census','nominatim'])
    p.add_argument('--address-col', default='Address')
    p.add_argument('--city-col',    default='City')
    p.add_argument('--state-col',   default='State')
    p.add_argument('--zip-col',     default='ZIP')
    p.add_argument('--country',     default=None)
    p.add_argument('--state-fips',  type=int, default=None)
    p.add_argument('--denominator-source', default='none', choices=['census','none'])
    p.add_argument('--census-key', default=None, help='free Census API key for --denominator-source census (or set CENSUS_API_KEY)')
    p.add_argument('--population-file', default=None, help='tract_join: CSV with columns GEOID, population (alternative to the Census API)')
    p.add_argument('--country-code', default=None)
    p.add_argument('--admin-level',  type=int, default=2, choices=[1,2])
    p.add_argument('--boundary-file', default=None)
    p.add_argument('--source-lat',   type=float, default=None)
    p.add_argument('--source-lon',   type=float, default=None)
    p.add_argument('--radius-m',     type=float, default=500)
    p.add_argument('--grid-size-m',  type=float, default=500)
    p.add_argument('--spatial-threshold-m',    type=float, default=500)
    p.add_argument('--temporal-threshold-days', type=float, default=3)
    p.add_argument('--permutations', type=int, default=999)
    p.add_argument('--popup-cols', default=None,
                   help='spotmap: comma-separated columns to show in marker popups (default: case ID only)')

    args = p.parse_args()
    {'geocode':run_geocode,'spotmap':run_spotmap,'tract_join':run_tract_join,
     'admin_join':run_admin_join,'buffer':run_buffer,'cluster':run_cluster,
     'spacetime':run_spacetime}[args.mode](args)

if __name__ == '__main__':
    main()
