# Dynamics and many-body physics — M-R

[All questions in this subject](../subjects/dynamics.md) · [All subjects](../README.md)

## Markovian-Resolution-Limit

**Does noncommuting coherent drift change the resolution needed to distinguish Markovian noise?**

The contact count for constant advantage still scales as the squared ratio of the microscopic interaction bound to the intrinsic loss rate.

**Conditions and limits.** The known centered Hamiltonian norm is at most half the microscopic budget. The observation lasts one inverse loss rate and the drift result requires at least one contact.

[Original source](https://github.com/GoGoKo699/Markovian-Resolution-Limit/blob/14c191fa9f4c89e979d10c06d4896288b26e8efa/README.md#L3-L29) · [Project record](../projects/Markovian-Resolution-Limit.json)

**Terminology** · Markovian noise

**References and methods used** · [Can choosing between two noise strengths improve frequency estimation with an unknown error direction?](../answers/sensing-m-r.md#noise-rate-activated-sensing)

**Referenced by** · [Can a finite autonomous environment mimic Markovian dephasing under interventions?](../answers/dynamics-a-f.md#autonomous-markovian-noise) · [Can choosing between two noise strengths improve frequency estimation with an unknown error direction?](../answers/sensing-m-r.md#noise-rate-activated-sensing)

## Mixed-State-Order-Entropy

**How does local preparation time constrain the entropy of states with global fidelity order?**

Independent local apparatus incurs a logarithmic entropy cost in each causal volume. A shared random seed can reduce the cost by reusing randomness across volumes.

**Conditions and limits.** The bounds concern strongly symmetric spin states prepared in limited local time.

[Original source](https://github.com/GoGoKo699/Mixed-State-Order-Entropy/blob/90bb72f1b9b63673b089ce54c6aee4a9dfbe82d0/README.md#L3-L5) · [Project record](../projects/Mixed-State-Order-Entropy.json)

**Terminology** · causal volume · shared randomness

**Open at this revision.** [At fixed imperfect pair fidelity, what is the leading coefficient of the logarithmic shared-seed budget for local preparation of strongly symmetric states?](https://github.com/GoGoKo699/Mixed-State-Order-Entropy/blob/90bb72f1b9b63673b089ce54c6aee4a9dfbe82d0/README.md#L27-L43)

## Monitored-Clifford-Purification

**How long until a monitored register first becomes certifiably pure when records are missing?**

With full records the time scale is 2ⁿ. Fixed independent loss strictly between zero and one raises the mean wait to 2^(n²/2 + O(n)). A later missed outcome can destroy purity.

**Conditions and limits.** The register starts maximally mixed. Independent uniform nonidentity Pauli measurements have known axes and flagged missing outcomes. There is no local circuit assumption.

[Original source](https://github.com/GoGoKo699/Monitored-Clifford-Purification/blob/9adb53cf87c7c1361eca3cdd2b27b512c9075367/README.md#L3-L16) · [Project record](../projects/Monitored-Clifford-Purification.json)

**Terminology** · first passage time · measurement record loss · Pauli monitoring

## Noise-Assisted-Fermionic-Reset

**How sparse can phase noise be while retaining fast reset through one boundary port?**

Randomly placing order √N log N dephasing contacts once suffices with high probability for reset time of order N log(N/ε), uniformly in the port filling.

**Conditions and limits.** A clean chain has unit nearest-neighbor coupling and a fixed positive total dephasing strength. A logarithmic gap remains in the site count.

[Original source](https://github.com/GoGoKo699/Noise-Assisted-Fermionic-Reset/blob/8ebb8a5afc36c757ee1f657cd692bce001acf378/README.md#L3-L26) · [Project record](../projects/Noise-Assisted-Fermionic-Reset.json)

**Terminology** · absorbing boundary · long range transport · lossy end · power law

**Open at this revision.** [What is the minimum number of dephased sites that retains optimal reset time on a clean path?](https://github.com/GoGoKo699/Noise-Assisted-Fermionic-Reset/blob/8ebb8a5afc36c757ee1f657cd692bce001acf378/README.md#L26-L26)

**Related questions**

- [How can the slowest mode of a classical network predict quantum reset time?](../methods/absorbing-interval-spectrum.md)

**References and methods used** · [Can one network predict dissipation when many reservoirs drive interacting spins?](../answers/dynamics-a-f.md#dephased-spin-transport) · [Can interactions reduce the loss needed to reset an unknown fermionic register?](../answers/thermodynamics-a-f.md#fermionic-reset-complexity)

**Referenced by** · [Can one network predict dissipation when many reservoirs drive interacting spins?](../answers/dynamics-a-f.md#dephased-spin-transport) · [How fast can a single lossy endpoint reset an entire spin chain?](../answers/dynamics-m-r.md#quantum-single-sink-reset)

## Nonlinear-Diffusion-Entanglement

**Can diffusion approach an entanglement-breaking channel without ever reaching one?**

Quadratic stochastic motion allows exponentially close approach without exact entanglement loss. Independent position diffusion restores a finite threshold.

**Conditions and limits.** The model has one noncompact canonical degree of freedom and random-unitary dynamics.

[Original source](https://github.com/GoGoKo699/Nonlinear-Diffusion-Entanglement/blob/1c8959d56294ec4ecaefaa9a8ce33f2a10d7f4f4/README.md#L3-L11) · [Project record](../projects/Nonlinear-Diffusion-Entanglement.json)

**Terminology** · spin diffusion

**References and methods used** · [When does rotational diffusion make a large spin effectively classical?](../answers/dynamics-s-z.md#spin-diffusion-classicalization)

**Referenced by** · [When does rotational diffusion make a large spin effectively classical?](../answers/dynamics-s-z.md#spin-diffusion-classicalization)

## Pure-Dephasing-Bound-Entanglement

**Can pure dephasing produce bound entanglement from unentangled qubits?**

Yes. A correlated Markovian reservoir creates entanglement while preserving positive partial transpose across the same partition, including a certified 2,048-qubit example.

**Conditions and limits.** The dynamics have zero system Hamiltonian and a reservoir encoding a Gaussian covariance.

[Original source](https://github.com/GoGoKo699/Pure-Dephasing-Bound-Entanglement/blob/3edd9eb167aa4de5a5a5cf4d0c6e21a6bfd879f5/README.md#L3-L5) · [Project record](../projects/Pure-Dephasing-Bound-Entanglement.json)

**Terminology** · correlated reservoir · PPT

## QAOA-Disorder-Relaxation

**Do equivalent QAOA control algebras imply similar random-circuit mixing times?**

Independent uniform angles reproduce the group’s first moment in one round. Standard shared angles can remain far from that moment for every subquartic layer count.

**Conditions and limits.** The example uses a star with independent uniform edge weights between one and two and compares layer counts under different angle budgets.

[Original source](https://github.com/GoGoKo699/QAOA-Disorder-Relaxation/blob/10ef1c77484cd30cbbcbf0ce4e3b59a77707f086/README.md#L3-L14) · [Project record](../projects/QAOA-Disorder-Relaxation.json)

**Terminology** · first moment mixing · random Ising weights

**Open at this revision.** [What is the optimal global first-moment mixing upper bound for random standard QAOA layers on the weighted star?](https://github.com/GoGoKo699/QAOA-Disorder-Relaxation/blob/10ef1c77484cd30cbbcbf0ce4e3b59a77707f086/README.md#L35-L35)

## Quantum-Collision-Memory-Readout

**Can two uncalibrated collisions identify an inaccessible qubit’s channel?**

An intermediate Pauli measurement sometimes prepares a known bath input. A randomized probe reset and second readout eliminate both unknown exchange strengths from the estimator.

**Conditions and limits.** The bath qubit starts maximally mixed in each block. Trusted probe preparations and Pauli measurements are available.

[Original source](https://github.com/GoGoKo699/Quantum-Collision-Memory-Readout/blob/960dc14e9963d6eda8665358ebe3648c584e96a6/README.md#L3-L5) · [Project record](../projects/Quantum-Collision-Memory-Readout.json)

**Terminology** · bath qubit · repeated collisions

**References and methods used** · [Can repeated sensing reach shot-noise precision without resetting a finite environment?](../answers/sensing-m-r.md#quantum-sensing-without-bath-resets)

**Referenced by** · [Can repeated sensing reach shot-noise precision without resetting a finite environment?](../answers/sensing-m-r.md#quantum-sensing-without-bath-resets)

## Quantum-Counting-Time-Arrow

**How many adjacent count windows can a three-level quantum source need to reveal the direction of time?**

Six can be necessary and always suffice if the record is irreversible. Some records need only two windows yet require more trials when detection is inefficient.

**Conditions and limits.** The detector pools observed jumps in stationarity. The criterion compares full joint count laws over all choices of positive widths.

[Original source](https://github.com/GoGoKo699/Quantum-Counting-Time-Arrow/blob/9da8ce8c2af803ddbd76966e4b6819b00783f872/README.md#L3-L37) · [Project record](../projects/Quantum-Counting-Time-Arrow.json)

**Terminology** · arrow of time · continuous observation · point process irreversibility · stationary jump counts · time reversal in click records · uninterrupted run

**References and methods used** · [Can a sampled quantum channel conceal a steady heat current?](../answers/thermodynamics-m-r.md#quantum-heat-current-reconstruction)

**Referenced by** · [Can a sampled quantum channel conceal a steady heat current?](../answers/thermodynamics-m-r.md#quantum-heat-current-reconstruction)

## Quantum-Current-Speed-Limit

**How rapidly can a packed chain transport particles through a single bond?**

The sharp sustained current is 2J/π. A mirror transfers q particles in time πq/(2J). Finishing a fixed fraction earlier makes the optimal success probability exponentially small in q².

**Conditions and limits.** The open chain begins full on the left and empty on the right. A nearest-neighbor particle and vacancy can exchange with amplitude at most J. The bound concerns the net transferred count.

[Original source](https://github.com/GoGoKo699/Quantum-Current-Speed-Limit/blob/e4f22dba756a32bbdc936405973a1a19e13d627d/README.md#L3-L47) · [Project record](../projects/Quantum-Current-Speed-Limit.json)

**Terminology** · many body transport · particle current · quantum speed limit

## Quantum-First-Detection-Cadence

**Can changing the detection cadence speed up finding a quantum walker?**

Waiting to resolve split energies reduces the deadline from inverse squared anisotropy to inverse anisotropy.

**Conditions and limits.** Four ideal site detectors occupy one plaquette on a fixed even square torus at fixed confidence and weak anisotropy.

[Original source](https://github.com/GoGoKo699/Quantum-First-Detection-Cadence/blob/eb6571c7d9d23aceec3bbcd0931f648e38697a76/README.md#L3-L5) · [Project record](../projects/Quantum-First-Detection-Cadence.json)

**Terminology** · return times

**References and methods used** · [Can changing only the order of probe intervals alter quantum return times?](../answers/dynamics-m-r.md#quantum-recurrence-clock-correlations)

**Referenced by** · [Can changing only the order of probe intervals alter quantum return times?](../answers/dynamics-m-r.md#quantum-recurrence-clock-correlations)

## Quantum-Fluorescence-Markov-Cost

**How much classical memory can one photon count distribution certify?**

If exact timestamps require M states, counts over a single fixed duration require at least the smaller of M and nine. This is exact through nine states.

**Conditions and limits.** The entire stationary count distribution of a resonantly driven two-level emitter is given. A single no-click probability does not suffice.

[Original source](https://github.com/GoGoKo699/Quantum-Fluorescence-Markov-Cost/blob/3419a686a5a69dda97457491177547999618e343/README.md#L3-L23) · [Project record](../projects/Quantum-Fluorescence-Markov-Cost.json)

**Terminology** · binned waiting times · elapsed gaps

**References and methods used** · [Can two ways of recording the same qubit clicks require different amounts of classical memory?](../answers/dynamics-m-r.md#quantum-waiting-time-aliasing)

**Referenced by** · [Can a time-symmetric quantum click record force a classical model to dissipate entropy?](../answers/thermodynamics-a-f.md#classical-cost-of-quantum-clicks) · [Can two ways of recording the same qubit clicks require different amounts of classical memory?](../answers/dynamics-m-r.md#quantum-waiting-time-aliasing)

## Quantum-Group-Memory-Laws

**Does a deformed spin symmetry allow quantum capacity to grow with chain length under physical erasure?**

Capacity stays bounded independently of length even though the symmetry changes the spatial profile of local spin memory.

**Conditions and limits.** The open spin-half chain undergoes full symmetry projection at fixed finite real deformation, then independent erasures at a fixed positive rate.

[Original source](https://github.com/GoGoKo699/Quantum-Group-Memory-Laws/blob/0d585db681ebc66fe0f2c7acb75f0c636869beef/README.md#L3-L11) · [Project record](../projects/Quantum-Group-Memory-Laws.json)

**Terminology** · unknown group action

**References and methods used** · [How much quantum information survives loss of particle identities?](../answers/communication-m-r.md#quantum-permutation-noise-limits)

**Referenced by** · [How much quantum information survives loss of particle identities?](../answers/communication-m-r.md#quantum-permutation-noise-limits)

## Quantum-Markov-Rank-Limits

**Does full rank on every finite region protect Markov length against weak local noise?**

A depth-two circuit can induce algebraic conditional mutual information and infinite Markov length despite full rank before and after noise.

**Conditions and limits.** The example starts from a gapped one-dimensional fermionic ground state. Gaussian states with a uniform occupation margin have stronger protection.

[Original source](https://github.com/GoGoKo699/Quantum-Markov-Rank-Limits/blob/aa805a4b650c8854de2bfe2ba2ea4cbb9634c96d/README.md#L3-L3) · [Project record](../projects/Quantum-Markov-Rank-Limits.json)

**Terminology** · conditional mutual information

## Quantum-Markov-Stability

**When does a shallow local quantum circuit preserve short-range conditional dependence in thermal states?**

Uniformly faithful bounded-depth layers preserve finite Markov length, even with an optional final layer of arbitrary one-site channels.

**Conditions and limits.** The thermal input has fixed finite inverse temperature and bounded commuting nearest-neighbor and on-site interactions in one dimension.

[Original source](https://github.com/GoGoKo699/Quantum-Markov-Stability/blob/b107de4d9302e2fcd46eb64e5464aae45939ccc4/README.md#L3-L9) · [Project record](../projects/Quantum-Markov-Stability.json)

**Terminology** · Gibbs state

## Quantum-Mpemba-Readout

**Can one noisy memory qubit still reveal a reversal in thermalization order?**

Yes. With unreported replacement probability 0.004/n per gap, a one-qubit receiver saving a single bit halfway through the stream retains both strict orderings. At sufficiently large fixed replacement coefficient no such qubit receiver retains a nonvanishing reversal.

**Conditions and limits.** The two preparations are tested separately against equilibrium with fixed bath polarization 0.999. Each gap independently replaces the memory with a maximally mixed qubit with probability c/n. The microscopic rate stays fixed.

[Original source](https://github.com/GoGoKo699/Quantum-Mpemba-Readout/blob/5d9f40f4db017495445760045f6a087331599f94/README.md#L3-L49) · [Project record](../projects/Quantum-Mpemba-Readout.json)

**Terminology** · memory replacement noise · midpoint decision · one-qubit memory · quantum Mpemba effect · qubit restart · streaming detection · thermalization reversal

**Open at this revision.** [What is the exact replacement coefficient at which a one-qubit receiver loses the nonvanishing reversal?](https://github.com/GoGoKo699/Quantum-Mpemba-Readout/blob/5d9f40f4db017495445760045f6a087331599f94/science/replacement-limit.md#L3-L9)

**Related questions**

- [How does one retained qubit help with purification and binary readout?](../comparisons/one-qubit-purification-noise.md)

**References and methods used** · [How much streaming memory matches collective purification accuracy?](../answers/control-m-r.md#quantum-purification-memory)

**Referenced by** · [How much streaming memory matches collective purification accuracy?](../answers/control-m-r.md#quantum-purification-memory)

## Quantum-Observer-Redundancy

**Can independent observers track a fluctuating qubit with only one bit of receiver memory?**

A one-bit displaced-counting receiver attains the leading quantum limit. Even adaptive homodyne detection pays a logarithmic error penalty.

**Conditions and limits.** Each observer receives a fixed fraction of the field and predicts a terminal Z measurement without source feedback. The comparison with homodyne detection takes both the signal parameter q and the received fraction to zero.

[Original source](https://github.com/GoGoKo699/Quantum-Observer-Redundancy/blob/fc07a243a46c8423dd15e568efe9c10d3c89e36c/README.md#L3-L22) · [Project record](../projects/Quantum-Observer-Redundancy.json)

**Terminology** · group error · homodyne detection · unanimous tracking

## Quantum-Pump-State-Crossover

**Do accurate pair counts justify replacing a bright quantum pump with a classical amplitude?**

Counts and thermal marginals can become accurate while the signal-idler state approaches unit trace distance from every pure state.

**Conditions and limits.** This occurs in resonant down-conversion along specified diverging-crossover sequences despite vanishing fractional pump depletion.

[Original source](https://github.com/GoGoKo699/Quantum-Pump-State-Crossover/blob/44dd75079452ba28a9e1a78ab5b518f2a13604ff/README.md#L3-L11) · [Project record](../projects/Quantum-Pump-State-Crossover.json)

**Terminology** · photon pairs

## Quantum-Records-Coherence

**How much interference survives many imperfect environmental records?**

Maximum unconditioned visibility falls as the inverse square root of fragment count at fixed positive total-correlation budget.

**Conditions and limits.** Each fragment must identify either alternative with fixed error below one half and each conditional record state obeys the correlation bound.

[Original source](https://github.com/GoGoKo699/Quantum-Records-Coherence/blob/7d87b05b305467b18d0030b1c8f8e7ee8bc1ed3e/README.md#L3-L14) · [Project record](../projects/Quantum-Records-Coherence.json)

**Terminology** · fringe visibility

## Quantum-Recurrence-Clock-Correlations

**Can changing only the order of probe intervals alter quantum return times?**

Independent jitter gives mean first return in three probes. Alternating the same intervals preserves a dark mode and gives two.

**Conditions and limits.** The example uses a three-site ring with two equally likely intervals.

[Original source](https://github.com/GoGoKo699/Quantum-Recurrence-Clock-Correlations/blob/a57411f7b8843a0de096ce9268237bb706c6ba3e/README.md#L3-L10) · [Project record](../projects/Quantum-Recurrence-Clock-Correlations.json)

**Terminology** · return times

**References and methods used** · [Can changing the detection cadence speed up finding a quantum walker?](../answers/dynamics-m-r.md#quantum-first-detection-cadence)

**Referenced by** · [Can changing the detection cadence speed up finding a quantum walker?](../answers/dynamics-m-r.md#quantum-first-detection-cadence)

## Quantum-Single-Sink-Reset

**How fast can a single lossy endpoint reset an entire spin chain?**

Switched nearest-neighbor exchange attains the optimal time of order chain length times its logarithm. The leading reset rate doubles just above the critical coupling.

**Conditions and limits.** The one-particle norm threshold is one quarter of the endpoint loss rate. Both rates and the allowed half-diamond error stay fixed.

[Original source](https://github.com/GoGoKo699/Quantum-Single-Sink-Reset/blob/623677b5a4f143730bb3ebcb2de024bc4ad25765/README.md#L3-L17) · [Project record](../projects/Quantum-Single-Sink-Reset.json)

**Terminology** · vacuum reset

**Open at this revision.** [What are the exact order-N time offsets for fixed-error reset through one lossy endpoint when the coupling cap is at or below one quarter of the loss rate?](https://github.com/GoGoKo699/Quantum-Single-Sink-Reset/blob/623677b5a4f143730bb3ebcb2de024bc4ad25765/README.md#L11-L27)

**References and methods used** · [How sparse can phase noise be while retaining fast reset through one boundary port?](../answers/dynamics-m-r.md#noise-assisted-fermionic-reset) · [How quickly can a few equal absorbers cool a chain with uniform nearest-neighbor couplings?](../answers/dynamics-s-z.md#sparse-fermion-cooling)

**Referenced by** · [How quickly can a few equal absorbers cool a chain with uniform nearest-neighbor couplings?](../answers/dynamics-s-z.md#sparse-fermion-cooling)

## Quantum-Transfer-Staircase

**How fast can an excitation cross a chain under an instantaneous cap on its interior population?**

For n links, fixed cap p and fixed target probability q, the least time is ⌈q/p⌉ n/2 + O(n^(1/3)). Lowering p from 0.5 to 0.49 raises the cost of perfect transfer from two traversals to three.

**Conditions and limits.** The coherent single-excitation dynamics allow time-dependent nearest-neighbor couplings of magnitude at most one. The cap applies to the entire interior at every instant.

[Original source](https://github.com/GoGoKo699/Quantum-Transfer-Staircase/blob/188833beb16bca0ad65405f24941364005269646/README.md#L3-L26) · [Project record](../projects/Quantum-Transfer-Staircase.json)

**Terminology** · capped directed transfer · coherent transport · interior occupation · state transfer speed

**Open at this revision.** [How wide is the finite-size transition when the cap varies with the chain length?](https://github.com/GoGoKo699/Quantum-Transfer-Staircase/blob/188833beb16bca0ad65405f24941364005269646/README.md#L13-L15)

**Related questions**

- [What does a bound on the population in transit do to state transfer?](../comparisons/capped-directed-transfer.md)

**References and methods used** · [How do unequal local decay limits affect the arrival time of a quantum state on a passive directed chain?](../answers/dynamics-a-f.md#directed-quantum-transfer-front)

**Referenced by** · [How do unequal local decay limits affect the arrival time of a quantum state on a passive directed chain?](../answers/dynamics-a-f.md#directed-quantum-transfer-front)

## Quantum-Transport-Precision

**How quietly can a finite coherent chain transmit particles?**

The minimum long-time variance-to-mean ratio of transmitted counts falls as the inverse square of the orbital count.

**Conditions and limits.** The noninteracting chain has energy-independent contacts, a full source and an empty drain.

[Original source](https://github.com/GoGoKo699/Quantum-Transport-Precision/blob/df613145abba4986acd6a3e6e8ac7dcedd06a7d7/README.md#L3-L13) · [Project record](../projects/Quantum-Transport-Precision.json)

**Terminology** · shot noise

## Quantum-Waiting-Time-Aliasing

**Can two ways of recording the same qubit clicks require different amounts of classical memory?**

At window width two, rounded waiting times and signs need two classical states, while counts of each sign in fixed windows need twenty.

**Conditions and limits.** Clicks reset the qubit. Click and dephasing rates are both one half and the angular frequency is pi in the chosen units.

[Original source](https://github.com/GoGoKo699/Quantum-Waiting-Time-Aliasing/blob/e26c00b483f778496be1815f2011505a9f0875f8/README.md#L3-L12) · [Project record](../projects/Quantum-Waiting-Time-Aliasing.json)

**Terminology** · binned timestamps · binned waiting times · detector binning · elapsed gaps

**References and methods used** · [How much classical memory can one photon count distribution certify?](../answers/dynamics-m-r.md#quantum-fluorescence-markov-cost)

**Referenced by** · [Can a time-symmetric quantum click record force a classical model to dissipate entropy?](../answers/thermodynamics-a-f.md#classical-cost-of-quantum-clicks) · [How much classical memory can one photon count distribution certify?](../answers/dynamics-m-r.md#quantum-fluorescence-markov-cost)

## Resonant-Dimer-Transport

**Can a locally created bound pair have an unbounded velocity distribution?**

At the rest-binding threshold, same-site coincidence has an algebraic fast tail. Slightly weakening or increasing attraction restores a finite speed cutoff.

**Conditions and limits.** Two distinguishable particles move on a one-dimensional lattice with fractional kinetic energy and onsite attraction. Fast events are rare.

[Original source](https://github.com/GoGoKo699/Resonant-Dimer-Transport/blob/f7467bb5328069f0c978813b90d593102de76c49/README.md#L3-L7) · [Project record](../projects/Resonant-Dimer-Transport.json)

**Terminology** · bound pair
