# How does one retained qubit help with purification and binary readout?

A receiver interacts with a sequence of fresh qubits and keeps one memory qubit. The purification examples have spectrum (3/4, 1/4) and independent unflagged replacement by the maximally mixed state with probability N^(−3/2). The thermal example instead has ideal memory.

**Limits.** N sets the storage noise in both purification experiments. Only the general purification stream has the stated fixed copy budget. The thermal detector makes two decisions about known states and scores discrimination bias instead of output infidelity.

## Weak-SWAP filtering with restarts and no fixed retry cap.

The infidelity floor is asymptotic to N^(−3/4)/√2.

[Original evidence](https://github.com/GoGoKo699/Quantum-Weak-Swap-Purification/blob/4e77099caa1c48669186f20e4469690c18a155cf/README.md#L16-L20) · [Project overview and related results](../answers/control-m-r.md#quantum-weak-swap-purification)

## A general stream using exactly N copies, with amplification followed by damping.

The optimal leading error coefficient is one, giving infidelity (1 + o(1))/N.

[Original evidence](https://github.com/GoGoKo699/Quantum-Purification-Memory/blob/631b6687fb9201118ec6bf3816bff7d08bd2d9eb/README.md#L7-L11) · [Project overview and related results](../answers/control-m-r.md#quantum-purification-memory)

## One ideal qubit accumulates a centered thermal tilt through two parity rotations.

The early tilt bias reaches 0.944888 to six decimals, above the population score. At the later time even an unrestricted detector loses that advantage.

[Original evidence](https://github.com/GoGoKo699/Quantum-Mpemba-Readout/blob/5d9f40f4db017495445760045f6a087331599f94/README.md#L16-L24) · [Project overview and related results](../answers/dynamics-m-r.md#quantum-mpemba-readout)

[Structured record](../comparisons/one-qubit-purification-noise.json) · [All questions and methods](../guide.md)
