# How can I lower-bound the quantum memory needed to process a stream?

Specify the observable or output and the allowed error. A lower bound on retained levels converts to qubits by taking a base-two logarithm.

## Quantum-Delayed-Syndrome-Decoder

In the odd repetition-block example with phase noise on the flags, exactly matching the optimal decoder takes all n flag qubits. One qubit keeps excess logical error within the phase-flip probability.

[Original evidence](https://github.com/GoGoKo699/Quantum-Delayed-Syndrome-Decoder/blob/5d7d21f5b54628a9df9f1ea59066d14395204722/README.md#L13-L17) · [Project overview and related results](../answers/storage-m-r.md#quantum-delayed-syndrome-decoder)

## Schur-Sampling-Memory

For total spin on two balanced batches of n qubits, tolerance w reduces the required number of coherent levels to order n/(w+1)², with a minimum of one.

[Original evidence](https://github.com/GoGoKo699/Schur-Sampling-Memory/blob/9c83aa5accad6d8cea7cab247e5c3be20f107d27/README.md#L3-L7) · [Project overview and related results](../answers/algorithms-s-z.md#schur-sampling-memory)

## Quantum-Purification-Memory

For purification from independent copies with a known full-rank spectrum and simple leading eigenvalue, even one level less than the output dimension increases the leading infidelity.

[Original evidence](https://github.com/GoGoKo699/Quantum-Purification-Memory/blob/631b6687fb9201118ec6bf3816bff7d08bd2d9eb/README.md#L3-L5) · [Project overview and related results](../answers/control-m-r.md#quantum-purification-memory)

## Quantum-Bath-Memory-Gap

A late parity question can require n−O(1) retained qubits despite a linear bond dimension for the experiment. The requested basis arrives after the input.

[Original evidence](https://github.com/GoGoKo699/Quantum-Bath-Memory-Gap/blob/8cf3ac8867f6ba3b7a270b8ba42cff3963701dad/README.md#L3-L14) · [Project overview and related results](../answers/storage-m-r.md#quantum-bath-memory-gap)

## Quantum-Transient-Detection

For a specific pair of full-rank states, a verifier with any fixed quantum dimension loses exponentially in acceptance at the rare false alarm threshold.

[Original evidence](https://github.com/GoGoKo699/Quantum-Transient-Detection/blob/20be9a01f364c6c94a032eb5a7f5192b54016cf1/README.md#L21-L25) · [Project overview and related results](../answers/learning-m-r.md#quantum-transient-detection)

**Terminology** · classical side information · coherent storage · lower bound on quantum memory · quantum streaming space · streaming quantum algorithms · total spin sampling

[Structured record](../routes/quantum-memory-lower-bounds.json) · [All questions and methods](../guide.md)
