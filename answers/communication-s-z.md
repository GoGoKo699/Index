# Communication and entanglement — S-Z

[All questions in this subject](../subjects/communication.md) · [All subjects](../README.md)

## Sequential-Bell-Limits

**Can many successive observers maintain strong Bell violations with the same partner?**

Arbitrarily many observers can each violate CHSH, but the weakest violation must fall exponentially in their number.

**Conditions and limits.** Alice uses one fixed pair of binary measurements. Settings are fresh, independent and uniform, every trial counts and forward memory is unrestricted.

[Original source](https://github.com/GoGoKo699/Sequential-Bell-Limits/blob/bd0319d4c3e07393af8ff98577aa3e2365d6f0e8/README.md#L3-L7) · [Project record](../projects/Sequential-Bell-Limits.json)

**Terminology** · CHSH sharing

## Shareable-Remote-State-Preparation

**Can a shareable state support remote preparation when one-way Bell distillation fails?**

Yes. Two interchangeable slots cost log₂ 3 forward bits per pure qubit at vanishing error. With r slots in dimension d, whole-word trace error ε gives the rate log₂ binom(d+m−1,m) with m = ceil(r(1−ε)).

**Conditions and limits.** The sender knows the target state. Only one receiver needs to be present.

[Original source](https://github.com/GoGoKo699/Shareable-Remote-State-Preparation/blob/484974ecb946b3714467e130ccbd851dc3614de1/README.md#L3-L15) · [Project record](../projects/Shareable-Remote-State-Preparation.json)

**Terminology** · extendible entanglement · fixed-error staircase · symmetric extension · whole-word error

## Shuffled-Qubit-Purity-Threshold

**How much clean input is needed to preserve entanglement after random permutation and half loss?**

The critical fraction is about 8.17042%. Yield vanishes at the boundary, while 9% clean qubits and joint encoding keep it bounded away from zero.

**Conditions and limits.** Each batch loses exactly half its carriers. The yield counts ebits per supplied batch as batch size grows.

[Original source](https://github.com/GoGoKo699/Shuffled-Qubit-Purity-Threshold/blob/2272f1209c7e2bbdbc6672677ae0f025d13ede3a/README.md#L3-L7) · [Project record](../projects/Shuffled-Qubit-Purity-Threshold.json)

**Terminology** · Bell halves · clean qubits · hidden permutation · loss of correspondence

**Open at this revision.** [What is the exact positive distillation rate above the clean-qubit threshold with phase-flip probability 1/8 and unflagged replacement probability 1/5?](https://github.com/GoGoKo699/Shuffled-Qubit-Purity-Threshold/blob/2272f1209c7e2bbdbc6672677ae0f025d13ede3a/README.md#L9-L13)

**Related questions**

- [When does retaining the slot labels let the yield grow with the batch size?](../comparisons/shuffled-spin-purity.md)

**References and methods used** · [Can two laboratories distill entanglement after losing the pairing labels?](../answers/communication-a-f.md#anonymous-bell-distillation) · [Can partially entangled pairs outperform Bell pairs when the receiver loses position labels?](../answers/communication-m-r.md#partial-shuffle-entanglement)

**Referenced by** · [Can two laboratories distill entanglement after losing the pairing labels?](../answers/communication-a-f.md#anonymous-bell-distillation) · [Can partially entangled pairs outperform Bell pairs when the receiver loses position labels?](../answers/communication-m-r.md#partial-shuffle-entanglement)

## Single-Particle-Bell-Relay

**How many single-particle Bell pairs per edge deliver one exact pair along a line?**

At 90% success the required width grows linearly in link count and the total number of supplied pairs grows quadratically. At any fixed success target the leading width follows from the overlap of a wrapped Gaussian with its unit translate.

**Conditions and limits.** Local operations conserve particle number. The links use a consistent phase convention with no independent phase standard.

[Original source](https://github.com/GoGoKo699/Single-Particle-Bell-Relay/blob/e6cd750e4c76697abe494a78b051a454e94751a6/README.md#L3-L11) · [Project record](../projects/Single-Particle-Bell-Relay.json)

**Terminology** · critical random graph · line relay · link width · number superselection · phase coherence · relay charge · single-particle entanglement · two-leaf routing · wrapped Gaussian

**Related questions**

- [Does recovering extensive entanglement in a random graph settle routing between two leaves?](../comparisons/leaf-bell-routing.md)

**References and methods used** · [When can two banks recover linearly many Bell pairs after losing all vertex phases?](../answers/communication-m-r.md#photon-entanglement-percolation)

**Referenced by** · [When can two banks recover linearly many Bell pairs after losing all vertex phases?](../answers/communication-m-r.md#photon-entanglement-percolation)

## Single-Particle-CHSH-Cost

**How expensive is restricting a Bell test to separable phase references?**

A hard cap on total reference number makes the leading CHSH deficit eight times that of the unrestricted optimum. With a mean budget the ratio falls to about 1.535.

**Conditions and limits.** One reference mode per site, local number conservation, settings that may depend on the number sector and no rejected trials. The ideal signal benchmark is 2√2.

[Original source](https://github.com/GoGoKo699/Single-Particle-CHSH-Cost/blob/c3630e49c3a1080c1663e86f864f53c283be3269/README.md#L3-L9) · [Project record](../projects/Single-Particle-CHSH-Cost.json)

**Terminology** · number-sector measurements · phase reference · single-particle interference

## Stabilizer-Bell-Copy-Cost

**How many copies of a distributed stabilizer state recover one exact Bell pair?**

The minimum is half the least binary rank of an alternating matrix meeting the terminal commutation constraints. Every feasible instance has a deterministic protocol.

**Conditions and limits.** Stations process a known mixed stabilizer state with local Clifford gates, Pauli measurements and classical communication.

[Original source](https://github.com/GoGoKo699/Stabilizer-Bell-Copy-Cost/blob/0b127733b38b53f03de4746bca06ba8383be4cc7/README.md#L3-L11) · [Project record](../projects/Stabilizer-Bell-Copy-Cost.json)

**Terminology** · Bell distillation

## Streaming-Phase-Reference-Readout

**How much charge range lets streaming phase readout match a joint measurement?**

For a constant unknown phase the exact retained span equals the initial token span plus the word length minus one. With initial span of order √n and sufficient memory, whole-word success stays nonvanishing under independent Gaussian phase steps exactly when their variance times n² stays bounded.

**Conditions and limits.** Independent uniform bits arrive in equatorial qubits with an aligned token and unknown phase. Every sign must be reported immediately and the entire word must be correct.

[Original source](https://github.com/GoGoKo699/Streaming-Phase-Reference-Readout/blob/9481617f2530c9ce331224cafe3f4a73d2c930d7/README.md#L3-L44) · [Project record](../projects/Streaming-Phase-Reference-Readout.json)

**Terminology** · cube root charge span · finite phase standard · sequential sign readout

**Related questions**

- [How expensive is it to return a quantum phase reference after a measurement?](../routes/returning-a-reference.md)
- [How much charge range is needed to read a stream without errors and return the phase token at the end?](../methods/conclusive-charge-allocation.md)
- [How much charge must a receiver retain if it can restore the phase token at the end of a word?](../comparisons/terminal-reference-return.md)

**References and methods used** · [Can a finite phase reference return intact after a binary phase measurement?](../answers/communication-m-r.md#quantum-heralded-phase-reference) · [How much phase reference must a bath detector bring to recover quadratic sensitivity?](../answers/sensing-s-z.md#thermal-output-phase-recovery)

**Referenced by** · [Can a finite phase reference return intact after a binary phase measurement?](../answers/communication-m-r.md#quantum-heralded-phase-reference) · [How much phase reference must a bath detector bring to recover quadratic sensitivity?](../answers/sensing-s-z.md#thermal-output-phase-recovery)

## Subset-states

**How does support size affect entanglement in a uniform positive superposition?**

One basis label and the entire basis both give product states. Random intermediate supports can be highly entangled, with exact finite formulas for average purity.

**Conditions and limits.** Supports have fixed cardinality. The asymptotic location of the von Neumann entropy maximum remains unresolved in the source.

[Original source](https://github.com/GoGoKo699/Subset-states/blob/d3729b4d4c5e6f4441da469d626c2d998500cfb8/README.md#L3-L11) · [Project record](../projects/Subset-states.json)

**Related paper** · [Arithmetic sequences as quantum states](https://arxiv.org/abs/2501.06292v1) · arXiv 2501.06292v1 · [10.48550/arXiv.2501.06292](https://doi.org/10.48550/arXiv.2501.06292) · [Publication details in the source](https://github.com/GoGoKo699/Subset-states/blob/d3729b4d4c5e6f4441da469d626c2d998500cfb8/README.md#L7-L73)

**Terminology** · fixed-cardinality supports · purity formulas · random subset states · random support

**Open at this revision.** [For random fixed-cardinality supports with equal positive amplitudes, at what support size does bipartite von Neumann entropy peak asymptotically?](https://github.com/GoGoKo699/Subset-states/blob/d3729b4d4c5e6f4441da469d626c2d998500cfb8/README.md#L3-L5)

## Superradiant-Pulse-Entanglement

**How much reference light unlocks entanglement between the early and late parts of a Dicke burst?**

For N emitted photons, local references with shaped number distributions cost order N photons in total. Coherent beams cost order N² for the same objective.

**Conditions and limits.** The target is an exact maximally entangled pair of rank proportional to N with success bounded away from zero. The split is inside a lossless single-channel burst. Local operations conserve number.

[Original source](https://github.com/GoGoKo699/Superradiant-Pulse-Entanglement/blob/537809ccadb75ef13220d5868a00786ee5d53aaf/README.md#L3-L12) · [Project record](../projects/Superradiant-Pulse-Entanglement.json)

**Terminology** · Dicke burst · local phase references · photon-number superselection

## SWAP-Measurement-Feedback

**Can two laboratories measure SWAP using a state unable to teleport either input?**

An explicit resource permits an exact measurement with one reverse bit per input qubit. Without feedback the pure-state requirement coincides with exact teleportation.

**Conditions and limits.** Each input has at least two qubits. The task returns one sign with the correct distribution on arbitrary joint inputs and may discard the registers.

[Original source](https://github.com/GoGoKo699/SWAP-Measurement-Feedback/blob/65d482d7abe7f57ff080ccac902cb3ef9ef7f4b2/README.md#L3-L19) · [Project record](../projects/SWAP-Measurement-Feedback.json)

**Terminology** · distributed measurement · reply bit · SWAP search

**References and methods used** · [Can one reply bit reduce the entanglement cost of detecting an antisymmetric pair?](../answers/communication-a-f.md#distributed-swap-search)

**Referenced by** · [Can one reply bit reduce the entanglement cost of detecting an antisymmetric pair?](../answers/communication-a-f.md#distributed-swap-search)

## Thermal-Cluster-Entanglement

**Can postselection extend the distance over which a thermal tree localizes entanglement?**

No. For n vertices on the connecting path, a and b the two rounded halves of n, and t = tanh(βJ), the best branch and best average both give max(0,tᵃ+tᵇ+tⁿ−1)/2.

**Conditions and limits.** One copy, separate laboratories and uniform coupling J. With unequal couplings, changing the measurement basis can restore entanglement.

[Original source](https://github.com/GoGoKo699/Thermal-Cluster-Entanglement/blob/dbbe5e931805c79eb78c731e3eabf03cee0afcfc/README.md#L3-L29) · [Project record](../projects/Thermal-Cluster-Entanglement.json)

**Terminology** · concurrence · Pauli measurements · thermal graph states

## Thermal-Spin-Dimer-Entanglement

**How much relative entropy of entanglement survives when a spin dimer grows hotter with its spin?**

At fixed positive c=T/S the limit in nats is c−1−ln c below one and zero from one onward. The value survives regularization and enlargement to comparison states with positive partial transpose.

**Conditions and limits.** The two spins interact antiferromagnetically with unit exchange and unit Boltzmann constant. Zero limiting cost leaves finite-spin separability undecided.

[Original source](https://github.com/GoGoKo699/Thermal-Spin-Dimer-Entanglement/blob/0e51d64e14385ff3336a51d54d23b78e60f922c9/README.md#L3-L18) · [Project record](../projects/Thermal-Spin-Dimer-Entanglement.json)

**Terminology** · relative entropy of entanglement · spin dimer · thermal antiferromagnet

## Thermal-Teleportation-Limits

**Does the onset of thermal spin entanglement guarantee a fixed teleportation advantage?**

Single-spin entanglement appears at temperatures of inverse-logarithmic order in system size. A fixed excess above classical fidelity requires inverse-linear temperature.

**Conditions and limits.** One Gibbs state of an even collective antiferromagnet is used. All outcomes count and the converse permits joint processing at the receiver.

[Original source](https://github.com/GoGoKo699/Thermal-Teleportation-Limits/blob/0820fd0a13b7dd305e214c1f972c467da8c5994c/README.md#L3-L21) · [Project record](../projects/Thermal-Teleportation-Limits.json)

**Terminology** · antiferromagnet

## Typical-Bell-Activation

**Can typical many-qubit states retain Bell nonlocality under independent depolarization?**

Above one-half retained polarization a fixed finite menu makes the fraction of nonlocal Haar inputs approach one. At or below one half the outputs are Bell local.

**Conditions and limits.** Each party holds one qubit. The inequality may depend on the input state and use correlations on arbitrary subsets.

[Original source](https://github.com/GoGoKo699/Typical-Bell-Activation/blob/03a6f707922a7c8998b0596bdd20b34efb964412/README.md#L3-L13) · [Project record](../projects/Typical-Bell-Activation.json)

**Terminology** · measurement incompatibility

**Open at this revision.** [What is the optimal exponential rate of Bell violation for typical many-qubit states measured with a fixed incompatible family of unbiased binary qubit measurements?](https://github.com/GoGoKo699/Typical-Bell-Activation/blob/03a6f707922a7c8998b0596bdd20b34efb964412/README.md#L42-L46)

## Unordered-Quantum-Packets

**How many qubits survive arbitrary deletion and reordering of n packets of dimension n?**

For fixed deletion fraction α below one half, the leading payload is (½−α)n log₂ n qubits with vanishing entanglement error. A mixed permutation factor removes dependence on order and deleted positions.

**Conditions and limits.** No shared key, entangled assistance or record of the hidden pattern. The collective encoding has no efficiency guarantee.

[Original source](https://github.com/GoGoKo699/Unordered-Quantum-Packets/blob/8c30b10f833f64593ef126b45c35f91a0da57ed7/README.md#L3-L7) · [Project record](../projects/Unordered-Quantum-Packets.json)

**Terminology** · Littlewood–Richardson multiplicity · permutation invariant encoding · quantum deletion channel · unknown packet order · unordered bags

**References and methods used** · [How many qubits does a missing reference frame cost when the expected loss stays bounded?](../answers/communication-m-r.md#reference-free-erasure-coding)

**Referenced by** · [How many qubits does a missing reference frame cost when the expected loss stays bounded?](../answers/communication-m-r.md#reference-free-erasure-coding)
