# Communication and entanglement — M-R

[All questions in this subject](../subjects/communication.md) · [All subjects](../README.md)

## Measurement-Geometry-Superadditivity

**Can collective coding transmit quantum information when every single-qubit input has nonpositive coherent information?**

Yes. A nonempty interval of destructive measurement probabilities allows positive unassisted quantum capacity.

**Conditions and limits.** The finite ensemble of axes spans all three Bloch directions and its common symmetric reporting error lies strictly between zero and one half.

[Original source](https://github.com/GoGoKo699/Measurement-Geometry-Superadditivity/blob/df7f253c1fea439712ff64ebedade3f797bf6d0a/README.md#L3-L11) · [Project record](../projects/Measurement-Geometry-Superadditivity.json)

**Terminology** · coherent information · destructive measurement

**Related questions**

- [How can collective coding transmit qubits when the best single-use coherent information vanishes?](../methods/all-record-repetition.md)

**Referenced by** · [How many qubits must survive destructive measurements with noisy outcome records?](../answers/communication-m-r.md#quantum-monitoring-thresholds)

## Monitored-Loss-Capacity-Plateau

**Can finite optical power attain quantum capacity when some lost photons are counted?**

Finite mean energy suffices, but any finite photon ceiling per mode lowers capacity. The required ceiling grows as the square of the logarithm of inverse rate shortfall.

**Conditions and limits.** The vacuum splitter sends more light to the receiver than it loses irretrievably, and a detector reports exact counts on a third output.

[Original source](https://github.com/GoGoKo699/Monitored-Loss-Capacity-Plateau/blob/51012e0350d941c5a4960498e8a7087fb6db8cbb/README.md#L3-L7) · [Project record](../projects/Monitored-Loss-Capacity-Plateau.json)

**Terminology** · energy constraint · photon counting

**Related questions**

- [Can I replace an optimization over quantum codes by an optimization over photon-number distributions?](../methods/photon-count-reduction.md)

**References and methods used** · [Can reading lost light one mode at a time recover the leading quantum communication rate?](../answers/communication-m-r.md#optical-detector-capacity)

## Multirail-Quantum-Transfer

**When does an extra bus mode improve quantum state transfer?**

An operator-norm cap lets the longest lifetimes add up to one mode per code dimension. Under a total squared-coupling cap, the longest-lived mode alone attains optimal leading fidelity.

**Conditions and limits.** Endpoint loss tends to zero at fixed bus rates, dimensions and coupling cap in the single-excitation model.

[Original source](https://github.com/GoGoKo699/Multirail-Quantum-Transfer/blob/d0013bf07a7b2c1f4177331973494ec166bc1850/README.md#L3-L13) · [Project record](../projects/Multirail-Quantum-Transfer.json)

**Terminology** · bus lifetime · state transfer

## Noisy-GHZ-Broadcast-Cost

**When can messages to a hub improve its Bell pair yield?**

Prior reports help at every intermediate broadcast budget. With phase error 0.1 and half a broadcast bit per triple the rate rises from about 0.302684 to 0.5. Sublinear reports leave the rate at the smaller value.

**Conditions and limits.** Independent phase errors strictly between zero and one half. The hub broadcasts once and the two receivers communicate freely.

[Original source](https://github.com/GoGoKo699/Noisy-GHZ-Broadcast-Cost/blob/054b1dc819eb4981978eb102ee6311b3647f6533/README.md#L3-L25) · [Project record](../projects/Noisy-GHZ-Broadcast-Cost.json)

**Terminology** · Bell rate · GHZ distillation · GHZ phase flips · hub broadcast · receiver reports · sublinear feedback · sublinear reports

**References and methods used** · [How many noisy pairs and reverse bits does it take to distill one Bell pair?](../answers/communication-a-f.md#entanglement-distillation-feedback)

**Referenced by** · [How many noisy pairs and reverse bits does it take to distill one Bell pair?](../answers/communication-a-f.md#entanglement-distillation-feedback)

## Noisy-Port-Teleportation

**Can a collective sender measurement overcome independent errors in a port address?**

Optimal entanglement fidelity tends to one quarter. Measuring in one basis achieves the full leading excess over this baseline.

**Conditions and limits.** There are 2^m Bell pairs and m address bits, each flipped with a fixed probability between zero and one half. The receiver returns the uncorrected addressed port and every trial counts.

[Original source](https://github.com/GoGoKo699/Noisy-Port-Teleportation/blob/f255f2bcc5c70326a44741d5b76291b72a73ecd8/README.md#L3-L13) · [Project record](../projects/Noisy-Port-Teleportation.json)

**Terminology** · binary address noise · port based teleportation · uncorrected Bell ports

## Optical-Detector-Capacity

**Can reading lost light one mode at a time recover the leading quantum communication rate?**

Coherent individual measurements achieve the leading collective rate. Photon counting achieves half its leading coefficient.

**Conditions and limits.** The optical splitter has a fixed receiver fraction. The asymptotic law takes increasing energy and nearly complete collection.

[Original source](https://github.com/GoGoKo699/Optical-Detector-Capacity/blob/4184abe539bfaa6f8f73086d5fd5a5992efad2ae/README.md#L5-L17) · [Project record](../projects/Optical-Detector-Capacity.json)

**Terminology** · environment monitoring

**Related questions**

- [Can I replace an optimization over quantum codes by an optimization over photon-number distributions?](../methods/photon-count-reduction.md)

**References and methods used** · [Must a helper measure collected qubits jointly to beat the photon-counting capacity ceiling?](../answers/communication-m-r.md#partial-monitoring-capacity)

**Referenced by** · [Can finite optical power attain quantum capacity when some lost photons are counted?](../answers/communication-m-r.md#monitored-loss-capacity-plateau) · [Must a helper measure collected qubits jointly to beat the photon-counting capacity ceiling?](../answers/communication-m-r.md#partial-monitoring-capacity)

## Partial-Monitoring-Capacity

**Must a helper measure collected qubits jointly to beat the photon-counting capacity ceiling?**

Separable measurements obey the same ceiling. A joint detector on two uses can exceed it.

**Conditions and limits.** The helper sends only a classical record to the receiver and part of the environment remains inaccessible.

[Original source](https://github.com/GoGoKo699/Partial-Monitoring-Capacity/blob/8d1970ffa3dd0b3e5b4cf661911e8b5c1ea5549e/README.md#L5-L10) · [Project record](../projects/Partial-Monitoring-Capacity.json)

**Terminology** · environment monitoring

**Open at this revision.** [What is the optimal communication rate for the qubit splitter when the helper can measure two collected outputs jointly?](https://github.com/GoGoKo699/Partial-Monitoring-Capacity/blob/8d1970ffa3dd0b3e5b4cf661911e8b5c1ea5549e/README.md#L164-L169)

**References and methods used** · [Can reading lost light one mode at a time recover the leading quantum communication rate?](../answers/communication-m-r.md#optical-detector-capacity)

**Referenced by** · [Can reading lost light one mode at a time recover the leading quantum communication rate?](../answers/communication-m-r.md#optical-detector-capacity)

## Partial-Shuffle-Entanglement

**Can partially entangled pairs outperform Bell pairs when the receiver loses position labels?**

Pairs with Schmidt probabilities 95% and 5% guarantee positive rate in a regime where Bell pairs cannot.

**Conditions and limits.** Every qubit arrives, at least 40% reach their correct slots and each independently retains 75% of its Bloch vector.

[Original source](https://github.com/GoGoKo699/Partial-Shuffle-Entanglement/blob/bff201c2d4ad6aad939115c5e0fb3080cc147041/README.md#L3-L7) · [Project record](../projects/Partial-Shuffle-Entanglement.json)

**Terminology** · hidden fixed positions · partial permutation · reduced visibility · trace distance approximation · unlabeled links

**Open at this revision.** [What is the optimal entanglement distribution rate above the positive-rate threshold for a hidden partial permutation?](https://github.com/GoGoKo699/Partial-Shuffle-Entanglement/blob/bff201c2d4ad6aad939115c5e0fb3080cc147041/README.md#L11-L30)

**Related questions**

- [How can I use an intact-label memory bound when only some positions are retained?](../methods/hidden-label-approximation.md)
- [How does losing position labels affect a bit that is invisible to every pair of spins?](../comparisons/hidden-pins-one-bit.md)
- [When does retaining the slot labels let the yield grow with the batch size?](../comparisons/shuffled-spin-purity.md)

**References and methods used** · [Can two laboratories distill entanglement after losing the pairing labels?](../answers/communication-a-f.md#anonymous-bell-distillation) · [How long can spins store a bit invisible to every pairwise measurement?](../answers/storage-g-l.md#locally-thermal-memory) · [How much clean input is needed to preserve entanglement after random permutation and half loss?](../answers/communication-s-z.md#shuffled-qubit-purity-threshold)

**Referenced by** · [Can two laboratories distill entanglement after losing the pairing labels?](../answers/communication-a-f.md#anonymous-bell-distillation) · [How long can spins store a bit invisible to every pairwise measurement?](../answers/storage-g-l.md#locally-thermal-memory) · [How much clean input is needed to preserve entanglement after random permutation and half loss?](../answers/communication-s-z.md#shuffled-qubit-purity-threshold)

## Pauli-Comparison-Correlation-Cost

**How much initial correlation must real quantum sources share to compare hidden Pauli signs on a graph?**

On a three-colorable graph the correlation cost scales as the fewest edges contracted to make it bipartite, from zero error to any fixed per-edge error below 1/18.

**Conditions and limits.** Local marginal hiding only. The receiver sees two signals and shares no resource with the sources.

[Original source](https://github.com/GoGoKo699/Pauli-Comparison-Correlation-Cost/blob/6505aaf8effe27aa9c9b858b5bb52f1bdd487e23/README.md#L3-L18) · [Project record](../projects/Pauli-Comparison-Correlation-Cost.json)

**Terminology** · real quantum networks

## Pauli-Monitor-Bandwidth

**How many monitor bits are needed to transmit quantum data through uniform Pauli noise?**

Within the clean-qubit ceiling for invisible errors, h additional qubits cost h bits plus the excess of h over the number of visible unpaired phase directions, if positive. Hiding different errors in a two-wire example changes the price from one bit to two.

**Conditions and limits.** The error is uniform on a known Pauli subspace. The monitor sees its coset modulo the invisible subspace and h counts demand beyond clean qubits of the full noise. No further assistance is available.

[Original source](https://github.com/GoGoKo699/Pauli-Monitor-Bandwidth/blob/2544239fee2f562681480447cb6a758646e276c2/README.md#L3-L20) · [Project record](../projects/Pauli-Monitor-Bandwidth.json)

**Terminology** · Clifford encoding · error monitor · Pauli side information

## Photon-Entanglement-Percolation

**When can two banks recover linearly many Bell pairs after losing all vertex phases?**

Above mean degree two, linear yield is possible with high probability. At or below two even a nonvanishing chance of linear yield is impossible.

**Conditions and limits.** An Erdős–Rényi graph carries one delocalized photon per edge. Each vertex has one unknown uniform phase. Two predetermined equal banks control their own pooled vertices jointly.

[Original source](https://github.com/GoGoKo699/Photon-Entanglement-Percolation/blob/ccacb43a3dbe4ce95a8e6755a681d2c371e2e5ef/README.md#L3-L7) · [Project record](../projects/Photon-Entanglement-Percolation.json)

**Terminology** · Bell pair yield · critical random graph · Erdős–Rényi network · relay charge · single photon network · two-leaf routing · vertex phase noise

**Related questions**

- [Does recovering extensive entanglement in a random graph settle routing between two leaves?](../comparisons/leaf-bell-routing.md)

**References and methods used** · [How many single-particle Bell pairs per edge deliver one exact pair along a line?](../answers/communication-s-z.md#single-particle-bell-relay)

**Referenced by** · [How many single-particle Bell pairs per edge deliver one exact pair along a line?](../answers/communication-s-z.md#single-particle-bell-relay)

## Photonic-Swapping-Fidelity

**Can stricter click selection undo mode mismatch in photonic entanglement swapping?**

Bell fidelity is bounded by the average of one and the squared hidden-mode overlap. Accepting half of all trials already attains that bound.

**Conditions and limits.** The passive analyzer uses two photons and cannot resolve the mismatched mode. Matched auxiliary photons change the bound.

[Original source](https://github.com/GoGoKo699/Photonic-Swapping-Fidelity/blob/00301839711a66e2706bb481cc0851f1a6752331/README.md#L3-L5) · [Project record](../projects/Photonic-Swapping-Fidelity.json)

**Terminology** · entanglement swapping

**References and methods used** · [How often can one repeater turn two imperfect qutrit links into a perfect pair?](../answers/communication-m-r.md#quantum-repeater-cut-law)

**Referenced by** · [How often can one repeater turn two imperfect qutrit links into a perfect pair?](../answers/communication-m-r.md#quantum-repeater-cut-law)

## Planar-GHZ-Bell-Amplification

**Which state maximizes the exponential rate of Bell amplification with fixed noisy planar qubit detectors?**

A phase-adjusted GHZ state attains the optimal full-correlation growth rate and exposes every incompatible family in this class.

**Conditions and limits.** Each party uses the same finite collection of unbiased binary measurements in a common plane through the Bloch-sphere origin.

[Original source](https://github.com/GoGoKo699/Planar-GHZ-Bell-Amplification/blob/7a9aed2633a1dea43a7c4f797a8b5b1b421cf0d3/README.md#L16-L18) · [Project record](../projects/Planar-GHZ-Bell-Amplification.json)

**Terminology** · equatorial qubit · measurement incompatibility

## Pure-Link-Swapping-Order

**Can two inward sweeps distribute exact Bell pairs more reliably than an adaptive one-way sweep on a pure-link chain?**

Two inward sweeps with a central swap attain success of order cⁿ, optimal in order even for general finite-round local operations and classical communication. Every adaptive one-way sweep achieves at most order cⁿ/√n, and this order is attainable.

**Conditions and limits.** There are n pure links with fixed concurrence c strictly between zero and one. Each relay retires after its measurement in a single sweep. All trials count.

[Original source](https://github.com/GoGoKo699/Pure-Link-Swapping-Order/blob/b9cff456948112c53ba05df003f72211c15e5310/README.md#L3-L15) · [Project record](../projects/Pure-Link-Swapping-Order.json)

**Terminology** · adaptive relay measurements · Bell pair distribution · entanglement swapping · quantum repeater chain

## Quantum-Adaptivity-Frontier

**How much communication can be saved by measuring after a ternary message arrives?**

Exact nonadaptive simulation can need an alphabet linear in receiver dimension. With nonzero error, the worst-case order is the smaller of dimension and logarithmic inverse error.

**Conditions and limits.** The receiver has no independent input. Simulators may share arbitrary entanglement and randomness.

[Original source](https://github.com/GoGoKo699/Quantum-Adaptivity-Frontier/blob/82c518baeb090f8e46aece150c9af8e97ea94299/README.md#L3-L16) · [Project record](../projects/Quantum-Adaptivity-Frontier.json)

**Terminology** · communication alphabet · shared entanglement

## Quantum-Blind-Entanglement-Purification

**Can accepting fewer triples improve blind purification of an unknown maximally entangled state?**

Accepting both opposite-chirality outcomes maximizes the worst-case conditional fidelity and attains the highest success probability at that fidelity. Lowering the acceptance probability cannot improve the guarantee.

**Conditions and limits.** Three independent pairs share an unknown maximally entangled target. Inputs are identical isotropic pairs or have maximally mixed marginals, the target as a common eigenvector and fidelity above one half to it.

[Original source](https://github.com/GoGoKo699/Quantum-Blind-Entanglement-Purification/blob/9e537203ec4ce8d9013e8315f8234115be9ccbb1/README.md#L3-L33) · [Project record](../projects/Quantum-Blind-Entanglement-Purification.json)

**Terminology** · Schur transform · unknown Bell state

## Quantum-Capture-Limits

**Can varying receiver coupling improve quantum capture if the source freely shapes the signal?**

Maximum coupling reproduces every allowed schedule when preceded by a suitable source channel. The simulation preserves vacuum coherence and entanglement with a reference.

**Conditions and limits.** The receiver has two levels, bounded coupling and Markovian noise. Temporal encoding is unrestricted.

[Original source](https://github.com/GoGoKo699/Quantum-Capture-Limits/blob/0473a7d523648d2e29ddc12e8c9c1bbd18fc106c/README.md#L3-L5) · [Project record](../projects/Quantum-Capture-Limits.json)

**Terminology** · receiver coupling · temporal modes

## Quantum-Channel-Classical-Cost

**Which qubit channels can be simulated exactly with a finite classical message alphabet?**

A finite alphabet suffices exactly when the channel has no pure output or breaks entanglement. Unlimited input-independent shared randomness leaves the criterion unchanged.

**Conditions and limits.** The sender knows the input state. The receiver must reproduce joint measurements with an unknown local quantum system.

[Original source](https://github.com/GoGoKo699/Quantum-Channel-Classical-Cost/blob/5e3003993527277b8467fb84c1e6e3d8b6a8e565/README.md#L3-L5) · [Project record](../projects/Quantum-Channel-Classical-Cost.json)

**Terminology** · classical simulation · entanglement breaking

## Quantum-Compression-Fluctuations

**How sharply does a compressed quantum block cross its Bell-test success threshold?**

At fixed interior communication rate, the transition in the number of passed tests has width of order the cube root of block length.

**Conditions and limits.** The inputs are independent maximally mixed systems. Forward classical communication is unlimited, the quantum message is capped and no entanglement is shared in advance.

[Original source](https://github.com/GoGoKo699/Quantum-Compression-Fluctuations/blob/a633d1e2ae4845ea13f36c1cdc841809fc21df31/README.md#L7-L19) · [Project record](../projects/Quantum-Compression-Fluctuations.json)

**Terminology** · Bell pass count · quantum rate distortion

**Open at this revision.** [What is the exact optimal block success probability at a fixed positive offset on the cube-root scale?](https://github.com/GoGoKo699/Quantum-Compression-Fluctuations/blob/a633d1e2ae4845ea13f36c1cdc841809fc21df31/README.md#L11-L19)

**Related questions**

- [Do quantum coding thresholds always have a square-root correction at finite block length?](../routes/finite-block-fluctuations.md)

## Quantum-Deletion-Capacity

**How much shared entanglement halves the leading rate loss from unlocated qubit deletions?**

About half a shared Bell pair per bit of deletion-pattern entropy suffices and is necessary to leading order.

**Conditions and limits.** Independent deletions preserve survivor order but reveal only final length. The small-deletion limit follows the long-code limit.

[Original source](https://github.com/GoGoKo699/Quantum-Deletion-Capacity/blob/50a8a59c6805f578df25597ce08efc575890dbfa/README.md#L3-L17) · [Project record](../projects/Quantum-Deletion-Capacity.json)

**Terminology** · entanglement assistance · synchronization loss

**Open at this revision.** [What is the exact transmission capacity at general positive deletion probability when output length is known but deleted positions and timing labels are unavailable?](https://github.com/GoGoKo699/Quantum-Deletion-Capacity/blob/50a8a59c6805f578df25597ce08efc575890dbfa/README.md#L85-L87)

## Quantum-Detuning-Coding

**Can a single decoder protect every logical input against every allowed polynomial phase drift?**

At fixed tolerance the worst-case diamond guarantee costs log₂ K qubits up to a bounded term, where K counts distinguishable drift patterns at block resolution.

**Conditions and limits.** The polynomial degree is fixed. The uncertainty set may have many separate clusters. The precise high-fidelity constant for critical affine Gaussian drift remains open.

[Original source](https://github.com/GoGoKo699/Quantum-Detuning-Coding/blob/28999ad111a99fb99f2d506616b9889460507a11/README.md#L30-L48) · [Project record](../projects/Quantum-Detuning-Coding.json)

**Terminology** · diamond error · frequency drift · Kerr nonlinearity · uniform recovery

**Open at this revision.** [For affine Gaussian detuning of scale a n^(−3/2), what is the asymptotic dimension relative to the middle-weight dimension at fidelities above Λ(a)?](https://github.com/GoGoKo699/Quantum-Detuning-Coding/blob/28999ad111a99fb99f2d506616b9889460507a11/README.md#L40-L40)

**References and methods used** · [How many Kerr gate calls allow increasingly accurate global phase estimation?](../answers/sensing-g-l.md#kerr-phase-query-thresholds)

**Referenced by** · [How many Kerr gate calls allow increasingly accurate global phase estimation?](../answers/sensing-g-l.md#kerr-phase-query-thresholds)

## Quantum-Environment-Reconstruction

**How accurately can a receiver reconstruct the lost environment output near the identity channel?**

At distance ε from the identity, the worst reconstruction error is asymptotic to 2ε² as ε vanishes, uniformly over dimension. The ratio to ε² can exceed two at finite noise, but never exceeds 2.423.

**Conditions and limits.** The receiver knows the channel. Both errors use the full diamond norm and the channel acts on the same finite dimension at input and output.

[Original source](https://github.com/GoGoKo699/Quantum-Environment-Reconstruction/blob/2ec0dc04b72d9e1e56462da976c9d8f0d5405cb6/README.md#L3-L24) · [Project record](../projects/Quantum-Environment-Reconstruction.json)

**Terminology** · approximate degradability · complementary channel · diamond norm

**Open at this revision.** [What is the best coefficient valid at all noise strengths for recovering the environment from the channel output?](https://github.com/GoGoKo699/Quantum-Environment-Reconstruction/blob/2ec0dc04b72d9e1e56462da976c9d8f0d5405cb6/README.md#L9-L14)

## Quantum-Erasure-Converse

**Can a quantum erasure code beat the normal approximation by a growing number of qubits?**

The gap remains bounded in qubits at every fixed allowed entanglement infidelity strictly between zero and one.

**Conditions and limits.** Erasures are independent at a fixed rate strictly between zero and one half and the receiver knows the loss locations.

[Original source](https://github.com/GoGoKo699/Quantum-Erasure-Converse/blob/1882031e87316637e8fe802f8241d671ae308f0c/README.md#L3-L5) · [Project record](../projects/Quantum-Erasure-Converse.json)

**Terminology** · erasure dispersion · finite block length · normal approximation

**Open at this revision.** [Can general encoders beat the 0.308538 limiting benchmark by a constant for even k logical qubits, k² carriers and survival 1/2+1/(4k)?](https://github.com/GoGoKo699/Quantum-Erasure-Converse/blob/1882031e87316637e8fe802f8241d671ae308f0c/README.md#L9-L11)

**Related questions**

- [Do quantum coding thresholds always have a square-root correction at finite block length?](../routes/finite-block-fluctuations.md)
- [How many bits of advance warning about losses can improve a quantum memory?](../routes/forecasting-erasure.md)
- [Can successful decoding on unlikely loss patterns improve the finite-block erasure rate?](../methods/loss-count-pairing.md)
- [How does the near-half-survival Bell test change when the message grows?](../comparisons/growing-message-erasure-window.md)

**References and methods used** · [What Bell fidelity is possible when half the carriers survive on average?](../answers/communication-m-r.md#quantum-erasure-crossover)

**Referenced by** · [What Bell fidelity is possible when half the carriers survive on average?](../answers/communication-m-r.md#quantum-erasure-crossover)

## Quantum-Erasure-Crossover

**What Bell fidelity is possible when half the carriers survive on average?**

The best limiting fidelity is 75 percent for one logical qubit.

**Conditions and limits.** Erasures are independent and flagged to the receiver. The sender has no feedback, preshared entanglement or side channel.

[Original source](https://github.com/GoGoKo699/Quantum-Erasure-Crossover/blob/0f79e97e0d818a1b5eec18ac11a85def758623e0/README.md#L3-L5) · [Project record](../projects/Quantum-Erasure-Crossover.json)

**Terminology** · Bell test · flagged loss

**Open at this revision.** [For one logical qubit with independent survival probability 1/2 + c/√n and flagged survivor positions, what is the exact asymptotic Bell fidelity curve at fixed positive c?](https://github.com/GoGoKo699/Quantum-Erasure-Crossover/blob/0f79e97e0d818a1b5eec18ac11a85def758623e0/README.md#L7-L29)

**Related questions**

- [How does the near-half-survival Bell test change when the message grows?](../comparisons/growing-message-erasure-window.md)

**References and methods used** · [Can a quantum erasure code beat the normal approximation by a growing number of qubits?](../answers/communication-m-r.md#quantum-erasure-converse)

**Referenced by** · [Can a quantum erasure code beat the normal approximation by a growing number of qubits?](../answers/communication-m-r.md#quantum-erasure-converse)

## Quantum-Erasure-Routing-Rigidity

**Does nearly optimal recovery under heavy independent erasure reveal how a quantum message was routed?**

The success probabilities over survivor sets are close in mean square to those of randomly placing the message on one carrier. Even an exponentially small deficit can coexist with zero exact recovery from every singleton. For unequal independent survival probabilities with maximum below one half, near-optimal recovery also limits the weighted penalty for routing through inferior links.

**Conditions and limits.** The baseline has independent equally likely survivals below one half. The receiver sees the survivors and may reject. Success and error use a maximally entangled input.

[Original source](https://github.com/GoGoKo699/Quantum-Erasure-Routing-Rigidity/blob/da62e6f78d4506d1489ee88a5b98e0c286ef4876/README.md#L3-L26) · [Project record](../projects/Quantum-Erasure-Routing-Rigidity.json)

**Terminology** · flagged erasures · probabilistic recovery · single-carrier routing · unequal erasures

## Quantum-Exchange-Measurement-Cost

**Does resolving more exchange signs always increase entanglement cost?**

The asymptotic cost per pair drops from four Bell pairs for one sign to two for equal square-root-sized blocks, then rises for separate pair signs.

**Conditions and limits.** Two laboratories hold four-level registers and must preserve the projected state.

[Original source](https://github.com/GoGoKo699/Quantum-Exchange-Measurement-Cost/blob/5c6ca59cdb8132717e614bbf58bed5d90249aa5f/README.md#L3-L11) · [Project record](../projects/Quantum-Exchange-Measurement-Cost.json)

**Terminology** · distributed SWAP test · nondestructive measurement

**Open at this revision.** [How many shared Bell pairs per four-level register pair are asymptotically necessary to return every exchange sign and preserve the projected state with uniformly vanishing error?](https://github.com/GoGoKo699/Quantum-Exchange-Measurement-Cost/blob/5c6ca59cdb8132717e614bbf58bed5d90249aa5f/README.md#L5-L13)

## Quantum-Heralded-Phase-Reference

**Can a finite phase reference return intact after a binary phase measurement?**

Two identical signal copies allow error-free conclusive labels with exact reference return. One copy cannot produce any conclusive outcome.

**Conditions and limits.** The receiver conserves charge and may consume the pure ladder reference on abstention.

[Original source](https://github.com/GoGoKo699/Quantum-Heralded-Phase-Reference/blob/13c2b2ee2036b22b4b60c1f6b17378c95f306554/README.md#L3-L10) · [Project record](../projects/Quantum-Heralded-Phase-Reference.json)

**Terminology** · charge span · conclusive phase readout · phase token · terminal return

**Open at this revision.** [When the batch and reference sizes both equal n, what is the limiting ratio of optimal failure probabilities with exact return versus disposable use of separately optimized tokens?](https://github.com/GoGoKo699/Quantum-Heralded-Phase-Reference/blob/13c2b2ee2036b22b4b60c1f6b17378c95f306554/README.md#L17-L25)

**Related questions**

- [How expensive is it to return a quantum phase reference after a measurement?](../routes/returning-a-reference.md)
- [How much charge range is needed to read a stream without errors and return the phase token at the end?](../methods/conclusive-charge-allocation.md)
- [How much charge must a receiver retain if it can restore the phase token at the end of a word?](../comparisons/terminal-reference-return.md)

**References and methods used** · [How deeply must a phase reference be entangled for error-free sign readout?](../answers/communication-a-f.md#finite-phase-reference-tradeoff) · [How much charge range lets streaming phase readout match a joint measurement?](../answers/communication-s-z.md#streaming-phase-reference-readout)

**Referenced by** · [How deeply must a phase reference be entangled for error-free sign readout?](../answers/communication-a-f.md#finite-phase-reference-tradeoff) · [How much charge range lets streaming phase readout match a joint measurement?](../answers/communication-s-z.md#streaming-phase-reference-readout)

## Quantum-Monitoring-Thresholds

**How many qubits must survive destructive measurements with noisy outcome records?**

Positive quantum capacity needs intact-transmission odds of order reporting error. A dense measurement menu can make the one-use coherent-information threshold logarithmically larger.

**Conditions and limits.** The menu is finite, the axis is known and the receiver gets an imperfect sign instead of the measured qubit.

[Original source](https://github.com/GoGoKo699/Quantum-Monitoring-Thresholds/blob/3f451dc0b63068a256f193e64f7ea8b83f2c1d6b/README.md#L3-L14) · [Project record](../projects/Quantum-Monitoring-Thresholds.json)

**Terminology** · coherent information

**Related questions**

- [How can collective coding transmit qubits when the best single-use coherent information vanishes?](../methods/all-record-repetition.md)

**References and methods used** · [Can collective coding transmit quantum information when every single-qubit input has nonpositive coherent information?](../answers/communication-m-r.md#measurement-geometry-superadditivity)

## Quantum-Multicopy-Teleportation

**How much entanglement can extra copies save in teleportation without a receiver correction?**

With n copies in dimension d, the optimal port count scales as d plus d squared divided by n.

**Conditions and limits.** The input is pure, shared pairs are independent and maximally entangled, and uniform squared fidelity is fixed above one half.

[Original source](https://github.com/GoGoKo699/Quantum-Multicopy-Teleportation/blob/873718a2d4d01aba1af6f952b7d9110b142bd686/README.md#L3-L12) · [Project record](../projects/Quantum-Multicopy-Teleportation.json)

**Terminology** · quantum program states

**Open at this revision.** [With finitely many identical pure input copies and entangled ports, what is the unrestricted optimum for heralded exact-output teleportation without receiver correction?](https://github.com/GoGoKo699/Quantum-Multicopy-Teleportation/blob/873718a2d4d01aba1af6f952b7d9110b142bd686/README.md#L75-L77)

**References and methods used** · [How many copies are needed to prepare a canonical purification when the spectrum is known?](../answers/algorithms-a-f.md#canonical-purification-cost) · [How many quantum programs are needed to compose two unknown operations?](../answers/algorithms-m-r.md#quantum-program-composition)

**Referenced by** · [How many copies are needed to prepare a canonical purification when the spectrum is known?](../answers/algorithms-a-f.md#canonical-purification-cost) · [How many quantum programs are needed to compose two unknown operations?](../answers/algorithms-m-r.md#quantum-program-composition)

## Quantum-Noise-Masking

**Does nearly hiding channel noise in each of two shares imply proximity to exactly maskable noise?**

No. A reversible encoder can suppress local distinguishability arbitrarily while the channel stays a fixed distance from all exactly maskable channels.

**Conditions and limits.** The encoder uses a pure ancilla and two outputs. Local observers can retain untouched references but cannot inspect the environment.

[Original source](https://github.com/GoGoKo699/Quantum-Noise-Masking/blob/7bd2f1f98750747657bdd4a31a5a31af7b62d8ae/README.md#L3-L5) · [Project record](../projects/Quantum-Noise-Masking.json)

**Terminology** · local indistinguishability

## Quantum-Order-Distillation

**How many noisy channel uses can herald an exact identity through order control alone?**

The minimum call count equals the least degree of a multilinear central polynomial that is not an identity.

**Conditions and limits.** The finite-dimensional channel has full Choi rank. Each independent slot is used once and the order controller supplies the success flag.

[Original source](https://github.com/GoGoKo699/Quantum-Order-Distillation/blob/2f00d79bafb4d8bc0481678bf503b19605a7ecc1/README.md#L3-L9) · [Project record](../projects/Quantum-Order-Distillation.json)

**Terminology** · coherent causal order

**References and methods used** · [Which coherent orders of identical channels can generate controller-target entanglement?](../answers/communication-m-r.md#quantum-order-entanglement)

**Referenced by** · [Which coherent orders of identical channels can generate controller-target entanglement?](../answers/communication-m-r.md#quantum-order-entanglement)

## Quantum-Order-Entanglement

**Which coherent orders of identical channels can generate controller-target entanglement?**

Some channel can generate entanglement exactly when relative permutations of the occupied orders generate a nonabelian group.

**Conditions and limits.** The criterion concerns a pure controller with nonzero amplitudes on its specified support and independent copies of the same channel.

[Original source](https://github.com/GoGoKo699/Quantum-Order-Entanglement/blob/c00e4394e916c0936b18e6300f9db78cc03f0631/README.md#L3-L15) · [Project record](../projects/Quantum-Order-Entanglement.json)

**Terminology** · coherent causal order

**References and methods used** · [How many noisy channel uses can herald an exact identity through order control alone?](../answers/communication-m-r.md#quantum-order-distillation)

**Referenced by** · [How many noisy channel uses can herald an exact identity through order control alone?](../answers/communication-m-r.md#quantum-order-distillation)

## Quantum-Permutation-Noise-Limits

**How much quantum information survives loss of particle identities?**

A uniformly permuted n-qubit block carries log₂(n+1) coherent qubits without local noise. Fixed positive independent replacement noise imposes a size-independent ceiling.

**Conditions and limits.** The ceiling allows arbitrary encodings and reference-entangled inputs.

[Original source](https://github.com/GoGoKo699/Quantum-Permutation-Noise-Limits/blob/1ae12780408c9b120a90a6dd55b1ea1fe74d62cd/README.md#L3-L5) · [Project record](../projects/Quantum-Permutation-Noise-Limits.json)

**Terminology** · unknown group action

**References and methods used** · [Does a deformed spin symmetry allow quantum capacity to grow with chain length under physical erasure?](../answers/dynamics-m-r.md#quantum-group-memory-laws)

**Referenced by** · [Does a deformed spin symmetry allow quantum capacity to grow with chain length under physical erasure?](../answers/dynamics-m-r.md#quantum-group-memory-laws)

## Quantum-Phase-Drift-Capacity

**Can a few carriers reveal the communication cost of phase drift?**

Brownian drift and random resets can produce identical few-carrier channels yet different long-train capacity losses.

**Conditions and limits.** The phase process is stationary and unknown. Ambiguity can persist even as the diagnostic window grows with decreasing noise.

[Original source](https://github.com/GoGoKo699/Quantum-Phase-Drift-Capacity/blob/05c18e27cb8de4e30282086613d6daefded0563c/README.md#L3-L9) · [Project record](../projects/Quantum-Phase-Drift-Capacity.json)

**Terminology** · Brownian drift · Brownian phase drift · hidden phase path · phase channel redundancy · phase diffusion · phase resets · random phase drift

**Open at this revision.** [How many carriers are needed to estimate phase-drift redundancy to prescribed relative accuracy for stationary independent increments?](https://github.com/GoGoKo699/Quantum-Phase-Drift-Capacity/blob/05c18e27cb8de4e30282086613d6daefded0563c/README.md#L13-L19)

**Related questions**

- [How can a correlated phase process be bounded using second moments?](../methods/gaussian-covariance-bound.md)

**References and methods used** · [How much energy remains after discharging n spins with one unknown common equatorial phase?](../answers/thermodynamics-m-r.md#phase-blind-work-extraction) · [How expensive is it to distinguish weak phase streams when some qubits are lost?](../answers/learning-m-r.md#quantum-phase-noise-readout) · [Can adapting the pairing of heralds improve the probability of a perfect Bell pair?](../answers/communication-m-r.md#quantum-timestamped-entanglement)

**Referenced by** · [Can measurements of higher optical correlations determine a laser beam’s entropy rate?](../answers/dynamics-g-l.md#laser-von-neumann-entropy) · [How much energy remains after discharging n spins with one unknown common equatorial phase?](../answers/thermodynamics-m-r.md#phase-blind-work-extraction) · [How expensive is it to distinguish weak phase streams when some qubits are lost?](../answers/learning-m-r.md#quantum-phase-noise-readout) · [Can adapting the pairing of heralds improve the probability of a perfect Bell pair?](../answers/communication-m-r.md#quantum-timestamped-entanglement)

## Quantum-Phase-Reference-Lifetime

**How large a phase reference keeps mistakes below a prescribed allowance in immediate sign readout?**

For at most k mistakes on n signs, one ladder needs order √n/(k+1)^(1/4) charge levels. With neutral quantum memory the order is √(n/(k+1)) times (log(k+2))^(3/2).

**Conditions and limits.** One aligned token, phase-covariant operations and fixed passing probability are assumed. The laws are uniform for k up to a fixed fraction below half of n and also hold for every input word.

[Original source](https://github.com/GoGoKo699/Quantum-Phase-Reference-Lifetime/blob/d6f620f62f9d4843f2543723fed1686b267a6ef6/README.md#L3-L36) · [Project record](../projects/Quantum-Phase-Reference-Lifetime.json)

**Terminology** · charge span · neutral memory · per sign error · stream of signs

## Quantum-Phase-Reference-Routing

**Can distant nodes share a Bell pair despite unknown local phases?**

Local excitation counting preserves interference between routes, allowing an encoded Bell pair with fixed excitation number at each endpoint.

**Conditions and limits.** All modes at a node share one phase. The exact success law uses internally disjoint routes in one batch.

[Original source](https://github.com/GoGoKo699/Quantum-Phase-Reference-Routing/blob/e06a13a688ccee0faa5425c2a9f60dc62075fe84/README.md#L3-L13) · [Project record](../projects/Quantum-Phase-Reference-Routing.json)

**Terminology** · entanglement routing

**Open at this revision.** [For two distinct same-color terminals on random simple four-regular bipartite graphs, does the optimal Bell extraction probability stay bounded away from zero?](https://github.com/GoGoKo699/Quantum-Phase-Reference-Routing/blob/e06a13a688ccee0faa5425c2a9f60dc62075fe84/README.md#L17-L19)

**References and methods used** · [How many links per node preserve extensive entanglement after local number dephasing?](../answers/communication-a-f.md#entanglement-valence-threshold)

**Referenced by** · [How many links per node preserve extensive entanglement after local number dephasing?](../answers/communication-a-f.md#entanglement-valence-threshold)

## Quantum-Phase-Slip-Coding

**How much redundancy protects quantum information against unknown phase jumps?**

With n labelled qubits and at most s=o(n) jumps, the optimal redundancy is ((3s+1)/2) log₂(n/(s+1)) + O(s+1). Each hidden cut adds a full logarithm beyond the half logarithm per stretch.

**Conditions and limits.** One code must handle every phase schedule at fixed positive worst-case half-diamond error below one. There is no pilot channel, shared entanglement or feedback.

[Original source](https://github.com/GoGoKo699/Quantum-Phase-Slip-Coding/blob/3343ca9c29dc742108ec566c10d8f7726b69dbb3/README.md#L3-L29) · [Project record](../projects/Quantum-Phase-Slip-Coding.json)

**Terminology** · phase jumps · piecewise constant dephasing · quantum coding

## Quantum-Polarization-Loss-Coding

**Can a polarization link carry quantum information when its loss axes change?**

For coherence blocks of four or more carriers, positive rate is possible exactly when the squared singular values sum to more than one.

**Conditions and limits.** Labeled carriers in each block experience a common filter, whose axes can change arbitrarily between blocks.

[Original source](https://github.com/GoGoKo699/Quantum-Polarization-Loss-Coding/blob/70fdb73be3b69d40a67b36748ba27d2b0a7c7d3e/README.md#L3-L7) · [Project record](../projects/Quantum-Polarization-Loss-Coding.json)

**Terminology** · optical handedness

**References and methods used** · [When does quantum memory help identify the handedness of three Bloch vectors?](../answers/sensing-m-r.md#quantum-chirality-receiver)

**Referenced by** · [When does quantum memory help identify the handedness of three Bloch vectors?](../answers/sensing-m-r.md#quantum-chirality-receiver)

## Quantum-Repeater-Cut-Law

**How often can one repeater turn two imperfect qutrit links into a perfect pair?**

The optimal success probability is 12% for two identical links that each convert with 30% probability. Cyclic Bell swapping with optimal filtering reaches 9%. With n copies per pure link, the correction of order √n depends jointly on all minimum entropy cuts. Two equal fluctuating links in series succeed with probability tending to one quarter at the leading rate.

**Conditions and limits.** The single-copy comparison uses pure links with Schmidt probabilities 0.8, 0.1 and 0.1.

[Original source](https://github.com/GoGoKo699/Quantum-Repeater-Cut-Law/blob/49886bfe367705b0d37385a5aa6f4a51929715f5/README.md#L3-L36) · [Project record](../projects/Quantum-Repeater-Cut-Law.json)

**Terminology** · entanglement swapping

**References and methods used** · [Can stricter click selection undo mode mismatch in photonic entanglement swapping?](../answers/communication-m-r.md#photonic-swapping-fidelity)

**Referenced by** · [Can stricter click selection undo mode mismatch in photonic entanglement swapping?](../answers/communication-m-r.md#photonic-swapping-fidelity)

## Quantum-Repeater-Memory-Limits

**Can a repeater chain maintain a constant rate with noisy memories?**

Using segments from the preceding slot achieves a positive constant rate. Schedules with only sublinearly many reversals of link birth times have exponentially small rate.

**Conditions and limits.** Each edge succeeds half the time. Memory lifetime in slots is 80% of the edge count, with ideal endpoints and no intermediate purification.

[Original source](https://github.com/GoGoKo699/Quantum-Repeater-Memory-Limits/blob/48fe22c5604c03384e44bf8a3889496c163e7931/README.md#L3-L7) · [Project record](../projects/Quantum-Repeater-Memory-Limits.json)

**Terminology** · link scheduling

**Open at this revision.** [For depolarizing memory lifetime growing linearly with chain length, where is the transition out of exponential rate suppression across all allowed repeater scheduling policies?](https://github.com/GoGoKo699/Quantum-Repeater-Memory-Limits/blob/48fe22c5604c03384e44bf8a3889496c163e7931/README.md#L73-L83)

## Quantum-Repeater-Purification

**How fast can the number of repeater links grow while the chain still delivers a positive Bell-pair rate?**

With independent survival η and conditional phase error p, the critical natural logarithm of link count per attempted pair is −ln(1−η+2η√(p(1−p))). Partly depleted links with phase errors can determine the threshold.

**Conditions and limits.** The chain has independent links and counts every trial. The exponent describes a growing network and differs from the finite-chain one-pair comparison.

[Original source](https://github.com/GoGoKo699/Quantum-Repeater-Purification/blob/137fdeae0e27c7a34a019403c7a8464948f11225/README.md#L3-L40) · [Project record](../projects/Quantum-Repeater-Purification.json)

**Terminology** · distance exponent · entanglement swapping · flagged losses

## Quantum-Star-GHZ-Heralding

**Can a hub improve on GHZ-basis swapping to herald an exact three-leaf GHZ state?**

For three identical links with smaller Schmidt probability 0.4, optimal success is 0.800 versus 0.704 for swapping with branchwise concentration.

**Conditions and limits.** Each leaf supplies one calibrated pair and applies a local unitary after a single joint hub measurement and broadcast.

[Original source](https://github.com/GoGoKo699/Quantum-Star-GHZ-Heralding/blob/83afdd578b6986ef43640eb4c2984908cca1669f/README.md#L3-L13) · [Project record](../projects/Quantum-Star-GHZ-Heralding.json)

**Terminology** · heralded cat state

**References and methods used** · [How much classical communication turns independent pairwise links into a multipartite GHZ state?](../answers/communication-g-l.md#ghz-communication-cost)

**Referenced by** · [How much classical communication turns independent pairwise links into a multipartite GHZ state?](../answers/communication-g-l.md#ghz-communication-cost)

## Quantum-Streaming-Memory

**How much coherent receiver storage does delayed erasure feedback require?**

At minimum delivery delay, optimal memory scales as arriving logical qubits per slot times the smaller of feedback delay and allowed erasure span.

**Conditions and limits.** Each window of twice the erasure span plus one slot confines all losses to that span. Acknowledgments are reliable.

[Original source](https://github.com/GoGoKo699/Quantum-Streaming-Memory/blob/f13d93a1308ff3c9868e8a64e34da2f7a3904112/README.md#L3-L11) · [Project record](../projects/Quantum-Streaming-Memory.json)

**Terminology** · burst erasure

## Quantum-Switch-Path-Records

**How much Bell fidelity remains when a monitored quantum switch accepts more transmissions?**

Near-perfect transmission allows acceptance up to exp(−3c/4)/4. The first additional accepted trials have Bell fidelity one third. Joint processing of the order register and output qubit cannot improve the limiting tradeoff.

**Conditions and limits.** The channels completely depolarize a qubit. A monitor records the completed set independently with probability c/n per boundary. The construction uses n! order labels.

[Original source](https://github.com/GoGoKo699/Quantum-Switch-Path-Records/blob/e3e1da7f50735c3803c19001bf40ca77cdd8ced6/README.md#L3-L15) · [Project record](../projects/Quantum-Switch-Path-Records.json)

**Terminology** · acceptance frontier · coherent permutations · conditional fidelity · depolarizing channels · indefinite causal order

## Quantum-Telescope-Entanglement-Cost

**Can two telescopes learn a photon arrival time without destroying path coherence?**

One Bell pair handles four possible time bins and five pairs handle 1,024. The path state survives even with an external reference.

**Conditions and limits.** Each block contains exactly one photon and the telescopes can exchange classical messages before their quantum memories decohere.

[Original source](https://github.com/GoGoKo699/Quantum-Telescope-Entanglement-Cost/blob/48c54f86ade354f82f3665ed82e86994c41625c9/README.md#L3-L5) · [Project record](../projects/Quantum-Telescope-Entanglement-Cost.json)

**Terminology** · collective readout · one Bell pair · single photon events · thermal light · two photons · two telescopes

**Related questions**

- [Does it help to spend one Bell pair jointly on two photons? What changes if messages can travel both ways?](../comparisons/hidden-bin-visibility.md)

**References and methods used** · [How much shared entanglement lets distant telescopes measure a faint interference fringe?](../answers/sensing-s-z.md#stellar-visibility-entanglement-cost)

**Referenced by** · [How much shared entanglement lets distant telescopes measure a faint interference fringe?](../answers/sensing-s-z.md#stellar-visibility-entanglement-cost)

## Quantum-Thermal-Correlation-Cost

**How much reservoir correlation preserves quantum communication as temperature rises?**

A separable non-Gaussian reservoir achieves bounded correlation cost. Restricting the reservoir to Gaussian states requires mutual information growing logarithmically with thermal occupation.

**Conditions and limits.** Two reservoir modes have exactly thermal marginals. Transmissivity, signal energy and a positive rate in the demonstrated range stay fixed.

[Original source](https://github.com/GoGoKo699/Quantum-Thermal-Correlation-Cost/blob/4c95d9ee7ab552479eceb2d2782653823feaf1e0/README.md#L3-L14) · [Project record](../projects/Quantum-Thermal-Correlation-Cost.json)

**Terminology** · reservoir correlations

## Quantum-Timestamped-Entanglement

**Can adapting the pairing of heralds improve the probability of a perfect Bell pair?**

In a five-label example, adaptive pairing succeeds on four of fourteen chances in the sector with one excitation at each node. Fixed pairing achieves at most three of fourteen.

**Conditions and limits.** This is a conditional success probability. The three-herald problem with phase drift and one stored qubit per node remains open.

[Original source](https://github.com/GoGoKo699/Quantum-Timestamped-Entanglement/blob/859d97f0943bd1396ee0c3b388c253ccda9d43f2/README.md#L3-L45) · [Project record](../projects/Quantum-Timestamped-Entanglement.json)

**Terminology** · adaptive pairing · hidden arrival times · phase diffusion · random phase drift · unequal herald reliability

**Open at this revision.** [For a genuine herald probability of 0.8 and the specified phase drift, what is the maximum success probability with one stored qubit per node at Bell fidelity at least (1+exp(−0.1))/2?](https://github.com/GoGoKo699/Quantum-Timestamped-Entanglement/blob/859d97f0943bd1396ee0c3b388c253ccda9d43f2/README.md#L3-L14)

**References and methods used** · [Can a few carriers reveal the communication cost of phase drift?](../answers/communication-m-r.md#quantum-phase-drift-capacity)

**Referenced by** · [Can a few carriers reveal the communication cost of phase drift?](../answers/communication-m-r.md#quantum-phase-drift-capacity)

## Quantum-Trine-Flag-Capacity

**Does measuring quantum error flags before the syndrome destroy transmission capacity?**

Early collective flag measurement gives zero capacity. Reading the syndrome first permits about 0.415 logical qubits per use, the full capacity.

**Conditions and limits.** The data undergo three equally likely Pauli errors labeled by nonorthogonal equatorial trine states.

[Original source](https://github.com/GoGoKo699/Quantum-Trine-Flag-Capacity/blob/6f710fd2d5ac41ceda6866ee352882632e7bc177/README.md#L3-L10) · [Project record](../projects/Quantum-Trine-Flag-Capacity.json)

**Terminology** · mixed flags · superadditive coherent information · trine states

**Open at this revision.** [What is the capacity with arbitrary encoded inputs for trine error flags when the retained quantum memory lies strictly between zero and one flag qubit per use?](https://github.com/GoGoKo699/Quantum-Trine-Flag-Capacity/blob/6f710fd2d5ac41ceda6866ee352882632e7bc177/README.md#L24-L28)

**References and methods used** · [How much quantum flag memory should a receiver retain until the syndrome arrives?](../answers/storage-m-r.md#quantum-flag-memory-capacity)

**Referenced by** · [How much quantum flag memory should a receiver retain until the syndrome arrives?](../answers/storage-m-r.md#quantum-flag-memory-capacity)

## Quantum-Unraveling-Cost

**Can recording parity dephasing require entanglement when unread evolution is free?**

The unread channel and a jump record need no Bell pairs. An efficient diffusive record costs logarithmically many in the time resolution at sufficiently small error.

**Conditions and limits.** The remote qubits remain available for intervention between steps. Classical communication is free and quantum communication is excluded.

[Original source](https://github.com/GoGoKo699/Quantum-Unraveling-Cost/blob/d52929c47f7f0a5e7971ea41d5dbb467cb7652f3/README.md#L3-L19) · [Project record](../projects/Quantum-Unraveling-Cost.json)

**Terminology** · continuous monitoring

## Raw-Bell-Erasure-Activation

**Do two raw Bell pairs tolerate more loss in a CHSH test than one?**

The survival threshold for violation falls from about 70.71% with one pair to 67.19% with two.

**Conditions and limits.** The pairs are independent, the transmitted halves are unencoded and only Bob learns his loss pattern. Both sides always report a binary result.

[Original source](https://github.com/GoGoKo699/Raw-Bell-Erasure-Activation/blob/b820c3dba6e43169172167782232010a94dec4ca/README.md#L3-L16) · [Project record](../projects/Raw-Bell-Erasure-Activation.json)

**Terminology** · CHSH violation

**Open at this revision.** [For three or more independent unencoded Bell pairs with flagged losses at Bob, what is the unrestricted survival threshold for CHSH violation?](https://github.com/GoGoKo699/Raw-Bell-Erasure-Activation/blob/b820c3dba6e43169172167782232010a94dec4ca/README.md#L29-L29)

## Reciprocal-Lossy-Quantum-Transfer

**How well can protected endpoints transfer a quantum excitation through a lossy chain?**

A convex program gives the exact finite-chain supremum of arrival probability. Resonant pulses approach it under the same coupling caps.

**Conditions and limits.** Only the endpoints are protected. Bulk loss rates are known and the time-dependent nearest-neighbor couplings have bounded magnitudes.

[Original source](https://github.com/GoGoKo699/Reciprocal-Lossy-Quantum-Transfer/blob/ac710b02ed2c2f1721aebf5a5fc0ab6e85ac9ad5/README.md#L3-L12) · [Project record](../projects/Reciprocal-Lossy-Quantum-Transfer.json)

**Terminology** · state transfer

## Reference-Free-Erasure-Coding

**How many qubits does a missing reference frame cost when the expected loss stays bounded?**

For fixed carrier dimension d, the optimal deficit in bits is (d−1)(d+2)/4 times log₂ n up to a bounded term. For qubits the coefficient drops from 3/2 in the singlet construction to one.

**Conditions and limits.** A single unknown rotation acts across the block. The expected number of independent flagged erasures stays bounded. Entanglement infidelity averaged over flags has a fixed tolerance between zero and one.

[Original source](https://github.com/GoGoKo699/Reference-Free-Erasure-Coding/blob/8f90469b8b6889c1ac2114e69eb6c4157c38842b/README.md#L3-L24) · [Project record](../projects/Reference-Free-Erasure-Coding.json)

**Terminology** · Littlewood–Richardson multiplicity · no shared reference frame · unordered bags

**Open at this revision.** [What is the optimal overhead when the loss probability vanishes but the expected number of flagged losses diverges?](https://github.com/GoGoKo699/Reference-Free-Erasure-Coding/blob/8f90469b8b6889c1ac2114e69eb6c4157c38842b/README.md#L55-L55)

**References and methods used** · [How reliably can a phase-covariant code recover one logical qubit exactly after erasures?](../answers/storage-a-f.md#covariant-erasure-yield) · [How many qubits survive arbitrary deletion and reordering of n packets of dimension n?](../answers/communication-s-z.md#unordered-quantum-packets)

**Referenced by** · [How reliably can a phase-covariant code recover one logical qubit exactly after erasures?](../answers/storage-a-f.md#covariant-erasure-yield) · [How many qubits survive arbitrary deletion and reordering of n packets of dimension n?](../answers/communication-s-z.md#unordered-quantum-packets)

## Remote-Entanglement-Delay-Limits

**How long can a remote receiver share simultaneous entanglement with a stationary emitter?**

The largest delay allowing entanglement is set by the source channel's entanglement-breaking time. Finite receiver memory can approach the optimal channel state.

**Conditions and limits.** The source is stationary, primitive and finite dimensional. The receiver can collect the whole purifying output coherently without feedback to the source.

[Original source](https://github.com/GoGoKo699/Remote-Entanglement-Delay-Limits/blob/703f199241e18ea7cbf7ed778771c687749f0959/README.md#L3-L16) · [Project record](../projects/Remote-Entanglement-Delay-Limits.json)

**Terminology** · propagation delay
