# Control, circuits and architecture — S-Z

[All questions in this subject](../subjects/control.md) · [All subjects](../README.md)

## Spectator-Leakage-Phase-Threshold

**Does canceling leakage also preserve an inaccessible spectator's coherence?**

Joint cancellation of first-order leakage and the second-order relative return phase is possible exactly when detuning magnitude times pulse duration exceeds pi.

**Conditions and limits.** The spectator shifts the unwanted level by opposite detunings in two sectors. Both sectors share the same controls in a three-level gate model.

[Original source](https://github.com/GoGoKo699/Spectator-Leakage-Phase-Threshold/blob/539a7296bbd37fdff4de0401c490591a2f0f145b/README.md#L3-L28) · [Project record](../projects/Spectator-Leakage-Phase-Threshold.json)

**Terminology** · pulse shaping

## Stabilizer-Purification-Thresholds

**How many copies first allow universal qubit purification using stabilizer operations?**

Four copies suffice with heralding and five when every run must return an output. Both thresholds are minimal.

**Conditions and limits.** The copies are independently depolarized. The constructions improve fidelity for every target direction over a specified noise interval.

[Original source](https://github.com/GoGoKo699/Stabilizer-Purification-Thresholds/blob/09c8db473776b4d01b1627f79d7788e0eb805577/README.md#L3-L12) · [Project record](../projects/Stabilizer-Purification-Thresholds.json)

**Terminology** · heralded purification

## Thermal-Graph-State-Scheduling

**Can flexible emission order reduce coherent memory for thermal graph states?**

On three-regular edge expanders, every fixed order needs linear memory. A schedule chosen from the preparation branch uses at most logarithmic memory. For sublinear coherent memory, a joint stabilizer measurement reveals at least a linear number of bits about the order on these expanders.

**Conditions and limits.** The result holds in a specified temperature interval at fixed global trace error. Released qubits cannot be revisited and the full labeled state is scored.

[Original source](https://github.com/GoGoKo699/Thermal-Graph-State-Scheduling/blob/040c02b961f914df34a7a6eac748214fa050be07/README.md#L3-L49) · [Project record](../projects/Thermal-Graph-State-Scheduling.json)

**Terminology** · emission order

## Thermal-Reservoir-Rate-Flatness

**Does relaxation-rate flexibility change the accuracy of local thermal state preparation?**

Exactly flat rates give exponential error decay in jump diameter. Any fixed nonzero allowed variation below one permits superexponential decay.

**Conditions and limits.** The one-dimensional fermion chain has fixed positive temperature. The comparison uses worst-case stationary occupation error across momenta.

[Original source](https://github.com/GoGoKo699/Thermal-Reservoir-Rate-Flatness/blob/92aa8b751209276ee6e29531203ce1d14af8a6a0/README.md#L3-L11) · [Project record](../projects/Thermal-Reservoir-Rate-Flatness.json)

**Terminology** · relaxation rate

**Open at this revision.** [For rate variation η\_R = exp(−αR) with α strictly between zero and κ, what is the optimal leading coefficient of the superexponential stationary covariance accuracy law?](https://github.com/GoGoKo699/Thermal-Reservoir-Rate-Flatness/blob/92aa8b751209276ee6e29531203ce1d14af8a6a0/README.md#L20-L20)

## Upstream-Electron-Preparation

**Can an upstream pulse prepare a prescribed outgoing electron with perfect fidelity at equal splitting?**

Perfect preparation requires unbounded source energy. An explicit pulse achieves the minimum energy for every positive fidelity below one.

**Conditions and limits.** The guarantee concerns full-state fidelity at equal splitting in the ideal input class.

[Original source](https://github.com/GoGoKo699/Upstream-Electron-Preparation/blob/994c845fca95f065625be0e1852b9096c6f138e2/README.md#L53-L67) · [Project record](../projects/Upstream-Electron-Preparation.json)

**Terminology** · quantum Hall

## Weak-Ising-Gate-Cost

**What Bell-pair stock implements a distributed layer of n disjoint ZZ rotations of strength 1/n?**

Exact simulation costs n Bell pairs. At small whole-channel half-diamond error ε and n≥1/ε the cost is Θ(log(1/ε)). Coherent selection from a sampled list realizes the upper bound.

**Conditions and limits.** Free local operations and two-way classical communication. The stock bounds every branch, with all outcomes included in the channel. Leading approximate constants remain open.

[Original source](https://github.com/GoGoKo699/Weak-Ising-Gate-Cost/blob/89c62989b53479aa9136d970759b747298847041/README.md#L3-L7) · [Project record](../projects/Weak-Ising-Gate-Cost.json)

**Terminology** · remote ZZ rotations

**References and methods used** · [How little can exact dense coding disturb a finite shared catalyst?](../answers/communication-a-f.md#catalytic-dense-coding)

**Referenced by** · [How little can exact dense coding disturb a finite shared catalyst?](../answers/communication-a-f.md#catalytic-dense-coding)
