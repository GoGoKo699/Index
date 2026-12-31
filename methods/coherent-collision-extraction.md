# How can I cancel unknown root phases without measuring the surviving label?

**Heralded amplitude powers by coherent collisions**

**Requirements.** Independent copies of an unknown pure state in a known basis share their amplitudes within an extraction batch. The power is a fixed integer of at least two.

**Conclusion.** Coherently sort labels, identify an eligible repeated run and uncompute the residual information on success. The normalized output amplitudes are powers of the original ones, so phases of the corresponding root order cancel.

**Limits.** Exact extraction is heralded in the ideal gate model. The complement application keeps each recovery batch within one phase block. Arbitrary continuous phases need a separate analysis.

## Quantum-Coherent-Collisions

Extracts the exact powered state on success and includes pilot copies and failures in the expected copy cost.

[Original evidence](https://github.com/GoGoKo699/Quantum-Coherent-Collisions/blob/f24d6e6d69d5f7b830c313318b20396bf8e58773/README.md#L5-L50) · [Project overview and related results](../answers/algorithms-m-r.md#quantum-coherent-collisions)

## Quantum-Complement-Phase-Persistence

Restricts the extractor to one block of persistent phases, then reflects the balanced positive subset state about the uniform state to sample its complement.

[Original evidence](https://github.com/GoGoKo699/Quantum-Complement-Phase-Persistence/blob/db19e27a79954200c66ea59fba1e2727fe0c6cac/README.md#L3-L44) · [Project overview and related results](../answers/algorithms-m-r.md#quantum-complement-phase-persistence)

**Terminology** · coherent amplitude powers · complement sampling · occupation compiler · phase persistence

[Structured record](../methods/coherent-collision-extraction.json) · [All questions and methods](../guide.md)
