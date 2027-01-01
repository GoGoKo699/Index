# Dynamics and many-body physics — A-F

[All questions in this subject](../subjects/dynamics.md) · [All subjects](../README.md)

## Autonomous-Markovian-Noise

**Can a finite autonomous environment mimic Markovian dephasing under interventions?**

A closed bath achieves logarithmic memory, square-root interaction strength and linear spectral width in the number of allowed interventions.

**Conditions and limits.** The construction concerns qubit dephasing over a fixed observation time equal to the inverse dephasing rate.

[Original source](https://github.com/GoGoKo699/Autonomous-Markovian-Noise/blob/3d743d7a740fff773b9b95a4bbc4f3a2afcc3785/README.md#L3-L11) · [Project record](../projects/Autonomous-Markovian-Noise.json)

**Terminology** · dephasing simulator · finite bath

**References and methods used** · [Does noncommuting coherent drift change the resolution needed to distinguish Markovian noise?](../answers/dynamics-m-r.md#markovian-resolution-limit)

## Ballistic-Density-Monitoring

**How far must a density monitor reach to preserve a ballistic transport signal?**

Convergence to the undisturbed covariance is possible exactly when detector span grows faster than the cube root of the chain length.

**Conditions and limits.** The periodic free-fermion chain has fixed positive gain on the longest nonzero density mode and translation-invariant coupling correlations.

[Original source](https://github.com/GoGoKo699/Ballistic-Density-Monitoring/blob/7a95ddd34d2b62a719ac58799930b44a5a24aed1/README.md#L3-L11) · [Project record](../projects/Ballistic-Density-Monitoring.json)

**Terminology** · density waves · homodyne detection

## Ballistic-Front-Phase-Witness

**Can coherent detection reduce the shots needed to see a phase pulse at a ballistic front?**

At fixed positive filling, mixing detector modes reduces the shot order from linear in propagation time to its two-thirds power. In vacuum both scale as its cube root.

**Conditions and limits.** This comparison uses a free-fermion chain, a fixed local excess occupation and pulse and detector widths on the front scale.

[Original source](https://github.com/GoGoKo699/Ballistic-Front-Phase-Witness/blob/0f335616ba508cd7d632e9894234af44a77e2afa/README.md#L3-L18) · [Project record](../projects/Ballistic-Front-Phase-Witness.json)

**Terminology** · occupation readout · phase mask

## Boundary-Entangling-Susceptibility

**Does a complete Schmidt spectrum predict the entanglement change from a gate crossing a cut?**

Purities at neighboring cuts also matter. In the tested circuits, heavier monitoring correlated with a lower response at fixed central spectrum.

**Conditions and limits.** The response is an average normalized linear-entropy change from one two-qubit probe. The numerical association does not establish causality.

[Original source](https://github.com/GoGoKo699/Boundary-Entangling-Susceptibility/blob/99ac4c783ee6d320bfea5974cfb167a1e3b111d4/README.md#L7-L11) · [Project record](../projects/Boundary-Entangling-Susceptibility.json)

**Terminology** · monitored circuits · Schmidt spectrum

## Boundary-Return-Resolution

**Can a probe at one end detect a large change in long-time return caused by the far end?**

The infinite-time return can change from at most 50% to above 95%. Distinguishing these chains requires exponential evolution time even with arbitrary interventions at the accessible end. A passive experiment matches that time scale.

**Conditions and limits.** The deterministic spin chains have unit nearest-neighbor coupling and differ only in the field at the inaccessible end. The controller may keep unlimited memory.

[Original source](https://github.com/GoGoKo699/Boundary-Return-Resolution/blob/4916af1074c619dbfaf4669b00f1882de645c37a/README.md#L3-L5) · [Project record](../projects/Boundary-Return-Resolution.json)

**Terminology** · boundary memory · return time · spin chain end probe · survival probability

## Causal-Threshold-Backaction

**When does entropy from a causal threshold measurement vanish on a pure input?**

Both the typical charge spread on the gap scale and the weighted information in rare distant charges must vanish. Together these conditions suffice.

**Conditions and limits.** The background is in vacuum, the measured size m obeys 2g ≤ m ≤ min(a, N−a) for gap g and threshold a, and the channel preserves definite-charge states and forbids signaling from the background.

[Original source](https://github.com/GoGoKo699/Causal-Threshold-Backaction/blob/7d1df139893897949a7a3abb5f09e409a6079405/README.md#L3-L30) · [Project record](../projects/Causal-Threshold-Backaction.json)

**Terminology** · collective charge · measurement disturbance · mixed-state charge coherence

## Current-Induced-Bound-Entanglement

**When does Markovian noise destroy all entanglement at the same time it stops distributing distillable entanglement?**

The thresholds coincide under detailed balance in the resolved-transition model. In a circulating three-level system, dephasing determines whether they split.

**Conditions and limits.** The reversible model uses separate rank-one transition jumps, a diagonal Hamiltonian, diagonal Hermitian dephasing and a faithful equilibrium distribution.

[Original source](https://github.com/GoGoKo699/Current-Induced-Bound-Entanglement/blob/7859be5a543878ee31191ff80dc4b344b0405dac/README.md#L3-L12) · [Project record](../projects/Current-Induced-Bound-Entanglement.json)

**Terminology** · Lindblad dynamics · population currents

## Dark-State-Fluorescence

**How many photons does a dark ensemble emit after losing a random fraction of its atoms?**

At fixed filling the count law averaged over loss locations is independent of the initial dark state. Below half filling the count remains bounded in distribution. At half filling the count divided by √n converges to a half-normal law of scale √(α(1−α)) for lost fraction α. At half filling, the residual spin sets a random time scale for the final photon. The centered waiting time exhibits Gumbel fluctuations.

**Conditions and limits.** Loss is instantaneous, the limiting lost fraction is strictly between zero and one, and the undriven survivors share one lowering channel.

[Original source](https://github.com/GoGoKo699/Dark-State-Fluorescence/blob/47d5c47f8064c3ac0390b7282bb3b27b79c18c52/README.md#L3-L53) · [Project record](../projects/Dark-State-Fluorescence.json)

**Terminology** · collective decay · last photon · singlet breaking · subradiance

## Dephased-Spin-Transport

**Can one network predict dissipation when many reservoirs drive interacting spins?**

The minimum network energy with reservoir log odds as boundary values bounds total entropy production within constant factors independent of the number of contacts.

**Conditions and limits.** The comparison assumes bounded degree, bounded coupling, contact rates and exchange energy changes, fixed positive dephasing and reservoir occupations bounded away from zero and one. It need not determine individual currents.

[Original source](https://github.com/GoGoKo699/Dephased-Spin-Transport/blob/b5c9c026db8e1a6cea54894aedebbace54eeb1aa/README.md#L3-L15) · [Project record](../projects/Dephased-Spin-Transport.json)

**Terminology** · absorbing boundary · long range transport · lossy end · power law

**Open at this revision.** [What are the dynamical scaling limit and exact transport coefficient of the interacting spin system at fixed positive dephasing rate?](https://github.com/GoGoKo699/Dephased-Spin-Transport/blob/b5c9c026db8e1a6cea54894aedebbace54eeb1aa/README.md#L57-L57)

**Related questions**

- [How can the slowest mode of a classical network predict quantum reset time?](../methods/absorbing-interval-spectrum.md)

**References and methods used** · [How sparse can phase noise be while retaining fast reset through one boundary port?](../answers/dynamics-m-r.md#noise-assisted-fermionic-reset)

**Referenced by** · [How sparse can phase noise be while retaining fast reset through one boundary port?](../answers/dynamics-m-r.md#noise-assisted-fermionic-reset)

## Dicke-Counting-Entanglement

**When does a total photon count leave a Dicke ensemble robustly entangled?**

For inferred interior emission fraction x, limiting distance from full separability is positive exactly above efficiency 1/(2−x), giving 2/3 at half emission. It then equals the total variation between posterior and binomial Gaussian limits.

**Conditions and limits.** Fully excited initial ensemble, one collective decay channel, independent thinning and fixed burst-window time. Finite entanglement can remain below threshold.

[Original source](https://github.com/GoGoKo699/Dicke-Counting-Entanglement/blob/911481e460136b73d469983800b5c0288f8b8806/README.md#L3-L15) · [Project record](../projects/Dicke-Counting-Entanglement.json)

**Terminology** · detector efficiency

**References and methods used** · [How many trials resolve a small transverse rotation after particle loss?](../answers/sensing-a-f.md#dicke-rotation-detection)

**Referenced by** · [How many trials resolve a small transverse rotation after particle loss?](../answers/sensing-a-f.md#dicke-rotation-detection)

## Dicke-Heralding-Limit

**How often can balanced detection herald an exact k-hole Dicke state?**

For n strictly above 4(k−1), the optimal probability is k!/n^(k−1), attained by repeated clicks in one Fourier port. Adaptive balanced mixing does not improve it.

**Conditions and limits.** Independent identical decays, full lossless collection, number resolution, no re-excitation and local phase corrections.

[Original source](https://github.com/GoGoKo699/Dicke-Heralding-Limit/blob/4b8991b6b0dde97cf7a4c46fa81e6197d094a472/README.md#L3-L23) · [Project record](../projects/Dicke-Heralding-Limit.json)

**Terminology** · adaptive jump conditioning · all-record Dicke fidelity

**Open at this revision.** [What is the exact optimal mean two-hole fidelity at a fixed power-of-two array size under adaptive balanced optics?](https://github.com/GoGoKo699/Dicke-Heralding-Limit/blob/4b8991b6b0dde97cf7a4c46fa81e6197d094a472/science/mean-fidelity.md#L1-L71)

**Related questions**

- [How much overlap with a two-hole Dicke state is possible when every record counts?](../comparisons/dicke-two-click-fidelity.md)

**References and methods used** · [Can shallow local circuits improve the leading fidelity of independent spin rotations for a Dicke target?](../answers/control-a-f.md#dicke-preparation-fidelity) · [How many states of the emitter array are invisible to all bright modes on a ring?](../answers/storage-s-z.md#spin-wave-dark-codes)

**Referenced by** · [Can shallow local circuits improve the leading fidelity of independent spin rotations for a Dicke target?](../answers/control-a-f.md#dicke-preparation-fidelity) · [How many states of the emitter array are invisible to all bright modes on a ring?](../answers/storage-s-z.md#spin-wave-dark-codes)

## Directed-Quantum-Transfer-Front

**How do unequal local decay limits affect the arrival time of a quantum state on a passive directed chain?**

The average reciprocal rate sets the propagation time per link, and the root mean square sets the width scale for uniformly bounded rates. The Gaussian front persists more generally if no single reciprocal cap contributes a macroscopic fraction of that width.

**Conditions and limits.** The passive chain uses calibrated positive local decay caps, programmed nearest-neighbor couplings and vacuum loss ports.

[Original source](https://github.com/GoGoKo699/Directed-Quantum-Transfer-Front/blob/7119580f084b7b2bc003956f2debe7691115cbc6/README.md#L3-L29) · [Project record](../projects/Directed-Quantum-Transfer-Front.json)

**Terminology** · arrival width · inhomogeneous decay · one-way state transfer · partial launch · slow sender · variable rate caps

**Related questions**

- [What does a bound on the population in transit do to state transfer?](../comparisons/capped-directed-transfer.md)

**References and methods used** · [How fast can an excitation cross a chain under an instantaneous cap on its interior population?](../answers/dynamics-m-r.md#quantum-transfer-staircase)

**Referenced by** · [How fast can an excitation cross a chain under an instantaneous cap on its interior population?](../answers/dynamics-m-r.md#quantum-transfer-staircase)

## Driven-Mechanical-Response-Limits

**Can periodic control of reciprocal springs break mechanical reciprocity?**

Yes. A four-coordinate network attains sharp limits for two response measures at different stiffness allocations.

**Conditions and limits.** The entire network has bounded stiffness. The periodic drive supplies energy.

[Original source](https://github.com/GoGoKo699/Driven-Mechanical-Response-Limits/blob/6ee97febc9f077113991cb32f3b0ce1e02f08eea/README.md#L5-L11) · [Project record](../projects/Driven-Mechanical-Response-Limits.json)

**Terminology** · nonreciprocity · stiffness modulation

## Entanglement-Trajectories

**Why can different entanglement measures show similar dynamics but disagree locally?**

They project the same Schmidt-spectrum trajectory. In the tests, a common pattern coexists with local differences in sensitivity to spectral changes.

**Conditions and limits.** The comparison uses pure states at a fixed bipartition and tests four dynamical families across six system sizes.

[Original source](https://github.com/GoGoKo699/Entanglement-Trajectories/blob/f2a2a69dd236efa1f6516b8664d55e5ce70d4e8c/README.md#L14-L16) · [Project record](../projects/Entanglement-Trajectories.json)

**Terminology** · Schmidt spectrum · spectral redistribution

## Fading-Wigner-Threshold

**Can unreported good transmissions preserve Wigner negativity through random attenuation?**

Yes. A positive probability of intensity transmission above one half suffices at any positive mean input energy. With transmission at or below one half almost surely, every averaged output has a nonnegative Wigner function.

**Conditions and limits.** One mode undergoes vacuum loss without phase drift. For infinite support no fixed photon cutoff suffices at all energies. A negative value can be tiny and far from the origin.

[Original source](https://github.com/GoGoKo699/Fading-Wigner-Threshold/blob/559e1542ca044c33832b41e6b68d84a65138466b/README.md#L3-L13) · [Project record](../projects/Fading-Wigner-Threshold.json)

**Terminology** · fading channel · random optical loss · Wigner negativity

## Fermi-Sea-Preparation-Time

**How does scheduling change the time needed to prepare a critical Fermi sea?**

An autonomous reservoir needs a nearly linear jump radius for polynomial preparation time. Scheduled nearest-neighbor controls attain the optimal linear time at whole-state overlap 0.9.

**Conditions and limits.** The ring has 4M + 2 sites and no auxiliary modes. The same translation-invariant protocol must work for every physical input. The scheduled bound limits couplings and jump strength per cell, while the autonomous bound limits dissipation per momentum pair.

[Original source](https://github.com/GoGoKo699/Fermi-Sea-Preparation-Time/blob/8af62398691d8d549a97a48538bf49c4ba4e0d59/README.md#L3-L20) · [Project record](../projects/Fermi-Sea-Preparation-Time.json)

**Terminology** · fermionic reservoir engineering · nearest-neighbor preparation · scheduled dissipation

**References and methods used** · [How far must dissipative jumps reach to prepare a critical Fermi sea?](../answers/control-a-f.md#fermi-sea-reservoir-locality)

**Referenced by** · [How far must dissipative jumps reach to prepare a critical Fermi sea?](../answers/control-a-f.md#fermi-sea-reservoir-locality)

## Fermionic-Nonunitarity-Thresholds

**How likely is successful nonunitary evolution on an unknown Slater determinant at intermediate asymmetry?**

When g grows relative to N to the power −3/2 but remains small compared with 1/N, the negative logarithm of optimal worst-case success has order gN².

**Conditions and limits.** There is one unknown specimen at fixed filling on an open Hatano–Nelson chain. Evolution ends at the specified ballistic time. Conditional error is fixed strictly between zero and one half.

[Original source](https://github.com/GoGoKo699/Fermionic-Nonunitarity-Thresholds/blob/6ecf22dce317feb343b1cd54e7b6667a7b1a7cde/README.md#L3-L9) · [Project record](../projects/Fermionic-Nonunitarity-Thresholds.json)

**Terminology** · non-Hermitian evolution · Slater determinant

**Open at this revision.** [What is the sharp coefficient of the intermediate success exponent, and how does success cross over at smaller asymmetry?](https://github.com/GoGoKo699/Fermionic-Nonunitarity-Thresholds/blob/6ecf22dce317feb343b1cd54e7b6667a7b1a7cde/README.md#L9-L34)
