# How does the coherent memory requirement change between estimation, sampling and rare signal detection?

A detector receives independent copies of a qubit state. Count the coherent levels it retains between arrivals and allow unlimited classical records.

**Limits.** The ten-level result is a construction for the return task. Simulating a total-spin distribution gives no fidelity guarantee for returned copies. The burst result concerns one pair of states and a vanishing false alarm budget.

## The first batch must go back before the second arrives. The larger eigenvalue lies between 0.6 and 0.8. Compare joint purification fidelity at scaled risk 33/32 + o(1).

Classical records alone give fidelity at most 0.145762. A single coherent Gaussian pointer attains 1/√17, about 0.242536.

[Original evidence](https://github.com/GoGoKo699/Gentle-Spectrum-Estimation/blob/65883b6c4e69985480d9d98abccf925e2d3a8536/README.md#L7-L20) · [Project overview and related results](../answers/learning-g-l.md#gentle-spectrum-estimation)

## At the same risk for returned samples, a ten-level detector keeps the memory coherent or records which level it used.

Keeping coherence gives fidelity above 0.197283. Recording the level preserves the estimate and lowers this detector’s fidelity below 0.039.

[Original evidence](https://github.com/GoGoKo699/Schur-Sampling-Memory/blob/9c83aa5accad6d8cea7cab247e5c3be20f107d27/README.md#L17-L21) · [Project overview and related results](../answers/algorithms-s-z.md#schur-sampling-memory)

## Each qubit may be consumed on arrival. Reproduce the full total-spin distribution with vanishing total variation error uniformly over spectra and axes.

The coherent dimension must diverge, however slowly. Growing spin blocks near equal eigenvalues and a one-qubit counter elsewhere suffice.

[Original evidence](https://github.com/GoGoKo699/One-Qubit-Spectrum-Sampling/blob/68e45bb332b57533a728fad08146ba5a46a105a6/README.md#L29-L35) · [Project overview and related results](../answers/learning-m-r.md#one-qubit-spectrum-sampling)

## A trigger supplies m background copies of ρ = diag(0.8,0.2) or m signal copies of σ = (I+0.4X)/2. False alarms may occur with probability at most exp(−mD(σ‖ρ)−m^(1/3)).

Signal acceptance decays exponentially for every fixed quantum memory dimension. A retained qubit already loses information over four arrivals.

[Original evidence](https://github.com/GoGoKo699/Quantum-Transient-Detection/blob/20be9a01f364c6c94a032eb5a7f5192b54016cf1/README.md#L21-L25) · [Project overview and related results](../answers/learning-m-r.md#quantum-transient-detection)

[Structured record](../comparisons/causal-spectrum-memory.json) · [All questions and methods](../guide.md)
