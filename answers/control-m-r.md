# Control, circuits and architecture — M-R

[All questions in this subject](../subjects/control.md) · [All subjects](../README.md)

## Multiphoton-Distillation-Threshold

**How many imperfect photons suffice to supply m occupied ports with a symmetric internal state?**

Both failure probability and joint error can vanish exactly when the raw photon count grows faster than m². In the quadratic regime even rare heralding leaves a nonzero conditional error.

**Conditions and limits.** The errors are independent with fixed probability strictly between zero and one. Each bad photon occupies its own orthogonal mode. Adaptive passive optics use ideal counting, switching and storage.

[Original source](https://github.com/GoGoKo699/Multiphoton-Distillation-Threshold/blob/ec6402e000581573fd19992bc1250507c1287c7b/README.md#L3-L23) · [Project record](../projects/Multiphoton-Distillation-Threshold.json)

**Terminology** · heralded photons · internal symmetry · multiphoton distillation · private photon tags

**Related questions**

- [How does keeping some photons change a Fourier test for mismatched photons?](../comparisons/six-port-photon-mismatch.md)

**References and methods used** · [How do losses and dark counts affect tests of photon indistinguishability?](../answers/learning-m-r.md#photon-indistinguishability-certification)

**Referenced by** · [How do losses and dark counts affect tests of photon indistinguishability?](../answers/learning-m-r.md#photon-indistinguishability-certification)

## Noisy-Ising-Defect-Floor

**How small can the density of domain walls be in a noisy Ising preparation?**

The minimum density has order √p at independent depolarization probability p after each layer. Depth of order 1/√p suffices.

**Conditions and limits.** Start along +X in any fixed spatial dimension. Local gates preserve global spin flip. There is no external memory, measurement or reset.

[Original source](https://github.com/GoGoKo699/Noisy-Ising-Defect-Floor/blob/facb9e0e85ed23d05488350b66da1f53ff13a946/README.md#L3-L5) · [Project record](../projects/Noisy-Ising-Defect-Floor.json)

**Terminology** · depolarizing noise · Ising domain walls · noisy state preparation · spin flip symmetry

**References and methods used** · [How much does an unknown common field offset cost in an Ising quench?](../answers/control-g-l.md#ising-quench-calibration)

**Referenced by** · [How much does an unknown common field offset cost in an Ising quench?](../answers/control-g-l.md#ising-quench-calibration)

## Noisy-Measurement-Recovery

**Which rank-one measurements can be recovered from noisy detector reports?**

Join input coordinates coupled by a support projector of a calibration effect. Exact heralded recovery is possible precisely when each target outcome lies within a single connected component. Success can then approach one.

**Conditions and limits.** The target has finitely many rank-one effects. Unknown phases stay fixed from training to application. The calibration detector is removed before the data arrive.

[Original source](https://github.com/GoGoKo699/Noisy-Measurement-Recovery/blob/be32c5a10335a609aba0e2e817a32236cb19e270/README.md#L3-L20) · [Project record](../projects/Noisy-Measurement-Recovery.json)

**Terminology** · detector calibration · heralded measurement · rank-one measurement · sparse target · support graph

## Oscillator-Gate-Robustness-Cost

**How much extra force makes an oscillator-mediated entangling angle insensitive to detuning?**

Robustness costs no extra force for a conjugation-invariant force space. If the phase matrix is a nonzero multiple of the trajectory-overlap matrix, robustness is impossible.

**Conditions and limits.** The result concerns first-order angle robustness at a fixed nonzero target angle and measures integrated squared effective force.

[Original source](https://github.com/GoGoKo699/Oscillator-Gate-Robustness-Cost/blob/da1f876b186ddb8f5045e61a6cba8a3c1b496e87/README.md#L23-L66) · [Project record](../projects/Oscillator-Gate-Robustness-Cost.json)

**Terminology** · detuning · geometric phase

## Parallel-Rydberg-Phase-Crosstalk

**Can two simultaneous controlled-Z gates induce a phase involving all four atoms?**

The isolated pair excitation history predicts the leading four-atom phase. Delaying one drive can cancel this term while the gates still overlap.

**Conditions and limits.** Interactions couple Rydberg excitations in distinct pairs. The cancellation concerns the leading phase contribution.

[Original source](https://github.com/GoGoKo699/Parallel-Rydberg-Phase-Crosstalk/blob/6cb30f63f0f4f7b12da8f360b3ceebd251e1d2bf/README.md#L3-L5) · [Project record](../projects/Parallel-Rydberg-Phase-Crosstalk.json)

**Terminology** · CZ gates · Ramsey interference

**Open at this revision.** [Can an experiment resolve the predicted separation between the Ramsey signal and return-phase zero crossings near 16.07% delay in the phase-only example?](https://github.com/GoGoKo699/Parallel-Rydberg-Phase-Crosstalk/blob/6cb30f63f0f4f7b12da8f360b3ceebd251e1d2bf/README.md#L26-L28)

## Pauli-Measurement-Entanglement

**When do entangled detector effects improve the visibility exponent for a late Pauli choice?**

The exponent improves over separable effects precisely when Pauli weight exceeds half the register in the limiting fraction. No bounded entanglement depth attains that improved exponent.

**Conditions and limits.** One detector measures a single copy and retains only classical data. Every input must give the correct unbiased noisy marginal. Depth constrains normalized effects.

[Original source](https://github.com/GoGoKo699/Pauli-Measurement-Entanglement/blob/c858f54d43ef7246588c7f2c9d8843238f6100b7/README.md#L3-L12) · [Project record](../projects/Pauli-Measurement-Entanglement.json)

**Terminology** · joint measurability · measurement entanglement depth · Pauli visibility

## Phase-Gate-Failure-Disturbance

**How much exact delayed phase-gate success is compatible with a bound on damage to the data after rejection?**

With N training calls and m later qubits satisfying N+1=(L+1)m, the optimum success odds are 2L√(δ(1−δ)). Requiring exact data recovery on rejection forces zero success.

**Conditions and limits.** Damage δ ranges from zero to one half in conditional half-diamond distance. All calls precede the parallel data batch and the program may be consumed.

[Original source](https://github.com/GoGoKo699/Phase-Gate-Failure-Disturbance/blob/df3aabdf81f45f7b931ea7b13d728b1921768dac/README.md#L3-L9) · [Project record](../projects/Phase-Gate-Failure-Disturbance.json)

**Terminology** · conditional failure damage · delayed gate application · heralded quantum programming · probabilistic phase gate retrieval

**Open at this revision.** [What is the exact finite success probability for a given failure tolerance when N+1 is not divisible by the number of delayed qubits?](https://github.com/GoGoKo699/Phase-Gate-Failure-Disturbance/blob/df3aabdf81f45f7b931ea7b13d728b1921768dac/science/result.md#L11-L17)

**References and methods used** · [How often can one stored qubit and a classical record apply an unknown phase gate exactly to later data?](../answers/storage-m-r.md#one-qubit-phase-program)

**Referenced by** · [How often can one stored qubit and a classical record apply an unknown phase gate exactly to later data?](../answers/storage-m-r.md#one-qubit-phase-program)

## Photon-Distillation-Yield-Limits

**How many input photons does passive distillation consume to reduce distinguishability error?**

For a large first-order reduction factor R, the optimal mean photon cost approaches 4R including failed trials. Ideal success is asymptotically at most one quarter.

**Conditions and limits.** The expansion at zero error precedes the large-batch limit. The interferometer is lossless and uses vacuum auxiliaries and ideal photon counting.

[Original source](https://github.com/GoGoKo699/Photon-Distillation-Yield-Limits/blob/fe017c578b3f9451195a5acf9d18090539e9a2ae/README.md#L3-L32) · [Project record](../projects/Photon-Distillation-Yield-Limits.json)

**Terminology** · heralded photon · indistinguishability

## Photon-Feedback-Focusing

**How many one-bit photon trials does focusing require as the number of feedback rounds changes?**

At fixed positive background, one batch costs order d³, two cost d^(5/2) and order log d batches reach order d² log d. Zero background allows order d² with one batch.

**Conditions and limits.** The target is squared overlap at least one half with probability at least 0.9. One fixed target, known background, full complex amplitude control and all incident photons counted.

[Original source](https://github.com/GoGoKo699/Photon-Feedback-Focusing/blob/dc25dac94085a583242f3e228861ad6643f9bb99/README.md#L3-L19) · [Project record](../projects/Photon-Feedback-Focusing.json)

**Terminology** · interference with a learned reference

**References and methods used** · [When do collective measurements become necessary to locate an empty direction in a quantum state?](../answers/sensing-m-r.md#quantum-dark-direction-receiver)

**Referenced by** · [When do collective measurements become necessary to locate an empty direction in a quantum state?](../answers/sensing-m-r.md#quantum-dark-direction-receiver)

## Quantum-Atom-Array-Feedback

**How sharply does a single image identify a safe plan for every target in an atom array?**

With five candidates per site, the transition occurs at ln(4/3) detected photons per occupied trap. With unrestricted feedback its width scales as 1/√(5Nδ), even with one unknown common optical phase.

**Conditions and limits.** Vacancies are independent with probability δ, Nδ diverges and Nδ² vanishes. The image preserves coherent phase and one wrong choice loses the entire trial.

[Original source](https://github.com/GoGoKo699/Quantum-Atom-Array-Feedback/blob/9bf84e2f183a3689fa23bbaa2282c59eaa4a6e86/README.md#L3-L31) · [Project record](../projects/Quantum-Atom-Array-Feedback.json)

**Terminology** · brightness threshold · coherent image · feedback bits · neutral atom array · shared optical phase · two-bank exclusion · vacancy detection · vacancy pair · whole-array success

**Related questions**

- [When does a common unknown phase prevent success across an entire array?](../comparisons/two-bank-phase-exclusion.md)

**References and methods used** · [Can a longer joint measurement help exclusion when two letters show no improvement?](../answers/learning-m-r.md#quantum-exclusion-multiplicativity)

**Referenced by** · [Can a longer joint measurement help exclusion when two letters show no improvement?](../answers/learning-m-r.md#quantum-exclusion-multiplicativity)

## Quantum-Borrowed-Ancilla-Cost

**How accurately can borrowed qubits implement a CCZ gate under excitation conservation?**

With the random choice discarded, the optimal randomized half-diamond error is the square of the deterministic optimum. Scoring the choice record restores the deterministic optimum.

**Conditions and limits.** Every elementary gate conserves excitation and acts on at most two qubits. Error includes the borrowed qubits and their correlations.

[Original source](https://github.com/GoGoKo699/Quantum-Borrowed-Ancilla-Cost/blob/8702e6b06b3e0907aa5ede71aea34ed77f43de6d/README.md#L3-L25) · [Project record](../projects/Quantum-Borrowed-Ancilla-Cost.json)

**Terminology** · controlled sign · dirty qubits

**Related questions**

- [When can borrowed qubits replace initialized workspace?](../routes/borrowed-qubits.md)

## Quantum-Bus-Parallelism

**Does limiting oscillator occupation slow down parallel entangling gates?**

For one lossless mode, limiting every spin branch to one quantum of mean added occupation forces linear duration in the pair count. Limiting only the average allows square-root duration.

**Conditions and limits.** Independent pairs use closed geometric gates with commuting linear conditional forces at fixed per-qubit force.

[Original source](https://github.com/GoGoKo699/Quantum-Bus-Parallelism/blob/3cf032c068fd34f8b40d7fd4d3720dee795364b3/README.md#L3-L5) · [Project record](../projects/Quantum-Bus-Parallelism.json)

**Terminology** · conditional force · oscillator occupation

## Quantum-Clock-Harmonics

**Can coherent conversion make a better high harmonic than estimating a clock phase first?**

When the harmonic divided by √n tends to a finite positive constant c, coherent conversion strictly beats estimation and preparation. The latter gives fidelity one half plus exp(−c²/(2r²))/2.

**Conditions and limits.** The n input spins have fixed known positive polarization r and a common unknown equatorial direction. Conversion is deterministic and the score is worst-phase squared fidelity.

[Original source](https://github.com/GoGoKo699/Quantum-Clock-Harmonics/blob/e5c3769c7118d1ef63a332d0d1e84caf5a11b40b/README.md#L3-L13) · [Project record](../projects/Quantum-Clock-Harmonics.json)

**Terminology** · clock conversion · equatorial qubits · phase multiplication

## Quantum-Control-Coherence

**What determines the coherence cost of implementing a gate under exact energy conservation?**

Each rationally independent transition frequency contributes half a bit to the leading coherence requirement for each halving of the error tolerance.

**Conditions and limits.** The finite system Hamiltonian and target gate are fixed. The controller starts independently of the unknown input.

[Original source](https://github.com/GoGoKo699/Quantum-Control-Coherence/blob/42f048e842a97d1e6203ae28bcff01274e732b3b/README.md#L3-L9) · [Project record](../projects/Quantum-Control-Coherence.json)

**Terminology** · heralded gate implementation

**References and methods used** · [How large a battery can herald exact success for n copies of a gate?](../answers/thermodynamics-g-l.md#heralded-gate-battery)

**Referenced by** · [How large a battery can herald exact success for n copies of a gate?](../answers/thermodynamics-g-l.md#heralded-gate-battery)

## Quantum-Cooling-Geometry

**How do cold contact locations affect initialization of a noisy quantum grid?**

The optimal error scales as the depolarization probability times the sum of distances to the nearest contact, capped at order one.

**Conditions and limits.** The grid is a filled rectangle of fixed dimension, contacts are nonempty and each site depolarizes independently per round.

[Original source](https://github.com/GoGoKo699/Quantum-Cooling-Geometry/blob/78f4367ec26cf0852865f6f2aa92e0f2b07fd889/README.md#L3-L15) · [Project record](../projects/Quantum-Cooling-Geometry.json)

**Terminology** · cold contacts · register initialization

## Quantum-Design-Steering-Cost

**How much phase coherence does charge-conserving steering of an exact state 2-design require?**

The minimum reference quantum Fisher information equals four times the system dimension times the charge variance in the maximally mixed state.

**Conditions and limits.** The pair is maximally entangled at fixed total charge, every outcome is retained and the reference can be consumed.

[Original source](https://github.com/GoGoKo699/Quantum-Design-Steering-Cost/blob/6090952cf498617ef0bbd2166659693079388c26/README.md#L3-L20) · [Project record](../projects/Quantum-Design-Steering-Cost.json)

**Terminology** · charge conservation · phase reference

## Quantum-Dirty-Bus-Phase-Compilation

**How many borrowed qubits does a four-pass bus need for an Ising phase layer?**

Pairing Smith invariants attains the minimum. Binary sign layers need half the matrix rank rounded up.

**Conditions and limits.** The four passes alternate between registers without direct data gates. All bus correlations must return intact.

[Original source](https://github.com/GoGoKo699/Quantum-Dirty-Bus-Phase-Compilation/blob/4639a5fd916b39a4d9327d6bcc7b9b14a764ff3e/README.md#L3-L12) · [Project record](../projects/Quantum-Dirty-Bus-Phase-Compilation.json)

**Terminology** · borrowed workspace · Smith normal form

## Quantum-Distributed-Addressed-Phases

**What is the Bell-pair cost of a coherent addressed phase lookup on a tree?**

The minimum is two Bell pairs per address bit on every edge.

**Conditions and limits.** The gate combines addresses by XOR and phases the parity of selected data without moving input registers between modules.

[Original source](https://github.com/GoGoKo699/Quantum-Distributed-Addressed-Phases/blob/60a000f740ca1c8de40eac8c2a4a921bd39ad0b5/README.md#L3-L13) · [Project record](../projects/Quantum-Distributed-Addressed-Phases.json)

**Terminology** · collective phase gates

**References and methods used** · [Can a tree circuit minimize entangling gates on every link at once for a collective Ising phase?](../answers/control-m-r.md#quantum-tree-phase-compilation)

**Referenced by** · [Can a tree circuit minimize entangling gates on every link at once for a collective Ising phase?](../answers/control-m-r.md#quantum-tree-phase-compilation)

## Quantum-Dual-Rail-Erasure-Control

**How quickly can a bounded coupling turn unequal rail loss into a state-independent erasure?**

A constant resonant pulse is optimal at every deadline. Exact coherent correction requires coupling above a quarter of the decay-rate difference.

**Conditions and limits.** The two excitation decay rates are fixed. An orthogonal vacuum flags loss.

[Original source](https://github.com/GoGoKo699/Quantum-Dual-Rail-Erasure-Control/blob/078ff88a6e0d7bcf7eab875ffc9e18ae0d9aa640/README.md#L3-L14) · [Project record](../projects/Quantum-Dual-Rail-Erasure-Control.json)

**Terminology** · loss tolerant sensing

**References and methods used** · [How much phase information survives loss of any three of thirty sensors?](../answers/sensing-m-r.md#quantum-erasure-budget-metrology)

**Referenced by** · [How much phase information survives loss of any three of thirty sensors?](../answers/sensing-m-r.md#quantum-erasure-budget-metrology)

## Quantum-Erasure-Recovery-Compiler

**How can a compiler minimize the CNOT cost of recovery after known qubit losses?**

Minimizing a graph parity cost over surviving logical Pauli pairs gives the exact optimum.

**Conditions and limits.** A stabilizer code encodes one logical qubit and the output site and hardware graph are fixed.

[Original source](https://github.com/GoGoKo699/Quantum-Erasure-Recovery-Compiler/blob/f3085ffc6ace676b8bdbec51e4cacfa81ced061d/README.md#L3-L12) · [Project record](../projects/Quantum-Erasure-Recovery-Compiler.json)

**Terminology** · correlated loss

**References and methods used** · [How much randomness must a correlated erasure mask have to support quantum communication?](../answers/communication-a-f.md#correlated-erasure-capacity)

**Referenced by** · [How much randomness must a correlated erasure mask have to support quantum communication?](../answers/communication-a-f.md#correlated-erasure-capacity)

## Quantum-Gain-Robust-Speed-Limits

**What is the fastest qubit gate that cancels a constant gain error to first order?**

For principal eigenangle θ and norm bound Ω, the minimum time is √(θ² + 2πθ) divided by Ω.

**Conditions and limits.** The phase-sensitive gate allows full three-axis control without drift. One multiplicative error affects the entire waveform.

[Original source](https://github.com/GoGoKo699/Quantum-Gain-Robust-Speed-Limits/blob/c71cab758fec1dc574f4c50a1ec7b2365b9dfabc/README.md#L3-L13) · [Project record](../projects/Quantum-Gain-Robust-Speed-Limits.json)

**Terminology** · calibration error · composite pulse

**References and methods used** · [How long must one pulse last to flip a resonant spin while preserving a coherent spectator register?](../answers/control-a-f.md#frequency-selective-gate-time)

**Referenced by** · [How long must one pulse last to flip a resonant spin while preserving a coherent spectator register?](../answers/control-a-f.md#frequency-selective-gate-time)

## Quantum-Measurement-Lifting

**How many destructive detector calls recover the quantum state update of a projective measurement?**

In dimension d, exactly d calls suffice and are necessary for universal heralded recovery of the Lüders instrument.

**Conditions and limits.** The rank partition is fixed and nontrivial. Adaptation and quantum memory do not lower the threshold.

[Original source](https://github.com/GoGoKo699/Quantum-Measurement-Lifting/blob/c833b66019e530904a7e047c8e1dc32ebe2a32b4/README.md#L3-L15) · [Project record](../projects/Quantum-Measurement-Lifting.json)

**Terminology** · projective measurement

**Open at this revision.** [With d destructive calls in dimension d and known degenerate projector ranks, what is the optimal adaptive success probability for exact heralded Lüders recovery?](https://github.com/GoGoKo699/Quantum-Measurement-Lifting/blob/c833b66019e530904a7e047c8e1dc32ebe2a32b4/README.md#L25-L27)

## Quantum-Mixing-Depth

**How fast can a circuit mix a register with increasingly sparse random noise contacts?**

Typical optimal depth has the larger of two scales, 1/p and the d-th root of ln(np)/p. They measure the cost of injecting enough noise and reaching contacts from empty regions.

**Conditions and limits.** The d-dimensional lattice has n sites. Independent contact probability p vanishes while np diverges. Contact positions are fixed and known to the circuit planner.

[Original source](https://github.com/GoGoKo699/Quantum-Mixing-Depth/blob/819f0ddb601e09e38144ce27b55fd71eb2fe9f5d/README.md#L3-L38) · [Project record](../projects/Quantum-Mixing-Depth.json)

**Terminology** · depolarization

## Quantum-Parity-Ancilla-Tradeoff

**How does ancilla placement affect the depth of a coherent parity measurement?**

Optimal quantum depth is proportional to one plus the longest stretch of data lacking an initialized ancilla.

**Conditions and limits.** The circuit runs on a nearest-neighbor line and must return both the parity and the projected state, including reference correlations.

[Original source](https://github.com/GoGoKo699/Quantum-Parity-Ancilla-Tradeoff/blob/cc4d5ebe1994c5ecb2d14879fee096b13603ee6e/README.md#L3-L10) · [Project record](../projects/Quantum-Parity-Ancilla-Tradeoff.json)

**Terminology** · nondestructive parity

**References and methods used** · [How far must a single two-qubit gate reach to improve final logical Y readout?](../answers/storage-m-r.md#quantum-logical-y-readout)

**Referenced by** · [How far must a single two-qubit gate reach to improve final logical Y readout?](../answers/storage-m-r.md#quantum-logical-y-readout)

## Quantum-Parity-Under-Erasure

**How much coherent memory retains the information in a stream of quantum erasure records?**

For m records, retaining a fixed fraction strictly between zero and one of the collective information costs Θ(√m) levels. Exact readout costs Θ(m) levels. Any diverging dimension recovers the exponential rate.

**Conditions and limits.** Independent identically calibrated noncommuting qubit records may be mixed. The receiver finishes a single pass before accessing the data and may retain unlimited classical information.

[Original source](https://github.com/GoGoKo699/Quantum-Parity-Under-Erasure/blob/00ca67508db3c94bd3c032f74a977186ccf50d6e/README.md#L32-L36) · [Project record](../projects/Quantum-Parity-Under-Erasure.json)

**Terminology** · eigenvalue products · parity information · survival record spectrum

**References and methods used** · [Can a coherent qubit reveal a temporal parity invisible to every shorter test?](../answers/learning-s-z.md#temporal-parity-memory)

**Referenced by** · [Can a coherent qubit reveal a temporal parity invisible to every shorter test?](../answers/learning-s-z.md#temporal-parity-memory)

## Quantum-Phase-Programming-Cost

**Can measuring the clock before any data arrive minimize the cost of exact phase programming?**

A phase measurement and a common signed offset attain the coherent optimum. For M slots it equals the inverse overlap of square roots of a fair binomial law and its M-step shift. More than N slots are impossible.

**Conditions and limits.** N identical equatorial qubits encode one unknown phase. Exact statistics use signed weights over repeated adaptive experiments and include entangled inputs.

[Original source](https://github.com/GoGoKo699/Quantum-Phase-Programming-Cost/blob/9866b622e7b67bb58254a5f09ebc54c8932b9134/README.md#L3-L14) · [Project record](../projects/Quantum-Phase-Programming-Cost.json)

**Terminology** · absolute weight · clock qubits · Dicke weight tag · flagged survival · programmable phase gates · signed phase slots · signed simulation

**Related questions**

- [Can a classical phase estimate replace coherent storage when the data arrive later?](../comparisons/signed-slots-after-loss-models.md)

**References and methods used** · [How much does a shared random seed reduce the worst-case error when programming the same phase on n qubits with M messages?](../answers/control-a-f.md#collective-phase-programming) · [Can noisy quantum phase gates be stored as clock qubits for future inputs?](../answers/communication-g-l.md#lossy-phase-conversion) · [How many quantum levels reproduce all adaptive visits to a controlled rotor?](../answers/storage-m-r.md#quantum-rotor-memory)

**Referenced by** · [How much does a shared random seed reduce the worst-case error when programming the same phase on n qubits with M messages?](../answers/control-a-f.md#collective-phase-programming) · [Can noisy quantum phase gates be stored as clock qubits for future inputs?](../answers/communication-g-l.md#lossy-phase-conversion) · [How many quantum levels reproduce all adaptive visits to a controlled rotor?](../answers/storage-m-r.md#quantum-rotor-memory)

## Quantum-Purification-Memory

**How much streaming memory matches collective purification accuracy?**

A register of output dimension achieves the optimal leading error. Losing one level raises that error even with unlimited classical memory.

**Conditions and limits.** Copies have a known fixed full-rank spectrum with simple largest eigenvalue and the receiver must return one system every run.

[Original source](https://github.com/GoGoKo699/Quantum-Purification-Memory/blob/631b6687fb9201118ec6bf3816bff7d08bd2d9eb/README.md#L3-L5) · [Project record](../projects/Quantum-Purification-Memory.json)

**Terminology** · leading eigenvector · noisy storage · streaming purification · thermal tilt · two parity sectors

**Open at this revision.** [For the three-level example with populations 0.6, 0.3 and 0.1, what are the exact streaming coefficients with one or two levels at every cut?](https://github.com/GoGoKo699/Quantum-Purification-Memory/blob/631b6687fb9201118ec6bf3816bff7d08bd2d9eb/README.md#L17-L29)

**Related questions**

- [How can I lower-bound the quantum memory needed to process a stream?](../routes/quantum-memory-lower-bounds.md)
- [How does one retained qubit help with purification and binary readout?](../comparisons/one-qubit-purification-noise.md)

**References and methods used** · [Can one noisy memory qubit still reveal a reversal in thermalization order?](../answers/dynamics-m-r.md#quantum-mpemba-readout) · [Can a receiver purify a noisy stream while retaining just one quantum register?](../answers/control-m-r.md#quantum-weak-swap-purification)

**Referenced by** · [Can one noisy memory qubit still reveal a reversal in thermalization order?](../answers/dynamics-m-r.md#quantum-mpemba-readout) · [Can a receiver purify a noisy stream while retaining just one quantum register?](../answers/control-m-r.md#quantum-weak-swap-purification)

## Quantum-Refocusing-Action

**How much support-weighted control action cancels unknown polynomial drift in all diagonal couplings up to fixed order?**

The minimum support-weighted control action scales as (d+1)n^(1+⌊k/2⌋). Local π pulses attain that order, and the lower bound permits entangling controls.

**Conditions and limits.** All diagonal Pauli interactions through fixed order k ≥ 2 on n spins may drift independently as polynomials of degree at most d. No extra register is available. Ideal instantaneous pulses and unrestricted timing precision are allowed.

[Original source](https://github.com/GoGoKo699/Quantum-Refocusing-Action/blob/dc69cc4ed7da3678befc94f5b0d9022455ddb038/README.md#L3-L9) · [Project record](../projects/Quantum-Refocusing-Action.json)

**Terminology** · dynamical decoupling · polynomial drift · quantum echo · support-weighted control

## Quantum-Refocusing-Pulse-Cost

**How many local pulses isolate parallel ZZ gates in a dense processor?**

Exact cancellation of all cross-pair couplings needs a pulse count quadratic in the number of disjoint target pairs.

**Conditions and limits.** The target couplings retain their full native evolution. The bound allows instantaneous local rotations and unequal intervals.

[Original source](https://github.com/GoGoKo699/Quantum-Refocusing-Pulse-Cost/blob/4303f848b2d07b17f9ca91e9f6bcbd825ebd9521/README.md#L3-L11) · [Project record](../projects/Quantum-Refocusing-Pulse-Cost.json)

**Terminology** · Ising couplings

**References and methods used** · [Can one evolution time identify every signed coupling in a dense Ising processor?](../answers/sensing-s-z.md#single-time-ising-calibration)

**Referenced by** · [Can one evolution time identify every signed coupling in a dense Ising processor?](../answers/sensing-s-z.md#single-time-ising-calibration)

## Quantum-Routing-Bandwidth

**Do initialized helpers speed up register exchange through a one-qubit bus?**

Clean reusable helpers improve optimal exact transfer time over equally many unknown occupied helpers by a factor of order the square root of one plus the helper count per module.

**Conditions and limits.** Each pairwise bus contact has bounded strength, simultaneous contacts are allowed, and internal operations take no charged time.

[Original source](https://github.com/GoGoKo699/Quantum-Routing-Bandwidth/blob/03435de579e4a051907775300a486e1c39b317fd/README.md#L3-L21) · [Project record](../projects/Quantum-Routing-Bandwidth.json)

**Terminology** · quantum bus

## Quantum-Seed-Efficient-Decoupling

**What does leaking part of a random control schedule cost?**

For equal slots the optimal error rises from order 1/n to order √(k/n) after disclosure of k bits. Unequal slots instead contribute the k largest caps in sum plus √k times the Euclidean norm of the rest.

**Conditions and limits.** A bath with memory learns up to k bits before n control slots with fixed total coupling, for k from one through n.

[Original source](https://github.com/GoGoKo699/Quantum-Seed-Efficient-Decoupling/blob/4a78c137ad55cc4ec9e61d11f42dd32b643c68aa/README.md#L3-L17) · [Project record](../projects/Quantum-Seed-Efficient-Decoupling.json)

**Terminology** · control schedule disclosure · Pauli frame · unequal slot strengths

## Quantum-Shift-Erasure-Depth

**How does independently flagged loss change the depth of a one-site shift on a full ring?**

The minimum depth is log n divided by −log(1−p), up to an additive constant. Inside that window the optimal half-diamond error at depth d and local dimension q is 1 − exp(−(1−q⁻²)np(1−p)^(d+1)) + o(1).

**Conditions and limits.** The controller knows the erasure mask before the circuit. There are no spare sites. Loss probability p lies strictly between zero and one and channel error is fixed.

[Original source](https://github.com/GoGoKo699/Quantum-Shift-Erasure-Depth/blob/471cd5e3808d03876e1056ff4c6d6497af887d46/README.md#L3-L11) · [Project record](../projects/Quantum-Shift-Erasure-Depth.json)

**Terminology** · Bell window test · erasure flag · flagged erasure runs · hidden replacement mask · nearest neighbor depth · noisy qubit shift · Poisson crossover · qudit shift · SWAP schedule

**References and methods used** · [Can local measurements recover a chiral index despite unknown preparation and readout errors?](../answers/learning-a-f.md#chiral-index-under-noise)

**Referenced by** · [Can local measurements recover a chiral index despite unknown preparation and readout errors?](../answers/learning-a-f.md#chiral-index-under-noise)

## Quantum-Shift-Fidelity

**How accurately can a shallow circuit shift a full quantum ring by one site?**

At depth d on n=K(d+1) sites of dimension q, block rotations attain the maximum entanglement fidelity q^(−2(K−1)). For K ≥ 3 every optimizer leaves one backward-moving factor per block after undoing the desired shift.

**Conditions and limits.** Each layer uses disjoint neighboring gates without auxiliary wires or measurements. Other ring sizes have separate upper and lower bounds.

[Original source](https://github.com/GoGoKo699/Quantum-Shift-Fidelity/blob/6b378818f9c0f3b7489a793ae6d28052573d95ab/README.md#L3-L25) · [Project record](../projects/Quantum-Shift-Fidelity.json)

**Terminology** · cyclic translation · moving cuts · quantum cellular automaton

## Quantum-Temporal-Feedback-Eraser

**How many feedback labels suffice to recover a qubit by coherent temporal detection?**

With K separate coherent windows, exactly K phase correction labels are needed and sufficient.

**Conditions and limits.** The photon spans one full relative-phase winding, K is at least two and the helper has calibrated local phase control.

[Original source](https://github.com/GoGoKo699/Quantum-Temporal-Feedback-Eraser/blob/8841d050e8983ae01e27197dc78f03d30856c392/README.md#L3-L11) · [Project record](../projects/Quantum-Temporal-Feedback-Eraser.json)

**Terminology** · temporal interference

## Quantum-Tree-Phase-Compilation

**Can a tree circuit minimize entangling gates on every link at once for a collective Ising phase?**

One compiler simultaneously attains every link minimum. For a phase of order eight with at least fourteen data qubits, saving one link CNOT forces half-diamond error of at least one fifth.

**Conditions and limits.** Each cut cost depends on its smaller data count and the phase order. The model permits local scratch and charges classical cleanup messages.

[Original source](https://github.com/GoGoKo699/Quantum-Tree-Phase-Compilation/blob/f9eef554ca745d706126c68263c9e7a761baf9b0/README.md#L3-L11) · [Project record](../projects/Quantum-Tree-Phase-Compilation.json)

**Terminology** · collective phase gates

**References and methods used** · [What is the Bell-pair cost of a coherent addressed phase lookup on a tree?](../answers/control-m-r.md#quantum-distributed-addressed-phases)

**Referenced by** · [What is the Bell-pair cost of a coherent addressed phase lookup on a tree?](../answers/control-m-r.md#quantum-distributed-addressed-phases)

## Quantum-Weak-Swap-Purification

**Can a receiver purify a noisy stream while retaining just one quantum register?**

Sequential weak SWAP tests achieve expected copy cost inversely proportional to target infidelity with a dimension-independent constant for signal weight above one half.

**Conditions and limits.** The filter discards on rejection, counts failed attempts and uses a fresh copy plus a disposable control qubit per round.

[Original source](https://github.com/GoGoKo699/Quantum-Weak-Swap-Purification/blob/4e77099caa1c48669186f20e4469690c18a155cf/README.md#L3-L7) · [Project record](../projects/Quantum-Weak-Swap-Purification.json)

**Terminology** · streaming purification

**Related questions**

- [How does one retained qubit help with purification and binary readout?](../comparisons/one-qubit-purification-noise.md)

**References and methods used** · [How much streaming memory matches collective purification accuracy?](../answers/control-m-r.md#quantum-purification-memory)

**Referenced by** · [How much streaming memory matches collective purification accuracy?](../answers/control-m-r.md#quantum-purification-memory)

## Remote-Gate-Entanglement-Cost

**How much entanglement replaces sequential feedback for a remote phase gradient?**

The leading cost in ebits is the smaller of target qubit count and half the base-two logarithm of inverse error, up to a logarithmic additive gap.

**Conditions and limits.** The controller holds one qubit and only one simultaneous classical exchange is allowed. Cost uses entanglement of formation and half-diamond accuracy.

[Original source](https://github.com/GoGoKo699/Remote-Gate-Entanglement-Cost/blob/05f0640ea0705df1261a0501f9ae1c356adc1034/README.md#L3-L16) · [Project record](../projects/Remote-Gate-Entanglement-Cost.json)

**Terminology** · controlled phase

**Open at this revision.** [What is the exact minimum entanglement of formation for a remote controlled phase gradient at finite half-diamond error with one simultaneous classical exchange?](https://github.com/GoGoKo699/Remote-Gate-Entanglement-Cost/blob/05f0640ea0705df1261a0501f9ae1c356adc1034/README.md#L5-L16)

## Rydberg-GHZ-Loss-Limit

**How does connectivity reduce Rydberg exposure for exact GHZ preparation?**

An eightfold degree increase halves the exposure scale in the cube-root regime. Perfect blockade needs only a fourfold increase for the same gain.

**Conditions and limits.** The cost integrates mean excitation count over time. The optimization varies fixed graphs and coherent controls under local drive and pair strength caps.

[Original source](https://github.com/GoGoKo699/Rydberg-GHZ-Loss-Limit/blob/022b8f8ba29ace39a61077a9faa1e52e0c5ff2f9/README.md#L3-L12) · [Project record](../projects/Rydberg-GHZ-Loss-Limit.json)

**Terminology** · cat state
