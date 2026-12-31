# Quantum information and mathematical physics

Which results answer the same scientific question under different assumptions? This directory connects research questions to project summaries, methods and the original proofs. Each summary links to the lines supporting it at a specific public commit. A project’s scientific evidence can be newer than its last release.

## Start with a question

- [Does the Hamiltonian gap determine the time to prepare a GHZ state?](routes/ghz-gap-and-mixing.md) Check which controls can change.
- [How much quantum memory is necessary?](routes/quantum-memory-lower-bounds.md) Distinguish what must survive and for how long.
- [Can measurement and feedback outperform coherent control?](routes/measurement-and-feedback.md) Compare the allowed records and operations.
- [What does it cost to return a quantum reference frame?](routes/returning-a-reference.md) Check the return criterion.

## Find a method

- [Bound the jump rate near a stationary target](methods/stationary-jump-balance.md)
- [Calibrate detectors from overlapping parity measurements](methods/detector-cycle-contrast.md)
- [Use covariance to bound entropy](methods/gaussian-covariance-bound.md)

## Browse by subject

Each subject links to answers, assumptions, open questions and original evidence.

- [Algorithms and simulation](subjects/algorithms.md)
- [Communication and entanglement](subjects/communication.md)
- [Control and circuits](subjects/control.md)
- [Cryptography and security](subjects/cryptography.md)
- [Many-body dynamics](subjects/dynamics.md)
- [Learning and certification](subjects/learning.md)
- [Mathematical physics](subjects/mathematics.md)
- [Sensing and metrology](subjects/sensing.md)
- [Quantum memory and error correction](subjects/storage.md)
- [Thermodynamics](subjects/thermodynamics.md)

Explore [all questions, methods and comparisons](guide.md) · [Structured directory](index.json)

## Search locally

The [reading guide](llms.txt) explains the records and [local search](lookup.py). In a checkout with Python 3.9 or newer, try

```sh
python3 lookup.py --ask "Can local dissipation prepare a GHZ state faster?"
```

A question may have several answers under different models. For a scientific claim, cite the original work, check the assumptions in its proof and look for later versions. An unanswered search does not establish novelty.
