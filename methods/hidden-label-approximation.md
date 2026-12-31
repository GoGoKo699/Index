# How can I use an intact-label memory bound when only some positions are retained?

**Approximating hidden permutations by weaker depolarization**

**Requirements.** Every two traveling qubits are maximally mixed for each message. A uniformly chosen set stays fixed, the rest are uniformly permuted and independent depolarization has small visibility r.

**Conclusion.** Approximate the entire output, including any untouched reference, by independent depolarization at visibility r times the pinned fraction, with trace-distance error O(r).

**Limits.** The one-bit readout application uses no external reference. This small-visibility estimate does not give the fixed-noise entanglement rate.

## Partial-Shuffle-Entanglement

Controls the approximation uniformly over permitted inputs, including accidental matches outside the pinned set.

[Original evidence](https://github.com/GoGoKo699/Partial-Shuffle-Entanglement/blob/bff201c2d4ad6aad939115c5e0fb3080cc147041/README.md#L40-L44) · [Project overview and related results](../answers/communication-m-r.md#partial-shuffle-entanglement)

## Locally-Thermal-Memory

Transfers the intact-label Gaussian readout profile to half the positions secretly pinned, including entangled encodings.

[Original evidence](https://github.com/GoGoKo699/Locally-Thermal-Memory/blob/a2af322a52dc2ac1c740595462af1116fd17661b/README.md#L23-L27) · [Project overview and related results](../answers/storage-g-l.md#locally-thermal-memory)

**Terminology** · hidden pins · locally thermal memory · lost labels · random permutation

[Structured record](../methods/hidden-label-approximation.json) · [All questions and methods](../guide.md)
