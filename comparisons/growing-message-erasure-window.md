# How does the near-half-survival Bell test change when the message grows?

Physical qubits survive independently. The receiver knows the surviving positions and the encoder must commit before the losses. The score averages Bell success over loss patterns.

**Limits.** The first expansion fixes the logical dimension and varies c after the block limit. The growing message uses c = 1/4 and a different sequence of encoders.

## One logical qubit and survival 1/2 + c/√n. Take large blocks first and then let positive c approach zero.

The optimal limiting upper and lower scores both have expansion 3/4 + 3c²/2 + O(c⁴).

[Original evidence](https://github.com/GoGoKo699/Quantum-Erasure-Crossover/blob/0f79e97e0d818a1b5eec18ac11a85def758623e0/README.md#L3-L21) · [Project overview and related results](../answers/communication-m-r.md#quantum-erasure-crossover)

## Even k = √n logical qubits and survival 1/2 + 1/(4k).

A fixed stabilizer encoder per block length attains about 0.308538. Comparing many masks places the unrestricted upper limit strictly below 0.410914.

[Original evidence](https://github.com/GoGoKo699/Quantum-Erasure-Converse/blob/1882031e87316637e8fe802f8241d671ae308f0c/README.md#L7-L11) · [Project overview and related results](../answers/communication-m-r.md#quantum-erasure-converse)

[Structured record](../comparisons/growing-message-erasure-window.json) · [All questions and methods](../guide.md)
