# How can I read a bit after two unknown Clifford gates when training only shows each gate separately?

**Learning signed Pauli actions from paired examples**

**Requirements.** Each pair consists of independently prepared registers sharing the hidden sign, input direction and single gate. The receiver can retain the first register until the second arrives. Known-sign examples are also available.

**Conclusion.** Learn each unsigned action from pairs, calibrate signs separately and compose the learned actions by binary matrix multiplication. Read the fresh specimen with the resulting signed Pauli measurement.

**Limits.** The polynomial-time guarantee uses ideal visibility. Under the stated reduced-visibility model the sample bound survives for nonadaptive recovery but the supplied decoder may take exponential time.

## Compositional-Quantum-Readout

Uses paired examples and 4n noiseless known-sign calibrations for either order. Immediate measurement of every training register incurs an exponential sample lower bound for a fixed advantage.

[Original evidence](https://github.com/GoGoKo699/Compositional-Quantum-Readout/blob/5258833e405a2afe4aba2ac7693ae154ca86bef3/README.md#L3-L13) · [Project overview and related results](../answers/learning-a-f.md#compositional-quantum-readout)

**Terminology** · Clifford learning · operator composition · Pauli signs · quantum training memory

[Structured record](../methods/paired-pauli-readout.json) · [All questions and methods](../guide.md)
