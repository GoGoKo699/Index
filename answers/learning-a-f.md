# Learning, inference and certification — A-F

[All questions in this subject](../subjects/learning.md) · [All subjects](../README.md)

## Ancilla-Free-Damping-Localization

**How much protected memory helps locate a single amplitude-damping fault?**

No protected memory is needed for the first correction to optimal success. Improving the next correction by a fixed fraction needs logarithmically many protected qubits.

**Conditions and limits.** The fault site is uniform, damping strength and basis are known, and each device is used once in parallel.

[Original source](https://github.com/GoGoKo699/Ancilla-Free-Damping-Localization/blob/2a1f851ca4baffb888bd95923277f9dcceade369/README.md#L3-L14) · [Project record](../projects/Ancilla-Free-Damping-Localization.json)

**Terminology** · fault localization · protected memory

## Bell-Pair-Wiring-Recovery

**Can two separated laboratories recover the entire matching of a batch of Bell pairs?**

When d/n tends to a positive c, global success tends to exp(−1/(8c²)). Local success matches it above c = 1/e and vanishes below. One message attains the separable optimum at every finite size.

**Conditions and limits.** A uniform permutation scrambles one bank of n ideal pairs in a known basis. At equality the ratio alone does not determine the one-way limit.

[Original source](https://github.com/GoGoKo699/Bell-Pair-Wiring-Recovery/blob/0ae2631d77bc0ea3d1c18d925ce6ffb187314a59/README.md#L3-L11) · [Project record](../projects/Bell-Pair-Wiring-Recovery.json)

**Terminology** · Bell pair labels · interactive local measurement · one-way local measurement · permuted entanglement · separable measurements · unknown matching

**Related questions**

- [What can two laboratories still recover after losing the correspondence between pairs?](../routes/lost-pair-labels.md)

## Bell-Wiring-Reliability

**How large must each Bell pair be for reliable full wiring recovery at fixed acceptance a?**

For conditional error at most 1/n, the leading dimension is n√ln n / ln(1/a). Requiring zero error raises it to n² / (2 ln(1/a)). One classical message achieves both leading costs.

**Conditions and limits.** One fixed source of ideal Bell pairs, known basis, uniform permutation and fixed acceptance strictly between zero and one. No communication-length or gate-efficiency guarantee.

[Original source](https://github.com/GoGoKo699/Bell-Wiring-Reliability/blob/26edbd68243e0f86a13f01f0a260f238bc503fca/README.md#L3-L15) · [Project record](../projects/Bell-Wiring-Reliability.json)

**Terminology** · exponentially rare wiring errors · permutation with abstention

**References and methods used** · [How many shots recover a hidden pairing when one side must reset and both sides can exchange classical messages?](../answers/learning-m-r.md#quantum-hidden-source-pairing)

**Referenced by** · [How many shots recover a hidden pairing when one side must reset and both sides can exchange classical messages?](../answers/learning-m-r.md#quantum-hidden-source-pairing)

## Boundary-Population-Hamiltonian-Learning

**Can endpoint return probabilities identify an entire spin chain?**

An unshifted trace and a second trace with any known nonzero endpoint shift determine all coupling magnitudes and relative site energies.

**Conditions and limits.** Exact identification holds for finite irreducible real chains. Short observation windows can still have poor statistical sensitivity.

[Original source](https://github.com/GoGoKo699/Boundary-Population-Hamiltonian-Learning/blob/05cd73490c52bc2cb8ec508387b2152c7a90cefd/README.md#L3-L12) · [Project record](../projects/Boundary-Population-Hamiltonian-Learning.json)

**Terminology** · inverse spectral problem · return probability

**Related questions**

- [What experimental access is enough to learn an unknown Hamiltonian?](../routes/hamiltonian-access.md)

## Chern-Number-from-Snapshots

**Which part of a Chern number can orbital occupation snapshots recover?**

All finite occupation probabilities determine the absolute Chern number for one filled band in a gapped two-band lattice. Conjugation hides the sign and stacking can hide the magnitude with four orbitals.

**Conditions and limits.** The ideal measurement resolves both orbitals of a periodic two-band insulator. The result uses all finite probability laws and gives no practical sample bound.

[Original source](https://github.com/GoGoKo699/Chern-Number-from-Snapshots/blob/4e99f98b7e660d1100c4bb38c097c27e74136f12/README.md#L3-L12) · [Project record](../projects/Chern-Number-from-Snapshots.json)

**Terminology** · occupation probabilities

**References and methods used** · [Can local measurements recover a chiral index despite unknown preparation and readout errors?](../answers/learning-a-f.md#chiral-index-under-noise)

**Referenced by** · [Can local measurements recover a chiral index despite unknown preparation and readout errors?](../answers/learning-a-f.md#chiral-index-under-noise)

## Chiral-Index-Under-Noise

**Can local measurements recover a chiral index despite unknown preparation and readout errors?**

The rank of a local transfer map determines the index, even if the measured channel breaks entanglement.

**Conditions and limits.** The one-dimensional automaton has known causal range and the preparation and readout noise is invertible.

[Original source](https://github.com/GoGoKo699/Chiral-Index-Under-Noise/blob/d0a601a9843d47f1d0259997a887bd9952bab07d/README.md#L3-L12) · [Project record](../projects/Chiral-Index-Under-Noise.json)

**Terminology** · Bell window test · GNVW index · hidden replacement mask · noisy qubit shift · quantum cellular automata

**References and methods used** · [Which part of a Chern number can orbital occupation snapshots recover?](../answers/learning-a-f.md#chern-number-from-snapshots) · [How does independently flagged loss change the depth of a one-site shift on a full ring?](../answers/control-m-r.md#quantum-shift-erasure-depth)

**Referenced by** · [Which part of a Chern number can orbital occupation snapshots recover?](../answers/learning-a-f.md#chern-number-from-snapshots) · [How does independently flagged loss change the depth of a one-site shift on a full ring?](../answers/control-m-r.md#quantum-shift-erasure-depth)

## Clifford-Calibration-Shot-Cost

**How many noisy Clifford calibration shots can one Pauli prediction require?**

The worst-case execution count grows exponentially with the number of Pauli fault locations, even with just one unknown rate.

**Conditions and limits.** The target has small fixed additive error and success at least two thirds. Known fault locations count, and collective output measurements are allowed.

[Original source](https://github.com/GoGoKo699/Clifford-Calibration-Shot-Cost/blob/c5ac06c062c2548fda7cd94251c78ce919a4d39b/README.md#L3-L17) · [Project record](../projects/Clifford-Calibration-Shot-Cost.json)

**Terminology** · Clifford training circuits · Pauli fault calibration

## Coherent-Block-Process-Tomography

**How much can coherent blocks reduce the query cost of quantum process tomography?**

At fixed dimensions and accuracy the optimal call count decreases as the inverse square root of the block size.

**Conditions and limits.** Each block uses parallel calls and a fresh reference. Only classical information passes between blocks, and the law covers small diamond error and block size up to the squared output dimension.

[Original source](https://github.com/GoGoKo699/Coherent-Block-Process-Tomography/blob/10c37fa287b5f602ad488b71f91864ba05bf3675/README.md#L3-L12) · [Project record](../projects/Coherent-Block-Process-Tomography.json)

**Terminology** · adaptive purity test · channel estimation · classical memory between blocks · parallel queries · small environment

**Open at this revision.** [What is the optimal query count for full process tomography when the maximum parallel block size k exceeds the square of the channel output dimension?](https://github.com/GoGoKo699/Coherent-Block-Process-Tomography/blob/10c37fa287b5f602ad488b71f91864ba05bf3675/README.md#L38-L40)

**Related questions**

- [How can I estimate output purity using only classical memory between blocks?](../methods/learned-purity-observable.md)
- [Which channel tasks benefit from keeping quantum information between calls?](../comparisons/block-kraus-purity-models.md)

**References and methods used** · [How many calls distinguish complete depolarization from a low Kraus rank channel?](../answers/learning-m-r.md#quantum-kraus-rank-testing) · [How much query depth reveals recurrence of an uncalibrated quantum evolution?](../answers/algorithms-m-r.md#quantum-recurrence-query-depth)

**Referenced by** · [How many calls distinguish complete depolarization from a low Kraus rank channel?](../answers/learning-m-r.md#quantum-kraus-rank-testing) · [How much query depth reveals recurrence of an uncalibrated quantum evolution?](../answers/algorithms-m-r.md#quantum-recurrence-query-depth)

## Coherent-Replay-Hamiltonian-Learning

**Can every local interaction be learned throughout a driven quantum pulse?**

Coherent replay of pulse prefixes recovers all coefficient waveforms in total unknown evolution time proportional to inverse precision up to logarithmic factors.

**Conditions and limits.** The finite-range Pauli pattern is known, coefficients are fixed-degree polynomials, and a compiled inverse of the current model is available.

[Original source](https://github.com/GoGoKo699/Coherent-Replay-Hamiltonian-Learning/blob/d8e24a59685414f264f2f7ca3939da17c108fa75/README.md#L3-L20) · [Project record](../projects/Coherent-Replay-Hamiltonian-Learning.json)

**Terminology** · pulse reconstruction · time-dependent interactions

**Related questions**

- [What experimental access is enough to learn an unknown Hamiltonian?](../routes/hamiltonian-access.md)

## Collective-Purity-Advantage

**Can collective measurements reduce the samples needed to detect a noisy pure source?**

Collective readout needs exponentially fewer copies than adaptive two-copy measurements when the retained polarization exceeds the inverse fourth root of three and is below one.

**Conditions and limits.** A pure state is drawn once from the Haar distribution and compared with the maximally mixed source under independent local depolarization at fixed strength.

[Original source](https://github.com/GoGoKo699/Collective-Purity-Advantage/blob/05730a0509b3f83e544b2709fa9fe685339e011d/README.md#L3-L32) · [Project record](../projects/Collective-Purity-Advantage.json)

**Terminology** · Haar state · mixedness testing

**Related questions**

- [How should I compare noisy copies of one fixed pure source with a maximally mixed source?](../methods/noise-weighted-purity.md)

**References and methods used** · [How many noisy copies distinguish an unknown pure state from the maximally mixed state?](../answers/learning-m-r.md#quantum-purity-noise-budget)

**Referenced by** · [How many noisy copies distinguish an unknown pure state from the maximally mixed state?](../answers/learning-m-r.md#quantum-purity-noise-budget)

## Compositional-Quantum-Readout

**Can training on two Clifford gates separately reveal a bit after their composition?**

Keeping paired examples and calibrating signs needs polynomially many samples. Measuring every training register immediately requires exponentially many to beat guessing by a fixed amount.

**Conditions and limits.** The ideal training pairs share the gate, input direction and hidden sign. The efficient decoder assumes ideal visibility.

[Original source](https://github.com/GoGoKo699/Compositional-Quantum-Readout/blob/5258833e405a2afe4aba2ac7693ae154ca86bef3/README.md#L3-L13) · [Project record](../projects/Compositional-Quantum-Readout.json)

**Terminology** · known sign calibration · paired demonstrations · paired specimens · Pauli measurements · signed Pauli measurements

**Related questions**

- [How can I read a bit after two unknown Clifford gates when training only shows each gate separately?](../methods/paired-pauli-readout.md)

## Correlated-Quantum-Mixedness-Testing

**Which preparation labels matter when testing correlated registers for maximal mixedness?**

Remembering a balanced split that no group crosses can match full group labels. Losing the split can increase the sample cost by the square root of the dimension.

**Conditions and limits.** Independent groups have bounded size, arbitrary internal correlations and identical single-register marginals. Collective measurements are allowed.

[Original source](https://github.com/GoGoKo699/Correlated-Quantum-Mixedness-Testing/blob/195f9faf1c43548cc8e6d40ced98987318ac4316/README.md#L3-L15) · [Project record](../projects/Correlated-Quantum-Mixedness-Testing.json)

**Terminology** · correlated samples · identity testing

## DCP-challenge

**Does the original circuit justify the proposed device verification claim?**

The authors retain the circuit on the selected branch and withdraw the original interpretation of its score.

**Conditions and limits.** The correction concerns the verification claim of the 2022 article.

[Original source](https://github.com/GoGoKo699/DCP-challenge/blob/38fe74d9fa8dc0a0d740fcf50b8b0a76ee304379/README.md#L3-L10) · [Project record](../projects/DCP-challenge.json)

## Delayed-Spin-Memory

**When does one noisy qubit improve readout of a spin axis disclosed after storage?**

For m equally likely axes and unital noise, the optimal bias is the larger of one and the Frobenius norm of the Bloch matrix, divided by √m. For amplitude damping, an advantage over classical storage occurs exactly above survival 1/3. At survival 2/5 a tilted encoder raises four-axis bias from 0.5 to about 0.52223.

**Conditions and limits.** One specimen, at least four irreducible anticommuting axes, a known memory channel, unlimited classical records and an answer on every trial. The later information is a classical label.

[Original source](https://github.com/GoGoKo699/Delayed-Spin-Memory/blob/bf37b09f12b28cf9afef7a1dcf8740c7cc5361d1/README.md#L3-L15) · [Project record](../projects/Delayed-Spin-Memory.json)

**Terminology** · amplitude damping threshold · anticommuting spin axes · Bloch matrix singular values · delayed spin readout · late classical label · quantum memory

**Open at this revision.** [What is the optimal bias for uniform axes above the amplitude-damping threshold?](https://github.com/GoGoKo699/Delayed-Spin-Memory/blob/bf37b09f12b28cf9afef7a1dcf8740c7cc5361d1/science/damping.md#L3-L5)

**Related questions**

- [Does the same amplitude-damped qubit help a late classical question and two late quantum inputs?](../comparisons/damping-and-late-information.md)

**References and methods used** · [When does quantum memory help identify the handedness of three Bloch vectors?](../answers/sensing-m-r.md#quantum-chirality-receiver)

**Referenced by** · [When does quantum memory help identify the handedness of three Bloch vectors?](../answers/sensing-m-r.md#quantum-chirality-receiver)

## Delayed-Subspace-Readout

**How much quantum memory permits an error-free answer after a subspace orientation is revealed?**

The best conclusive probability is zero for m ≤ d/2 and 2−d/m for m above d/2. At m=d/2, allowing errors instead gives guessing success approaching 1/2+1/π. For forced guesses with only L record values, the optimal bias has order min(√(m/d), m√L/d), except that m=L=1 gives zero.

**Conditions and limits.** One d-dimensional specimen encodes a fair bit in complementary maximally mixed half spaces with uniform orientation. The conclusive probability allows an unrestricted classical record.

[Original source](https://github.com/GoGoKo699/Delayed-Subspace-Readout/blob/b733ce1059c1889241c71e85651a2f3787616a9c/README.md#L3-L27) · [Project record](../projects/Delayed-Subspace-Readout.json)

**Terminology** · countable classical records · finite classical memory · late basis · postmeasurement information · unambiguous subspace discrimination

**Related questions**

- [When can one compression instrument optimize two different recovery promises?](../comparisons/arbitrary-plane-recovery.md)

**References and methods used** · [Can one memory optimize both perfect heralded return and deterministic Bell fidelity when two occupied modes are disclosed late?](../answers/storage-g-l.md#late-support-quantum-compression)

**Referenced by** · [Can one memory optimize both perfect heralded return and deterministic Bell fidelity when two occupied modes are disclosed late?](../answers/storage-g-l.md#late-support-quantum-compression)

## Dissipative-Topology-Readout

**How many lossy quantum walks are needed to resolve a winding-number transition?**

An inverse-square deadline in the bond difference reduces the required walker count to inverse-linear order. One late time window and two spatial bins suffice.

**Conditions and limits.** The calibrated chains have reversed bond order. Every start counts, including no-click trials, and click times alone cannot distinguish them.

[Original source](https://github.com/GoGoKo699/Dissipative-Topology-Readout/blob/54c7ca1c9b57f9d3692abfe478dfebcc9450400f/README.md#L3-L23) · [Project record](../projects/Dissipative-Topology-Readout.json)

**Terminology** · SSH chain · winding number

## Drifting-Quantum-Channel-Certification

**Can a single qubit certify a reflection fault whose subspace changes between blocks?**

Keeping one qubit coherent between blocks achieves zero error at the optimal constant-error query order when each block contains at least two calls.

**Conditions and limits.** The gate is either identity or a reflection of known rank at most half the dimension. Projector sequences are independent of the tester.

[Original source](https://github.com/GoGoKo699/Drifting-Quantum-Channel-Certification/blob/55b98a67407eb5d3ab9ab19d549ec17c99de0c98/README.md#L3-L11) · [Project record](../projects/Drifting-Quantum-Channel-Certification.json)

**Terminology** · gate fault · reflection oracle

## early-gradient-spectra-lora

**Can early gradient spectra guide the allocation of low-rank adaptation parameters?**

Spectral allocation lowered validation loss against an equal-cost uniform baseline in all eight seeds of the main GPT-2 test.

**Conditions and limits.** The allocation rule did not win the synthetic transformer comparison, and a different GPT-2 projection choice reversed the effect.

[Original source](https://github.com/GoGoKo699/early-gradient-spectra-lora/blob/5bf03dc1c5472b9297208a2df5da8bb44854f5da/README.md#L10-L21) · [Project record](../projects/early-gradient-spectra-lora.json)

**Terminology** · low rank adaptation

## Entangled-Causal-Witnesses

**How strongly can initial entanglement amplify a temporal witness of causal influence?**

For a noiseless reported bit, optimal trace-norm negativity scales as the allowed Schmidt number divided by the local dimension.

**Conditions and limits.** The apparatus tests a maximally entangled projector on two equal-dimensional registers. Bit flips change the dependence on the entanglement budget.

[Original source](https://github.com/GoGoKo699/Entangled-Causal-Witnesses/blob/ddd1598d9a30ff6f35ee9b7903bfbc16cbe0c9a5/README.md#L3-L11) · [Project record](../projects/Entangled-Causal-Witnesses.json)

**Terminology** · pseudo-density matrix · temporal correlations

## Entanglement-Assisted-Swap-Test

**How much of a distributed SWAP test can one shared Bell pair reproduce?**

For dimension eight a one-way protocol identifies the symmetric state with probability one third and the antisymmetric state with probability one seventh without false conclusive flags.

**Conditions and limits.** The inputs are the extremal Werner states. Classical processing of the outcomes reproduces the full decision tradeoff under the positive-partial-transpose relaxation.

[Original source](https://github.com/GoGoKo699/Entanglement-Assisted-Swap-Test/blob/73835519e229350df0cc20b4fe5d591635878554/README.md#L3-L13) · [Project record](../projects/Entanglement-Assisted-Swap-Test.json)

**Terminology** · two sample measurements

**References and methods used** · [How does quantum memory help online classification under signal drift?](../answers/learning-m-r.md#quantum-learning-under-drift)

**Referenced by** · [How does quantum memory help online classification under signal drift?](../answers/learning-m-r.md#quantum-learning-under-drift)

## Entanglement-Breaking-Query-Threshold

**When can unknown-basis channels first be distinguished by whether they break entanglement?**

In an explicit family the first positive worst-case advantage appears at exactly four thirds of the channel dimension in calls. It remains exponentially small there.

**Conditions and limits.** The unknown bases are fixed across calls. Adaptive tests with arbitrary quantum memory are allowed, and constant-confidence testing needs more queries.

[Original source](https://github.com/GoGoKo699/Entanglement-Breaking-Query-Threshold/blob/0e702687d3b732d181da8215a438060d46ed9226/README.md#L3-L11) · [Project record](../projects/Entanglement-Breaking-Query-Threshold.json)

**Terminology** · channel discrimination · Choi spectrum

**Open at this revision.** [For the promised unital channel pair in dimension 3n, how many calls achieve constant confidence when both bases are arbitrary, fixed and unknown?](https://github.com/GoGoKo699/Entanglement-Breaking-Query-Threshold/blob/0e702687d3b732d181da8215a438060d46ed9226/README.md#L3-L11)

## Entanglement-Depth-Under-Erasure

**How many selectively erased outcomes can two-setting entanglement depth tests tolerate?**

For suitable targets, bounded-copy certification tolerates one erased result per four qubits of depth deficit plus a fixed multiple of its square root.

**Conditions and limits.** The deficit grows but stays below one percent of system size. The detector can inspect the trusted product basis and outcomes before erasing visible positions.

[Original source](https://github.com/GoGoKo699/Entanglement-Depth-Under-Erasure/blob/9cf0c87b7fc5cd49421e58d203e243f5ee346dd4/README.md#L3-L20) · [Project record](../projects/Entanglement-Depth-Under-Erasure.json)

**Terminology** · lost measurement records · multipartite entanglement depth

## Erased-Bell-Sampling

**Can incomplete Bell records lower the shot cost of recovering exact Pauli symmetries?**

With fixed codimension, yield, gap and confidence, partial records reduce the required shots by a factor of order n. The time to obtain one complete report sets the scale. Replacing separate erasures by one b-site bank that reports jointly with probability q gives shot cost of order n+(k+b)/q at codimension k from 1 through n−1 and fixed gap and confidence.

**Conditions and limits.** Each shot consumes two copies without preprocessing. For independent site erasures the constants depend on yield. The bank model has a shared outage instead.

[Original source](https://github.com/GoGoKo699/Erased-Bell-Sampling/blob/6d3a2501b2c7b2393372de86f0d829c130258af7/README.md#L3-L25) · [Project record](../projects/Erased-Bell-Sampling.json)

**Terminology** · prefix kernel intersection · shared bank outage

**References and methods used** · [How many specimens reveal every exact unsigned Weyl symmetry of a qudit state?](../answers/learning-m-r.md#qudit-stabilizer-learning-cost)

**Referenced by** · [How many specimens reveal every exact unsigned Weyl symmetry of a qudit state?](../answers/learning-m-r.md#qudit-stabilizer-learning-cost)

## Erasure-Hedged-Quantum-Readout

**Can weak measurement improve comparisons when quantum storage may fail?**

At survival probability twice the reciprocal dimension, weak measurement improves the leading decision bias by 25% over projective measurement or storage alone.

**Conditions and limits.** Two sequential states are equally likely to be identical or orthogonal with random orientation. The receiver learns whether the first state survived.

[Original source](https://github.com/GoGoKo699/Erasure-Hedged-Quantum-Readout/blob/5e5c69f1c25074ec69b98138385aa3e0c1858665/README.md#L3-L13) · [Project record](../projects/Erasure-Hedged-Quantum-Readout.json)

**Terminology** · memory loss · optical resolution

**References and methods used** · [Can a classical record alone distinguish unresolved sources of different separations but equal image width?](../answers/sensing-m-r.md#quantum-superresolution-memory)

**Referenced by** · [Can a classical record alone distinguish unresolved sources of different separations but equal image width?](../answers/sensing-m-r.md#quantum-superresolution-memory)

## Fermionic-Correlation-Readout

**How do noisy occupation reports affect simultaneous readout of fermionic correlations?**

Weight each requested pair by (1−2p) to the power −2k, with k the larger of one and its distance divided by twice the depth, rounded up. Weighted Majorana and link loads determine copy cost up to logarithms.

**Conditions and limits.** The Gaussian circuit acts on a line, one copy at a time. Reports flip independently at a fixed known rate p below one half.

[Original source](https://github.com/GoGoKo699/Fermionic-Correlation-Readout/blob/928ff29a2fd04455799bd0b7f506aba0a6402cee/README.md#L3-L25) · [Project record](../projects/Fermionic-Correlation-Readout.json)

**Terminology** · joint fidelity

**References and methods used** · [How many coherent links reveal a phase between separated windows of a half-filled Fermi sea?](../answers/sensing-a-f.md#fermi-sea-phase-readout) · [How many qubits can be discarded before a degree-k Majorana observable is named?](../answers/storage-m-r.md#majorana-readout-compression) · [Can deeper local gates reduce noisy readout cost for magic-state batch fidelity?](../answers/learning-m-r.md#quantum-magic-batch-fidelity)

**Referenced by** · [How many coherent links reveal a phase between separated windows of a half-filled Fermi sea?](../answers/sensing-a-f.md#fermi-sea-phase-readout) · [How many qubits can be discarded before a degree-k Majorana observable is named?](../answers/storage-m-r.md#majorana-readout-compression) · [Can deeper local gates reduce noisy readout cost for magic-state batch fidelity?](../answers/learning-m-r.md#quantum-magic-batch-fidelity)

## Fermionic-Interaction-Readout

**How many specimens need a common fermionic mode frame to reveal an interaction?**

One or two copies cannot distinguish the chosen thermal states. Three suffice through correlations between second and fourth moments.

**Conditions and limits.** The states have equal two-point covariance and each independent batch shares a fresh hidden Haar Gaussian rotation.

[Original source](https://github.com/GoGoKo699/Fermionic-Interaction-Readout/blob/a5430557ed3ece7f85488b27b01f29fa8292f277/README.md#L3-L14) · [Project record](../projects/Fermionic-Interaction-Readout.json)

**Terminology** · four-point correlations · hidden mode frame

## Finite-Clock-Coherence-Testing

**What size quantum clock restores the full reliability of a coherence test?**

For a biased signal, clock charge span must grow faster than the number of copies. Any fixed span per copy leaves a smaller error exponent.

**Conditions and limits.** A disposable aligned clock and a charge-conserving joint measurement distinguish a pure qubit source from independent dephasing with the same charge populations.

[Original source](https://github.com/GoGoKo699/Finite-Clock-Coherence-Testing/blob/7b0b496e2e43a3df2d0fe993967cf3ab4596761a/README.md#L3-L13) · [Project record](../projects/Finite-Clock-Coherence-Testing.json)

**Terminology** · charge span · phase reference

## Floquet-Spectrum-Readout

**How many periods distinguish independent eigenphases from circular-unitary correlations?**

In dimension d with coherent horizon L the cost is order max(√d, d/L) periods. A single return probability suffices.

**Conditions and limits.** Only classical records pass between experiments. Mean success is at least two thirds under equal priors with one fixed draw, Haar eigenvectors and forward or backward periods.

[Original source](https://github.com/GoGoKo699/Floquet-Spectrum-Readout/blob/610380541c7c0364f95e57273e4e9e1f9e51af83/README.md#L3-L19) · [Project record](../projects/Floquet-Spectrum-Readout.json)

**Terminology** · amplified Bell return

**References and methods used** · [How much query depth reveals recurrence of an uncalibrated quantum evolution?](../answers/algorithms-m-r.md#quantum-recurrence-query-depth)

**Referenced by** · [How much query depth reveals recurrence of an uncalibrated quantum evolution?](../answers/algorithms-m-r.md#quantum-recurrence-query-depth)

## Four-Interval-Noise-Witness

**How does initial polarization change the shortest test of a preselected noise history?**

With nonzero polarization two intervals suffice unless speeds agree and the polarization is perpendicular to the sum of the two unit axes. Then three are needed. With no polarization the minimum is three for unequal speeds and four for equal speeds.

**Conditions and limits.** A dephasing probe couples to a bath qubit about nonparallel conditional axes. Recorded interventions share one freely chosen timing grid.

[Original source](https://github.com/GoGoKo699/Four-Interval-Noise-Witness/blob/567c5408582c30cd70676ea91bf28329f483d2d2/README.md#L3-L13) · [Project record](../projects/Four-Interval-Noise-Witness.json)

**Terminology** · bath memory · classical noise simulation · process tensor

## Four-Quench-Calibration

**How many global shifts suffice to calibrate a driven spin array and its detectors from occupation images?**

Four detunings at one fixed short duration recover signed couplings, drives, local detunings and both assignment errors in order ε⁻² log(n/δ) full-array shots for uniform error ε and failure probability δ. Three fixed settings can fail even for one spin.

**Conditions and limits.** The array has bounded degree, known ground preparation and calibrated shifts. Drives and contrast have positive floors. Assignment errors are static and independent.

[Original source](https://github.com/GoGoKo699/Four-Quench-Calibration/blob/0260bf7ed7c07c561e7b5ce45aa140cc9b718ce0/README.md#L3-L22) · [Project record](../projects/Four-Quench-Calibration.json)

**Terminology** · assignment error calibration · Hamiltonian learning · signed interactions
