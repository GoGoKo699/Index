# Learning, inference and certification — S-Z

[All questions in this subject](../subjects/learning.md) · [All subjects](../README.md)

## Shuffled-Unitary-Learning

**How much does a matched example improve delayed gate learning from two independently shuffled bags of Choi pairs?**

Two independently scrambled bags of n Choi pairs each, plus k matched examples, give optimal worst-case process infidelity of order 1/√(n(k+1)) for delayed transposition. A supply of √n matched examples improves the order from n^(−1/2) to n^(−3/4).

**Conditions and limits.** The gate acts on one qubit and k ranges from zero to n. Joint operations are unrestricted. Retrieval is deterministic, with no further gate calls. The criterion is normalized Choi overlap.

[Original source](https://github.com/GoGoKo699/Shuffled-Unitary-Learning/blob/7801bfa6a229eeb6dc04d527e7230ac5cb558f51/README.md#L3-L13) · [Project record](../projects/Shuffled-Unitary-Learning.json)

**Terminology** · Choi pairs · gate transposition · lost pairing information · unitary learning

## Spectral-Kurtosis-Hamiltonian-Certification

**How much forward evolution certifies a Hamiltonian when reversal is unavailable?**

Bounded spectral kurtosis of the residual gives inverse-precision time. Allowing kurtosis as large as inverse squared precision raises the time to inverse-square order.

**Conditions and limits.** The Hamiltonians are traceless with norm at most one. The test uses normalized quadratic error, fixed relative tolerance and constant decision error.

[Original source](https://github.com/GoGoKo699/Spectral-Kurtosis-Hamiltonian-Certification/blob/f95ba14a589c0f810d3e5078c1eabc50aa1aa45d/README.md#L3-L22) · [Project record](../projects/Spectral-Kurtosis-Hamiltonian-Certification.json)

**Terminology** · Hamiltonian testing

**Open at this revision.** [For certification with a k-local residual and ideal preparation and readout, what is the optimal exponential base in k for the evolution-time bound?](https://github.com/GoGoKo699/Spectral-Kurtosis-Hamiltonian-Certification/blob/f95ba14a589c0f810d3e5078c1eabc50aa1aa45d/README.md#L35-L37)

## Stabilizer-Generator-Copy-Threshold

**How many copies certify a nontrivial stabilizer direction without error?**

Qubits require four. For odd primes, three suffice at prime three or primes congruent to one modulo three, and the remaining primes need four.

**Conditions and limits.** The input is an unknown pure stabilizer state. One measurement may abstain but must report a valid nonzero unsigned label whenever conclusive.

[Original source](https://github.com/GoGoKo699/Stabilizer-Generator-Copy-Threshold/blob/3938c5c482630a409e55c0846d99c3eeecf8d028/README.md#L3-L11) · [Project record](../projects/Stabilizer-Generator-Copy-Threshold.json)

**Terminology** · stabilizer learning

**References and methods used** · [How many specimens reveal every exact unsigned Weyl symmetry of a qudit state?](../answers/learning-m-r.md#qudit-stabilizer-learning-cost)

**Referenced by** · [How many specimens reveal every exact unsigned Weyl symmetry of a qudit state?](../answers/learning-m-r.md#qudit-stabilizer-learning-cost)

## Symmetry-Audit-Limits

**Can a parity phase certify a three-body interaction when symmetry is checked only at fixed times?**

Two-body dynamics can pass every regular checkpoint. Randomized parity tests combined with endpoint tomography can exclude the allowed two-body explanations at controlled error.

**Conditions and limits.** The three-qubit evolution is closed and repeatable, with a known Hamiltonian strength bound and a declared phase resolution.

[Original source](https://github.com/GoGoKo699/Symmetry-Audit-Limits/blob/b45f7d9dbbcc083d73976301cfb54be6afd04f25/README.md#L3-L19) · [Project record](../projects/Symmetry-Audit-Limits.json)

**Terminology** · parity witness

## Syndrome-Readout-Self-Calibration

**Can ordinary syndrome shots calibrate the detector on a shared face of the toric code?**

Using both neighboring cubes reduces local shot cost for a missed positive report from inverse fourth power to inverse square in the data fault rate.

**Conditions and limits.** The three-dimensional code has independent asymmetric detectors. Local estimation is taken first at each positive fault rate with detector probabilities in the interior.

[Original source](https://github.com/GoGoKo699/Syndrome-Readout-Self-Calibration/blob/c21b043b7ae90470a3388212e7b64d49693cf38e/README.md#L3-L12) · [Project record](../projects/Syndrome-Readout-Self-Calibration.json)

**Terminology** · detector calibration · directional detector errors · logical majority · noisy syndrome reports · revealed labels · Shor code · true labels

**Related questions**

- [If the syndrome detectors are calibrated, is it easy to estimate the logical error rate?](../routes/logical-error-estimation.md)
- [How can I calibrate a shared detector using only its noisy parity reports?](../methods/detector-cycle-contrast.md)
- [Does learning the detector errors make the logical majority failure probability cheap to estimate?](../comparisons/noisy-shor-comparisons.md)

**References and methods used** · [Does calibrating syndrome readout make logical failure easy to estimate?](../answers/learning-g-l.md#logical-error-calibration-threshold)

**Referenced by** · [Does calibrating syndrome readout make logical failure easy to estimate?](../answers/learning-g-l.md#logical-error-calibration-threshold)

## Syndrome-Risk-Shot-Cost

**Can syndrome records estimate rare logical failure without observing labeled failures?**

For m faults at common scale τ, a syndrome-preserving logical fault of weight d gives shot cost O(d/(τε²)+log(m+1)) for relative error ε at success 2/3. Odd repetition needs order d/(τε²) in the worst case.

**Conditions and limits.** The decoder is fixed. Faults are independent with comparable small rates and distinct nonzero signatures of bounded row and column weights. Classical summation may cost exponential time.

[Original source](https://github.com/GoGoKo699/Syndrome-Risk-Shot-Cost/blob/fc76b398aa7388bd732ed9901b930b4422620159/README.md#L3-L24) · [Project record](../projects/Syndrome-Risk-Shot-Cost.json)

**Terminology** · repetition codes · syndrome shots · unbiased rate inversion

## Temporal-Parity-Memory

**Can a coherent qubit reveal a temporal parity invisible to every shorter test?**

For three weak rotations per block, retaining one qubit long enough reduces the optimal block count from inverse fourth power to inverse cube of rotation angle.

**Conditions and limits.** The two hidden sign laws agree on every proper subset. The comparison counts all attempted blocks at fixed decision error.

[Original source](https://github.com/GoGoKo699/Temporal-Parity-Memory/blob/225b1b037bbca486dae1867c5abf390e2a758389/README.md#L3-L22) · [Project record](../projects/Temporal-Parity-Memory.json)

**Terminology** · parity information

**References and methods used** · [How much coherent memory retains the information in a stream of quantum erasure records?](../answers/control-m-r.md#quantum-parity-under-erasure)

**Referenced by** · [How much coherent memory retains the information in a stream of quantum erasure records?](../answers/control-m-r.md#quantum-parity-under-erasure)

## Temporal-Pauli-Correlations

**Can one reusable reference detect a Pauli correlation visible only across an entire sequence?**

A single clean reference reduces the required block count from exponential to linear in sequence length at fixed contrast.

**Conditions and limits.** The unknown Pauli axes stay fixed across independent blocks. The reference can reset after each slot, but the classical scan can still take exponential time.

[Original source](https://github.com/GoGoKo699/Temporal-Pauli-Correlations/blob/bac72d6d6d9b2713f0b070dae8d9ec8eb4c96d30/README.md#L3-L12) · [Project record](../projects/Temporal-Pauli-Correlations.json)

**Terminology** · noise spectroscopy

**Open at this revision.** [How does allowing coherent retention of a noisy reference across independent blocks affect the sample cost for detecting an unknown full-order temporal Pauli correlation?](https://github.com/GoGoKo699/Temporal-Pauli-Correlations/blob/bac72d6d6d9b2713f0b070dae8d9ec8eb4c96d30/README.md#L14-L20)

## Thermal-Spectral-Detection

**How much received energy reveals a standing wave of unknown frequency in thermal noise?**

For n modes of thermal occupation b the detection transition centers on ln n / ln(1+1/b) received photons for joint measurements and (b+1/2) ln n for Gaussian receivers. Both windows have width of order √ln n.

**Conditions and limits.** The occupation b is fixed and positive. The signal quadrature and continuous frequency band are known. The task is detection.

[Original source](https://github.com/GoGoKo699/Thermal-Spectral-Detection/blob/df710bf354118512d5f089c9d006998c4dd08b44/README.md#L3-L12) · [Project record](../projects/Thermal-Spectral-Detection.json)

**Terminology** · Gaussian receiver · spectral line search · thermal background

## Trine-Pulse-Memory-Benchmark

**How slowly must the optical phase move to retain a linear yield of accurate trine returns?**

For either Wiener drift or random half turns, a positive yield proportional to brightness μ is possible exactly when κ is of smaller order than μ². At κ=cμ² for fixed positive c every positive yield of smaller order than μ is possible.

**Conditions and limits.** A classical device measures a sufficiently long train of independent trine labels. Mean infidelity among returns vanishes as brightness goes to zero. Pilots count. The Wiener variance per slot is κ and the half-turn rate is κ/4.

[Original source](https://github.com/GoGoKo699/Trine-Pulse-Memory-Benchmark/blob/9f697fad6d4a3c8076516cfaf7a12b34295b9120/README.md#L3-L21) · [Project record](../projects/Trine-Pulse-Memory-Benchmark.json)

**Terminology** · classical memory benchmark · coherent light · phase diffusion · Poisson phase flips · trine pulses

**References and methods used** · [Can measurements of higher optical correlations determine a laser beam’s entropy rate?](../answers/dynamics-g-l.md#laser-von-neumann-entropy)

**Referenced by** · [Can measurements of higher optical correlations determine a laser beam’s entropy rate?](../answers/dynamics-g-l.md#laser-von-neumann-entropy)

## Two-Lag-Generator-Stability

**How stable is a Lindblad generator inferred from full channel data at times one and the golden ratio?**

With full channel error ε in diamond norm and generator norm at most B, worst-case diameter has the order of the smaller of B and B²ε. Even a qubit Hamiltonian exhibits the ambiguity.

**Conditions and limits.** B is sufficiently large and the dissipative part is bounded by one in diamond norm. Both forward channel matrices are supplied.

[Original source](https://github.com/GoGoKo699/Two-Lag-Generator-Stability/blob/877bda708411f0f407a65277eefcc608e52fd9f8/README.md#L3-L15) · [Project record](../projects/Two-Lag-Generator-Stability.json)

**Terminology** · balanced Fibonacci interpolation · golden ratio · Hamiltonian learning · Lindblad generator recovery · local coefficient recovery

**References and methods used** · [Can two clocks with different unknown timing laws still identify all local couplings?](../answers/learning-s-z.md#two-snapshot-hamiltonian-learning)

**Referenced by** · [Can two clocks with different unknown timing laws still identify all local couplings?](../answers/learning-s-z.md#two-snapshot-hamiltonian-learning)

## Two-Snapshot-Hamiltonian-Learning

**Can two clocks with different unknown timing laws still identify all local couplings?**

Yes for sufficiently small symmetric jitter. Two nearby forward settings on a bounded chain retain inverse-square shot scaling in the target accuracy. Equal means and variances alone can hide distinct single-site fields.

**Conditions and limits.** The static chain has bounded local terms. Errors are independent between calls, the nominal gap is calibrated and product preparations and single-qubit measurements are trusted.

[Original source](https://github.com/GoGoKo699/Two-Snapshot-Hamiltonian-Learning/blob/cd9b3c753d1932ab69c44f82041d3f113a2b0115/README.md#L3-L90) · [Project record](../projects/Two-Snapshot-Hamiltonian-Learning.json)

**Terminology** · centered jitter · Hamiltonian learning · local coefficient recovery · state preparation and measurement errors · symmetric timing errors · timing jitter · uncalibrated clocks · unmatched clocks

**Related questions**

- [What experimental access is enough to learn an unknown Hamiltonian?](../routes/hamiltonian-access.md)

**References and methods used** · [How well can local Hamiltonian terms be learned with unknown preparation and readout errors?](../answers/learning-m-r.md#noise-limited-hamiltonian-learning) · [How stable is a Lindblad generator inferred from full channel data at times one and the golden ratio?](../answers/learning-s-z.md#two-lag-generator-stability)

**Referenced by** · [How well can local Hamiltonian terms be learned with unknown preparation and readout errors?](../answers/learning-m-r.md#noise-limited-hamiltonian-learning) · [How stable is a Lindblad generator inferred from full channel data at times one and the golden ratio?](../answers/learning-s-z.md#two-lag-generator-stability)

## Universal-Entanglement-Readout

**How many outcomes must a universal detector report to classify mixed-state entanglement?**

Two outcomes suffice and are necessary for two qubits. Arbitrary qubit–qutrit states require four outcomes, attainable using six copies.

**Conditions and limits.** The same fixed collective measurement runs on independent copies. Exact classification allows arbitrary processing of the true probabilities.

[Original source](https://github.com/GoGoKo699/Universal-Entanglement-Readout/blob/b29a9d73a886bffb940fe3020330ab4b165fde95/README.md#L3-L13) · [Project record](../projects/Universal-Entanglement-Readout.json)

**Terminology** · collective POVM

## Werner-Parity-Readout

**When does one noisy qubit improve parity readout for two Werner pairs?**

At retention 1/3+c/d the optimal bias gain times d³ tends to max(3c−2,0). Above onset, storing part of one pair gives the leading gain. At retention 19/20 joint encoding beats every one-pair allocation for d≥5000.

**Conditions and limits.** The two sector labels are independent and fair. One unflagged depolarizing memory and classical records bridge the arrivals. The crossover holds for fixed c≥0 as local dimension d grows.

[Original source](https://github.com/GoGoKo699/Werner-Parity-Readout/blob/96dd88c6b35ac9e3510cada17d3ed56ccf964546/README.md#L31-L52) · [Project record](../projects/Werner-Parity-Readout.json)

**Terminology** · quantum parity readout

**Open at this revision.** [At what exact depolarizing retention does a carried qubit first allow a strict parity advantage for fair qutrit sector labels?](https://github.com/GoGoKo699/Werner-Parity-Readout/blob/96dd88c6b35ac9e3510cada17d3ed56ccf964546/README.md#L29-L37)

**References and methods used** · [Can quantum training memory help predict whether two test labels agree?](../answers/learning-m-r.md#quantum-label-parity-memory)

**Referenced by** · [Can quantum training memory help predict whether two test labels agree?](../answers/learning-m-r.md#quantum-label-parity-memory)
