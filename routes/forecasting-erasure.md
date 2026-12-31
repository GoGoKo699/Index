# How many bits of advance warning about losses can improve a quantum memory?

A forecast selects an encoder before the loss. A flagged erasure only tells the receiver what was lost. Count finite labels separately from bits per site per round.

## Quantum-Erasure-Converse

With a fixed code and independent flagged erasures at a fixed rate strictly between zero and one half, optimal log message size stays within a bounded number of qubits of the normal approximation at fixed nontrivial error.

[Original evidence](https://github.com/GoGoKo699/Quantum-Erasure-Converse/blob/1882031e87316637e8fe802f8241d671ae308f0c/README.md#L3-L5) · [Project overview and related results](../answers/communication-m-r.md#quantum-erasure-converse)

## Predictive-Erasure-Memory

For eight sites and any two losses, exactly three forecast labels suffice to preserve four logical qubits and replenish two zeros with two arbitrary residual wires.

[Original evidence](https://github.com/GoGoKo699/Predictive-Erasure-Memory/blob/92c576bd6e8e53c7001a84e7042483070ec0e67d/README.md#L19-L23) · [Project overview and related results](../answers/storage-m-r.md#predictive-erasure-memory)

## Quantum-Memory-Record-Capacity

At 25% loss in the reusable array, raising storage from 1/4 to 1/2 logical qubit per site costs about 0.0737613 preview bits per site each round without measurements or a final message.

[Original evidence](https://github.com/GoGoKo699/Quantum-Memory-Record-Capacity/blob/b324e6da1cb1197d104349e6067efadd7809a614/README.md#L7-L14) · [Project overview and related results](../answers/storage-m-r.md#quantum-memory-record-capacity)

**Terminology** · advance loss information · adversarial erasures · erasure channel · erasure preview · forecast rate · loss mask · predictive encoding

[Structured record](../routes/forecasting-erasure.json) · [All questions and methods](../guide.md)
