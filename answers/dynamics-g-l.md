# Dynamics and many-body physics — G-L

[All questions in this subject](../subjects/dynamics.md) · [All subjects](../README.md)

## Gate-Entanglement-Covariance

**What determines the entanglement correlation before and after a boundary gate?**

The gate's operator Schmidt spectrum determines the limiting entropy covariance. For a gate on a boundary qubit pair, the minimum second-order Rényi correlation is one quarter.

**Conditions and limits.** The input is Haar random on two balanced growing systems and the boundary access stays fixed.

[Original source](https://github.com/GoGoKo699/Gate-Entanglement-Covariance/blob/2238b1a1bd0b598f801bb5ba5f5f22bde8f5d5dc/README.md#L3-L14) · [Project record](../projects/Gate-Entanglement-Covariance.json)

**Terminology** · boundary gates · entropy fluctuations

## GHZ-Ground-State-Gap

**How large can the energy gap above a nearly perfect GHZ ground state be?**

At fixed interaction order and infidelity, the maximum gap as a fraction of spectral width falls as the inverse square of register size.

**Conditions and limits.** The ground state is unique, allowed infidelity is positive and at most one eighth, and the full width includes auxiliary levels.

[Original source](https://github.com/GoGoKo699/GHZ-Ground-State-Gap/blob/3fdaf3137339c1ffca4e0edfabe253daa504c6d5/README.md#L3-L19) · [Project record](../projects/GHZ-Ground-State-Gap.json)

**Terminology** · cat state · Greenberger Horne Zeilinger · one dimensional cat state

**Open at this revision.** [Can two-qubit interactions alone attain the optimal order of the near-GHZ ground-state gap fraction achieved with a multilevel auxiliary site?](https://github.com/GoGoKo699/GHZ-Ground-State-Gap/blob/3fdaf3137339c1ffca4e0edfabe253daa504c6d5/README.md#L21-L27)

**Related questions**

- [Does a Hamiltonian spectral gap determine the time to prepare a GHZ state by local dissipation?](../routes/ghz-gap-and-mixing.md)

**References and methods used** · [How quickly can local dissipation prepare an approximate GHZ state?](../answers/dynamics-g-l.md#ghz-stabilization-speed-limit) · [Does the inverse Hamiltonian gap predict the mixing time for dissipative GHZ preparation?](../answers/control-g-l.md#local-ghz-stabilization)

**Referenced by** · [How quickly can local dissipation prepare an approximate GHZ state?](../answers/dynamics-g-l.md#ghz-stabilization-speed-limit) · [Does the inverse Hamiltonian gap predict the mixing time for dissipative GHZ preparation?](../answers/control-g-l.md#local-ghz-stabilization)

## GHZ-Stabilization-Speed-Limit

**How quickly can local dissipation prepare an approximate GHZ state?**

The optimal worst-input mixing time grows as chain length divided by the square root of stationary GHZ infidelity tolerance.

**Conditions and limits.** Long even open chains have fixed interaction range of at least four sites and unit per-site strength. Trace-distance tolerance is one quarter and allowed infidelity is positive and at most one eighth.

[Original source](https://github.com/GoGoKo699/GHZ-Stabilization-Speed-Limit/blob/bb8057aaf31f7c5a1422777d88df507a94f631cc/README.md#L3-L12) · [Project record](../projects/GHZ-Stabilization-Speed-Limit.json)

**Terminology** · cat state · Greenberger Horne Zeilinger · one dimensional cat state

**Open at this revision.** [Can adjacent two-qubit terms alone attain the optimal mixing time of order n/√ε for near-GHZ stabilization on long even chains?](https://github.com/GoGoKo699/GHZ-Stabilization-Speed-Limit/blob/bb8057aaf31f7c5a1422777d88df507a94f631cc/README.md#L36-L36)

**Related questions**

- [Does a Hamiltonian spectral gap determine the time to prepare a GHZ state by local dissipation?](../routes/ghz-gap-and-mixing.md)

**References and methods used** · [How large can the energy gap above a nearly perfect GHZ ground state be?](../answers/dynamics-g-l.md#ghz-ground-state-gap) · [Does the inverse Hamiltonian gap predict the mixing time for dissipative GHZ preparation?](../answers/control-g-l.md#local-ghz-stabilization)

**Referenced by** · [How large can the energy gap above a nearly perfect GHZ ground state be?](../answers/dynamics-g-l.md#ghz-ground-state-gap) · [Does the inverse Hamiltonian gap predict the mixing time for dissipative GHZ preparation?](../answers/control-g-l.md#local-ghz-stabilization)

## Gibbs-Locality-Obstruction

**Which local operations leave a generic interacting Gibbs state unchanged?**

Only the identity channel on any proper subsystem preserves the entire state. The high-temperature disturbance exponent 2d+1 holds uniformly for growing bounded-degree baths with bounded interactions, a bounded update region and a uniform depth-d commutator gap. On the open unit Ising chain of 2m spins at fixed sufficiently small positive inverse temperature, the minimum normalized disturbance on the first m spins decays exponentially in m.

**Conditions and limits.** Exact preservation assumes generic two-body qubit interactions on a finite connected graph at finite nonzero inverse temperature. Depth d is the first commutator depth generating the local algebra.

[Original source](https://github.com/GoGoKo699/Gibbs-Locality-Obstruction/blob/f81a259671d5c07da129c9038de7bc94afb16952/README.md#L3-L103) · [Project record](../projects/Gibbs-Locality-Obstruction.json)

**Terminology** · growing support · local channels · temperature uncertainty · thermal fixed point

**Referenced by** · [Can overlapping local dissipators stabilize an interacting chain’s exact Gibbs state?](../answers/thermodynamics-g-l.md#gibbs-cancellation-obstruction)

## Histogram-Bell-Nonlocality

**How much information preserves Bell nonlocality after pair labels disappear?**

Fixed modular outcome counters preserve the full histograms’ distance from locality up to vanishing error.

**Conditions and limits.** The Bell experiment is finite and fixed. Detection losses that vary with batch size can change the conclusion.

[Original source](https://github.com/GoGoKo699/Histogram-Bell-Nonlocality/blob/7d196f45be2b91c2641c02258d0469e00fe49335/README.md#L3-L5) · [Project record](../projects/Histogram-Bell-Nonlocality.json)

**Terminology** · anonymous pairs · modular counting

**Related questions**

- [What can two laboratories still recover after losing the correspondence between pairs?](../routes/lost-pair-labels.md)

## Intervention-Reuse-Limits

**How many states must a kinetic model retain when the applied field alternates?**

Rapid control makes a third state necessary to capture the leading hidden lag. Preserving equilibrium structure at finer accuracy requires a fourth.

**Conditions and limits.** The model describes two interacting equilibrium switches using positive Markov dynamics.

[Original source](https://github.com/GoGoKo699/Intervention-Reuse-Limits/blob/248fc750096a6cf07b2d8fd1cdaa1390a0063d51/README.md#L3-L13) · [Project record](../projects/Intervention-Reuse-Limits.json)

**Terminology** · hidden relaxation · kinetic model

## Ising-Ground-State-Accuracy

**How does an exponentially small ground-state error change the largest Ising parent gap?**

For squared infidelity at most exp(−aL), the gap decays exponentially in L with rate equal to the smaller of a and ln(12/5).

**Conditions and limits.** The free square has side L and βJ = ln 2. The ground state is unique. Terms touch at most five qubits with total incident norm at most one per qubit. Arbitrary distances and auxiliary qubits are allowed.

[Original source](https://github.com/GoGoKo699/Ising-Ground-State-Accuracy/blob/ee657c1a1bd56b2179c779a7f4307ee6098ea5b4/README.md#L3-L14) · [Project record](../projects/Ising-Ground-State-Accuracy.json)

**Terminology** · coherent Gibbs state · interface free energy · Ising parent Hamiltonian · spectral gap

## Laser-von-Neumann-Entropy

**Can measurements of higher optical correlations determine a laser beam’s entropy rate?**

For every fixed order, two beams can agree on all normally ordered correlations through that order and on photon counts. Their von Neumann entropy rates grow logarithmically and as the square root of flux.

**Conditions and limits.** Each order specifies a pair of constant-flux coherent-state mixtures. Duration tends to infinity before the high-flux limit.

[Original source](https://github.com/GoGoKo699/Laser-von-Neumann-Entropy/blob/4f7c3672f3c996c2138657f32dfe2b52ac3d08c7/README.md#L3-L18) · [Project record](../projects/Laser-von-Neumann-Entropy.json)

**Terminology** · hidden phase excursion · Lorentzian spectrum · normally ordered moments · optical correlations · phase diffusion · phase drift · phase flips · photon counting · telegraph noise · trine pulses · Wiener process

**Related questions**

- [How can a correlated phase process be bounded using second moments?](../methods/gaussian-covariance-bound.md)

**References and methods used** · [Can a few carriers reveal the communication cost of phase drift?](../answers/communication-m-r.md#quantum-phase-drift-capacity) · [How slowly must the optical phase move to retain a linear yield of accurate trine returns?](../answers/learning-s-z.md#trine-pulse-memory-benchmark)

**Referenced by** · [How slowly must the optical phase move to retain a linear yield of accurate trine returns?](../answers/learning-s-z.md#trine-pulse-memory-benchmark)

## Locally-Thermal-Orthogonality

**How soon can a pure n-spin state with maximally mixed k-site marginals become orthogonal to itself?**

For the uniform sum of Z fields the earliest time is Θ(√(k/n)). Moment matching rules out earlier zeros up to a constant. Reweighting a code gives an exact zero at 5√(k/n).

**Conditions and limits.** For sufficiently large n and k between 2 and 10⁻⁴ n. The existence proof gives no efficient preparation guarantee.

[Original source](https://github.com/GoGoKo699/Locally-Thermal-Orthogonality/blob/7e8abd90420ced52b7e2453f7bbe0f6bd23dfc34/README.md#L3-L13) · [Project record](../projects/Locally-Thermal-Orthogonality.json)

**Terminology** · first orthogonal image · locally thermal clock · orthogonalization time · parity array · quantum speed limit

**References and methods used** · [How long can spins store a bit invisible to every pairwise measurement?](../answers/storage-g-l.md#locally-thermal-memory)

**Referenced by** · [How long can spins store a bit invisible to every pairwise measurement?](../answers/storage-g-l.md#locally-thermal-memory)

## Logarithmic-Threshold-Return

**Does an arbitrarily slow closed trapping cycle guarantee bound-state return?**

Almost all return can be lost as the cycle slows near the binding threshold.

**Conditions and limits.** A single attractive site on a two-dimensional square lattice weakens and recovers along the same quadratic schedule.

[Original source](https://github.com/GoGoKo699/Logarithmic-Threshold-Return/blob/abdfc2cac57b5cae8bce1ef69c720e512ee0fa15/README.md#L3-L7) · [Project record](../projects/Logarithmic-Threshold-Return.json)

**Terminology** · bound state · square lattice

## Loop-Phase-Quantum-Transfer

**Can a loop phase enable quantum transmission through a lossy triangle?**

A quarter turn around the triangle allows a four-step pulse to cross the capacity threshold. Real couplings fail even with arbitrary local energy shifts.

**Conditions and limits.** The five-site setup protects both endpoints, caps each edge at unit strength and sets internal loss rates to 0.9.

[Original source](https://github.com/GoGoKo699/Loop-Phase-Quantum-Transfer/blob/6de2156361007008e6424e0f0eda8372ea13e815/README.md#L3-L9) · [Project record](../projects/Loop-Phase-Quantum-Transfer.json)

**Terminology** · lossy triangle · synthetic flux
