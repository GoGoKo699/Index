# Control, circuits and architecture — A-F

[All questions in this subject](../subjects/control.md) · [All subjects](../README.md)

## Autonomous-Entanglement-Noise-Floor

**When does weak nonlocal dissipation improve autonomous entanglement stabilization?**

Local-sum jumps give a stationary error of order the square root of the noise ratio. Nonlocal amplitudes above its fourth root change that scaling.

**Conditions and limits.** The ratio compares additive noise with the engineered jump budget at fixed equal local dimension and positive jump variance on the maximally entangled target.

[Original source](https://github.com/GoGoKo699/Autonomous-Entanglement-Noise-Floor/blob/0f529102e171b5cd013c4ab23b429e540385adc1/README.md#L3-L36) · [Project record](../projects/Autonomous-Entanglement-Noise-Floor.json)

**Terminology** · dissipative stabilization · local jumps

**Open at this revision.** [For two qubits with local dephasing and strict local-sum engineering, what is the globally optimal prefactor of the square-root stationary infidelity law?](https://github.com/GoGoKo699/Autonomous-Entanglement-Noise-Floor/blob/0f529102e171b5cd013c4ab23b429e540385adc1/README.md#L49-L59)

## Batched-Quantum-Table-Lookup

**How many T gates can be saved by batching quantum table lookups?**

For a square-root number of addresses, an exact batch uses at most the table size to the three-quarters power times logarithmic factors. Sequential answers have linear worst-case cost.

**Conditions and limits.** The table is known and binary. Quantum addresses may repeat or be entangled, and the sequential lower bound concerns unitary circuits.

[Original source](https://github.com/GoGoKo699/Batched-Quantum-Table-Lookup/blob/30aac650afcfc43785af8bc5b942c4adf16c59e6/README.md#L3-L14) · [Project record](../projects/Batched-Quantum-Table-Lookup.json)

**Terminology** · coherent lookup · quantum ROM

**Open at this revision.** [What is the optimal simultaneous T count for K quantum addresses querying a dense N-bit table?](https://github.com/GoGoKo699/Batched-Quantum-Table-Lookup/blob/30aac650afcfc43785af8bc5b942c4adf16c59e6/README.md#L24-L28)

## Borrowed-Qubit-State-Preparation

**Does restoring a mixed register preserve the information it shares with a reference?**

For almost every homogeneous cubic phase state at trace error 1/64, the minimum T-depth is one with initialized helpers, three with maximally mixed helpers and four when the original Bell pairs must pass a joint test with the output.

**Conditions and limits.** Helper width is unrestricted and gate counts are uncapped. Three layers can restore the mixed state exactly while disturbing its correlations. The input seen by the circuit is identical in the last two tests.

[Original source](https://github.com/GoGoKo699/Borrowed-Qubit-State-Preparation/blob/8157f9a654e6f04ac380710700f1b6ce9f7a2ec3/README.md#L30-L42) · [Project record](../projects/Borrowed-Qubit-State-Preparation.json)

**Terminology** · dirty ancillas · T-depth

**Open at this revision.** [At error 1/64, can every n-qubit target be prepared at constant T-depth with O(√N) borrowed wires, O(√N) T gates and O(N/n) total gates for N = 2ⁿ?](https://github.com/GoGoKo699/Borrowed-Qubit-State-Preparation/blob/8157f9a654e6f04ac380710700f1b6ce9f7a2ec3/README.md#L26-L28)

**Related questions**

- [When can borrowed qubits replace initialized workspace?](../routes/borrowed-qubits.md)

**References and methods used** · [How many queries prepare the result of repeated gradient updates driven by one complex reflection?](../answers/algorithms-g-l.md#hopf-coherent-updates) · [How many T layers suffice to compile every column of a prescribed Hopf frame?](../answers/control-g-l.md#hopf-frame-compilation)

**Referenced by** · [How many queries prepare the result of repeated gradient updates driven by one complex reflection?](../answers/algorithms-g-l.md#hopf-coherent-updates) · [How many T layers suffice to compile every column of a prescribed Hopf frame?](../answers/control-g-l.md#hopf-frame-compilation)

## Boundary-Memory-Erasure

**Can controlling one endpoint erase an exponentially long-lived quantum memory?**

Unital operations require exponential time. Pure particle loss followed by an unbiased reservoir achieves erasure in at most cubic time.

**Conditions and limits.** Particles in the coherent chain cannot pass one another. The fixed-accuracy target is the maximally mixed chain decoupled from external references.

[Original source](https://github.com/GoGoKo699/Boundary-Memory-Erasure/blob/f7f5728d481c95663b99642073afd9295ec904d7/README.md#L3-L11) · [Project record](../projects/Boundary-Memory-Erasure.json)

**Terminology** · boundary control · unital operations

## Catalytic-Quantum-Routing

**Can borrowed workspace accelerate a one-site quantum shift around a ring?**

With no initialized workspace the depth grows linearly even with arbitrary borrowed work. Optimally placed initialized qubits reduce depth inversely with their number down to constant depth.

**Conditions and limits.** The gates are nearest-neighbor unitaries. Borrowed work must preserve all reference correlations, and initialized work must return to its specified state.

[Original source](https://github.com/GoGoKo699/Catalytic-Quantum-Routing/blob/20a9c612f62e3d87905e378eae5032c3337f6075/README.md#L3-L27) · [Project record](../projects/Catalytic-Quantum-Routing.json)

**Terminology** · borrowed registers · cyclic shift

## Cavity-Readout-Spectators

**How many spins can retain coherence while a shared cavity measures one target?**

At fixed target error and about √n pulse bins, the loss fraction must fall as n^(−3/2) or faster to retain positive worst-case fidelity for n spectators. With at least n+1 available Hadamard bins the exponent of the fidelity loss scales linearly in n at fixed efficiency.

**Conditions and limits.** The pointer has equal real displacements, orthogonal modes and ideal sign flips. The fidelity criterion includes a reference. Bandwidth limits and spontaneous emission are outside the model.

[Original source](https://github.com/GoGoKo699/Cavity-Readout-Spectators/blob/2e9b1086981b630f1393b578abf18f326f4e7f64/README.md#L3-L18) · [Project record](../projects/Cavity-Readout-Spectators.json)

**Terminology** · cavity pointer · echo pulses · spectator decoherence

## Cluster-Frame-Recovery

**When do single-site rotations repair coherent next-nearest neighbor errors on a cluster chain?**

Nonadjacent error centers admit exact repair. For a uniform small ZZ angle θ on N sites, the optimal negative log fidelity is asymptotic to 4Nθ⁴. At θ equal to c times N to the power −1/4, inverse X rotations attain limiting fidelity exp(−4c⁴).

**Conditions and limits.** The target is the original pure labeled open chain. Fidelity is squared overlap. Only single-site unitaries are allowed and the angle in the exponential is known.

[Original source](https://github.com/GoGoKo699/Cluster-Frame-Recovery/blob/b00cec11c0e04661721915127dc34708b3ab2787/README.md#L3-L9) · [Project record](../projects/Cluster-Frame-Recovery.json)

**Terminology** · cluster chains · global squared fidelity · inverse X rotations

## Collective-Phase-Programming

**How much does a shared random seed reduce the worst-case error when programming the same phase on n qubits with M messages?**

For a seed with L possible values, the optimal worst-case half-diamond error is asymptotic to (π²/12)(1+2/L²)(n/M)². One shared bit halves the leading error relative to private randomness alone.

**Conditions and limits.** The controller knows the angle. The seed stays hidden from the output user. L is fixed, M/n diverges and the input may be entangled with a reference.

[Original source](https://github.com/GoGoKo699/Collective-Phase-Programming/blob/7b43f47dc7f8731492d8b626cf1b8e6c5b672737/README.md#L3-L15) · [Project record](../projects/Collective-Phase-Programming.json)

**Terminology** · classical messages · half-diamond error · phase gate programming · shared randomness

**Open at this revision.** [What is the best excess error coefficient when the message count is a fixed multiple of the square root of the clock size?](https://github.com/GoGoKo699/Collective-Phase-Programming/blob/7b43f47dc7f8731492d8b626cf1b8e6c5b672737/science/clock-alphabet.md#L70-L74)

**References and methods used** · [Can measuring the clock before any data arrive minimize the cost of exact phase programming?](../answers/control-m-r.md#quantum-phase-programming-cost)

**Referenced by** · [Can measuring the clock before any data arrive minimize the cost of exact phase programming?](../answers/control-m-r.md#quantum-phase-programming-cost)

## Collective-Photon-Fidelity

**Can a bright Dicke pulse place all emitted photons in one temporal mode?**

The best squared overlap with a single-mode Fock state falls as the inverse square root of the emitter count, even with large dominant-mode occupation.

**Conditions and limits.** The source undergoes ideal collective emission from fully excited emitters. The choice of temporal mode is unrestricted.

[Original source](https://github.com/GoGoKo699/Collective-Photon-Fidelity/blob/9d2856f420c258f19fbf933a1c79d5e766c4fbac/README.md#L3-L9) · [Project record](../projects/Collective-Photon-Fidelity.json)

**Terminology** · superradiance · temporal modes

## Collective-Spin-Readout

**How many optical modes measure every spin while preserving the measured basis state?**

At total squared gain 64 ln n and vanishing error, real weights require asymptotically 2(ln 2)n/ln ln n modes. Complex weights halve this leading cost.

**Conditions and limits.** The controlled displacements are ideal. Error tests the whole instrument including entangled inputs. Squared gain measures coupling, and the decoder may take exponential time.

[Original source](https://github.com/GoGoKo699/Collective-Spin-Readout/blob/a34e52eff937644ce353ff05742c0b001ad824ae/README.md#L3-L14) · [Project record](../projects/Collective-Spin-Readout.json)

**Terminology** · collective optical readout · controlled displacement · quantum nondemolition

## Dephasing-Control-Geometry

**How does dephasing set the smallest population error for a controlled transition?**

The leading optimal error is a shortest-path distance between noise signatures. Selective two-level rotations attain it.

**Conditions and limits.** The finite-dimensional system has commuting Hermitian dephasing operators and bounded Hamiltonian spectral width.

[Original source](https://github.com/GoGoKo699/Dephasing-Control-Geometry/blob/d9c316b43b81253527b42a15f5ddac0687db05e9/README.md#L3-L7) · [Project record](../projects/Dephasing-Control-Geometry.json)

**Terminology** · population transfer · spectral width

## Dicke-Preparation-Fidelity

**Can shallow local circuits improve the leading fidelity of independent spin rotations for a Dicke target?**

On a rectangular grid at depth o(L) in the longest side L, independent rotations give the optimal leading squared fidelity for every weight. On a line, sending the farthest outputs first achieves exact preparation in floor(n/2) rounds with one qubit per directed edge per round.

**Conditions and limits.** Sites start independently given shared randomness and local computation is unrestricted. Depth counts nearest-neighbor communication rounds. The edge cap applies to the line construction.

[Original source](https://github.com/GoGoKo699/Dicke-Preparation-Fidelity/blob/187006033e6368256d934ce0a1a00750aa1c7ed3/README.md#L3-L31) · [Project record](../projects/Dicke-Preparation-Fidelity.json)

**Terminology** · Dicke state preparation · farthest-first transmission · fixed excitation number · local circuit depth · single-qubit links · two-hole preparation

**Open at this revision.** [What are the exact fidelity prefactors for constant-error Dicke preparation close to the minimum exact depth on a line?](https://github.com/GoGoKo699/Dicke-Preparation-Fidelity/blob/187006033e6368256d934ce0a1a00750aa1c7ed3/science/one-wire.md#L15-L17)

**Related questions**

- [How much overlap with a two-hole Dicke state is possible when every record counts?](../comparisons/dicke-two-click-fidelity.md)

**References and methods used** · [How often can balanced detection herald an exact k-hole Dicke state?](../answers/dynamics-a-f.md#dicke-heralding-limit)

**Referenced by** · [How often can balanced detection herald an exact k-hole Dicke state?](../answers/dynamics-a-f.md#dicke-heralding-limit)

## Dicke-Source-Memory

**How many memory levels suffice to emit a balanced Dicke state with error shrinking as a power of its length?**

For infidelity n raised to −a, with fixed positive a, conserving and unrestricted sequential emitters both need asymptotically √(an ln n/2) levels. Their fidelities differ sharply below √n levels.

**Conditions and limits.** The source releases n qubits sequentially. Conservation applies to every emission with fresh systems of definite charge.

[Original source](https://github.com/GoGoKo699/Dicke-Source-Memory/blob/6cdad24863b6733941ca5679e31570594bc405e0/README.md#L3-L13) · [Project record](../projects/Dicke-Source-Memory.json)

**Terminology** · conserving quantum emitter · excitation conservation · vanishing infidelity

## Dissipative-Gate-Return-Cost

**What does an accurate dissipative gate cost when its controller must be returned?**

Optimal dissipative action grows inversely with joint error for an initially pure controller approximately returned with the gate output.

**Conditions and limits.** Control uses predetermined Hermitian Lindblad jumps with zero Hamiltonian and unobserved bath outcomes. Exact marginal return for mixed controllers depends on their spectrum.

[Original source](https://github.com/GoGoKo699/Dissipative-Gate-Return-Cost/blob/d526de8588e4ebb9e3820b7245b86937eea7b4d3/README.md#L3-L5) · [Project record](../projects/Dissipative-Gate-Return-Cost.json)

**Terminology** · controller recycling · zero Hamiltonian

**Open at this revision.** [For the Z gate with exact return of a mixed controller marginal, what is the sharp coefficient of the optimal action cost?](https://github.com/GoGoKo699/Dissipative-Gate-Return-Cost/blob/d526de8588e4ebb9e3820b7245b86937eea7b4d3/README.md#L39-L43)

## Dissipative-Locality-Accuracy

**Can local reservoirs stabilize a pure state with unrestricted coherent control?**

Exact stabilization is possible precisely when some allowed marginal has a zero eigenvalue. Otherwise the optimal infidelity lies between half the smallest local eigenvalue and that eigenvalue.

**Conditions and limits.** The generator is time independent, uses no auxiliary systems and must have a unique globally attractive stationary state.

[Original source](https://github.com/GoGoKo699/Dissipative-Locality-Accuracy/blob/aa27e1b87f0e1a42a650b1f28f217242dec95a1b/README.md#L3-L25) · [Project record](../projects/Dissipative-Locality-Accuracy.json)

**Terminology** · Gibbs state preparation · stationary population balance · target jump rate

**Open at this revision.** [For the certified five-qubit Gibbs target with global coherent control, which inverse temperatures strictly between 0.01 and 2.4 permit genuine dissipative stationarity?](https://github.com/GoGoKo699/Dissipative-Locality-Accuracy/blob/aa27e1b87f0e1a42a650b1f28f217242dec95a1b/README.md#L51-L53)

**Related questions**

- [Can a small steady-state error speed up local dissipative GHZ preparation?](../methods/stationary-jump-balance.md)
- [Can a small stationary error speed up preparation of a prescribed positive wall state?](../comparisons/positive-wall-mixing.md)

**References and methods used** · [Can overlapping local dissipators stabilize an interacting chain’s exact Gibbs state?](../answers/thermodynamics-g-l.md#gibbs-cancellation-obstruction) · [Does the inverse Hamiltonian gap predict the mixing time for dissipative GHZ preparation?](../answers/control-g-l.md#local-ghz-stabilization)

**Referenced by** · [Can overlapping local dissipators stabilize an interacting chain’s exact Gibbs state?](../answers/thermodynamics-g-l.md#gibbs-cancellation-obstruction) · [Does the inverse Hamiltonian gap predict the mixing time for dissipative GHZ preparation?](../answers/control-g-l.md#local-ghz-stabilization)

## Echo-Limited-Quantum-Transfer

**Can an echo enable perfect qubit transfer within five one-way flights?**

Perfect transfer is possible exactly when the peak population decay rate times the flight time reaches at least the natural logarithm of two.

**Conditions and limits.** Both endpoints share the same rate cap on a lossless dispersionless line.

[Original source](https://github.com/GoGoKo699/Echo-Limited-Quantum-Transfer/blob/8d3f865c6ec55a4b0a9b42c0f241138cb7b227fb/README.md#L3-L10) · [Project record](../projects/Echo-Limited-Quantum-Transfer.json)

**Terminology** · flight time · photon reflections

**Open at this revision.** [What is the minimum perfect transfer time on a lossless dispersionless line when the peak population decay rate times the one-way flight time is below ln 2?](https://github.com/GoGoKo699/Echo-Limited-Quantum-Transfer/blob/8d3f865c6ec55a4b0a9b42c0f241138cb7b227fb/README.md#L3-L14)

## Exchange-Echo-Orthogonality

**How much native evolution is needed to reverse a spin array with unknown exchange couplings?**

For a complete five-spin array arbitrary local rotations require four times the target duration. Local Clifford rotations require five times that duration.

**Conditions and limits.** This is first-order reversal of static isotropic Heisenberg exchange on a known graph with instantaneous addressed pulses.

[Original source](https://github.com/GoGoKo699/Exchange-Echo-Orthogonality/blob/8cac6f27c05b9eff2e8c99935a5b9e327fd4f481/README.md#L3-L13) · [Project record](../projects/Exchange-Echo-Orthogonality.json)

**Terminology** · average Hamiltonian · time reversal

## Fermi-Sea-Reservoir-Locality

**How far must dissipative jumps reach to prepare a critical Fermi sea?**

The minimum jump radius grows as the square of the logarithm of chain length at fixed global overlap, even with unrestricted coherent range.

**Conditions and limits.** The stationary Gaussian generator is translation invariant, with linear jumps on a periodic single-mode chain of length two modulo four.

[Original source](https://github.com/GoGoKo699/Fermi-Sea-Reservoir-Locality/blob/b7629bcce83565d154d814e59bbe1545b0960fd5/README.md#L3-L13) · [Project record](../projects/Fermi-Sea-Reservoir-Locality.json)

**Terminology** · fermionic reservoir engineering

**References and methods used** · [How does scheduling change the time needed to prepare a critical Fermi sea?](../answers/dynamics-a-f.md#fermi-sea-preparation-time)

**Referenced by** · [How does scheduling change the time needed to prepare a critical Fermi sea?](../answers/dynamics-a-f.md#fermi-sea-preparation-time)

## Frequency-Selective-Gate-Time

**How long must one pulse last to flip a resonant spin while preserving a coherent spectator register?**

For N equally spaced spectators with spacing Δ and fixed global half-diamond tolerance ε, the exact flip needs time asymptotic to π² ln N/(4Δ arcsin ε). Free individual phase corrections permit constant duration.

**Conditions and limits.** Independent spins, fixed spacing, bounded drive amplitude and variation per unit time, and one deterministic pulse.

[Original source](https://github.com/GoGoKo699/Frequency-Selective-Gate-Time/blob/a5d9b96efe23c81b78473f11c5cc32b1cce5d972/README.md#L3-L14) · [Project record](../projects/Frequency-Selective-Gate-Time.json)

**Terminology** · spectator phase errors

**References and methods used** · [What is the fastest qubit gate that cancels a constant gain error to first order?](../answers/control-m-r.md#quantum-gain-robust-speed-limits)

**Referenced by** · [What is the fastest qubit gate that cancels a constant gain error to first order?](../answers/control-m-r.md#quantum-gain-robust-speed-limits)
