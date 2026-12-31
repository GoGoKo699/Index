# Sensing, metrology and imaging — G-L

[All questions in this subject](../subjects/sensing.md) · [All subjects](../README.md)

## Hidden-Vacancy-Spectroscopy

**Can a hidden vacancy reveal interactions that a filled atom array conceals?**

The filled square cannot distinguish the two bond maps. With one hidden vacancy, 61 images are necessary and sufficient for 95% success at the specified readout.

**Conditions and limits.** The four-site Ramsey experiment removes one uniformly random atom before each interaction and discards the common analyzer phase.

[Original source](https://github.com/GoGoKo699/Hidden-Vacancy-Spectroscopy/blob/817296b6f0bc6b095dcbffc1021e5fb7ed31740f/README.md#L3-L7) · [Project record](../projects/Hidden-Vacancy-Spectroscopy.json)

**Terminology** · empty trap · Ramsey imaging

## Kerr-Phase-Query-Thresholds

**How many Kerr gate calls allow increasingly accurate global phase estimation?**

The threshold is three forward calls with known linear phase, four with a common unknown phase lasting at least four calls and five with affine drift.

**Conditions and limits.** The persistence of the nuisance phase matters. Resets after blocks of two calls raise the requirement to six.

[Original source](https://github.com/GoGoKo699/Kerr-Phase-Query-Thresholds/blob/7ce356380876cad5fc34028478680ec799166fd7/README.md#L3-L5) · [Project record](../projects/Kerr-Phase-Query-Thresholds.json)

**Terminology** · frequency drift · Kerr nonlinearity

**Open at this revision.** [With three identical calls, a fixed absolutely continuous target-phase prior and independent linear phase uniform on a known-center interval, what is the optimal estimation rate as the interval shrinks?](https://github.com/GoGoKo699/Kerr-Phase-Query-Thresholds/blob/7ce356380876cad5fc34028478680ec799166fd7/README.md#L80-L80)

**References and methods used** · [Can a single decoder protect every logical input against every allowed polynomial phase drift?](../answers/communication-m-r.md#quantum-detuning-coding)

**Referenced by** · [Can a single decoder protect every logical input against every allowed polynomial phase drift?](../answers/communication-m-r.md#quantum-detuning-coding)

## Lattice-Hidden-Metrology

**Does high optical sensitivity ensure that the angle can be estimated efficiently?**

The construction separates measurement sensitivity from the computational cost of estimating the angle.

**Conditions and limits.** This is a conditional separation for a supplied coherent light source and a passive mode mixer.

[Original source](https://github.com/GoGoKo699/Lattice-Hidden-Metrology/blob/8cdd6230160d588681377b8cff001151fd35d4fb/README.md#L3-L5) · [Project record](../projects/Lattice-Hidden-Metrology.json)

## Loss-Aware-Optical-Reading

**How can a single-photon phase reader adapt to known path losses?**

The proposed protocol retunes the incident photon for loss and required reliability while keeping a fixed decoder in the applicable regimes.

**Conditions and limits.** The four-path and eight-mode designs have reference calculations and synthetic records. Experimental performance remains unmeasured.

[Original source](https://github.com/GoGoKo699/Loss-Aware-Optical-Reading/blob/20cabd06edd36564192dec9f1413ad7fd84d15d9/README.md#L3-L24) · [Project record](../projects/Loss-Aware-Optical-Reading.json)

**Terminology** · path encoding · phase discrimination

## Loss-Limited-Quantum-Phase-Reference

**How well can two stations recover single-photon phase information after reference loss?**

A shaped two-mode reference and local parity readout attain the optimum. The missing fraction of ideal Fisher information falls inversely with launched reference photon count.

**Conditions and limits.** Link transmissivities are fixed with at least one imperfect link. Loss records are inaccessible and every trial counts.

[Original source](https://github.com/GoGoKo699/Loss-Limited-Quantum-Phase-Reference/blob/1d2399330ec4dca869ae69a156c12fbdb0ca5cba/README.md#L3-L11) · [Project record](../projects/Loss-Limited-Quantum-Phase-Reference.json)

**Terminology** · faint light

**Referenced by** · [Can a lossy optical reference still reveal the phase of an unheralded photon?](../answers/sensing-s-z.md#weak-light-loss-readout)
