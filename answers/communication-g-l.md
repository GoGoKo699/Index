# Communication and entanglement — G-L

[All questions in this subject](../subjects/communication.md) · [All subjects](../README.md)

## Gaussian-Entanglement-Borrowing

**Can a rare measurement outcome improve borrowing entanglement from a pure Gaussian catalyst?**

Optimizing a finite set of squeezing ladders and locally permuting modes attains the best joint fidelity. Postselection cannot improve it. With unrestricted photons, choosing the catalyst before learning a request for up to two pairs raises the leading mode cost by one third at fixed total squeezing as joint error vanishes.

**Conditions and limits.** Both parties use local Gaussian processing. Joint fidelity includes catalyst return and decoupling. The prescribed-target optimization fixes both modes and initial photons.

[Original source](https://github.com/GoGoKo699/Gaussian-Entanglement-Borrowing/blob/0a70b213ba1953cc690d1cead8a8bc0eadbbd625/README.md#L3-L67) · [Project record](../projects/Gaussian-Entanglement-Borrowing.json)

**Terminology** · catalytic entanglement · squeezing ladders

## Gaussian-Entanglement-Transfer

**Can a third memory level improve local transfer of weak optical entanglement?**

With no communication, two qubit memories retain a vanishing fraction of the input negativity. Three levels at each end preserve a finite fraction.

**Conditions and limits.** The known symmetric squeezed thermal state has fixed positive mean photon number per mode as negativity vanishes. Every trial counts.

[Original source](https://github.com/GoGoKo699/Gaussian-Entanglement-Transfer/blob/f41d72af856d01b61e5402b997d20793f648b6d4/README.md#L3-L12) · [Project record](../projects/Gaussian-Entanglement-Transfer.json)

**Terminology** · qutrit memory · weak negativity

## GHZ-Communication-Cost

**How much classical communication turns independent pairwise links into a multipartite GHZ state?**

At fixed fidelity above one half, preparing a qubit GHZ state needs classical bits proportional to the number of output parties.

**Conditions and limits.** Independent pairwise sources may have arbitrary finite dimension. Shared randomness is free and fidelity averages over every execution.

[Original source](https://github.com/GoGoKo699/GHZ-Communication-Cost/blob/944f6d54bbf05036a3006982190067f9f96c6680/README.md#L3-L11) · [Project record](../projects/GHZ-Communication-Cost.json)

**Terminology** · heralded cat state

**References and methods used** · [Can a hub improve on GHZ-basis swapping to herald an exact three-leaf GHZ state?](../answers/communication-m-r.md#quantum-star-ghz-heralding)

**Referenced by** · [Can a hub improve on GHZ-basis swapping to herald an exact three-leaf GHZ state?](../answers/communication-m-r.md#quantum-star-ghz-heralding)

## GHZ-Switch-Lifetime

**Does the chance of a recent arrival on every arm predict sustained GHZ throughput?**

With arrival probability one half and 2ᴸ users, the probability of recent arrivals on all arms tends to 1/e, while the best GHZ throughput falls as ln(2)/ln(L). Below that growth rate, consumption can reduce throughput even when recent arrivals are nearly certain.

**Conditions and limits.** Independent perfect Bell pairs last L slots including arrival. Storage is unlimited. One simultaneous fusion per slot consumes one pair per arm with no intermediate processing.

[Original source](https://github.com/GoGoKo699/GHZ-Switch-Lifetime/blob/0940ebb0125ed3ee97562f6897599592bbceed93/README.md#L3-L25) · [Project record](../projects/GHZ-Switch-Lifetime.json)

**Terminology** · Bell-pair lifetime · causal fusion scheduling · quantum switches

## Heralded-Entanglement-Borrowing

**When can a pure entangled target be borrowed with finite oscillator energy?**

A Rényi entropy of the target spectrum sets the success threshold. Below it exact return costs finite energy. At the threshold energy grows logarithmically in inverse error.

**Conditions and limits.** The number of oscillator modes is fixed and a failed trial may consume the catalyst.

[Original source](https://github.com/GoGoKo699/Heralded-Entanglement-Borrowing/blob/8798a229f07a7d02b85a27228706dcfac80d0976/README.md#L3-L24) · [Project record](../projects/Heralded-Entanglement-Borrowing.json)

**Terminology** · energy budget · Schmidt spectrum

## Heralded-GHZ-Allocation

**Which GHZ slots should a hub use under a broadcast budget after receiving loss reports?**

Spend one bit on each slot with the highest conditional probability of both arrivals. For correlated arrivals of full support, each monitor needs at least its conditional entropy to attain full yield. Both asymmetric corners are achievable.

**Conditions and limits.** The hub sends a single broadcast. The uplinks carry classical loss information only. All supplied triples count.

[Original source](https://github.com/GoGoKo699/Heralded-GHZ-Allocation/blob/43bf7c58b80a244e418ed1c40c37f40cad8ee688/README.md#L3-L18) · [Project record](../projects/Heralded-GHZ-Allocation.json)

**Terminology** · Bell pair allocation · conditional entropy · correlated loss reports · GHZ loss flags · joint versus separate reports · simultaneous reports

**Open at this revision.** [For correlated arrivals of full support, what is the minimum sum rate of the two simultaneous reports at full yield?](https://github.com/GoGoKo699/Heralded-GHZ-Allocation/blob/43bf7c58b80a244e418ed1c40c37f40cad8ee688/science/correlated-reports.md#L3-L9)

## Kerr-Revival-Entanglement

**Does low fidelity to the ideal state rule out entanglement at a fractional Kerr revival?**

At fixed q the bright-limit yield is log₂ q minus conditional uncertainty of the branch given the orientation. For two branches a jitter width between scales N^(−3/2) and N^(−1) can preserve one ebit while the target fidelity vanishes.

**Conditions and limits.** Take the many-copy rate before the bright limit. Independent Gaussian jitter, balanced splitting, shared phase convention and no photon loss.

[Original source](https://github.com/GoGoKo699/Kerr-Revival-Entanglement/blob/5c86637ce2be75848d50972a8bbd0fd45c7c1dcf/README.md#L3-L19) · [Project record](../projects/Kerr-Revival-Entanglement.json)

**Terminology** · local orientation recovery

**References and methods used** · [What sets oscillator capacity under arbitrary random phase rotations?](../answers/communication-a-f.md#bosonic-phase-noise-capacity)

**Referenced by** · [What sets oscillator capacity under arbitrary random phase rotations?](../answers/communication-a-f.md#bosonic-phase-noise-capacity)

## Loss-Resilient-Bell-Routing

**Can any surviving pair of users share a perfect Bell pair after the hub leaves and up to t flagged losses occur?**

Commuting grid checks use 4t+1 helpers and at most 2(4t+1)√n setup broadcast bits. For fixed t this order is necessary when the conditional leaf states are normalized stabilizer projectors.

**Conditions and limits.** One ideal hub link per leaf. Here t ≥ 1 and n = q^(8t) with q a power of two at least 4t+1. Only one later request is served and recovery communication is free.

[Original source](https://github.com/GoGoKo699/Loss-Resilient-Bell-Routing/blob/cb4a18a809fa98ec78c50687c4052c515f27a81a/README.md#L3-L14) · [Project record](../projects/Loss-Resilient-Bell-Routing.json)

**Terminology** · Bell pair on demand · damaged star network · stabilizer broadcast

## Lossy-Phase-Conversion

**Can noisy quantum phase gates be stored as clock qubits for future inputs?**

At 75% survival each gate is asymptotically equivalent to three clock qubits. At 50% survival each gate is worth one clock qubit.

**Conditions and limits.** The gates share an unknown phase and losses produce a vacuum flag.

[Original source](https://github.com/GoGoKo699/Lossy-Phase-Conversion/blob/66bc647e8817abe48cc389b02ecc8f90f3fd2f03/README.md#L3-L9) · [Project record](../projects/Lossy-Phase-Conversion.json)

**Terminology** · clock distillation · Dicke weight tag · flagged survival · phase gates · signed phase slots

**Related questions**

- [Can a classical phase estimate replace coherent storage when the data arrive later?](../comparisons/signed-slots-after-loss-models.md)

**References and methods used** · [Can measuring the clock before any data arrive minimize the cost of exact phase programming?](../answers/control-m-r.md#quantum-phase-programming-cost)

**Referenced by** · [Can measuring the clock before any data arrive minimize the cost of exact phase programming?](../answers/control-m-r.md#quantum-phase-programming-cost)
