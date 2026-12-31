# How much does keeping the option to return a quantum reference cost?

Store n identical pure qubits with D quantum levels and free classical records. A later comparison has zero false positives and an efficiency deficit of order 1/n.

**Limits.** Only one request is executed. Requiring exact full-memory comparison efficiency at every n instead raises the dimension to n+1.

## The reference will only be compared with one later qubit.

The required number of levels is log₂ log₂ n + O(1).

[Original evidence](https://github.com/GoGoKo699/Universal-Comparison-Memory/blob/67d39fedfab0c26971bf518bbd7cf4d90ceccf10/README.md#L3-L32) · [Project overview and related results](../answers/storage-s-z.md#universal-comparison-memory)

## The same encoder must also let a later request select whole-block return with fidelity tending to one.

D − log₂ log₂ n must tend to positive infinity. Any diverging excess suffices.

[Original evidence](https://github.com/GoGoKo699/Quantum-Measurement-Retention/blob/a7f4be49111cf1f7e42b9588317a2ba7628aeb57/README.md#L13-L24) · [Project overview and related results](../answers/storage-m-r.md#quantum-measurement-retention)

[Structured record](../comparisons/reference-comparison-after-storage.json) · [All questions and methods](../guide.md)
