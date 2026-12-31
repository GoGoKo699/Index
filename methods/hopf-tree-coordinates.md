# How can one circuit describe a state and its gradient directions?

**Hopf tree coordinates for state preparation**

**Requirements.** Represent a normalized state vector on a binary tree. The inverse construction needs known amplitudes. The coherent update example starts from a known real tree and an objective device.

**Conclusion.** Subtree weights give metric coefficients. A nonzero coordinate tangent can be normalized and prepared on the same circuit skeleton.

**Limits.** Coordinates can be singular. Preparing the first column of an updated frame does not determine how its inverse acts on all columns.

## Hopf-ansatz

Constructs the real and complex charts, their inverse coordinates, diagonal metrics and preparable tangents.

[Original evidence](https://github.com/GoGoKo699/Hopf-ansatz/blob/e118a7cd7b4e7f84d3aa569259e261dfff2ecc14/README.md#L3-L15) · [Project overview and related results](../answers/control-g-l.md#hopf-ansatz)

## Hopf-Coherent-Updates

Uses the tree coordinates when the objective determines the target. Distinguishes preparing the new state from using a coherent response that also needs the inverse frame.

[Original evidence](https://github.com/GoGoKo699/Hopf-Coherent-Updates/blob/92b8b35313170c5780d10b21a18c1641ef65ffd4/README.md#L3-L77) · [Project overview and related results](../answers/algorithms-g-l.md#hopf-coherent-updates)

**Terminology** · amplitude to angle conversion · coordinate tangents · subtree probability mass

[Structured record](../methods/hopf-tree-coordinates.json) · [All questions and methods](../guide.md)
