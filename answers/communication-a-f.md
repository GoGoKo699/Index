# Communication and entanglement — A-F

[All questions in this subject](../subjects/communication.md) · [All subjects](../README.md)

## Adaptive-CHSH-Recycling

**How long can one Bell pair sustain a CHSH excess ε after every history?**

The optimal number of rounds has order 1/ε given public questions and answers, but only log(1/ε) when internal schedules and branches are also disclosed. Full-rank weak tests preserve entanglement on every branch.

**Conditions and limits.** Both sides receive fresh uniform questions. Every run counts and the laboratories may communicate only between rounds.

[Original source](https://github.com/GoGoKo699/Adaptive-CHSH-Recycling/blob/bff9c819edaffdff244092ce5e0c6cb852721c51/README.md#L3-L24) · [Project record](../projects/Adaptive-CHSH-Recycling.json)

**Terminology** · conditional Bell violation · sequential CHSH · weak measurements

## Anonymous-Bell-Distillation

**Can two laboratories distill entanglement after losing the pairing labels?**

With a 25% phase-flip probability and no replacements, large batches yield about 0.374454 ebits per batch.

**Conditions and limits.** Bob's qubits are independently permuted between batches. The yield uses many batches and changes under additional replacement noise.

[Original source](https://github.com/GoGoKo699/Anonymous-Bell-Distillation/blob/fb60ab2ff88f561eb95f4ec44ede81bc4bd73406/README.md#L3-L5) · [Project record](../projects/Anonymous-Bell-Distillation.json)

**Terminology** · address bins · Bell halves · clean qubits · hidden permutation · loss of correspondence · rare exact addresses

**Open at this revision.** [With no encoder and a fixed positive mean number of replacements, what is the optimal limiting two-way distillation yield per anonymous batch?](https://github.com/GoGoKo699/Anonymous-Bell-Distillation/blob/fb60ab2ff88f561eb95f4ec44ede81bc4bd73406/README.md#L25-L35)

**Related questions**

- [What can two laboratories still recover after losing the correspondence between pairs?](../routes/lost-pair-labels.md)
- [Can a noisy hint about every batch outperform occasional exact Bell-pair addresses?](../methods/anonymous-entanglement-bound.md)
- [Can a hint in every batch outperform an occasional exact Bell-pair address?](../comparisons/noisy-bell-addresses.md)
- [When does retaining the slot labels let the yield grow with the batch size?](../comparisons/shuffled-spin-purity.md)

**References and methods used** · [How much entanglement can be recovered when Bell-pair matching records are compressed?](../answers/communication-a-f.md#entanglement-matching-metadata) · [Can partially entangled pairs outperform Bell pairs when the receiver loses position labels?](../answers/communication-m-r.md#partial-shuffle-entanglement) · [How much clean input is needed to preserve entanglement after random permutation and half loss?](../answers/communication-s-z.md#shuffled-qubit-purity-threshold)

**Referenced by** · [How much entanglement can be recovered when Bell-pair matching records are compressed?](../answers/communication-a-f.md#entanglement-matching-metadata) · [Can partially entangled pairs outperform Bell pairs when the receiver loses position labels?](../answers/communication-m-r.md#partial-shuffle-entanglement) · [How much clean input is needed to preserve entanglement after random permutation and half loss?](../answers/communication-s-z.md#shuffled-qubit-purity-threshold)

## Atomtronic-Isolation-Quantum-Limits

**Can collecting reflected atoms improve communication near perfect reverse isolation?**

Collecting the entire reflection permits a two-way quantum rate linear in reverse power for a unit-forward-power family. Discarding it gives at most quadratic scaling at fixed positive forward power.

**Conditions and limits.** The comparison concerns a linear directional matter-wave channel with vacuum auxiliary inputs. The linear bounds differ in their constants.

[Original source](https://github.com/GoGoKo699/Atomtronic-Isolation-Quantum-Limits/blob/a06f3c5f5f8d87b52654b3b692fc72291ecc3362/README.md#L3-L40) · [Project record](../projects/Atomtronic-Isolation-Quantum-Limits.json)

**Terminology** · directional transport · matter waves

## Ballistic-Quantum-Capacity-Delay

**Does a ballistic wavefront immediately carry quantum information?**

Positive unassisted capacity starts later. For nearest-neighbor coupling the delay scales as the cube root of the separation.

**Conditions and limits.** The passive bosonic lattice starts in vacuum outside the sender. Sender and receiver occupy facing half-lines.

[Original source](https://github.com/GoGoKo699/Ballistic-Quantum-Capacity-Delay/blob/43282446e829b4c7cae8e0b2ff16b000548474ab/README.md#L3-L15) · [Project record](../projects/Ballistic-Quantum-Capacity-Delay.json)

**Terminology** · group velocity · wavefront

## Bath-Interference-Bound-Entanglement

**Can an equilibrium bath suppress quantum communication without changing population relaxation?**

A four-level Davies model loses quantum communication before all input-reference entanglement disappears. Interference changes coherence transfer while leaving the population generator fixed.

**Conditions and limits.** The model has distinct energy levels, repeated transition frequencies and quantum detailed balance.

[Original source](https://github.com/GoGoKo699/Bath-Interference-Bound-Entanglement/blob/ca040c878de82dcbc8b9101f2bc30cdaaaca067b/README.md#L3-L5) · [Project record](../projects/Bath-Interference-Bound-Entanglement.json)

**Terminology** · coherence transfer · Davies generator

## Bell-Advantage-Budget

**Can tiny Bell violations accumulate without using up the source?**

The cumulative positive excess of expected scores is bounded by a game-dependent constant times the entanglement of formation consumed. Entanglement left in the devices receives credit.

**Conditions and limits.** Fixed finite game, fresh question pairs, no fresh entanglement and communication only between rounds. The coefficient need not be sharp.

[Original source](https://github.com/GoGoKo699/Bell-Advantage-Budget/blob/0ffbc242d60f1c662d07471e5877c9f7ee45c75a/README.md#L3-L7) · [Project record](../projects/Bell-Advantage-Budget.json)

**Terminology** · sequential Bell games

**Open at this revision.** [How large is the total excess for collective sequential CHSH tests on many dephased pairs?](https://github.com/GoGoKo699/Bell-Advantage-Budget/blob/0ffbc242d60f1c662d07471e5877c9f7ee45c75a/README.md#L17-L21)

**References and methods used** · [Can collective local measurements improve the CHSH score of noisy pairs?](../answers/communication-a-f.md#collective-chsh-limit)

**Referenced by** · [Can collective local measurements improve the CHSH score of noisy pairs?](../answers/communication-a-f.md#collective-chsh-limit)

## Bosonic-Noise-Dimension

**Can feedback between correlated displacements change the leading quantum communication rate?**

Allowing two-way messages and adaptive inputs after each kick improves the rate by at most a constant per oscillator, uniformly in energy and block length.

**Conditions and limits.** The displacements are unobserved, with bounded average second moment. The energy constraint is unconditional and there is no preshared entanglement.

[Original source](https://github.com/GoGoKo699/Bosonic-Noise-Dimension/blob/ae78d3e229a477015380f9aa25ce769358cd0050/README.md#L3-L37) · [Project record](../projects/Bosonic-Noise-Dimension.json)

**Terminology** · bosonic displacement noise

**References and methods used** · [When does a rare pulse beat a bright packet for quantum communication through cyclic phase noise?](../answers/communication-a-f.md#discrete-phase-loss-capacity)

**Referenced by** · [When does a rare pulse beat a bright packet for quantum communication through cyclic phase noise?](../answers/communication-a-f.md#discrete-phase-loss-capacity)

## Bosonic-Phase-Noise-Capacity

**What sets oscillator capacity under arbitrary random phase rotations?**

Unassisted capacity equals the base-two logarithm of the mean photon budget minus the phase histogram entropy up to a universal additive constant.

**Conditions and limits.** For a mean photon budget of at least one, divide the circle into as many equal bins as the budget rounded up. Each use has independent noise.

[Original source](https://github.com/GoGoKo699/Bosonic-Phase-Noise-Capacity/blob/ff677190099a0932f0fa6bd6c1391d22f17dcd99/README.md#L3-L13) · [Project record](../projects/Bosonic-Phase-Noise-Capacity.json)

**Terminology** · capacity shortfall · hard cutoff · number dephasing · phase noise · tapered photon distribution · two oscillators

**Related questions**

- [How does a two-use quantum memory compare with the communication capacity of the same dephasing channel?](../comparisons/two-oscillator-dephasing-models.md)

**References and methods used** · [How does an unobserved phase rotation limit storage in a single oscillator?](../answers/storage-a-f.md#bosonic-phase-memory) · [Does low fidelity to the ideal state rule out entanglement at a fractional Kerr revival?](../answers/communication-g-l.md#kerr-revival-entanglement)

**Referenced by** · [How does an unobserved phase rotation limit storage in a single oscillator?](../answers/storage-a-f.md#bosonic-phase-memory) · [Does low fidelity to the ideal state rule out entanglement at a fractional Kerr revival?](../answers/communication-g-l.md#kerr-revival-entanglement)

## Bosonic-Squeezing-Capacity

**How much quantum information survives independent random squeezing with a fractal distribution?**

At fixed positive width, regular noise of dimension α below one leaves (1−α) log₂ E qubits per use up to a bounded term. Fixed-width Gaussian noise gives only doubly logarithmic growth.

**Conditions and limits.** The squeezing axis is known, the individual draws are hidden and E is the block mean input photon budget.

[Original source](https://github.com/GoGoKo699/Bosonic-Squeezing-Capacity/blob/76f5052e97f13130985cce4a6f586ec896297a23/README.md#L3-L47) · [Project record](../projects/Bosonic-Squeezing-Capacity.json)

**Terminology** · fractal squeezing · photon budget · random squeezing · singular noise

## Calibration-Free-Entanglement-Wire

**When can an uncalibrated Ising chain deliver a perfect Bell pair?**

Any independently drifting group with an odd bond count forces zero exact yield. If every group is even, single-qubit X measurements attain the optimum. With hidden calibration pairs, positive generic yield requires and suffices that the union of possible pairings be bipartite. About N/2 bits of advice suffice and are necessary to leading order.

**Conditions and limits.** The result concerns a single open chain and permits adaptive local operations with classical communication.

[Original source](https://github.com/GoGoKo699/Calibration-Free-Entanglement-Wire/blob/0af25d8a5df13d71731185009996dd96fd44204e/README.md#L3-L21) · [Project record](../projects/Calibration-Free-Entanglement-Wire.json)

**Terminology** · Bell pair · Ising chain

## Catalytic-Dense-Coding

**How little can exact dense coding disturb a finite shared catalyst?**

For two classical bits sent via one qubit, the smallest worst-message trace distance on return is asymptotic to 1/log₂ D. An unlabelled mixed stack attains this cost.

**Conditions and limits.** D levels per side and no additional shared quantum system or signal. The test excludes inaccessible purifications and gives no guarantee of repeated exact reuse.

[Original source](https://github.com/GoGoKo699/Catalytic-Dense-Coding/blob/66ae9ce33cee618afc1caef73d7eb29094e7d9b5/README.md#L3-L7) · [Project record](../projects/Catalytic-Dense-Coding.json)

**Terminology** · mixed entanglement catalyst · purified catalyst return

**References and methods used** · [What Bell-pair stock implements a distributed layer of n disjoint ZZ rotations of strength 1/n?](../answers/control-s-z.md#weak-ising-gate-cost)

**Referenced by** · [What Bell-pair stock implements a distributed layer of n disjoint ZZ rotations of strength 1/n?](../answers/control-s-z.md#weak-ising-gate-cost)

## Charge-Conserving-Communication

**How does a third excitation change the cost of distributing entanglement?**

With two excitations, transmissions grow linearly with target Schmidt rank. Three reduce the cost to logarithmic growth.

**Conditions and limits.** The target is maximally entangled in an interior sector of fixed local charge. The processors exchange occupancy qubits without a reservoir or prior entanglement, at fixed squared-fidelity error below one.

[Original source](https://github.com/GoGoKo699/Charge-Conserving-Communication/blob/3c64800034ee199ef0ca1a50220d7bbf9e25efba/README.md#L3-L11) · [Project record](../projects/Charge-Conserving-Communication.json)

**Terminology** · charge allocation · entanglement distribution · excitation budget · Schmidt rank · square-root charge threshold

## Coherent-Erasure-Assistance

**How does permanently recording the loss positions change quantum capacity with a helper?**

At 75% loss and half a report bit per input, recording counts per pair preserves capacity 2/5. A record of every missing position reduces it to 1/4.

**Conditions and limits.** Independent losses, joint measurement by the helper and no preshared entanglement. The receiver already knows which slots are empty.

[Original source](https://github.com/GoGoKo699/Coherent-Erasure-Assistance/blob/43dbe3b30691967f564618b2a8c57f84118cb580/README.md#L3-L23) · [Project record](../projects/Coherent-Erasure-Assistance.json)

**Terminology** · coherent erasure flags · environment-assisted erasure · Fano line helper · loss records

**Open at this revision.** [What is the unrestricted transmission rate for independent Fano lines with one helper bit per block in aggregate?](https://github.com/GoGoKo699/Coherent-Erasure-Assistance/blob/43dbe3b30691967f564618b2a8c57f84118cb580/science/fano.md#L9-L17)

**References and methods used** · [How much randomness must a correlated erasure mask have to support quantum communication?](../answers/communication-a-f.md#correlated-erasure-capacity)

**Referenced by** · [How much randomness must a correlated erasure mask have to support quantum communication?](../answers/communication-a-f.md#correlated-erasure-capacity)

## Collective-CHSH-Limit

**Can collective local measurements improve the CHSH score of noisy pairs?**

A dephased Bell pair with equal populations gains nothing. For two unequal populations p and q, extra copies help exactly when the visibility exceeds twice the square root of pq.

**Conditions and limits.** Independent copies of a maximally correlated state, no messages between laboratories and a binary output on every trial. The general limit depends on two normalized coherences.

[Original source](https://github.com/GoGoKo699/Collective-CHSH-Limit/blob/0d8973443d9bd2cf93387ed9677ffd79ccc3c049/README.md#L3-L23) · [Project record](../projects/Collective-CHSH-Limit.json)

**Terminology** · CHSH score · collective Bell test · dephased Bell pair · maximally correlated states

**References and methods used** · [Can tiny Bell violations accumulate without using up the source?](../answers/communication-a-f.md#bell-advantage-budget)

**Referenced by** · [Can tiny Bell violations accumulate without using up the source?](../answers/communication-a-f.md#bell-advantage-budget)

## Collective-Emission-Interface-Limits

**Does collecting almost all emitted photons ensure faithful transfer from a symmetric ensemble?**

No. Coherently combining several captured modes raises the transfer limit of a single passive mode.

**Conditions and limits.** A receiver chosen in advance must reproduce every excitation amplitude and coherence in one output oscillator.

[Original source](https://github.com/GoGoKo699/Collective-Emission-Interface-Limits/blob/e6c138992451c1568aaa91556a806e941cdd69f3/README.md#L3-L8) · [Project record](../projects/Collective-Emission-Interface-Limits.json)

**Terminology** · light matter interface · mode matching

## Collective-Input-Blind-Extraction

**Can screening several environment records together make a public output independent of its input more often?**

Joint screening of two or three records can strictly improve success even for a classical record with only three labels.

**Conditions and limits.** The helper tests only the exposed records of independent channel uses. The accepted public subchannel must be an exact replacement.

[Original source](https://github.com/GoGoKo699/Collective-Input-Blind-Extraction/blob/52c67f36620656e1874d0c88e9be3cbadbda59a9/README.md#L3-L13) · [Project record](../projects/Collective-Input-Blind-Extraction.json)

**Terminology** · environment assistance · postselection

**Open at this revision.** [What is the exact regularized success base for the ternary example of collective input-blind extraction?](https://github.com/GoGoKo699/Collective-Input-Blind-Extraction/blob/52c67f36620656e1874d0c88e9be3cbadbda59a9/README.md#L61-L63)

## Correlated-Entanglement-Dilution

**Can correlations between target pairs reduce entanglement cost at fixed global fidelity?**

Sublinear total correlation preserves the ordinary cost per pair. With a linear budget a binary mixture gives the exact rate. For a flagged Bell fraction of 0.6 and squared fidelity 0.8, about 0.170951 correlation bits per pair suffice to lower the rate to 0.5 ebits.

**Conditions and limits.** Every target marginal is prescribed exactly. The prepared block is constrained only by its global fidelity to that target.

[Original source](https://github.com/GoGoKo699/Correlated-Entanglement-Dilution/blob/af9f06c308ac3a4ed5be3eba9a8277cc923db38d/README.md#L3-L23) · [Project record](../projects/Correlated-Entanglement-Dilution.json)

**Terminology** · Bell pair dilution · correlated targets · LOCC entanglement cost

## Correlated-Erasure-Capacity

**How much randomness must a correlated erasure mask have to support quantum communication?**

At small survival α, the infimum mask entropy for positive capacity is L/2+1+O(αL) bits per block for L=log₂(1/α). A budget of 3L/4 asymptotically retains eight ninths of the best unrestricted rate α².

**Conditions and limits.** Each site survives with the same probability. Input-independent masks are redrawn across blocks and visible to the receiver. The sender has no mask, feedback or preshared entanglement.

[Original source](https://github.com/GoGoKo699/Correlated-Erasure-Capacity/blob/7634fce7b7d41386bb070af4cee099f6d575c454/README.md#L3-L32) · [Project record](../projects/Correlated-Erasure-Capacity.json)

**Terminology** · correlated loss · CSS erasure capacity · erasure mask entropy · Fano plane

**Open at this revision.** [Can a general code exceed 7/4 logical qubits per block with independently delivered Fano lines and one classical report bit per block?](https://github.com/GoGoKo699/Correlated-Erasure-Capacity/blob/7634fce7b7d41386bb070af4cee099f6d575c454/science/fano-assistance.md#L5-L17)

**References and methods used** · [How does permanently recording the loss positions change quantum capacity with a helper?](../answers/communication-a-f.md#coherent-erasure-assistance) · [How can a compiler minimize the CNOT cost of recovery after known qubit losses?](../answers/control-m-r.md#quantum-erasure-recovery-compiler)

**Referenced by** · [How does permanently recording the loss positions change quantum capacity with a helper?](../answers/communication-a-f.md#coherent-erasure-assistance) · [How can a compiler minimize the CNOT cost of recovery after known qubit losses?](../answers/control-m-r.md#quantum-erasure-recovery-compiler)

## Cyclic-Order-Capacity-Limits

**Does faithful transmission on an accepted cyclic-order output imply positive quantum capacity?**

Accepted outputs can approach perfect transmission even when the complete device has zero quantum and private capacity.

**Conditions and limits.** The channel coherently arranges independent completely depolarizing channels in cyclic orders. Communication is unassisted.

[Original source](https://github.com/GoGoKo699/Cyclic-Order-Capacity-Limits/blob/5d17461d61f219dbccfe15cbbb79ed9ede68e985/README.md#L3-L9) · [Project record](../projects/Cyclic-Order-Capacity-Limits.json)

**Terminology** · antidegradability · indefinite causal order

**Open at this revision.** [What is the unassisted quantum capacity of the complete uniform-controller channel above its antidegradability boundary?](https://github.com/GoGoKo699/Cyclic-Order-Capacity-Limits/blob/5d17461d61f219dbccfe15cbbb79ed9ede68e985/README.md#L15-L21)

## Delayed-Entanglement-Routing

**How much can an early hint help a hub facing two equally likely future matchings?**

At any fixed qubit allowance and mutual information budget, a symmetric binary hint and a biased early measurement attain optimal fidelity.

**Conditions and limits.** The ideal star supplies Bell links before the full request arrives. Fidelity scores the entire requested Bell product. This two-request optimum does not determine the six-request case.

[Original source](https://github.com/GoGoKo699/Delayed-Entanglement-Routing/blob/ebf5491cfb9feac60b78c5d0f126ab23164dd884/README.md#L3-L111) · [Project record](../projects/Delayed-Entanglement-Routing.json)

**Terminology** · binary advice · late matching information · mutual information budget

**Open at this revision.** [For six equally likely matching requests, one early bit and one retained qubit, what is the maximum mean whole-product squared fidelity with arbitrary late measurements and individual local unitary corrections?](https://github.com/GoGoKo699/Delayed-Entanglement-Routing/blob/ebf5491cfb9feac60b78c5d0f126ab23164dd884/README.md#L59-L71)

**References and methods used** · [How much entanglement can be recovered when Bell-pair matching records are compressed?](../answers/communication-a-f.md#entanglement-matching-metadata)

**Referenced by** · [How much entanglement can be recovered when Bell-pair matching records are compressed?](../answers/communication-a-f.md#entanglement-matching-metadata)

## Delayed-Erasure-Feedback

**How late can acknowledgements arrive without reducing success for a two-symbol payload?**

One-bit acknowledgements match instantaneous feedback exactly when the smaller of block length and delay is at most the carrier dimension plus one.

**Conditions and limits.** This concerns independent flagged erasures in prime-power dimension with no shared entanglement. Three-symbol payloads have an extra exception.

[Original source](https://github.com/GoGoKo699/Delayed-Erasure-Feedback/blob/58d99cb9a8611e3e7b261f8dbc1aff4d4b4efa38/README.md#L3-L12) · [Project record](../projects/Delayed-Erasure-Feedback.json)

**Terminology** · delayed acknowledgement · flagged erasure

**Open at this revision.** [What is the best average decoding success over all quantum protocols with five qubit slots, feedback delay four and erasure probability one half?](https://github.com/GoGoKo699/Delayed-Erasure-Feedback/blob/58d99cb9a8611e3e7b261f8dbc1aff4d4b4efa38/README.md#L14-L22)

## Directional-Quantum-Relay-Limits

**Can a passive one-way relay chain retain nonzero transmission over arbitrarily many sites?**

Yes. Bounded local couplings can approach the optimum, although a pulse mismatch remains.

**Conditions and limits.** The ideal chain has static nearest-neighbor dynamics, vacuum inputs beyond the sender and no bypass couplings.

[Original source](https://github.com/GoGoKo699/Directional-Quantum-Relay-Limits/blob/2740eeb0537537bf7cb9d1504e23e972f8a21393/README.md#L3-L11) · [Project record](../projects/Directional-Quantum-Relay-Limits.json)

**Terminology** · pulse mismatch · unidirectional transport

## Discrete-Phase-Loss-Capacity

**When does a rare pulse beat a bright packet for quantum communication through cyclic phase noise?**

For J phases with fixed transmission η strictly between one half and one, put q=1−η and e=E/(qJ²). Unassisted capacity is asymptotic to e times the larger of the best bright-packet efficiency and qJη^J log₂(1/e).

**Conditions and limits.** The alphabet grows while the scaled mean photon budget e vanishes. A fixed positive mean energy favors occasional bright packets. Vacuum and the J-photon level can win at much smaller budgets.

[Original source](https://github.com/GoGoKo699/Discrete-Phase-Loss-Capacity/blob/d742edf769e067ec8e61e4c698a772c532caf79f/README.md#L57-L65) · [Project record](../projects/Discrete-Phase-Loss-Capacity.json)

**Terminology** · bosonic displacement noise

**Open at this revision.** [What is the exact two-way capacity at finite energy for an exact cyclic phase alphabet and fixed positive loss?](https://github.com/GoGoKo699/Discrete-Phase-Loss-Capacity/blob/d742edf769e067ec8e61e4c698a772c532caf79f/README.md#L118-L122)

**References and methods used** · [Can feedback between correlated displacements change the leading quantum communication rate?](../answers/communication-a-f.md#bosonic-noise-dimension)

**Referenced by** · [Can feedback between correlated displacements change the leading quantum communication rate?](../answers/communication-a-f.md#bosonic-noise-dimension)

## Distributed-SWAP-Search

**Can one reply bit reduce the entanglement cost of detecting an antisymmetric pair?**

Any fixed number of reverse bits requires order n log d Bell pairs. Unrestricted interaction reduces the order to √n log d.

**Conditions and limits.** Each of n pairs has a definite SWAP sign and local dimension d at least n². The laboratories consume one specimen and must succeed at least 90% of the time on every allowed input.

[Original source](https://github.com/GoGoKo699/Distributed-SWAP-Search/blob/f823188357db48c172a0f55c83f60250ab215cc1/README.md#L3-L15) · [Project record](../projects/Distributed-SWAP-Search.json)

**Terminology** · antisymmetric sector · bounded feedback · distributed SWAP test · entanglement cost

**References and methods used** · [Can two laboratories measure SWAP using a state unable to teleport either input?](../answers/communication-s-z.md#swap-measurement-feedback)

**Referenced by** · [Can two laboratories measure SWAP using a state unable to teleport either input?](../answers/communication-s-z.md#swap-measurement-feedback)

## Entanglement-Assistance-Output-Limits

**How much can preshared entanglement increase classical channel capacity?**

The supremum gain for qubit output is about 5.07976. For larger outputs it grows as twice the squared output dimension minus the dimension, up to a bounded term.

**Conditions and limits.** The comparison uses the same memoryless channel with positive ordinary capacity. The finite input dimension is unrestricted.

[Original source](https://github.com/GoGoKo699/Entanglement-Assistance-Output-Limits/blob/4c545fa9aa3927d34b422a773ef57f2a2f7ca7bb/README.md#L3-L14) · [Project record](../projects/Entanglement-Assistance-Output-Limits.json)

**Terminology** · classical capacity gain · qubit output

**Open at this revision.** [For channels of arbitrary finite input dimension and effective output dimension at most three, is the supremum of the entanglement-assisted to ordinary classical capacity ratio exactly 14?](https://github.com/GoGoKo699/Entanglement-Assistance-Output-Limits/blob/4c545fa9aa3927d34b422a773ef57f2a2f7ca7bb/README.md#L7-L24)

## Entanglement-Borrowing-Block-Size

**How does the width of independently prepared pure blocks limit borrowing one Bell pair?**

For N qubits per side in independent pure blocks of width at most B, optimal joint infidelity has order 1/(NB). A coherent shift of rank labels attains this order.

**Conditions and limits.** Each party can operate across all its local blocks and use unrestricted classical communication. The width limitation applies only at preparation.

[Original source](https://github.com/GoGoKo699/Entanglement-Borrowing-Block-Size/blob/91253439d78d5ab04f0ab9fd190340736b00507c/README.md#L3-L11) · [Project record](../projects/Entanglement-Borrowing-Block-Size.json)

**Terminology** · Bell pair borrowing · catalyst size · entanglement embezzlement · many Bell pairs

## Entanglement-Charge-Cost

**How much charge exchange lets a typical many-body catalyst supply a Bell pair?**

At quarter filling one unit of exchange suffices for vanishing error even for a maximally entangled qutrit pair. Zero exchange limits squared fidelity to the reciprocal target dimension.

**Conditions and limits.** The known catalyst is Haar typical at fixed particle number across an unequal bipartition. Every charge-resolved outcome must respect the net exchange budget.

[Original source](https://github.com/GoGoKo699/Entanglement-Charge-Cost/blob/2853849790b7179f9b0c8138d68b59e851eb9e75/README.md#L3-L17) · [Project record](../projects/Entanglement-Charge-Cost.json)

**Terminology** · catalyst return · charge exchange

## Entanglement-Decoupling-Precision

**How many extra Bell pairs remove correlations with a source while preserving the shared state?**

For marginal error at most exp(−nᵃ), the extra Bell-pair budget divided by n^(a/2) must diverge, and any such divergence suffices.

**Conditions and limits.** The locally flagged pure states have equal entanglement entropy and unequal information variances. The exponent a lies strictly between zero and one. Global decoupling error must vanish.

[Original source](https://github.com/GoGoKo699/Entanglement-Decoupling-Precision/blob/084d338008b3d889fba651d25184152d69460871/README.md#L3-L26) · [Project record](../projects/Entanglement-Decoupling-Precision.json)

**Terminology** · Bell pair budget · decoupling · entanglement fluctuations

## Entanglement-Dilution-Bandwidth

**Can rare long transcripts improve entanglement dilution under an average communication cap?**

Average and fixed bit budgets give the same limiting squared fidelity. It equals the largest standard Gaussian probability of an interval of the normalized bit width below the normalized Bell supply ceiling.

**Conditions and limits.** The target consists of independent copies of a known pure pair with positive entropy variance. The Bell supply is fixed and interactive transcripts carry no free timing information.

[Original source](https://github.com/GoGoKo699/Entanglement-Dilution-Bandwidth/blob/9bdfc11ebf84bf778ed52f6824d724ea1f163737/README.md#L3-L13) · [Project record](../projects/Entanglement-Dilution-Bandwidth.json)

**Terminology** · Bell pair budget · entanglement dilution · variable length transcripts

## Entanglement-Distillation-Feedback

**How many noisy pairs and reverse bits does it take to distill one Bell pair?**

In the specified region of the DiVincenzo family, order d pairs and order log d bits from Bob suffice together. The feedback lower bound still holds with unlimited pairs.

**Conditions and limits.** Independent pairs of local dimension d, unlimited forward classical messages and 90% average Bell fidelity with failures included.

[Original source](https://github.com/GoGoKo699/Entanglement-Distillation-Feedback/blob/65f319bb76da14bdfbabbee09f28886d404196c3/README.md#L3-L12) · [Project record](../projects/Entanglement-Distillation-Feedback.json)

**Terminology** · Bell pair cost · Bell rate · DiVincenzo states · GHZ phase flips · reverse communication · sublinear reports · two-way distillation

**Open at this revision.** [What Bell rate is attainable with a fixed positive number of report bits per noisy GHZ triple before the broadcast?](https://github.com/GoGoKo699/Entanglement-Distillation-Feedback/blob/65f319bb76da14bdfbabbee09f28886d404196c3/science/sublinear-reports.md#L3-L5)

**References and methods used** · [When can messages to a hub improve its Bell pair yield?](../answers/communication-m-r.md#noisy-ghz-broadcast-cost)

**Referenced by** · [When can messages to a hub improve its Bell pair yield?](../answers/communication-m-r.md#noisy-ghz-broadcast-cost)

## Entanglement-Matching-Metadata

**How much entanglement can be recovered when Bell-pair matching records are compressed?**

The asymptotic fraction of available ebits recovered equals the helper budget as a fraction of the leading cost of specifying the permutation.

**Conditions and limits.** Each batch has a fresh uniform matching, fixed local dimension and ideal pairs. The limiting budget fraction lies between zero and one.

[Original source](https://github.com/GoGoKo699/Entanglement-Matching-Metadata/blob/e42be980304c4686481312055eb0ada9e15658da/README.md#L3-L13) · [Project record](../projects/Entanglement-Matching-Metadata.json)

**Terminology** · late matching information · matching information · stochastic helper messages

**Open at this revision.** [When a pairing persists across repeated deliveries, what distillation gain is possible with general interactive assistance under the same total message budget?](https://github.com/GoGoKo699/Entanglement-Matching-Metadata/blob/e42be980304c4686481312055eb0ada9e15658da/README.md#L40-L51)

**Related questions**

- [What can two laboratories still recover after losing the correspondence between pairs?](../routes/lost-pair-labels.md)
- [Can a noisy hint about every batch outperform occasional exact Bell-pair addresses?](../methods/anonymous-entanglement-bound.md)
- [Can a hint in every batch outperform an occasional exact Bell-pair address?](../comparisons/noisy-bell-addresses.md)

**References and methods used** · [Can two laboratories distill entanglement after losing the pairing labels?](../answers/communication-a-f.md#anonymous-bell-distillation) · [How much can an early hint help a hub facing two equally likely future matchings?](../answers/communication-a-f.md#delayed-entanglement-routing)

**Referenced by** · [Can two laboratories distill entanglement after losing the pairing labels?](../answers/communication-a-f.md#anonymous-bell-distillation) · [How much can an early hint help a hub facing two equally likely future matchings?](../answers/communication-a-f.md#delayed-entanglement-routing)

## Entanglement-Purification-Rigidity

**Can entanglement purification always match the fidelity of the best unidentified input pair?**

No nonzero unassisted separable success operation can guarantee that fidelity, even very close to a maximally entangled state.

**Conditions and limits.** The inputs are a fixed finite number of independent isotropic pairs with unknown fidelity ordering.

[Original source](https://github.com/GoGoKo699/Entanglement-Purification-Rigidity/blob/e0b2346a7e673249582e563825ce466d989d80c0/README.md#L3-L12) · [Project record](../projects/Entanglement-Purification-Rigidity.json)

**Terminology** · Bell pair distillation · separable operations

## Entanglement-Survival-Threshold

**How many noisy qubits allow any entanglement to survive just above the depolarizing threshold?**

At visibility 1/3 + δ, equal arms need order 1/δ qubits each. With one qubit on the first arm, the second needs order ln(1/δ)/δ. In a separate Pauli model near a dephasing edge, a repetition filter can preserve entanglement in blocks of order transverse error divided by squared boundary excess.

**Conditions and limits.** All sites have independent unflagged noise. Survival alone allows an arbitrarily small success probability.

[Original source](https://github.com/GoGoKo699/Entanglement-Survival-Threshold/blob/768253e348410c0778009271301d475ca948ff8f/README.md#L3-L40) · [Project record](../projects/Entanglement-Survival-Threshold.json)

**Terminology** · depolarizing noise · entanglement annihilation · entanglement breaking · transverse errors

**Open at this revision.** [How many qubits suffice for recovery with probability bounded away from zero near the depolarizing threshold?](https://github.com/GoGoKo699/Entanglement-Survival-Threshold/blob/768253e348410c0778009271301d475ca948ff8f/README.md#L18-L36)

## Entanglement-Swapping-Horizon

**Do the spectrum and concurrence of a link predict entanglement swapping distance?**

Two rank-three links with identical spectra and concurrence give different horizons. One loses entanglement after two links, while the other allows entangled branches at every finite length.

**Conditions and limits.** The comparison allows arbitrarily rare outcomes. Conditional concurrence can approach its supremum at a cost in success probability.

[Original source](https://github.com/GoGoKo699/Entanglement-Swapping-Horizon/blob/b8ee7ba65d0b7ece730dfb0c5c8bc5473bb04ee9/README.md#L3-L12) · [Project record](../projects/Entanglement-Swapping-Horizon.json)

**Terminology** · conditional concurrence · repeater chains

## Entanglement-Valence-Threshold

**How many links per node preserve extensive entanglement after local number dephasing?**

Entanglement per vertex vanishes on locally tree-like networks of maximum degree three. Connected simple four-regular bipartite graphs retain positive density.

**Conditions and limits.** Each edge supplies a single-excitation Bell state. Nodes acquire independent random phases and each vertex-color class may process its modes collectively.

[Original source](https://github.com/GoGoKo699/Entanglement-Valence-Threshold/blob/8f460c0879cafc69a815182e633bdb2f0fb77aca/README.md#L3-L28) · [Project record](../projects/Entanglement-Valence-Threshold.json)

**Terminology** · entanglement routing

**References and methods used** · [Can distant nodes share a Bell pair despite unknown local phases?](../answers/communication-m-r.md#quantum-phase-reference-routing)

**Referenced by** · [Can distant nodes share a Bell pair despite unknown local phases?](../answers/communication-m-r.md#quantum-phase-reference-routing)

## Exact-Heralded-Loss-Capacity

**Can every accepted block be recovered exactly at rates approaching ordinary quantum capacity?**

Qubit amplitude damping and bosonic vacuum loss admit exact heralded recovery at any rate below capacity with rejection tending to zero.

**Conditions and limits.** The receiver counts surviving excitations without knowing loss positions. The bosonic result imposes a hard total photon cap.

[Original source](https://github.com/GoGoKo699/Exact-Heralded-Loss-Capacity/blob/bee26836bc7a65f27e90f8d6fe2cf91ed95e2543/README.md#L3-L10) · [Project record](../projects/Exact-Heralded-Loss-Capacity.json)

**Terminology** · fixed excitation sector · photon loss

**Open at this revision.** [Is the achievable Gaussian term optimal for exact heralded loss coding with independent channel uses and every trial counted?](https://github.com/GoGoKo699/Exact-Heralded-Loss-Capacity/blob/bee26836bc7a65f27e90f8d6fe2cf91ed95e2543/README.md#L46-L48)

## Fermi-Sea-Pair-Yield

**How many near-perfect mode pairs can a block of a Fermi sea deliver?**

At fixed joint fidelity the deterministic Gaussian yield scales as (log L)^(2/3) despite logarithmic entropy. Choosing the most entangled orbitals is optimal.

**Conditions and limits.** Half-filled infinite chain, L consecutive sites against the full complement, independent local Gaussian ancillas and discards. No selection or communication.

[Original source](https://github.com/GoGoKo699/Fermi-Sea-Pair-Yield/blob/1c77fde58ed502039bce3b453876f1fbb70bd33c/README.md#L3-L19) · [Project record](../projects/Fermi-Sea-Pair-Yield.json)

**Terminology** · orbital selection

**References and methods used** · [How many coherent links reveal a phase between separated windows of a half-filled Fermi sea?](../answers/sensing-a-f.md#fermi-sea-phase-readout)

**Referenced by** · [How many coherent links reveal a phase between separated windows of a half-filled Fermi sea?](../answers/sensing-a-f.md#fermi-sea-phase-readout)

## Finite-Phase-Reference-Tradeoff

**How deeply must a phase reference be entangled for error-free sign readout?**

For equally large signal and reference registers, groups of four attain the optimal abstention exponent. Restricting preparation to triples incurs an exponential penalty.

**Conditions and limits.** The disposable reference shares an unknown phase with equatorial signal qubits. Charge-conserving joint readout may abstain but must never give a wrong sign.

[Original source](https://github.com/GoGoKo699/Finite-Phase-Reference-Tradeoff/blob/46451e44f7ed03b2d82b65be36e00e3a4fa01884/README.md#L3-L13) · [Project record](../projects/Finite-Phase-Reference-Tradeoff.json)

**Terminology** · charge span · phase token

**Open at this revision.** [As signal count and reference charge span grow equally with no wrong labels allowed, does the ratio of optimal exact-return to disposable abstention tend to one?](https://github.com/GoGoKo699/Finite-Phase-Reference-Tradeoff/blob/46451e44f7ed03b2d82b65be36e00e3a4fa01884/README.md#L35-L43)

**Related questions**

- [How expensive is it to return a quantum phase reference after a measurement?](../routes/returning-a-reference.md)

**References and methods used** · [Can a finite phase reference return intact after a binary phase measurement?](../answers/communication-m-r.md#quantum-heralded-phase-reference)

**Referenced by** · [Can a finite phase reference return intact after a binary phase measurement?](../answers/communication-m-r.md#quantum-heralded-phase-reference)

## Forced-Quantum-Capacity

**How much quantum capacity can two entanglement-breaking marginal channels force jointly?**

In this qubit family the minimum is h₂((1+s)/2) qubits per use at exact calibration and positive overlap s. With marginal half-diamond tolerance c s², the small-overlap guarantee tends to 1−h₂(min(1/2,4c/(1+4c))) and vanishes from c=1/4 onward.

**Conditions and limits.** One receiver has both outputs. Codes may depend on the actual memoryless channel. Capacity is unassisted.

[Original source](https://github.com/GoGoKo699/Forced-Quantum-Capacity/blob/a78ac38f467d0a67101be6d79dd46618a4699ada/README.md#L3-L28) · [Project record](../projects/Forced-Quantum-Capacity.json)

**Terminology** · capacity certification · channel compatibility · entanglement-breaking marginals
