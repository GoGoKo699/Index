# How should I compare noisy copies of one fixed pure source with a maximally mixed source?

**Noise-weighted collective purity measurement**

**Requirements.** Copies share one source and pass independently through calibrated local noise. The first example uses a fixed Haar draw and homogeneous depolarization. The second treats arbitrary fixed pure sources under product unital qubit channels.

**Conclusion.** Weight pair correlations by the known noise and measure the collective observable. For the product unital minimax guarantee, pure-state Pauli duality and physical positivity control the signal for each source.

**Limits.** An average over pure states does not imply a worst-case bound. The stated minimax rate requires the collision factor C to be at least 2/d in dimension d.

## Collective-Purity-Advantage

Uses the depolarizing pattern to weight Pauli correlations and matches the collective lower bound for constant average error.

[Original evidence](https://github.com/GoGoKo699/Collective-Purity-Advantage/blob/05730a0509b3f83e544b2709fa9fe685339e011d/README.md#L3-L16) · [Project overview and related results](../answers/learning-a-f.md#collective-purity-advantage)

## Quantum-Purity-Noise-Budget

Extends the observable to calibrated unital noise and obtains worst-case copy count of order 1/√C at fixed error in the stated regime.

[Original evidence](https://github.com/GoGoKo699/Quantum-Purity-Noise-Budget/blob/26f8a84960aa8a4321b83c599842571273b70935/README.md#L3-L92) · [Project overview and related results](../answers/learning-m-r.md#quantum-purity-noise-budget)

**Terminology** · Haar average · Pauli correlations · purity testing · unital qubit noise

[Structured record](../methods/noise-weighted-purity.json) · [All questions and methods](../guide.md)
