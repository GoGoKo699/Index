# How does losing position labels affect a bit that is invisible to every pair of spins?

Every pair of spins is maximally mixed for each message. Independent depolarization retains visibility r. A secret set of floor(n/2) positions stays fixed and the rest are permuted uniformly.

**Limits.** The approximation need not be an identity at finite size. The seven-spin quantum code supplies an achievable value. The one-bit transition is an asymptotic optimum.

## Seven spins with r = 3/4 and three fixed positions.

The parity code succeeds about 69.29% of the time versus 81.9% with intact labels. A total-spin code attains 72.38% with or without pins.

[Original evidence](https://github.com/GoGoKo699/Locally-Thermal-Memory/blob/a2af322a52dc2ac1c740595462af1116fd17661b/README.md#L3-L27) · [Project overview and related results](../answers/storage-g-l.md#locally-thermal-memory)

## Growing registers with vanishing visibility.

Replacing the channel by independent noise at visibility scaled by the pinned fraction costs at most order r in trace distance, even with a reference.

[Original evidence](https://github.com/GoGoKo699/Partial-Shuffle-Entanglement/blob/bff201c2d4ad6aad939115c5e0fb3080cc147041/README.md#L40-L44) · [Project overview and related results](../answers/communication-m-r.md#partial-shuffle-entanglement)

## Optimal one-bit recovery without a reference.

The 75% point shifts to r√n/2 ≈ √(2 ln n), including entangled encoders.

[Original evidence](https://github.com/GoGoKo699/Locally-Thermal-Memory/blob/a2af322a52dc2ac1c740595462af1116fd17661b/README.md#L23-L27) · [Project overview and related results](../answers/storage-g-l.md#locally-thermal-memory)

[Structured record](../comparisons/hidden-pins-one-bit.json) · [All questions and methods](../guide.md)
