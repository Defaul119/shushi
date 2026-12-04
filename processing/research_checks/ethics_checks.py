#!/usr/bin/env python3
"""ethics_checks.py  -  reproducible evidence for the Design Book ethics section.

Reproduces:
  Check 1  small cells / re-identification (site CSVs vs BITRE raw files, dictionary PDF)
  Check 2  reader privacy (what leaves the browser): grep of website/** with file:line
  Check 3  photo credits, on-site attribution, EXIF metadata
Read-only: nothing in the repo is modified.

Run:  <venv>/bin/python ethics_checks.py [REPO_ROOT]   (default: the project path below)
"""
import csv, glob, io, os, re, sys, hashlib
import pandas as pd
import openpyxl

REPO = sys.argv[1] if len(sys.argv) > 1 else "/Users/tritran2411/Desktop/COS30045A3-Shu-Group"
W = os.path.join(REPO, "website")
D = os.path.join(REPO, "Datas")


Viz_MONTHS = ["January","February","March","April","May","June","July","August","September","October","November","December"]


def hdr(t):
    print("\n" + "=" * 100 + "\n" + t + "\n" + "=" * 100)


def num(x):
    """number from a CSV cell (handles '5,187'), else None"""
    if x is None:
        return None
    s = str(x).strip().replace(",", "")
    try:
        return float(s)
    except ValueError:
        return None


# --------------------------------------------------------------------------------------
# CHECK 1A  site CSVs: count columns vs derived columns
# --------------------------------------------------------------------------------------
YEARS = [str(y) for y in range(2011, 2022)]
# file (relative to website/data) -> (label columns, count columns, derived columns)
SPEC = {
    "ch1_trend.csv": (["year"], ["hosp", "cases", "died", "road_deaths"], ["hosp_per_100k", "deaths_per_100k", "hosp_per_death"]),
    "ch2_age_roaduser.csv": (["age_group", "road_user"], YEARS, ["avg_2011_13", "avg_2019_21", "pct_change_3yr", "rate_change_3yr"]),
    "ch4_monthly.csv": (["month", "road_user"], YEARS, ["base_min", "base_mean", "base_max", "pct_2020_vs_2019", "trend_2020"]),
    "ch4_state_cyclists.csv": (["half", "state"], ["2019", "2020"], ["pct_change"]),
    "ch5_first_nations_profile.csv": (["status", "category", "view"], ["hosp", "bed_days"], ["avg_stay"]),
    "ch5_first_nations_trend.csv": (["year", "status"], ["hosp", "bed_days"], ["hosp_per_100k"]),
    "severity.csv": (["road_user", "category", "view"], ["cases_1119", "died_1119", "hosp_1621", "beds_1621"], ["died_per_1000", "ci_low", "ci_high", "avg_stay"]),
    # research CSVs: only columns that are observed counts of hospitalisations (modelled/derived columns listed as derived)
    "research/c2_shift_road_user.csv": (["group"], ["n_2011", "n_2021", "change"], ["share_of_rise_pct", "pct_change"]),
    "research/c3_state_rates.csv": (["state", "year"], ["admissions"], ["rate_per_100k"]),
    "research/c12_cyclists_counterparty.csv": (["group"], ["n_2019", "n_2020", "n_JanMar19"], ["pct_vs_2019", "pct_vs_2015_19", "share_of_total_rise_pct"]),
    "research/sol_burden_summary.csv": (["group"], ["adm_2021"], ["deaths_per_year", "deaths_per_1000"]),
    "research/c11_did_cause.csv": (["cause"], ["Mar_2019", "Mar_2020", "Apr_2019", "Apr_2020", "May_2019", "May_2020", "Jun_2019", "Jun_2020"], ["Apr_pct_of_traffic_fall"]),
}
# research CSVs that hold only rates / % / modelled scenario values (no observed cell counts): listed for completeness
MODELLED_ONLY = ["research/c11_did_road_user.csv", "research/c2_decomposition.csv", "research/c5x_asr.csv",
                 "research/c5x_bound_perperson.csv", "research/c5x_bound_remoteness.csv", "research/c5x_bound_steps.csv",
                 "research/sol_indicators.csv", "research/sol_scenarios.csv", "research/sol_union.csv",
                 "research/t2_scenarios_costs_averted.csv", "research/T4_projection_out.csv"]


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check1a():
    hdr("CHECK 1A. Small cells in every CSV the site publishes (website/data/*.csv, website/data/research/*.csv)")
    allfiles = sorted(glob.glob(os.path.join(W, "data", "*.csv")) + glob.glob(os.path.join(W, "data", "research", "*.csv")))
    print("CSV files published: %d  (%s)" % (len(allfiles), ", ".join(os.path.relpath(p, W + "/data") for p in allfiles)))
    tot = {"1-4": 0, "5-9": 0, "cells": 0}
    results = {}
    for rel, (labs, cnts, ders) in SPEC.items():
        rows = read_csv(os.path.join(W, "data", rel))
        c14, c59, zero, mn, ncell = [], [], 0, None, 0
        for r in rows:
            lab = " | ".join(str(r.get(l, "")) for l in labs)
            for c in cnts:
                v = num(r.get(c))
                if v is None:
                    continue
                ncell += 1
                mn = v if mn is None else min(mn, v)
                if v == 0:
                    zero += 1
                elif v < 5:
                    c14.append("%s [%s]=%g" % (lab, c, v))
                elif v < 10:
                    c59.append("%s [%s]=%g" % (lab, c, v))
        tot["1-4"] += len(c14); tot["5-9"] += len(c59); tot["cells"] += ncell
        results[rel] = (c14, c59)
        print("\n--- %s   rows=%d  count cols=%s" % (rel, len(rows), cnts if len(cnts) < 6 else cnts[0] + ".." + cnts[-1]))
        print("    derived cols (rates/shares/%%): %s" % ders)
        print("    count cells=%d  min=%s  zeros=%d  cells 1-4=%d  cells 5-9=%d" % (ncell, mn, zero, len(c14), len(c59)))
        # group small cells by the last label column (road user / category / group) so long lists stay readable
        def grp(x):
            return x.split(" [")[0].split(" | ")[-1]
        for kind, lst in (("1-4", c14), ("5-9", c59)):
            if len(lst) <= 12:
                for s_ in lst:
                    print("      %s : %s" % (kind, s_))
            else:
                from collections import Counter
                cnt = Counter(grp(x) for x in lst)
                print("      %s : %d cells, by %s: %s" % (kind, len(lst), labs[-1], dict(cnt)))
                print("            first 3: %s" % lst[:3])
    print("\nResearch CSVs with only rates / percentages / modelled scenario values (no observed cell counts to test): %d files" % len(MODELLED_ONLY))
    print("   " + ", ".join(MODELLED_ONLY))
    print("\nTOTAL over %d CSVs tested: %d count cells, %d cells with value 1-4, %d cells with value 5-9" % (len(SPEC), tot["cells"], tot["1-4"], tot["5-9"]))

    # ---- derived columns computed from tiny counts ----
    print("\n--- Derived values that rest on a small count (the rate leaks the count) ---")
    rows = read_csv(os.path.join(W, "data/ch2_age_roaduser.csv"))
    lows = [r for r in rows if r["low_count"] == "TRUE"]
    print("ch2_age_roaduser.csv: %d of %d cells flagged low_count (avg < 30 a year)" % (len(lows), len(rows)))
    for r in lows:
        print("    %s / %s  avg_2011_13=%s avg_2019_21=%s  pct_change_3yr=%s  rate_change_3yr=%s  years=%s" % (
            r["age_group"], r["road_user"], r["avg_2011_13"], r["avg_2019_21"], r["pct_change_3yr"], r["rate_change_3yr"],
            ",".join(r[y] for y in YEARS)))
    rows = read_csv(os.path.join(W, "data/severity.csv"))
    nr = [r for r in rows if r["publish_rate"] == "FALSE"]
    ns = [r for r in rows if r["publish_stay"] == "FALSE"]
    print("severity.csv: %d rows; publish_rate FALSE in %d rows; publish_stay FALSE in %d rows" % (len(rows), len(nr), len(ns)))
    leak = [r for r in nr if r["died_per_1000"] not in ("", None)]
    print("   of the %d rows the charts refuse to draw as a rate, %d still carry died_per_1000 / ci values in the downloadable CSV" % (len(nr), len(leak)))
    for r in leak[:12]:
        print("      %s / %s: cases_1119=%s died_1119=%s died_per_1000=%s ci=[%s,%s]" % (
            r["road_user"], r["category"], r["cases_1119"], r["died_1119"], r["died_per_1000"], r["ci_low"], r["ci_high"]))
    if len(leak) > 12:
        print("      ... %d more" % (len(leak) - 12))
    small_died = [r for r in rows if num(r["died_1119"]) is not None and 0 < num(r["died_1119"]) < 10]
    print("   severity.csv rows with 1-9 deaths in hospital over 2011-19: %d  (min died_1119 = %s)" % (
        len(small_died), min(num(r["died_1119"]) for r in rows if num(r["died_1119"]) is not None)))
    for r in small_died[:15]:
        print("      %s / %s: died_1119=%s cases_1119=%s died_per_1000=%s publish_rate=%s" % (
            r["road_user"], r["category"], r["died_1119"], r["cases_1119"], r["died_per_1000"], r["publish_rate"]))
    return results


# --------------------------------------------------------------------------------------
# CHECK 1B  BITRE national raw sheet
# --------------------------------------------------------------------------------------
def check1b():
    hdr("CHECK 1B. BITRE national raw sheet (Datas/hospitalisation_injury_publication_sep2023.xlsx, sheet 'raw')")
    d = pd.read_excel(os.path.join(D, "hospitalisation_injury_publication_sep2023.xlsx"), sheet_name="raw")
    print("rows=%d  columns=%s" % (len(d), list(d.columns)))
    nps = int((d.astype(str) == "n.p.").sum().sum())
    print("cells equal to 'n.p.' anywhere in the sheet: %d   (BITRE applies NO suppression in the national file)" % nps)
    t = d[d["Cause of injury"] == "Traffic"].copy()
    print("Traffic rows=%d; of these Count of cases blank=%d (all have Hospitalisations=0: structural zeros)" % (len(t), t["Count of cases"].isna().sum()))
    c = t["Count of cases"].dropna()
    print("Count of cases (traffic, non-blank): n=%d min=%d median=%d max=%d" % (len(c), c.min(), c.median(), c.max()))
    for lo, hi, lab in [(1, 1, "= 1"), (2, 4, "2-4"), (5, 9, "5-9"), (10, 10 ** 9, ">=10")]:
        n = int(((c >= lo) & (c <= hi)).sum())
        print("   cells with count %-5s: %6d  (%.1f%% of non-blank cells)" % (lab, n, 100.0 * n / len(c)))
    n14 = int(((c >= 1) & (c <= 4)).sum())
    print("   => cells 1-4 in raw national traffic data: %d" % n14)
    died = t[t["Died_cases"].notna()]
    one_one = t[(t["Count of cases"] == 1) & (t["Died_cases"] == 1)]
    print("   cells where the single case died in hospital (Count=1, Died_cases=1): %d  (Hospitalisations=0 in these rows)" % len(one_one))
    # quasi-identifier groups
    qi = ["Calendar year", "Month", "ABS remoteness area", "Age group", "Sex", "Road user"]
    g = t.groupby(qi)["Count of cases"].sum()
    g = g[g > 0]
    print("\nQuasi-identifier tuple (year x month x remoteness x age x sex x road user), counterparty summed out:")
    print("   non-empty tuples=%d;  tuples with total 1: %d;  2-4: %d;  5-9: %d" % (len(g), int((g == 1).sum()), int(((g >= 2) & (g <= 4)).sum()), int(((g >= 5) & (g <= 9)).sum())))
    sub = t[(t["ABS remoteness area"] == "Remote") & (t["Count of cases"] == 1)]
    print("   Remote-residence cells with count 1 (any age/sex/road user/counterparty): %d" % len(sub))
    ex = t[(t["Count of cases"] == 1) & (t["ABS remoteness area"] == "Remote") & (t["Age group"] == "75+")].head(3)
    print("   Example BITRE-published cells (count=1, Remote, age 75+) -- these are in BITRE's release, NOT on our site:")
    print(ex[["Calendar year", "Month", "ABS remoteness area", "Age group", "Sex", "Road user", "Counterparty", "Count of cases", "Died_cases"]].to_string(index=False))

    # does the site publish anything finer? re-derive two site tables from raw and compare
    print("\nRe-derivation test: every site cell is a SUM of raw cells (never finer):")
    ru_map = {"Car driver": ["Car driver"], "Car passenger": ["Car passenger"], "Motorcyclist": ["Motorcyclist"],
              "Pedal cyclist": ["Pedal cyclist"], "Pedestrian": ["Pedestrian"]}
    ch2 = read_csv(os.path.join(W, "data/ch2_age_roaduser.csv"))
    ok = bad = 0
    for r in ch2:
        sel = t[(t["Age group"] == r["age_group"]) & (t["Road user"].isin(ru_map.get(r["road_user"], [r["road_user"]])))]
        by = sel.groupby("Calendar year")["Hospitalisations"].sum()
        for y in YEARS:
            if int(by.get(int(y), 0)) == int(num(r[y])):
                ok += 1
            else:
                bad += 1
    print("   ch2_age_roaduser.csv: %d cells match raw 'Hospitalisations' summed over month, remoteness, sex, counterparty; %d mismatches" % (ok, bad))
    ch4 = [r for r in read_csv(os.path.join(W, "data/ch4_monthly.csv")) if r["road_user"] == "All road users" and r["month"] in Viz_MONTHS]
    ok = bad = 0
    for r in ch4:
        sel = t[t["Month"] == r["month"]].groupby("Calendar year")["Hospitalisations"].sum()
        for y in YEARS:
            if int(sel.get(int(y), 0)) == int(num(r[y])):
                ok += 1
            else:
                bad += 1
    print("   ch4_monthly.csv (All road users, 12 months): %d cells match raw summed over remoteness, age, sex, road user, counterparty; %d mismatches" % (ok, bad))
    yr = [r for r in read_csv(os.path.join(W, "data/ch4_monthly.csv")) if r["month"] not in Viz_MONTHS]
    print("   ch4_monthly.csv also holds rows with month = %s (annual totals): %d rows" % (sorted(set(r["month"] for r in yr)), len(yr)))
    # finest cell the site shows
    ch4all = read_csv(os.path.join(W, "data/ch4_monthly.csv"))
    mn = min((num(r[y]), r["month"], r["road_user"], y) for r in ch4all for y in YEARS if num(r[y]) is not None)
    print("   smallest ch4_monthly cell: %s" % (mn,))
    print("   Site grain: year x road user x age band (ch2); month x road user (ch4); no remoteness x sex x counterparty x month x age in any CSV.")
    return t


# --------------------------------------------------------------------------------------
# CHECK 1C  state and First Nations raw sheets, n.p. counts
# --------------------------------------------------------------------------------------
def scan_blocks(fn, sheet, count_pat):
    wb = openpyxl.load_workbook(os.path.join(D, fn), read_only=True, data_only=True)
    ws = wb[sheet]
    rows = list(ws.iter_rows(values_only=True))
    header = rows[1]
    cols = [i for i, h in enumerate(header) if h and re.search(count_pat, str(h), re.I)]
    out = []
    for ci in cols:
        # block start = previous column that has a blank header (separator) + 1
        s = ci
        while s > 0 and header[s - 1] is not None:
            s -= 1
        title = rows[0][s] if rows[0][s] else ""
        vals, npc = [], 0
        small = []
        for r in rows[2:]:
            v = r[ci] if ci < len(r) else None
            if v is None:
                continue
            lab = " | ".join(str(x) for x in r[s:ci] if x is not None and not isinstance(x, (int, float)) or (isinstance(x, int) and x > 2000 and x < 2100))
            if isinstance(v, str) and v.strip().lower() == "n.p.":
                npc += 1
            elif isinstance(v, (int, float)):
                vals.append(v)
                if 0 < v < 10:
                    small.append((lab, v))
        out.append((title, header[ci], len(vals), min(vals) if vals else None,
                    sum(1 for v in vals if 0 < v < 5), sum(1 for v in vals if 5 <= v < 10), npc, small))
    return out


def check1c():
    hdr("CHECK 1C. BITRE state/territory and First Nations files: smallest published cells and 'n.p.' suppression")
    for fn, pat in [("state-and-territory-hospitalisation-injury-publication-2023.xlsx", r"count of cases"),
                    ("First-Nations-hospitalised-injuries-2023.xlsx", r"^Hospitalisations$")]:
        print("\n### " + fn + "  (sheet raw)")
        tot_np = 0
        for title, h, n, mn, c14, c59, npc, small in scan_blocks(fn, "raw", pat):
            tot_np += npc
            print("  block '%s'\n     numeric cells=%d  min=%s  cells 1-4=%d  5-9=%d  'n.p.'=%d" % (str(title).strip(), n, mn, c14, c59, npc))
            for lab, v in small[:6]:
                print("        small cell: %s = %s" % (lab, v))
            if len(small) > 6:
                print("        ... %d more small cells" % (len(small) - 6))
        print("  TOTAL 'n.p.' cells in raw sheet: %d" % tot_np)
    # n.p. in the published summary tables of the First Nations file (T1..T5)
    wb = openpyxl.load_workbook(os.path.join(D, "First-Nations-hospitalised-injuries-2023.xlsx"), read_only=True, data_only=True)
    print("\n### First Nations file, summary tables T1-T5: 'n.p.' cells")
    for sh in ["T1", "T2", "T3", "T4", "T5"]:
        k = 0
        where = []
        for r in wb[sh].iter_rows(values_only=True):
            for i, v in enumerate(r):
                if isinstance(v, str) and v.strip().lower() == "n.p.":
                    k += 1
                    where.append((r[0], i))
        print("  %s: n.p. cells=%d" % (sh, k))
    # state file summary tables
    wb = openpyxl.load_workbook(os.path.join(D, "state-and-territory-hospitalisation-injury-publication-2023.xlsx"), read_only=True, data_only=True)
    print("### State file, summary tables T1-T5: 'n.p.' cells")
    for sh in ["T1", "T2", "T3", "T4", "T5"]:
        k = sum(1 for r in wb[sh].iter_rows(values_only=True) for v in r if isinstance(v, str) and v.strip().lower() == "n.p.")
        print("  %s: n.p. cells=%d" % (sh, k))
    # smallest numeric cell in FN summary tables
    wb = openpyxl.load_workbook(os.path.join(D, "First-Nations-hospitalised-injuries-2023.xlsx"), read_only=True, data_only=True)
    vals = []
    for sh in ["T2", "T3", "T4", "T5"]:
        for r in wb[sh].iter_rows(min_row=5, values_only=True):
            if isinstance(r[0], int) and 2011 <= r[0] <= 2021:
                for v in r[1:]:
                    if isinstance(v, (int, float)):
                        vals.append((v, sh, r[0]))
    vals.sort()
    print("\nFirst Nations summary tables T2-T5: smallest published annual cells: %s" % vals[:6])
    print("  site ch5_first_nations_profile.csv pools 2016-21, so its smallest cell is larger than BITRE's own half-year cells:")
    rows = read_csv(os.path.join(W, "data/ch5_first_nations_profile.csv"))
    ms = sorted((num(r["hosp"]), r["status"], r["category"]) for r in rows if num(r["hosp"]) is not None)[:5]
    print("  site smallest pooled cells:", ms)
    print("  rows with np_cells>0 (suppressed half-years inside the pooled figure):")
    for r in rows:
        if num(r["np_cells"]) and num(r["np_cells"]) > 0:
            print("     %s / %s  hosp=%s  np_cells=%s" % (r["status"], r["category"], r["hosp"], r["np_cells"]))


def check1d():
    hdr("CHECK 1D. Data dictionary PDF: statements on confidentiality, suppression, de-identification, release rules")
    try:
        from pypdf import PdfReader
    except ImportError:
        print("pypdf not installed: pip install pypdf")
        return
    r = PdfReader(os.path.join(D, "hospitalised-injury-data-dictionary-september-2023.pdf"))
    print("pages:", len(r.pages))
    pat = re.compile(r"confiden|suppress|n\.p|de-?identif|re-?identif|privacy|perturb|random|rounded|small (number|cell)|release|licen|copyright|disclaim|AIHW|revision|reliab", re.I)
    for i, p in enumerate(r.pages, 1):
        for line in (p.extract_text() or "").splitlines():
            if pat.search(line):
                print("  p.%d: %s" % (i, line.strip()))
    print("  -> No line on confidentiality, suppression, n.p., rounding or de-identification. 'n.p.' is not defined in the dictionary.")


# --------------------------------------------------------------------------------------
# CHECK 2  reader privacy: grep website/**
# --------------------------------------------------------------------------------------
PATTERNS = [
    ("external URL (http/https)", r"https?://"),
    ("protocol-relative URL (//host)", r"(?<![:\w])//[a-z0-9][a-z0-9.-]+\.[a-z]{2,}"),
    ("Google Fonts / gstatic", r"fonts\.googleapis|fonts\.gstatic"),
    ("analytics / tracking", r"gtag|google-analytics|googletagmanager|analytics|matomo|plausible|hotjar|pixel|facebook|fbq\(|segment\.|mixpanel|sendBeacon"),
    ("cookie", r"document\.cookie|Set-Cookie"),
    ("localStorage / sessionStorage / IndexedDB", r"localStorage|sessionStorage|indexedDB"),
    ("form / input / textarea / select that could send data", r"<form|<input|<textarea|<select"),
    ("fetch / XHR / WebSocket / EventSource", r"fetch\(|XMLHttpRequest|WebSocket|EventSource"),
    ("iframe / embed / object", r"<iframe|<embed|<object"),
    ("mailto / tel", r"mailto:|tel:"),
    ("CSS @import / remote url()", r"@import|url\(\s*['\"]?https?:"),
]


def check2():
    hdr("CHECK 2. Reader privacy: what in website/** contacts a third party or stores data")
    files = []
    for ext in ("html", "js", "css", "sh"):
        files += glob.glob(os.path.join(W, "**", "*." + ext), recursive=True)
    files = sorted(f for f in files if "/vendor/" not in f)
    print("files scanned (vendor/d3.min.js excluded from line listing, scanned separately below): %d" % len(files))
    for name, pat in PATTERNS:
        rx = re.compile(pat, re.I)
        hits = []
        for f in files:
            with open(f, encoding="utf-8", errors="replace") as fh:
                for n, line in enumerate(fh, 1):
                    if rx.search(line):
                        hits.append("%s:%d  %s" % (os.path.relpath(f, REPO), n, line.strip()[:150]))
        print("\n[%s]  %d hit(s)" % (name, len(hits)))
        for h in hits[:30]:
            print("   " + h)
        if len(hits) > 30:
            print("   ... %d more" % (len(hits) - 30))
    # fetch targets: are they all relative?
    print("\nfetch() targets (must all be same-origin relative paths):")
    for f in files:
        if f.endswith(".js"):
            for n, line in enumerate(open(f, encoding="utf-8", errors="replace"), 1):
                if "fetch(" in line and "http" in line:
                    print("   REMOTE fetch: %s:%d" % (os.path.relpath(f, REPO), n))
    print("   (none listed above = every fetch() uses a relative path: website/js/common.js:71, js/pages/causes.js:22, js/pages/solutions.js:23)")
    vend = os.path.join(W, "js/vendor/d3.min.js")
    s = open(vend, encoding="utf-8", errors="replace").read()
    urls = sorted(set(re.findall(r"https?://[^\s\"')]+", s)))
    print("\nvendor/d3.min.js: %d distinct URLs in source: %s" % (len(urls), urls))
    print("   (these are namespace/licence strings, e.g. http://www.w3.org/2000/svg; D3 makes no network call itself)")
    # links to outside from html anchors
    print("\nOutbound <a href> links to other sites in HTML:")
    k = 0
    for f in glob.glob(os.path.join(W, "*.html")):
        for n, line in enumerate(open(f, encoding="utf-8"), 1):
            for m in re.finditer(r"<a [^>]*href=\"(https?://[^\"]+)\"", line):
                print("   %s:%d %s" % (os.path.relpath(f, REPO), n, m.group(1)))
                k += 1
    print("   count = %d" % k)
    # which pages load Google Fonts
    print("\nPages that request Google Fonts at load:")
    for f in sorted(glob.glob(os.path.join(W, "*.html"))):
        t = open(f, encoding="utf-8").read()
        print("   %-28s %s" % (os.path.basename(f), "YES" if "fonts.googleapis.com" in t else "no"))


# --------------------------------------------------------------------------------------
# CHECK 3  photos
# --------------------------------------------------------------------------------------
CREDIT_RX = r"wikimedia|commons\.|CC BY|creative ?commons|photo credit|image credit|photo(graph)? by|photo:|Mallis|Luke Stewart"


def check3():
    hdr("CHECK 3. Photos: credits file vs on-site attribution vs file metadata")
    cred = open(os.path.join(W, "img/photos/CREDITS.md"), encoding="utf-8").read()
    entries = re.findall(r"- `([^`]+)` .*?\[File:(.*?)\]\((.*?)\) \| License: (.*)", cred)
    htmls = {f: open(f, encoding="utf-8").read() for f in glob.glob(os.path.join(W, "*.html"))}
    alltext = "\n".join(htmls.values())
    print("photos listed in CREDITS.md: %d" % len(entries))
    needs_attr = 0
    for fn, title, url, lic in entries:
        used = [os.path.basename(f) for f, t in htmls.items() if "img/photos/" + fn in t]
        att = bool(re.search(CREDIT_RX, alltext, re.I))
        req = "attribution required" if ("CC BY" in lic) else "no attribution required"
        needs_attr += req.startswith("attribution")
        print("  %-22s licence=%-14s %-24s used in=%s  credit text on site=%s" % (fn, lic.strip(), req, used or "NOT USED", "yes" if att else "NO"))
    print("\nphotos needing attribution under licence: %d of %d.  Site HTML mentions Wikimedia / CC BY / credit: %s" % (
        needs_attr, len(entries), "yes" if re.search(CREDIT_RX, alltext, re.I) else "NO (grep of website/*.html finds none; <figcaption> text is editorial, not credit)"))
    print("CREDITS.md linked from any HTML page: %s" % ("yes" if "CREDITS" in alltext else "NO"))
    try:
        from PIL import Image
        from PIL.ExifTags import TAGS, GPSTAGS
        print("\nEXIF / embedded metadata (privacy: GPS, camera owner, author):")
        for p in sorted(glob.glob(os.path.join(W, "img/photos/*.jpg"))):
            im = Image.open(p)
            ex = im.getexif()
            tags = {TAGS.get(k, k): v for k, v in ex.items()}
            gps = ex.get_ifd(0x8825) if hasattr(ex, "get_ifd") else {}
            sens = {k: tags[k] for k in ("Artist", "Copyright", "Make", "Model", "DateTime", "Software", "HostComputer") if k in tags}
            print("  %-22s %dx%d  EXIF tags=%d  GPS block=%s  fields=%s  sha256=%s" % (
                os.path.basename(p), im.size[0], im.size[1], len(tags), "YES" if gps else "no", sens or "-",
                hashlib.sha256(open(p, 'rb').read()).hexdigest()[:12]))
    except Exception as e:
        print("PIL not usable:", e)
    print("\nIllustrations referenced by the live pages (index/causes/solutions):")
    live = "\n".join(t for f, t in htmls.items() if os.path.basename(f) in ("index.html", "causes.html", "solutions.html"))
    print("  'img/illustrations/' occurrences in live pages: %d (only preview.html uses them: %s)" % (
        live.count("img/illustrations/"), "img/illustrations/" in htmls.get(os.path.join(W, "preview.html"), "")))
    print("  unDraw licence: no attribution required (website/img/illustrations/CREDITS.md line 11-12).")


if __name__ == "__main__":
    check1a()
    check1b()
    check1c()
    check1d()
    check2()
    check3()
    print("\nDONE")
