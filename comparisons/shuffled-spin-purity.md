# When does retaining the slot labels let the yield grow with the batch size?

The sender applies a unitary to travelling Bell halves and clean zeros. All wires arrive with phase flips at probability 1/8 and unflagged replacement at probability 1/5. Yield is measured per supplied batch.

**Limits.** Distillation uses many independent batches at each fixed size. A separate one-block guarantee against every allowed permutation uses different input and noise assumptions.

## Complete loss of order with a variable fraction of clean inputs.

The yield vanishes at the exact critical clean fraction, about 14.759482%. A 15% budget suffices for positive yield.

[Original evidence](https://github.com/GoGoKo699/Shuffled-Qubit-Purity-Threshold/blob/2272f1209c7e2bbdbc6672677ae0f025d13ede3a/README.md#L9-L13) · [Project overview and related results](../answers/communication-s-z.md#shuffled-qubit-purity-threshold)

## One clean input per five travellers and a fresh hidden set of 45% fixed slots.

A second random permutation attains the optimal order of growth, a positive constant.

[Original evidence](https://github.com/GoGoKo699/Anonymous-Bell-Distillation/blob/fb60ab2ff88f561eb95f4ec44ede81bc4bd73406/README.md#L15-L23) · [Project overview and related results](../answers/communication-a-f.md#anonymous-bell-distillation)

## The same clean budget with a variable hidden pin fraction.

The whole-batch upper bound includes equality at the transition near 48.0894%. At 49% the yield grows linearly.

[Original evidence](https://github.com/GoGoKo699/Partial-Shuffle-Entanglement/blob/bff201c2d4ad6aad939115c5e0fb3080cc147041/README.md#L32-L38) · [Project overview and related results](../answers/communication-m-r.md#partial-shuffle-entanglement)

[Structured record](../comparisons/shuffled-spin-purity.json) · [All questions and methods](../guide.md)
