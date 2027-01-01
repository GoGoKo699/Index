# Sensing, metrology and imaging — A-F

[All questions in this subject](../subjects/sensing.md) · [All subjects](../README.md)

## Bath-Preserving-Thermometry

**Can a thermometer learn the temperature while returning an entire spin sample intact?**

Sequential weak contacts preserve a finite fraction of the available Fisher information. With exact return, that fraction vanishes for a single parallel round.

**Conditions and limits.** The temperature is calibrated and each independent thermal spin undergoes one partial swap in the weak-contact limit.

[Original source](https://github.com/GoGoKo699/Bath-Preserving-Thermometry/blob/a845fe2dd04abd00a2035f980a10de267c829f52/README.md#L3-L14) · [Project record](../projects/Bath-Preserving-Thermometry.json)

**Terminology** · temperature estimation · weak contacts

## Blind-Source-Multiplicity

**Can a changing optical frame conceal the difference between two and three nearby sources?**

For equal brightness and matched purity, blocks of at most two photons cannot distinguish the scenes uniformly. For blocks of b ≥ 3 photons the required total has order max(h⁻⁴,h⁻⁶/b). A third spectral row certifies the triple without false alarms.

**Conditions and limits.** The spacing h uses Gaussian image units. Transformations are common within each known block and can change between blocks. Arbitrary collective processing is allowed.

[Original source](https://github.com/GoGoKo699/Blind-Source-Multiplicity/blob/105fa6e7c8dcb132a763c62d4565759555b871f7/README.md#L3-L9) · [Project record](../projects/Blind-Source-Multiplicity.json)

**Terminology** · detected photons · incoherent optical sources · spectral diagrams

## Bosonic-Displacement-Area

**How large a rectangle of shifts can an oscillator estimate while preserving a quantum register?**

Both errors can vanish exactly when the register dimension times the rectangle area is at most 2π. Equality includes the corners.

**Conditions and limits.** A single mode undergoes one lossless displacement, with a growing mean photon budget and no bypass. The position and momentum commutator is i.

[Original source](https://github.com/GoGoKo699/Bosonic-Displacement-Area/blob/06fef311aab8f7773bca4ed30ebe579004941508/README.md#L3-L11) · [Project record](../projects/Bosonic-Displacement-Area.json)

**Terminology** · displacement sensing · oscillator grid code · phase space area · quantum storage

**References and methods used** · [How much data can a single lossy oscillator keep while sensing a displacement at optimal leading precision?](../answers/sensing-a-f.md#bosonic-sensor-memory-limit)

**Referenced by** · [How much data can a single lossy oscillator keep while sensing a displacement at optimal leading precision?](../answers/sensing-a-f.md#bosonic-sensor-memory-limit)

## Bosonic-Sensor-Memory-Limit

**How much data can a single lossy oscillator keep while sensing a displacement at optimal leading precision?**

With mean photon budget N, reliable memory is possible precisely for a number of levels growing more slowly than √N. The sensor can attain its leading displacement precision at the same time.

**Conditions and limits.** For a single unknown position shift, the vacuum loss fraction is c/N for fixed positive c. The displacement follows loss and no separate memory survives the exposure.

[Original source](https://github.com/GoGoKo699/Bosonic-Sensor-Memory-Limit/blob/0b2082511d8b4aafb8cdd5d57a7fa822164d0460/README.md#L3-L23) · [Project record](../projects/Bosonic-Sensor-Memory-Limit.json)

**Terminology** · force sensing · joint displacement estimation · oscillator displacement · quantum error correction · vacuum loss

**References and methods used** · [How large a rectangle of shifts can an oscillator estimate while preserving a quantum register?](../answers/sensing-a-f.md#bosonic-displacement-area)

**Referenced by** · [How large a rectangle of shifts can an oscillator estimate while preserving a quantum register?](../answers/sensing-a-f.md#bosonic-displacement-area)

## Boundary-Calibration-Thermometry

**Can one known boundary potential calibrate a large spin thermometer?**

The bulk initially improves the estimated temperature ratio, but a logarithmic boundary term eventually limits absolute-temperature information.

**Conditions and limits.** The open free-fermion chain has unknown exchange strength. The low-temperature limit fixes a nonzero potential weaker than that strength and takes a sufficiently long chain.

[Original source](https://github.com/GoGoKo699/Boundary-Calibration-Thermometry/blob/6491b861d1796c815f7c8f59f5dc367d9f91a4a3/README.md#L3-L22) · [Project record](../projects/Boundary-Calibration-Thermometry.json)

**Terminology** · absolute temperature · nuisance coupling

**Related questions**

- [Can I determine absolute temperature without calibrating every coupling?](../routes/thermometer-calibration.md)

## Calibrated-Quantum-Readout

**How much quantum Fisher information can one calibrated measurement preserve in every direction?**

The optimal guaranteed fraction is one divided by twice the occupied rank, independent of the spread of positive eigenvalues.

**Conditions and limits.** A single copy is measured with a known nominal eigenbasis. The local model fixes the rank at two or more and below full dimension.

[Original source](https://github.com/GoGoKo699/Calibrated-Quantum-Readout/blob/d78e32a44cd99de01d00e38e8d65d0ddfc0e908b/README.md#L3-L9) · [Project record](../projects/Calibrated-Quantum-Readout.json)

**Terminology** · measurement calibration

**References and methods used** · [How many copies must a fixed readout process jointly to retain sensitivity without knowing the eigenbasis?](../answers/sensing-m-r.md#quantum-readout-rank-threshold)

**Referenced by** · [How many copies must a fixed readout process jointly to retain sensitivity without knowing the eigenbasis?](../answers/sensing-m-r.md#quantum-readout-rank-threshold)

## Coherence-Calibration-Thermometry

**Can a thermometer recover a coherent feedback advantage without separate dephasing calibration?**

Two contact durations can self-calibrate. A finite experiment exceeds the best classical feedback information by a factor above 2.08.

**Conditions and limits.** At a single duration energy readout is optimal. The advantage disappears when only exposure time counts and arbitrarily short contacts and free resets are allowed.

[Original source](https://github.com/GoGoKo699/Coherence-Calibration-Thermometry/blob/21c2e6493d019956477f5270a6cf9da24dfdab13/README.md#L3-L13) · [Project record](../projects/Coherence-Calibration-Thermometry.json)

**Terminology** · dephasing nuisance · temperature sensing

**Related questions**

- [Can measurement and feedback outperform coherent control?](../routes/measurement-and-feedback.md)

## Collective-Homodyne-Metrology

**Can measuring a single bath mode preserve Heisenberg scaling under independent amplitude damping?**

One balanced collective homodyne mode permits quadratic Fisher information. Undisplaced photon counting remains at most linear in probe count even with every output available.

**Conditions and limits.** The probes share a frequency. The continuous protocol requires coherent collection from all ports, zero-delay feedback and fast quantum error correction.

[Original source](https://github.com/GoGoKo699/Collective-Homodyne-Metrology/blob/b4cb53f45f4e0598b43d52cd54cc3aec5521fba8/README.md#L3-L12) · [Project record](../projects/Collective-Homodyne-Metrology.json)

**Terminology** · continuous monitoring · frequency sensing

## Collective-Spin-Repair-Cost

**How much local repair restores quadratic phase sensitivity under persistent depolarization?**

The optimal quantum Fisher information scales as the sensor count plus the squared repair-to-noise ratio, capped at the squared sensor count.

**Conditions and limits.** Each repair term touches a fixed number of sensors. The law applies after at least log(N+2) decay times for N sensors.

[Original source](https://github.com/GoGoKo699/Collective-Spin-Repair-Cost/blob/22131485a369c69ddc794f544ad52f6befc5826e/README.md#L3-L26) · [Project record](../projects/Collective-Spin-Repair-Cost.json)

**Terminology** · depolarizing noise · quantum Fisher information

## Collisional-Thermometer-Calibration

**Can an indirect thermometer infer temperature when both couplings are unknown?**

At fixed cadence the entire probe stream can coincide at different temperatures. Varying selected waiting times supplies the missing calibration.

**Conditions and limits.** A qubit mediator relaxes toward a bath with known energy gap and exchanges excitations with successive ground-state probes.

[Original source](https://github.com/GoGoKo699/Collisional-Thermometer-Calibration/blob/d09be0e6369d00c6339a071d6969f5135e8f070d/README.md#L3-L11) · [Project record](../projects/Collisional-Thermometer-Calibration.json)

**Terminology** · qubit mediator · temperature identifiability

**Related questions**

- [Can I determine absolute temperature without calibrating every coupling?](../routes/thermometer-calibration.md)

## Dephasing-Code-Sensing

**How much of the noise record can a receiver recover while decoding quantum data?**

At the central capacity offset the minimum recoverable fraction of the full flip record’s Fisher information tends to 1/2 + 1/π. A coarse overflow indicator accounts for the second term.

**Conditions and limits.** Independent phase flips have fixed probability between zero and one half. The statement concerns capacity-boundary isometric codes attaining limiting entanglement fidelity one half.

[Original source](https://github.com/GoGoKo699/Dephasing-Code-Sensing/blob/0ca2e8431eaa52654f0bd3fbde897b22b2de7b63/README.md#L3-L33) · [Project record](../projects/Dephasing-Code-Sensing.json)

**Terminology** · noise estimation · phase flip statistics · second order coding

## Detector-Dead-Time-Metrology

**How much frequency information survives a delayed detector report and a hard cap on interventions?**

With at most M interventions per run, optimal Fisher information at zero has the order of the smaller of M and T². A flip swaps the signal into a fresh memory slot and its later timestamp identifies the slot. With progressively longer blocks, optimal worst-case squared frequency error over any fixed bounded band has order max(1/M,1/T²) under hard caps.

**Conditions and limits.** Unit-rate Poisson Z flips with one unit of delay and nonextending blindness. Time T includes waits. The construction assumes noiseless storage and instantaneous controls.

[Original source](https://github.com/GoGoKo699/Detector-Dead-Time-Metrology/blob/b11bd3675d7a044d97fb5659f6a9a7d27c87a031/README.md#L3-L42) · [Project record](../projects/Detector-Dead-Time-Metrology.json)

**Terminology** · delayed detector reports · delayed timestamp · global frequency estimation · intervention budget · Poisson phase flips · SWAP routing

**Open at this revision.** [How do noisy storage and finite gate speeds change the frequency information available from delayed detector records?](https://github.com/GoGoKo699/Detector-Dead-Time-Metrology/blob/b11bd3675d7a044d97fb5659f6a9a7d27c87a031/README.md#L16-L18)

**References and methods used** · [How many correction intervals preserve Heisenberg precision in noisy sensing?](../answers/sensing-a-f.md#finite-cadence-quantum-metrology)

**Referenced by** · [How many correction intervals preserve Heisenberg precision in noisy sensing?](../answers/sensing-a-f.md#finite-cadence-quantum-metrology)

## Dicke-Rotation-Detection

**How many trials resolve a small transverse rotation after particle loss?**

The smallest detectable angle has order k/(nr) up to √k trials. For r at least √k it has order k^(3/4)/(n√r).

**Conditions and limits.** Uniform mixture of k+1 central Dicke levels, k particles lost, r independent blocks and a collective binary test. Both n and k are even, n ≥ k³ and k grows.

[Original source](https://github.com/GoGoKo699/Dicke-Rotation-Detection/blob/1ab08a83901d468af0e2ebeb3b61fd806bd18a27/README.md#L3-L10) · [Project record](../projects/Dicke-Rotation-Detection.json)

**Terminology** · Dicke state · finite trials · Fisher information · particle loss · spin rotation

**References and methods used** · [When does a total photon count leave a Dicke ensemble robustly entangled?](../answers/dynamics-a-f.md#dicke-counting-entanglement)

**Referenced by** · [When does a total photon count leave a Dicke ensemble robustly entangled?](../answers/dynamics-a-f.md#dicke-counting-entanglement)

## Dispersive-Readout-Reset-Frontier

**How much readout contrast can be gained by relaxing dispersive resonator reset?**

At short times an intermediate residual-photon cap gives sixteen times the leading exact-reset contrast. A loose cap gives about 40.49 times as much.

**Conditions and limits.** A linear resonator starts in vacuum. The receiver measures the entire drive window at the same duration and incident photon budget.

[Original source](https://github.com/GoGoKo699/Dispersive-Readout-Reset-Frontier/blob/cb7a850611b618359ab78347cbdeda2fae592953/README.md#L3-L11) · [Project record](../projects/Dispersive-Readout-Reset-Frontier.json)

**Terminology** · pulse shaping · resonator depletion

## Fermi-Sea-Phase-Readout

**How many coherent links reveal a phase between separated windows of a half-filled Fermi sea?**

Quantum Fisher information is (2/π²) ln(L/R)+O(1). Interfering selected singular modes achieves any fixed fraction in (0,1) with an optimal order of ln(L/R) cross-window splitters.

**Conditions and limits.** Local estimation on the infinite ground state as L/R grows. Internal passive rotations are free, with terminal occupation counting and no intermediate readout.

[Original source](https://github.com/GoGoKo699/Fermi-Sea-Phase-Readout/blob/00297d44b993a492c67bc3ffb7064b8f570fb522/README.md#L3-L15) · [Project record](../projects/Fermi-Sea-Phase-Readout.json)

**Terminology** · fermion interferometry

**References and methods used** · [How many near-perfect mode pairs can a block of a Fermi sea deliver?](../answers/communication-a-f.md#fermi-sea-pair-yield) · [How do noisy occupation reports affect simultaneous readout of fermionic correlations?](../answers/learning-a-f.md#fermionic-correlation-readout)

**Referenced by** · [How many near-perfect mode pairs can a block of a Fermi sea deliver?](../answers/communication-a-f.md#fermi-sea-pair-yield) · [How do noisy occupation reports affect simultaneous readout of fermionic correlations?](../answers/learning-a-f.md#fermionic-correlation-readout)

## Fermionic-Clock-Precision

**How small can the timing variance of the nth detected fermion be?**

Starting at a typical detection, the minimum variance for one n-tick reading is asymptotic to ln n divided by π² in squared mean spacings. Starting at a stationary time and averaging n overlapping durations of n ticks gives constant-order optimal variance.

**Conditions and limits.** Stationary number-conserving Gaussian fermion streams have finite positive rate and finitely many observed channels per device.

[Original source](https://github.com/GoGoKo699/Fermionic-Clock-Precision/blob/e0f1d9edf251e865c9e2b1005390f2f780f204ab/README.md#L3-L14) · [Project record](../projects/Fermionic-Clock-Precision.json)

**Terminology** · arrival time variance · electron clock · fermion counting · sine process

## Finite-Cadence-Quantum-Metrology

**How many correction intervals preserve Heisenberg precision in noisy sensing?**

The four-level cubic sensor needs a quadratic number of cells in sensing time. The six-level quintic sensor needs the three-halves power.

**Conditions and limits.** The dephasing jumps are known and commuting. The budget counts localization and measurement cells and permits feedback-selected intervals.

[Original source](https://github.com/GoGoKo699/Finite-Cadence-Quantum-Metrology/blob/fa35186860fa4f4ab2e22c65f8c2d2f2138f5a6f/README.md#L25-L33) · [Project record](../projects/Finite-Cadence-Quantum-Metrology.json)

**Terminology** · correction budget · delayed timestamp · field schedules · Heisenberg precision · intervention budget · one-message control

**References and methods used** · [How much frequency information survives a delayed detector report and a hard cap on interventions?](../answers/sensing-a-f.md#detector-dead-time-metrology) · [Can a second probe separate a split edge from a broad single edge?](../answers/sensing-m-r.md#magnetic-edge-resolution)

**Referenced by** · [How much frequency information survives a delayed detector report and a hard cap on interventions?](../answers/sensing-a-f.md#detector-dead-time-metrology) · [Can a second probe separate a split edge from a broad single edge?](../answers/sensing-m-r.md#magnetic-edge-resolution)

## Fixed-Alphabet-Quantum-Metrology

**How many phase calls per shot are useful when the detector reports only three labels?**

The full coherent gain lasts up to roughly the square root of the ratio of repetitions to their logarithm. Optimal precision requires calls per shot proportional to repetitions.

**Conditions and limits.** The criterion is worst-case mean-square error on a fixed phase band with independent repetitions and ideal labels.

[Original source](https://github.com/GoGoKo699/Fixed-Alphabet-Quantum-Metrology/blob/a7dc9344ff151b1f9849bb85f342d40153220a81/README.md#L3-L12) · [Project record](../projects/Fixed-Alphabet-Quantum-Metrology.json)

**Terminology** · finite outcomes · phase resolution · uncalibrated binary readout

## Fock-Coherence-Readout

**Can pulse shaping improve a qubit readout of coherence between vacuum and a high photon number?**

Reversing the force on one branch divides the loss exponent by three at the shortest asymptotic readout time.

**Conditions and limits.** The two signs have equal priors. The drive coupling between adjacent levels is limited by the square root of the upper photon number times the drive strength.

[Original source](https://github.com/GoGoKo699/Fock-Coherence-Readout/blob/2a9233d6b54c66d15f213d4914124a40458828d1/README.md#L3-L14) · [Project record](../projects/Fock-Coherence-Readout.json)

**Terminology** · cavity superposition · photon loss

**Open at this revision.** [At positive scaled photon loss, does tripling the leading readout duration suffice for a shared displacement drive to match the bias of independent nearest-neighbor controls?](https://github.com/GoGoKo699/Fock-Coherence-Readout/blob/2a9233d6b54c66d15f213d4914124a40458828d1/README.md#L16-L21)
