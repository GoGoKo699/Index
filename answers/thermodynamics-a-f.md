# Thermodynamics and energetic resources — A-F

[All questions in this subject](../subjects/thermodynamics.md) · [All subjects](../README.md)

## Battery-Degeneracy-Advantage

**Can energy degeneracy improve the return of a battery after an exact qubit flip?**

At fixed success p, adding degeneracy doubles the optimal exponential rate of conditional trace-distance restoration per unit energy span from −log(p)/4 to −log(p)/2.

**Conditions and limits.** The battery may be mixed and failure may consume it. Success implements the exact gate also on entangled inputs. The return test uses only the battery marginal.

[Original source](https://github.com/GoGoKo699/Battery-Degeneracy-Advantage/blob/78ebd89bdd6cbd5747a7f218f5d047c53de44f81/README.md#L3-L9) · [Project record](../projects/Battery-Degeneracy-Advantage.json)

**Terminology** · coherent packets · energy span · quantum batteries

## Blind-Spin-Inversion

**Can one collective unitary discharge inverted spins when the polarization and Hamiltonian share an unknown axis?**

One fixed unitary limits the worst-axis loss of mean work to a constant independent of the spin count. A nonvanishing loss is unavoidable even for large arrays.

**Conditions and limits.** Polarization has a fixed positive lower bound. Work is mean energy decrease under arbitrary collective unitaries without clean spare spins, measurements or a bath.

[Original source](https://github.com/GoGoKo699/Blind-Spin-Inversion/blob/3af267ef7631215966dae6ddc5c98dd57adff8bc/README.md#L3-L9) · [Project record](../projects/Blind-Spin-Inversion.json)

**Terminology** · collective work extraction · population inversion · spin discharge · unknown Hamiltonian axis

**Open at this revision.** [What is the optimal additive work loss, and how much local circuit cost does axis-independent discharge require?](https://github.com/GoGoKo699/Blind-Spin-Inversion/blob/3af267ef7631215966dae6ddc5c98dd57adff8bc/README.md#L3-L9)

## Catalytic-Engine-Work

**Can two engines with the same efficiency limit deliver different amounts of work near that limit?**

With a d-level catalyst the attainable mean work scales as d⁻². A collective stroke on d fresh pairs gives exponentially little work in the same near-Carnot regime.

**Conditions and limits.** This comparison uses unit gaps, a specified golden-ratio temperature setting and efficiency within 8/d² of Carnot. The catalyst may return correlated. Work per stroke does not fix power.

[Original source](https://github.com/GoGoKo699/Catalytic-Engine-Work/blob/bcfb86058db0fb3c6b5873fc8bb2534b0f3026c5/README.md#L3-L28) · [Project record](../projects/Catalytic-Engine-Work.json)

**Terminology** · Carnot efficiency · quantum heat engine · thermal catalysis

## Catalytic-Work-Depth

**How much catalyst memory can shorten a battery discharge circuit?**

Subtract one from the odd half-length of the ring, divide by twice the allowed circuit depth and round down. This gives the minimum uniform catalyst qubits per site.

**Conditions and limits.** The half-length is odd. Antipodal pairs have thermal marginals, the catalyst returns exactly, and product-state preparation leaves the first discharge at native depth.

[Original source](https://github.com/GoGoKo699/Catalytic-Work-Depth/blob/7a1852e6045e02063c6fc183716ea70be0a84cfd/README.md#L3-L9) · [Project record](../projects/Catalytic-Work-Depth.json)

**Terminology** · quantum battery · work extraction

## Classical-Cost-of-Quantum-Clicks

**Can a time-symmetric quantum click record force a classical model to dissipate entropy?**

At fixed efficiency, positive total variation error below threshold forces quadratic entropy cost in oscillation frequency. At or above threshold the cost eventually vanishes. For rare detections the log-likelihood deficit of low-dissipation rivals reaches order one after order inverse efficiency independent gaps.

**Conditions and limits.** The threshold uses continuous waiting times, fixed positive efficiency and fixed positive total variation error. Classical rivals are finite stationary Markov jump processes with states even under time reversal.

[Original source](https://github.com/GoGoKo699/Classical-Cost-of-Quantum-Clicks/blob/f52c845af7a01a628ec8728b57ac447a1a522bb1/README.md#L3-L52) · [Project record](../projects/Classical-Cost-of-Quantum-Clicks.json)

**Terminology** · binned waiting times · classical simulation · clock resolution · continuous waiting times · elapsed gaps · entropy per click · independent gaps · photon clicks · rare clicks · rare detection · relative entropy per gap · vanishing detection efficiency · waiting times

**Open at this revision.** [At fixed detection efficiency and positive total variation error below threshold, what is the sharp quadratic prefactor of classical entropy production per click?](https://github.com/GoGoKo699/Classical-Cost-of-Quantum-Clicks/blob/f52c845af7a01a628ec8728b57ac447a1a522bb1/README.md#L29-L42)

**References and methods used** · [How much classical memory can one photon count distribution certify?](../answers/dynamics-m-r.md#quantum-fluorescence-markov-cost) · [Can two ways of recording the same qubit clicks require different amounts of classical memory?](../answers/dynamics-m-r.md#quantum-waiting-time-aliasing)

## Collective-Fluctuation-Work

**When can an engine that treats the two sites in every pair identically extract the full work per copy?**

The unrestricted limiting work density survives exactly when the fuel and the Gibbs state of equal entropy have equal purity. For groups of three their third moments must also agree.

**Conditions and limits.** The source is fixed, strictly passive and full rank. A joint unitary can couple different groups but must respect permutations separately within each fixed group.

[Original source](https://github.com/GoGoKo699/Collective-Fluctuation-Work/blob/30c7890d48cba0034389470be332baa5c4ec7dfd/README.md#L11-L76) · [Project record](../projects/Collective-Fluctuation-Work.json)

**Terminology** · one bit feedback

**References and methods used** · [How much extra work can one feedback bit extract from Bell pairs?](../answers/thermodynamics-m-r.md#quantum-feedback-work)

**Referenced by** · [How much extra work can one feedback bit extract from Bell pairs?](../answers/thermodynamics-m-r.md#quantum-feedback-work)

## Collective-Work-Thresholds

**How many nearly thermal copies are needed to extract useful work?**

The first positive work needs a block inversely proportional to perturbation size. Recovering one quarter of available mean work needs inverse-square growth.

**Conditions and limits.** The finite energy lattice has a smooth diagonal perturbation departing from the positive-temperature Gibbs curve at first order. Global cyclic unitaries are allowed.

[Original source](https://github.com/GoGoKo699/Collective-Work-Thresholds/blob/79689300d19dc8cda1d8ddd3f02fd755ef1d0ee8/README.md#L3-L11) · [Project record](../projects/Collective-Work-Thresholds.json)

**Terminology** · work activation

**References and methods used** · [Can uncertain energy levels change how many copies are needed to extract work?](../answers/thermodynamics-m-r.md#quantum-work-activation)

**Referenced by** · [Can uncertain energy levels change how many copies are needed to extract work?](../answers/thermodynamics-m-r.md#quantum-work-activation)

## Fermionic-Reset-Complexity

**Can interactions reduce the loss needed to reset an unknown fermionic register?**

Parity-preserving interactions can use less integrated damping than optimal Gaussian control, even at high precision.

**Conditions and limits.** A single Markovian vacuum-loss port is available. Every branch obeys the action cap, and half-diamond error tests correlations with an external reference.

[Original source](https://github.com/GoGoKo699/Fermionic-Reset-Complexity/blob/6fbc469231d083ecb2c17afd408a81f813f019ab/README.md#L3-L5) · [Project record](../projects/Fermionic-Reset-Complexity.json)

**Terminology** · loss action · vacuum replacement

**Open at this revision.** [For interacting reset with every mode retained and no pure auxiliary workspace, what is the exact action frontier for three or more modes?](https://github.com/GoGoKo699/Fermionic-Reset-Complexity/blob/6fbc469231d083ecb2c17afd408a81f813f019ab/README.md#L55-L57)

**Referenced by** · [How sparse can phase noise be while retaining fast reset through one boundary port?](../answers/dynamics-m-r.md#noise-assisted-fermionic-reset)

## Fermionic-Work-Threshold

**How many quartic interactions first unlock positive mean work from a fermionic battery?**

For a first nonzero Majorana moment of degree 2m with 4 ≤ 2m ≤ N, the exact cost is m−1 rotations in ⌈log₃ m⌉ parallel layers. One circuit attains both minima.

**Conditions and limits.** Work counts the mean drop in unit-gap occupation energy. Gaussian controls and all-to-all access are free. Simultaneous rotations use disjoint quartets.

[Original source](https://github.com/GoGoKo699/Fermionic-Work-Threshold/blob/24070258dcecace71e78b15a3467239cf729ceef/README.md#L3-L27) · [Project record](../projects/Fermionic-Work-Threshold.json)

**Terminology** · fermionic battery · Gaussian passivity · Majorana correlation degree

## Finite-Bath-Coherence-Frontier

**Which finite thermal bath best preserves qubit coherence during relaxation?**

A single equally spaced Gibbs ladder maximizes the coherence gain. Adjacent energy-conserving rotations can be chosen by solving one scalar equation.

**Conditions and limits.** The relaxation probability must be feasible. Both bath dimension and spectral span limit the ladder length.

[Original source](https://github.com/GoGoKo699/Finite-Bath-Coherence-Frontier/blob/bb6a5fe9e9041042ee88fb3b55cc7179a2415536/README.md#L3-L13) · [Project record](../projects/Finite-Bath-Coherence-Frontier.json)

**Terminology** · energy-conserving rotations · Gibbs ladder
