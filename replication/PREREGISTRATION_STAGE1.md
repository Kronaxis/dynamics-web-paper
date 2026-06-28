# Pre registration — Stage 1 (powered confirmation): character to conversion

**Confirmatory study.** This is the powered replication of the pilot pre registered at osf.io/fcjt8.
The pilot (n = 39) found the predicted effect in the predicted direction, under powered; this study is
designed to confirm it at conventional significance. Registered before Stage 1 data collection.

## 1. What this confirms

The pilot returned a positive, directionally consistent result: pages whose character matched the
reader's disposition converted higher than mismatched ones, with the effect concentrated in the
sub perceptual axes (depth, stance, candour) rather than the loud commercial axes. It was under powered
(no test below the 0.05 threshold). Stage 1 powers that test.

## 2. Hypotheses (directional, one sided — direction fixed by the pilot)

- **H1 (primary).** Higher alignment between disposition and a page's measured character raises the
  probability of the consequential choice. Predicted positive on `align_full`.
- **H3 (primary).** The sub perceptual axes carry the effect: `align_subtle` is positive; reported
  against `align_loud`. This is the pilot's standout signal and the study's main confirmatory target.
- **H2b (secondary).** Perceived quality rises with alignment, facts held constant.
- **H2 (exploratory at this N).** The alignment x disposition crossover; not powered here, carried to a
  later, larger stage.

## 3. Sample size and power

N = 120 participants. A simulation power analysis on the pilot effect size gives ~88% power to confirm
the sub perceptual effect (H3) at one sided p < 0.05. Soft launched: the first 10 are verified on the
live data (manipulation checks, attention, no nulls) before the remaining 110 release.

## 4. Design, materials, analysis — unchanged from the pilot except the fixes below

Eight neutral offers, twelve L12 orthogonal variants each, facts fixed within offer, character read by
the DYNAMICS-WEB teacher (measured vectors used, not intended patterns). Alignment = dot(standardised
disposition, measured axis vector). One trial per offer, matched/mismatched alternating. Outcome: binary
choice. Model: logistic GEE clustered by participant, offer fixed effect, reading time covariate, fixed
in advance as `conversion_analysis.py`.

## 5. Deviations from the pilot, corrected here (disclosed)

1. **Stimulus fact equivalence is now enforced.** Three pilot offers omitted the price in some variants.
   All eight offers now state the identical factual core in every variant, verified by an automated
   stimulus validity gate that blocks launch on any within offer fact drift.
2. **The facts probe is reworded** from a cross page comparison (uninformative when each participant sees
   eight different products) to a per page completeness check.
3. **Per axis manipulation check.** Any axis whose high minus low separation falls below 0.08 in the
   measured stimuli is reported and dropped from that axis's alignment (candour separates on five of
   eight offers; the others are dropped for candour, retained for the axes that do separate).

## 6. Exclusions (pre specified)

Participants failing the instructed response attention check (`passed_attention = false`); incompletes.

## 7. Falsification

A null or negative `align_subtle` in the powered sample falsifies the central H3 claim. A null
`align_full` falsifies H1.
