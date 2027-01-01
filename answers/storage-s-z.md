# Storage, error correction and fault tolerance — S-Z

[All questions in this subject](../subjects/storage.md) · [All subjects](../README.md)

## Spin-Carrier-Compression

**How many physical spins preserve an unknown pure direction and its full sample?**

For n identical pure spins, whole-block infidelity can vanish exactly when the number of stored spin halves grows faster than √n. At n^(2/3) carriers the optimal infidelity is of order n^(−1/3).

**Conditions and limits.** Rotation-covariant encoder and decoder, physical tensor rotations and no shared frame or classical communication between the two stages.

[Original source](https://github.com/GoGoKo699/Spin-Carrier-Compression/blob/926a7f912a3a359379ed024c2aed036cb389dd5f/README.md#L3-L19) · [Project record](../projects/Spin-Carrier-Compression.json)

**Terminology** · angular momentum filtering

**References and methods used** · [What is the cost of reporting a direction while returning a sample of identical qubits?](../answers/storage-m-r.md#quantum-measurement-retention)

**Referenced by** · [What is the cost of reporting a direction while returning a sample of identical qubits?](../answers/storage-m-r.md#quantum-measurement-retention)

## Spin-Gradient-Error-Correction

**Can a singlet register protect quantum information against fluctuating magnetic gradients?**

At integrated perturbation 0.01 per spin a large register can store 0.90 logical qubits per spin with exponentially small worst-case infidelity.

**Conditions and limits.** A fixed recovery acts only after storage. Local fields may fluctuate independently and interact through a shared bath without calibrated error locations.

[Original source](https://github.com/GoGoKo699/Spin-Gradient-Error-Correction/blob/b017fcf91f6a56e837ce763caa9ce51db5b847a7/README.md#L3-L7) · [Project record](../projects/Spin-Gradient-Error-Correction.json)

**Terminology** · singlet code

**Open at this revision.** [From eight spins onward, what is the largest logical dimension allowing exact first-order correction of independent local vector fields within the full singlet space?](https://github.com/GoGoKo699/Spin-Gradient-Error-Correction/blob/b017fcf91f6a56e837ce763caa9ce51db5b847a7/README.md#L20-L22)

## Spin-Wave-Dark-Codes

**How many states of the emitter array are invisible to all bright modes on a ring?**

A contiguous dark band of d modes supports exactly Fibonacci F\_(d+2) states including the vacuum. At six sites and d = 3, a generic small perturbation lowers five to four.

**Conditions and limits.** The count uses a contiguous Fourier band and at least 2d emitters. Switching illumination can destroy the one-excitation overlap in finite time even though a constant rate matrix retains positive overlap.

[Original source](https://github.com/GoGoKo699/Spin-Wave-Dark-Codes/blob/20a785c8136a4ada5838ee56a0e59f12954d5a5f/README.md#L3-L25) · [Project record](../projects/Spin-Wave-Dark-Codes.json)

**Terminology** · collision zeros · switching loss · time-dependent illumination

**References and methods used** · [How often can balanced detection herald an exact k-hole Dicke state?](../answers/dynamics-a-f.md#dicke-heralding-limit)

**Referenced by** · [How often can balanced detection herald an exact k-hole Dicke state?](../answers/dynamics-a-f.md#dicke-heralding-limit)

## Spontaneous-Emission-Record-Cost

**How many detector bits restore a register after spontaneous emission?**

A 64-emitter array storing 63 logical levels requires six bits for exact recovery. Across independent arrays the asymptotic threshold drops to about 0.03042 bits per emission.

**Conditions and limits.** Each array is held after its first emission. The asymptotic target is entanglement fidelity approaching one for the entire register.

[Original source](https://github.com/GoGoKo699/Spontaneous-Emission-Record-Cost/blob/d01e561fd1844a2b1c85055959bc0e2775e56afe/README.md#L3-L10) · [Project record](../projects/Spontaneous-Emission-Record-Cost.json)

**Terminology** · photon counting feedback

**References and methods used** · [Can erasing which-atom information protect a quantum memory after photon emission?](../answers/storage-a-f.md#fluorescence-interference-codes)

**Referenced by** · [Can erasing which-atom information protect a quantum memory after photon emission?](../answers/storage-a-f.md#fluorescence-interference-codes)

## Syndrome-Only-Loss-Localization

**Can existing stabilizer meters locate missing data qubits without damaging the logical state?**

Alternating neighboring checks reveals parities of the missing sites. On the square torus a correctability promise resolves the mask and the diagnostic preserves encoded entanglement.

**Conditions and limits.** Persistent loss removes factors from the original CSS checks. The completeness result assumes correctable masks.

[Original source](https://github.com/GoGoKo699/Syndrome-Only-Loss-Localization/blob/d069019e89f3f09b1685ca394e7ab29667a7b264/README.md#L3-L11) · [Project record](../projects/Syndrome-Only-Loss-Localization.json)

**Terminology** · toric code

## Syndrome-Reversibility-Distance

**When is every known product rotation reversible after a stabilizer syndrome measurement?**

Exact recovery for all such rotations holds precisely when no stabilizer has the same physical support as a nontrivial logical Pauli.

**Conditions and limits.** The full original syndrome is measured after the rotation. Recovery receives both the classical syndrome and the remaining state.

[Original source](https://github.com/GoGoKo699/Syndrome-Reversibility-Distance/blob/84b234427728419c36ba466c2a72fd8858c630ef/README.md#L3-L21) · [Project record](../projects/Syndrome-Reversibility-Distance.json)

**Terminology** · error correction

**References and methods used** · [Where should trusted pulses be applied to calibrate coherent errors from syndromes?](../answers/storage-a-f.md#coherent-syndrome-calibration) · [How can a logical gate keep its evolution rate when a correctable fault occurs at an unknown time?](../answers/storage-a-f.md#error-transparent-locality)

**Referenced by** · [Where should trusted pulses be applied to calibrate coherent errors from syndromes?](../answers/storage-a-f.md#coherent-syndrome-calibration) · [How can a logical gate keep its evolution rate when a correctable fault occurs at an unknown time?](../answers/storage-a-f.md#error-transparent-locality)

## Tetrahedral-Environment-Erasure

**Can reversing dephasing require a joint measurement even when the bath records are product states?**

A Bell measurement and phase correction restore the full four-level input on every outcome. Separated bath holders without entanglement cannot match this using classical communication.

**Conditions and limits.** Two bath qubits record the system basis label. Each coherence is reduced to one third of its original value.

[Original source](https://github.com/GoGoKo699/Tetrahedral-Environment-Erasure/blob/528d4b482a0122c20663f5d095c3f0150cddf0a6/README.md#L3-L11) · [Project record](../projects/Tetrahedral-Environment-Erasure.json)

**Terminology** · dephasing recovery

**Open at this revision.** [Can finite-round local operations and classical communication recover the split tetrahedral phase exactly using one shared qubit pair with larger Schmidt probability 3/4?](https://github.com/GoGoKo699/Tetrahedral-Environment-Erasure/blob/528d4b482a0122c20663f5d095c3f0150cddf0a6/README.md#L39-L48)

**References and methods used** · [Can a qubit of environment memory reverse two uses of the antisymmetric qutrit channel?](../answers/storage-m-r.md#qutrit-environment-memory) · [How much complete dephasing makes every four-path dephasing channel reproducible by classical phase noise?](../answers/dynamics-s-z.md#tetrahedral-dephasing-threshold)

**Referenced by** · [Can a qubit of environment memory reverse two uses of the antisymmetric qutrit channel?](../answers/storage-m-r.md#qutrit-environment-memory) · [How much complete dephasing makes every four-path dephasing channel reproducible by classical phase noise?](../answers/dynamics-s-z.md#tetrahedral-dephasing-threshold)

## Thermal-Syndrome-Decoding

**Can a Gibbs bath match every covariant Gibbs-preserving decoder?**

The best finite-bath fidelity has supremum about 0.52083, below the broader channel optimum of about 0.53746.

**Conditions and limits.** A four-level system encodes the qubit in its extreme levels and the error moves it to the middle pair. Inverse temperature times spacing is the natural logarithm of three.

[Original source](https://github.com/GoGoKo699/Thermal-Syndrome-Decoding/blob/ce8c6507373d6454d1825ec824a430829e3e6a7a/README.md#L3-L11) · [Project record](../projects/Thermal-Syndrome-Decoding.json)

**Terminology** · Gibbs bath

## Toric-Logical-Readout

**What depth rescues a toric logical sign from one noisy readout?**

The crossover scale is η(d+1) for contrast η and depth d. Sufficiently far above it the optimal error is exponentially small with exponent of order η²L(d+1). Below a sufficiently small constant the bias is exponentially small.

**Conditions and limits.** Assume d+1 ≤ L and detector contrast η positive and at most one half. The other sign is fixed. Gates are ideal, with no ancillas or intermediate measurements and independent assignment errors. The crossover constant is open.

[Original source](https://github.com/GoGoKo699/Toric-Logical-Readout/blob/887fe524b6c293ce0843782626bb49dff5f62deb/README.md#L3-L19) · [Project record](../projects/Toric-Logical-Readout.json)

**Terminology** · coarse parity circuits

**References and methods used** · [How far must a single two-qubit gate reach to improve final logical Y readout?](../answers/storage-m-r.md#quantum-logical-y-readout)

**Referenced by** · [How far must a single two-qubit gate reach to improve final logical Y readout?](../answers/storage-m-r.md#quantum-logical-y-readout)

## Toric-Syndrome-Sampling

**How many noisy stabilizer readings protect a toric memory until trusted final readout?**

Four strips suffice at optimal expected cost of order dK log(dK/δ) until a trusted final readout. With a noisy endpoint and fixed duration, returning the encoded state at 99% fidelity costs order d² log d readings and allows repeat spacing of order 1/(d² log d) for standard checks.

**Conditions and limits.** Independent depolarization and fixed positive report noise. The trusted case requires log(dK/δ) at most a sufficiently small multiple of d. The noisy case uses a correction based on the record.

[Original source](https://github.com/GoGoKo699/Toric-Syndrome-Sampling/blob/561fcdc39446d72284b1f9104f0f6c5532cf6db3/README.md#L3-L56) · [Project record](../projects/Toric-Syndrome-Sampling.json)

**Terminology** · noisy terminal syndrome · sparse stabilizer readout · syndrome acquisition · syndrome readout cadence · terminal measurement spacing · toric code

## Transversal-Phase-Resolution

**How finely can a protected qubit resolve a transversal pulse that implements logical Z?**

At pulse angle 2π/m, optimal worst-pattern Bell fidelity tends to one for m ≪ √n and to one half for m ≫ √n. When m/√n has a positive finite limit, fidelity tends to (1+A)/2 for a wrapped Gaussian affinity A.

**Conditions and limits.** Even 2 ≤ m ≤ 2n and a fixed erased fraction strictly between zero and half. The decoder knows the pattern. Only one pulse is required and collective implementation costs are unrestricted.

[Original source](https://github.com/GoGoKo699/Transversal-Phase-Resolution/blob/2b6a03be49691cf54a1f8fb63d2a1defb2600ff8/README.md#L3-L11) · [Project record](../projects/Transversal-Phase-Resolution.json)

**Terminology** · flagged loss · heralded recovery · transversal phase gate · wrapped charge distributions · wrapped Gaussian affinity

**References and methods used** · [How does allowing a change of rotation axis affect heralded recovery after erasure?](../answers/storage-s-z.md#transversal-rotation-erasure)

**Referenced by** · [How does allowing a change of rotation axis affect heralded recovery after erasure?](../answers/storage-s-z.md#transversal-rotation-erasure)

## Transversal-Rotation-Erasure

**How does allowing a change of rotation axis affect heralded recovery after erasure?**

The optimal worst-case chance of exact recovery tends to one for determinant-one diagonal phases and to zero for all special unitary rotations.

**Conditions and limits.** The carrier dimension d grows, k is the integer part of its cube root and d²+k carriers encode at rate approaching one half. A known quarter is erased. The transformation acts logically on the first k qudits only.

[Original source](https://github.com/GoGoKo699/Transversal-Rotation-Erasure/blob/31ac6455ac99702a5d5e4f0500f0e8e7e236274f/README.md#L3-L18) · [Project record](../projects/Transversal-Rotation-Erasure.json)

**Terminology** · covariant code · diagonal phases · heralded erasure correction · heralded recovery · transversal gates · wrapped charge distributions

**References and methods used** · [How finely can a protected qubit resolve a transversal pulse that implements logical Z?](../answers/storage-s-z.md#transversal-phase-resolution)

**Referenced by** · [How finely can a protected qubit resolve a transversal pulse that implements logical Z?](../answers/storage-s-z.md#transversal-phase-resolution)

## Universal-Comparison-Memory

**How many quantum levels must survive a delay to certify a later qubit differs from a reference?**

For n identical pure reference copies, log₂ log₂ n + O(1) levels are necessary and sufficient for an efficiency deficit of order 1/n. Matching the exact unrestricted efficiency n/(n+1) requires all n+1 symmetric levels.

**Conditions and limits.** Classical records are free. An identical input must never trigger a click. Efficiency is the click probability for an orthogonal test qubit.

[Original source](https://github.com/GoGoKo699/Universal-Comparison-Memory/blob/67d39fedfab0c26971bf518bbd7cf4d90ceccf10/README.md#L3-L32) · [Project record](../projects/Universal-Comparison-Memory.json)

**Terminology** · delayed choice of memory task · Dicke filters · quantum reference storage · unambiguous state comparison

**Related questions**

- [How much does keeping the option to return a quantum reference cost?](../comparisons/reference-comparison-after-storage.md)

**References and methods used** · [What is the cost of reporting a direction while returning a sample of identical qubits?](../answers/storage-m-r.md#quantum-measurement-retention)

**Referenced by** · [What is the cost of reporting a direction while returning a sample of identical qubits?](../answers/storage-m-r.md#quantum-measurement-retention)

## Universal-Magic-Noise-Cost

**How many copies of an unknown noisy magic state prepare a fixed CCZ state?**

The optimal budget grows linearly in the requested noise suppression order and inversely with the minimum infidelity to the nearest stabilizer ray.

**Conditions and limits.** A fixed stabilizer protocol must be exact for every pure nonstabilizer direction without noise and meet a fixed ideal acceptance floor away from stabilizer rays.

[Original source](https://github.com/GoGoKo699/Universal-Magic-Noise-Cost/blob/5543bef7ba259600efb43ec854c444a60d30a2f8/README.md#L3-L15) · [Project record](../projects/Universal-Magic-Noise-Cost.json)

**Terminology** · CCZ distillation
