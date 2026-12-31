# What can parallel quantum queries recover after some oracle outputs are lost?

Specify whether the number of marks is supplied, what the oracle does and whether the goal is the count or every address. A known lost port position does not reveal the missing data.

## Quantum-Parallel-Marked-Set

Given that exactly one of N addresses is marked, for N at least eight, one missing phase-query port permits exact recovery at the optimal call budget without protected memory. With four fixed losses, the required fraction of N calls tends to one.

[Original evidence](https://github.com/GoGoKo699/Quantum-Parallel-Marked-Set/blob/43f8d9a8b2b87102b98a7d341db0b746bcf5ac07/README.md#L3-L11) · [Project overview and related results](../answers/algorithms-m-r.md#quantum-parallel-marked-set)

## Quantum-Hamming-Weight-Query-Depth

At floor(3n/5) simultaneous bit queries and two flagged losses, optimal worst-case success tends to 0.771137 for the weight and 0.761567 for the entire string. Encoding checksums in the port order needs no protected memory.

[Original evidence](https://github.com/GoGoKo699/Quantum-Hamming-Weight-Query-Depth/blob/58c18b3deeeb76359817b6adcbc5a7a3cfa01499/README.md#L28-L34) · [Project overview and related results](../answers/algorithms-m-r.md#quantum-hamming-weight-query-depth)

**Terminology** · flagged port loss · Hamming weight · marked set · parallel query complexity · quantum counting

[Structured record](../routes/missing-oracle-outputs.json) · [All questions and methods](../guide.md)
