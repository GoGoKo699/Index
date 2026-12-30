# Quantum information and mathematical physics

Which results answer the same scientific question under different assumptions? This directory connects research questions to project summaries, methods and the original proofs. Each summary links to the lines supporting it at a specific public commit. A project’s scientific evidence can be newer than its last release.

## Start with a question

- [Does the Hamiltonian gap determine the time to prepare a GHZ state?](routes/ghz-gap-and-mixing.json) Check which controls can change.
- [How much quantum memory is necessary?](routes/quantum-memory-lower-bounds.json) Distinguish what must survive and for how long.
- [Can measurement and feedback outperform coherent control?](routes/measurement-and-feedback.json) Compare the allowed records and operations.
- [What does it cost to return a quantum reference frame?](routes/returning-a-reference.json) Check the return criterion.

## Find a method

- [Bound the jump rate near a stationary target](methods/stationary-jump-balance.json)
- [Calibrate detectors from overlapping parity measurements](methods/detector-cycle-contrast.json)
- [Use covariance to bound entropy](methods/gaussian-covariance-bound.json)

Browse [all questions, methods and subjects](index.json), [project records](projects) or [source-stated open questions](questions). The [reading guide](llms.txt) explains the records and [local search](lookup.py). In a checkout with Python 3.9 or newer, try

```sh
python3 lookup.py --ask "Can local dissipation prepare a GHZ state faster?"
```

A question may have several answers under different models. For a scientific claim, cite the original work, check the assumptions in its proof and look for later versions. An unanswered search does not establish novelty.
