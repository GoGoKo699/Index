# Dynamics and many-body physics — S-Z

[All questions in this subject](../subjects/dynamics.md) · [All subjects](../README.md)

## Sequential-Bell-Memory

**Does classical memory help successive observers share a Bell violation above a fixed resolution?**

Adding a classical trit to the passed qubit raises the observer count from double-logarithmic to logarithmic growth in inverse resolution.

**Conditions and limits.** Alice measures once on a Bell pair. The observers have fresh uniform inputs, all trials count and there is no extra shared randomness.

[Original source](https://github.com/GoGoKo699/Sequential-Bell-Memory/blob/ebb5109c8d70a92a36438484a717daa6b20256be/README.md#L3-L9) · [Project record](../projects/Sequential-Bell-Memory.json)

**Terminology** · CHSH sharing · classical trit · sequential nonlocality

**Open at this revision.** [What is the smallest classical alphabet that improves sharing beyond a qubit alone?](https://github.com/GoGoKo699/Sequential-Bell-Memory/blob/ebb5109c8d70a92a36438484a717daa6b20256be/README.md#L20-L29)

## Sparse-Fermion-Cooling

**How quickly can a few equal absorbers cool a chain with uniform nearest-neighbor couplings?**

For fixed m≥2 sinks, optimal time at fixed survival tolerance scales as N^(2+1/m). Explicit positions and common amplitude loss N^(−1+1/m) attain it, including adjacent sites for m=2.

**Conditions and limits.** This time law concerns a single excitation on an open uniform path with fixed losses of equal strength. Resetting all excitations requires a separate argument.

[Original source](https://github.com/GoGoKo699/Sparse-Fermion-Cooling/blob/c3441f8731b29b16b625fa0e73809eb45b452eb0/README.md#L3-L15) · [Project record](../projects/Sparse-Fermion-Cooling.json)

**Terminology** · absorbing quantum walk

**References and methods used** · [How fast can a single lossy endpoint reset an entire spin chain?](../answers/dynamics-m-r.md#quantum-single-sink-reset)

**Referenced by** · [How fast can a single lossy endpoint reset an entire spin chain?](../answers/dynamics-m-r.md#quantum-single-sink-reset)

## Sparse-Quantum-Clock-Distillation

**How many retained spectral lines let a fixed number of sparse clocks supply a large register of coherent qubits?**

For r identical clocks the threshold line count is of order N^(1/r). Far below this scale the best joint fidelity tends to zero. Far above it fidelity tends to one. A Poisson average describes the crossover.

**Conditions and limits.** The same known random mask covers levels zero to N on all copies. The number r ≥ 2 is fixed. The expected line count diverges and the target size diverges more slowly than N². Clocks may be consumed.

[Original source](https://github.com/GoGoKo699/Sparse-Quantum-Clock-Distillation/blob/a7534a6af2c8e9a9a94d69a03cca13bd4ea4b9d4/README.md#L3-L9) · [Project record](../projects/Sparse-Quantum-Clock-Distillation.json)

**Terminology** · coherence conversion · phase standard distillation · quantum clocks · sparse spectra

## Spin-Diffusion-Classicalization

**When does rotational diffusion make a large spin effectively classical?**

Half-diamond distance to entanglement-breaking channels vanishes once twice the spin times dimensionless diffusion time reaches one. At any fixed lower value the distance stays positive.

**Conditions and limits.** The sharp threshold concerns isotropic rotational diffusion on one irreducible spin. Classical capacity remains within two bits of its dimensional maximum at the threshold.

[Original source](https://github.com/GoGoKo699/Spin-Diffusion-Classicalization/blob/0b981c2bf70d8da17e81ec7686d1133cc38de87f/README.md#L3-L33) · [Project record](../projects/Spin-Diffusion-Classicalization.json)

**Terminology** · spin diffusion

**Open at this revision.** [For rank-two spin diffusion, is divergence of n^(2/3)t sufficient for the whole channel to approach the entanglement-breaking set?](https://github.com/GoGoKo699/Spin-Diffusion-Classicalization/blob/0b981c2bf70d8da17e81ec7686d1133cc38de87f/README.md#L9-L11)

**References and methods used** · [Can diffusion approach an entanglement-breaking channel without ever reaching one?](../answers/dynamics-m-r.md#nonlinear-diffusion-entanglement)

**Referenced by** · [Can diffusion approach an entanglement-breaking channel without ever reaching one?](../answers/dynamics-m-r.md#nonlinear-diffusion-entanglement)

## Symmetry-Verified-Transport

**Can checking total particle number restore a noisy density wave?**

Frequent checks can approach perfect retained visibility. Any fixed gain above one costs exponentially many attempts in chain length per retained run.

**Conditions and limits.** A half-filled spin chain undergoes nearest-neighbor exchange and independent bit flips. Only runs passing every ideal charge check are retained.

[Original source](https://github.com/GoGoKo699/Symmetry-Verified-Transport/blob/82f352c15e39eb2a82e5da5e41d645dfdb7dd5be/README.md#L3-L17) · [Project record](../projects/Symmetry-Verified-Transport.json)

**Terminology** · particle number

## Tetrahedral-Dephasing-Threshold

**How much complete dephasing makes every four-path dephasing channel reproducible by classical phase noise?**

A weight of about 13.40% suffices and is necessary in the worst case. Only a regular tetrahedron of qubit rays attains it up to relabeling and rephasing.

**Conditions and limits.** The channel preserves path populations and scales coherences. The classical simulator draws jointly distributed phases independently of the input.

[Original source](https://github.com/GoGoKo699/Tetrahedral-Dephasing-Threshold/blob/55e5500757b422eadeb78f8cc86375506bffc47d/README.md#L3-L5) · [Project record](../projects/Tetrahedral-Dephasing-Threshold.json)

**Terminology** · dephasing recovery

**Open at this revision.** [Can finite-round local operations and classical communication recover the split tetrahedral phase exactly using one shared qubit pair with larger Schmidt probability 3/4?](https://github.com/GoGoKo699/Tetrahedral-Dephasing-Threshold/blob/55e5500757b422eadeb78f8cc86375506bffc47d/README.md#L21-L23)

**References and methods used** · [Can reversing dephasing require a joint measurement even when the bath records are product states?](../answers/storage-s-z.md#tetrahedral-environment-erasure)

**Referenced by** · [Can reversing dephasing require a joint measurement even when the bath records are product states?](../answers/storage-s-z.md#tetrahedral-environment-erasure)

## Thermal-Markovian-Resolution

**How many contacts expose bath memory when free dephasing looks exactly Markovian?**

At high temperature, achieving a sufficiently small fixed discrepancy requires contacts of order temperature divided by dephasing rate. One protected qubit suffices.

**Conditions and limits.** The stationary Gaussian bosonic bath has longitudinal coupling and exact calibration at all times. The observation horizon is one inverse dephasing rate.

[Original source](https://github.com/GoGoKo699/Thermal-Markovian-Resolution/blob/4d99fd5f80931b287d87cfd604d3d89f049d4b08/README.md#L3-L18) · [Project record](../projects/Thermal-Markovian-Resolution.json)

**Terminology** · finite time thermometry

**References and methods used** · [Can more samples compensate for a short evolution time when estimating thermal Fisher information?](../answers/sensing-s-z.md#thermal-fisher-time-resolution)

**Referenced by** · [Can more samples compensate for a short evolution time when estimating thermal Fisher information?](../answers/sensing-s-z.md#thermal-fisher-time-resolution)

## Twist-Averaged-Quantum-Dynamics

**Can changing one bond reduce finite-size bias in a simulation of bulk dynamics?**

Averaging opposite seam signs on a ring of length L matches the infinite-chain local expansion through order 2L minus one. Periodic evolution alone can fail at order L.

**Conditions and limits.** The input is periodic and locally charge invariant. The readout is charge invariant and nearest-neighbor transfers move one charge unit.

[Original source](https://github.com/GoGoKo699/Twist-Averaged-Quantum-Dynamics/blob/03033e38597b9ff4f5c2df5194e9b1485ab486e9/README.md#L3-L12) · [Project record](../projects/Twist-Averaged-Quantum-Dynamics.json)

**Terminology** · odd ring

**References and methods used** · [How many native pulses does a repeated second-order Trotter step require?](../answers/algorithms-m-r.md#odd-cycle-trotter-processing)

**Referenced by** · [How many native pulses does a repeated second-order Trotter step require?](../answers/algorithms-m-r.md#odd-cycle-trotter-processing)

## Unordered-Quantum-Kicks

**What can be corrected when a receiver knows the counts of unitary kicks but loses their order?**

Undoing any order compatible with the counts leaves, up to exponentially small error, an average over the closed commutator subgroup generated by the kicks.

**Conditions and limits.** Independent draws use a fixed finite alphabet. The approximation includes the complete count record and an input reference, even when the generated group is infinite.

[Original source](https://github.com/GoGoKo699/Unordered-Quantum-Kicks/blob/e89b3ceffefa991714bff3ab2479c14ba657ba3b/README.md#L3-L11) · [Project record](../projects/Unordered-Quantum-Kicks.json)

**Terminology** · commutator twirl · lost time order · unitary kick counts
