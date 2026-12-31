# How can I calibrate a shared detector using only its noisy parity reports?

**Detector contrast from overlapping parity cycles**

**Requirements.** Four rows supply comparisons with unbiased ideal outcomes in the stated Shor experiment. Two triangles share a detector. Their outside edges form another cycle.

**Conclusion.** For each cycle take the expected product of centered reports. The square root of the product of the two triangle moments divided by the outside cycle moment gives the shared contrast.

**Limits.** The ratio needs a nonzero denominator. Biased comparisons require a separate argument using the eight valid words. Learning the detector rates alone does not determine the logical failure probability.

## Syndrome-Readout-Self-Calibration

Uses shared cycles to expose the detector contrast and gives a separate frequency-weighted treatment for biased inputs.

[Original evidence](https://github.com/GoGoKo699/Syndrome-Readout-Self-Calibration/blob/c21b043b7ae90470a3388212e7b64d49693cf38e/README.md#L14-L24) · [Project overview and related results](../answers/learning-s-z.md#syndrome-readout-self-calibration)

**Terminology** · centered moments · Shor code · syndrome self calibration · triangle products

[Structured record](../methods/detector-cycle-contrast.json) · [All questions and methods](../guide.md)
