# Does the same tradeoff between forward calls and inverse calls apply to both of these unitary tests?

F counts forward calls and K counts inverse calls to one unknown unitary. Both boundaries hold up to constant factors in their respective large-dimension regimes.

**Limits.** The inverse-only budgets differ because the promises differ. Call counts alone do not determine elapsed time.

## Distinguish which of two known states the unitary prepares

For separating amplitude ε, the boundary has F(K + 1) + K² of order 1/ε². Inverse calls alone cost order 1/ε.

[Original evidence](https://github.com/GoGoKo699/Inverse-Query-Tradeoffs/blob/98e469c172d7104a1ec6ae6d437d928c272fcfc8/README.md#L3-L15) · [Project overview and related results](../answers/algorithms-g-l.md#inverse-query-tradeoffs)

## Test whether a transition amplitude is zero or at least a specified magnitude

For a transition of magnitude at least ε versus zero, the boundary has F + K + FK of order 1/ε². Inverse calls alone cost order 1/ε².

[Original evidence](https://github.com/GoGoKo699/Quantum-Inverse-Query-Tradeoff/blob/8c1b14f3291758d8b6816632b6e84f93bddce063/README.md#L3-L16) · [Project overview and related results](../answers/algorithms-m-r.md#quantum-inverse-query-tradeoff)

[Structured record](../comparisons/inverse-access.json) · [All questions and methods](../guide.md)
