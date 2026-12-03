"""
Midterm pilot: Stack Overflow Developer Survey 2024 x GitHub Innovation Graph
Author: Maira Tanweer

Riskiest assumption under test:
    Survey respondents per country can be joined to GitHub developer counts per
    economy, and the survey covers countries evenly enough to quote
    country-level figures (e.g. AI adoption in Pakistan).

Usage:
    python pilot.py <raw_data_dir> <output_dir>

The raw_data_dir must contain:
    so_stackoverflow_survey_single_response.csv
    so_qname_levels_single_response_crosswalk.csv
    gh_developers.csv
"""
import hashlib
import json
import os
import sys
from datetime import datetime, timezone

import pandas as pd
import pycountry

GH_YEAR, GH_QUARTER = 2024, 2          # survey ran in May 2024 -> Q2 2024
MIN_ANSWERED = 8                       # responses with fewer answered fields are treated as abandoned
MIN_RESPONDENTS_TO_REPORT = 30         # below this a country-level percentage is not reported
COMP_CAP_USD = 2_000_000               # converted yearly comp above this is treated as implausible
AGE_MAX = {1: 24, 2: 34, 3: 44, 4: 54, 5: 64, 8: 17}  # upper bound of each age band (code -> years)

# Survey country names that pycountry cannot resolve on its own.
MANUAL_ISO2 = {
    "United Kingdom of Great Britain and Northern Ireland": "GB",
    "Russian Federation": "RU",
    "Iran, Islamic Republic of...": "IR",
    "Republic of Korea": "KR",
    "Republic of North Macedonia": "MK",
    "Venezuela, Bolivarian Republic of...": "VE",
    "Bolivia": "BO",
    "Hong Kong (S.A.R.)": "HK",
    "Taiwan": "TW",
    "Viet Nam": "VN",
    "Micronesia, Federated States of...": "FM",
    "Democratic Republic of the Congo": "CD",
    "Congo, Republic of the...": "CG",
    "Lao People's Democratic Republic": "LA",
    "Libyan Arab Jamahiriya": "LY",
    "Syrian Arab Republic": "SY",
    "United Republic of Tanzania": "TZ",
    "Republic of Moldova": "MD",
    "Democratic People's Republic of Korea": "KP",
    "Côte d'Ivoire": "CI",
    "Turkey": "TR",
    "Kosovo": "XK",
    "Palestine": "PS",
    "Cape Verde": "CV",
    "Swaziland": "SZ",
    "Nomadic": None,
}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def to_iso2(name):
    if pd.isna(name):
        return None
    if name in MANUAL_ISO2:
        return MANUAL_ISO2[name]
    try:
        return pycountry.countries.lookup(name).alpha_2
    except LookupError:
        try:
            return pycountry.countries.search_fuzzy(name)[0].alpha_2
        except LookupError:
            return None


def main(raw, out):
    os.makedirs(out, exist_ok=True)
    log = {"run_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"), "steps": {}}
    so_path = os.path.join(raw, "so_stackoverflow_survey_single_response.csv")
    cw_path = os.path.join(raw, "so_qname_levels_single_response_crosswalk.csv")
    gh_path = os.path.join(raw, "gh_developers.csv")

    # ---- 1. Ingest -------------------------------------------------------
    log["inputs"] = {p: {"sha256": sha256(p), "bytes": os.path.getsize(p)} for p in (so_path, cw_path, gh_path)}
    so = pd.read_csv(so_path)
    cw = pd.read_csv(cw_path)
    log["steps"]["ingest"] = {"survey_rows": len(so), "survey_cols": so.shape[1]}

    # ---- 2. Validate survey (flag, do not silently fix) -------------------
    answered = so.drop(columns=["response_id"]).notna().sum(axis=1)
    so["flag_abandoned"] = answered < MIN_ANSWERED
    so["flag_minor"] = so["age"].eq(8)
    so["flag_no_country"] = so["country"].isna()
    so["flag_years_impossible"] = so["years_code"] > so["age"].map(AGE_MAX)
    so["flag_pro_gt_total"] = so["years_code_pro"] > so["years_code"]
    so["flag_comp_implausible"] = (so["converted_comp_yearly"] > COMP_CAP_USD) | (so["comp_total"] > 1e12)
    # Added after the hand-read: likely monthly pay entered as yearly.
    so["flag_comp_suspect_monthly"] = (so["main_branch"].eq(1) & so["converted_comp_yearly"].lt(1000))
    # Added after the hand-read: currency rarely used by others in the same country.
    cur_code = so["currency"].str[:3]
    share = so.assign(cc=cur_code).groupby(["country", "cc"]).size() / so.groupby("country").size()
    so["flag_currency_mismatch"] = [
        (pd.notna(c) and pd.notna(k) and share.get((c, k), 0) < 0.02)
        for c, k in zip(so["country"], cur_code)]
    unlabeled = {}
    for q in cw.qname.unique():
        bad = set(so[q].dropna().astype(int)) - set(cw.loc[cw.qname == q, "level"])
        if bad:
            unlabeled[q] = sorted(bad)
    flags = [c for c in so.columns if c.startswith("flag_")]
    log["steps"]["validate"] = {c: int(so[c].sum()) for c in flags}
    log["steps"]["validate"]["codes_without_label"] = unlabeled

    # ---- 3. Clean, with every exclusion logged ----------------------------
    so["exclude_reason"] = None
    so.loc[so.flag_abandoned, "exclude_reason"] = "abandoned (<%d answers)" % MIN_ANSWERED
    so.loc[so.exclude_reason.isna() & so.flag_minor, "exclude_reason"] = "under 18 (privacy/consent)"
    so.loc[so.exclude_reason.isna() & so.flag_no_country, "exclude_reason"] = "no country"
    excluded = so[so.exclude_reason.notna()]
    kept = so[so.exclude_reason.isna()].copy()
    # Values that are impossible are blanked, not the whole response.
    comp_bad = kept.flag_comp_implausible | kept.flag_comp_suspect_monthly | kept.flag_currency_mismatch
    kept.loc[comp_bad, ["comp_total", "converted_comp_yearly"]] = pd.NA
    kept.loc[kept.flag_years_impossible | kept.flag_pro_gt_total, ["years_code", "years_code_pro"]] = pd.NA
    kept["currency"] = kept["currency"].str.replace("\t", " ", regex=False)

    age_lbl = cw[cw.qname == "age"].set_index("level")["label"]
    exc_log = (excluded.assign(age_band=excluded.age.map(age_lbl))
               .groupby(["exclude_reason", "age_band"]).size().rename("rows").reset_index())
    exc_log.to_csv(os.path.join(out, "exclusion_log.csv"), index=False)
    log["steps"]["clean"] = {"kept": len(kept), "excluded": len(excluded),
                             "excluded_by_reason": excluded.exclude_reason.value_counts().to_dict(),
                             "comp_values_blanked": int(comp_bad.sum()),
                             "years_values_blanked": int((kept.flag_years_impossible | kept.flag_pro_gt_total).sum())}

    # ---- 4. Map country names to ISO2 ------------------------------------
    names = pd.Series(kept.country.unique())
    mapping = {n: to_iso2(n) for n in names}
    unmatched = sorted(n for n, c in mapping.items() if c is None)
    kept["iso2"] = kept.country.map(mapping)
    log["steps"]["country_mapping"] = {"survey_countries": len(names),
                                       "manual_overrides_used": sum(n in MANUAL_ISO2 for n in names),
                                       "unmatched": unmatched,
                                       "respondents_unmatched": int(kept.iso2.isna().sum())}

    # ---- 5. GitHub developers: naive read vs correct read ----------------
    naive = pd.read_csv(gh_path)
    gh = pd.read_csv(gh_path, keep_default_na=False, na_values=[""])
    log["steps"]["github_read"] = {"naive_missing_iso2": int(naive.iso2_code.isna().sum()),
                                   "correct_missing_iso2": int(gh.iso2_code.isna().sum()),
                                   "note": "Default CSV reading turns Namibia's code 'NA' into a missing value."}
    gq = gh[(gh.year == GH_YEAR) & (gh.quarter == GH_QUARTER)]
    gq = gq[gq.iso2_code != "EU"]  # EU is an aggregate of member states; keeping it double counts
    log["steps"]["github_filter"] = {"quarter": f"{GH_YEAR}Q{GH_QUARTER}", "economies": len(gq),
                                     "dropped_aggregate": "EU"}

    # ---- 6. Join and measure coverage ------------------------------------
    resp = kept.dropna(subset=["iso2"]).groupby("iso2").size().rename("respondents")
    cov = gq.set_index("iso2_code")[["developers"]].join(resp, how="outer")
    cov["respondents"] = cov["respondents"].fillna(0).astype(int)
    cov["in_github"] = cov["developers"].notna()
    cov["per_100k_github_devs"] = (cov.respondents / cov.developers * 1e5).round(2)
    med = cov.loc[cov.in_github & (cov.respondents > 0), "per_100k_github_devs"].median()
    cov["coverage_vs_median"] = (cov.per_100k_github_devs / med).round(2)
    cov["reportable"] = cov.respondents >= MIN_RESPONDENTS_TO_REPORT
    cov["name"] = [getattr(pycountry.countries.get(alpha_2=c), "name", c) for c in cov.index]
    cov = cov.sort_values("developers", ascending=False)
    cov.index.name = "iso2"
    cov.to_csv(os.path.join(out, "coverage_by_country.csv"))

    gh_total = gq.developers.sum()
    rep = cov[cov.reportable & cov.in_github]
    log["steps"]["coverage"] = {
        "median_respondents_per_100k_github_devs": round(float(med), 2),
        "economies_in_github": int(cov.in_github.sum()),
        "economies_with_zero_respondents": int((cov.in_github & (cov.respondents == 0)).sum()),
        "economies_reportable": int(len(rep)),
        "share_of_github_devs_in_reportable_economies": round(float(rep.developers.sum() / gh_total), 3),
        "survey_countries_not_in_github": sorted(cov[~cov.in_github].index.tolist()),
    }

    # ---- 7. Write cleaned survey + manifest -------------------------------
    kept.drop(columns=flags + ["exclude_reason"]).to_csv(os.path.join(out, "so_survey_clean.csv"), index=False)
    with open(os.path.join(out, "run_log.json"), "w") as f:
        json.dump(log, f, indent=2, default=str)
    print(json.dumps(log["steps"], indent=2, default=str))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
