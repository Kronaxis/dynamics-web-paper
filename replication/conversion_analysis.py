#!/usr/bin/env python3
"""conversion_analysis.py — the pre-registered analysis for the character->conversion experiment.

Runs on the trial CSV the harness produces (one row per participant x trial). Tests, in order:
  H1  matching lifts conversion        : coefficient on `alignment` (one sided, predicted +)
  H2  it is a true crossover           : alignment x disposition interaction (rules out "one variant better")
  H3  the SUB-PERCEPTUAL axes convert  : H1 restricted to the subtle axes (depth, stance, candour)
  H2b perceived quality                : same model on the Likert quality outcome
Binary outcome -> logistic GEE clustered by participant (robust to within-person correlation), plus an
offer fixed effect. Reports OR + 95% CI + one sided p for the alignment term. Pre-register this file.

CSV columns (produced by the harness):
  participant, offer, run, choice(0/1), quality(1-7), reading_time,
  align_full, align_subtle, align_loud,         # dot(disposition, measured-axis-vector) per axis-set
  disposition_axis,                              # the reader's standardised score on the tested axis
  noticed_fact_diff(0/1)                         # equivalence guard

  python3 conversion_analysis.py trials.csv
"""
import sys, numpy as np, pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

def gee_logit(df, rhs, group="participant"):
    m = smf.gee(f"choice ~ {rhs}", group, data=df, family=sm.families.Binomial(),
                cov_struct=sm.cov_struct.Exchangeable()).fit()
    return m

def report(m, term, one_sided_dir=+1):
    b = m.params[term]; se = m.bse[term]; z = b/se
    import scipy.stats as st
    p2 = 2*(1-st.norm.cdf(abs(z)))
    p1 = p2/2 if (b*one_sided_dir) > 0 else 1-p2/2
    lo, hi = b-1.96*se, b+1.96*se
    print(f"  {term:22} OR={np.exp(b):.3f}  95% CI [{np.exp(lo):.3f},{np.exp(hi):.3f}]  one-sided p={p1:.4f}")
    return p1

def main():
    df = pd.read_csv(sys.argv[1] if len(sys.argv) > 1 else "trials.csv")
    # exclusions (pre-registered): comprehension/attention handled upstream; drop incompletes
    df = df.dropna(subset=["choice", "align_full", "disposition_axis", "offer"])
    print(f"n={len(df)} trials, {df.participant.nunique()} participants, {df.offer.nunique()} offers\n")

    print("=== H1: matching lifts conversion (alignment, predicted +) ===")
    m1 = gee_logit(df, "align_full + C(offer) + reading_time")
    report(m1, "align_full", +1)

    print("\n=== H2: true crossover (alignment x disposition interaction) ===")
    m2 = gee_logit(df, "align_full * disposition_axis + C(offer) + reading_time")
    report(m2, "align_full:disposition_axis", +1)

    print("\n=== H3: the SUB-PERCEPTUAL axes convert (subtle-axis alignment) ===")
    m3 = gee_logit(df, "align_subtle + align_loud + C(offer) + reading_time")
    report(m3, "align_subtle", +1)
    print("   (align_loud reported for contrast:)")
    report(m3, "align_loud", +1)

    if "quality" in df.columns and df.quality.notna().any():
        print("\n=== H2b: perceived quality (linear GEE, info held constant) ===")
        mq = smf.gee("quality ~ align_full + C(offer)", "participant", data=df.dropna(subset=["quality"]),
                     cov_struct=sm.cov_struct.Exchangeable()).fit()
        report(mq, "align_full", +1)

    if "noticed_fact_diff" in df.columns:
        rate = df.noticed_fact_diff.mean()
        print(f"\n=== equivalence guard: facts-noticed rate = {rate:.3f} "
              f"({'OK <0.1' if rate < 0.1 else 'WARN — conversion effect may be fact-confounded'}) ===")

if __name__ == "__main__":
    main()
