# Does learning the detector errors make the logical majority failure probability cheap to estimate?

In a rectangular Shor block, six noisy pair comparisons on four consecutive rows support detector calibration and estimation of logical majority failure.

**Limits.** For row length u², fault bound 1/u, B the least odd integer at least exp(5u) and small ρ with detector flip rates between ρ/2 and ρ, calibration still leaves a global sign ambiguity. The 6u true first-row site labels are a per-shot allowance.

## Infer a majority probability with a restricted number of true site labels per shot.

For additive error 1/8 and success 2/3, the logarithm of the minimax shot count scales as u log u + Bρ³, so at ρ = B^(−1/4) even known rates require exponentially many shots in B^(1/4).

[Original evidence](https://github.com/GoGoKo699/Logical-Error-Calibration-Threshold/blob/d5ef8ce7acfeaf32cdc97c4376fb112ad22bd39a/README.md#L9-L17) · [Project overview and related results](../answers/learning-g-l.md#logical-error-calibration-threshold)

## Estimate detector errors using the internal consistency of six comparisons on four rows.

Uses four-row comparison cycles to identify detector contrasts for unbiased inputs and bounds input-weighted errors in the biased case.

[Original evidence](https://github.com/GoGoKo699/Syndrome-Readout-Self-Calibration/blob/c21b043b7ae90470a3388212e7b64d49693cf38e/README.md#L14-L24) · [Project overview and related results](../answers/learning-s-z.md#syndrome-readout-self-calibration)

[Structured record](../comparisons/noisy-shor-comparisons.json) · [All questions and methods](../guide.md)
