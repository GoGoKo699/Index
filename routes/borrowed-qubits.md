# When can borrowed qubits replace initialized workspace?

Check whether the helper must return exactly for every input or whether its joint error is charged. State preparation, unitary compilation and excitation-conserving gates impose different constraints.

## Borrowed-Qubit-State-Preparation

At trace error 1/64, typical cubic phase states need one layer with initialized work, three with mixed work and four when correlations with a reference are tested. Shared near-minimal gate budgets raise exact borrowed depth to linear order.

[Original evidence](https://github.com/GoGoKo699/Borrowed-Qubit-State-Preparation/blob/8157f9a654e6f04ac380710700f1b6ce9f7a2ec3/README.md#L30-L44) · [Project overview and related results](../answers/control-a-f.md#borrowed-qubit-state-preparation)

## Hopf-Frame-Compilation

For phase-dressed frames with zero initialized helpers and exact borrowed return at error 1/64, seven logical qubits need one borrowed wire. Four or fewer logical qubits cannot meet the target with any borrowed budget.

[Original evidence](https://github.com/GoGoKo699/Hopf-Frame-Compilation/blob/fbcb5ce97487e41ba5966712a9d3174be178b7ff/README.md#L136-L148) · [Project overview and related results](../answers/control-g-l.md#hopf-frame-compilation)

## Quantum-Borrowed-Ancilla-Cost

For CCZ built from excitation-conserving two-qubit gates, error includes the borrowed register and its correlations. Randomization squares the optimal deterministic half-diamond error.

[Original evidence](https://github.com/GoGoKo699/Quantum-Borrowed-Ancilla-Cost/blob/8702e6b06b3e0907aa5ede71aea34ed77f43de6d/README.md#L3-L16) · [Project overview and related results](../answers/control-m-r.md#quantum-borrowed-ancilla-cost)

**Terminology** · borrowed qubits · clean ancillas · dirty ancillas · exact ancilla return · T depth · uninitialized ancillas · workspace initialization

[Structured record](../routes/borrowed-qubits.json) · [All questions and methods](../guide.md)
