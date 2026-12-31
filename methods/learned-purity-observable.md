# How can I estimate output purity using only classical memory between blocks?

**Measure an observable learned from earlier blocks**

**Requirements.** Within a trial, repeat the same pure input on a fixed memoryless channel. Allow collective readout inside each block and change the measurement of fresh outputs after seeing earlier records.

**Conclusion.** The classical average of the first measurements defines one observable for the next stage. Its expectation estimates purity after averaging both stages.

**Limits.** The test needs a random input that exposes the rank promise with constant probability. The query bound does not give an efficient measurement circuit or a matching lower bound.

## Quantum-Kraus-Rank-Testing

Controls both the classical variation of the learned direction and the variance measured on independent outputs.

[Original evidence](https://github.com/GoGoKo699/Quantum-Kraus-Rank-Testing/blob/686ef4ed668940ebd8492e0584f8a216355319d0/science/adaptive-purity.md#L28-L46) · [Project overview and related results](../answers/learning-m-r.md#quantum-kraus-rank-testing)

## Coherent-Block-Process-Tomography

A Hermitian estimate with negative eigenvalues can still be measured. Block covariance gives the cost O(d^(3/2)/k^(1/4)) for the rank test with block size k at most d.

[Original evidence](https://github.com/GoGoKo699/Coherent-Block-Process-Tomography/blob/10c37fa287b5f602ad488b71f91864ba05bf3675/science/adaptive-purity.md#L3-L11) · [Project overview and related results](../answers/learning-a-f.md#coherent-block-process-tomography)

**Terminology** · adaptive purity test · classical feedback · debiased Keyl estimator

[Structured record](../methods/learned-purity-observable.json) · [All questions and methods](../guide.md)
