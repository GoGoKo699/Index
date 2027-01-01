# Sensing, metrology and imaging — S-Z

[All questions in this subject](../subjects/sensing.md) · [All subjects](../README.md)

## Shuffled-Dimer-Thermometry

**How many thermal spin pairs must be inspected before their labels disappear?**

With enough preparations and coherent visits, saving one bit after inspecting a fixed fraction of the pairs restores the labeled precision rate. With known dephasing γ per visit, the effective visit count is min(k, 1+1/γ).

**Conditions and limits.** The magnetic field is known and exchange energy is unknown. Each preparation undergoes a fresh uniform permutation and the receiver keeps every spin.

[Original source](https://github.com/GoGoKo699/Shuffled-Dimer-Thermometry/blob/d077e5e0c9be6993351ebff6871ad2eac4f6ac66/README.md#L3-L22) · [Project record](../projects/Shuffled-Dimer-Thermometry.json)

**Terminology** · spin thermometer

**Open at this revision.** [What is the sharp constant in the logarithmic preparation threshold for the one-bit thermometer with access to k intact pairs?](https://github.com/GoGoKo699/Shuffled-Dimer-Thermometry/blob/d077e5e0c9be6993351ebff6871ad2eac4f6ac66/README.md#L22-L30)

## Single-Qubit-Noise-Sensing

**Does keeping a single qubit coherent improve leading sensitivity to weak Markovian noise?**

Rapid measurement and reset attain the optimum. For the square root of signal rate, limiting Fisher information per exposure is four times the greatest signal escape rate from a background-invariant line, or zero if there is none.

**Conditions and limits.** The signal rate tends to zero at fixed exposure. The jump operators are known and control is fast. Only classical information can supplement the sensor between steps.

[Original source](https://github.com/GoGoKo699/Single-Qubit-Noise-Sensing/blob/5633fcaf2bc465be12f50b3fd422bd5c50476911/README.md#L3-L46) · [Project record](../projects/Single-Qubit-Noise-Sensing.json)

**Terminology** · noise spectroscopy · quantum feedback · weak Lindblad signal

## Single-Time-Ising-Calibration

**Can one evolution time identify every signed coupling in a dense Ising processor?**

One dataset estimates all pairs with optimal shot cost logarithmic in system size and inverse quadratic in error at fixed confidence and coupling scale.

**Conditions and limits.** The input is a product of plus states. A known bound on coupling row norms sets the duration, and local Pauli measurements suffice.

[Original source](https://github.com/GoGoKo699/Single-Time-Ising-Calibration/blob/ae32d33c36e145359bf1c54990e2ab7e7355f0e5/README.md#L3-L11) · [Project record](../projects/Single-Time-Ising-Calibration.json)

**Terminology** · Ising couplings

**References and methods used** · [How many local pulses isolate parallel ZZ gates in a dense processor?](../answers/control-m-r.md#quantum-refocusing-pulse-cost)

**Referenced by** · [How many local pulses isolate parallel ZZ gates in a dense processor?](../answers/control-m-r.md#quantum-refocusing-pulse-cost)

## Stellar-Closure-Phase

**Can individual photons reveal the phase around a telescope ring even when the atmospheric phases drift?**

In one stable window the optimal photon count scales as m² for a growing ring of m telescopes. With fresh random offsets and slopes each window and fixed m, multiplying two-port scores within a window matches the best collective powers of inverse occupation probability. They are 2m for a quarter-turn test and 3m−2 for opposite phases.

**Conditions and limits.** The model allows ideal interference across the array and excludes transfer losses. Visibility is fixed between zero and one half. The drift result requires a sufficiently long fixed window.

[Original source](https://github.com/GoGoKo699/Stellar-Closure-Phase/blob/3b8a78410b674498f66d43a8adb7443930916964/README.md#L3-L19) · [Project record](../projects/Stellar-Closure-Phase.json)

**Terminology** · affine phase drift · closure phase · cycle phase · faint windows · nearest-neighbor coherence · photon counting · random quadratures · stellar interferometry · two-port interference

**Related questions**

- [Why do ten consecutive photons fail to distinguish opposite closure phases on a square?](../comparisons/stellar-ring-exposure.md)

**References and methods used** · [How long must an array of telescopes observe to distinguish opposite closure phases under fringe drift?](../answers/sensing-s-z.md#stellar-fringe-drift)

**Referenced by** · [How long must an array of telescopes observe to distinguish opposite closure phases under fringe drift?](../answers/sensing-s-z.md#stellar-fringe-drift)

## Stellar-Fringe-Drift

**How long must an array of telescopes observe to distinguish opposite closure phases under fringe drift?**

A triangle can reveal twice the phase with six photons and resolve opposite phases with seven. On a ring of m sites, opposite phases require 3m−2 occupied slots. If four divides m the shortest window needs one extra slot. A square needs ten photons spread over eleven slots.

**Conditions and limits.** Each telescope draws a fresh uniform offset and slope per window. The ring has coherence only between neighbors. The minima require a suitable set of occupied slots. All windows, even empty ones, count toward exposure.

[Original source](https://github.com/GoGoKo699/Stellar-Fringe-Drift/blob/f4c855dc8605e8bdfaddd306765005bd4808bab5/README.md#L3-L19) · [Project record](../projects/Stellar-Fringe-Drift.json)

**Terminology** · closure phase · fringe drift · fringe rate · signed time sums · Skolem pairs · stellar interferometry · telescope ring

**Related questions**

- [Why do ten consecutive photons fail to distinguish opposite closure phases on a square?](../comparisons/stellar-ring-exposure.md)

**References and methods used** · [Can individual photons reveal the phase around a telescope ring even when the atmospheric phases drift?](../answers/sensing-s-z.md#stellar-closure-phase)

**Referenced by** · [Can individual photons reveal the phase around a telescope ring even when the atmospheric phases drift?](../answers/sensing-s-z.md#stellar-closure-phase)

## Stellar-Visibility-Entanglement-Cost

**How much shared entanglement lets distant telescopes measure a faint interference fringe?**

The Bell-pair cost scales as the square root of expected photon count times the logarithm of inverse brightness.

**Conditions and limits.** The error target is a fixed factor above inverse photon count. Brightness per mode pair decreases at least as an inverse power of count with exponent above one half.

[Original source](https://github.com/GoGoKo699/Stellar-Visibility-Entanglement-Cost/blob/7dd10d7efd4b5ca509f6512657f790d693da19fd/README.md#L3-L28) · [Project record](../projects/Stellar-Visibility-Entanglement-Cost.json)

**Terminology** · collective readout · one Bell pair · single photon events · thermal light · two photons · two telescopes

**Open at this revision.** [At fixed brightness, how many initial Bell pairs are necessary and sufficient for the stellar visibility estimation guarantee?](https://github.com/GoGoKo699/Stellar-Visibility-Entanglement-Cost/blob/7dd10d7efd4b5ca509f6512657f790d693da19fd/README.md#L37-L43)

**Related questions**

- [Does it help to spend one Bell pair jointly on two photons? What changes if messages can travel both ways?](../comparisons/hidden-bin-visibility.md)

**References and methods used** · [Can two telescopes learn a photon arrival time without destroying path coherence?](../answers/communication-m-r.md#quantum-telescope-entanglement-cost)

**Referenced by** · [Can two telescopes learn a photon arrival time without destroying path coherence?](../answers/communication-m-r.md#quantum-telescope-entanglement-cost)

## Superresolution-Block-Size

**Can pairs of photons distinguish one wandering light source from two moving together?**

Pair measurements attain the best resolution scaling. Every fixed group size still leaves a gap in decision accuracy.

**Conditions and limits.** The centroid undergoes Brownian motion. Measurement groups can be chosen adaptively but only classical information passes between groups.

[Original source](https://github.com/GoGoKo699/Superresolution-Block-Size/blob/fd5088bb5d96d8b5bcd71e1f8cfdd543e76097b7/README.md#L3-L11) · [Project record](../projects/Superresolution-Block-Size.json)

**Terminology** · Brownian centroid · collective imaging · photon groups

**Related questions**

- [How many photons must interfere to resolve two moving light sources?](../routes/moving-source-resolution.md)
- [When does a limit on group size leave a gap in optical discrimination?](../comparisons/common-path-pair-budget.md)

**References and methods used** · [How many precise photon timestamps offset a coarse clock for a moving source?](../answers/sensing-m-r.md#moving-source-superresolution) · [Do individual photon arrival gaps matter when imaging a moving pair?](../answers/sensing-m-r.md#quantum-imaging-timing)

**Referenced by** · [How many precise photon timestamps offset a coarse clock for a moving source?](../answers/sensing-m-r.md#moving-source-superresolution)

## Synchronized-Emission-Spectroscopy

**What information survives when synchronized photons lack a launch timestamp?**

One collective temporal mode holds all timing uncertainty. Every calibrated contrast experiment remains reproducible if summed linewidth and summed line center stay fixed.

**Conditions and limits.** The photons are labeled and transform limited, with exponential pulses and a common onset. Common parameter shifts can lose information.

[Original source](https://github.com/GoGoKo699/Synchronized-Emission-Spectroscopy/blob/218bcfbf8a2e6940f8959e77853a23970fe987ad/README.md#L3-L12) · [Project record](../projects/Synchronized-Emission-Spectroscopy.json)

**Terminology** · arrival times

## Thermal-Fisher-Time-Resolution

**Can more samples compensate for a short evolution time when estimating thermal Fisher information?**

With unrestricted transition frequencies, the required time cap grows logarithmically in inverse error even with unlimited samples. Known finite bandwidth permits any positive cap.

**Conditions and limits.** Each sample measures a binary probe twice on one fresh Gibbs copy separated by uncontrolled evolution. Temperature is known.

[Original source](https://github.com/GoGoKo699/Thermal-Fisher-Time-Resolution/blob/1c09505ff829480a642a1b613429b8d97855a44a/README.md#L3-L19) · [Project record](../projects/Thermal-Fisher-Time-Resolution.json)

**Terminology** · finite time thermometry

**References and methods used** · [How many contacts expose bath memory when free dephasing looks exactly Markovian?](../answers/dynamics-s-z.md#thermal-markovian-resolution)

**Referenced by** · [How many contacts expose bath memory when free dephasing looks exactly Markovian?](../answers/dynamics-s-z.md#thermal-markovian-resolution)

## Thermal-Output-Phase-Recovery

**How much phase reference must a bath detector bring to recover quadratic sensitivity?**

For N uses and initial detector charge span L, the optimal local Fisher information scales as the smaller of N² and N+L². A span proportional to N suffices for quadratic sensitivity.

**Conditions and limits.** Phase encoding precedes pure exchange with fresh full-rank thermal baths at fixed nondegenerate parameters. The sensor has a calibrated reference. The covariant detector may retain incoming charge and sends classical records.

[Original source](https://github.com/GoGoKo699/Thermal-Output-Phase-Recovery/blob/abd629dff1c4b8705e7816c9dd8871bf9777389d/README.md#L3-L13) · [Project record](../projects/Thermal-Output-Phase-Recovery.json)

**Terminology** · finite phase standard

**References and methods used** · [How much charge range lets streaming phase readout match a joint measurement?](../answers/communication-s-z.md#streaming-phase-reference-readout)

**Referenced by** · [How much charge range lets streaming phase readout match a joint measurement?](../answers/communication-s-z.md#streaming-phase-reference-readout)

## Vacancy-Chirality-Readout

**Can interactions improve chirality readout when detectors see only occupation parity?**

Spin-independent motion and repulsion turn scalar spin chirality into parity statistics with better precision than any passive four-mode interferometer of the specified type.

**Conditions and limits.** The example uses three spin-half bosons and a vacancy on a four-site ring. Every prepared copy counts.

[Original source](https://github.com/GoGoKo699/Vacancy-Chirality-Readout/blob/6b22b2a06c0c8adc53d69765fa907ebb8a6d33ef/README.md#L3-L5) · [Project record](../projects/Vacancy-Chirality-Readout.json)

**Terminology** · site parity

## Weak-Light-Loss-Readout

**Can a lossy optical reference still reveal the phase of an unheralded photon?**

With one reference mode per station, only full survival contributes at leading order. A dual-rail tag can recover information from partial loss.

**Conditions and limits.** The stations act locally within photon-number sectors and exchange classical records. Fisher information counts vacuum and loss trials in the faint-source limit.

[Original source](https://github.com/GoGoKo699/Weak-Light-Loss-Readout/blob/ea67afb614cf2557527b6f8ad52ebeeb291e98f0/README.md#L3-L13) · [Project record](../projects/Weak-Light-Loss-Readout.json)

**Terminology** · faint light

**References and methods used** · [How well can two stations recover single-photon phase information after reference loss?](../answers/sensing-g-l.md#loss-limited-quantum-phase-reference)
