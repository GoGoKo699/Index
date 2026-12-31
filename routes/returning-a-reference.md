# How expensive is it to return a quantum phase reference after a measurement?

Specify when the reference returns, whether abstention is allowed and how much charge can persist between signals. The size of the initial token alone does not fix these costs.

## Finite-Phase-Reference-Tradeoff

With equal signal count and token span, optimizing each token separately gives the same asymptotic order of abstention with or without exact return. The four-signal example separates the finite costs.

[Original evidence](https://github.com/GoGoKo699/Finite-Phase-Reference-Tradeoff/blob/46451e44f7ed03b2d82b65be36e00e3a4fa01884/README.md#L35-L45) · [Project overview and related results](../answers/communication-a-f.md#finite-phase-reference-tradeoff)

## Quantum-Heralded-Phase-Reference

For two signs in triples, a restored two-level token alone gives success 1/4. Waiting until the word ends raises success to 5/16 on two levels or 7/16 on three.

[Original evidence](https://github.com/GoGoKo699/Quantum-Heralded-Phase-Reference/blob/13c2b2ee2036b22b4b60c1f6b17378c95f306554/README.md#L29-L33) · [Project overview and related results](../answers/communication-m-r.md#quantum-heralded-phase-reference)

## Streaming-Phase-Reference-Readout

For n signs in triples with error-free conclusive readout and exact return on success, a retained charge span of order n^(1/3) suffices and is necessary for nonvanishing success. Matching unrestricted success requires faster growth.

[Original evidence](https://github.com/GoGoKo699/Streaming-Phase-Reference-Readout/blob/9481617f2530c9ce331224cafe3f4a73d2c930d7/README.md#L34-L40) · [Project overview and related results](../answers/communication-s-z.md#streaming-phase-reference-readout)

**Terminology** · exact return · heralded readout · phase reference reuse · phase token · reusable quantum reference frame

[Structured record](../routes/returning-a-reference.json) · [All questions and methods](../guide.md)
