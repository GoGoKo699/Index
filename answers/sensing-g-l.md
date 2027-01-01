# Sensing, metrology and imaging — G-L

[All questions in this subject](../subjects/sensing.md) · [All subjects](../README.md)

## Gaussian-Noise-Spectroscopy

**What spectral resolution can one bounded sensor attain from N independent Gaussian trajectories of duration T?**

At fixed duration T the optimal worst-case expected Wasserstein distance decreases only as log log N / log N. At intermediate durations it scales as 1/T. A coherent time register reaches the statistical floor of order 1/√N for T of order √N.

**Conditions and limits.** The unknown spectrum is a probability measure on frequencies from zero to one. A bounded sensor probes independent Gaussian field realizations with ideal control. Classical search can be expensive.

[Original source](https://github.com/GoGoKo699/Gaussian-Noise-Spectroscopy/blob/57b38e6eeccda27ac2bf07f27349064c1aef73ec/README.md#L3-L15) · [Project record](../projects/Gaussian-Noise-Spectroscopy.json)

**Terminology** · coherent time sampling · Gaussian noise spectroscopy · Ramsey windows · Wasserstein distance

## GHZ-Reference-Loss

**How do attenuation and entanglement depth set the local photon cap needed to read a GHZ sign without a shared phase?**

To keep visibility bounded away from zero, the required photon cap per site is of order √(n/d) without loss at depth d. Any fixed positive attenuation with nonzero transmission restores a cap linear in n, even at full depth. With depth at most n/2 and a mean constraint, small-budget visibility is linear in the ratio of mean photons to the fixed-contrast scale.

**Conditions and limits.** Only the reference suffers loss. The signal and reference share an independent unknown phase at each site. The visibility law assumes transmissivity bounded away from zero.

[Original source](https://github.com/GoGoKo699/GHZ-Reference-Loss/blob/41e7d18491e4c66bcd329531544c69d56e2db64a/README.md#L3-L28) · [Project record](../projects/GHZ-Reference-Loss.json)

**Terminology** · distributed phase reference · entanglement depth · GHZ sign measurement · mean photon budget · reference photon loss

## Hidden-Phase-Flip-Metrology

**What global phase precision survives a bounded number of unannounced sign flips fixed before private randomization?**

Write η = 1−2t/N for up to t hidden π shifts among N calls. If t diverges and η√N tends to positive infinity, optimal global circular risk is asymptotic to (1−η²)/(Nη²). A majority margin of order √N or smaller rules out consistent estimation.

**Conditions and limits.** The adversary fixes the sign pattern before private random assignments. The result addresses π shifts specifically.

[Original source](https://github.com/GoGoKo699/Hidden-Phase-Flip-Metrology/blob/72d234559692b16fd08535f1d464fe9e689f5115/README.md#L3-L9) · [Project record](../projects/Hidden-Phase-Flip-Metrology.json)

**Terminology** · adversarial phase estimation · circular risk · hidden sign flips · spin squeezing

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
