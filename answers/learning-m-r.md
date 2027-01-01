# Learning, inference and certification — M-R

[All questions in this subject](../subjects/learning.md) · [All subjects](../README.md)

## Noise-Limited-Hamiltonian-Learning

**How well can local Hamiltonian terms be learned with unknown preparation and readout errors?**

A local procedure matches the worst-case limit near a dissipative boundary, where positivity restricts ambiguity.

**Conditions and limits.** A dissipator crossing the observed patch can hide a Hamiltonian change even with ideal endpoints.

[Original source](https://github.com/GoGoKo699/Noise-Limited-Hamiltonian-Learning/blob/3798ee6e89e78e743a9b3125d14994ae94da7576/README.md#L3-L5) · [Project record](../projects/Noise-Limited-Hamiltonian-Learning.json)

**Terminology** · state preparation and measurement errors

**References and methods used** · [Can two clocks with different unknown timing laws still identify all local couplings?](../answers/learning-s-z.md#two-snapshot-hamiltonian-learning)

**Referenced by** · [Can two clocks with different unknown timing laws still identify all local couplings?](../answers/learning-s-z.md#two-snapshot-hamiltonian-learning)

## Noisy-Local-Certification

**How many copies identify a known random pure state with noisy local detectors?**

Distinguishing a typical target from the maximally mixed state already requires exponentially many copies, even with adaptive bases and unlimited classical computation.

**Conditions and limits.** Each qubit gives one local report with fixed independent flip probability strictly between zero and one half.

[Original source](https://github.com/GoGoKo699/Noisy-Local-Certification/blob/f6854c29402fd0385f2e578a40ddd6d86c996a06/README.md#L3-L7) · [Project record](../projects/Noisy-Local-Certification.json)

**Terminology** · detector noise · state verification

**References and methods used** · [How much coherence reduces the calls needed to certify a shallow circuit against identity?](../answers/learning-m-r.md#quantum-shallow-circuit-certification)

**Referenced by** · [How much coherence reduces the calls needed to certify a shallow circuit against identity?](../answers/learning-m-r.md#quantum-shallow-circuit-certification)

## One-Qubit-Spectrum-Sampling

**Can a one-qubit memory detect a rare minority eigenvalue without knowing the eigenbasis?**

Yes. At minority probability 1/n the detector attains the collective limiting detection probability of 63.21%. Disjoint pairs with classical feedback reach only 39.35%.

**Conditions and limits.** The source supplies n independent copies with a common eigenbasis. False alarms on pure inputs must vanish uniformly.

[Original source](https://github.com/GoGoKo699/One-Qubit-Spectrum-Sampling/blob/68e45bb332b57533a728fad08146ba5a46a105a6/README.md#L3-L17) · [Project record](../projects/One-Qubit-Spectrum-Sampling.json)

**Terminology** · minority eigenvalue · single-qubit memory · streaming spectrum sampling · weak Schur sampling

**Related questions**

- [How does the coherent memory requirement change between estimation, sampling and rare signal detection?](../comparisons/causal-spectrum-memory.md)

**References and methods used** · [How much coherent memory does total-spin measurement across two batches need?](../answers/algorithms-s-z.md#schur-sampling-memory)

**Referenced by** · [How much coherent memory does total-spin measurement across two batches need?](../answers/algorithms-s-z.md#schur-sampling-memory)

## Online-Quantum-Readout

**Can answering observable requests online cost more than seeing the list in advance?**

At high precision, revealing one request at a time can raise dependence on request count from square-root to linear, up to logarithmic factors.

**Conditions and limits.** The known menu has at least the squared request count. The learner has coherent preparation and inverse access with unrestricted memory.

[Original source](https://github.com/GoGoKo699/Online-Quantum-Readout/blob/60ae727bc30c96d63f7921203ff1106f8c77bd9d/README.md#L3-L28) · [Project record](../projects/Online-Quantum-Readout.json)

**Terminology** · observable estimation · sequential requests

## Optical-Bell-Measurement-Error

**What average error is unavoidable in an optical Bell measurement that always reports a label?**

With N auxiliary photons the minimum error scales as the inverse square of N. Independent single-photon auxiliaries force error of at least inverse-linear order.

**Conditions and limits.** A uniformly random dual-rail Bell state enters a fixed passive interferometer with vacuum ports and ideal photon-number-resolving counters. Every record receives a label.

[Original source](https://github.com/GoGoKo699/Optical-Bell-Measurement-Error/blob/57b2f951f4d24e24f606236252ca5610a432a53f/README.md#L3-L5) · [Project record](../projects/Optical-Bell-Measurement-Error.json)

**Terminology** · ancillary photons · dual rail qubits · linear optical Bell analysis · minimum error discrimination

## Pauli-Axis-Leakage

**How much information about a hidden Pauli axis lets a real source pass two perfect sign comparisons?**

The sharp guessing probability is 1/2, compared with chance 1/3. A classical hint naming one unused axis attains it. Independent complex qubits need no such hint.

**Conditions and limits.** Three sources are independent. The two reference sources conceal the axis and pass their mutual comparison perfectly. Only the third source can leak the axis.

[Original source](https://github.com/GoGoKo699/Pauli-Axis-Leakage/blob/f87a4d6688f33020067f320f0a5c1c66a3c83b7b/README.md#L3-L15) · [Project record](../projects/Pauli-Axis-Leakage.json)

**Terminology** · axis guessing · Pauli comparison · real quantum theory

## Pauli-Error-Certification

**When must a test for a nonzero commuting Pauli Hamiltonian spend time evolving backward?**

Two m-term families of equal binary rank allow total time of order √m/ε using both signs. Forward evolution alone reaches this order for local Z and selected adjacent ZZ terms, but needs order m/ε with all Z products on a small register.

**Conditions and limits.** Test zero against operator norm at least ε, using unconditional evolutions with durations chosen in advance. Classical randomization is allowed.

[Original source](https://github.com/GoGoKo699/Pauli-Error-Certification/blob/ffb3c29aa43a16220e159d09592a0b2f1e1f0999/README.md#L3-L10) · [Project record](../projects/Pauli-Error-Certification.json)

**Terminology** · backward evolution · commuting Hamiltonian test · time reversal

## Pauli-Learning-Memory-Thresholds

**How much coherent memory allows efficient learning of a Pauli coefficient requested later?**

Polynomially many channel calls suffice exactly when the maximum requested weight times the fraction of missing side qubits grows at most logarithmically in register size.

**Conditions and limits.** Side memory is measured relative to one register of matching size. Resets are allowed and accuracy and confidence are fixed.

[Original source](https://github.com/GoGoKo699/Pauli-Learning-Memory-Thresholds/blob/3fbe052a28e46e8779eeaba9ec94278650da5fd8/README.md#L9-L19) · [Project record](../projects/Pauli-Learning-Memory-Thresholds.json)

**Terminology** · quantum learning memory

**Open at this revision.** [Does the stronger extremal formula proposed by Kim and Oh hold for the weighted Pauli bounds?](https://github.com/GoGoKo699/Pauli-Learning-Memory-Thresholds/blob/3fbe052a28e46e8779eeaba9ec94278650da5fd8/README.md#L106-L108)

**References and methods used** · [Can protected mixed memory replace initial purity in learning without resets?](../answers/learning-m-r.md#quantum-learning-without-resets)

**Referenced by** · [Can protected mixed memory replace initial purity in learning without resets?](../answers/learning-m-r.md#quantum-learning-without-resets)

## Photon-Counting-Moment-Threshold

**Which photon-count moment first distinguishes a Walsh-paired squeezed source from all coherent-state mixtures?**

A single classical mixture matches all moments through degree three. A normalized fourth-order factorial statistic equals −4/n+8/n², violating classical positivity at every positive uniform transmission.

**Conditions and limits.** Power-of-two n≥32, total input mean √n, uniform vacuum loss and ideal number resolution. Shot costs can increase with loss.

[Original source](https://github.com/GoGoKo699/Photon-Counting-Moment-Threshold/blob/c3902a4aaac3d549a2423c8710bbebbf68c4a0b8/README.md#L3-L14) · [Project record](../projects/Photon-Counting-Moment-Threshold.json)

**Terminology** · brightness window · fourth factorial moment · Walsh eigenvector

## Photon-Indistinguishability-Certification

**How do losses and dark counts affect tests of photon indistinguishability?**

With both imperfections fixed and positive, the required batch count grows linearly with photon count. With either imperfection absent it stays bounded.

**Conditions and limits.** The symmetry deficit and confidence are fixed. Transmission is at least one half, mean dark counts per output at most 0.1 and internal correlations unrestricted.

[Original source](https://github.com/GoGoKo699/Photon-Indistinguishability-Certification/blob/80aa0b3d2f9eb6704759a5e4b1bcd79e8e4e26f3/README.md#L38-L51) · [Project record](../projects/Photon-Indistinguishability-Certification.json)

**Terminology** · dark counts · hidden split · indistinguishable photons · internal symmetry · retained photons

**Related questions**

- [How should I test photon indistinguishability with lossy detectors?](../routes/photon-mismatch.md)
- [How does keeping some photons change a Fourier test for mismatched photons?](../comparisons/six-port-photon-mismatch.md)

**References and methods used** · [How many imperfect photons suffice to supply m occupied ports with a symmetric internal state?](../answers/control-m-r.md#multiphoton-distillation-threshold) · [When are photon pairs optimal for detecting a mismatched wave packet?](../answers/learning-m-r.md#photon-mismatch-under-loss)

**Referenced by** · [How many imperfect photons suffice to supply m occupied ports with a symmetric internal state?](../answers/control-m-r.md#multiphoton-distillation-threshold) · [When are photon pairs optimal for detecting a mismatched wave packet?](../answers/learning-m-r.md#photon-mismatch-under-loss)

## Photon-Loss-Certification

**Can uncertain optical loss hide a negative Wigner function?**

A Wigner-positive source and a Wigner-negative source can yield exactly the same received state, so even collective measurements cannot always distinguish them.

**Conditions and limits.** Only received copies of one optical mode are available under a mean photon budget and uncertain transmission.

[Original source](https://github.com/GoGoKo699/Photon-Loss-Certification/blob/83e0ce8c387ae35904d882a1b4ad26df6ab8a6a6/README.md#L3-L5) · [Project record](../projects/Photon-Loss-Certification.json)

**Terminology** · displaced parity · loss calibration · pilot photon budget · Wigner negativity

## Photon-Mismatch-Under-Loss

**When are photon pairs optimal for detecting a mismatched wave packet?**

Disjoint balanced beam splitters attain the optimum at transmission up to about 58.58%. Detection probability is half the squared transmission.

**Conditions and limits.** The batch is even, one random photon may be orthogonal, and fixed passive optics with vacuum auxiliaries must avoid false alarms.

[Original source](https://github.com/GoGoKo699/Photon-Mismatch-Under-Loss/blob/4219d9d5c53d5c95d8e6ba80778e4dd44d898d5c/README.md#L3-L9) · [Project record](../projects/Photon-Mismatch-Under-Loss.json)

**Terminology** · distinguishable photon · two photon interference

**Open at this revision.** [For zero false alarms and any finite even photon batch, at what transmission probability do balanced pairs cease to be optimal among fixed passive networks?](https://github.com/GoGoKo699/Photon-Mismatch-Under-Loss/blob/4219d9d5c53d5c95d8e6ba80778e4dd44d898d5c/README.md#L15-L22)

**Related questions**

- [How should I test photon indistinguishability with lossy detectors?](../routes/photon-mismatch.md)
- [How does keeping some photons change a Fourier test for mismatched photons?](../comparisons/six-port-photon-mismatch.md)

**References and methods used** · [How do losses and dark counts affect tests of photon indistinguishability?](../answers/learning-m-r.md#photon-indistinguishability-certification)

**Referenced by** · [How do losses and dark counts affect tests of photon indistinguishability?](../answers/learning-m-r.md#photon-indistinguishability-certification)

## Photonic-Cycle-Phase-Cost

**When can a passive threshold detector array retain information about a photon-overlap cycle despite dark counts?**

The Fisher information per prepared batch about the signed cycle coefficient stays bounded away from zero exactly when the system has at least order n² ports, dark probability at most order 1/n² per detector and loss at most order 1/n per photon.

**Conditions and limits.** The n photons overlap only with neighbors, with n times the fourth power of the overlap amplitude bounded. The network is static and passive. Losses and false clicks are independent.

[Original source](https://github.com/GoGoKo699/Photonic-Cycle-Phase-Cost/blob/d116cd207feccf818ebc79ae6ba23f77a0032a33/README.md#L3-L16) · [Project record](../projects/Photonic-Cycle-Phase-Cost.json)

**Terminology** · on off detectors

**Open at this revision.** [At fixed nonzero neighbor overlap, what is the optimal shot cost of reading the cycle phase with general non-flat passive networks acting separately on each photon batch?](https://github.com/GoGoKo699/Photonic-Cycle-Phase-Cost/blob/d116cd207feccf818ebc79ae6ba23f77a0032a33/README.md#L28-L28)

**References and methods used** · [Can counts from both outputs improve a noisy NOON sign measurement?](../answers/sensing-m-r.md#noon-threshold-readout)

**Referenced by** · [Can counts from both outputs improve a noisy NOON sign measurement?](../answers/sensing-m-r.md#noon-threshold-readout)

## Programmable-Basis-Readout

**How many qubits can a finite program read exactly in an unknown basis?**

With n labeled copies of each basis state, success tends to exp(−c²) − √π c erfc(c) when the later batch size m satisfies m/(2√n) → c for positive c. Success tends to one below the square-root scale and zero above it.

**Conditions and limits.** Success is heralded and must reproduce every product outcome also for entangled input data. The program supplies states with no further device queries.

[Original source](https://github.com/GoGoKo699/Programmable-Basis-Readout/blob/f32f528cb9321a72f6e258b92743ebdb7eb1a053/README.md#L3-L9) · [Project record](../projects/Programmable-Basis-Readout.json)

**Terminology** · angular momentum sectors · antiparallel spins · program copies

## QBM-Representation-Alignment

**Can the interaction graph improve training of commuting quantum Boltzmann machines at fixed parameter count?**

In 24 test cases, spanning trees using target edges trained better than generic chains. Choosing edges by absolute coupling strength improved performance further.

**Conditions and limits.** These are internal tests on sparse Ising targets in a classically tractable setting.

[Original source](https://github.com/GoGoKo699/QBM-Representation-Alignment/blob/1fc02e89f283225b1d3503749b33c62c30d0a550/README.md#L13-L19) · [Project record](../projects/QBM-Representation-Alignment.json)

**Terminology** · Gibbs preparation · interaction graph

## Quantum-Bandit-Certification

**Can retaining quantum specimens reduce regret in a bandit with a known reward observable?**

Separate spectral measurements and a classical bandit policy attain optimal leading logarithmic regret even against joint measurements on all stored specimens.

**Conditions and limits.** All arms share a known reward observable. A hidden improving reward among incompatible observables changes the certification problem.

[Original source](https://github.com/GoGoKo699/Quantum-Bandit-Certification/blob/1c28f479d33cf56c1efa41918292bb77f6be271b/README.md#L3-L5) · [Project record](../projects/Quantum-Bandit-Certification.json)

**Terminology** · exploration regret · reward estimation

## Quantum-Burst-Localization

**When does the width of a burst help a receiver locate it without errors?**

Below half filling an exact rational fraction gives a gain over a diverging sublinear offset precisely for odd reduced denominators. For a third of the ring at μ equal to one, the limiting scaled success rises from about 0.1417 to 0.1853.

**Conditions and limits.** Two unknown pure states have squared overlap 1−μ/w for known width w. Abstention is allowed. The comparison uses ring sizes compatible with the rational fraction.

[Original source](https://github.com/GoGoKo699/Quantum-Burst-Localization/blob/a8e5749582d1fe66c23e75226a7c6ed6f27fcdaa/README.md#L3-L32) · [Project record](../projects/Quantum-Burst-Localization.json)

**Terminology** · cyclic interval · odd denominator · quantum change point · rational filling · unambiguous localization

## Quantum-Channel-Moment-Cost

**How many batches predict an observable after many parallel uses of a fluctuating qubit channel?**

With N calibration states per draw, a bounded number of batches suffices through order √N uses at fixed accuracy. At N uses the worst cost lies between order 2ᴺ and order (N+1)2ᴺ. Above N uses the target can be unidentifiable.

**Conditions and limits.** Each batch contains normalized Choi states of one draw. Different batches are independent. The target observable is bounded.

[Original source](https://github.com/GoGoKo699/Quantum-Channel-Moment-Cost/blob/c2e459cb4fa59dd0ec5667b45e456bf513861c8d/README.md#L3-L35) · [Project record](../projects/Quantum-Channel-Moment-Cost.json)

**Terminology** · channel moments · Choi state samples · device drift · finite channel mixtures

**Open at this revision.** [What polynomial factor multiplies the exponential sample cost at N parallel uses?](https://github.com/GoGoKo699/Quantum-Channel-Moment-Cost/blob/c2e459cb4fa59dd0ec5667b45e456bf513861c8d/README.md#L7-L33)

## Quantum-Classification-Rank-Limits

**How does mixture rank affect the benefit of keeping quantum training examples coherent?**

At the same excess error, measuring training data before the test multiplies the required copy order by the dimension divided by rank.

**Conditions and limits.** The class is uniform on an unknown subspace of at most half the ambient dimension. The test has equal priors and excess error at most one eighth.

[Original source](https://github.com/GoGoKo699/Quantum-Classification-Rank-Limits/blob/38d4ac0643ce1c70dde6bf916aafa92c48dba6f0/README.md#L3-L26) · [Project record](../projects/Quantum-Classification-Rank-Limits.json)

**Terminology** · quantum classifiers

**References and methods used** · [How many copies of a flat-rank program state implement one unknown reflection?](../answers/algorithms-a-f.md#collective-quantum-programming) · [How many contaminated training specimens identify a clean quantum source?](../answers/learning-m-r.md#quantum-training-contamination)

**Referenced by** · [How many copies of a flat-rank program state implement one unknown reflection?](../answers/algorithms-a-f.md#collective-quantum-programming) · [How many contaminated training specimens identify a clean quantum source?](../answers/learning-m-r.md#quantum-training-contamination)

## Quantum-Clustering-Early-Readout

**When can a quantum clustering algorithm reveal information before the final specimen arrives?**

With two or more specimens outstanding, any early outcome reveals no partition information if final accuracy stays optimal. With one left, a noisy cluster-size statistic is possible.

**Conditions and limits.** Independent uniform labels select between two unknown Haar-random pure states and the goal is the full partition up to relabeling.

[Original source](https://github.com/GoGoKo699/Quantum-Clustering-Early-Readout/blob/d174cf51f450ef2fb074f8668ff40ac10f4da688/README.md#L3-L13) · [Project record](../projects/Quantum-Clustering-Early-Readout.json)

**Terminology** · cluster assignment · early classification · early grouping · unlabeled specimens · unlabelled samples

## Quantum-Conditional-Learning

**How many examples let a learner supply a conditional stabilizer state?**

Direct quantum processing needs at most the measured observable count plus three copies and a logarithmic failure allowance. Producing a classical description first can require nearly one copy per input qubit.

**Conditions and limits.** A fresh copy undergoes public commuting Pauli measurements. The classical lower bound keeps a positive fraction of qubits unmeasured.

[Original source](https://github.com/GoGoKo699/Quantum-Conditional-Learning/blob/90bbe9cfcfe4f4b0d5541d77524f66115b2fbf66/README.md#L3-L10) · [Project record](../projects/Quantum-Conditional-Learning.json)

**Terminology** · postmeasurement state · stabilizer prediction

## Quantum-Detailed-Balance-Readout

**How many shots test detailed balance with preparation and readout in the same basis?**

The shot exponent in inverse defect falls from three with one delay to five halves with two optimized delays and two with a fixed grid.

**Conditions and limits.** The dimension is fixed at three or higher and the generator norm is bounded. The basis may change between shots.

[Original source](https://github.com/GoGoKo699/Quantum-Detailed-Balance-Readout/blob/b8bf357b9ead3f5699ee1654c2dc44cf3a33b9a4/README.md#L3-L11) · [Project record](../projects/Quantum-Detailed-Balance-Readout.json)

**Terminology** · Lindblad testing · matched basis

**Open at this revision.** [Can detailed balance at the maximally mixed state be reconstructed efficiently in large dimension with ideal matched-basis experiments and no ancillary system or control during a shot?](https://github.com/GoGoKo699/Quantum-Detailed-Balance-Readout/blob/b8bf357b9ead3f5699ee1654c2dc44cf3a33b9a4/README.md#L32-L32)

## Quantum-Divisibility-Detection

**How many channel uses detect a hidden violation of continuous CP divisibility?**

For M candidate supports and standardized interaction η, the optimal sum of worst false alarm and worst miss tends to Φ(−c) when √m η equals √(2 log M) plus c. Product states attain the window.

**Conditions and limits.** Independent uses sample phase-flip strings. Support size is at least two and o(log m), log M is subpolynomial in m and product means stay in a compact interior interval. The alternative is a specified signed perturbation.

[Original source](https://github.com/GoGoKo699/Quantum-Divisibility-Detection/blob/fb7fbb76b0bc6ba9799748d5cc45a57ba2211796/README.md#L3-L13) · [Project record](../projects/Quantum-Divisibility-Detection.json)

**Terminology** · correlated dephasing · CP divisibility · hidden Pauli interaction

## Quantum-Drift-Readout

**How many weak qubits reveal the direction of phase drift between random resets?**

Joint readout needs order 1/μ slots. Immediate adaptive readout with arbitrary classical memory needs order γ/μ². At finite limiting total excitation the optimal joint test reduces to a Poisson number of Cauchy samples with opposite shifts.

**Conditions and limits.** Each pure qubit has excitation probability μ. The hidden phase resets uniformly with probability γ and otherwise moves by ±aγ for fixed positive a. Both γ and μ/γ tend to zero at fixed target error and equal priors.

[Original source](https://github.com/GoGoKo699/Quantum-Drift-Readout/blob/64c66614576a90d4a9d69b2e2b0c1f27d270940d/README.md#L3-L31) · [Project record](../projects/Quantum-Drift-Readout.json)

**Terminology** · matched first harmonics · phase resets · temporal coherence · weak signal discrimination

**Open at this revision.** [What happens at finite positive excitation per coherence interval?](https://github.com/GoGoKo699/Quantum-Drift-Readout/blob/64c66614576a90d4a9d69b2e2b0c1f27d270940d/science/README.md#L16-L19)

**Related questions**

- [Does matching the first phase harmonic fix the advantage of joint measurements?](../comparisons/weak-qubit-limit.md)

**References and methods used** · [How expensive is it to distinguish weak phase streams when some qubits are lost?](../answers/learning-m-r.md#quantum-phase-noise-readout)

**Referenced by** · [How expensive is it to distinguish weak phase streams when some qubits are lost?](../answers/learning-m-r.md#quantum-phase-noise-readout)

## Quantum-Echo-Memory-Cost

**How well can two sequential gate calls detect an inverse pair when coherent memory is limited?**

For gate dimension d≥2 and retained dimension 1≤r≤d, the maximum acceptance gap is (dr−1)/(d(d+1)), except for a qubit with only classical storage. Comparing two Bell measurement labels gives the optimum 1/4 there.

**Conditions and limits.** The receiver compares an inverse pair with two independent gates under hidden Haar draws. Classical records are free and every coherent system carried across the gap counts toward r.

[Original source](https://github.com/GoGoKo699/Quantum-Echo-Memory-Cost/blob/e1928745bfa96b57c401de266df58d28c2960d99/README.md#L3-L19) · [Project record](../projects/Quantum-Echo-Memory-Cost.json)

**Terminology** · hidden dephasing · partially dephased memory · unitary recurrence

**Open at this revision.** [What is the exact optimum for detecting a fresh inverse pair when the retained dimension lies strictly between the gate dimension and its square?](https://github.com/GoGoKo699/Quantum-Echo-Memory-Cost/blob/e1928745bfa96b57c401de266df58d28c2960d99/README.md#L74-L74)

**Related questions**

- [Which channel tasks benefit from keeping quantum information between calls?](../comparisons/block-kraus-purity-models.md)

**References and methods used** · [How much query depth reveals recurrence of an uncalibrated quantum evolution?](../answers/algorithms-m-r.md#quantum-recurrence-query-depth)

**Referenced by** · [How much query depth reveals recurrence of an uncalibrated quantum evolution?](../answers/algorithms-m-r.md#quantum-recurrence-query-depth)

## Quantum-Example-Entropy

**When can classical examples reproduce noisy quantum examples?**

A quantum simulator uses the same number of classical samples, with error bounded by conditional label collisions and repeated inputs.

**Conditions and limits.** Noisy labels are drawn once per input and remain fixed across all copies. The simulator can process its samples coherently.

[Original source](https://github.com/GoGoKo699/Quantum-Example-Entropy/blob/d1077fac179d33972a63f57d60d54b822721b328/README.md#L3-L27) · [Project record](../projects/Quantum-Example-Entropy.json)

## Quantum-Exclusion-Multiplicativity

**Can a longer joint measurement help exclusion when two letters show no improvement?**

Every improvement over separate measurements already appears with two letters. Repeating the two-letter measurement compounds a strict relative advantage exponentially.

**Conditions and limits.** Letters have independent labels from one ensemble. The detector loses only if every output letter matches the corresponding label.

[Original source](https://github.com/GoGoKo699/Quantum-Exclusion-Multiplicativity/blob/cc8dfd1cbef2f0ff31951796a5eda64e54b85d95/README.md#L3-L7) · [Project record](../projects/Quantum-Exclusion-Multiplicativity.json)

**Terminology** · antidistinguishability · joint readout · quantum state exclusion · shared optical phase · two-bank exclusion · two-copy advantage · vacancy pair

**Open at this revision.** [What is the exact limiting chance of passing every two-bank cell at the known-phase threshold with one common unknown optical phase?](https://github.com/GoGoKo699/Quantum-Exclusion-Multiplicativity/blob/cc8dfd1cbef2f0ff31951796a5eda64e54b85d95/science/phase-boundary.md#L3-L9)

**Related questions**

- [When does a common unknown phase prevent success across an entire array?](../comparisons/two-bank-phase-exclusion.md)

**References and methods used** · [How sharply does a single image identify a safe plan for every target in an atom array?](../answers/control-m-r.md#quantum-atom-array-feedback)

**Referenced by** · [How sharply does a single image identify a safe plan for every target in an atom array?](../answers/control-m-r.md#quantum-atom-array-feedback)

## Quantum-Exclusion-Noise-Limits

**How many imperfect preparations allow certain exclusion of one of three qubit states?**

Exactly three times the number of allowed corruptions plus one preparation suffice and are necessary. Separate measurements attain the threshold.

**Conditions and limits.** The three distinct pure-state Bloch vectors form a triangle strictly containing the origin.

[Original source](https://github.com/GoGoKo699/Quantum-Exclusion-Noise-Limits/blob/159958a9ffbd48cf1be8eb4cf9bb2e3b8a12c767/README.md#L3-L11) · [Project record](../projects/Quantum-Exclusion-Noise-Limits.json)

**Terminology** · antidistinguishability · corrupted preparations

## Quantum-Exponential-Update-Cost

**Can a weak exponential update of an unknown state require many specimens?**

Even one updated output can require a copy count at least linear in dimension despite knowing the spectrum.

**Conditions and limits.** The states have eigenvalue ratio nine, the tilt is a known single-qubit operator and half-trace error is 0.001.

[Original source](https://github.com/GoGoKo699/Quantum-Exponential-Update-Cost/blob/278710a6d746a1b1af0f5e43ed765ba0938999b6/README.md#L3-L13) · [Project record](../projects/Quantum-Exponential-Update-Cost.json)

**Terminology** · Esscher transform · matrix exponential

**Open at this revision.** [For one normalized Esscher output at fixed tilt, accuracy and spectral scale, what collective copy count closes the gap between linear and quadratic dimension dependence?](https://github.com/GoGoKo699/Quantum-Exponential-Update-Cost/blob/278710a6d746a1b1af0f5e43ed765ba0938999b6/README.md#L17-L25)

## Quantum-Fidelity-Coherence

**How does limited coherent processing affect root-fidelity estimation?**

The optimal copy count scales as inverse squared error plus inverse fourth-power error divided by the coherent batch size.

**Conditions and limits.** Two fixed pure sources have sufficiently large dimension. At least two copies fit in a run and only classical records survive resets.

[Original source](https://github.com/GoGoKo699/Quantum-Fidelity-Coherence/blob/48f5bd750329907616ece1d9194cac84f3d9ad02/README.md#L3-L22) · [Project record](../projects/Quantum-Fidelity-Coherence.json)

**Terminology** · geometric phase

**References and methods used** · [Can geometric phase around a state loop be learned when cyclic interference is exponentially faint?](../answers/learning-m-r.md#quantum-holonomy-sampling)

**Referenced by** · [Can geometric phase around a state loop be learned when cyclic interference is exponentially faint?](../answers/learning-m-r.md#quantum-holonomy-sampling)

## Quantum-Gibbs-Testing

**Can local measurements optimally compare two unknown thermal sources?**

Single-qubit Pauli measurements require order square root of interaction count divided by squared trace-norm separation in the matching regime.

**Conditions and limits.** The sources share known high temperature and a bounded-weight, bounded-overlap interaction menu with bounded coefficients.

[Original source](https://github.com/GoGoKo699/Quantum-Gibbs-Testing/blob/5bcde8d9f0215f5b05fc309c17e47ec108ef64e6/README.md#L3-L13) · [Project record](../projects/Quantum-Gibbs-Testing.json)

**Terminology** · thermal state comparison · two sample test

## Quantum-Hidden-Source-Pairing

**How many shots identify the matching if local port frames change every b shots?**

For b at least two the cost has order max(d²/θ², d⁴/((b−1)θ⁴)). A new unknown frame on every shot makes recovery impossible.

**Conditions and limits.** Four ports of dimension d have known visibility θ. A joint receiver seeks at least 3/4 success. Unknown rotations stay fixed inside each block.

[Original source](https://github.com/GoGoKo699/Quantum-Hidden-Source-Pairing/blob/94e1851289e21e2eb2fd2427e5a90f3e3a8f7db9/README.md#L3-L55) · [Project record](../projects/Quantum-Hidden-Source-Pairing.json)

**Terminology** · changing local bases · port rotation · shared preparation · wire identification

**Open at this revision.** [How many shots are necessary to identify the full pairing at weak visibility using port-local temporal quantum memory and two-way classical communication?](https://github.com/GoGoKo699/Quantum-Hidden-Source-Pairing/blob/94e1851289e21e2eb2fd2427e5a90f3e3a8f7db9/README.md#L12-L15)

**References and methods used** · [How large must each Bell pair be for reliable full wiring recovery at fixed acceptance a?](../answers/learning-a-f.md#bell-wiring-reliability)

**Referenced by** · [How large must each Bell pair be for reliable full wiring recovery at fixed acceptance a?](../answers/learning-a-f.md#bell-wiring-reliability)

## Quantum-Holonomy-Sampling

**Can geometric phase around a state loop be learned when cyclic interference is exponentially faint?**

Copy cost can remain polynomial in loop length and inverse local overlap. Within a specified dimension range, measuring one specimen at a time is optimal up to constants.

**Conditions and limits.** The sources supply independent copies of labeled pure states with neighboring overlaps bounded away from zero.

[Original source](https://github.com/GoGoKo699/Quantum-Holonomy-Sampling/blob/dce62110af50c8c8f714a4864e1d987dae3db057/README.md#L3-L13) · [Project record](../projects/Quantum-Holonomy-Sampling.json)

**Terminology** · geometric phase

**References and methods used** · [How does limited coherent processing affect root-fidelity estimation?](../answers/learning-m-r.md#quantum-fidelity-coherence)

**Referenced by** · [How does limited coherent processing affect root-fidelity estimation?](../answers/learning-m-r.md#quantum-fidelity-coherence)

## Quantum-Interface-Cost

**Can collective encoding help when the local measurement is chosen after storage?**

A collective advantage occurs for a specified unequal-accuracy task. Exact common-accuracy costs are known through four inputs.

**Conditions and limits.** The encoder stores one unknown register before learning which local X or Z measurement is needed. Classical records are free.

[Original source](https://github.com/GoGoKo699/Quantum-Interface-Cost/blob/a6b183cc31bbc4b94c271ff3d25766440576aba4/README.md#L3-L13) · [Project record](../projects/Quantum-Interface-Cost.json)

**Terminology** · delayed measurement · quantum compression

**Open at this revision.** [What is the optimal common accuracy for delayed local X or Z measurement of five input qubits with two retained qubits and free classical storage?](https://github.com/GoGoKo699/Quantum-Interface-Cost/blob/a6b183cc31bbc4b94c271ff3d25766440576aba4/README.md#L131-L134)

## Quantum-Kraus-Rank-Testing

**How many calls distinguish complete depolarization from a low Kraus rank channel?**

The optimal order is r calls for rank at most r, up to half the squared system dimension. A joint swap statistic on output and reference pairs attains it.

**Conditions and limits.** One fixed channel under a two-case promise. The tester may keep arbitrary quantum memory between calls. The test does not estimate an unknown rank.

[Original source](https://github.com/GoGoKo699/Quantum-Kraus-Rank-Testing/blob/686ef4ed668940ebd8492e0584f8a216355319d0/README.md#L3-L7) · [Project record](../projects/Quantum-Kraus-Rank-Testing.json)

**Terminology** · adaptive purity test · channel changes · Choi purity · classical memory between blocks · depolarizing channel · environment dimension · Kraus rank · small environment · within-interval query pairs

**Open at this revision.** [What is the optimal exponent in d for testing rank at most d against complete depolarization with blocks of ⌊√d⌋ calls and only classical memory between blocks?](https://github.com/GoGoKo699/Quantum-Kraus-Rank-Testing/blob/686ef4ed668940ebd8492e0584f8a216355319d0/science/adaptive-purity.md#L3-L5)

**Related questions**

- [How can I estimate output purity using only classical memory between blocks?](../methods/learned-purity-observable.md)
- [Which channel tasks benefit from keeping quantum information between calls?](../comparisons/block-kraus-purity-models.md)

**References and methods used** · [How much can coherent blocks reduce the query cost of quantum process tomography?](../answers/learning-a-f.md#coherent-block-process-tomography)

**Referenced by** · [How much can coherent blocks reduce the query cost of quantum process tomography?](../answers/learning-a-f.md#coherent-block-process-tomography)

## Quantum-Label-Parity-Memory

**Can quantum training memory help predict whether two test labels agree?**

Optimal accuracy rises from 5/8 with classical records to 61/96 with a retained qubit and 23/36 with a qutrit.

**Conditions and limits.** Two independent Haar-random qubit prototypes provide one training example each. Test labels are independent and fair.

[Original source](https://github.com/GoGoKo699/Quantum-Label-Parity-Memory/blob/ca490394d8680dd7ad8438d48970cabb5536a06d/README.md#L3-L13) · [Project record](../projects/Quantum-Label-Parity-Memory.json)

**Terminology** · quantum parity readout

**References and methods used** · [When does one noisy qubit improve parity readout for two Werner pairs?](../answers/learning-s-z.md#werner-parity-readout)

**Referenced by** · [When does one noisy qubit improve parity readout for two Werner pairs?](../answers/learning-s-z.md#werner-parity-readout)

## Quantum-Learning-Anisotropy

**How does conserved transport affect classifier gradients for different labels?**

At diffusive depth, density labels retain at least inverse fourth-power gradient energy while relative-phase labels have exponentially small gradient energy.

**Conditions and limits.** The local number-conserving random circuits and unlabeled average input are identical, with depth coefficient above inverse pi squared.

[Original source](https://github.com/GoGoKo699/Quantum-Learning-Anisotropy/blob/fd95fdb2d868171961eb21b12cf5e58c56269e62/README.md#L3-L20) · [Project record](../projects/Quantum-Learning-Anisotropy.json)

**Terminology** · barren plateau · conserved density

## Quantum-Learning-Batch-Threshold

**How many sites must one measurement couple to learn a hidden Pauli contrast efficiently?**

The specimen count can be polynomial exactly when the group size cap k is of order n/log n or larger. A streaming receiver carrying one qubit between sites uses logarithmically many specimens.

**Conditions and limits.** The group bound applies to preplanned effects that are sums of products over groups of at most k sites. The separate streaming result bounds the memory carried between sites. The absolute marker tilt \|2t−1\| is above 1/√3 and at most 2/3, at fixed accuracy and confidence.

[Original source](https://github.com/GoGoKo699/Quantum-Learning-Batch-Threshold/blob/e261d7dce36cea64d005718c4638ed858b275337/README.md#L23-L49) · [Project record](../projects/Quantum-Learning-Batch-Threshold.json)

**Terminology** · hidden Pauli string · marker readout

**Open at this revision.** [Where is the transition for unrestricted one-specimen measurements when the smaller marker population lies between about 0.07636 and 1/6?](https://github.com/GoGoKo699/Quantum-Learning-Batch-Threshold/blob/e261d7dce36cea64d005718c4638ed858b275337/README.md#L104-L104)

## Quantum-Learning-Class-Imbalance

**When is retaining quantum training examples worthwhile for imbalanced classes?**

Quantum storage strictly improves prediction for every nontrivial unequal prior. Only balanced or deterministic priors allow equal optimal error with classical records.

**Conditions and limits.** The two pure qubit prototypes are independently Haar distributed and supply equal finite training counts.

[Original source](https://github.com/GoGoKo699/Quantum-Learning-Class-Imbalance/blob/3349110fa9ac16fc8c57b9f7e369a10351766db7/README.md#L3-L13) · [Project record](../projects/Quantum-Learning-Class-Imbalance.json)

**Terminology** · unequal class probabilities

**Open at this revision.** [For fixed interior class imbalance and Haar qubit prototypes, what is the exact leading coefficient of the order 1/n prediction risk gap between classical and retained quantum training records?](https://github.com/GoGoKo699/Quantum-Learning-Class-Imbalance/blob/3349110fa9ac16fc8c57b9f7e369a10351766db7/README.md#L29-L36)

**References and methods used** · [Can measuring a reference library before a query discard useful identification information?](../answers/learning-m-r.md#quantum-reference-identification)

**Referenced by** · [Can measuring a reference library before a query discard useful identification information?](../answers/learning-m-r.md#quantum-reference-identification)

## Quantum-Learning-Correspondence

**Can a learner identify a quantum transformation after losing input-output pairings?**

In an explicit example, linearly many paired demonstrations suffice. Permuting all outputs and concealing the matching prevents reliable learning even with collective readout.

**Conditions and limits.** The hidden transformation is a Pauli operation and one permutation hides correspondence across the entire dataset.

[Original source](https://github.com/GoGoKo699/Quantum-Learning-Correspondence/blob/7eb52dd15b7209635d8f7ba579b1e7f51699b2bb/README.md#L3-L5) · [Project record](../projects/Quantum-Learning-Correspondence.json)

**Terminology** · anonymous samples · lost correspondence

**References and methods used** · [How much precision is lost by measuring quantum demonstrations too early?](../answers/learning-m-r.md#quantum-learning-readout)

**Referenced by** · [How much precision is lost by measuring quantum demonstrations too early?](../answers/learning-m-r.md#quantum-learning-readout)

## Quantum-Learning-Label-Noise

**Can annotation noise leave quantum sample requirements unchanged?**

Independent label errors preserve the optimal collective sample order for the specified hidden Pauli measurement task.

**Conditions and limits.** The training source, hypothesis class and clean test task remain fixed. The copy bound alone gives no efficient training guarantee.

[Original source](https://github.com/GoGoKo699/Quantum-Learning-Label-Noise/blob/f305698454964e101311b3a337efe49c71808cff/README.md#L3-L5) · [Project record](../projects/Quantum-Learning-Label-Noise.json)

## Quantum-Learning-Privacy

**How does protection of an entangled reference affect quantum training reports?**

At fixed schedules, quantum reports reduce the specimen requirement by order specimen dimension divided by reference dimension.

**Conditions and limits.** The learner identifies a signed Pauli or predicts a clean label. The adaptive rate at intermediate reference dimensions remains open.

[Original source](https://github.com/GoGoKo699/Quantum-Learning-Privacy/blob/84a9dade33acd9c8d4edf5cbd80fb11d8150cef4/README.md#L3-L13) · [Project record](../projects/Quantum-Learning-Privacy.json)

**Terminology** · local privacy · reference dimension

**Open at this revision.** [For signed Pauli learning under privacy with an intermediate reference dimension k, what is the optimal adaptive training sample count?](https://github.com/GoGoKo699/Quantum-Learning-Privacy/blob/84a9dade33acd9c8d4edf5cbd80fb11d8150cef4/README.md#L5-L13)

## Quantum-Learning-Readout

**How much precision is lost by measuring quantum demonstrations too early?**

For dimension d and visibility v, reading each pair jointly reduces the leading risk coefficient by a factor of d+1. Joint readout across pairs gains another factor of d+v.

**Conditions and limits.** The source gives separable input-output pairs with known visibility. Risk is Haar-average gate infidelity.

[Original source](https://github.com/GoGoKo699/Quantum-Learning-Readout/blob/14a62feb46bf72fe17cc814190a6bf08c94ea2a4/README.md#L3-L22) · [Project record](../projects/Quantum-Learning-Readout.json)

**Terminology** · anonymous samples · lost correspondence

**References and methods used** · [Can a learner identify a quantum transformation after losing input-output pairings?](../answers/learning-m-r.md#quantum-learning-correspondence)

**Referenced by** · [Can a learner identify a quantum transformation after losing input-output pairings?](../answers/learning-m-r.md#quantum-learning-correspondence)

## Quantum-Learning-Repeatability

**Can accuracy change the sample exponent when training examples cannot be replayed?**

Between successive moment thresholds, requiring k coincident observations gives a worst-case exponent of one minus 1/k in context count.

**Conditions and limits.** Examples use uniform classical contexts with one conditional state each. The hypothesis class is finite and the exponential loss tilt is fixed.

[Original source](https://github.com/GoGoKo699/Quantum-Learning-Repeatability/blob/aa2741995b0a2b4ba3bb19cae7609d0b5b480141/README.md#L3-L24) · [Project record](../projects/Quantum-Learning-Repeatability.json)

**Terminology** · passive examples · tilted risk

## Quantum-Learning-Under-Drift

**How does quantum memory help online classification under signal drift?**

Quantum advantage above guessing scales with signal persistence. Classical advantage has an additional divisor of one plus refresh probability times dimension.

**Conditions and limits.** A hidden pure signal competes with equally likely maximally mixed background. No labels or refresh times are revealed.

[Original source](https://github.com/GoGoKo699/Quantum-Learning-Under-Drift/blob/2c0131e308fec54358bd5b646b69b444f4413905/README.md#L3-L17) · [Project record](../projects/Quantum-Learning-Under-Drift.json)

**Terminology** · two sample measurements

**References and methods used** · [How much of a distributed SWAP test can one shared Bell pair reproduce?](../answers/learning-a-f.md#entanglement-assisted-swap-test)

**Referenced by** · [How much of a distributed SWAP test can one shared Bell pair reproduce?](../answers/learning-a-f.md#entanglement-assisted-swap-test)

## Quantum-Learning-Without-Resets

**Can protected mixed memory replace initial purity in learning without resets?**

Even unlimited mixed memory cannot eliminate the signal limit with one pure qubit. Linear initial purity suffices for the attenuated weight-one task at logarithmic query cost.

**Conditions and limits.** The hidden Pauli component stays fixed and intermediate processing is unital, with one final measurement.

[Original source](https://github.com/GoGoKo699/Quantum-Learning-Without-Resets/blob/f814f1e2df0b8e4a83df3b97bc1b50a0e1cd89b1/README.md#L3-L7) · [Project record](../projects/Quantum-Learning-Without-Resets.json)

**Terminology** · quantum learning memory

**Open at this revision.** [What is the exact leading constant in the required initial purity for weight-one Pauli detection at retained coefficient 1/2 without resets?](https://github.com/GoGoKo699/Quantum-Learning-Without-Resets/blob/f814f1e2df0b8e4a83df3b97bc1b50a0e1cd89b1/README.md#L40-L57)

**References and methods used** · [How much coherent memory allows efficient learning of a Pauli coefficient requested later?](../answers/learning-m-r.md#pauli-learning-memory-thresholds)

**Referenced by** · [How much coherent memory allows efficient learning of a Pauli coefficient requested later?](../answers/learning-m-r.md#pauli-learning-memory-thresholds)

## Quantum-Magic-Batch-Fidelity

**Can deeper local gates reduce noisy readout cost for magic-state batch fidelity?**

Detector cost falls from order n log n at depth one to linear in n at logarithmic depth. With arbitrary ideal local unitaries the optimal noisy report cost is of order (n/D) log(1+n/D) at every line depth D from one to n, even with unlimited fresh batches.

**Conditions and limits.** The line has clean auxiliaries and independent terminal flips at fixed positive rate below one half. The deep-circuit upper bound permits arbitrary local unitaries.

[Original source](https://github.com/GoGoKo699/Quantum-Magic-Batch-Fidelity/blob/082706500fd268cb0261849f78e5ba501a543cff/README.md#L3-L65) · [Project record](../projects/Quantum-Magic-Batch-Fidelity.json)

**Terminology** · deep readout · joint fidelity · unlimited batches

**References and methods used** · [How do noisy occupation reports affect simultaneous readout of fermionic correlations?](../answers/learning-a-f.md#fermionic-correlation-readout)

**Referenced by** · [How do noisy occupation reports affect simultaneous readout of fermionic correlations?](../answers/learning-a-f.md#fermionic-correlation-readout)

## Quantum-Orientation-Test

**How much orientation information survives sequential calls to a real gate with limited quantum memory?**

For a real gate of dimension 2m tested in m calls with r coherent levels retained, the best worst-case bias β obeys −ln β = m ln(m/r) + O(m) when r grows sublinearly in m.

**Conditions and limits.** The same ideal gate is called one register at a time. Classical feedback and fresh ancillas are available. Bias equals twice the success probability minus one.

[Original source](https://github.com/GoGoKo699/Quantum-Orientation-Test/blob/635845a5cd61040cf4416f0996e8f5cec109779b/README.md#L3-L25) · [Project record](../projects/Quantum-Orientation-Test.json)

**Terminology** · orthogonal transformations

**References and methods used** · [Can a known spectrum reveal whether a device implements a unitary or its inverse?](../answers/algorithms-m-r.md#quantum-spectral-handedness)

**Referenced by** · [Can a known spectrum reveal whether a device implements a unitary or its inverse?](../answers/algorithms-m-r.md#quantum-spectral-handedness)

## Quantum-Outlier-Memory

**What memory minimizes abstention when locating one recurring quantum outlier under arbitrary frame changes and zero false accusations?**

For orthogonal emissions from n sources in k shots with m memory levels, set M = min(m,n−1). Minimum abstention is (1+2^(k−1)(n−1)+(2^(k−1)−1)(n−1)/M)/n^k. With ten ports and two shots the optimum falls from 28% with classical records alone to 20% with full memory.

**Conditions and limits.** One anomalous port persists as the common orientation changes. The receiver may process each shot jointly and must never accuse an ordinary source. The displayed formula requires orthogonal emissions.

[Original source](https://github.com/GoGoKo699/Quantum-Outlier-Memory/blob/a507b6ac1e0afa2d2b8bbe0f50c50d8643a5d1b8/README.md#L3-L15) · [Project record](../projects/Quantum-Outlier-Memory.json)

**Terminology** · drifting frames · quantum anomaly detection · quantum memory · unambiguous localization

## Quantum-Phase-Noise-Readout

**How expensive is it to distinguish weak phase streams when some qubits are lost?**

For independent retention p and weak polarization r, distinguishing step laws first differing at harmonic k requires order (p r²)^(−2k) emitted slots. At fixed laws without loss, the second-harmonic case gives an eightfold sample advantage for joint over immediate readout.

**Conditions and limits.** The symmetric laws have a positive uniform component and nonzero earlier harmonics. The receiver knows which slots survive. The target success stays fixed.

[Original source](https://github.com/GoGoKo699/Quantum-Phase-Noise-Readout/blob/f0ab046371be3bfd9b63d0b2368951a7a330fbf9/README.md#L3-L58) · [Project record](../projects/Quantum-Phase-Noise-Readout.json)

**Terminology** · adaptive individual measurements · erased arrivals · phase diffusion versus resets · quartet coherence · rare quartet outcomes · weak qubit readout · weak streams

**Open at this revision.** [What success probability can a receiver achieve by buffering qubits and measuring them individually after later arrivals?](https://github.com/GoGoKo699/Quantum-Phase-Noise-Readout/blob/f0ab046371be3bfd9b63d0b2368951a7a330fbf9/README.md#L13-L17)

**Related questions**

- [Does matching the first phase harmonic fix the advantage of joint measurements?](../comparisons/weak-qubit-limit.md)

**References and methods used** · [How many weak qubits reveal the direction of phase drift between random resets?](../answers/learning-m-r.md#quantum-drift-readout) · [Can a few carriers reveal the communication cost of phase drift?](../answers/communication-m-r.md#quantum-phase-drift-capacity)

**Referenced by** · [How many weak qubits reveal the direction of phase drift between random resets?](../answers/learning-m-r.md#quantum-drift-readout) · [Can a few carriers reveal the communication cost of phase drift?](../answers/communication-m-r.md#quantum-phase-drift-capacity)

## Quantum-Pilot-Wigner-Readout

**How much reference light restores the usual inverse-square sample cost of estimating parity before loss?**

At parity error ε, general pilots need order 1/ε mean photons per shot. Classically chosen coherent pulses need order 1/ε². Separate photon counting achieves the rates.

**Conditions and limits.** A signal with at most one photon on average and its pilot share a fresh hidden transmission uniform on the unit interval.

[Original source](https://github.com/GoGoKo699/Quantum-Pilot-Wigner-Readout/blob/96663c081ef92437856b683eebf4174fcd03e6a0/README.md#L3-L30) · [Project record](../projects/Quantum-Pilot-Wigner-Readout.json)

**Terminology** · optical pilot · parity measurement · pilot-free parity · squeezed light · uniform fading · Wigner negativity

**Related questions**

- [How can I read optical parity before an unknown loss?](../routes/parity-through-loss.md)
- [How do squeezing and a reference pulse change parity readout through uniform random loss?](../comparisons/parity-hidden-uniform-loss.md)

**References and methods used** · [How much Gaussian gain makes parity testing polynomial under fixed optical loss?](../answers/learning-g-l.md#gaussian-gain-parity-readout)

**Referenced by** · [How much Gaussian gain makes parity testing polynomial under fixed optical loss?](../answers/learning-g-l.md#gaussian-gain-parity-readout)

## Quantum-Probe-Design

**Can coherent calibration reduce the number of examples needed to design a single detector probe?**

Four specimens reach 90 percent identification success, while measuring the full training set before designing the experiment requires 1,807.

**Conditions and limits.** The mode has dimension 64 and occupation probability 1/16, with equal detector priors and one detector use.

[Original source](https://github.com/GoGoKo699/Quantum-Probe-Design/blob/0ac46dc1705c9cf02e8e6db890183cbd78d38802/README.md#L3-L15) · [Project record](../projects/Quantum-Probe-Design.json)

**Terminology** · detector discrimination

## Quantum-Purity-Noise-Budget

**How many noisy copies distinguish an unknown pure state from the maximally mixed state?**

The optimal worst-case copy count scales as the inverse square root of the calibrated collision factor.

**Conditions and limits.** Local qubit noise must be independent, known and unital. The factor must be at least two divided by system dimension at fixed error below one half.

[Original source](https://github.com/GoGoKo699/Quantum-Purity-Noise-Budget/blob/26f8a84960aa8a4321b83c599842571273b70935/README.md#L3-L13) · [Project record](../projects/Quantum-Purity-Noise-Budget.json)

**Terminology** · mixed state

**Related questions**

- [How should I compare noisy copies of one fixed pure source with a maximally mixed source?](../methods/noise-weighted-purity.md)

**References and methods used** · [Can collective measurements reduce the samples needed to detect a noisy pure source?](../answers/learning-a-f.md#collective-purity-advantage)

**Referenced by** · [Can collective measurements reduce the samples needed to detect a noisy pure source?](../answers/learning-a-f.md#collective-purity-advantage)

## Quantum-Reference-Coupon-Collection

**When should a receiver stop buying references to identify a growing set of missing labels?**

For ⌊nˢ⌋ missing labels, the sharp total-copy threshold is min(4s,1)n ln n. Equal signal and reference budgets work below s=1/4. Above it, measuring signals alone achieves the optimal transition curve.

**Conditions and limits.** The exponent s is fixed between zero and one. Signal and full-support reference share unknown label phases. Copies cost the same and the entire missing set must be recovered.

[Original source](https://github.com/GoGoKo699/Quantum-Reference-Coupon-Collection/blob/65f91db1ae9ce487fd7c41a6674de5fc4454b433/README.md#L3-L13) · [Project record](../projects/Quantum-Reference-Coupon-Collection.json)

**Terminology** · missing labels

**Open at this revision.** [For linear signal and reference copy budgets, what is the limiting optimal probability of identifying missing labels in the phase-mismatch transition windows?](https://github.com/GoGoKo699/Quantum-Reference-Coupon-Collection/blob/65f91db1ae9ce487fd7c41a6674de5fc4454b433/README.md#L38-L50)

## Quantum-Reference-Free-Readout

**Can unknown qubit copies provide their own calibration for a binary detector?**

Trusted gates recover a Pauli expectation despite unknown gain and offset. The copy count scales as the larger of inverse squared error and inverse fourth-power error divided by block size. For controls visible to an adversarial drifting detector, consistent estimation as block size K grows requires a gain floor above two thirds. Above that threshold the best accuracy has order 1/√K.

**Conditions and limits.** The copy bound uses stationary response, at least two copies per block, one binary report and a fixed positive gain floor. The visible-control threshold concerns adversarial drift.

[Original source](https://github.com/GoGoKo699/Quantum-Reference-Free-Readout/blob/3eae727eecc0c85d5c30fa3168b6939726de62fa/README.md#L3-L66) · [Project record](../projects/Quantum-Reference-Free-Readout.json)

**Terminology** · detector drift · hidden circuit choices · public controls · temporal parity

**References and methods used** · [Can destructive detectors reveal a Pauli expectation when each reading alone is uninformative?](../answers/learning-m-r.md#quantum-temporal-readout)

**Referenced by** · [Can destructive detectors reveal a Pauli expectation when each reading alone is uninformative?](../answers/learning-m-r.md#quantum-temporal-readout)

## Quantum-Reference-Identification

**Can measuring a reference library before a query discard useful identification information?**

With fixed copies per reference and uniform priors, optimal classical-record success vanishes even if the exact query is later revealed.

**Conditions and limits.** Independent Haar references form a growing library with dimension growing faster than the logarithm of library size.

[Original source](https://github.com/GoGoKo699/Quantum-Reference-Identification/blob/0cde9148ccd366266ba876c07ab3b6dabe40e7c6/README.md#L3-L27) · [Project record](../projects/Quantum-Reference-Identification.json)

**Terminology** · unequal class probabilities

**References and methods used** · [When is retaining quantum training examples worthwhile for imbalanced classes?](../answers/learning-m-r.md#quantum-learning-class-imbalance)

**Referenced by** · [When is retaining quantum training examples worthwhile for imbalanced classes?](../answers/learning-m-r.md#quantum-learning-class-imbalance)

## Quantum-Rotation-Memory-Test

**How well can a test distinguish persistent from fresh rotations with erasure flags?**

For fixed erasure probability p below one and n calls the smallest probability of accepting fresh rotations scales as n^(3/2) times ((1+3p)/4)^n. One spin-zero probe achieves this order.

**Conditions and limits.** The test accepts every common SU(2) rotation with certainty. Independent Haar rotations form the alternative. Erasures are revealed after each call and private memory is noiseless.

[Original source](https://github.com/GoGoKo699/Quantum-Rotation-Memory-Test/blob/1490d285476334473c85000434271ee318885302/README.md#L3-L13) · [Project record](../projects/Quantum-Rotation-Memory-Test.json)

**Terminology** · erasure flags · Haar random rotations · rotation memory

## Quantum-Shallow-Circuit-Certification

**How much coherence reduces the calls needed to certify a shallow circuit against identity?**

At fixed accuracy one call per run requires linearly many calls in qubit count. Sufficient coherent reuse reduces this to square-root growth.

**Conditions and limits.** The unknown unitary has fixed depth and unknown layout. The alternative is separated from identity in unhalved diamond norm.

[Original source](https://github.com/GoGoKo699/Quantum-Shallow-Circuit-Certification/blob/def823a11b5af6be6ac877be2b6ba8339c75f16b/README.md#L3-L22) · [Project record](../projects/Quantum-Shallow-Circuit-Certification.json)

**Terminology** · identity testing

**References and methods used** · [How many copies identify a known random pure state with noisy local detectors?](../answers/learning-m-r.md#noisy-local-certification)

**Referenced by** · [How many copies identify a known random pure state with noisy local detectors?](../answers/learning-m-r.md#noisy-local-certification)

## Quantum-Syndrome-Memory

**Can a small early syndrome replace a coherent memory for quantum error records?**

A sublinear number of predetermined linear syndrome bits leaves the entire asymptotic information versus quantum memory tradeoff unchanged.

**Conditions and limits.** The source supplies independent pure nonorthogonal records from a fixed finite ensemble. The conclusion need not cover a linear number of checks.

[Original source](https://github.com/GoGoKo699/Quantum-Syndrome-Memory/blob/84530d40345838801443b2ce7f2fb06a84a820f0/README.md#L3-L11) · [Project record](../projects/Quantum-Syndrome-Memory.json)

**Terminology** · linear advice

## Quantum-Temporal-Readout

**Can destructive detectors reveal a Pauli expectation when each reading alone is uninformative?**

The parity of a full block can recover the ideal sign even when every proper subset reveals nothing. Interleaved reference blocks calibrate the temporal contrast.

**Conditions and limits.** Trusted product rotations, hidden Pauli masks and fresh reference probes are available. The detector may retain quantum memory and drift.

[Original source](https://github.com/GoGoKo699/Quantum-Temporal-Readout/blob/6cade57da12831aaf9ad42c71fe95d7e990cdc0e/README.md#L3-L10) · [Project record](../projects/Quantum-Temporal-Readout.json)

**Terminology** · temporal parity

**References and methods used** · [Can unknown qubit copies provide their own calibration for a binary detector?](../answers/learning-m-r.md#quantum-reference-free-readout)

**Referenced by** · [Can unknown qubit copies provide their own calibration for a binary detector?](../answers/learning-m-r.md#quantum-reference-free-readout)

## Quantum-Tomography-Disturbance

**How much disturbance accumulates during adaptive tomography of a pure qubit?**

For a pure source, minimum expected cumulative fidelity disturbance grows logarithmically in preparation count over the stated accuracy range.

**Conditions and limits.** The Bloch radius is known. Each rank-one projective measurement releases its output without repair, and no quantum memory passes between copies.

[Original source](https://github.com/GoGoKo699/Quantum-Tomography-Disturbance/blob/b6c55f3825d89e6b838c9dfd148f2e82d1ec666f/README.md#L3-L13) · [Project record](../projects/Quantum-Tomography-Disturbance.json)

**Terminology** · measurement backaction

## Quantum-Tracking-Latency

**Can a dephasing qubit help track a slowly switching sign?**

With a one-tick delay, a retained qubit preserving half its off-diagonal amplitude beats every classical-record receiver. In the noiseless case a qubit and a sign bit attain about 0.718438 errors per rare flip.

**Conditions and limits.** Each tick supplies one of two pure states with squared overlap one half. Reports are final. Take the long-run average before the rare-switch limit.

[Original source](https://github.com/GoGoKo699/Quantum-Tracking-Latency/blob/81ddcb6a4d766cd17ce51008eb04cd2140e8aa9c/README.md#L3-L27) · [Project record](../projects/Quantum-Tracking-Latency.json)

**Terminology** · delayed quantum decisions · dephased memory · hidden Markov sign · one-tick tracking · rare switches

**Open at this revision.** [What is the exact optimal error per rare flip when a one-tick delay is allowed but only classical memory survives?](https://github.com/GoGoKo699/Quantum-Tracking-Latency/blob/81ddcb6a4d766cd17ce51008eb04cd2140e8aa9c/README.md#L7-L13)

**References and methods used** · [How much memory extracts all the work available from a correlated qubit stream?](../answers/thermodynamics-m-r.md#quantum-predictive-work-hierarchy)

**Referenced by** · [How much memory extracts all the work available from a correlated qubit stream?](../answers/thermodynamics-m-r.md#quantum-predictive-work-hierarchy)

## Quantum-Training-Contamination

**How many contaminated training specimens identify a clean quantum source?**

At a fixed nonzero contamination below one and sufficiently large dimension, the required count grows as inverse target risk cubed. For a known clean fraction a at most one half, risk vanishes exactly when both Na² and da diverge.

**Conditions and limits.** Each mixture contains a known fraction of one unknown pure state. The clean test is equally likely to be that state or the maximally mixed background.

[Original source](https://github.com/GoGoKo699/Quantum-Training-Contamination/blob/1a814041a43ba8be3c52514afa352068dc8d6576/README.md#L3-L33) · [Project record](../projects/Quantum-Training-Contamination.json)

**Terminology** · clean training fraction · quantum classifiers · rare clean examples · training purity · vanishing contamination

**Open at this revision.** [What is the exact risk constant at the boundary where the clean training fraction becomes small?](https://github.com/GoGoKo699/Quantum-Training-Contamination/blob/1a814041a43ba8be3c52514afa352068dc8d6576/science/rare-clean.md#L3-L21)

**References and methods used** · [How many copies of a flat-rank program state implement one unknown reflection?](../answers/algorithms-a-f.md#collective-quantum-programming) · [How does mixture rank affect the benefit of keeping quantum training examples coherent?](../answers/learning-m-r.md#quantum-classification-rank-limits)

**Referenced by** · [How many copies of a flat-rank program state implement one unknown reflection?](../answers/algorithms-a-f.md#collective-quantum-programming) · [How does mixture rank affect the benefit of keeping quantum training examples coherent?](../answers/learning-m-r.md#quantum-classification-rank-limits)

## Quantum-Training-Robustness

**Does exact gate identification by pure probes ensure linear sensitivity to weak noise?**

Two probes can identify a qubit gate exactly yet have quadratic mean loss for a weak dissipative error. A third probe detects the same error at first order.

**Conditions and limits.** The example concerns survival tests. A positive operator variance gap gives a linear guarantee for a fixed probe menu.

[Original source](https://github.com/GoGoKo699/Quantum-Training-Robustness/blob/b5015e347fb916e38445939133d1801ff703d999/README.md#L5-L13) · [Project record](../projects/Quantum-Training-Robustness.json)

**Related paper** · [Probe Geometry and the Cost of Quantum Gate Certification](https://arxiv.org/abs/2611.40682v1) · arXiv 2611.40682v1 · [Publication details in the source](https://github.com/GoGoKo699/Quantum-Training-Robustness/blob/b5015e347fb916e38445939133d1801ff703d999/README.md#L1-L13)

**Terminology** · gate certification · operator variance gap · pure-state probes · weak dissipative error

## Quantum-Transient-Detection

**Can a one-pass detector match a joint measurement for a short burst at an unknown time?**

A classical trigger and logarithmic quantum memory attain the collective Gaussian error curve, even for an unknown burst state. Immediate measurement of every qubit loses at leading order for distinct full-rank noncommuting states.

**Conditions and limits.** The background state and length m of a single possible burst are known. The detector makes one binary decision.

[Original source](https://github.com/GoGoKo699/Quantum-Transient-Detection/blob/20be9a01f364c6c94a032eb5a7f5192b54016cf1/README.md#L3-L7) · [Project record](../projects/Quantum-Transient-Detection.json)

**Terminology** · false alarm · fixed quantum register · multiple transient signals · quantum burst verification · quantum change point · qubit burst detection · sandwiched Rényi divergence · separated bursts · transient signal

**Related questions**

- [How can I lower-bound the quantum memory needed to process a stream?](../routes/quantum-memory-lower-bounds.md)
- [How does the coherent memory requirement change between estimation, sampling and rare signal detection?](../comparisons/causal-spectrum-memory.md)

**References and methods used** · [How much coherent memory does total-spin measurement across two batches need?](../answers/algorithms-s-z.md#schur-sampling-memory)

**Referenced by** · [How much coherent memory does total-spin measurement across two batches need?](../answers/algorithms-s-z.md#schur-sampling-memory)

## Qubit-Channel-Handedness

**How many uses of a qubit channel in one hidden frame can reveal its handedness?**

For distinguishable conjugate channels, a shared input and output frame requires two, three, four or six calls depending on the channel. Independent frames require nine.

**Conditions and limits.** The channel candidates are known. The hidden axes are redrawn independently between blocks. Below threshold, additional blocks of that same length cannot recover the missing information.

[Original source](https://github.com/GoGoKo699/Qubit-Channel-Handedness/blob/0f12d00d5fa9bc0345227d4b13abc37c286c2b38/README.md#L3-L14) · [Project record](../projects/Qubit-Channel-Handedness.json)

**Terminology** · channel chirality · complex conjugate channel · rotation average · unknown reference frame

**References and methods used** · [When does quantum memory help identify the handedness of three Bloch vectors?](../answers/sensing-m-r.md#quantum-chirality-receiver)

**Referenced by** · [When does quantum memory help identify the handedness of three Bloch vectors?](../answers/sensing-m-r.md#quantum-chirality-receiver)

## Qudit-Stabilizer-Learning-Cost

**How many specimens reveal every exact unsigned Weyl symmetry of a qudit state?**

At fixed gap, confidence and local dimension, optimal copy cost grows linearly with the number of qudits. Measuring at most five copies together suffices.

**Conditions and limits.** The source provides independent copies of a pure state. All nonsymmetries have expectation magnitude separated from one by a promised gap.

[Original source](https://github.com/GoGoKo699/Qudit-Stabilizer-Learning-Cost/blob/28835c353be950022070d103a53f1170f6e4bccd/README.md#L3-L26) · [Project record](../projects/Qudit-Stabilizer-Learning-Cost.json)

**Terminology** · stabilizer learning

**References and methods used** · [Can incomplete Bell records lower the shot cost of recovering exact Pauli symmetries?](../answers/learning-a-f.md#erased-bell-sampling) · [How many copies certify a nontrivial stabilizer direction without error?](../answers/learning-s-z.md#stabilizer-generator-copy-threshold)

**Referenced by** · [Can incomplete Bell records lower the shot cost of recovering exact Pauli symmetries?](../answers/learning-a-f.md#erased-bell-sampling) · [How many copies certify a nontrivial stabilizer direction without error?](../answers/learning-s-z.md#stabilizer-generator-copy-threshold)

## Random-Matching-Bilocality

**Can an entanglement-swapping test tolerate correlated source schedules?**

A fixed pairing admits classical reproduction of the pooled two-setting data. Randomly pairing stored links instead gives a finite-sample test against correlated schedules.

**Conditions and limits.** Endpoints use fresh settings and seal records before learning the pairing. The relay has no access to those settings or outcomes.

[Original source](https://github.com/GoGoKo699/Random-Matching-Bilocality/blob/ff64751ca087c668b59078a7470a51a9594778d6/README.md#L3-L12) · [Project record](../projects/Random-Matching-Bilocality.json)

**Terminology** · entanglement swapping · matching information · route leakage
