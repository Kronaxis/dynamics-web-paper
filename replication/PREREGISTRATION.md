# Pre registration: does the textual character of identical offers change conversion?

**Study**: DYNAMICS-WEB character to conversion experiment (pilot, N = 60).
**Design**: within participant, randomised, double blind to the manipulation. Pre registered before data collection.

## 1. Background and aim

Web content carries a measurable "character" on eight axes (rigour, depth, originality, candour, affect, commercial drive, stance, register), independent of its facts. This study tests whether matching the character of an offer to a reader's disposition changes a consequential choice, holding the facts of the offer constant. It is the behavioural test of the construct: not whether people can rate character (they cannot reliably, a separate finding), but whether character changes what they do.

## 2. Hypotheses

- **H1 (primary).** Higher alignment between a participant's disposition and a page's measured character raises the probability of the consequential choice (conversion). One sided, predicted positive, on the term `align_full`.
- **H2 (crossover).** The effect is a true crossover, not one variant being better for everyone: the `align_full x disposition` interaction is positive. This rules out a global "better variant" confound.
- **H3 (sub perceptual).** The subtle axes (depth, stance, candour) drive conversion: `align_subtle` is positive, reported alongside `align_loud` (commercial drive, affect, register) for contrast.
- **H2b (quality).** Perceived quality rises with alignment, with the facts held constant.

## 3. Design and materials

- **Offers.** Eight neutral subscription offers, each with a fixed factual core (price, contents, cadence) that never varies.
- **Variants.** Per offer, twelve blurbs generated to an L12 Plackett Burman orthogonal array over the six manipulated axes (commercial drive, affect, register, depth, stance, candour), each axis independently high or low. Facts are identical across all twelve; only character moves.
- **Alignment.** For a participant with standardised disposition preference vector **d** and a variant with measured character vector **v**, alignment = dot(**d**, **v**). `align_subtle` and `align_loud` restrict the dot product to the subtle and loud axis subsets.
- **Matched vs mismatched.** Per offer, the matched variant maximises alignment for that participant; the mismatched minimises it. Assignment alternates matched/mismatched across offers within participant.
- **Measured vectors.** Character is read by the DYNAMICS-WEB teacher from each variant's text (not the intended L12 pattern); the analysis uses these measured vectors, so the test is reproducible from the stimuli alone.

## 4. Procedure

Consent → disposition intake (six preference sliders) and one instructed response attention check → one trial per offer. Each trial: read the blurb, make one consequential choice (start a free trial / not for me), rate perceived quality (1 to 7), answer whether any factual difference was noticed. Debrief. About seven minutes.

## 5. Outcome and analysis

- **Primary outcome.** Binary choice (conversion) per trial.
- **Model.** Logistic GEE with an exchangeable working correlation clustered by participant, plus an offer fixed effect and reading time covariate. Reported: odds ratio, 95 percent CI, one sided p for the alignment term.
- **H2** adds the `align_full x disposition` interaction. **H3** fits `align_subtle + align_loud`. **H2b** fits a linear GEE on the 1 to 7 quality outcome.
- The analysis is fixed in advance as `conversion_analysis.py` (hash recorded with this registration).

## 6. Manipulation and equivalence checks (pre specified)

- **Axis separation.** Each manipulated axis must show a positive high minus low separation in the measured vectors (threshold 0.08); axes that fail are reported and excluded from the alignment for that axis.
- **Equivalence guard.** The facts noticed rate must be below 0.10. Above it, any conversion effect is treated as potentially fact confounded and reported as such.

## 7. Exclusions (pre specified)

- Participants who fail the instructed response attention check (`passed_attention = false`).
- Incomplete sessions.
- Trials are not dropped for the facts noticed probe; it is an equivalence guard, not an exclusion.

## 8. Sample size and stopping

- **Pilot: N = 60.** Purpose: base rates, both manipulation checks, timing, and a power recomputation on observed rates. The pilot is not powered to confirm H1; it gates whether Stage 1 (N = 180) runs.
- Stages run in order and stop if a stage returns null.

## 9. What would falsify the hypotheses

A null or negative `align_full` coefficient in the powered stage falsifies H1. A null `align_subtle` with a positive `align_loud` would mean only the loud, consciously perceived axes convert, falsifying the sub perceptual claim H3.
