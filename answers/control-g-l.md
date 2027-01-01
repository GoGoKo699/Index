# Control, circuits and architecture — G-L

[All questions in this subject](../subjects/control.md) · [All subjects](../README.md)

## Hamiltonian-Compression-Locality

**Can exact Hamiltonian compression preserve inexpensive local field rotations?**

A constant number of spare qubits still leaves linear average two-qubit gate cost and logarithmic average depth.

**Conditions and limits.** One encoding must serve all field rotations for a good binary linear code family at a fixed nontrivial angle and small constant error.

[Original source](https://github.com/GoGoKo699/Hamiltonian-Compression-Locality/blob/2053ad0723ff46f00a52e7731d5659262f2a0cd1/README.md#L3-L9) · [Project record](../projects/Hamiltonian-Compression-Locality.json)

**Terminology** · encoded rotations · spare qubits

**Open at this revision.** [How many spare qubits first allow constant mean two-qubit depth for good codes at the prescribed angle and accuracy?](https://github.com/GoGoKo699/Hamiltonian-Compression-Locality/blob/2053ad0723ff46f00a52e7731d5659262f2a0cd1/README.md#L64-L66)

## Hopf-ansatz

**Can one circuit family prepare arbitrary pure states and their optimization directions?**

A binary Hopf tree supplies inverse coordinates, a diagonal metric and a preparation circuit for every nonzero normalized coordinate tangent.

**Conditions and limits.** The complex chart retains global phase and uses the round metric on the state-vector sphere.

[Original source](https://github.com/GoGoKo699/Hopf-ansatz/blob/e118a7cd7b4e7f84d3aa569259e261dfff2ecc14/README.md#L3-L15) · [Project record](../projects/Hopf-ansatz.json)

**Related paper** · [A Compass on the Quantum State Sphere: The Hopf Ansatz for Arbitrary Pure-State Optimization](https://arxiv.org/abs/2607.14231) · arXiv 2607.14231 · [Publication details in the source](https://github.com/GoGoKo699/Hopf-ansatz/blob/e118a7cd7b4e7f84d3aa569259e261dfff2ecc14/README.md#L3-L11)

**Terminology** · amplitude-to-angle inverse · diagonal pullback metric · Hopf tree · tangent frame · universal state-preparation circuit

**Related questions**

- [How can one circuit describe a state and its gradient directions?](../methods/hopf-tree-coordinates.md)

**References and methods used** · [Can one quantum measurement record inform an entire variational gradient?](../answers/algorithms-g-l.md#hopf-qbp)

**Referenced by** · [How many queries prepare the result of repeated gradient updates driven by one complex reflection?](../answers/algorithms-g-l.md#hopf-coherent-updates) · [How many T layers suffice to compile every column of a prescribed Hopf frame?](../answers/control-g-l.md#hopf-frame-compilation) · [Can one quantum measurement record inform an entire variational gradient?](../answers/algorithms-g-l.md#hopf-qbp)

## Hopf-Frame-Compilation

**How many T layers suffice to compile every column of a prescribed Hopf frame?**

At joint operator error 1/64, every real or phase-dressed complex magnitude frame admits T-depth 2^O(1+log\* n) with no initialized helpers. For N=2ⁿ this uses O(√N) borrowed qubits and T gates and O(N/n) elementary gates in total.

**Conditions and limits.** The joint error includes the return of borrowed work. Exact factorization of the work register has a separate depth bound. Seven layers are sometimes necessary for large n with at most one clean helper. Constant depth remains open.

[Original source](https://github.com/GoGoKo699/Hopf-Frame-Compilation/blob/fbcb5ce97487e41ba5966712a9d3174be178b7ff/README.md#L7-L171) · [Project record](../projects/Hopf-Frame-Compilation.json)

**Terminology** · Hopf tree · tangent frame

**Open at this revision.** [Can complete Hopf frames be compiled at constant T-depth under all simultaneous resource bounds of Theorem 2?](https://github.com/GoGoKo699/Hopf-Frame-Compilation/blob/fbcb5ce97487e41ba5966712a9d3174be178b7ff/README.md#L165-L171)

**Related questions**

- [When can borrowed qubits replace initialized workspace?](../routes/borrowed-qubits.md)

**References and methods used** · [Does restoring a mixed register preserve the information it shares with a reference?](../answers/control-a-f.md#borrowed-qubit-state-preparation) · [How many queries prepare the result of repeated gradient updates driven by one complex reflection?](../answers/algorithms-g-l.md#hopf-coherent-updates) · [Can one quantum measurement record inform an entire variational gradient?](../answers/algorithms-g-l.md#hopf-qbp) · [Can one circuit family prepare arbitrary pure states and their optimization directions?](../answers/control-g-l.md#hopf-ansatz)

**Referenced by** · [Does restoring a mixed register preserve the information it shares with a reference?](../answers/control-a-f.md#borrowed-qubit-state-preparation) · [How many queries prepare the result of repeated gradient updates driven by one complex reflection?](../answers/algorithms-g-l.md#hopf-coherent-updates)

## Hot-Quantum-Bus-Speed-Limit

**How does a hot oscillator limit the speed of two-qubit entanglement?**

At fixed joint accuracy and coupling strength, the minimum exchange-gate time grows as the square root of the thermal mean photon number.

**Conditions and limits.** The resonant qubits have independently bounded Jaynes–Cummings couplings and the oscillator must be returned.

[Original source](https://github.com/GoGoKo699/Hot-Quantum-Bus-Speed-Limit/blob/113149c02c274a5908f3b189f37458599719aad6/README.md#L3-L11) · [Project record](../projects/Hot-Quantum-Bus-Speed-Limit.json)

**Terminology** · hot oscillator · thermal gate

**Open at this revision.** [For a lossless bus with finite control switching slopes, what is the optimal gate duration?](https://github.com/GoGoKo699/Hot-Quantum-Bus-Speed-Limit/blob/113149c02c274a5908f3b189f37458599719aad6/README.md#L29-L29)

## Ising-Annealing-Control-Threshold

**How much transverse-field contrast lets one pinned spin orient an Ising chain quickly?**

A factor of two permits linear-time preparation. Every smaller fixed contrast can require exponential time.

**Conditions and limits.** The chain is ferromagnetic with bond strengths between one and two and begins aligned with the transverse field.

[Original source](https://github.com/GoGoKo699/Ising-Annealing-Control-Threshold/blob/6915f1b0f2d07ffcf11cafb3963bc146d3e15eda/README.md#L3-L7) · [Project record](../projects/Ising-Annealing-Control-Threshold.json)

**Terminology** · pinned spin · transverse field

## Ising-Evolution-Reversal

**What error is unavoidable when inverting an unknown Ising gate with q forward calls?**

With q between zero and n, worst-case half-diamond error is at least 1 − 2^(q−n), attained exactly when a real Hadamard matrix of order q+1 exists. A finite counting formula covers other cases.

**Conditions and limits.** Independent unknown single-site Z and pair ZZ phases. Each call is unconditional, and the attaining lookup can cost exponential time.

[Original source](https://github.com/GoGoKo699/Ising-Evolution-Reversal/blob/b753eab3a9d84f62a18a704065c447020550aa94/README.md#L3-L13) · [Project record](../projects/Ising-Evolution-Reversal.json)

**Terminology** · Hadamard matrix · inverse unitary · Ising inversion

## Ising-Quench-Calibration

**How much does an unknown common field offset cost in an Ising quench?**

Optimal worst-case quasiparticle density scales as max(1/T, √(w/T)). When wT diverges the sharp multiplier of the second term is about 0.11254 and a monotone sweep attains it.

**Conditions and limits.** Homogeneous chain in the thermodynamic limit with an offset fixed during the sweep in an interval of width w ≤ 1/2. The cost uses the actual endpoints.

[Original source](https://github.com/GoGoKo699/Ising-Quench-Calibration/blob/2bac9f3f34fa40c9996bc1797aeb365d7dec4b09/README.md#L3-L19) · [Project record](../projects/Ising-Quench-Calibration.json)

**Terminology** · offset-averaged transition bound

**References and methods used** · [How small can the density of domain walls be in a noisy Ising preparation?](../answers/control-m-r.md#noisy-ising-defect-floor)

**Referenced by** · [How small can the density of domain walls be in a noisy Ising preparation?](../answers/control-m-r.md#noisy-ising-defect-floor)

## Leakage-Limited-Gate-Speed

**How does suppressing leakage change the minimum time for a controlled-Z gate?**

Reducing peak auxiliary population sixteenfold multiplies the leading time by four with unrestricted complex modulation, eight with bounded slew and sixteen with fixed positive bandwidth.

**Conditions and limits.** The gate acts only through auxiliary levels, returns exactly and obeys a leakage cap for every input at all times.

[Original source](https://github.com/GoGoKo699/Leakage-Limited-Gate-Speed/blob/b2391e278d1a8df668b31e7df8efef64d562face/README.md#L3-L15) · [Project record](../projects/Leakage-Limited-Gate-Speed.json)

**Terminology** · auxiliary levels · CZ gate

## Local-GHZ-Stabilization

**Does the inverse Hamiltonian gap predict the mixing time for dissipative GHZ preparation?**

For a prescribed positive domain wall, optimal worst-input mixing takes a factor of the chain length longer than the inverse gap at fixed accuracy.

**Conditions and limits.** The Hamiltonian stays fixed. Bounded adjacent jumps annihilate the target and no auxiliaries are allowed.

[Original source](https://github.com/GoGoKo699/Local-GHZ-Stabilization/blob/83c7a879e263d949be622d6fec2a1fe4b27953ed/README.md#L9-L19) · [Project record](../projects/Local-GHZ-Stabilization.json)

**Terminology** · adjacent jumps · cat state · Greenberger Horne Zeilinger · one dimensional cat state · positive wall

**Open at this revision.** [What is the optimal mixing time for near-GHZ stabilization when the pair controls can be redesigned?](https://github.com/GoGoKo699/Local-GHZ-Stabilization/blob/83c7a879e263d949be622d6fec2a1fe4b27953ed/README.md#L36-L36)

**Related questions**

- [Does a Hamiltonian spectral gap determine the time to prepare a GHZ state by local dissipation?](../routes/ghz-gap-and-mixing.md)
- [Can a small steady-state error speed up local dissipative GHZ preparation?](../methods/stationary-jump-balance.md)
- [Can a small stationary error speed up preparation of a prescribed positive wall state?](../comparisons/positive-wall-mixing.md)

**References and methods used** · [Can local reservoirs stabilize a pure state with unrestricted coherent control?](../answers/control-a-f.md#dissipative-locality-accuracy) · [How large can the energy gap above a nearly perfect GHZ ground state be?](../answers/dynamics-g-l.md#ghz-ground-state-gap) · [How quickly can local dissipation prepare an approximate GHZ state?](../answers/dynamics-g-l.md#ghz-stabilization-speed-limit)

**Referenced by** · [Can local reservoirs stabilize a pure state with unrestricted coherent control?](../answers/control-a-f.md#dissipative-locality-accuracy) · [How large can the energy gap above a nearly perfect GHZ ground state be?](../answers/dynamics-g-l.md#ghz-ground-state-gap) · [How quickly can local dissipation prepare an approximate GHZ state?](../answers/dynamics-g-l.md#ghz-stabilization-speed-limit)

## Lossy-Measurement-Compatibility

**How efficient can a common detector be at low visibility for all finite quantum measurements?**

The optimum is asymptotic to d(1−p)^(d−1) uniformly for visibility p from (1+ε)ln(d)/d to one half, for any fixed positive ε.

**Conditions and limits.** Classical decoding follows a measurement made before the target is announced. The statement is relative and asymptotic in dimension d. Exact finite-dimensional equality remains unresolved.

[Original source](https://github.com/GoGoKo699/Lossy-Measurement-Compatibility/blob/0a32dff1f367c35b69cc05ee855ffe03c665859d/README.md#L3-L37) · [Project record](../projects/Lossy-Measurement-Compatibility.json)

**Terminology** · detector inefficiency · joint measurability · parent measurement · POVM simulation · weak visibility

**Open at this revision.** [Does the generalized measurement threshold equal the projective threshold exactly at finite dimension?](https://github.com/GoGoKo699/Lossy-Measurement-Compatibility/blob/0a32dff1f367c35b69cc05ee855ffe03c665859d/README.md#L18-L20)
