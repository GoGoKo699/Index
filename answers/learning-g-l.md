# Learning, inference and certification — G-L

[All questions in this subject](../subjects/learning.md) · [All subjects](../README.md)

## Gaussian-Gain-Parity-Readout

**How much Gaussian gain makes parity testing polynomial under fixed optical loss?**

The required intensity gain has order 1/(ε log(1/ε)) for parity magnitude at least ε. Amplifying a random quadrature suffices. Mixing the sample in a Gaussian interferometer cannot lower that order.

**Conditions and limits.** Fixed transmission strictly between zero and one, mean photon cap above one half and loss on every encoded mode. Gain is the largest squared quadrature stretch.

[Original source](https://github.com/GoGoKo699/Gaussian-Gain-Parity-Readout/blob/ce43886304efa34ec7309345ad542b5f3390d30d/README.md#L3-L7) · [Project record](../projects/Gaussian-Gain-Parity-Readout.json)

**Terminology** · optical parity · pilot-free parity · randomized homodyne · squeezed light · squeezing threshold · uniform fading · Wigner negativity

**Open at this revision.** [Can the parity sign under hidden uniform loss be read with order ε⁻² copies at gain at most 1/ε without a pilot?](https://github.com/GoGoKo699/Gaussian-Gain-Parity-Readout/blob/ce43886304efa34ec7309345ad542b5f3390d30d/science/squeezed-uniform-loss.md#L3-L5)

**Related questions**

- [How can I read optical parity before an unknown loss?](../routes/parity-through-loss.md)
- [How do squeezing and a reference pulse change parity readout through uniform random loss?](../comparisons/parity-hidden-uniform-loss.md)

**References and methods used** · [How much reference light restores the usual inverse-square sample cost of estimating parity before loss?](../answers/learning-m-r.md#quantum-pilot-wigner-readout)

**Referenced by** · [How much reference light restores the usual inverse-square sample cost of estimating parity before loss?](../answers/learning-m-r.md#quantum-pilot-wigner-readout)

## Gentle-Spectrum-Estimation

**Does reading a quantum spectrum sharply and adding noise later preserve entanglement as well as a gentle measurement?**

In a two-qubit example direct coupling to a noisy pointer gives entanglement fidelity 0.86728. Blurring a sharp outcome afterward gives 0.66820.

**Conditions and limits.** The detector distinguishes symmetric and antisymmetric sectors. The score tests the original purification even when the returned density matrix and reports agree.

[Original source](https://github.com/GoGoKo699/Gentle-Spectrum-Estimation/blob/65883b6c4e69985480d9d98abccf925e2d3a8536/README.md#L3-L9) · [Project record](../projects/Gentle-Spectrum-Estimation.json)

**Terminology** · measurement disturbance · nondestructive spectrum estimation · purification fidelity

**Related questions**

- [How can I estimate a spectrum while preserving entanglement with an untouched reference?](../methods/coherent-schur-pointer.md)
- [How does the coherent memory requirement change between estimation, sampling and rare signal detection?](../comparisons/causal-spectrum-memory.md)

**References and methods used** · [How much coherent memory does total-spin measurement across two batches need?](../answers/algorithms-s-z.md#schur-sampling-memory)

**Referenced by** · [How much coherent memory does total-spin measurement across two batches need?](../answers/algorithms-s-z.md#schur-sampling-memory)

## Interaction-Free-Discrimination-Rates

**When can repeated quantum interrogation distinguish devices with little damage?**

The action on safe inputs separates four possible optimal interaction costs, ranging from zero through exponential and inverse-linear decay to a positive floor.

**Conditions and limits.** The two finite-dimensional channels are known and discrimination error is fixed.

[Original source](https://github.com/GoGoKo699/Interaction-Free-Discrimination-Rates/blob/75290a0451290c3cce206384e0875b660a205855/README.md#L3-L3) · [Project record](../projects/Interaction-Free-Discrimination-Rates.json)

**Terminology** · absorption probability · quantum interrogation

## Lattice-Memory-Certification

**Can delayed basis disclosure certify how many qubits were retained?**

A fixed positive probability of recovering the entire string requires storage within a constant number of qubits of the input length.

**Conditions and limits.** The inputs are independent uniform BB84 states. Joint processing and unlimited classical records are allowed.

[Original source](https://github.com/GoGoKo699/Lattice-Memory-Certification/blob/3206ce9d7ae4d0573dfb53904b4fc62ed827ec9f/README.md#L3-L9) · [Project record](../projects/Lattice-Memory-Certification.json)

**Terminology** · delayed basis information · noisy quantum storage

**References and methods used** · [Can a quantum memory defer nonlinear correction until the final readout?](../answers/storage-m-r.md#measurement-free-memory-cost)

## Lindblad-Probe-Complexity

**Can full time traces replace distinct initial probes in identifying Lindblad generators?**

Even with complete time traces the probe count scales as the largest of 1, d/(as) and d min(r,d)/a², as for initial slopes. Here d and a are system and reference dimensions, s bounds input rank and r bounds the number of noise operators.

**Conditions and limits.** The preparations are fixed in advance. The count concerns distinct inputs with exact output access. Repetitions and tomography costs are separate.

[Original source](https://github.com/GoGoKo699/Lindblad-Probe-Complexity/blob/cc808a18e7e309b89bd74273bab9e5221a0af4cd/README.md#L3-L31) · [Project record](../projects/Lindblad-Probe-Complexity.json)

**Terminology** · generator tomography · initial slopes · Lindblad identification

## Local-Correlation-Topology

**How far apart must correlation measurements reach to identify band topology?**

The full interaction range suffices. Shorter distances can hide distinct Chern or winding numbers.

**Conditions and limits.** The model is gapped, translation invariant and free fermionic. The decoder needs bounds on the gap, strength and range.

[Original source](https://github.com/GoGoKo699/Local-Correlation-Topology/blob/35634da27d23b37561ecfcb6b22fdf76555b0583/README.md#L3-L9) · [Project record](../projects/Local-Correlation-Topology.json)

**Terminology** · band topology · Chern number · winding number

## Logical-Error-Calibration-Threshold

**Does calibrating syndrome readout make logical failure easy to estimate?**

At noise scale equal to the inverse fourth root of the row count, estimating majority failure still requires exponentially many shots in the fourth root of that count, even for known rates.

**Conditions and limits.** The Shor experiment compares rows up to distance three and limits true fault labels to at most 6u on the first row of u² sites.

[Original source](https://github.com/GoGoKo699/Logical-Error-Calibration-Threshold/blob/d5ef8ce7acfeaf32cdc97c4376fb112ad22bd39a/README.md#L7-L17) · [Project record](../projects/Logical-Error-Calibration-Threshold.json)

**Terminology** · detector calibration · directional detector errors · logical majority · noisy syndrome reports · revealed labels · Shor code · true labels

**Related questions**

- [If the syndrome detectors are calibrated, is it easy to estimate the logical error rate?](../routes/logical-error-estimation.md)
- [Does learning the detector errors make the logical majority failure probability cheap to estimate?](../comparisons/noisy-shor-comparisons.md)

**References and methods used** · [Can ordinary syndrome shots calibrate the detector on a shared face of the toric code?](../answers/learning-s-z.md#syndrome-readout-self-calibration)

**Referenced by** · [Can ordinary syndrome shots calibrate the detector on a shared face of the toric code?](../answers/learning-s-z.md#syndrome-readout-self-calibration)

## Lossy-Bosonic-Tomography

**Can homodyne tomography exploit a different known transmission on every shot?**

Weighting data by transmission makes a Laplace transform of the loss law control the copy cost. In one example the leading logarithm grows as inverse trace-distance tolerance instead of its inverse square.

**Conditions and limits.** The receiver learns the exact transmission on each shot. The unknown input is a single mode with bounded mean photon number.

[Original source](https://github.com/GoGoKo699/Lossy-Bosonic-Tomography/blob/0df6f8f31d764a687b3c766e2496bf00cfd4bd68/README.md#L3-L36) · [Project record](../projects/Lossy-Bosonic-Tomography.json)

**Terminology** · heterodyne detection · homodyne tomography · observed fading · optical reconstruction · tagged optical loss · vacuum attenuation

## Lossy-Oscillator-Readout

**How many binary detector settings are needed to estimate oscillator observables before loss?**

At half transmission three settings attain the optimal copy order while two require exponentially more copies. At 10% transmission four are necessary. At half transmission, combining up to L received copies before the bit is corrupted divides the detector penalty by L down to the ideal collective order.

**Conditions and limits.** The source has a photon cutoff and the experiment estimates one predetermined bounded observable through known vacuum loss.

[Original source](https://github.com/GoGoKo699/Lossy-Oscillator-Readout/blob/c4232a34c33cb028cf7e7f9833fd129ff596e9a0/README.md#L3-L51) · [Project record](../projects/Lossy-Oscillator-Readout.json)

**Terminology** · binary detector settings · bosonic attenuation · grouped binary reports

## Lossy-SWAP-Entanglement-Certification

**How does uncertainty about purity affect entanglement certification with lossy SWAP measurements?**

Dropping the purity promise doubles the exponential rate of the required shot count for certifying typical random pure states against biseparable alternatives.

**Conditions and limits.** Local SWAP signs are independently retained at fixed probability strictly between one third and one, with missing positions known.

[Original source](https://github.com/GoGoKo699/Lossy-SWAP-Entanglement-Certification/blob/93430b0e61ccc5b507572e1b4d666862e1e15eb0/README.md#L3-L9) · [Project record](../projects/Lossy-SWAP-Entanglement-Certification.json)

**Terminology** · genuine multipartite entanglement · missed detections

## Low-Rank-Quantum-Symmetry

**Can independent copies reveal every symmetry of a low-rank mixed state?**

A quantum algorithm recovers generators of the exact symmetry subgroup with probability at least two thirds without knowing the eigenvalues.

**Conditions and limits.** The finite abelian group action is known, rank is bounded and every nonsymmetry moves the state by a promised trace-distance gap.

[Original source](https://github.com/GoGoKo699/Low-Rank-Quantum-Symmetry/blob/9b3e644fce290fbf4ba88eb619887e8f09c0ce84/README.md#L3-L5) · [Project record](../projects/Low-Rank-Quantum-Symmetry.json)

**Terminology** · mixed state · subgroup identification

## LWE-Noise-Geometry

Source pointer only. Consult the published document for claims and assumptions.

[Original source](https://github.com/GoGoKo699/LWE-Noise-Geometry/blob/bdf763b8db92c74e4df256862cd0f5a6f876e5d4/README.md) · [Project record](../projects/LWE-Noise-Geometry.json)

**Terminology** · quantum circuit cutting

**References and methods used** · [How do two laboratories’ memory reset schedules affect circuit cutting?](../answers/algorithms-m-r.md#quantum-memory-circuit-cutting)

**Referenced by** · [How do two laboratories’ memory reset schedules affect circuit cutting?](../answers/algorithms-m-r.md#quantum-memory-circuit-cutting)
