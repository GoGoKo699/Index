# Algorithms, complexity and simulation — S-Z

[All questions in this subject](../subjects/algorithms.md) · [All subjects](../README.md)

## Schur-Sampling-Memory

**How much coherent memory does total-spin measurement across two batches need?**

Exact measurement needs levels linear in qubit count. Classical storage suffices if tolerated error is a sufficiently large multiple of the square root of that count.

**Conditions and limits.** The batches are nearly equal and may be entangled. Only coherent dimension between arrivals counts, and classical records are unlimited.

[Original source](https://github.com/GoGoKo699/Schur-Sampling-Memory/blob/9c83aa5accad6d8cea7cab247e5c3be20f107d27/README.md#L3-L7) · [Project record](../projects/Schur-Sampling-Memory.json)

**Terminology** · fixed quantum register · quantum burst verification · quantum memory dimension · sandwiched Rényi divergence · streaming Schur sampling · symmetry labels · total spin

**Open at this revision.** [How many coherent levels does site-by-site Schur sampling need for arbitrary joint inputs at growing intermediate tolerance?](https://github.com/GoGoKo699/Schur-Sampling-Memory/blob/9c83aa5accad6d8cea7cab247e5c3be20f107d27/README.md#L33-L40)

**Related questions**

- [How can I lower-bound the quantum memory needed to process a stream?](../routes/quantum-memory-lower-bounds.md)
- [How does the coherent memory requirement change between estimation, sampling and rare signal detection?](../comparisons/causal-spectrum-memory.md)

**References and methods used** · [Does reading a quantum spectrum sharply and adding noise later preserve entanglement as well as a gentle measurement?](../answers/learning-g-l.md#gentle-spectrum-estimation) · [Can a one-qubit memory detect a rare minority eigenvalue without knowing the eigenbasis?](../answers/learning-m-r.md#one-qubit-spectrum-sampling) · [Can a one-pass detector match a joint measurement for a short burst at an unknown time?](../answers/learning-m-r.md#quantum-transient-detection)

**Referenced by** · [Does reading a quantum spectrum sharply and adding noise later preserve entanglement as well as a gentle measurement?](../answers/learning-g-l.md#gentle-spectrum-estimation) · [Can a one-qubit memory detect a rare minority eigenvalue without knowing the eigenbasis?](../answers/learning-m-r.md#one-qubit-spectrum-sampling) · [Can a one-pass detector match a joint measurement for a short burst at an unknown time?](../answers/learning-m-r.md#quantum-transient-detection)

## Squeezing-Simulation-Cutoffs

**Can a high-fidelity squeezing simulation predict the wrong noise?**

An abrupt photon cutoff can produce diverging noise while state fidelity approaches one. Changing couplings in the upper half of the ladder removes the extra reflection cost.

**Conditions and limits.** The result covers single-mode squeezed vacuum and the position difference of a two-mode squeezed pair.

[Original source](https://github.com/GoGoKo699/Squeezing-Simulation-Cutoffs/blob/749ce3a351292aa9d3a8194e111ea5f0986e4178/README.md#L3-L5) · [Project record](../projects/Squeezing-Simulation-Cutoffs.json)

**Terminology** · photon truncation

## Sublattice-Disorder-Quantum-Walks

**Can a quantum walk remain fast when disorder breaks its layer symmetry?**

A protected zero mode and a bound on cancellation from other modes preserve polynomial entrance-to-exit traversal on an explicit hidden graph.

**Conditions and limits.** Bounded positive onsite potentials act on only one sublattice. Values may differ even within the same layer.

[Original source](https://github.com/GoGoKo699/Sublattice-Disorder-Quantum-Walks/blob/69bb3caf9eed8c0a94b1265645f84eadf8dc1d0b/README.md#L3-L14) · [Project record](../projects/Sublattice-Disorder-Quantum-Walks.json)

**Terminology** · onsite potential
