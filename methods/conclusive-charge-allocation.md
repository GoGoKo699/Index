# How much charge range is needed to read a stream without errors and return the phase token at the end?

**Coherent charge allocation for a returned phase reference**

**Requirements.** Each independent sign arrives in three aligned copies. A balanced two-level token supplies a shared phase. The receiver must respond immediately and may abstain, but cannot give a wrong label. It must restore the token on complete success.

**Conclusion.** Track the conclusive charge weights, preserve coherence between charges and redistribute weight inward near the boundaries. Apply the final pairing rule to recover the token.

**Limits.** For n signs a span of order n^(1/3) suffices for a nonvanishing success probability. Matching the unlimited-span limiting probability requires a ratio to n^(1/3) that diverges. Mandatory one-copy guesses define a different task.

## Quantum-Heralded-Phase-Reference

Derives the per-sign charge budget and the final pairing rule, allowing the token to change between signs.

[Original evidence](https://github.com/GoGoKo699/Quantum-Heralded-Phase-Reference/blob/13c2b2ee2036b22b4b60c1f6b17378c95f306554/README.md#L29-L33) · [Project overview and related results](../answers/communication-m-r.md#quantum-heralded-phase-reference)

## Streaming-Phase-Reference-Readout

Allocates the budget across a growing word and separates the two success criteria.

[Original evidence](https://github.com/GoGoKo699/Streaming-Phase-Reference-Readout/blob/9481617f2530c9ce331224cafe3f4a73d2c930d7/README.md#L34-L40) · [Project overview and related results](../answers/communication-s-z.md#streaming-phase-reference-readout)

**Terminology** · abstention · binary phase readout · charge span · terminal return

[Structured record](../methods/conclusive-charge-allocation.json) · [All questions and methods](../guide.md)
