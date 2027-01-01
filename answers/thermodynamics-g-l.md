# Thermodynamics and energetic resources — G-L

[All questions in this subject](../subjects/thermodynamics.md) · [All subjects](../README.md)

## Gibbs-Cancellation-Obstruction

**Can overlapping local dissipators stabilize an interacting chain’s exact Gibbs state?**

Even cancellation between adjacent terms cannot produce genuine dissipation that preserves the generic target.

**Conditions and limits.** The theorem concerns an open five-qubit chain at each fixed positive inverse temperature, with one-site or adjacent-pair terms.

[Original source](https://github.com/GoGoKo699/Gibbs-Cancellation-Obstruction/blob/64b9ca97b2a34bb8ba37130625e0a0d4ab088524/README.md#L3-L7) · [Project record](../projects/Gibbs-Cancellation-Obstruction.json)

**Terminology** · Gibbs state preparation

**Open at this revision.** [For the five-qubit witness with strictly local jumps and unrestricted global coherent control, which inverse temperatures between 1/100 and 12/5 permit genuine dissipative stationarity?](https://github.com/GoGoKo699/Gibbs-Cancellation-Obstruction/blob/64b9ca97b2a34bb8ba37130625e0a0d4ab088524/README.md#L11-L15)

**References and methods used** · [Can local reservoirs stabilize a pure state with unrestricted coherent control?](../answers/control-a-f.md#dissipative-locality-accuracy) · [Which local operations leave a generic interacting Gibbs state unchanged?](../answers/dynamics-g-l.md#gibbs-locality-obstruction)

**Referenced by** · [Can local reservoirs stabilize a pure state with unrestricted coherent control?](../answers/control-a-f.md#dissipative-locality-accuracy)

## Heralded-Gate-Battery

**How large a battery can herald exact success for n copies of a gate?**

The required number of levels grows as the ratio of copy count to failure probability raised to the rational rank of the gate’s energy shifts.

**Conditions and limits.** For a fixed gate and small failure probability the joint operation must work on entangled inputs. The battery may be mixed and consumed, and the flag is energy-degenerate.

[Original source](https://github.com/GoGoKo699/Heralded-Gate-Battery/blob/baa984af6ab1d32935f8fb5d172dd6f064b642f0/README.md#L3-L16) · [Project record](../projects/Heralded-Gate-Battery.json)

**Terminology** · heralded gate implementation

**References and methods used** · [What determines the coherence cost of implementing a gate under exact energy conservation?](../answers/control-m-r.md#quantum-control-coherence)

**Referenced by** · [What determines the coherence cost of implementing a gate under exact energy conservation?](../answers/control-m-r.md#quantum-control-coherence)

## Hidden-Entropy-Production

**Can device measurements certify heat flow between hidden reservoirs?**

The same data can describe equilibrium or a positive heat current. Calibrated response and noise give a sharp interval of compatible entropy-production rates.

**Conditions and limits.** The device is a reciprocal harmonic network coupled to independent thermal bosonic reservoirs with specified allowed temperatures.

[Original source](https://github.com/GoGoKo699/Hidden-Entropy-Production/blob/c0cbdf77d75a39c45df47de2c24fb5b63657d8e8/README.md#L3-L9) · [Project record](../projects/Hidden-Entropy-Production.json)

**Terminology** · heat dissipation · hidden baths · hidden reservoirs · linear oscillator · oscillator dissipation

## Landauer-Bath-Threshold

**Which variations in thermal bath gaps allow reversible memory erasure?**

Away from resonance, reversible erasure is possible exactly when the sum of squared gap deviations from the bath mean diverges.

**Conditions and limits.** Independent Gibbs qubit gaps converge uniformly to one positive value. The reset uses one joint unitary and a fixed memory dimension.

[Original source](https://github.com/GoGoKo699/Landauer-Bath-Threshold/blob/b583249b27b28253705d2813068dba490414aea3/README.md#L3-L17) · [Project record](../projects/Landauer-Bath-Threshold.json)

**Terminology** · discrete energy shells · discrete rank sorting · excess reset heat · growing memory · memory reset · periodic energy shells · thermal qubits

**References and methods used** · [Does the leading heat capacity determine how cheaply a bath erases a growing memory?](../answers/thermodynamics-g-l.md#landauer-heat-capacity-gap)

**Referenced by** · [Does the leading heat capacity determine how cheaply a bath erases a growing memory?](../answers/thermodynamics-g-l.md#landauer-heat-capacity-gap)

## Landauer-Heat-Capacity-Gap

**Does the leading heat capacity determine how cheaply a bath erases a growing memory?**

With the same leading heat capacity, integer band spacing gives excess heat of order N^(−2/3), while spacing around N^(4/5) gives excess asymptotic to 2.25 N^(1/3).

**Conditions and limits.** At inverse temperature one a driven unitary resets ⌊N^(2/3)⌋ fair bits to error at most N⁻³ using N thermal spins and an engineered register.

[Original source](https://github.com/GoGoKo699/Landauer-Heat-Capacity-Gap/blob/b8d0f2eb1ee02f45881a51a9c66592ddc3527fef/README.md#L3-L12) · [Project record](../projects/Landauer-Heat-Capacity-Gap.json)

**Terminology** · discrete rank sorting · excess reset heat · finite bath heat · Landauer erasure · periodic energy shells · reservoir band spacing · thermal reset

**References and methods used** · [Which variations in thermal bath gaps allow reversible memory erasure?](../answers/thermodynamics-g-l.md#landauer-bath-threshold)

**Referenced by** · [Which variations in thermal bath gaps allow reversible memory erasure?](../answers/thermodynamics-g-l.md#landauer-bath-threshold)

## Linear-Depth-Spin-Cooling

**Can a line of thermal spins cool one endpoint at the optimal exponential rate?**

The supremum over constant multiples of linear depth of the asymptotic excitation error exponent is D(1/2∥p) for initial excitation probability p. Sublinear depth gives zero exponent.

**Conditions and limits.** The spins are independent with common fixed bias toward the ground state. Exact neighboring gates are allowed. There are no clean bits, resets, baths or measurements. The depth coefficient may depend on the desired exponent accuracy.

[Original source](https://github.com/GoGoKo699/Linear-Depth-Spin-Cooling/blob/8c3203ba4acc8b42413f6c394c867b23b954bb2d/README.md#L3-L26) · [Project record](../projects/Linear-Depth-Spin-Cooling.json)

**Terminology** · algorithmic cooling · thermal spin compression · uninitialized counter

## Locally-Certified-Spin-Cooling

**Do thermal product marginals guarantee exponentially reliable cooling of a positive fraction of the spins?**

Exact product marginals on every 2r spins guarantee only order n⁻ʳ optimal worst-case failure at fixed positive rate below the entropy limit. One basis permutation achieves this order with the sharp leading constant.

**Conditions and limits.** The test requires simultaneous ground occupation of all target spins. It assumes closed global unitary control and work supply. The resource counted is the number of spins.

[Original source](https://github.com/GoGoKo699/Locally-Certified-Spin-Cooling/blob/3ed1d4a0afba5d7a9f2bc104d1370e43b16376b3/README.md#L3-L9) · [Project record](../projects/Locally-Certified-Spin-Cooling.json)

**Terminology** · Hamming weight ordering · local marginal size · spin registers

## Locally-Thermal-Correlation-Cooling

**Can a bath whose individual sites look thermal reset a whole quantum register?**

An optimal bath concentrates the required correlation in orbitals jointly empty with the desired probability. A rotation and exchange transfer that resource to the targets.

**Conditions and limits.** One energy-conserving unitary must reset the full register even for inputs entangled with a reference.

[Original source](https://github.com/GoGoKo699/Locally-Thermal-Correlation-Cooling/blob/20e1586dd1f53f5547ba1f6abf0a34bccee81127/README.md#L3-L5) · [Project record](../projects/Locally-Thermal-Correlation-Cooling.json)

**Terminology** · exact qubit reset · locally thermal states · thermal half register · two-energy cooling

**References and methods used** · [How long can spins store a bit invisible to every pairwise measurement?](../answers/storage-g-l.md#locally-thermal-memory) · [How small can a global state be in rank if every half of its spins looks thermal?](../answers/thermodynamics-s-z.md#thermal-marginal-rank)

**Referenced by** · [How long can spins store a bit invisible to every pairwise measurement?](../answers/storage-g-l.md#locally-thermal-memory) · [How small can a global state be in rank if every half of its spins looks thermal?](../answers/thermodynamics-s-z.md#thermal-marginal-rank)
