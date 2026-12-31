# Can a small stationary error speed up preparation of a prescribed positive wall state?

On an even chain fix the positive wall Hamiltonian at designed GHZ infidelity 1/8. Adjacent jumps have zero expectation on the wall and total squared norm at most six per bond. Use trace distance 1/4 to the attracting state.

**Limits.** The Hamiltonian stays fixed in the centered representation. Changing it can alter the time scale. The optimal speed with redesigned adjacent controls remains open.

## All jumps annihilate the prescribed target.

The optimal mixing time is cubic in chain length at fixed accuracy, a factor of n longer than the inverse Hamiltonian gap.

[Original evidence](https://github.com/GoGoKo699/Local-GHZ-Stabilization/blob/83c7a879e263d949be622d6fec2a1fe4b27953ed/README.md#L9-L19) · [Project overview and related results](../answers/control-g-l.md#local-ghz-stabilization)

## The target is an eigenvector of the centered Hamiltonian and the stationary infidelity is small relative to the least positive local weight.

With bounded local strengths and a bounded number of disjoint support classes, total jump rate on the target is at most proportional to that infidelity.

[Original evidence](https://github.com/GoGoKo699/Dissipative-Locality-Accuracy/blob/aa27e1b87f0e1a42a650b1f28f217242dec95a1b/README.md#L45-L49) · [Project overview and related results](../answers/control-a-f.md#dissipative-locality-accuracy)

## The attracting state may be mixed and have wall infidelity up to 1/(8n³).

The first excitation inherits the small jump rate up to a boundary term. Optimal mixing still takes order n³ time.

[Original evidence](https://github.com/GoGoKo699/Local-GHZ-Stabilization/blob/83c7a879e263d949be622d6fec2a1fe4b27953ed/README.md#L21-L25) · [Project overview and related results](../answers/control-g-l.md#local-ghz-stabilization)

[Structured record](../comparisons/positive-wall-mixing.json) · [All questions and methods](../guide.md)
