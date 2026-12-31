# Algorithms, complexity and simulation — G-L

[All questions in this subject](../subjects/algorithms.md) · [All subjects](../README.md)

## Gaussian-Loop-Sampling

**When can classical closed walks sample Gaussian photon counts?**

For a nonnegative pairing matrix the loop sampler generates the exact count distribution including collisions in ideal arithmetic.

**Conditions and limits.** The state is pure with zero displacement. The entrywise magnitude matrix needs spectral norm below one, a stronger condition than physical validity alone.

[Original source](https://github.com/GoGoKo699/Gaussian-Loop-Sampling/blob/7bac95b8e05520ed7652c1f8345f9ee9aba168e2/README.md#L3-L14) · [Project record](../projects/Gaussian-Loop-Sampling.json)

**Terminology** · loop interference · photon counting

## Hopf-Coherent-Updates

**How many queries prepare the result of repeated gradient updates driven by one complex reflection?**

For a fixed number s of steps, both the final state and the complete frame cost Θ(n^(s/(s+1))) queries in the worst case. The first three orders are √n, n^(2/3) and n^(3/4).

**Conditions and limits.** The tree is known. Step sizes and sufficiently small accuracy tolerance are fixed. Initialized work is unrestricted. Controlled direct and adjoint calls are available. A separate controlled conjugate port permits bounded cost.

[Original source](https://github.com/GoGoKo699/Hopf-Coherent-Updates/blob/92b8b35313170c5780d10b21a18c1641ef65ffd4/README.md#L3-L52) · [Project record](../projects/Hopf-Coherent-Updates.json)

**Terminology** · gradient step · quantum program

**Open at this revision.** [With few initialized helpers, how far below the full-frame tolerance threshold can a live circuit go at the threshold call order?](https://github.com/GoGoKo699/Hopf-Coherent-Updates/blob/92b8b35313170c5780d10b21a18c1641ef65ffd4/README.md#L36-L46)

**Related questions**

- [How can one circuit describe a state and its gradient directions?](../methods/hopf-tree-coordinates.md)

**References and methods used** · [Does restoring a mixed register preserve the information it shares with a reference?](../answers/control-a-f.md#borrowed-qubit-state-preparation) · [How many T layers suffice to compile every column of a prescribed Hopf frame?](../answers/control-g-l.md#hopf-frame-compilation) · [Can one quantum measurement record inform an entire variational gradient?](../answers/algorithms-g-l.md#hopf-qbp) · [Can one circuit family prepare arbitrary pure states and their optimization directions?](../answers/control-g-l.md#hopf-ansatz)

**Referenced by** · [Does restoring a mixed register preserve the information it shares with a reference?](../answers/control-a-f.md#borrowed-qubit-state-preparation) · [How many T layers suffice to compile every column of a prescribed Hopf frame?](../answers/control-g-l.md#hopf-frame-compilation)

## Hopf-QBP

**Can one quantum measurement record inform an entire variational gradient?**

Inverting the Hopf frame makes each global magnitude outcome informative about every magnitude coordinate. A leaf record provides phase derivatives.

**Conditions and limits.** The objective is a known phase-calibrated controlled reflection. The full classical gradient still has exponentially many entries in the qubit count.

[Original source](https://github.com/GoGoKo699/Hopf-QBP/blob/bcc7333c94cd6bd5f1c4abeb559594b7777b6b0b/README.md#L3-L17) · [Project record](../projects/Hopf-QBP.json)

**Related paper** · [Compass in the Mirror: Quantum Backpropagation with the Hopf Ansatz](https://arxiv.org/abs/2610.14177) · arXiv 2610.14177 · [Publication details in the source](https://github.com/GoGoKo699/Hopf-QBP/blob/bcc7333c94cd6bd5f1c4abeb559594b7777b6b0b/README.md#L3-L5)

**Terminology** · addressed frame · complex phase derivatives · coordinate tangents · Hopf tree · tangent frame

**References and methods used** · [Can one circuit family prepare arbitrary pure states and their optimization directions?](../answers/control-g-l.md#hopf-ansatz)

**Referenced by** · [Can one circuit family prepare arbitrary pure states and their optimization directions?](../answers/control-g-l.md#hopf-ansatz) · [How many queries prepare the result of repeated gradient updates driven by one complex reflection?](../answers/algorithms-g-l.md#hopf-coherent-updates) · [How many T layers suffice to compile every column of a prescribed Hopf frame?](../answers/control-g-l.md#hopf-frame-compilation) · [How many outcomes suffice for a minimum-variance measurement of a full quantum gradient?](../answers/algorithms-m-r.md#quantum-backpropagation-frames)

## Imaginary-Time-Filter-Locality

**When do measured local steps reduce the success of an imaginary-time filter?**

The best relative success probability decays exponentially in imaginary time times the gap between the true minimum energy and the consistent local marginal bound.

**Conditions and limits.** The filter is diagonal and exact. Local instruments can adapt to classical records but cannot retain coherent auxiliaries between stages.

[Original source](https://github.com/GoGoKo699/Imaginary-Time-Filter-Locality/blob/1e15c89859f2771ef2d52d8e9b523261e71ef230/README.md#L3-L27) · [Project record](../projects/Imaginary-Time-Filter-Locality.json)

**Terminology** · local contractions · postselection

**Open at this revision.** [How much of the approximate imaginary-time filtering success penalty persists when the support of a complete measured step grows with system size?](https://github.com/GoGoKo699/Imaginary-Time-Filter-Locality/blob/1e15c89859f2771ef2d52d8e9b523261e71ef230/README.md#L60-L64)

## Inverse-Query-Tradeoffs

**Can a few inverse quantum queries reduce the cost of distinguishing nearby states?**

A fixed number of inverse calls leaves the forward count quadratic in inverse amplitude separation. Inverse access alone needs only linear growth in that quantity.

**Conditions and limits.** The other unitary columns are arbitrary. Matching bounds apply in sufficiently large dimension at constant success.

[Original source](https://github.com/GoGoKo699/Inverse-Query-Tradeoffs/blob/98e469c172d7104a1ec6ae6d437d928c272fcfc8/README.md#L3-L21) · [Project record](../projects/Inverse-Query-Tradeoffs.json)

**Terminology** · known state discrimination · two known output states · unitary reversal

**Related questions**

- [Does the same tradeoff between forward calls and inverse calls apply to both of these unitary tests?](../comparisons/inverse-access.md)

## Lindblad-Program-Cost

**How many copies of a quantum program are needed to simulate an unknown Lindblad jump?**

Optimal copy cost grows linearly with system dimension. For rank-one jumps its time dependence crosses from quadratic to linear.

**Conditions and limits.** The jump has unit Frobenius norm and the error is half the diamond norm, allowing an entangled reference.

[Original source](https://github.com/GoGoKo699/Lindblad-Program-Cost/blob/bb9f499143ef5d786d1c5b86ec0011c777f738f8/README.md#L3-L11) · [Project record](../projects/Lindblad-Program-Cost.json)

**Terminology** · dissipator · program states

## Local-Quantum-Complement-Sampling

**How much of a quantum sample must remain coherent to find a missing element?**

Retaining just one input qubit after computational measurement of all others gives a constant average success advantage.

**Conditions and limits.** The sample has positive uniform amplitudes over a uniformly random subset containing half the strings.

[Original source](https://github.com/GoGoKo699/Local-Quantum-Complement-Sampling/blob/e0707a35448c7b67043e6dec65f346e0c5027b44/README.md#L3-L9) · [Project record](../projects/Local-Quantum-Complement-Sampling.json)

**Terminology** · quantum complement sampling

**References and methods used** · [How long must hidden random signs persist to lower the cost of sampling a missing label?](../answers/algorithms-m-r.md#quantum-complement-phase-persistence)

**Referenced by** · [How long must hidden random signs persist to lower the cost of sampling a missing label?](../answers/algorithms-m-r.md#quantum-complement-phase-persistence)
