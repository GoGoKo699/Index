# Storage, error correction and fault tolerance — G-L

[All questions in this subject](../subjects/storage.md) · [All subjects](../README.md)

## GKP-Heralding-Photon-Cost

**How many detected photons does Gaussian heralding need to approximate a square GKP codeword?**

For a fixed codeword damped in amplitude by exp(−τN), the optimal squared fidelity tends to 1−exp(−2c) as τ decreases to zero and kτ → c ≥ 0 finite. Fock truncation achieves the limit.

**Conditions and limits.** All destructively measured photons count on each successful branch. Success probability can be arbitrarily small.

[Original source](https://github.com/GoGoKo699/GKP-Heralding-Photon-Cost/blob/d215958812364c703a3a3b228e4b299672f7d919/README.md#L3-L11) · [Project record](../projects/GKP-Heralding-Photon-Cost.json)

**Terminology** · Gottesman Kitaev Preskill · grid code · photon heralding · photon-added grid

## Hamiltonian-Quantum-Memory

**How much coherent memory does a controlled system–bath emulator need?**

Exact simulation requires the dimension of the largest occupied controllable bath factor. With less memory the optimal error equals the total weight of sectors too large to fit.

**Conditions and limits.** The Hamiltonian and initial bath state are known. Local control is complete and experiments can last arbitrarily long finite times.

[Original source](https://github.com/GoGoKo699/Hamiltonian-Quantum-Memory/blob/07c4bab22fad1c8f0ad19c9794d943402c0417b3/README.md#L3-L25) · [Project record](../projects/Hamiltonian-Quantum-Memory.json)

**Terminology** · environment simulation · persistent memory

**Open at this revision.** [For a general finite static bath under ideal local controls, what is the minimum persistent quantum memory needed to emulate the dynamics over a finite time horizon?](https://github.com/GoGoKo699/Hamiltonian-Quantum-Memory/blob/07c4bab22fad1c8f0ad19c9794d943402c0417b3/README.md#L71-L75)

## Inhomogeneous-Collective-Memory

**How long can collective noise preserve quantum information without an exact noiseless subsystem?**

Grouping spins with similar couplings and correcting once at the endpoint allows storage time quadratic in register size at an extensive payload.

**Conditions and limits.** This is an achievable storage law for a specified common field with known couplings.

[Original source](https://github.com/GoGoKo699/Inhomogeneous-Collective-Memory/blob/fc6241f2c7e682fac486617b4ce02e75c2f43138/README.md#L3-L5) · [Project record](../projects/Inhomogeneous-Collective-Memory.json)

**Terminology** · inhomogeneous broadening

**References and methods used** · [Can a larger register compensate for uncertain coupling to one common dephasing field?](../answers/storage-m-r.md#quantum-memory-calibration) · [How much information survives a single interval of collective dephasing?](../answers/storage-m-r.md#quantum-spectral-memory)

**Referenced by** · [How much information survives a single interval of collective dephasing?](../answers/storage-m-r.md#quantum-spectral-memory)

## Late-Choice-Phase-Gates

**Can a stored diagonal qutrit gate serve any pair of levels chosen after N calls?**

With lossless storage the optimal worst-case probability of failure is (1 + √(2/3) + o(1))/N. Cutting the corners of the occupation triangle supplies an optimal program.

**Conditions and limits.** Data and requested pair arrive after storage. Forward calls only, with unrestricted memory and no controlled bypass. One requested pair per program.

[Original source](https://github.com/GoGoKo699/Late-Choice-Phase-Gates/blob/b75c7274ddd60ce4e1d582ea6825d63c9c9b42ac/README.md#L3-L11) · [Project record](../projects/Late-Choice-Phase-Gates.json)

**Terminology** · delayed phase requests · phase gate retrieval · probabilistic gate retrieval · qutrit crossover · qutrit program

**References and methods used** · [Can a quantum program retain an unknown phase gate after probe losses?](../answers/storage-m-r.md#quantum-phase-gate-erasure)

**Referenced by** · [Can a quantum program retain an unknown phase gate after probe losses?](../answers/storage-m-r.md#quantum-phase-gate-erasure)

## Late-Support-Quantum-Compression

**Can one memory optimize both perfect heralded return and deterministic Bell fidelity when two occupied modes are disclosed late?**

With four modes and one retained qubit, repeating an orthonormal basis gives optimal exact success 2/3. Tetrahedral directions give optimal deterministic Bell fidelity (1+√(2/3))/2. No instrument attains both.

**Conditions and limits.** One excitation carries an arbitrary qubit across two possible modes. The pair is announced after compression. Classical storage is free.

[Original source](https://github.com/GoGoKo699/Late-Support-Quantum-Compression/blob/617ad80f995d30af74f43a6e0b4fc5047c8e5566/README.md#L3-L12) · [Project record](../projects/Late-Support-Quantum-Compression.json)

**Terminology** · arbitrary support plane · equiangular tight frames · late support information · qubit compression

**Related questions**

- [When can one compression instrument optimize two different recovery promises?](../comparisons/arbitrary-plane-recovery.md)

**References and methods used** · [How much quantum memory permits an error-free answer after a subspace orientation is revealed?](../answers/learning-a-f.md#delayed-subspace-readout)

**Referenced by** · [How much quantum memory permits an error-free answer after a subspace orientation is revealed?](../answers/learning-a-f.md#delayed-subspace-readout)

## Lattice-Logical-Decoding

**Does a low physical error rate ensure an efficient logical correction for an oscillator code?**

The code geometry can permit reliable correction while finding the correction remains computationally difficult.

**Conditions and limits.** The separation is conditional and concerns ideal lattice oscillator codes.

[Original source](https://github.com/GoGoKo699/Lattice-Logical-Decoding/blob/6c9ac7bb4341e2c2217351ec8a56175f1e8aecaa/README.md#L3-L5) · [Project record](../projects/Lattice-Logical-Decoding.json)

## Locally-Thermal-Memory

**How long can spins store a bit invisible to every pairwise measurement?**

For n spins, the best readout crosses 75% success when polarization retention is near the square root of the ratio of twice the natural logarithm of n to n.

**Conditions and limits.** Each pair is maximally mixed for either message and independent depolarization reduces polarization exponentially at unit rate.

[Original source](https://github.com/GoGoKo699/Locally-Thermal-Memory/blob/a2af322a52dc2ac1c740595462af1116fd17661b/README.md#L3-L13) · [Project record](../projects/Locally-Thermal-Memory.json)

**Terminology** · first orthogonal image · hidden pins · locally thermal states · pairwise maximally mixed · parity array · total spin readout

**Related questions**

- [How can I use an intact-label memory bound when only some positions are retained?](../methods/hidden-label-approximation.md)
- [How does losing position labels affect a bit that is invisible to every pair of spins?](../comparisons/hidden-pins-one-bit.md)

**References and methods used** · [Can a bath whose individual sites look thermal reset a whole quantum register?](../answers/thermodynamics-g-l.md#locally-thermal-correlation-cooling) · [How soon can a pure n-spin state with maximally mixed k-site marginals become orthogonal to itself?](../answers/dynamics-g-l.md#locally-thermal-orthogonality) · [Can partially entangled pairs outperform Bell pairs when the receiver loses position labels?](../answers/communication-m-r.md#partial-shuffle-entanglement)

**Referenced by** · [Can a bath whose individual sites look thermal reset a whole quantum register?](../answers/thermodynamics-g-l.md#locally-thermal-correlation-cooling) · [How soon can a pure n-spin state with maximally mixed k-site marginals become orthogonal to itself?](../answers/dynamics-g-l.md#locally-thermal-orthogonality) · [Can partially entangled pairs outperform Bell pairs when the receiver loses position labels?](../answers/communication-m-r.md#partial-shuffle-entanglement)

## Loss-Limited-Dark-Memory

**How much capacity does dark encoding cost under independent local damping?**

The worst capacity penalty grows linearly with the number of independent collective decay profiles. Disjoint pairs attain that order.

**Conditions and limits.** Storage uses the common dark subspace and each emitter has the same fixed excitation survival strictly between one half and one.

[Original source](https://github.com/GoGoKo699/Loss-Limited-Dark-Memory/blob/7b876d108f887db73223d3f3e346fb6fcce948d9/README.md#L9-L19) · [Project record](../projects/Loss-Limited-Dark-Memory.json)

**Terminology** · collective decay · dark states

**Related questions**

- [Does a dark state guarantee a reliable quantum memory?](../routes/dark-state-storage.md)
- [If collective emission vanishes on the code, what can still limit dark memory?](../comparisons/dark-memory-loss-crossover.md)

**References and methods used** · [How much quantum information can a dark space store under collective emission?](../answers/storage-m-r.md#multimode-dark-memory)

**Referenced by** · [How much quantum information can a dark space store under collective emission?](../answers/storage-m-r.md#multimode-dark-memory)
