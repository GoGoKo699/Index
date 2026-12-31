# Which channel tasks benefit from keeping quantum information between calls?

A fixed unknown channel is queried repeatedly. The task specifies the allowed calls within one experiment and the records retained between experiments.

**Limits.** Reconstruction, a rank decision, a two-call spectral test and scalar estimation use different promises and success criteria. The two-call memory bound leaves open what can be done with more calls and less memory.

## Decide between depolarization and Kraus rank at most d with blocks of up to ⌊√d⌋ calls in dimension d.

O(d^(11/8)) calls suffice at worst-case error one third.

[Original evidence](https://github.com/GoGoKo699/Quantum-Kraus-Rank-Testing/blob/686ef4ed668940ebd8492e0584f8a216355319d0/README.md#L21-L25) · [Project overview and related results](../answers/learning-m-r.md#quantum-kraus-rank-testing)

## Reconstruct an a-to-b dimensional channel to small diamond error ε with blocks of size k at most b².

The optimum has order (ab)³/(√k ε²) calls.

[Original evidence](https://github.com/GoGoKo699/Coherent-Block-Process-Tomography/blob/10c37fa287b5f602ad488b71f91864ba05bf3675/README.md#L3-L14) · [Project overview and related results](../answers/learning-a-f.md#coherent-block-process-tomography)

## Distinguish two fixed balanced root spectra with exactly two calls to one hidden unitary. Charge the dimension kept coherently between them.

For d a power of two at least four, the required dimension at success two thirds lies between d/2 − 5 and d/2.

[Original evidence](https://github.com/GoGoKo699/Quantum-Echo-Memory-Cost/blob/e1928745bfa96b57c401de266df58d28c2960d99/README.md#L76-L84) · [Project overview and related results](../answers/learning-m-r.md#quantum-echo-memory-cost)

## Estimate a two-call return with fresh single-call experiments and classical feedback.

At additive error 0.1 with confidence two thirds, o(d) calls suffice. The best sublinear rate is open.

[Original evidence](https://github.com/GoGoKo699/Quantum-Recurrence-Query-Depth/blob/4746f5d8167f43b285fc060175e73731b5b36cd3/README.md#L89-L93) · [Project overview and related results](../answers/algorithms-m-r.md#quantum-recurrence-query-depth)

[Structured record](../comparisons/block-kraus-purity-models.json) · [All questions and methods](../guide.md)
