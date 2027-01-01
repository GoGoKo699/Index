# Algorithms, complexity and simulation — M-R

[All questions in this subject](../subjects/algorithms.md) · [All subjects](../README.md)

## Moving-Target-Quantum-Search

**Does learning redraw times help quantum search at one surprise stop?**

Blind restarts achieve the same leading success as knowledge of the redraw schedule, 8/(Np²) for N addresses. Classical success has order 1/(Np).

**Conditions and limits.** One independent late readout, uniform independent redraws, p→0 and p√N→∞. Correlated moves and repeated reports change the task.

[Original source](https://github.com/GoGoKo699/Moving-Target-Quantum-Search/blob/a152324c6c1fa4e5a6f5ef92a4551ac2ff2491d8/README.md#L3-L9) · [Project record](../projects/Moving-Target-Quantum-Search.json)

**Terminology** · moving oracle · renewal search · stationary redraw clocks

**Open at this revision.** [What is the optimal success coefficient with a measured bank and an independently moving mark?](https://github.com/GoGoKo699/Moving-Target-Quantum-Search/blob/a152324c6c1fa4e5a6f5ef92a4551ac2ff2491d8/README.md#L19-L23)

**References and methods used** · [Can two address measurements with identical bank sizes yield different quantum search costs?](../answers/algorithms-a-f.md#coarse-dephasing-quantum-search)

**Referenced by** · [Can two address measurements with identical bank sizes yield different quantum search costs?](../answers/algorithms-a-f.md#coarse-dephasing-quantum-search)

## Objective-Revision-Memory

**How much memory does it cost to revise a pair-parity query into an exclusion query?**

Keeping total parity exactly adds at most one summary bit. A fixed endpoint read matches the leading memory rate of adaptive read addresses.

**Conditions and limits.** The binary archive is immutable, the query arrives after summarization and only one raw bit may be reread.

[Original source](https://github.com/GoGoKo699/Objective-Revision-Memory/blob/c0c9f7cb23cc0873ce8ce3857df47c50f1c629c1/README.md#L3-L15) · [Project record](../projects/Objective-Revision-Memory.json)

**Terminology** · archive compression · pair parity

## Odd-Cycle-Trotter-Processing

**How many native pulses does a repeated second-order Trotter step require?**

The minimum is one pulse per term plus one for each vertex in a smallest set whose removal makes the commutation graph bipartite.

**Conditions and limits.** The Hamiltonian split is fixed and the nonzero pair commutators are independent.

[Original source](https://github.com/GoGoKo699/Odd-Cycle-Trotter-Processing/blob/5fd0b59572c51e9990d0bc3b49e8c94f2757d600/README.md#L3-L5) · [Project record](../projects/Odd-Cycle-Trotter-Processing.json)

**Terminology** · odd ring

**References and methods used** · [Can changing one bond reduce finite-size bias in a simulation of bulk dynamics?](../answers/dynamics-s-z.md#twist-averaged-quantum-dynamics)

**Referenced by** · [Can changing one bond reduce finite-size bias in a simulation of bulk dynamics?](../answers/dynamics-s-z.md#twist-averaged-quantum-dynamics)

## Phase-Uncertain-Search-Tradeoff

**How do forward and inverse queries trade off when a marked phase is unknown?**

The optimal product of the two call budgets, each increased by one, scales linearly with the address count. This order suffices to recover the address.

**Conditions and limits.** The oracle is clean and fixed across calls, with at most one marked address and any marked phase separated from zero by at least a sixth of a turn.

[Original source](https://github.com/GoGoKo699/Phase-Uncertain-Search-Tradeoff/blob/559770fa878691556b2ab8c3254a13b3f6e2a5b4/README.md#L3-L18) · [Project record](../projects/Phase-Uncertain-Search-Tradeoff.json)

**Terminology** · drifting marked phase · phase oracle

**References and methods used** · [How many forward calls remove a static address phase from a coherent bit query?](../answers/algorithms-a-f.md#forward-only-oracle-phase-cleaning)

**Referenced by** · [How many forward calls remove a static address phase from a coherent bit query?](../answers/algorithms-a-f.md#forward-only-oracle-phase-cleaning)

## Purity-Efficient-Trace-Estimation

**How many clean qubits suffice for normalized trace estimation?**

A number logarithmic in inverse additive error suffices with a query count linear in inverse error, independently of the unitary’s qubit count.

**Conditions and limits.** The algorithm uses controlled forward and inverse calls, a maximally mixed target without purification and constant success probability.

[Original source](https://github.com/GoGoKo699/Purity-Efficient-Trace-Estimation/blob/424bcb383a7762378adca7026e7771514f7e2ad5/README.md#L3-L7) · [Project record](../projects/Purity-Efficient-Trace-Estimation.json)

**Terminology** · clean qubits · mixed register

## Quantum-Array-Interrogation

**Can a quantum reader recover a Boolean array when routing phases are unknown?**

Static row and column phases allow recovery at fixed success in about half the array size in calls, with a correction of order m^(3/2) √log m for side length m. Arbitrary fresh offsets require nearly the entire array size.

**Conditions and limits.** The input is a supplied forward XOR oracle. The success criterion covers every bit of a worst-case array, and the query count excludes the cost of building the oracle.

[Original source](https://github.com/GoGoKo699/Quantum-Array-Interrogation/blob/9f7e6d06749a2d6f46a3a888526d63b5e43607b6/README.md#L3-L15) · [Project record](../projects/Quantum-Array-Interrogation.json)

**Terminology** · Boolean matrix · oracle interrogation · row and column phases

## Quantum-Backpropagation-Frames

**How many outcomes suffice for a minimum-variance measurement of a full quantum gradient?**

For tangent rank r, a measurement with at most 2r plus one outcomes attains the least worst-case sum of coordinate variances.

**Conditions and limits.** The known real tangent matrix has equal nonzero singular values. The decoder is unbiased for every real unit response with reference interference.

[Original source](https://github.com/GoGoKo699/Quantum-Backpropagation-Frames/blob/33dfa7099b111c76b13244c061e570cc3c8ef774/README.md#L46-L69) · [Project record](../projects/Quantum-Backpropagation-Frames.json)

**Terminology** · gradient estimation · tangent vectors

**References and methods used** · [Can one quantum measurement record inform an entire variational gradient?](../answers/algorithms-g-l.md#hopf-qbp)

## Quantum-Bargmann-Memory

**How does memory between arrivals affect the cost of measuring the imaginary part of a triple trace?**

Each extra coherent qubit in either gap halves the leading sample scale. Only the sum of both qubit budgets enters that scale.

**Conditions and limits.** The ordered state triples are independent with the same imaginary triple trace and the processor resets its quantum memory after each triple.

[Original source](https://github.com/GoGoKo699/Quantum-Bargmann-Memory/blob/967a0486668fa5a986cd8de27d85463630f92cce/README.md#L3-L17) · [Project record](../projects/Quantum-Bargmann-Memory.json)

**Terminology** · cyclic overlap · relative orientation

## Quantum-Bath-Reliability

**What bath size simulates repeated independent uses of a quantum channel against adaptive tests?**

At fixed error the logarithm of bath dimension has a leading entropy term and a Gaussian correction governed by a maximizing complementary output. Above that entropy rate, a Rényi optimization gives the decay exponent up to the log Kraus rank.

**Conditions and limits.** The channel is known and fixed. One repeated unitary operates with a pure initial bath. Its clock and workspace count toward memory.

[Original source](https://github.com/GoGoKo699/Quantum-Bath-Reliability/blob/0a49a857723f491479a3b470e6c86d7c6940bdfe/README.md#L3-L36) · [Project record](../projects/Quantum-Bath-Reliability.json)

**Terminology** · channel simulation · entropy variance · environment dimension

**References and methods used** · [What dephasing rate survives a shrinking per-gate energy tolerance?](../answers/thermodynamics-s-z.md#thermal-dephasing-resolution)

**Referenced by** · [What dephasing rate survives a shrinking per-gate energy tolerance?](../answers/thermodynamics-s-z.md#thermal-dephasing-resolution)

## Quantum-Bernoulli-Stopping-Cost

**Can an executable quantum rotation sample a nonlinear probability faster than independent copies?**

For an exact factory proportional to the absolute sine of the angle, the optimal truncated mean cost grows logarithmically with the horizon for rotations and as its square root for copies.

**Conditions and limits.** This comparison is at zero rotation. Every invocation or specimen counts until a classical stop.

[Original source](https://github.com/GoGoKo699/Quantum-Bernoulli-Stopping-Cost/blob/827616d84e8292ba1b4dd79b5543dd152bab695f/README.md#L3-L24) · [Project record](../projects/Quantum-Bernoulli-Stopping-Cost.json)

**Terminology** · Bernoulli factory · fractional power

## Quantum-Channel-Coherentization

**How many ordinary channel uses let a quantum algorithm access a channel matrix coherently?**

At fixed sufficiently small error the required number of calls scales quadratically in dimension for the specified spectral evolution and block encoding.

**Conditions and limits.** Access is forward only to an unknown memoryless unital channel. Accuracy includes inputs entangled with an external reference.

[Original source](https://github.com/GoGoKo699/Quantum-Channel-Coherentization/blob/3d31c13979eb52055afa052f1f8c0f70c9077e71/README.md#L9-L27) · [Project record](../projects/Quantum-Channel-Coherentization.json)

**Terminology** · block encoding · Liouville representation

**Open at this revision.** [How does the optimal ordinary-channel query count for coherent Liouville evolution of an unknown unital channel depend jointly on dimension, time and diamond error?](https://github.com/GoGoKo699/Quantum-Channel-Coherentization/blob/3d31c13979eb52055afa052f1f8c0f70c9077e71/README.md#L23-L29)

## Quantum-Coherent-Collisions

**How many copies suffice to square quantum amplitudes while preserving doubled phases?**

For squaring, optimal worst-case copy count grows as the square root of dimension. For fixed power r, the dimension exponent is one minus one over r.

**Conditions and limits.** The input is an unknown pure state in a known basis. A finite schedule achieves constant heralded success.

[Original source](https://github.com/GoGoKo699/Quantum-Coherent-Collisions/blob/f24d6e6d69d5f7b830c313318b20396bf8e58773/README.md#L5-L37) · [Project record](../projects/Quantum-Coherent-Collisions.json)

**Terminology** · copy access

**Related questions**

- [How can I cancel unknown root phases without measuring the surviving label?](../methods/coherent-collision-extraction.md)

**References and methods used** · [How much does reversible access help when squaring unknown quantum amplitudes?](../answers/algorithms-m-r.md#quantum-hadamard-powers)

**Referenced by** · [How long must hidden random signs persist to lower the cost of sampling a missing label?](../answers/algorithms-m-r.md#quantum-complement-phase-persistence) · [How much does reversible access help when squaring unknown quantum amplitudes?](../answers/algorithms-m-r.md#quantum-hadamard-powers)

## Quantum-Complement-Phase-Persistence

**How long must hidden random signs persist to lower the cost of sampling a missing label?**

For N labels and sign blocks of length B, the optimal copy count scales as the larger of the square root of N and N divided by B.

**Conditions and limits.** The hidden set covers half the labels, block boundaries are known and success must reach two thirds without a membership oracle.

[Original source](https://github.com/GoGoKo699/Quantum-Complement-Phase-Persistence/blob/db19e27a79954200c66ea59fba1e2727fe0c6cac/README.md#L5-L24) · [Project record](../projects/Quantum-Complement-Phase-Persistence.json)

**Terminology** · quantum complement sampling

**Related questions**

- [How can I cancel unknown root phases without measuring the surviving label?](../methods/coherent-collision-extraction.md)

**References and methods used** · [How much of a quantum sample must remain coherent to find a missing element?](../answers/algorithms-g-l.md#local-quantum-complement-sampling) · [How many copies suffice to square quantum amplitudes while preserving doubled phases?](../answers/algorithms-m-r.md#quantum-coherent-collisions)

**Referenced by** · [How much of a quantum sample must remain coherent to find a missing element?](../answers/algorithms-g-l.md#local-quantum-complement-sampling)

## Quantum-Conjugation-Hierarchy

**How many queries prepare a batch of conjugated copies of a unitary column?**

For k copies in dimension D the sharp leading cost is 2√(Dk) calls. The same leading cost gives k direct and k conjugate copies together.

**Conditions and limits.** The processor may call a Haar unitary or its adjoint. Both D and k grow at arbitrary relative rates. The score tests the entire batch at a fixed joint fidelity strictly between zero and one.

[Original source](https://github.com/GoGoKo699/Quantum-Conjugation-Hierarchy/blob/0e070dabc8a6aca0acec9fadd98fd8434f6675c0/README.md#L3-L15) · [Project record](../projects/Quantum-Conjugation-Hierarchy.json)

**Terminology** · conjugated copies · known input transformation · mixed output batches · quantum query complexity · unitary conjugation

**Open at this revision.** [For delayed batches with many more outputs than dimensions, what joint score is attainable at the limiting quantum memory threshold?](https://github.com/GoGoKo699/Quantum-Conjugation-Hierarchy/blob/0e070dabc8a6aca0acec9fadd98fd8434f6675c0/README.md#L39-L51)

## Quantum-Context-Reuse

**How many independent answers can a quantum cache generate before its memory advantage disappears?**

A quantum cache saves memory for any sublinear answer count. Once that count is proportional to prompt length, both quantum and classical caches require linear memory.

**Conditions and limits.** The prompt is a sign list, the learned question has logarithmic length and the prescribed distribution comes from interference without prior entanglement.

[Original source](https://github.com/GoGoKo699/Quantum-Context-Reuse/blob/ee530c461b70e0aad6cda84280b1d151f9809a7d/README.md#L3-L9) · [Project record](../projects/Quantum-Context-Reuse.json)

**Terminology** · early measurement

**Open at this revision.** [For the learned cubic query, how many classical bits suffice and are necessary at intermediate answer counts with mean conditional total variation at most 1/64 on the whole batch?](https://github.com/GoGoKo699/Quantum-Context-Reuse/blob/ee530c461b70e0aad6cda84280b1d151f9809a7d/README.md#L15-L17)

**References and methods used** · [How does announcing part of an address early limit a later quantum readout?](../answers/storage-a-f.md#early-quantum-readout)

**Referenced by** · [How does announcing part of an address early limit a later quantum readout?](../answers/storage-a-f.md#early-quantum-readout)

## Quantum-Current-without-Equilibration

**Can a steady quantum transport current be estimated before the slowest mode decays?**

Source balance bounds mean residence time by orbital count divided by bare injection rate. This enables estimation of one current even with arbitrarily slow decay.

**Conditions and limits.** The fermions are noninteracting with a filled source and empty drain coupled through Markovian contacts.

[Original source](https://github.com/GoGoKo699/Quantum-Current-without-Equilibration/blob/98f5365e36a8b0fc9862222b2242f867ba1232ad/README.md#L3-L13) · [Project record](../projects/Quantum-Current-without-Equilibration.json)

**Terminology** · dark modes · steady transport

## Quantum-Decay-Fast-Forwarding

**Can a quantum simulator skip long intervals between irreversible decays?**

At fixed positive decay depth and accuracy, full-channel simulation requires square-root growth in duration up to logarithmic factors.

**Conditions and limits.** The process is purely dissipative with bounded downward excitation grading and controlled and inverse access to the encoded jumps.

[Original source](https://github.com/GoGoKo699/Quantum-Decay-Fast-Forwarding/blob/2087d9c1fa58a2c7b34a8f819dfb97b916b9d0dd/README.md#L3-L22) · [Project record](../projects/Quantum-Decay-Fast-Forwarding.json)

**Terminology** · dissipative simulation · spontaneous emission

## Quantum-Dephasing-Threshold

**How does the number of binary dephasing processes affect quantum simulation cost?**

One reflection takes constant queries, two admit square-root growth in time and three can force linear growth.

**Conditions and limits.** The total jump rate and channel error are fixed. Simulation must preserve correlations with arbitrary references.

[Original source](https://github.com/GoGoKo699/Quantum-Dephasing-Threshold/blob/ffb22dac2dd43df5160206134a6806a2ad58f20d/README.md#L3-L14) · [Project record](../projects/Quantum-Dephasing-Threshold.json)

**Terminology** · dephasing environment

**Open at this revision.** [What is the optimal joint dependence on simulation time and error tolerance of the worst-case serial reflection query count for binary dephasing processes?](https://github.com/GoGoKo699/Quantum-Dephasing-Threshold/blob/ffb22dac2dd43df5160206134a6806a2ad58f20d/README.md#L79-L79)

**References and methods used** · [Can simulating the emitted quantum field cost fewer queries than following the full dynamics?](../answers/algorithms-m-r.md#quantum-environment-fast-forwarding)

**Referenced by** · [Can simulating the emitted quantum field cost fewer queries than following the full dynamics?](../answers/algorithms-m-r.md#quantum-environment-fast-forwarding)

## Quantum-Environment-Fast-Forwarding

**Can simulating the emitted quantum field cost fewer queries than following the full dynamics?**

Discarding the system permits square-root query cost for one unitary jump. A noncommuting observer can restore linear cost.

**Conditions and limits.** The specified vacuum dilation has zero Hamiltonian and phase-referenced controlled oracle access.

[Original source](https://github.com/GoGoKo699/Quantum-Environment-Fast-Forwarding/blob/60ca3029ce64f8d7d9d7b4fe2c081c33d3e82158/README.md#L3-L5) · [Project record](../projects/Quantum-Environment-Fast-Forwarding.json)

**Terminology** · dephasing environment

**References and methods used** · [How does the number of binary dephasing processes affect quantum simulation cost?](../answers/algorithms-m-r.md#quantum-dephasing-threshold)

**Referenced by** · [How does the number of binary dephasing processes affect quantum simulation cost?](../answers/algorithms-m-r.md#quantum-dephasing-threshold)

## Quantum-First-Return-Search

**Can a reversible process be searched for an earlier checkpoint with only forward calls?**

A coherent first-return operation permits a quadratic query saving in the number of checkpoints.

**Conditions and limits.** The process is an unknown permutation with a known checkpoint set and a bound on return times.

[Original source](https://github.com/GoGoKo699/Quantum-First-Return-Search/blob/75639821fdc744bec68052167139d40e2f9426c8/README.md#L3-L16) · [Project record](../projects/Quantum-First-Return-Search.json)

**Terminology** · checkpoint dynamics · forward calls

## Quantum-Fluid-Flux-Readout

**Does reading every cell address increase the copy cost of estimating fluid flux?**

Full address measurement increases the optimal exponent in cell count from one half to three quarters. Partial address coherence avoids the penalty.

**Conditions and limits.** The reference amplitude is the inverse fourth root of cell count and the normalized flux error is fixed and small.

[Original source](https://github.com/GoGoKo699/Quantum-Fluid-Flux-Readout/blob/6fbca1b70a7c820d4fc409ffcb1eeb24caab1f5a/README.md#L3-L11) · [Project record](../projects/Quantum-Fluid-Flux-Readout.json)

**Terminology** · instantaneous flux · velocity field

**Open at this revision.** [Can measurements on separate copies achieve the collective copy complexity throughout the high-precision regime for instantaneous flux estimation?](https://github.com/GoGoKo699/Quantum-Fluid-Flux-Readout/blob/6fbca1b70a7c820d4fc409ffcb1eeb24caab1f5a/README.md#L23-L31)

## Quantum-Gauge-Reconstruction

**Can a gauge simulation retain locality without storing the electric field throughout?**

Reconstructing fields for each block and reversibly erasing them keeps near-linear spacetime gate scaling with only polylogarithmic extra serial storage.

**Conditions and limits.** An open one-dimensional Schwinger chain makes electric fields prefix sums of matter charges.

[Original source](https://github.com/GoGoKo699/Quantum-Gauge-Reconstruction/blob/656740cb1eae3d136e0f474a445d5c973c8eb286/README.md#L3-L5) · [Project record](../projects/Quantum-Gauge-Reconstruction.json)

**Terminology** · Gauss law · lattice field simulation

## Quantum-Group-Escape

**How do cancellations affect the cost of simulating random-unitary noise?**

The optimal full diamond error is twice the probability that the shortest word for a sampled endpoint exceeds the query cap.

**Conditions and limits.** The finite group and endpoint law are known. Only the unitary representation requires oracle calls.

[Original source](https://github.com/GoGoKo699/Quantum-Group-Escape/blob/116ba5fcdeee44c1df9357c9512476d2c58f5522/README.md#L3-L15) · [Project record](../projects/Quantum-Group-Escape.json)

**Terminology** · random unitary noise · word distance

## Quantum-Hadamard-Powers

**How much does reversible access help when squaring unknown quantum amplitudes?**

The reversible construction takes at most order N to the one-third power in dimension N. Ordinary forward calls require square-root order in the worst case.

**Conditions and limits.** The output is the normalized amplitude square of a pure state at fixed trace error.

[Original source](https://github.com/GoGoKo699/Quantum-Hadamard-Powers/blob/601cbc3d30992bae22b44d176e129b51fdd5388e/README.md#L3-L3) · [Project record](../projects/Quantum-Hadamard-Powers.json)

**Terminology** · copy access

**References and methods used** · [How many copies suffice to square quantum amplitudes while preserving doubled phases?](../answers/algorithms-m-r.md#quantum-coherent-collisions)

**Referenced by** · [How many copies suffice to square quantum amplitudes while preserving doubled phases?](../answers/algorithms-m-r.md#quantum-coherent-collisions)

## Quantum-Hamming-Weight-Query-Depth

**Does counting after two flagged query losses need protected quantum storage?**

With ⌊3n/5⌋ simultaneous calls, storing checksums in the cyclic order of triples attains the optimal limiting success 0.771137464 for weight and 0.761566885 for the string. No protected register crosses the layer.

**Conditions and limits.** Any two complete ports vanish before decoding. The receiver learns their positions. The guarantee concerns worst-case oracle success and leaves coherent preparation, routing and decoding costs separate.

[Original source](https://github.com/GoGoKo699/Quantum-Hamming-Weight-Query-Depth/blob/58c18b3deeeb76359817b6adcbc5a7a3cfa01499/README.md#L28-L34) · [Project record](../projects/Quantum-Hamming-Weight-Query-Depth.json)

**Terminology** · marked set size

**Open at this revision.** [For one intact layer of simultaneous queries, what is the optimal coefficient of the √n excess over n/2 calls for exact Hamming weight at fixed success above one half?](https://github.com/GoGoKo699/Quantum-Hamming-Weight-Query-Depth/blob/58c18b3deeeb76359817b6adcbc5a7a3cfa01499/README.md#L36-L47)

**Related questions**

- [What can parallel quantum queries recover after some oracle outputs are lost?](../routes/missing-oracle-outputs.md)

**References and methods used** · [How many simultaneous phase queries identify four marked items among thirty?](../answers/algorithms-m-r.md#quantum-parallel-marked-set)

**Referenced by** · [How many simultaneous phase queries identify four marked items among thirty?](../answers/algorithms-m-r.md#quantum-parallel-marked-set)

## Quantum-Heavy-Tail-Debiasing

**Can quantum sampling estimate a heavy-tailed vector mean without bias at near-optimal cost?**

Randomizing precision gives an unbiased estimator matching known query lower bounds up to logarithmic factors across dimensions and tail indices.

**Conditions and limits.** The sampling oracle is reusable and the bound charges expected query cost under a centered moment condition.

[Original source](https://github.com/GoGoKo699/Quantum-Heavy-Tail-Debiasing/blob/64f57ec5a80c4ee50d3b5fb2a1c4984f092e5e4e/README.md#L3-L35) · [Project record](../projects/Quantum-Heavy-Tail-Debiasing.json)

**Terminology** · heavy-tailed vectors · sine clock estimator · stochastic optimization · unbiased mean

**Open at this revision.** [What is the optimal dependence on dimension for convex stochastic optimization under the stated moment condition?](https://github.com/GoGoKo699/Quantum-Heavy-Tail-Debiasing/blob/64f57ec5a80c4ee50d3b5fb2a1c4984f092e5e4e/README.md#L75-L77)

**References and methods used** · [When does an exactly unbiased quantum mean estimator achieve uniform variance at most ε²?](../answers/algorithms-m-r.md#quantum-mean-variance-threshold)

**Referenced by** · [When does an exactly unbiased quantum mean estimator achieve uniform variance at most ε²?](../answers/algorithms-m-r.md#quantum-mean-variance-threshold)

## Quantum-Hidden-Cycle-Filters

**How fast can a quantum circuit simulate many steps of a hidden-cycle random walk?**

At fixed small error the query cost grows as the square root of step count until directed displacement dominates, then scales with displacement.

**Conditions and limits.** Coherent successor and predecessor access is available on a sufficiently large cycle and the target is a block encoding.

[Original source](https://github.com/GoGoKo699/Quantum-Hidden-Cycle-Filters/blob/cd9237e7f9c37372171dfa3f23f57ad679b0f7ba/README.md#L3-L9) · [Project record](../projects/Quantum-Hidden-Cycle-Filters.json)

**Terminology** · biased random walk · block encoding

## Quantum-Impurity-Feedback

**Can quantum simulation of a self-consistent impurity charge retain an advantage after feedback costs?**

A programmable two-mode family exhibits a conditional complexity separation. A quadratic bath with sufficiently limited interaction and feedback also admits an efficient classical regime.

**Conditions and limits.** The separation assumes unequal classical randomized and quantum polynomial-time classes and concerns growing inputs, without a demonstrated device crossover.

[Original source](https://github.com/GoGoKo699/Quantum-Impurity-Feedback/blob/e4922023dd4e4b63c63a952f2a1b054fe80e9f25/README.md#L3-L13) · [Project record](../projects/Quantum-Impurity-Feedback.json)

**Terminology** · charge dynamics · mean field

## Quantum-Inverse-Query-Tradeoff

**How much forward-query work can a few inverse unitary calls save?**

At the optimal boundary the sum of forward count, inverse count and their product scales as inverse squared amplitude threshold.

**Conditions and limits.** Testing distinguishes zero from a promised transition magnitude between known pure states. The matching converse requires sufficiently large dimension.

[Original source](https://github.com/GoGoKo699/Quantum-Inverse-Query-Tradeoff/blob/8c1b14f3291758d8b6816632b6e84f93bddce063/README.md#L3-L22) · [Project record](../projects/Quantum-Inverse-Query-Tradeoff.json)

**Terminology** · forbidden transition · transition is forbidden · unitary reversal

**Related questions**

- [Does the same tradeoff between forward calls and inverse calls apply to both of these unitary tests?](../comparisons/inverse-access.md)

## Quantum-Local-Correlation-Energy

**Can quantum estimation of a local correlation energy avoid normalization costs that grow with volume?**

An explicit compiler bounds operator and source normalizations independently of volume while accounting for preparation and scalar readout.

**Conditions and limits.** The result concerns linearized coupled-cluster energy in a nonuniform discrete-Poisson model. End-to-end quantum advantage remains unproven.

[Original source](https://github.com/GoGoKo699/Quantum-Local-Correlation-Energy/blob/82520095f93e8420e279761ec06d95c7205d9f69/README.md#L3-L9) · [Project record](../projects/Quantum-Local-Correlation-Energy.json)

**Terminology** · coupled cluster

## Quantum-Markov-Powering

**Does complete classical mixing after two steps ensure cheap coherent access to the squared chain?**

A full-support family uses one evaluation per clean step but needs square-root order in the injection domain size for the squared transition.

**Conditions and limits.** The construction uses a hidden injection with fourth-power codomain size and fixed error 0.001.

[Original source](https://github.com/GoGoKo699/Quantum-Markov-Powering/blob/b05b36d051ddc6406886f35640d177ed75d55fcc/README.md#L3-L12) · [Project record](../projects/Quantum-Markov-Powering.json)

**Terminology** · coherent sampling

## Quantum-Mean-Field-Dynamics

**Can quantum simulation learn an unknown mean-field feedback curve while estimating a final observable?**

Reconstructing the feedback moments gives a logical gate upper bound inverse linear in additive error up to logarithmic factors.

**Conditions and limits.** The diffusion matrix is constant, feedback uses finitely many moments and fixed parameters satisfy specified regularity and finite-precision conditions.

[Original source](https://github.com/GoGoKo699/Quantum-Mean-Field-Dynamics/blob/6ba632df5a6d8f7034776c0ef810c3980d6fc3f6/README.md#L5-L17) · [Project record](../projects/Quantum-Mean-Field-Dynamics.json)

**Terminology** · nonlinear diffusion

## Quantum-Mean-Replay

**Can limited replay of changing quantum samplers recover inverse-error mean estimation?**

At fixed probability scale, one call per sampler costs inverse squared error overall. Two allowed calls per sampler suffice for inverse-error scaling.

**Conditions and limits.** Exact inverse access is available inside each window, means agree within the stated tolerance and past sources cannot be revisited.

[Original source](https://github.com/GoGoKo699/Quantum-Mean-Replay/blob/4d4687ee917da7dc239ad279c33a8ef7b2d6643c/README.md#L3-L25) · [Project record](../projects/Quantum-Mean-Replay.json)

**Terminology** · anytime confidence

**References and methods used** · [What does phase estimation cost if every intermediate answer must stay valid?](../answers/algorithms-a-f.md#anytime-quantum-estimation)

**Referenced by** · [What does phase estimation cost if every intermediate answer must stay valid?](../answers/algorithms-a-f.md#anytime-quantum-estimation)

## Quantum-Mean-Variance-Threshold

**When does an exactly unbiased quantum mean estimator achieve uniform variance at most ε²?**

For a centered p-th absolute moment at most one and p strictly between 4/3 and 2, the optimal expected number of calls has order ε^(−p/(2p−2)). No uniform finite bound exists from just above one through 4/3.

**Conditions and limits.** Finite support without a common range bound. Preparations and inverses count, stopping time can be unbounded and value arithmetic and rotations are ideal.

[Original source](https://github.com/GoGoKo699/Quantum-Mean-Variance-Threshold/blob/674a95a5509d1ba90428b38ae9003039ea04a1eb/README.md#L3-L13) · [Project record](../projects/Quantum-Mean-Variance-Threshold.json)

**Terminology** · finite variance · heavy-tailed vectors · sine clock · sine clock estimator · unbiased quantum mean

**References and methods used** · [Can quantum sampling estimate a heavy-tailed vector mean without bias at near-optimal cost?](../answers/algorithms-m-r.md#quantum-heavy-tail-debiasing)

**Referenced by** · [Can quantum sampling estimate a heavy-tailed vector mean without bias at near-optimal cost?](../answers/algorithms-m-r.md#quantum-heavy-tail-debiasing)

## Quantum-Memory-Circuit-Cutting

**How do two laboratories’ memory reset schedules affect circuit cutting?**

Each complete reset at either laboratory splits the sequence. The optimal signed extent multiplies the interval costs, each twice its wire dimension product minus one.

**Conditions and limits.** For identity wires, each reset breaks entanglement and arbitrary adaptive classical communication is allowed.

[Original source](https://github.com/GoGoKo699/Quantum-Memory-Circuit-Cutting/blob/458ed6eb28f992aee32ce68791049aea5122b726/README.md#L13-L21) · [Project record](../projects/Quantum-Memory-Circuit-Cutting.json)

**Terminology** · quantum circuit cutting

**References and methods used** · [Learning under correlated quantum noise](../answers/learning-g-l.md#lwe-noise-geometry)

**Referenced by** · [Learning under correlated quantum noise](../answers/learning-g-l.md#lwe-noise-geometry)

## Quantum-Oracle-Noise-Rank

**Can a Boolean query remain coherent under strong address-register noise?**

Simulation needs at most quadratic dependence on channel Kraus rank and logarithmic dependence on inverse diamond error.

**Conditions and limits.** The known memoryless noise follows the query, is independent of the function and leaves response and workspace protected.

[Original source](https://github.com/GoGoKo699/Quantum-Oracle-Noise-Rank/blob/06d3607e87a48b4f9bb908c967005b945b0e2be3/README.md#L3-L3) · [Project record](../projects/Quantum-Oracle-Noise-Rank.json)

**Terminology** · Kraus rank

## Quantum-Parallel-Marked-Set

**How many simultaneous phase queries identify four marked items among thirty?**

Fourteen calls in a single round are necessary and sufficient.

**Conditions and limits.** The marked count is known, every port reaches the receiver and the complete set must be reported exactly.

[Original source](https://github.com/GoGoKo699/Quantum-Parallel-Marked-Set/blob/43f8d9a8b2b87102b98a7d341db0b746bcf5ac07/README.md#L3-L17) · [Project record](../projects/Quantum-Parallel-Marked-Set.json)

**Terminology** · marked set size

**Open at this revision.** [With five addresses and three parallel calls, does a protected qubit suffice for exact classical identification of one marked address after one flagged port loss?](https://github.com/GoGoKo699/Quantum-Parallel-Marked-Set/blob/43f8d9a8b2b87102b98a7d341db0b746bcf5ac07/README.md#L68-L74)

**Related questions**

- [What can parallel quantum queries recover after some oracle outputs are lost?](../routes/missing-oracle-outputs.md)

**References and methods used** · [Does counting after two flagged query losses need protected quantum storage?](../answers/algorithms-m-r.md#quantum-hamming-weight-query-depth) · [Can a quantum program retain an unknown phase gate after probe losses?](../answers/storage-m-r.md#quantum-phase-gate-erasure)

**Referenced by** · [Does counting after two flagged query losses need protected quantum storage?](../answers/algorithms-m-r.md#quantum-hamming-weight-query-depth) · [Can a quantum program retain an unknown phase gate after probe losses?](../answers/storage-m-r.md#quantum-phase-gate-erasure)

## Quantum-Parity-Correlated-Search

**Can quantum search retain a speedup when every partial view of the faults looks independent?**

If block length is fixed and the full-block parity is known, the query cost stays proportional to the square root of search size despite 50 percent omissions.

**Conditions and limits.** Independent fault blocks contain at least three calls each and the oracle marks zero or one address.

[Original source](https://github.com/GoGoKo699/Quantum-Parity-Correlated-Search/blob/2f496e9a2c93cc698aa90c1c571628ee98fd0c96/README.md#L3-L9) · [Project record](../projects/Quantum-Parity-Correlated-Search.json)

**Terminology** · Grover search

## Quantum-Polynomial-Dilation-Workspace

**How large a phase bank implements a prescribed analytic polynomial of a nonnormal contraction?**

A coherent sample of phases logarithmic in matrix dimension suffices at fixed accuracy and confidence.

**Conditions and limits.** The exact block encoding and polynomial are fixed. The polynomial is bounded by one on the closed unit disk.

[Original source](https://github.com/GoGoKo699/Quantum-Polynomial-Dilation-Workspace/blob/c31cb23a05806a38e208f0092a441b1bf1d76bfb/README.md#L7-L40) · [Project record](../projects/Quantum-Polynomial-Dilation-Workspace.json)

**Terminology** · block encoding

**Open at this revision.** [For a nonzero contraction, how does the minimum dimension of a scalar-uniform approximate dilation depend on defect, polynomial degree and accuracy?](https://github.com/GoGoKo699/Quantum-Polynomial-Dilation-Workspace/blob/c31cb23a05806a38e208f0092a441b1bf1d76bfb/README.md#L86-L88)

## Quantum-Postselection-Reflection

**What is the query cost of reflecting about an entire accepted subspace?**

At fixed rank the optimal expected cost is inverse in the smallest nonzero singular value of the accepted source map.

**Conditions and limits.** The source is reversible and the accepted map has full column rank on the known input subspace. The algorithm need not know the singular value.

[Original source](https://github.com/GoGoKo699/Quantum-Postselection-Reflection/blob/590af2486a83cdd8e775d4b7d11e5e4f29f62b0d/README.md#L3-L9) · [Project record](../projects/Quantum-Postselection-Reflection.json)

**Terminology** · acceptance projector

## Quantum-Program-Composition

**How many quantum programs are needed to compose two unknown operations?**

The product of the copy budgets must scale as dimension squared. Balanced supplies require linear copies of each program.

**Conditions and limits.** Inputs and output are Choi states of arbitrary unitaries at fixed error. No classical descriptions or unitary queries are supplied.

[Original source](https://github.com/GoGoKo699/Quantum-Program-Composition/blob/8ba036e281e4f021675367f5ec3563608a44613c/README.md#L3-L13) · [Project record](../projects/Quantum-Program-Composition.json)

**Terminology** · quantum program states

**References and methods used** · [How many copies are needed to prepare a canonical purification when the spectrum is known?](../answers/algorithms-a-f.md#canonical-purification-cost) · [How much entanglement can extra copies save in teleportation without a receiver correction?](../answers/communication-m-r.md#quantum-multicopy-teleportation)

**Referenced by** · [How many copies are needed to prepare a canonical purification when the spectrum is known?](../answers/algorithms-a-f.md#canonical-purification-cost) · [How much entanglement can extra copies save in teleportation without a receiver correction?](../answers/communication-m-r.md#quantum-multicopy-teleportation)

## Quantum-Recurrence-Query-Depth

**How much query depth reveals recurrence of an uncalibrated quantum evolution?**

Two serial calls decide exactly, while simultaneous calls require a number linear in dimension for constant worst-case error.

**Conditions and limits.** A fixed unknown eigenbasis has balanced second or fourth roots of unity as eigenvalues up to common phase.

[Original source](https://github.com/GoGoKo699/Quantum-Recurrence-Query-Depth/blob/4746f5d8167f43b285fc060175e73731b5b36cd3/README.md#L3-L7) · [Project record](../projects/Quantum-Recurrence-Query-Depth.json)

**Terminology** · unitary recurrence

**Open at this revision.** [In dimension eight, do three retained coherent levels suffice to distinguish the two recurrence promises with two forward calls and worst-case success at least two thirds?](https://github.com/GoGoKo699/Quantum-Recurrence-Query-Depth/blob/4746f5d8167f43b285fc060175e73731b5b36cd3/README.md#L36-L51)

**Related questions**

- [Which channel tasks benefit from keeping quantum information between calls?](../comparisons/block-kraus-purity-models.md)

**References and methods used** · [How much can coherent blocks reduce the query cost of quantum process tomography?](../answers/learning-a-f.md#coherent-block-process-tomography) · [How many periods distinguish independent eigenphases from circular-unitary correlations?](../answers/learning-a-f.md#floquet-spectrum-readout) · [How well can two sequential gate calls detect an inverse pair when coherent memory is limited?](../answers/learning-m-r.md#quantum-echo-memory-cost)

**Referenced by** · [How much can coherent blocks reduce the query cost of quantum process tomography?](../answers/learning-a-f.md#coherent-block-process-tomography) · [How many periods distinguish independent eigenphases from circular-unitary correlations?](../answers/learning-a-f.md#floquet-spectrum-readout) · [How well can two sequential gate calls detect an inverse pair when coherent memory is limited?](../answers/learning-m-r.md#quantum-echo-memory-cost)

## Quantum-Sample-Index-Erasure

**How many quantum examples recover the coherent image of an injective function?**

Reducing the best no-example error by any fixed fraction strictly between zero and one takes a number of copies proportional to the address count.

**Conditions and limits.** The range exceeds the address set. Each example coherently pairs addresses with values, and the target preserves coherence between distinct values.

[Original source](https://github.com/GoGoKo699/Quantum-Sample-Index-Erasure/blob/438bd34d67e7c50a29ae84e854896c63146aafbe/README.md#L3-L21) · [Project record](../projects/Quantum-Sample-Index-Erasure.json)

**Terminology** · quantum examples

**Open at this revision.** [For index erasure from copies of quantum examples of an injection, what is the sharp copy requirement as the allowed error tends to zero?](https://github.com/GoGoKo699/Quantum-Sample-Index-Erasure/blob/438bd34d67e7c50a29ae84e854896c63146aafbe/README.md#L92-L92)

## Quantum-Search-Memory-Laws

**How does switching speed affect search with an intermittently available oracle?**

Calls scale as the square root of the address count plus that count times the smaller of switch and stay probabilities. Elapsed time adds an inverse switching cost.

**Conditions and limits.** The stationary oracle is unavailable half the time. Idle slots advance the hidden process and at most one address is marked.

[Original source](https://github.com/GoGoKo699/Quantum-Search-Memory-Laws/blob/cb9cffdffbdf18bf6e2c75ff52236a09e4557c34/README.md#L3-L10) · [Project record](../projects/Quantum-Search-Memory-Laws.json)

**Terminology** · correlated faults

## Quantum-Search-Noise-Clocks

**How does the timing of flagged dephasing affect quantum search?**

The optimal call order is the address count times the mean event gap divided by the expected squared gap capped at the address count.

**Conditions and limits.** The stationary renewal clock has finite mean gap and hazard at least a positive constant divided by one plus age. Protected memory is available.

[Original source](https://github.com/GoGoKo699/Quantum-Search-Noise-Clocks/blob/a7e2a443458389233f3b7be96e39ec584886a75d/README.md#L3-L21) · [Project record](../projects/Quantum-Search-Noise-Clocks.json)

**Terminology** · noisy quantum search

**References and methods used** · [Can two address measurements with identical bank sizes yield different quantum search costs?](../answers/algorithms-a-f.md#coarse-dephasing-quantum-search)

**Referenced by** · [Can two address measurements with identical bank sizes yield different quantum search costs?](../answers/algorithms-a-f.md#coarse-dephasing-quantum-search)

## Quantum-Simplex-Estimation

**Can quantum estimation return a valid probability vector without bias on every run?**

Every finite alphabet admits a simplex-valued estimator with the correct mean. For three outcomes, covariance falls inversely with squared query budget even for rare outcomes.

**Conditions and limits.** The source circuit is reversible. Calls to both the circuit and its inverse count.

[Original source](https://github.com/GoGoKo699/Quantum-Simplex-Estimation/blob/cddedf830610e9b8e170b9711d84e10e01537d8b/README.md#L3-L7) · [Project record](../projects/Quantum-Simplex-Estimation.json)

**Terminology** · unbiased estimators

**References and methods used** · [Can quantum amplitude estimation be unbiased and always report a valid probability?](../answers/algorithms-a-f.md#bounded-unbiased-amplitude-estimation)

**Referenced by** · [Can quantum amplitude estimation be unbiased and always report a valid probability?](../answers/algorithms-a-f.md#bounded-unbiased-amplitude-estimation)

## Quantum-Spanning-Tree-Preparation

**Can a quantum circuit prepare weighted spanning trees coherently from local graph queries?**

Up to logarithmic factors, the query bound is the vertex count times the square root of the ratio of weight contrast to normalized gap.

**Conditions and limits.** It needs a connected simple graph, positive weights, coherent sorted adjacency access and bounds on weight range and normalized gap.

[Original source](https://github.com/GoGoKo699/Quantum-Spanning-Tree-Preparation/blob/5b87340fcfc501129c42b12f34ab7563b4ca9490/README.md#L3-L13) · [Project record](../projects/Quantum-Spanning-Tree-Preparation.json)

**Terminology** · weighted graph

## Quantum-Spectral-Handedness

**Can a known spectrum reveal whether a device implements a unitary or its inverse?**

For qutrits one call cannot beat guessing. Two causal calls outperform parallel calls when the cube of the special-unitary trace has a nonzero imaginary part.

**Conditions and limits.** The eigenbasis is hidden and fixed, priors are equal and the spectrum is known up to global phase.

[Original source](https://github.com/GoGoKo699/Quantum-Spectral-Handedness/blob/db230e2bc3693095f89f041cb7d3ef5e0813bdf5/README.md#L3-L21) · [Project record](../projects/Quantum-Spectral-Handedness.json)

**Terminology** · orthogonal transformations

**References and methods used** · [How much orientation information survives sequential calls to a real gate with limited quantum memory?](../answers/learning-m-r.md#quantum-orientation-test)

**Referenced by** · [How much orientation information survives sequential calls to a real gate with limited quantum memory?](../answers/learning-m-r.md#quantum-orientation-test)

## Quantum-Spectral-Readout

**Can independent source copies reveal the full energy distribution without a preparation oracle?**

Repeated phase measurements at several resolutions recover a classical law within the requested Wasserstein error with probability at least two thirds.

**Conditions and limits.** The Hamiltonian has norm at most one. The source can be mixed and coherent across energies.

[Original source](https://github.com/GoGoKo699/Quantum-Spectral-Readout/blob/5931d66c3281bdbe0ed34267e93dfffdc883201e/README.md#L3-L15) · [Project record](../projects/Quantum-Spectral-Readout.json)

**Terminology** · energy distribution

## Quantum-Spectral-Shift-Counting

**Can a quantum algorithm detect spectral crossings without scaling with the full matrix size?**

For a positive update, detecting a crossing takes queries proportional to the square root of update rank divided by the endpoint gap, up to logarithmic factors.

**Conditions and limits.** The algorithm has controlled normalized block encodings of the initial Hermitian matrix and the update factors.

[Original source](https://github.com/GoGoKo699/Quantum-Spectral-Shift-Counting/blob/99dd743834dbda0b1f50f5273f54593f7fa09b02/README.md#L3-L11) · [Project record](../projects/Quantum-Spectral-Shift-Counting.json)

**Terminology** · eigenvalue crossings

## Quantum-Stream-Flattening

**Can an uneven classical sample stream supply coherent quantum access?**

A single pass implements a coherent query using samples of order the reciprocal of the probability floor times the reciprocal of the allowed error.

**Conditions and limits.** Independent Boolean examples have a known positive lower bound on address probabilities. Every later query needs fresh samples.

[Original source](https://github.com/GoGoKo699/Quantum-Stream-Flattening/blob/178712d3bd71b21f9d46a18d17c1ca741a01cc90/README.md#L3-L11) · [Project record](../projects/Quantum-Stream-Flattening.json)

**Terminology** · oracle simulation

**Open at this revision.** [For an independent Boolean stream with unknown address probabilities bounded below by b, how does optimal sample cost depend on diamond error for one coherent oracle call?](https://github.com/GoGoKo699/Quantum-Stream-Flattening/blob/178712d3bd71b21f9d46a18d17c1ca741a01cc90/README.md#L5-L13)

## Quantum-Trajectory-Cloning-Cost

**Can a processor reproduce two copies of a measured trajectory with the original outcome probabilities?**

Repeated labels give an exact protocol costing one more expected source copy than the number of labels.

**Conditions and limits.** The labeled pure-state source has full support. The proposed separation between known and hidden probability assignments is unproved.

[Original source](https://github.com/GoGoKo699/Quantum-Trajectory-Cloning-Cost/blob/94798b20a91637dbbed6ddfb0b9d0dd92560040e/README.md#L3-L9) · [Project record](../projects/Quantum-Trajectory-Cloning-Cost.json)

**Terminology** · conditional outputs

**Open at this revision.** [Can a linear versus square-root copy separation be proved for reproducing two conditional trajectory outputs when the assignment of probabilities to labels is hidden versus known?](https://github.com/GoGoKo699/Quantum-Trajectory-Cloning-Cost/blob/94798b20a91637dbbed6ddfb0b9d0dd92560040e/README.md#L3-L9)
