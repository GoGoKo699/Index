# Thermodynamics and energetic resources — M-R

[All questions in this subject](../subjects/thermodynamics.md) · [All subjects](../README.md)

## Noise-Limited-Work-Extraction

**How much work can a single pure spin unlock in a noisy lattice?**

Mean gate work scales with the square root of the smallest of three volumes set by box size, available depth and inverse noise strength.

**Conditions and limits.** All other equal-gap spins start maximally mixed. Each local layer is followed by independent depolarization, including on idle sites.

[Original source](https://github.com/GoGoKo699/Noise-Limited-Work-Extraction/blob/2730e70c3374680a0fc7c649fb12e7995c4f73b6/README.md#L3-L13) · [Project record](../projects/Noise-Limited-Work-Extraction.json)

**Terminology** · work extraction

**References and methods used** · [How many T gates unlock work stored in a global parity correlation?](../answers/thermodynamics-m-r.md#non-clifford-work-extraction)

**Referenced by** · [How many T gates unlock work stored in a global parity correlation?](../answers/thermodynamics-m-r.md#non-clifford-work-extraction)

## Non-Clifford-Work-Extraction

**How many T gates unlock work stored in a global parity correlation?**

Clifford operations extract only constant work. A linear number of T gates unlocks the full work, which grows as the square root of the spin count.

**Conditions and limits.** The battery has equal gaps and fixed parity bias. Any clean stabilizer workspace must return exactly.

[Original source](https://github.com/GoGoKo699/Non-Clifford-Work-Extraction/blob/be0985acd6bc35ee835a9261fe7513ce00b44fd3/README.md#L3-L5) · [Project record](../projects/Non-Clifford-Work-Extraction.json)

**Terminology** · work extraction

**References and methods used** · [How much work can a single pure spin unlock in a noisy lattice?](../answers/thermodynamics-m-r.md#noise-limited-work-extraction)

**Referenced by** · [How much work can a single pure spin unlock in a noisy lattice?](../answers/thermodynamics-m-r.md#noise-limited-work-extraction)

## Noncommuting-Charge-Cooling

**When can increasingly weak bath spins still implement an accurate qubit beta-swap?**

Under exact conservation of all three spin components, the optimal channel error vanishes exactly when np² tends to infinity. At p = 1/√n it approaches about 0.275222.

**Conditions and limits.** The n independent bath spins have common polarization p tending to zero. A single joint unitary acts without an added reference. The error is half the diamond distance.

[Original source](https://github.com/GoGoKo699/Noncommuting-Charge-Cooling/blob/ad66bbe577f0d2072d6c02088af5936a4cb249a7/README.md#L3-L54) · [Project record](../projects/Noncommuting-Charge-Cooling.json)

**Terminology** · angular momentum

**References and methods used** · [How does a small temperature offset change the bath dimension needed to cool a multilevel system?](../answers/thermodynamics-s-z.md#thermal-bath-branching-cost)

**Referenced by** · [How does a small temperature offset change the bath dimension needed to cool a multilevel system?](../answers/thermodynamics-s-z.md#thermal-bath-branching-cost)

## Phase-Blind-Work-Extraction

**How much energy remains after discharging n spins with one unknown common equatorial phase?**

Depth d on an open line leaves order n/d mean excitations for d between one and n. Inverse Dicke transforms on separate blocks attain this order with no extra spins.

**Conditions and limits.** Uniform phase and unit gaps. Only externally driven unitaries are allowed. Mean energy removal gives no deterministic work guarantee.

[Original source](https://github.com/GoGoKo699/Phase-Blind-Work-Extraction/blob/aab3771a337aa82b4661d1c05b19269ccfb819e8/README.md#L3-L15) · [Project record](../projects/Phase-Blind-Work-Extraction.json)

**Terminology** · Brownian phase drift · Dicke compression · hidden phase path · phase-blind discharge · residual energy

**References and methods used** · [Can a few carriers reveal the communication cost of phase drift?](../answers/communication-m-r.md#quantum-phase-drift-capacity) · [How much mean work is lost when the discharge unitary does not know the common spin axis?](../answers/thermodynamics-s-z.md#unknown-axis-ergotropy)

**Referenced by** · [Can a few carriers reveal the communication cost of phase drift?](../answers/communication-m-r.md#quantum-phase-drift-capacity) · [How much mean work is lost when the discharge unitary does not know the common spin axis?](../answers/thermodynamics-s-z.md#unknown-axis-ergotropy)

## Quantum-Clock-Entropy-Limits

**What reset bias is needed for a precise quantum clock?**

The minimum reset affinity grows logarithmically in desired precision. The construction ticks more slowly as precision increases at fixed forward jump rate.

**Conditions and limits.** The finite clock uses a time-independent Hamiltonian and a forward and reverse jump pair that resets the full clockwork.

[Original source](https://github.com/GoGoKo699/Quantum-Clock-Entropy-Limits/blob/09bda3c1e999cde0f9785e5f76230bfecaa8a005/README.md#L7-L40) · [Project record](../projects/Quantum-Clock-Entropy-Limits.json)

**Terminology** · clock resets

**References and methods used** · [How do internal dimension and hidden restarts limit an autonomous quantum clock?](../answers/sensing-m-r.md#quantum-clock-restart-limits)

**Referenced by** · [How do internal dimension and hidden restarts limit an autonomous quantum clock?](../answers/sensing-m-r.md#quantum-clock-restart-limits)

## Quantum-Clock-Thermal-Reset

**Can a quantum clock retain its precision advantage with a finite thermal reset?**

Adding two levels to a quasiideal clock allows precision to grow with any fixed exponent just below two in the core dimension.

**Conditions and limits.** The reset is time independent and the analysis includes both waiting times and reverse transitions.

[Original source](https://github.com/GoGoKo699/Quantum-Clock-Thermal-Reset/blob/46b39e2bc0eb0afc88e2593d5b1cba514bb289a4/README.md#L3-L11) · [Project record](../projects/Quantum-Clock-Thermal-Reset.json)

**Terminology** · thermal recycling · tick fluctuations

## Quantum-Coherence-Reuse

**How much initial energy does a phase reference need to supply exact coherent qubits and return unchanged on success?**

For even N and success probability p strictly between zero and one, the minimum mean reference energy is Np divided by 2(1−p) in qubit gaps. Every feasible reference has unbounded energy support.

**Conditions and limits.** A global covariant instrument starts with one excitation per input pair. Failure may consume the reference. Allowing a small change in the reference on success permits a finite energy span.

[Original source](https://github.com/GoGoKo699/Quantum-Coherence-Reuse/blob/9243c0a5794076870ca5c4789bfd9dcf4da8de70/README.md#L3-L42) · [Project record](../projects/Quantum-Coherence-Reuse.json)

**Terminology** · catalytic coherence · coherent qubits · phase reference · product return

## Quantum-Cooling-Strip-Width

**How wide must an equilibrium bath be to reach inverse-size cooling error?**

A strip of logarithmic width is necessary and sufficient for error of order 1/N with N spins. Any fixed width has optimal error of order 1/√N.

**Conditions and limits.** The ground and excited sectors have equal Gibbs probability. The bath has bounded nearest-neighbor interactions. The energy-conserving operation itself can be global.

[Original source](https://github.com/GoGoKo699/Quantum-Cooling-Strip-Width/blob/46c54e312994a377036201567520deda90c0676b/README.md#L3-L13) · [Project record](../projects/Quantum-Cooling-Strip-Width.json)

**Terminology** · bath geometry · energy conserving cooling · Gibbs bath · thermal strip

## Quantum-Energy-Teleportation-Limits

**What limits energy extraction after a weakly informative remote measurement?**

Local excitation stiffness controls a quadratic response bound and can remain positive even when the bulk gap closes.

**Conditions and limits.** The input is a pure ground state and no Hamiltonian evolution occurs between measurement and feedback.

[Original source](https://github.com/GoGoKo699/Quantum-Energy-Teleportation-Limits/blob/9aefb9de09f7147a367b108c14f7a7e990787ba3/README.md#L3-L9) · [Project record](../projects/Quantum-Energy-Teleportation-Limits.json)

**Terminology** · critical Ising model · remote energy extraction

**Open at this revision.** [At what separation does Hotta’s protocol first attain the exact one-site energy-transfer optimum in the critical Ising model?](https://github.com/GoGoKo699/Quantum-Energy-Teleportation-Limits/blob/9aefb9de09f7147a367b108c14f7a7e990787ba3/README.md#L74-L76)

## Quantum-Ergotropy-Copy-Cost

**How much coherence makes hidden extractable work hardest to detect?**

Coherence across a thermal width of energy shells already matches the worst-case copy cost of unrestricted coherence.

**Conditions and limits.** The test uses independent copies of equal-gap spins with a known Gibbs excitation histogram and a fixed work-density gap.

[Original source](https://github.com/GoGoKo699/Quantum-Ergotropy-Copy-Cost/blob/840a6fbd360101fef8b9efdd2bc438e9390ffeb6/README.md#L3-L5) · [Project record](../projects/Quantum-Ergotropy-Copy-Cost.json)

**Terminology** · passivity testing · thermal histogram

**Open at this revision.** [For a battery with a thermal energy histogram, what control cost is necessary to extract the work whose presence is detected by the copy test?](https://github.com/GoGoKo699/Quantum-Ergotropy-Copy-Cost/blob/840a6fbd360101fef8b9efdd2bc438e9390ffeb6/README.md#L58-L58)

## Quantum-Feedback-Work

**How much extra work can one feedback bit extract from Bell pairs?**

The optimal extra gross mean work grows as the qubit gap times the square root of the pair count divided by the square root of two pi.

**Conditions and limits.** The supplied battery and controller share Bell pairs. Resetting the uniform feedback bit has a separate cost.

[Original source](https://github.com/GoGoKo699/Quantum-Feedback-Work/blob/4eeddfe04b00095bc69c5be1adc2b965c5551226/README.md#L9-L17) · [Project record](../projects/Quantum-Feedback-Work.json)

**Terminology** · mixed thermal sources · one bit feedback · reset price

**Related questions**

- [How much extra work can a quantum engine extract by retaining information?](../routes/memory-and-work.md)

**References and methods used** · [When can an engine that treats the two sites in every pair identically extract the full work per copy?](../answers/thermodynamics-a-f.md#collective-fluctuation-work)

**Referenced by** · [When can an engine that treats the two sites in every pair identically extract the full work per copy?](../answers/thermodynamics-a-f.md#collective-fluctuation-work)

## Quantum-Gate-Battery-Return

**Can separate tests miss a correlation between a gate output and its returned battery?**

Yes. Requiring product output for a bit flip increases the required energy span by a factor of π at high accuracy.

**Conditions and limits.** With only the initial mean energy constrained, the corresponding factor is 2.752.

[Original source](https://github.com/GoGoKo699/Quantum-Gate-Battery-Return/blob/5d9d49c5cc28cdf0ac131ed01c20d2ee21243793/README.md#L3-L3) · [Project record](../projects/Quantum-Gate-Battery-Return.json)

**Terminology** · energy span · product return

## Quantum-Heat-Current-Reconstruction

**Can a sampled quantum channel conceal a steady heat current?**

Yes. Two four-level devices can have different currents and identical channels at one resonant lag. Distinct sampled modes determine the current, as does every positive lag in at most three levels.

**Conditions and limits.** The generator is time independent. Temperatures and bath assignments are known. The four-level collision permits adjustable diagonal dephasing.

[Original source](https://github.com/GoGoKo699/Quantum-Heat-Current-Reconstruction/blob/5cd938adabbd7ba263a8e86b5395b85802eb9c72/README.md#L3-L16) · [Project record](../projects/Quantum-Heat-Current-Reconstruction.json)

**Terminology** · Davies generator reconstruction · steady heat current · stroboscopic tomography · thermal resonance

**Open at this revision.** [Can two thermal generators with three equal exit rates and one exceptional exit share the sampled channel and all count laws yet have different hot currents?](https://github.com/GoGoKo699/Quantum-Heat-Current-Reconstruction/blob/5cd938adabbd7ba263a8e86b5395b85802eb9c72/science/triple.md#L172-L186)

**References and methods used** · [How many adjacent count windows can a three-level quantum source need to reveal the direction of time?](../answers/dynamics-m-r.md#quantum-counting-time-arrow)

**Referenced by** · [How many adjacent count windows can a three-level quantum source need to reveal the direction of time?](../answers/dynamics-m-r.md#quantum-counting-time-arrow)

## Quantum-Learning-Dissipation

**How much work is lost by measuring each unknown qubit and keeping only classical records?**

Optimal work deficit grows as squared logarithm of specimen count with classical control. Coherent storage reduces it to logarithmic order.

**Conditions and limits.** The fixed pure source supplies one copy at a time. All records and controller registers must be restored.

[Original source](https://github.com/GoGoKo699/Quantum-Learning-Dissipation/blob/8fb43e5cd5a67c9987a40ecd373e771767dbec1c/README.md#L3-L5) · [Project record](../projects/Quantum-Learning-Dissipation.json)

**Terminology** · controller memory · work extraction

**Open at this revision.** [What is the exact optimal work deficit for sequential processing of a fixed pure qubit source below the coherent memory threshold with all records reset?](https://github.com/GoGoKo699/Quantum-Learning-Dissipation/blob/8fb43e5cd5a67c9987a40ecd373e771767dbec1c/README.md#L74-L74)

**Related questions**

- [How much extra work can a quantum engine extract by retaining information?](../routes/memory-and-work.md)

## Quantum-Precision-Heat-Tradeoff

**Can accurately preparing nearly orthogonal outputs force heat release despite tiny entropy change?**

Demanding high accuracy on each input forces an environmental record and a finite mean heat cost when internal workspace returns.

**Conditions and limits.** The device receives one of two orthogonal qubit states with prescribed nearly orthogonal outputs.

[Original source](https://github.com/GoGoKo699/Quantum-Precision-Heat-Tradeoff/blob/e5abf69e000e75d90aef97428f414d4cdf265809/README.md#L3-L5) · [Project record](../projects/Quantum-Precision-Heat-Tradeoff.json)

**Terminology** · heat dissipation

## Quantum-Predictive-Work-Hierarchy

**How much memory extracts all the work available from a correlated qubit stream?**

No finite quantum register suffices. Adding one qubit strictly raises the best long-run mean work even with arbitrarily large finite classical records.

**Conditions and limits.** A hidden bit switches randomly with nonzero temporal correlation and emits one of two noncommuting qubit states.

[Original source](https://github.com/GoGoKo699/Quantum-Predictive-Work-Hierarchy/blob/0d92c06bf16bcc88acedd13a377eee5a634c1cde/README.md#L3-L7) · [Project record](../projects/Quantum-Predictive-Work-Hierarchy.json)

**Terminology** · predictive memory · predictive work · quantum transducer · work with reporting deadlines

**Open at this revision.** [How much does doubling coherent memory dimension raise optimal mean work for noncommuting signals from a randomly switching, temporally correlated source bit?](https://github.com/GoGoKo699/Quantum-Predictive-Work-Hierarchy/blob/0d92c06bf16bcc88acedd13a377eee5a634c1cde/README.md#L5-L21)

**Related questions**

- [How much extra work can a quantum engine extract by retaining information?](../routes/memory-and-work.md)

**References and methods used** · [How long must a receiver wait for quantum memory to help track a switching sign?](../answers/learning-m-r.md#quantum-tracking-latency)

**Referenced by** · [How long must a receiver wait for quantum memory to help track a switching sign?](../answers/learning-m-r.md#quantum-tracking-latency)

## Quantum-Work-Activation

**Can uncertain energy levels change how many copies are needed to extract work?**

For a rational nominal upper level the required block grows inversely with squared perturbation. For the golden ratio it grows inversely with the perturbation itself.

**Conditions and limits.** A single global unitary must recover a fixed fraction of available mean work from tilted Gibbs qutrits throughout an uncertainty interval proportional to the tilt.

[Original source](https://github.com/GoGoKo699/Quantum-Work-Activation/blob/64bcd8d61fea7ead061a137c65261c75e7ac7c6c/README.md#L3-L25) · [Project record](../projects/Quantum-Work-Activation.json)

**Terminology** · work activation

**References and methods used** · [How many nearly thermal copies are needed to extract useful work?](../answers/thermodynamics-a-f.md#collective-work-thresholds)

**Referenced by** · [How many nearly thermal copies are needed to extract useful work?](../answers/thermodynamics-a-f.md#collective-work-thresholds)

## Quantum-Work-Page-Transition

**How much work can a controller extract from half of a known random spin state?**

At an equal cut, the optimal limiting chance of extracting at least w√n for fixed positive w is the standard normal upper tail at w/√(p(1−p)). One unitary attains every positive threshold on this scale.

**Conditions and limits.** The state is Haar random at fixed excitation density p strictly between zero and one half. Work is the measured energy decrease on the controlled side, without bath, auxiliaries or feedback.

[Original source](https://github.com/GoGoKo699/Quantum-Work-Page-Transition/blob/38d84eb9a8587e472b6c800f83c26d035b0d7136/README.md#L3-L15) · [Project record](../projects/Quantum-Work-Page-Transition.json)

**Terminology** · Page transition · random fixed-charge state · work extraction
