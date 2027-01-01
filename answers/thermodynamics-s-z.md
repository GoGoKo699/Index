# Thermodynamics and energetic resources — S-Z

[All questions in this subject](../subjects/thermodynamics.md) · [All subjects](../README.md)

## Spin-Bath-Purity-Threshold

**Can one very large spin supply the mixed bath needed to reset a full register with aligned spins?**

One spin of any size fails. For a product of maximally mixed spins reset error vanishes exactly when the magnetic variance excluding the largest spin grows faster than n². Two spins of size n² suffice.

**Conditions and limits.** The input consists of n aligned spin halves in an unknown common direction. One rotation-invariant unitary acts on the source, bath and full spinless register.

[Original source](https://github.com/GoGoKo699/Spin-Bath-Purity-Threshold/blob/6896b0320b624619b81d1ab19c5b5780dbdb6d3b/README.md#L3-L24) · [Project record](../projects/Spin-Bath-Purity-Threshold.json)

**Terminology** · angular momentum conservation · magnetic variance · product spin bath · purity extraction · rotation invariant operations · spin purity

## Thermal-Bath-Branching-Cost

**How does a small temperature offset change the bath dimension needed to cool a multilevel system?**

At criticality the leading natural log dimension equals the excitation-weight entropy divided by error. If the missing total excitation weight approaches λ times the error, the coefficient is multiplied by ln(1+λ)/λ, with value one at zero.

**Conditions and limits.** The gaps are fixed, the bath spectrum may be designed and one energy-conserving interaction approximates the channel in half-diamond distance.

[Original source](https://github.com/GoGoKo699/Thermal-Bath-Branching-Cost/blob/bcd825512a7061ecfd6c56485430d0f0b2376aff/README.md#L3-L73) · [Project record](../projects/Thermal-Bath-Branching-Cost.json)

**Terminology** · angular momentum · bath allocation · critical window · resonant spin species · temperature offset

**References and methods used** · [When can increasingly weak bath spins still implement an accurate qubit beta-swap?](../answers/thermodynamics-m-r.md#noncommuting-charge-cooling)

**Referenced by** · [When can increasingly weak bath spins still implement an accurate qubit beta-swap?](../answers/thermodynamics-m-r.md#noncommuting-charge-cooling)

## Thermal-Dephasing-Resolution

**What dephasing rate survives a shrinking per-gate energy tolerance?**

At mismatch 2^(−am)/m³ on m spins the limiting calls per spin are h + max(h−a,0), with h the entropy per spin. Exact conservation gives h.

**Conditions and limits.** Almost every sequence of independent uniform gaps between 1 and 2, finite positive inverse temperature, sequential qubits and an independent ideal dephasing target.

[Original source](https://github.com/GoGoKo699/Thermal-Dephasing-Resolution/blob/44a94ab90623ddd1f9ac1fe7a032fa5c64af745c/README.md#L3-L19) · [Project record](../projects/Thermal-Dephasing-Resolution.json)

**Terminology** · near-resonant block allocation

**References and methods used** · [What bath size simulates repeated independent uses of a quantum channel against adaptive tests?](../answers/algorithms-m-r.md#quantum-bath-reliability)

**Referenced by** · [What bath size simulates repeated independent uses of a quantum channel against adaptive tests?](../answers/algorithms-m-r.md#quantum-bath-reliability)

## Thermal-Exchange-Without-Calibration

**How should two spin banks exchange heat when neither temperature nor the hotter side is known?**

A permutation of ranks in each energy shell maximizes the worst-case probability of transferring the requested heat from the hotter bank. A fair coin chooses the orientation in odd shells.

**Conditions and limits.** The banks have equal sizes and unit gaps. One randomized energy-conserving collision is allowed, without an external work store or feedback.

[Original source](https://github.com/GoGoKo699/Thermal-Exchange-Without-Calibration/blob/d7c8d312e13d531ab960464fa7c2bc78b8ea9896/README.md#L3-L7) · [Project record](../projects/Thermal-Exchange-Without-Calibration.json)

**Terminology** · energy shell permutation · thermal spin exchange · unknown temperature ordering

## Thermal-Hotspot-Work

**How much extra free energy does an unknown warm block cost when charging a battery?**

Hiding the warm block among M banks adds ln M to the leading dimensionless free energy requirement. The threshold in standardized excitation moves from √(2βΔ) to √(2βΔ + 2 ln M).

**Conditions and limits.** An isolated engine charges a ground-state battery once. With n spins per block, ln M is o(n^(1/3)) and βΔ divided by ln M approaches a finite positive constant.

[Original source](https://github.com/GoGoKo699/Thermal-Hotspot-Work/blob/1be06beb6e1ab47a79b72721282c92a6bbef3490/README.md#L3-L13) · [Project record](../projects/Thermal-Hotspot-Work.json)

**Terminology** · battery charging · single shot work · unknown hot spot

## Thermal-Marginal-Rank

**How small can a global state be in rank if every half of its spins looks thermal?**

One prescribed half permits a pure state. Matching every half needs rank exponential in √n. Stationarity preserves the leading logarithm.

**Conditions and limits.** Equal-gap independent thermal spins at fixed positive finite temperature define the target. Trace distance tolerance is fixed strictly between zero and one half.

[Original source](https://github.com/GoGoKo699/Thermal-Marginal-Rank/blob/216fbb00417a7d30b7b0916200b37e3e2410cdcd/README.md#L3-L13) · [Project record](../projects/Thermal-Marginal-Rank.json)

**Terminology** · ensemble size · exact qubit reset · Gibbs marginals · half-system tests · thermal half register · thermal state rank · two-energy cooling

**References and methods used** · [Can a bath whose individual sites look thermal reset a whole quantum register?](../answers/thermodynamics-g-l.md#locally-thermal-correlation-cooling)

**Referenced by** · [Can a bath whose individual sites look thermal reset a whole quantum register?](../answers/thermodynamics-g-l.md#locally-thermal-correlation-cooling)

## Thermalization-Deadline-Limits

**Does a common deadline increase the cost of thermalizing a qubit?**

With unknown direction and strength, deterministic deadlines grow logarithmically in inverse error. Exact random stopping has finite optimal worst-case mean.

**Conditions and limits.** Temperature is known and the unknown Hamiltonian ranges over the unit ball in thermal units.

[Original source](https://github.com/GoGoKo699/Thermalization-Deadline-Limits/blob/44fe849a16c315e7af487b3eda12aa8880f590da/README.md#L3-L12) · [Project record](../projects/Thermalization-Deadline-Limits.json)

**Terminology** · random stopping

## Universal-Quantum-Work

**Can one thermal engine attain the free-energy rate for unknown quantum sources?**

One source-independent sequence of thermal operations reaches the free-energy work rate in mean absolute deviation, counting training specimens.

**Conditions and limits.** The source supplies independent identical states of finite relative entropy to equilibrium. The Hamiltonian is known, and convergence need not be uniform across sources.

[Original source](https://github.com/GoGoKo699/Universal-Quantum-Work/blob/8bf958c945117d704b22a50207f2f8365dd82c5e/README.md#L3-L13) · [Project record](../projects/Universal-Quantum-Work.json)

**Terminology** · thermal operations

## Unknown-Axis-Ergotropy

**How much mean work is lost when the discharge unitary does not know the common spin axis?**

One unitary works for every spectrum within 1/(n+1) of minimax regret. At fixed positive finite inverse temperature β, worst-axis regret is (ln n)/β+O(1).

**Conditions and limits.** Unit-gap product Gibbs spins under a common rotation, without bath, measurement or ancilla. Mean regret gives no positive-work guarantee for every axis.

[Original source](https://github.com/GoGoKo699/Unknown-Axis-Ergotropy/blob/ec79efe9cc3fd826cc636dc26e1c4411da38013a/README.md#L3-L13) · [Project record](../projects/Unknown-Axis-Ergotropy.json)

**Terminology** · classical axis advice · spin battery

**References and methods used** · [How much energy remains after discharging n spins with one unknown common equatorial phase?](../answers/thermodynamics-m-r.md#phase-blind-work-extraction)

**Referenced by** · [How much energy remains after discharging n spins with one unknown common equatorial phase?](../answers/thermodynamics-m-r.md#phase-blind-work-extraction)

## Weak-Drive-Work-Readout

**Can measuring a driven qubit reveal both energy labels with exact individual statistics?**

A collective measurement gives exact marginals even on coherent inputs. For weak cyclic drives, the leading copy cost matches reporting work alone.

**Conditions and limits.** The drive is known and all identical preparations are consumed. Full agreement with ordinary two-point measurement holds for energy-diagonal inputs.

[Original source](https://github.com/GoGoKo699/Weak-Drive-Work-Readout/blob/1da4633a969f2f9951cd6d9f3d451c955ba3ce15/README.md#L3-L15) · [Project record](../projects/Weak-Drive-Work-Readout.json)

**Terminology** · two point measurement

**Open at this revision.** [What closed form gives the common limiting product of flip probability and minimum copy count for work and energy-pair readout under weak cyclic drives?](https://github.com/GoGoKo699/Weak-Drive-Work-Readout/blob/1da4633a969f2f9951cd6d9f3d451c955ba3ce15/README.md#L7-L17)
