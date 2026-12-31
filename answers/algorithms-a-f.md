# Algorithms, complexity and simulation — A-F

[All questions in this subject](../subjects/algorithms.md) · [All subjects](../README.md)

## Algebraic-Loop-Certificates

**Can another checker verify when a finite-state recurrence first hits a target?**

A certificate accounts for every time the recurrence visits the specified state.

**Conditions and limits.** The checker receives the problem independently. A target-hit summary alone does not establish general program safety.

[Original source](https://github.com/GoGoKo699/Algebraic-Loop-Certificates/blob/4384584147e54bec2fe8b46bf5ef9ea320f8db8a/README.md#L5-L16) · [Project record](../projects/Algebraic-Loop-Certificates.json)

**Terminology** · finite-state recurrence · reachability

## Anytime-Quantum-Estimation

**What does phase estimation cost if every intermediate answer must stay valid?**

At fixed confidence, the optimal simultaneous error radius scales as the double logarithm of the query budget divided by that budget.

**Conditions and limits.** One run commits to classical estimates. Inverse and controlled oracle calls count even with adaptive measurements and coherent memory.

[Original source](https://github.com/GoGoKo699/Anytime-Quantum-Estimation/blob/f78a5a295ee8737ef24a9f774108a327a6d83f8f/README.md#L3-L29) · [Project record](../projects/Anytime-Quantum-Estimation.json)

**Terminology** · anytime confidence

**References and methods used** · [Can limited replay of changing quantum samplers recover inverse-error mean estimation?](../answers/algorithms-m-r.md#quantum-mean-replay)

**Referenced by** · [Can limited replay of changing quantum samplers recover inverse-error mean estimation?](../answers/algorithms-m-r.md#quantum-mean-replay)

## Bounded-Unbiased-Amplitude-Estimation

**Can quantum amplitude estimation be unbiased and always report a valid probability?**

A sine clock and discrete sine transform give an estimate between zero and one with variance decreasing quadratically in coherent work.

**Conditions and limits.** The construction assumes an ideal circuit with access to a unitary sampler.

[Original source](https://github.com/GoGoKo699/Bounded-Unbiased-Amplitude-Estimation/blob/231feac78ac96e59fd95b4bb678fecea9652e6ab/README.md#L3-L12) · [Project record](../projects/Bounded-Unbiased-Amplitude-Estimation.json)

**Terminology** · unbiased estimators

**References and methods used** · [Can quantum estimation return a valid probability vector without bias on every run?](../answers/algorithms-m-r.md#quantum-simplex-estimation)

**Referenced by** · [Can quantum estimation return a valid probability vector without bias on every run?](../answers/algorithms-m-r.md#quantum-simplex-estimation)

## Canonical-Purification-Cost

**How many copies are needed to prepare a canonical purification when the spectrum is known?**

The optimal total copy count scales as the square root of the signal dimension at fixed nontrivial fidelity and success probability.

**Conditions and limits.** Independent copies of a rank-two state and its complex conjugate are available. The state equally mixes a known reference and an unknown orthogonal vector.

[Original source](https://github.com/GoGoKo699/Canonical-Purification-Cost/blob/fd3a10b4616f1f904618ec3c0cecf487c3d0ba5e/README.md#L3-L17) · [Project record](../projects/Canonical-Purification-Cost.json)

**Terminology** · quantum program states

**References and methods used** · [How much entanglement can extra copies save in teleportation without a receiver correction?](../answers/communication-m-r.md#quantum-multicopy-teleportation) · [How many quantum programs are needed to compose two unknown operations?](../answers/algorithms-m-r.md#quantum-program-composition)

**Referenced by** · [How much entanglement can extra copies save in teleportation without a receiver correction?](../answers/communication-m-r.md#quantum-multicopy-teleportation) · [How many quantum programs are needed to compose two unknown operations?](../answers/algorithms-m-r.md#quantum-program-composition)

## Clifford-Gradient-Alignment

**Can choosing a Clifford transformation to maximize an initial variational gradient be hard even for a simple ground state?**

The choice can be computationally hard for a commuting two-local Hamiltonian with a known product ground state.

**Conditions and limits.** The Clifford preserves a computational-basis reference. The objective sums squared initial energy derivatives of a fixed shallow circuit.

[Original source](https://github.com/GoGoKo699/Clifford-Gradient-Alignment/blob/d2dd3f6b319d806e6925caff6a4d50595e73f58e/README.md#L3-L13) · [Project record](../projects/Clifford-Gradient-Alignment.json)

**Terminology** · Hamiltonian preconditioning · variational circuit

## Coarse-Dephasing-Quantum-Search

**Can two address measurements with identical bank sizes yield different quantum search costs?**

Keeping the finest measurement in a fixed region permits square-root search in an example where relocating it randomly costs order N to the three-quarters power. The resulting factor N to the one-quarter power is maximal for matching cell sizes.

**Conditions and limits.** At most one address is marked. Each call uses the bit oracle and then a fresh independent cut of a known address tree. The lower bound allows the complete classical report after each call.

[Original source](https://github.com/GoGoKo699/Coarse-Dephasing-Quantum-Search/blob/7bb76b933cf003f769cfc06cc62d84705efd9218/README.md#L3-L16) · [Project record](../projects/Coarse-Dephasing-Quantum-Search.json)

**Terminology** · noisy quantum search

**References and methods used** · [Does learning redraw times help quantum search at one surprise stop?](../answers/algorithms-m-r.md#moving-target-quantum-search) · [How does the timing of flagged dephasing affect quantum search?](../answers/algorithms-m-r.md#quantum-search-noise-clocks)

**Referenced by** · [Does learning redraw times help quantum search at one surprise stop?](../answers/algorithms-m-r.md#moving-target-quantum-search) · [How does the timing of flagged dephasing affect quantum search?](../answers/algorithms-m-r.md#quantum-search-noise-clocks)

## Collective-Quantum-Programming

**How many copies of a flat-rank program state implement one unknown reflection?**

The optimal specimen count grows quadratically with projector rank and inversely with the allowed error.

**Conditions and limits.** The normalized projector has nonzero rank below the full dimension. The operation is deterministic and uses the unhalved diamond norm, with error at most one eighth.

[Original source](https://github.com/GoGoKo699/Collective-Quantum-Programming/blob/0f91ee9ec51932b400f5a471922d6635ed6b58ef/README.md#L3-L29) · [Project record](../projects/Collective-Quantum-Programming.json)

**Terminology** · program return · quantum classifiers · reusable reflection

**References and methods used** · [How does mixture rank affect the benefit of keeping quantum training examples coherent?](../answers/learning-m-r.md#quantum-classification-rank-limits) · [How many contaminated training specimens identify a clean quantum source?](../answers/learning-m-r.md#quantum-training-contamination)

**Referenced by** · [How does mixture rank affect the benefit of keeping quantum training examples coherent?](../answers/learning-m-r.md#quantum-classification-rank-limits) · [How many contaminated training specimens identify a clean quantum source?](../answers/learning-m-r.md#quantum-training-contamination)

## Compact-Spin-Pauli-Locality

**Can compact spin encodings reduce the Pauli weight of transverse generators?**

At small fixed error the reflected Gray encoding reduces the first transverse axis to square-root weight in the qubit count, but the second still requires full weight.

**Conditions and limits.** The spin occupies every basis state. The comparison uses normalized generators and operator-norm error.

[Original source](https://github.com/GoGoKo699/Compact-Spin-Pauli-Locality/blob/4b023c44c217eedbd1d7aad667b0c49fe5a55ee9/README.md#L3-L12) · [Project record](../projects/Compact-Spin-Pauli-Locality.json)

**Terminology** · Gray code · operator sparsity

## Entropy-Controlled-Quantum-Simulation

**How does removing entropy affect the cost of simulating noisy evolution?**

A bounded entropy-removal budget gives square-root query growth in exposure time. A budget proportional to exposure time gives linear growth.

**Conditions and limits.** The two-qubit target uses one unknown Hermitian reflection and known intervening controls. Each control is charged by its maximum entropy decrease at fixed simulation accuracy.

[Original source](https://github.com/GoGoKo699/Entropy-Controlled-Quantum-Simulation/blob/51f7d4bc586796d9f2de52e2e98770874bec734a/README.md#L3-L29) · [Project record](../projects/Entropy-Controlled-Quantum-Simulation.json)

**Terminology** · entropy removal · noise simulation

## Fermionic-Configuration-Limits

**Can a state be easy to prepare yet need exponentially many Gaussian configurations?**

A local fermion model has a constant-depth ground-state preparation, yet every state below a fixed energy-density threshold needs an exponentially long global Gaussian expansion.

**Conditions and limits.** The obstruction allows independently optimized nonorthogonal terms. It concerns linear expansions and permits compact descriptions in other formats.

[Original source](https://github.com/GoGoKo699/Fermionic-Configuration-Limits/blob/c152fae7a895c555e529f4f08eebe78af200d515/README.md#L3-L12) · [Project record](../projects/Fermionic-Configuration-Limits.json)

**Terminology** · configuration expansion · correlated pairs

## Fixed-Order-Quantum-Switch

**How well can a fixed query order simulate a coherent quantum switch?**

The optimal worst-case half-diamond error equals the error of learning the first channel for later use with the same call budget.

**Conditions and limits.** All queries to the early channel finish before one call to the arbitrary late channel. The early channel can belong to any promised family.

[Original source](https://github.com/GoGoKo699/Fixed-Order-Quantum-Switch/blob/189c50470142bda1aa088416906dd19fb98db347/README.md#L3-L13) · [Project record](../projects/Fixed-Order-Quantum-Switch.json)

**Terminology** · causal order · channel learning

## Forward-Only-Oracle-Phase-Cleaning

**How many forward calls remove a static address phase from a coherent bit query?**

For fixed interaction degree, the optimal call count scales as the address length raised to half the degree rounded down. This holds both exactly and at half-diamond error 1/64.

**Conditions and limits.** Unknown diagonal phases follow each call. Inverse calls, phase calibration and free controlled queries are unavailable.

[Original source](https://github.com/GoGoKo699/Forward-Only-Oracle-Phase-Cleaning/blob/9030e4dc7fa76d5396b276a37e4dc6d67a0f998f/README.md#L3-L13) · [Project record](../projects/Forward-Only-Oracle-Phase-Cleaning.json)

**Terminology** · phase oracle

**References and methods used** · [How do forward and inverse queries trade off when a marked phase is unknown?](../answers/algorithms-m-r.md#phase-uncertain-search-tradeoff)

**Referenced by** · [How do forward and inverse queries trade off when a marked phase is unknown?](../answers/algorithms-m-r.md#phase-uncertain-search-tradeoff)

## Forward-Only-Quantum-Discrimination

**Can a weak unitary transition be detected without reversing the unknown process?**

A fixed pair of controls attains optimal forward query cost inversely proportional to transition strength, independent of dimension.

**Conditions and limits.** The unitary has a promised column and is within 0.01 of identity in operator norm.

[Original source](https://github.com/GoGoKo699/Forward-Only-Quantum-Discrimination/blob/8d9f181627c45623194fafe16a809b006b62aec6/README.md#L3-L10) · [Project record](../projects/Forward-Only-Quantum-Discrimination.json)

**Terminology** · near identity · weak transition

## Forward-Only-Trace-Estimation

**Can forward calls alone estimate the magnitude of a normalized unitary trace?**

One algorithm uses at most a constant times the smaller of inverse squared error and square-root dimension divided by error.

**Conditions and limits.** A fixed unitary of known dimension is available without inverse or controlled calls. The bound guarantees success of at least two thirds.

[Original source](https://github.com/GoGoKo699/Forward-Only-Trace-Estimation/blob/21c0bd1643bba662f6200ead80e7a5245707fcb1/README.md#L3-L22) · [Project record](../projects/Forward-Only-Trace-Estimation.json)

**Terminology** · inverse-free estimation · spectral statistics

**Open at this revision.** [For forward-only trace estimation at intermediate precision, what is the optimal dependence of the query count on dimension?](https://github.com/GoGoKo699/Forward-Only-Trace-Estimation/blob/21c0bd1643bba662f6200ead80e7a5245707fcb1/README.md#L36-L40)
