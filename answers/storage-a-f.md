# Storage, error correction and fault tolerance — A-F

[All questions in this subject](../subjects/storage.md) · [All subjects](../README.md)

## Asynchronous-Photon-Storage

**How does pulse shape affect quantum storage when the paths have different delays?**

An ordinary rectangular pulse gives inverse-delay decay. Reversing its sign halfway makes its integral zero and gives exponential decay. With spare modes and a spectral cusp at the coupling price of order α strictly between zero and two, the advantage decays as the delay bound to the power −2(2α+1)/(2−α).

**Conditions and limits.** The receiver writes passively with calibrated path phases. The long arrival-window limit comes before the large-delay limit.

[Original source](https://github.com/GoGoKo699/Asynchronous-Photon-Storage/blob/16b1a9979033c0efb118fe0c508122ad3dff1c76/README.md#L3-L77) · [Project record](../projects/Asynchronous-Photon-Storage.json)

**Terminology** · arrival time · coupling price · differential delay · path mismatch · spectral cusp · spectral threshold · time bins · zero-area pulses

**Open at this revision.** [How does the storage advantage decay when the mode budget binds?](https://github.com/GoGoKo699/Asynchronous-Photon-Storage/blob/16b1a9979033c0efb118fe0c508122ad3dff1c76/science/spectral-threshold.md#L3-L9)

## Bosonic-Loss-Timing-Correction

**How many photons protect a Kerr memory when a loss time is unknown?**

Quartic suppression of one-loss infidelity requires eight photons with a total count alone. Identifying the lost mode reduces the minimum to four.

**Conditions and limits.** Two modes have equal Markovian loss and known nonzero self-Kerr. The fixed-photon encoder uses deterministic recovery after the undriven hold.

[Original source](https://github.com/GoGoKo699/Bosonic-Loss-Timing-Correction/blob/a4abec5a7376b77a808293c7fb24b9fa6ea6301c/README.md#L3-L12) · [Project record](../projects/Bosonic-Loss-Timing-Correction.json)

**Terminology** · jump time · photon loss

## Bosonic-Phase-Memory

**How does an unobserved phase rotation limit storage in a single oscillator?**

For symmetric densities decreasing away from a known center, optimal entanglement fidelity is the probability in one centered cell of width 2π divided by the logical dimension. A separate law for biased Cantor phases gives a Gaussian second-order correction in log energy.

**Conditions and limits.** The centered-cell formula concerns symmetric unimodal densities. The cutoff correction concerns independent biased ternary digits and fixed error.

[Original source](https://github.com/GoGoKo699/Bosonic-Phase-Memory/blob/dfe7948871975627117ea64e228d1c18c88f1f98/README.md#L3-L127) · [Project record](../projects/Bosonic-Phase-Memory.json)

**Terminology** · angular cell · biased Cantor digits · hard cutoff · number dephasing · phase noise · two oscillators

**Open at this revision.** [What is the exact optimum for an arbitrary multimodal phase density beyond a certified finite-cutoff approximation?](https://github.com/GoGoKo699/Bosonic-Phase-Memory/blob/dfe7948871975627117ea64e228d1c18c88f1f98/README.md#L119-L123)

**Related questions**

- [How does a two-use quantum memory compare with the communication capacity of the same dephasing channel?](../comparisons/two-oscillator-dephasing-models.md)

**References and methods used** · [What sets oscillator capacity under arbitrary random phase rotations?](../answers/communication-a-f.md#bosonic-phase-noise-capacity)

**Referenced by** · [What sets oscillator capacity under arbitrary random phase rotations?](../answers/communication-a-f.md#bosonic-phase-noise-capacity)

## Catalytic-Magic-Memory

**How much quantum memory must a reusable CCZ factory retain as output error falls?**

The minimum catalyst width grows logarithmically in inverse state infidelity.

**Conditions and limits.** A sufficiently clean depolarized CCZ source and a sufficiently large fixed input budget are assumed. The catalyst marginal returns exactly, with correlations allowed.

[Original source](https://github.com/GoGoKo699/Catalytic-Magic-Memory/blob/6706209e5b56dcb5e48b4feb1ef335b4887acf62/README.md#L3-L11) · [Project record](../projects/Catalytic-Magic-Memory.json)

**Terminology** · CCZ distillation · stabilizer operations

## Coherent-Syndrome-Calibration

**Where should trusted pulses be applied to calibrate coherent errors from syndromes?**

The pulse sites must contain a logical Z support. A shortest logical Z string suffices, using exactly as many sites as the code distance.

**Conditions and limits.** This count applies to odd-distance rotated planar surface codes with trusted signed Z pulses.

[Original source](https://github.com/GoGoKo699/Coherent-Syndrome-Calibration/blob/851fa857d6655d0f87fa5383bca511705d231ec6/README.md#L3-L11) · [Project record](../projects/Coherent-Syndrome-Calibration.json)

**Terminology** · error correction

**References and methods used** · [How can a logical gate keep its evolution rate when a correctable fault occurs at an unknown time?](../answers/storage-a-f.md#error-transparent-locality) · [When is every known product rotation reversible after a stabilizer syndrome measurement?](../answers/storage-s-z.md#syndrome-reversibility-distance)

**Referenced by** · [How can a logical gate keep its evolution rate when a correctable fault occurs at an unknown time?](../answers/storage-a-f.md#error-transparent-locality) · [When is every known product rotation reversible after a stabilizer syndrome measurement?](../answers/storage-s-z.md#syndrome-reversibility-distance)

## Covariant-Erasure-Yield

**How reliably can a phase-covariant code recover one logical qubit exactly after erasures?**

The optimal worst-pattern failure probability falls as the inverse square root of the physical qubit count.

**Conditions and limits.** A fixed positive fraction below half is lost. The decoder knows the pattern and must return the exact identity channel whenever it announces success.

[Original source](https://github.com/GoGoKo699/Covariant-Erasure-Yield/blob/8e461009759ff478ee8a844199c857bb4a66d876/README.md#L3-L13) · [Project record](../projects/Covariant-Erasure-Yield.json)

**Terminology** · no shared reference frame

**References and methods used** · [How many qubits does a missing reference frame cost when the expected loss stays bounded?](../answers/communication-m-r.md#reference-free-erasure-coding)

**Referenced by** · [How many qubits does a missing reference frame cost when the expected loss stays bounded?](../answers/communication-m-r.md#reference-free-erasure-coding)

## Delayed-Basis-Visibility

**How many quantum levels improve the leading visibility of every delayed basis measurement when clicks may be rare?**

A fixed-factor improvement in leading visibility over classical records requires order log d retained quantum levels for a d-level input. Even one qubit adds log log d up to bounded terms to d times the conditional probability of correct labeling.

**Conditions and limits.** The basis arrives after encoding. The click probability is d raised to minus β for fixed β ≥ 0. Continuous classical records are unlimited and the simulated effects must work for every input.

[Original source](https://github.com/GoGoKo699/Delayed-Basis-Visibility/blob/0a7579cf9e70f01961bffa182157bf77e67ee2d3/README.md#L3-L15) · [Project record](../projects/Delayed-Basis-Visibility.json)

**Terminology** · delayed basis measurement · measurement simulation · quantum compression · rare clicks

## Detected-Jump-Redundancy

**What is the largest half-filled code that corrects two or three identified emissions without intermediate recovery?**

For either two or three identified emissions the largest code stores N − (3/2) log₂ N + O(1) logical qubits. The third emission adds at most a constant redundancy cost.

**Conditions and limits.** The array has Hadamard order, including powers of two. The construction assumes equal independent decay rates, perfect monitoring and no intermediate recovery. Finding the code can be expensive.

[Original source](https://github.com/GoGoKo699/Detected-Jump-Redundancy/blob/90dcd7b50a6fdb2be4e48eeff28b20c9e046d3a6/README.md#L3-L9) · [Project record](../projects/Detected-Jump-Redundancy.json)

**Terminology** · detected jump codes · half filling · quantum error correction · spontaneous emission

## Diffusive-Phase-Memory

**How much persistent classical or quantum memory suffices to simulate a diffusing phase against arbitrary adaptive interventions?**

For N rotations, the minimum classical state count scales as (log N)^(1/3). The minimum quantum dimension scales as (log N)^(1/6), halving the leading bit count.

**Conditions and limits.** Diffusion is fixed and positive. The allowed strategy error is fixed strictly between zero and one. Every persistent record counts. Temporary workspace and known time dependence are free.

[Original source](https://github.com/GoGoKo699/Diffusive-Phase-Memory/blob/1922b8e822eef234f7551237e9ae3ff21aff80fa/README.md#L3-L13) · [Project record](../projects/Diffusive-Phase-Memory.json)

**Terminology** · adaptive interventions · classical memory cost · phase diffusion · quantum process simulation

## Diffusive-Quantum-Storage

**How much quantum information can survive random exchanges along a chain?**

A deterministic code stores at least a constant times the chain length divided by one plus the square root of swap rate times duration, up to an additive constant.

**Conditions and limits.** Independent swap clocks act on adjacent spins without an accessible record. This is a one-use lower bound at fixed half-diamond error below one eighth.

[Original source](https://github.com/GoGoKo699/Diffusive-Quantum-Storage/blob/f6feda65d8ffc4a6e5c3ebcbd73698a74102e6ce/README.md#L3-L13) · [Project record](../projects/Diffusive-Quantum-Storage.json)

**Terminology** · adjacent transpositions · local swaps · particle label loss

**Open at this revision.** [At fixed error, how many logical qubits can be stored optimally at intermediate times under unobserved adjacent random swaps on a path?](https://github.com/GoGoKo699/Diffusive-Quantum-Storage/blob/f6feda65d8ffc4a6e5c3ebcbd73698a74102e6ce/README.md#L15-L24)

## Early-Quantum-Readout

**How does announcing part of an address early limit a later quantum readout?**

Announcing two leading bits caps worst-case sign accuracy at 75%. Announcing four reduces it to 62.5% and both bounds are attainable.

**Conditions and limits.** A single phase-encoded specimen supplies a uniform left address, and the possible later questions admit a uniformly distributed right partner for each address.

[Original source](https://github.com/GoGoKo699/Early-Quantum-Readout/blob/00a9f1ebb7f49fe1dbd3202afb9652aa266b8d71/README.md#L3-L18) · [Project record](../projects/Early-Quantum-Readout.json)

**Terminology** · early measurement

**Open at this revision.** [For two copies with four addresses per bank and one leading bit disclosed, how many coherent levels are necessary and sufficient at joint total variation 0.06 for XOR and field-affine queries?](https://github.com/GoGoKo699/Early-Quantum-Readout/blob/00a9f1ebb7f49fe1dbd3202afb9652aa266b8d71/README.md#L34-L38)

**References and methods used** · [How many independent answers can a quantum cache generate before its memory advantage disappears?](../answers/algorithms-m-r.md#quantum-context-reuse)

**Referenced by** · [How many independent answers can a quantum cache generate before its memory advantage disappears?](../answers/algorithms-m-r.md#quantum-context-reuse)

## Error-Transparent-Locality

**How can a logical gate keep its evolution rate when a correctable fault occurs at an unknown time?**

Implementing the same logical generator in every protected error image removes timing dependence. The work bounds interaction order and coupling strength.

**Conditions and limits.** The resource-optimal control and entangling constructions use fixed concatenated five-qubit codes.

[Original source](https://github.com/GoGoKo699/Error-Transparent-Locality/blob/24d3cb3d72d37340608c6f73772f0f61707386d8/README.md#L3-L5) · [Project record](../projects/Error-Transparent-Locality.json)

**Terminology** · error correction

**Open at this revision.** [Can a code of distance d attain native interaction order d + t for error transparency through t faults when t exceeds one?](https://github.com/GoGoKo699/Error-Transparent-Locality/blob/24d3cb3d72d37340608c6f73772f0f61707386d8/README.md#L34-L40)

**References and methods used** · [Where should trusted pulses be applied to calibrate coherent errors from syndromes?](../answers/storage-a-f.md#coherent-syndrome-calibration) · [When is every known product rotation reversible after a stabilizer syndrome measurement?](../answers/storage-s-z.md#syndrome-reversibility-distance)

**Referenced by** · [Where should trusted pulses be applied to calibrate coherent errors from syndromes?](../answers/storage-a-f.md#coherent-syndrome-calibration) · [When is every known product rotation reversible after a stabilizer syndrome measurement?](../answers/storage-s-z.md#syndrome-reversibility-distance)

## Flag-Equivariant-Phantom-Codes

**Can physical permutations implement every logical CNOT circuit in a quantum code with growing distance?**

An explicit CSS code realizes every logical linear reversible map by permutation, with check weight and qubit degree at most six.

**Conditions and limits.** For three or more logical qubits the construction can achieve exponential distance in the logical count while the logarithm of physical length grows quadratically.

[Original source](https://github.com/GoGoKo699/Flag-Equivariant-Phantom-Codes/blob/c89222615ea0e9c09f498ae0233944fdeead766f/README.md#L3-L13) · [Project record](../projects/Flag-Equivariant-Phantom-Codes.json)

**Terminology** · logical CNOT · quantum LDPC

## Fluorescence-Interference-Codes

**Can erasing which-atom information protect a quantum memory after photon emission?**

Site-resolved counting preserves only one logical dimension exactly. A fixed interferometer permits exact recovery of seven logical dimensions after every first click.

**Conditions and limits.** Eight identical two-level emitters share seven excitations. The detector reports its output port and recovery must preserve external entanglement.

[Original source](https://github.com/GoGoKo699/Fluorescence-Interference-Codes/blob/868085a10eb76d8936cc41ebcbfaa259ebda7b37/README.md#L3-L7) · [Project record](../projects/Fluorescence-Interference-Codes.json)

**Terminology** · photon counting feedback

**Open at this revision.** [For arrays larger than nine emitters, what is the largest one-hole code dimension recoverable exactly after a single emission on every detector outcome?](https://github.com/GoGoKo699/Fluorescence-Interference-Codes/blob/868085a10eb76d8936cc41ebcbfaa259ebda7b37/README.md#L9-L21)

**References and methods used** · [How many detector bits restore a register after spontaneous emission?](../answers/storage-s-z.md#spontaneous-emission-record-cost)

**Referenced by** · [How many detector bits restore a register after spontaneous emission?](../answers/storage-s-z.md#spontaneous-emission-record-cost)
