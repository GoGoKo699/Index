# Storage, error correction and fault tolerance — M-R

[All questions in this subject](../subjects/storage.md) · [All subjects](../README.md)

## Magic-State-Feedforward-Width

**Can removing a T gate increase how many measurement bits must arrive early?**

Yes. In the two-wire example, two T gates need one parity bit but a single T gate needs both bits.

**Conditions and limits.** The intervening Clifford is fixed. A final Clifford correction can wait until the entire record arrives.

[Original source](https://github.com/GoGoKo699/Magic-State-Feedforward-Width/blob/499921884c86360f584c7e4defe8efd38b65eaf6/README.md#L3-L15) · [Project record](../projects/Magic-State-Feedforward-Width.json)

**Terminology** · classical latency · phase correction

## Majorana-Readout-Compression

**How many qubits can be discarded before a degree-k Majorana observable is named?**

Constant visibility allows savings of order n/k qubits. Measuring total parity saves one qubit exactly. Keeping at least half the modes, extra savings cost exponentially in k times the extra discarded fraction.

**Conditions and limits.** One state on n modes, even 2 ≤ k ≤ n, free classical storage and worst-case contrast. This does not optimize tomography.

[Original source](https://github.com/GoGoKo699/Majorana-Readout-Compression/blob/799e5f655498cb160532b5ea0b120d9c9031285e/README.md#L3-L19) · [Project record](../projects/Majorana-Readout-Compression.json)

**Terminology** · parity compression

**References and methods used** · [How do noisy occupation reports affect simultaneous readout of fermionic correlations?](../answers/learning-a-f.md#fermionic-correlation-readout)

**Referenced by** · [How do noisy occupation reports affect simultaneous readout of fermionic correlations?](../answers/learning-a-f.md#fermionic-correlation-readout)

## Measurement-Free-Memory-Cost

**Can a quantum memory defer nonlinear correction until the final readout?**

Replacing a lost qubit with the ground state permits zero internal T gates. Maximally mixed replacements require order D log D internal T gates over D waits.

**Conditions and limits.** Both models store one qubit in at most D² live qubits with independent replacement probability 1/256 and half-diamond error at most 0.1.

[Original source](https://github.com/GoGoKo699/Measurement-Free-Memory-Cost/blob/f932f2bf51bd3c1a79827e02aa84cb69885d00cb/README.md#L32-L43) · [Project record](../projects/Measurement-Free-Memory-Cost.json)

**Terminology** · delayed basis information · noisy quantum storage

**Open at this revision.** [With 40% loss per wait and a 50% alarm rate, what detector sensitivity suffices for arbitrarily accurate finite-duration storage using zero internal T gates?](https://github.com/GoGoKo699/Measurement-Free-Memory-Cost/blob/f932f2bf51bd3c1a79827e02aa84cb69885d00cb/README.md#L59-L61)

**References and methods used** · [How much quantum information can resets with a new unknown direction each tick sustain?](../answers/storage-m-r.md#quantum-memory-reset-polarization)

**Referenced by** · [Can delayed basis disclosure certify how many qubits were retained?](../answers/learning-g-l.md#lattice-memory-certification) · [How much quantum information can resets with a new unknown direction each tick sustain?](../answers/storage-m-r.md#quantum-memory-reset-polarization)

## Mixed-Bath-Feedback-Recovery

**Can monitoring a mixed bath undo a partial SWAP?**

A joint Bell measurement on the bath and its purifier enables perfect recovery. With bath access alone, dissipation can outperform unitary corrections.

**Conditions and limits.** One collision with a maximally mixed bath is allowed. The receiver uses classical feedback and counts every trial.

[Original source](https://github.com/GoGoKo699/Mixed-Bath-Feedback-Recovery/blob/f41281b0f8e25fe1c307d37701a36d2343113c2b/README.md#L3-L28) · [Project record](../projects/Mixed-Bath-Feedback-Recovery.json)

**Terminology** · environment assisted recovery

**Open at this revision.** [For the qubit partial-SWAP collision with hidden report replacement, what is the optimum entanglement fidelity attainable with separable effects on the bath and purifier?](https://github.com/GoGoKo699/Mixed-Bath-Feedback-Recovery/blob/f41281b0f8e25fe1c307d37701a36d2343113c2b/README.md#L88-L99)

**References and methods used** · [How far can coherent environment measurements improve correction with noisy reports?](../answers/storage-m-r.md#noisy-environment-feedback)

**Referenced by** · [How far can coherent environment measurements improve correction with noisy reports?](../answers/storage-m-r.md#noisy-environment-feedback)

## Monitored-Memory-Control

**How should a monitored multilevel quantum memory be driven during storage?**

Either waiting or swapping the two least-damped levels once halfway through storage achieves optimal capacity, even allowing feedback.

**Conditions and limits.** Rank-one decay events are perfectly resolved and every trial contributes to the rate.

[Original source](https://github.com/GoGoKo699/Monitored-Memory-Control/blob/d0ae340186c8549ee15016703a7197583ccd08d2/README.md#L3-L3) · [Project record](../projects/Monitored-Memory-Control.json)

**Terminology** · decay record · jump feedback

## Multimode-Dark-Memory

**How much quantum information can a dark space store under collective emission?**

For N emitters and r radiation profiles, worst-case redundancy across all sectors is asymptotic to (r/2) log₂(N/r) qubits. Requiring a single excitation number gives ((r+1)/2) log₂(N/r) + O(r).

**Conditions and limits.** The ratio of emitter count to profile rank tends to infinity. Couplings may be uneven and rank may grow.

[Original source](https://github.com/GoGoKo699/Multimode-Dark-Memory/blob/58ca969a3ad11b0fbf2fa05ed4a391accf99829b/README.md#L3-L20) · [Project record](../projects/Multimode-Dark-Memory.json)

**Terminology** · collective absorption · collective decay · dark states · fixed excitation number · stationary dark code

**Related questions**

- [Does a dark state guarantee a reliable quantum memory?](../routes/dark-state-storage.md)
- [If collective emission vanishes on the code, what can still limit dark memory?](../comparisons/dark-memory-loss-crossover.md)

**References and methods used** · [How much capacity does dark encoding cost under independent local damping?](../answers/storage-g-l.md#loss-limited-dark-memory)

**Referenced by** · [How much capacity does dark encoding cost under independent local damping?](../answers/storage-g-l.md#loss-limited-dark-memory)

## Noisy-Environment-Feedback

**How far can coherent environment measurements improve correction with noisy reports?**

If classical error-label coding fails with probability e, both entanglement infidelity and half-diamond error are at least half of e squared. A biased phase flip attains the quadratic power.

**Conditions and limits.** The comparison uses the best classical code for the error labels.

[Original source](https://github.com/GoGoKo699/Noisy-Environment-Feedback/blob/9f34b9e82d42f27c8f71e9d3c198c0e561246477/README.md#L2-L4) · [Project record](../projects/Noisy-Environment-Feedback.json)

**Terminology** · environment assisted recovery

**Open at this revision.** [What is the exact optimum with a separable detector in the biased four-error partial-SWAP example with hidden replacement?](https://github.com/GoGoKo699/Noisy-Environment-Feedback/blob/9f34b9e82d42f27c8f71e9d3c198c0e561246477/README.md#L14-L14)

**References and methods used** · [Can monitoring a mixed bath undo a partial SWAP?](../answers/storage-m-r.md#mixed-bath-feedback-recovery)

**Referenced by** · [Can monitoring a mixed bath undo a partial SWAP?](../answers/storage-m-r.md#mixed-bath-feedback-recovery)

## Nonclassical-Quantum-Access

**Can a random mixture of deterministic access patterns explain every heralded recovery probability?**

On a five-carrier cycle, each adjacent pair recovers a qubit exactly with probability about 0.403622. Every such mixture averages at most 0.4.

**Conditions and limits.** Each carrier in the construction has dimension eight. The benchmark allows arbitrary finite carrier dimensions.

[Original source](https://github.com/GoGoKo699/Nonclassical-Quantum-Access/blob/195bc71936d298f01815629d7ca4fc137d022a9e/README.md#L3-L16) · [Project record](../projects/Nonclassical-Quantum-Access.json)

**Terminology** · erasure pattern · heralded recovery

## One-Qubit-Phase-Program

**How often can one stored qubit and a classical record apply an unknown phase gate exactly to later data?**

For N prior forward queries the optimal worst-case and uniform-average heralded probabilities both equal 1/(1+sin(π/(N+1))). N parallel calls and N+1 classical labels suffice.

**Conditions and limits.** No other retained quantum system or later oracle access. The optimum allows unrestricted classical storage and known operations.

[Original source](https://github.com/GoGoKo699/One-Qubit-Phase-Program/blob/b92e477fe807a741bc33b301c60d27d33d6bde35/README.md#L3-L13) · [Project record](../projects/One-Qubit-Phase-Program.json)

**Terminology** · probabilistic phase gate

**References and methods used** · [How much exact delayed phase-gate success is compatible with a bound on damage to the data after rejection?](../answers/control-m-r.md#phase-gate-failure-disturbance) · [Can a quantum program retain an unknown phase gate after probe losses?](../answers/storage-m-r.md#quantum-phase-gate-erasure)

**Referenced by** · [How much exact delayed phase-gate success is compatible with a bound on damage to the data after rejection?](../answers/control-m-r.md#phase-gate-failure-disturbance) · [Can a quantum program retain an unknown phase gate after probe losses?](../answers/storage-m-r.md#quantum-phase-gate-erasure)

## Particle-Number-Error-Cancellation

**Can coordinated local corrections reduce the cost of undoing dephasing?**

One shared classical choice of local signs keeps signed sampling cost bounded as the register grows. Inverting every site separately has exponential cost at nonzero noise.

**Conditions and limits.** Cancellation is exact on a fixed excitation sector with homogeneous independent dephasing of fixed strength.

[Original source](https://github.com/GoGoKo699/Particle-Number-Error-Cancellation/blob/8a0ce47093b8b0f4b2525371eea94e6f176afacb/README.md#L3-L19) · [Project record](../projects/Particle-Number-Error-Cancellation.json)

**Terminology** · error mitigation

**Open at this revision.** [What are the optimal real-mask and local-phase costs for exact dephasing cancellation at general finite width on a fixed particle-number sector?](https://github.com/GoGoKo699/Particle-Number-Error-Cancellation/blob/8a0ce47093b8b0f4b2525371eea94e6f176afacb/README.md#L90-L90)

**References and methods used** · [Can one correction undo depolarization for every low-weight Pauli observable?](../answers/storage-m-r.md#pauli-weight-error-cancellation)

**Referenced by** · [Can one correction undo depolarization for every low-weight Pauli observable?](../answers/storage-m-r.md#pauli-weight-error-cancellation)

## Pauli-Weight-Error-Cancellation

**Can one correction undo depolarization for every low-weight Pauli observable?**

A discrete minimax polynomial gives the exact signed cost, bounded at fixed maximum weight as the register grows. For one-site observables and selected pairs, a maximum-cut bound gives the exact cost on edge-transitive graphs.

**Conditions and limits.** The correction cancels one local depolarizing layer and must work before the downstream observable is known.

[Original source](https://github.com/GoGoKo699/Pauli-Weight-Error-Cancellation/blob/a24b520168c241b4f43ad8124384767b14478b82/README.md#L3-L9) · [Project record](../projects/Pauli-Weight-Error-Cancellation.json)

**Terminology** · edge-transitive graphs · error mitigation · maximum cut · signed Pauli sampling

**References and methods used** · [Can coordinated local corrections reduce the cost of undoing dephasing?](../answers/storage-m-r.md#particle-number-error-cancellation)

**Referenced by** · [Can coordinated local corrections reduce the cost of undoing dephasing?](../answers/storage-m-r.md#particle-number-error-cancellation)

## Predictive-Erasure-Memory

**How much of an erasure history must be remembered to protect one qubit during replay?**

Every two bits missing from the complete survivor record halve the optimal final concurrence with the Bell reference.

**Conditions and limits.** The binary survivor string is uniformly random and observed perfectly before replay. Exactly one wire survives each round.

[Original source](https://github.com/GoGoKo699/Predictive-Erasure-Memory/blob/92c576bd6e8e53c7001a84e7042483070ec0e67d/README.md#L3-L9) · [Project record](../projects/Predictive-Erasure-Memory.json)

**Terminology** · loss of memory sites

**Related questions**

- [How many bits of advance warning about losses can improve a quantum memory?](../routes/forecasting-erasure.md)

**References and methods used** · [How useful are measurement records delivered only at the end of quantum storage?](../answers/storage-m-r.md#quantum-memory-record-capacity)

**Referenced by** · [How useful are measurement records delivered only at the end of quantum storage?](../answers/storage-m-r.md#quantum-memory-record-capacity)

## Quantum-Bath-Memory-Gap

**Does a small tensor representation imply a small physical quantum memory?**

A family with linear bond dimension needs n−O(1) retained qubits. Storing all n qubits suffices.

**Conditions and limits.** The device receives a logarithmic-size parity question after n qubits and returns one answer. Operational error is fixed below one half and classical records are unlimited.

[Original source](https://github.com/GoGoKo699/Quantum-Bath-Memory-Gap/blob/8cf3ac8867f6ba3b7a270b8ba42cff3963701dad/README.md#L3-L14) · [Project record](../projects/Quantum-Bath-Memory-Gap.json)

**Terminology** · bond dimension · late parity question · process tensor · quantum simulator memory

**Related questions**

- [How can I lower-bound the quantum memory needed to process a stream?](../routes/quantum-memory-lower-bounds.md)

## Quantum-Battery-Recoverability

**How much excitation protects a quantum register during a gate powered by a lossy oscillator?**

With fixed positive bare coupling and photon loss rate, the total excitation budget must grow faster than the register size to the four-thirds power. Resonant gates attain this scale.

**Conditions and limits.** Total excitation includes register and battery. The construction uses switchable spectator couplers and ideal terminal recovery.

[Original source](https://github.com/GoGoKo699/Quantum-Battery-Recoverability/blob/dda67a41ffa79568ae38fe9f610cc1fc5a593be0/README.md#L11-L24) · [Project record](../projects/Quantum-Battery-Recoverability.json)

**Terminology** · photon loss · shared oscillator

## Quantum-Burst-Erasure-Exponents

**Do individual module erasure rates determine how well a quantum memory suppresses burst errors?**

The optimal suppression exponent depends on which groups of modules one burst can hit. Weighted covers of complementary module sets determine the exponent.

**Conditions and limits.** The result concerns dilute erasures with two-sided power tails of exponent above two and heralded locations.

[Original source](https://github.com/GoGoKo699/Quantum-Burst-Erasure-Exponents/blob/c827f22333296b9d7fbe4d66874c5f567b4392c8/README.md#L3-L12) · [Project record](../projects/Quantum-Burst-Erasure-Exponents.json)

**Terminology** · correlated loss · spatial faults

## Quantum-Common-Mode-Magic-Distillation

**Can correlated phase errors permit exact T-state distillation?**

A fixed three-input stabilizer filter achieves the optimal heralded success probability of one quarter, independently of the unknown phases.

**Conditions and limits.** The third input’s phase error equals the sum of the other two. Three inputs are minimal when all are phase sensitive.

[Original source](https://github.com/GoGoKo699/Quantum-Common-Mode-Magic-Distillation/blob/db8ba623fdd3d57ae39a7ce8da66d4e39522b334/README.md#L3-L5) · [Project record](../projects/Quantum-Common-Mode-Magic-Distillation.json)

**Terminology** · magic state distillation

**References and methods used** · [Can rerouting magic-state factory inputs suppress whole-source failures?](../answers/storage-m-r.md#quantum-magic-burst-routing)

**Referenced by** · [Can rerouting magic-state factory inputs suppress whole-source failures?](../answers/storage-m-r.md#quantum-magic-burst-routing)

## Quantum-Delayed-Syndrome-Decoder

**How many qubits of error information must survive until the syndrome arrives?**

A streaming decoder keeping one qubit and a classical index matches the minimum logical error of a collective measurement on all flags.

**Conditions and limits.** The repetition-code flags are pure and nonorthogonal. In a four-site example, keeping only a classical record loses accuracy.

[Original source](https://github.com/GoGoKo699/Quantum-Delayed-Syndrome-Decoder/blob/5d7d21f5b54628a9df9f1ea59066d14395204722/README.md#L3-L9) · [Project record](../projects/Quantum-Delayed-Syndrome-Decoder.json)

**Terminology** · erasure locations

**Open at this revision.** [How much quantum memory is necessary for delayed syndrome decoding with one fixed prior and several logical labels?](https://github.com/GoGoKo699/Quantum-Delayed-Syndrome-Decoder/blob/5d7d21f5b54628a9df9f1ea59066d14395204722/README.md#L46-L46)

**Related questions**

- [How can I lower-bound the quantum memory needed to process a stream?](../routes/quantum-memory-lower-bounds.md)

**References and methods used** · [Can a quantum flag compress replacement locations for exact recovery?](../answers/storage-m-r.md#quantum-erasure-flag-compression) · [Can a quantum flag reduce the cost of exact erasure correction at the Singleton boundary?](../answers/storage-m-r.md#quantum-singleton-metadata-cost)

**Referenced by** · [Can a quantum flag compress replacement locations for exact recovery?](../answers/storage-m-r.md#quantum-erasure-flag-compression) · [Can a quantum flag reduce the cost of exact erasure correction at the Singleton boundary?](../answers/storage-m-r.md#quantum-singleton-metadata-cost)

## Quantum-Erasure-Flag-Compression

**Can a quantum flag compress replacement locations for exact recovery?**

Two flag qubits suffice where a classical flag needs five symbols. The syndrome selects the flag measurement.

**Conditions and limits.** The comparison uses one specified 18-qubit CSS code with 14 correlated replacement events.

[Original source](https://github.com/GoGoKo699/Quantum-Erasure-Flag-Compression/blob/ce6ab9f2d6e57967d8e6175a6cd6e7d3abad3417/README.md#L3-L10) · [Project record](../projects/Quantum-Erasure-Flag-Compression.json)

**Terminology** · erasure locations

**References and methods used** · [How many qubits of error information must survive until the syndrome arrives?](../answers/storage-m-r.md#quantum-delayed-syndrome-decoder) · [Can a quantum flag reduce the cost of exact erasure correction at the Singleton boundary?](../answers/storage-m-r.md#quantum-singleton-metadata-cost)

**Referenced by** · [How many qubits of error information must survive until the syndrome arrives?](../answers/storage-m-r.md#quantum-delayed-syndrome-decoder) · [Can a quantum flag reduce the cost of exact erasure correction at the Singleton boundary?](../answers/storage-m-r.md#quantum-singleton-metadata-cost)

## Quantum-Error-Count-Readout

**When do noisy linear counts of phase errors rescue a completely dephased register?**

Reliable transmission of dimension d is possible exactly when d(σ/√n)ᵐ tends to zero. Counts on separate banks and syndrome checks suffice.

**Conditions and limits.** The n phase flips are independent and fair. The m chosen monitors are fixed in number with coefficients bounded by one and independent Gaussian noise of standard deviation σ ≥ 1. Recovery is deterministic.

[Original source](https://github.com/GoGoKo699/Quantum-Error-Count-Readout/blob/d415f69ce66eed6d0b1c37d96ee971211544fd14/README.md#L3-L28) · [Project record](../projects/Quantum-Error-Count-Readout.json)

**Terminology** · dephasing channel · Gaussian monitor noise · X syndrome checks

## Quantum-Flag-Memory-Capacity

**How much quantum flag memory should a receiver retain until the syndrome arrives?**

A two-outcome measurement followed by residual compression and syndrome-dependent correction attains the capacity curve at every memory budget.

**Conditions and limits.** Phase errors are independent with nonorthogonal pure flags, calibrated operations and unlimited classical storage.

[Original source](https://github.com/GoGoKo699/Quantum-Flag-Memory-Capacity/blob/0b88319a623bb2f9d6a63e81c23c926480d1dae6/README.md#L3-L5) · [Project record](../projects/Quantum-Flag-Memory-Capacity.json)

**Terminology** · early classical record · noisy residual qubit · trine states

**Related questions**

- [Should a quantum error flag be measured immediately or stored until the syndrome arrives?](../routes/early-flag-readout.md)
- [Can a receiver improve recovery by keeping both a classical record and a quantum flag until a syndrome arrives?](../methods/residual-flag-instrument.md)
- [Can an early classical record improve recovery when one noisy flag qubit survives until the syndrome arrives?](../comparisons/noisy-residual-flag.md)

**References and methods used** · [Can a quantum flag reduce the cost of exact erasure correction at the Singleton boundary?](../answers/storage-m-r.md#quantum-singleton-metadata-cost) · [Does measuring quantum error flags before the syndrome destroy transmission capacity?](../answers/communication-m-r.md#quantum-trine-flag-capacity)

**Referenced by** · [Can a quantum flag reduce the cost of exact erasure correction at the Singleton boundary?](../answers/storage-m-r.md#quantum-singleton-metadata-cost) · [Does measuring quantum error flags before the syndrome destroy transmission capacity?](../answers/communication-m-r.md#quantum-trine-flag-capacity)

## Quantum-Local-Syndrome-Compression

**How many measurements and data touches recover a toric-code syndrome when check weights are capped and reports can flip?**

One fixed schedule attains both optimal orders. A constant cap requires order L² log L binary reports at fixed confidence on an L by L torus.

**Conditions and limits.** The readout uses local stabilizer products and independent terminal flips at a known fixed probability strictly between zero and one half.

[Original source](https://github.com/GoGoKo699/Quantum-Local-Syndrome-Compression/blob/3c4aff9d0e8e8b6ecb18e96930f88cd5e896a3f3/README.md#L3-L33) · [Project record](../projects/Quantum-Local-Syndrome-Compression.json)

**Terminology** · check weight · report flips · toric code

## Quantum-Logical-Y-Readout

**How far must a single two-qubit gate reach to improve final logical Y readout?**

One Bell gate spanning two grid edges achieves distance two. A disjoint nearest-neighbor layer still leaves a one-location ambiguity.

**Conditions and limits.** An odd rotated surface-code patch starts ideally encoded and one gate fault may affect both outputs.

[Original source](https://github.com/GoGoKo699/Quantum-Logical-Y-Readout/blob/3d4bce789b6fd3399db7d05d3ddb7db6dcef2005/README.md#L3-L5) · [Project record](../projects/Quantum-Logical-Y-Readout.json)

**Terminology** · surface code

**Open at this revision.** [What is the minimum one-layer two-qubit gate count for logical Y readout at terminal bit distance r when the decoder need not use disjoint logical parity reports?](https://github.com/GoGoKo699/Quantum-Logical-Y-Readout/blob/3d4bce789b6fd3399db7d05d3ddb7db6dcef2005/README.md#L12-L19)

**References and methods used** · [How does ancilla placement affect the depth of a coherent parity measurement?](../answers/control-m-r.md#quantum-parity-ancilla-tradeoff) · [What depth rescues a toric logical sign from one noisy readout?](../answers/storage-s-z.md#toric-logical-readout)

**Referenced by** · [How does ancilla placement affect the depth of a coherent parity measurement?](../answers/control-m-r.md#quantum-parity-ancilla-tradeoff) · [What depth rescues a toric logical sign from one noisy readout?](../answers/storage-s-z.md#toric-logical-readout)

## Quantum-Loss-Time-Flags

**How much redundancy exactly corrects a random prefix of phase flips with a finite clock flag?**

Exact recovery needs log₂(N/gcd(N,d)) check qubits. With s checks in the regime 2ˢd ≤ N the optimal entanglement fidelity is 2ˢd/N.

**Conditions and limits.** N equally likely stop times with N a power of two and d consecutive Fourier modes in a pure timing flag. The intermediate non-dyadic fidelity range remains open.

[Original source](https://github.com/GoGoKo699/Quantum-Loss-Time-Flags/blob/6deeac7481049ba15ddccb8e09d5810721f485e4/README.md#L3-L23) · [Project record](../projects/Quantum-Loss-Time-Flags.json)

**Terminology** · Fourier syndrome decoding · quantum clock · redundancy qubits

**Open at this revision.** [What fidelity is attainable in the intermediate non-dyadic range for a finite clock flag?](https://github.com/GoGoKo699/Quantum-Loss-Time-Flags/blob/6deeac7481049ba15ddccb8e09d5810721f485e4/README.md#L21-L23)

## Quantum-Magic-Burst-Routing

**Can rerouting magic-state factory inputs suppress whole-source failures?**

A suitable assignment accepts only zero or five source failures and suppresses conditional output infidelity to fifth order.

**Conditions and limits.** Each of five independent sources contributes three T states to a 15-to-1 factory and flips its entire bundle together.

[Original source](https://github.com/GoGoKo699/Quantum-Magic-Burst-Routing/blob/74181396ec2353d4f9ae7b43244c4253ce1e0eb1/README.md#L3-L9) · [Project record](../projects/Quantum-Magic-Burst-Routing.json)

**Terminology** · magic state distillation

**References and methods used** · [Can correlated phase errors permit exact T-state distillation?](../answers/storage-m-r.md#quantum-common-mode-magic-distillation)

**Referenced by** · [Can correlated phase errors permit exact T-state distillation?](../answers/storage-m-r.md#quantum-common-mode-magic-distillation)

## Quantum-Majority-Recovery

**Can entangled faults make quantum majority recovery harder in higher dimensions?**

No. Optimal worst-case fidelity matches the qubit benchmark in every dimension. Identical pure orthogonal faults already attain the worst case.

**Conditions and limits.** A strict majority contains exact copies of one pure state. All faulty registers are supported on its orthogonal complement.

[Original source](https://github.com/GoGoKo699/Quantum-Majority-Recovery/blob/412690a286713e8682f8febf71865c9300fef0c2/README.md#L3-L7) · [Project record](../projects/Quantum-Majority-Recovery.json)

**Terminology** · orthogonal faults

## Quantum-Measurement-Retention

**What is the cost of reporting a direction while returning a sample of identical qubits?**

A spectral optimization gives the tradeoff. With two copies and two memory levels the unconstrained recovery fidelity is about 81.62%. Optimal direction estimation forces 60% even with unlimited quantum storage.

**Conditions and limits.** Uniform pure inputs, whole-block overlap, unlimited classical records, no preshared entanglement and a possible laboratory frame.

[Original source](https://github.com/GoGoKo699/Quantum-Measurement-Retention/blob/a7f4be49111cf1f7e42b9588317a2ba7628aeb57/README.md#L3-L30) · [Project record](../projects/Quantum-Measurement-Retention.json)

**Terminology** · ordered spin filter · whole-block return

**Related questions**

- [How much does keeping the option to return a quantum reference cost?](../comparisons/reference-comparison-after-storage.md)

**References and methods used** · [How many physical spins preserve an unknown pure direction and its full sample?](../answers/storage-s-z.md#spin-carrier-compression) · [How many quantum levels must survive a delay to certify a later qubit differs from a reference?](../answers/storage-s-z.md#universal-comparison-memory)

**Referenced by** · [How many physical spins preserve an unknown pure direction and its full sample?](../answers/storage-s-z.md#spin-carrier-compression) · [How many quantum levels must survive a delay to certify a later qubit differs from a reference?](../answers/storage-s-z.md#universal-comparison-memory)

## Quantum-Memory-Calibration

**Can a larger register compensate for uncertain coupling to one common dephasing field?**

At fixed positive rate and error, the optimal lifetime scales as inverse squared coupling uncertainty and stays bounded as the register grows.

**Conditions and limits.** Couplings vary independently in a shared interval. All stored quantum systems are noisy and the register is passive during storage.

[Original source](https://github.com/GoGoKo699/Quantum-Memory-Calibration/blob/5ac96ffd0d7a3d5ac96195d9b74f53f022b1a468/README.md#L17-L34) · [Project record](../projects/Quantum-Memory-Calibration.json)

**Terminology** · inhomogeneous broadening

**References and methods used** · [How much information survives a single interval of collective dephasing?](../answers/storage-m-r.md#quantum-spectral-memory)

**Referenced by** · [How long can collective noise preserve quantum information without an exact noiseless subsystem?](../answers/storage-g-l.md#inhomogeneous-collective-memory) · [How much information survives a single interval of collective dephasing?](../answers/storage-m-r.md#quantum-spectral-memory)

## Quantum-Memory-Record-Capacity

**How useful are measurement records delivered only at the end of quantum storage?**

One final bit per logical qubit restores the single-round rate through many losses. Without a final message or advance warning, long-storage capacity halves.

**Conditions and limits.** Loss locations are known immediately and recovering the full rate also requires enough intermediate measurements.

[Original source](https://github.com/GoGoKo699/Quantum-Memory-Record-Capacity/blob/b324e6da1cb1197d104349e6067efadd7809a614/README.md#L3-L5) · [Project record](../projects/Quantum-Memory-Record-Capacity.json)

**Terminology** · loss of memory sites

**Related questions**

- [How many bits of advance warning about losses can improve a quantum memory?](../routes/forecasting-erasure.md)

**References and methods used** · [How much of an erasure history must be remembered to protect one qubit during replay?](../answers/storage-m-r.md#predictive-erasure-memory)

**Referenced by** · [How much of an erasure history must be remembered to protect one qubit during replay?](../answers/storage-m-r.md#predictive-erasure-memory)

## Quantum-Memory-Reset-Polarization

**How much quantum information can resets with a new unknown direction each tick sustain?**

For batches of b ≥ 2 reset spins with polarization η, the effective supply is of order bη² min(1,bη²). After the initial purity fades, sustainable width scales as this supply divided by the depolarization probability p. One spin supplies no guaranteed purity.

**Conditions and limits.** The width W given by effective supply divided by p must be large. The guarantee extends to exp(Ω(W))/p ticks with independent noise, ideal global control and space for a bank of order b/p spins. Each batch shares one unknown direction.

[Original source](https://github.com/GoGoKo699/Quantum-Memory-Reset-Polarization/blob/226bdfda43028df2e99f3ba45023968a44793579/README.md#L3-L19) · [Project record](../projects/Quantum-Memory-Reset-Polarization.json)

**Terminology** · total-spin purity concentration

**References and methods used** · [Can a quantum memory defer nonlinear correction until the final readout?](../answers/storage-m-r.md#measurement-free-memory-cost)

**Referenced by** · [Can a quantum memory defer nonlinear correction until the final readout?](../answers/storage-m-r.md#measurement-free-memory-cost)

## Quantum-Phase-Gate-Erasure

**Can a quantum program retain an unknown phase gate after probe losses?**

Coherently combining intact probe blocks allows a heralded exact gate on the entire delayed data batch, including entangled inputs.

**Conditions and limits.** Erased probes are flagged. The default loss pattern is independent of the preparation’s shared random labels.

[Original source](https://github.com/GoGoKo699/Quantum-Phase-Gate-Erasure/blob/c909aea3868f0cc48c4c42e07502532be3d7ba21/README.md#L3-L9) · [Project record](../projects/Quantum-Phase-Gate-Erasure.json)

**Terminology** · gate retrieval · Gaussian success curve · phase gate retrieval · qutrit crossover · square-root batches

**Open at this revision.** [With five addresses and three parallel calls, does a protected qubit suffice for exact classical identification of one marked address after one flagged port loss?](https://github.com/GoGoKo699/Quantum-Phase-Gate-Erasure/blob/c909aea3868f0cc48c4c42e07502532be3d7ba21/README.md#L117-L117)

**References and methods used** · [Can a stored diagonal qutrit gate serve any pair of levels chosen after N calls?](../answers/storage-g-l.md#late-choice-phase-gates) · [How often can one stored qubit and a classical record apply an unknown phase gate exactly to later data?](../answers/storage-m-r.md#one-qubit-phase-program) · [How many simultaneous phase queries identify four marked items among thirty?](../answers/algorithms-m-r.md#quantum-parallel-marked-set)

**Referenced by** · [Can a stored diagonal qutrit gate serve any pair of levels chosen after N calls?](../answers/storage-g-l.md#late-choice-phase-gates) · [How often can one stored qubit and a classical record apply an unknown phase gate exactly to later data?](../answers/storage-m-r.md#one-qubit-phase-program) · [How many simultaneous phase queries identify four marked items among thirty?](../answers/algorithms-m-r.md#quantum-parallel-marked-set)

## Quantum-Rotor-Memory

**How many quantum levels reproduce all adaptive visits to a controlled rotor?**

Rational angles require bounded dimension. Badly approximable irrational angles need linear dimension in visit count. At N^(−3/2) turns the N-visit cost is of order √N.

**Conditions and limits.** Known rotation, zero initial momentum, fixed small simulation error and no other coherent storage. Classical records are free.

[Original source](https://github.com/GoGoKo699/Quantum-Rotor-Memory/blob/b24ca9e29e76a9255f1d71a4b47ede65c3a3de73/README.md#L3-L19) · [Project record](../projects/Quantum-Rotor-Memory.json)

**Terminology** · angle packet truncation

**References and methods used** · [Can measuring the clock before any data arrive minimize the cost of exact phase programming?](../answers/control-m-r.md#quantum-phase-programming-cost)

**Referenced by** · [Can measuring the clock before any data arrive minimize the cost of exact phase programming?](../answers/control-m-r.md#quantum-phase-programming-cost)

## Quantum-Singleton-Metadata-Cost

**Can a quantum flag reduce the cost of exact erasure correction at the Singleton boundary?**

Exact recovery requires flag dimension equal to the number of possible location patterns. A smaller quantum flag cannot replace the full classical record.

**Conditions and limits.** An exact Singleton-saturating code suffers uniform unmarked replacements by maximally mixed states. Only the location set is available to the monitor.

[Original source](https://github.com/GoGoKo699/Quantum-Singleton-Metadata-Cost/blob/28378844fc8a9f0610f38a08dcc8c625bcb36cc2/README.md#L3-L30) · [Project record](../projects/Quantum-Singleton-Metadata-Cost.json)

**Terminology** · decagon flags · erasure locations · five-qubit code

**Open at this revision.** [At Bloch shrinkage 36/(5(1+3√5)), can redesigned messages and an early instrument with classical memory and a noisy residual qubit beat fidelity 41/80 for uniform pair replacement?](https://github.com/GoGoKo699/Quantum-Singleton-Metadata-Cost/blob/28378844fc8a9f0610f38a08dcc8c625bcb36cc2/README.md#L35-L56)

**Related questions**

- [Should a quantum error flag be measured immediately or stored until the syndrome arrives?](../routes/early-flag-readout.md)
- [Can a receiver improve recovery by keeping both a classical record and a quantum flag until a syndrome arrives?](../methods/residual-flag-instrument.md)
- [Can an early classical record improve recovery when one noisy flag qubit survives until the syndrome arrives?](../comparisons/noisy-residual-flag.md)

**References and methods used** · [How many qubits of error information must survive until the syndrome arrives?](../answers/storage-m-r.md#quantum-delayed-syndrome-decoder) · [Can a quantum flag compress replacement locations for exact recovery?](../answers/storage-m-r.md#quantum-erasure-flag-compression) · [How much quantum flag memory should a receiver retain until the syndrome arrives?](../answers/storage-m-r.md#quantum-flag-memory-capacity)

**Referenced by** · [How many qubits of error information must survive until the syndrome arrives?](../answers/storage-m-r.md#quantum-delayed-syndrome-decoder) · [Can a quantum flag compress replacement locations for exact recovery?](../answers/storage-m-r.md#quantum-erasure-flag-compression) · [How much quantum flag memory should a receiver retain until the syndrome arrives?](../answers/storage-m-r.md#quantum-flag-memory-capacity)

## Quantum-Spectral-Memory

**How much information survives a single interval of collective dephasing?**

For one Gaussian noise direction the count of eigenvalues inside one resolution interval controls storage. With several commuting directions, a joint cluster can underestimate recoverable information.

**Conditions and limits.** The comparison concerns a finite quantum register and noise resolution at the chosen storage time.

[Original source](https://github.com/GoGoKo699/Quantum-Spectral-Memory/blob/39401e5fb03361525970b2e4c6ce5a2f863bbcf2/README.md#L3-L9) · [Project record](../projects/Quantum-Spectral-Memory.json)

**Terminology** · inhomogeneous broadening

**References and methods used** · [How long can collective noise preserve quantum information without an exact noiseless subsystem?](../answers/storage-g-l.md#inhomogeneous-collective-memory) · [Can a larger register compensate for uncertain coupling to one common dephasing field?](../answers/storage-m-r.md#quantum-memory-calibration)

**Referenced by** · [How long can collective noise preserve quantum information without an exact noiseless subsystem?](../answers/storage-g-l.md#inhomogeneous-collective-memory) · [Can a larger register compensate for uncertain coupling to one common dephasing field?](../answers/storage-m-r.md#quantum-memory-calibration)

## Quantum-Syndrome-Covering-Radius

**Which syndrome checks suppress a common coherent rotation on a repetition code?**

The covering radius of the check matrix kernel determines the optimal small-angle error exponent. Equal-length syndrome records can give different orders.

**Conditions and limits.** The odd block has fixed length, the rotation magnitude is known and its common sign is equally likely either way. The checks measure even Z parities.

[Original source](https://github.com/GoGoKo699/Quantum-Syndrome-Covering-Radius/blob/9df990f1b8fdd4f656a88d0a989570203637466b/README.md#L3-L12) · [Project record](../projects/Quantum-Syndrome-Covering-Radius.json)

**Terminology** · incomplete syndrome

**References and methods used** · [Can syndrome feedback prevent coherent logical errors from accumulating indefinitely?](../answers/storage-m-r.md#quantum-syndrome-feedback)

**Referenced by** · [Can syndrome feedback prevent coherent logical errors from accumulating indefinitely?](../answers/storage-m-r.md#quantum-syndrome-feedback)

## Quantum-Syndrome-Feedback

**Can syndrome feedback prevent coherent logical errors from accumulating indefinitely?**

Feedback caps optimal long-time infidelity at the order of the squared physical rotation angle. Open-loop sign schedules can reach order-one error. For known angle magnitude u and odd length d, delays of order u^(1−d) still permit the long-time u² error floor.

**Conditions and limits.** An odd repetition code sees a common static rotation. The controller uses full syndromes and boundary Pauli pulses.

[Original source](https://github.com/GoGoKo699/Quantum-Syndrome-Feedback/blob/d399e605cfb2380c806b75f9b0083be1be2138e2/README.md#L3-L15) · [Project record](../projects/Quantum-Syndrome-Feedback.json)

**Terminology** · incomplete syndrome

**Related questions**

- [Can measurement and feedback outperform coherent control?](../routes/measurement-and-feedback.md)

**References and methods used** · [Which syndrome checks suppress a common coherent rotation on a repetition code?](../answers/storage-m-r.md#quantum-syndrome-covering-radius)

**Referenced by** · [Which syndrome checks suppress a common coherent rotation on a repetition code?](../answers/storage-m-r.md#quantum-syndrome-covering-radius)

## Qutrit-Environment-Memory

**Can a qubit of environment memory reverse two uses of the antisymmetric qutrit channel?**

One qubit cannot restore the full nine-dimensional input with positive exact success. A qutrit permits optimal success of three quarters.

**Conditions and limits.** The helper retains memory between two Werner–Holevo environments and sends a measurement outcome to the receiver. Recovery must preserve external entanglement.

[Original source](https://github.com/GoGoKo699/Qutrit-Environment-Memory/blob/933b1de35cfb5e59a04d1d549a5eb2f3bd73e98e/README.md#L3-L11) · [Project record](../projects/Qutrit-Environment-Memory.json)

**Terminology** · environment assisted recovery

**References and methods used** · [Can reversing dephasing require a joint measurement even when the bath records are product states?](../answers/storage-s-z.md#tetrahedral-environment-erasure)

**Referenced by** · [Can reversing dephasing require a joint measurement even when the bath records are product states?](../answers/storage-s-z.md#tetrahedral-environment-erasure)

## Retarded-Waveguide-Memory

**Can propagation delay eliminate quantum storage in a waveguide emitter array?**

Unassisted capacity vanishes at every array size once decay rate times neighbor delay reaches the threshold of approximately 1.657.

**Conditions and limits.** Only the atoms are loaded and read after a long hold. The equal spacings are integer multiples of half a wavelength.

[Original source](https://github.com/GoGoKo699/Retarded-Waveguide-Memory/blob/3edd94a0e2cf5633d08d4520c5dfdb7ce0557685/README.md#L3-L19) · [Project record](../projects/Retarded-Waveguide-Memory.json)

**Terminology** · photonic bound state

**Related questions**

- [Does a dark state guarantee a reliable quantum memory?](../routes/dark-state-storage.md)
