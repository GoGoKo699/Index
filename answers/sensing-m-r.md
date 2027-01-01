# Sensing, metrology and imaging — M-R

[All questions in this subject](../subjects/sensing.md) · [All subjects](../README.md)

## Magnetic-Edge-Resolution

**Can a second probe separate a split edge from a broad single edge?**

With only common offset noise, one spin resolves separation of order T^(−1/8), whereas two simultaneous spins reach T^(−1/4) without independent dephasing. A protected spatial difference exposes the fourth-order residual.

**Conditions and limits.** Four known spatial harmonics, two equal edges and nuisance width, amplitude, height and center. The improvement depends on the spatial noise modes.

[Original source](https://github.com/GoGoKo699/Magnetic-Edge-Resolution/blob/1bf59aab50bbb24548bf3cf47af88abf36ef7269/README.md#L3-L19) · [Project record](../projects/Magnetic-Edge-Resolution.json)

**Terminology** · protected spatial differences

**References and methods used** · [How many correction intervals preserve Heisenberg precision in noisy sensing?](../answers/sensing-a-f.md#finite-cadence-quantum-metrology)

**Referenced by** · [How many correction intervals preserve Heisenberg precision in noisy sensing?](../answers/sensing-a-f.md#finite-cadence-quantum-metrology)

## Monitored-Phase-Estimation

**How large a report restores inverse-square angular risk on a full circle?**

A joint measurement of the environments needs order √n possible messages. Fixed binary parities of observed flips need order √(n log n).

**Conditions and limits.** Each probe experiences the phase once and flips independently at the same known probability. Every run counts. The resource is the message alphabet.

[Original source](https://github.com/GoGoKo699/Monitored-Phase-Estimation/blob/9a127b2ada9e2877d4d546149c839c570d0bb108/README.md#L3-L24) · [Project record](../projects/Monitored-Phase-Estimation.json)

**Terminology** · environment monitoring · global phase estimation · quantum metrology

**Open at this revision.** [Can nonlinear processing of measured flip flags match the message cost of a joint environment measurement?](https://github.com/GoGoKo699/Monitored-Phase-Estimation/blob/9a127b2ada9e2877d4d546149c839c570d0bb108/README.md#L22-L24)

## Monitored-Sensing-Communication

**How much communication preserves quadratic sensitivity in a monitored sensor array?**

One central observer can send a single bit. Separate classical detectors need order n log n bits, while shared detector entanglement permits one bit per detector.

**Conditions and limits.** The n Ramsey sensors undergo independent transverse flips at fixed duration and fixed nonzero operating frequency.

[Original source](https://github.com/GoGoKo699/Monitored-Sensing-Communication/blob/4ff74d003c774b4e0fc7bf24f62e5a20d27ba44d/README.md#L3-L9) · [Project record](../projects/Monitored-Sensing-Communication.json)

**Terminology** · distributed Ramsey sensing · flip times

## Moving-Source-Superresolution

**How many precise photon timestamps offset a coarse clock for a moving source?**

With M exact times among N arrivals, the optimal separation scale is max(σ/√N, min(Lh, σ/√M)). With exact timing disjoint pairs reach order N^(−1/2) and adaptive individual measurements reach order N^(−2/5).

**Conditions and limits.** A Gaussian source of width σ moves on a fixed path at speed bounded by L. Arrival times are independent and uniform. Coarse bins have width h.

[Original source](https://github.com/GoGoKo699/Moving-Source-Superresolution/blob/f08f54be69b2e9f3bb76efb3da917085c7e953c5/README.md#L3-L57) · [Project record](../projects/Moving-Source-Superresolution.json)

**Terminology** · centroid drift · coarse camera clock · partial timestamps · random arrival times · two source resolution

**Related questions**

- [How many photons must interfere to resolve two moving light sources?](../routes/moving-source-resolution.md)
- [When does a limit on group size leave a gap in optical discrimination?](../comparisons/common-path-pair-budget.md)

**References and methods used** · [Can pairs of photons distinguish one wandering light source from two moving together?](../answers/sensing-s-z.md#superresolution-block-size)

**Referenced by** · [Can pairs of photons distinguish one wandering light source from two moving together?](../answers/sensing-s-z.md#superresolution-block-size)

## Noise-Rate-Activated-Sensing

**Can choosing between two noise strengths improve frequency estimation with an unknown error direction?**

Two allowed couplings reduce the optimal global risk from inverse cell count to inverse squared cell count.

**Conditions and limits.** The collision model has a shared transverse error direction, a fixed identifiable frequency interval and control only at cell boundaries.

[Original source](https://github.com/GoGoKo699/Noise-Rate-Activated-Sensing/blob/a46faa43faff046217d587a5248c27419294433e/README.md#L7-L25) · [Project record](../projects/Noise-Rate-Activated-Sensing.json)

**Terminology** · Markovian noise

**References and methods used** · [Does noncommuting coherent drift change the resolution needed to distinguish Markovian noise?](../answers/dynamics-m-r.md#markovian-resolution-limit)

**Referenced by** · [Does noncommuting coherent drift change the resolution needed to distinguish Markovian noise?](../answers/dynamics-m-r.md#markovian-resolution-limit)

## Noisy-Readout-Depth

**When does noisy quantum readout retain Heisenberg scaling?**

Given enough depth, the product of sensor count and replacement probability must stay bounded for quadratic sensitivity and tend to zero for asymptotically ideal Fisher information.

**Conditions and limits.** Unflagged replacements affect every site after each two-qubit layer. Terminal bits flip independently at a fixed rate below one half.

[Original source](https://github.com/GoGoKo699/Noisy-Readout-Depth/blob/76a15d5cb3f8e5b841075a1c2ba16b962674e492/README.md#L3-L7) · [Project record](../projects/Noisy-Readout-Depth.json)

**Terminology** · detector flips · phase estimation

**Open at this revision.** [With ideal two-qubit gates and independent terminal bit flips, what is the leading coefficient of the log log N all-to-all readout depth needed for Heisenberg precision?](https://github.com/GoGoKo699/Noisy-Readout-Depth/blob/76a15d5cb3f8e5b841075a1c2ba16b962674e492/README.md#L18-L18)

## NOON-Threshold-Readout

**Can counts from both outputs improve a noisy NOON sign measurement?**

With one expected dark event per quadratic detector budget, a two-arm receiver retains more than 0.346 of the loss-normalized contrast. The best uniform one-arm design retains about 0.243.

**Conditions and limits.** The setup uses passive optics, vacuum inputs and independent detector noise. The optimal constant across all passive networks remains open.

[Original source](https://github.com/GoGoKo699/NOON-Threshold-Readout/blob/5abf29d1b4a01ab2edaf6d39c4a84348ccb05454/README.md#L3-L35) · [Project record](../projects/NOON-Threshold-Readout.json)

**Terminology** · dark clicks · on off detectors · two-arm parity

**Open at this revision.** [What is the optimal NOON sign contrast when detector count divided by N² and dark probability times N² both approach positive finite limits?](https://github.com/GoGoKo699/NOON-Threshold-Readout/blob/5abf29d1b4a01ab2edaf6d39c4a84348ccb05454/README.md#L35-L35)

**References and methods used** · [When can a passive threshold detector array retain information about a photon-overlap cycle despite dark counts?](../answers/learning-m-r.md#photonic-cycle-phase-cost)

**Referenced by** · [When can a passive threshold detector array retain information about a photon-overlap cycle despite dark counts?](../answers/learning-m-r.md#photonic-cycle-phase-cost)

## Number-Conserving-Phase-Relay

**What circuit budget reveals the sign of a single excitation shared between distant sites?**

Fixed imperfect visibility on an n-site chain requires order n^(1/3) total width. With at most m auxiliary particles this grows to the larger of n^(1/3) and n/(m+1)^(2/3), up to constants.

**Conditions and limits.** Each layer costs the width of its widest number-conserving interval gate. Charge per site is bounded, auxiliary locations are known and only final local counts are available.

[Original source](https://github.com/GoGoKo699/Number-Conserving-Phase-Relay/blob/7fa070a3d28eb2d6bb82d7f03a14e7e037e1dc9c/README.md#L3-L13) · [Project record](../projects/Number-Conserving-Phase-Relay.json)

**Terminology** · local charge readout · particle number conservation · single excitation phase

## One-Bit-Phase-Discrimination

**Which noisy Bell pairs determine phase sensitivity when Alice can send only one classical bit?**

A gain of order k is possible precisely when there are order k² pairs with coherence loss of order 1/k or less, up to constants. Selecting the cleanest qualifying subset achieves this sensitivity.

**Conditions and limits.** The parties know the coherences, share calibrated phase axes and may use collective local operations. One message bit is allowed after encoding.

[Original source](https://github.com/GoGoKo699/One-Bit-Phase-Discrimination/blob/d047d6a76d66b07675b2f0431a5401530b59cbb6/README.md#L3-L11) · [Project record](../projects/One-Bit-Phase-Discrimination.json)

**Terminology** · calibrated subset · charge matching · dephased Bell pairs · distributed phase test · Gaussian transport · one-way communication · unequal coherence

## Phase-Reset-Frequency-Sensing

**Can phase noise models that agree on every three probe times give different frequency precision?**

Optimal local quantum Fisher information has order n min(n,1/p)³ for uniform resets and n min(n³,1/p) for matched Gaussian drift. For np ≥ 1 the ratio has order p⁻². A multiscale receiver attains the reciprocal information orders as worst-case circular risks over the full frequency circle.

**Conditions and limits.** The initial phase is uniform, reset probability p is positive and at most one half, and the Gaussian increment variance is −2 ln(1−p). The probe is parallel and the noise law is known.

[Original source](https://github.com/GoGoKo699/Phase-Reset-Frequency-Sensing/blob/87a71e75a4f09b63c6eb06d20305b1b5edd1f7bd/README.md#L3-L20) · [Project record](../projects/Phase-Reset-Frequency-Sensing.json)

**Terminology** · frequency estimation · Gaussian phase diffusion · global frequency estimation · phase reset

## Photon-Parity-Multiplexing

**Can feedback reduce the number of threshold detectors needed to infer photon parity?**

Optimized balanced splitting reaches the asymptotic minimax bias even against adaptive taps. A nonzero worst-case bias requires order N² detectors. Dark counts can make it optimal to leave detectors unused.

**Conditions and limits.** One occupied Fock mode with at most N photons, vacuum auxiliaries and destructive on/off detectors. Loss and dark counts have fixed scaled levels.

[Original source](https://github.com/GoGoKo699/Photon-Parity-Multiplexing/blob/d41c589aa87576280804ddba991e30860de3212e/README.md#L3-L9) · [Project record](../projects/Photon-Parity-Multiplexing.json)

**Terminology** · balanced optical splitting · detector count · threshold detectors

## Purity-Limited-Quantum-Readout

**Can tiny spin polarization compensate for detector bit flips?**

At one-quarter flip probability, completely mixed spins retain at most a quarter of ideal local information. Polarization equal to the inverse cube root of spin count permits asymptotically full information.

**Conditions and limits.** The readout estimates all three components without clean helpers.

[Original source](https://github.com/GoGoKo699/Purity-Limited-Quantum-Readout/blob/ecac7fab017beacf9874413aed22fec5ea1e837b/README.md#L3-L7) · [Project record](../projects/Purity-Limited-Quantum-Readout.json)

**Terminology** · detector bit flips · noisy spin readout · weak polarization

## Quantum-Chirality-Receiver

**When does quantum memory help identify the handedness of three Bloch vectors?**

Calibrated unital memory helps exactly when the Bloch matrix has Frobenius norm above one. For uncalibrated unital noise the convex hull must stay outside the unit Frobenius ball. For amplitude damping, a joint receiver improves at every positive survival. At survival 1/4 and unit volume a concrete receiver reaches 58.7619% against 58.3333% with a classical first gap.

**Conditions and limits.** One specimen of each qubit arrives in order with unknown common orientation and positive absolute triple product. The general test permits filtering before storage and joint readout after the third arrival.

[Original source](https://github.com/GoGoKo699/Quantum-Chirality-Receiver/blob/14301f71467482a8d10ce7c60809b59cb5a84852/README.md#L3-L82) · [Project record](../projects/Quantum-Chirality-Receiver.json)

**Terminology** · affine qubit channel · amplitude damping survival · channel handedness · first-gap storage · joint chirality readout · late quantum inputs · nonunital memory · optical handedness · uncertain unital memory

**Related questions**

- [Does the same amplitude-damped qubit help a late classical question and two late quantum inputs?](../comparisons/damping-and-late-information.md)

**References and methods used** · [When does a noisy qubit improve delayed spin readout?](../answers/learning-a-f.md#delayed-spin-memory) · [Can a polarization link carry quantum information when its loss axes change?](../answers/communication-m-r.md#quantum-polarization-loss-coding) · [How many uses of a qubit channel in one hidden frame can reveal its handedness?](../answers/learning-m-r.md#qubit-channel-handedness)

**Referenced by** · [When does a noisy qubit improve delayed spin readout?](../answers/learning-a-f.md#delayed-spin-memory) · [Can a polarization link carry quantum information when its loss axes change?](../answers/communication-m-r.md#quantum-polarization-loss-coding) · [How many uses of a qubit channel in one hidden frame can reveal its handedness?](../answers/learning-m-r.md#qubit-channel-handedness)

## Quantum-Clock-Calibration-Cost

**How does uncertainty in a quantum clock’s speed constrain elapsed-time precision?**

Even a noiseless operational-time readout faces a risk floor proportional to squared interval scale divided by expected calibration events at large event budgets.

**Conditions and limits.** The unknown speed has fixed uncertainty width. The independent finite-state classical reference is removed before timing begins.

[Original source](https://github.com/GoGoKo699/Quantum-Clock-Calibration-Cost/blob/097c559f31bd7bef2ae1fb175462242cd9649f5d/README.md#L3-L12) · [Project record](../projects/Quantum-Clock-Calibration-Cost.json)

**Terminology** · reference exposure · timing precision

## Quantum-Clock-Restart-Limits

**What happens to clock precision if very early hidden restarts are strongly suppressed?**

When the chance of a fault by time t is exp(−(γt)^(−s)), quantum precision scales as R²/(ln R)^(2/s) and classical precision as R/(ln R)^(1/s).

**Conditions and limits.** R compares the allowed strength with the fault scale. The clock resets completely on a fault or tick, and time spent in every interrupted attempt counts. The large-R law allows growing dimension.

[Original source](https://github.com/GoGoKo699/Quantum-Clock-Restart-Limits/blob/3b48e66643da9334c6b744e3850c56448b9d6f09/README.md#L3-L78) · [Project record](../projects/Quantum-Clock-Restart-Limits.json)

**Terminology** · clock resets · inverse Weibull restarts · protected start

**References and methods used** · [What reset bias is needed for a precise quantum clock?](../answers/thermodynamics-m-r.md#quantum-clock-entropy-limits)

**Referenced by** · [What reset bias is needed for a precise quantum clock?](../answers/thermodynamics-m-r.md#quantum-clock-entropy-limits)

## Quantum-Curvature-Readout

**How precisely can binary probes recover phase curvature with unknown offset and slope?**

With n equally spaced probes the minimax expected loss 2−2cos(error) is asymptotic to 1024π²/n⁶. A parallel probe achieves the leading constant even against adaptive strategies.

**Conditions and limits.** Each site is used once. Offset, slope and second difference are arbitrary angles. The spacing stays fixed as the array grows.

[Original source](https://github.com/GoGoKo699/Quantum-Curvature-Readout/blob/ca56b3b37d78d9b62e8e8312f33bf47d08228f24/README.md#L3-L11) · [Project record](../projects/Quantum-Curvature-Readout.json)

**Terminology** · frequency chirp · quadratic phase · second difference

## Quantum-Dark-Direction-Receiver

**When do collective measurements become necessary to locate an empty direction in a quantum state?**

In dimension d, separate measurements are optimal through d minus one specimens. At d specimens the optimum requires measuring all d together.

**Conditions and limits.** The dimension is at least three and independent specimens uniformly occupy the complement of an unknown ray.

[Original source](https://github.com/GoGoKo699/Quantum-Dark-Direction-Receiver/blob/bb777ee286df0d6ec99d975ea0a30b652a5a3740/README.md#L3-L5) · [Project record](../projects/Quantum-Dark-Direction-Receiver.json)

**Terminology** · empty direction · ray estimation

**References and methods used** · [How many one-bit photon trials does focusing require as the number of feedback rounds changes?](../answers/control-m-r.md#photon-feedback-focusing)

**Referenced by** · [How many one-bit photon trials does focusing require as the number of feedback rounds changes?](../answers/control-m-r.md#photon-feedback-focusing)

## Quantum-Detector-Memory

**Can the frequencies and sizes of rare Pauli supports determine detector calibration cost?**

The setting probabilities alone cannot determine the cost. Which Pauli observables are rare can change it exponentially. For unknown setting frequencies, feedback after a pilot that records only labels matches the known-frequency call order. A fixed probe schedule can require order d times as many calls.

**Conditions and limits.** The detector reveals each setting after consuming its probe. The comparison uses a common call budget. The pilot uses independent settings from a fixed positive distribution and no retained quantum reference. Here d is the input dimension.

[Original source](https://github.com/GoGoKo699/Quantum-Detector-Memory/blob/cf70d1244f5e7b7e1dbab05e06bf25c12319f3ad/README.md#L3-L90) · [Project record](../projects/Quantum-Detector-Memory.json)

**Terminology** · Pauli calibration · retained ancilla

## Quantum-Endpoint-Drift-Calibration

**When does feedback delay prevent endpoint detuning calibration?**

If the detuning gap is at most twice the drift-rate bound times the delay, worst-case success is one half regardless of observation time.

**Conditions and limits.** Only the detuning at correction time matters and drift can continue after observation ends.

[Original source](https://github.com/GoGoKo699/Quantum-Endpoint-Drift-Calibration/blob/caf162cde764468ab13284a8ceeca44a9d7234b9/README.md#L3-L9) · [Project record](../projects/Quantum-Endpoint-Drift-Calibration.json)

**Terminology** · latency · Ramsey sensing

## Quantum-Erasure-Budget-Metrology

**How much phase information survives loss of any three of thirty sensors?**

A four-level protected register and symmetric probes achieve optimal worst-case quantum Fisher information 115.20, compared with 27 for independent Ramsey probes.

**Conditions and limits.** The phase exposure is parallel and the erased positions are announced.

[Original source](https://github.com/GoGoKo699/Quantum-Erasure-Budget-Metrology/blob/0cd6b6a15caf2efc001a1ce6fd6123acd1eb2ebd/README.md#L3-L12) · [Project record](../projects/Quantum-Erasure-Budget-Metrology.json)

**Terminology** · loss tolerant sensing · simultaneous phase estimation · unknown erasure count

**References and methods used** · [How quickly can a bounded coupling turn unequal rail loss into a state-independent erasure?](../answers/control-m-r.md#quantum-dual-rail-erasure-control)

**Referenced by** · [How quickly can a bounded coupling turn unequal rail loss into a state-independent erasure?](../answers/control-m-r.md#quantum-dual-rail-erasure-control)

## Quantum-Feedback-Budget-Metrology

**How should a sensor allocate limited feedback among sites with different flip rates?**

Protecting sites in decreasing order of signal strength per flip rate achieves optimal long-time local Fisher information.

**Conditions and limits.** The array is fixed and each transverse flip is reported immediately with its site and time. The correction budget is capped.

[Original source](https://github.com/GoGoKo699/Quantum-Feedback-Budget-Metrology/blob/d624d1522eb742b364f7ce6e3ac2abffb918dd1e/README.md#L3-L15) · [Project record](../projects/Quantum-Feedback-Budget-Metrology.json)

**Terminology** · error reports · frequency sensing

**Open at this revision.** [With a hard budget on changes to the physical signal observables, what local frequency precision can general coherent controls attain under delayed or incomplete reports?](https://github.com/GoGoKo699/Quantum-Feedback-Budget-Metrology/blob/d624d1522eb742b364f7ce6e3ac2abffb918dd1e/README.md#L48-L48)

**Related questions**

- [Can measurement and feedback outperform coherent control?](../routes/measurement-and-feedback.md)

## Quantum-Field-Chirality-Sensing

**Can three spins sense magnetic-field handedness without a calibrated axis?**

Three spins alone cannot detect simultaneous reversal. Adding a sheltered spin and comparing two exchange schedules reveals the signed triple product. Allowing b coherent short exposures before reset changes the fixed-confidence slot cost to order max(1/t, 1/(b³t⁴)) for exposure time t.

**Conditions and limits.** Single-exposure blindness assumes no calibrated spin axis. The cost comparison uses invariant controls and a nonzero chirality gap.

[Original source](https://github.com/GoGoKo699/Quantum-Field-Chirality-Sensing/blob/504740bcda36eab6095588cddffd19d5764aba60/README.md#L3-L22) · [Project record](../projects/Quantum-Field-Chirality-Sensing.json)

**Terminology** · magnetic fields · scalar triple product

## Quantum-Field-Extrapolation

**What accuracy can a qubit scanning at height b attain for the field at lower height a?**

Under a total exposure budget T and known Markov dephasing rate γ, optimal worst-case squared error has order max(T⁻²,γ/T) raised to a/b. A signed scan combines the spatial samples in one Ramsey phase.

**Conditions and limits.** The field extends bounded real periodic boundary data harmonically. Heights are fixed and positive with a below b. Positions are chosen classically and switching and ideal controls use no sensing time.

[Original source](https://github.com/GoGoKo699/Quantum-Field-Extrapolation/blob/27b09313f08182fb0c37377fa02933df3609f1e7/README.md#L3-L31) · [Project record](../projects/Quantum-Field-Extrapolation.json)

**Terminology** · qubit sensors · sensing time · signed Ramsey scans

## Quantum-Flux-Observability

**What determines the number of short experiments needed to distinguish magnetic flux patterns?**

The shortest cycle with differing flux sets the optimum. The inverse-time exponent is twice the rounded-up half-length of that cycle.

**Conditions and limits.** The finite graph and candidate assignments are fixed, with ideal site detection and instantaneous phase control.

[Original source](https://github.com/GoGoKo699/Quantum-Flux-Observability/blob/88bb1d0f954af38544eeea67be53e771c924f20e/README.md#L3-L9) · [Project record](../projects/Quantum-Flux-Observability.json)

**Terminology** · magnetic flux readout

**References and methods used** · [Can distant photon stations estimate relative loop axes without a common polarization frame?](../answers/sensing-m-r.md#quantum-holonomy-readout)

**Referenced by** · [Can distant photon stations estimate relative loop axes without a common polarization frame?](../answers/sensing-m-r.md#quantum-holonomy-readout)

## Quantum-Frame-Blind-Differential-Sensing

**When does an unknown common rotation reduce sensitivity in a spin array?**

Opposite pairing after centering can attain the geometric bound. Three directions separated by 120 degrees instead attain seven against a bound of nine.

**Conditions and limits.** Site generators are known and all returned spins undergo one common unknown rotation.

[Original source](https://github.com/GoGoKo699/Quantum-Frame-Blind-Differential-Sensing/blob/d2b0e9bd10804c6b2abe898fab9d783c0af7a279/README.md#L3-L5) · [Project record](../projects/Quantum-Frame-Blind-Differential-Sensing.json)

**Terminology** · reference frame · spin array

## Quantum-Gyroscope-Backaction

**How much does a gyroscope change when reading two spins?**

Joint readout makes minimum disturbance fourth order in weak guessing bias. Discarding the first signal with only a classical record gives second order.

**Conditions and limits.** The signals are antiparallel spin-half states and the disturbance is average gyroscope infidelity.

[Original source](https://github.com/GoGoKo699/Quantum-Gyroscope-Backaction/blob/6a56e40ec27e87a9aa5e1da59795c86ec5635d04/README.md#L3-L10) · [Project record](../projects/Quantum-Gyroscope-Backaction.json)

**Terminology** · directional reference · measurement disturbance

## Quantum-Holonomy-Readout

**Can distant photon stations estimate relative loop axes without a common polarization frame?**

The exact informative-window photon threshold equals the sum of the two loop lengths plus twice their bridge length.

**Conditions and limits.** Individual loop spectra are fixed and nondegenerate and each local frame stays stable within a window.

[Original source](https://github.com/GoGoKo699/Quantum-Holonomy-Readout/blob/f7f0d9447ffc3bfa73019c588d8b916589523c86/README.md#L3-L5) · [Project record](../projects/Quantum-Holonomy-Readout.json)

**Terminology** · magnetic flux readout

**References and methods used** · [What determines the number of short experiments needed to distinguish magnetic flux patterns?](../answers/sensing-m-r.md#quantum-flux-observability)

**Referenced by** · [What determines the number of short experiments needed to distinguish magnetic flux patterns?](../answers/sensing-m-r.md#quantum-flux-observability)

## Quantum-Illumination-Feedback

**Can quantum illumination outperform coherent signals after paying to learn the return phase?**

With one classical phase update, the full-record receiver beats even phase-informed coherent mixtures in asymptotic detection exponent.

**Conditions and limits.** The phase is static. The certificate uses brightness 0.001, background 10, specified gain and pilot fraction, and positive reflectivity up to 0.1.

[Original source](https://github.com/GoGoKo699/Quantum-Illumination-Feedback/blob/2b47472b7930168b5aab53f040c6730a4bbb4cf9/README.md#L3-L20) · [Project record](../projects/Quantum-Illumination-Feedback.json)

**Terminology** · phase update · pilot calibration · target detection

## Quantum-Illumination-Memory-Calibration

**Can a quantum illumination receiver detect a target without separately estimating idler loss and added noise?**

Conditioning on total idler count removes unknown memory brightness from the target-absent law and enables an advantage over phase-informed coherent mixtures.

**Conditions and limits.** The guarantee uses independent stationary Gaussian memory in the specified low-noise, high-transmission regime.

[Original source](https://github.com/GoGoKo699/Quantum-Illumination-Memory-Calibration/blob/dedcc93ef56ea8a6f92a6f11aa4edff6b9276f96/README.md#L3-L22) · [Project record](../projects/Quantum-Illumination-Memory-Calibration.json)

**Terminology** · idler attenuation · target detection

## Quantum-Illumination-Noise-Tails

**What advantage survives when background brightness has a power-law tail?**

For a power-law bound of exponent p, the optimal quantum and coherent errors both decay as N raised to −p. Their ratio favors quantum illumination by a strict constant even when the mean can diverge. Under simultaneous mean and second-moment constraints, the quantum error has three regimes, including an interval where both constraints bind.

**Conditions and limits.** The transmitter sends N signal photons across many more modes under fixed reflectivity and an unknown common phase. The background is independent of the preparation.

[Original source](https://github.com/GoGoKo699/Quantum-Illumination-Noise-Tails/blob/f89846cec7a87729e5f4d535a1ef826cd5665fda/README.md#L3-L53) · [Project record](../projects/Quantum-Illumination-Noise-Tails.json)

**Terminology** · background bursts · heavy tails · power-law background · target detection · two moment bounds

## Quantum-Imaging-Calibration

**Can a fixed optical measurement attain quantum superresolution with unknown jitter?**

A four-outcome measurement resolving three spatial modes and their complement matches the collective resolution order.

**Conditions and limits.** The two equal incoherent sources have known centroid and independent Gaussian jitter. Calibration photons count.

[Original source](https://github.com/GoGoKo699/Quantum-Imaging-Calibration/blob/d9087c70d4b1a9f7e8dcca631ccac922d9879a3e/README.md#L3-L5) · [Project record](../projects/Quantum-Imaging-Calibration.json)

**Terminology** · timing uncertainty

**References and methods used** · [Do individual photon arrival gaps matter when imaging a moving pair?](../answers/sensing-m-r.md#quantum-imaging-timing)

**Referenced by** · [Do individual photon arrival gaps matter when imaging a moving pair?](../answers/sensing-m-r.md#quantum-imaging-timing)

## Quantum-Imaging-Timing

**Do individual photon arrival gaps matter when imaging a moving pair?**

The quantum resolution limit depends on those gaps. Measuring disjoint adjacent pairs achieves the optimal order even against collective readout.

**Conditions and limits.** The common centroid follows Brownian motion and the Gaussian point-spread function is known.

[Original source](https://github.com/GoGoKo699/Quantum-Imaging-Timing/blob/fffb5235fbabe42d4787b43aeea2f18040dae1d0/README.md#L3-L3) · [Project record](../projects/Quantum-Imaging-Timing.json)

**Terminology** · timing uncertainty

**References and methods used** · [Can a fixed optical measurement attain quantum superresolution with unknown jitter?](../answers/sensing-m-r.md#quantum-imaging-calibration)

**Referenced by** · [Can a fixed optical measurement attain quantum superresolution with unknown jitter?](../answers/sensing-m-r.md#quantum-imaging-calibration) · [Can pairs of photons distinguish one wandering light source from two moving together?](../answers/sensing-s-z.md#superresolution-block-size)

## Quantum-Noise-Line-Search

**When does classical feedback reduce the shot cost of finding a fluctuating spectral line?**

Among M candidate frequencies, unrestricted feedback takes order M(q+θ)/θ² shots for field variance θ and detector flip probability q. A perfect detector needs only one batch at this order. With fixed positive detector noise and weak signals, feedback saves a logarithmic factor.

**Conditions and limits.** One frequency stays fixed while the Gaussian amplitudes change independently on each shot. The interaction is bounded and only one noisy bit survives each shot. Cross-shot coherent storage and pulse engineering are excluded.

[Original source](https://github.com/GoGoKo699/Quantum-Noise-Line-Search/blob/6603dee0d76feaf6b6e6292bc95d3865c641a005/README.md#L3-L25) · [Project record](../projects/Quantum-Noise-Line-Search.json)

**Terminology** · matched filters · one-bit shots · qubit sensors

## Quantum-Paired-Ramsey-Calibration

**How long must a qubit’s preparation and readout stay stable to identify its rotation angle?**

Two successive binary shots per stability window suffice despite arbitrary changes between pairs. One can be uninformative.

**Conditions and limits.** The angle lies in a fixed interior interval. With a positive visibility floor below one, at most four rotations per shot suffice for consistency.

[Original source](https://github.com/GoGoKo699/Quantum-Paired-Ramsey-Calibration/blob/1cdf05bacaacc90f0f9b834e521cbb2035032618/README.md#L3-L21) · [Project record](../projects/Quantum-Paired-Ramsey-Calibration.json)

**Terminology** · rotation angle

## Quantum-Passive-Field-Sensing

**How do calibration errors limit single-exposure sensing of a polynomial coefficient?**

Under bounded deterministic phase errors the risk scales as 1/(Nk) plus the squared error bound. For differences of adjacent independent Gaussian errors plus independent noise of variance σ², risk is of order 1/(Nk) + σ²/N for N sensors and entanglement depth k.

**Conditions and limits.** One exposure, fixed physical aperture and polynomial degree, and small phase errors.

[Original source](https://github.com/GoGoKo699/Quantum-Passive-Field-Sensing/blob/3a0576be107e544ea5da4f190e2f684873cf1245/README.md#L3-L16) · [Project record](../projects/Quantum-Passive-Field-Sensing.json)

**Terminology** · polynomial field

## Quantum-Precision-Limits

**Can coherent circuit access determine a multiparameter Holevo precision bound without full-state reconstruction?**

Bures tomography learns a compact state-and-derivative Gram matrix, permitting certified classical optimization on the smaller model.

**Conditions and limits.** The application concerns low-rank sensing models with coherent preparation access. The supplied purification workspace may be arbitrarily large.

[Original source](https://github.com/GoGoKo699/Quantum-Precision-Limits/blob/790f9106cde3f72c3c17f54e22d98fad63fcc763/README.md#L3-L10) · [Project record](../projects/Quantum-Precision-Limits.json)

**Terminology** · Holevo bound

## Quantum-Readout-Rank-Threshold

**How many copies must a fixed readout process jointly to retain sensitivity without knowing the eigenbasis?**

Two copies attain a sharp uniform quarter of quantum Fisher information for rank-two states. No fixed finite block suffices for full-rank qutrits.

**Conditions and limits.** The rank-two result allows unknown moving support in ambient dimension at least three, without a lower eigenvalue bound.

[Original source](https://github.com/GoGoKo699/Quantum-Readout-Rank-Threshold/blob/6e620aadee453168c43dd0a1ad901f8753d01a4f/README.md#L3-L13) · [Project record](../projects/Quantum-Readout-Rank-Threshold.json)

**Terminology** · measurement calibration

**References and methods used** · [How much quantum Fisher information can one calibrated measurement preserve in every direction?](../answers/sensing-a-f.md#calibrated-quantum-readout)

**Referenced by** · [How much quantum Fisher information can one calibrated measurement preserve in every direction?](../answers/sensing-a-f.md#calibrated-quantum-readout)

## Quantum-Sensing-Beyond-Stabilizers

**Can stabilizer probes attain inverse-square global risk after correlated erasures of half the sensors?**

For an explicit family of masks, a probe without protected memory achieves inverse-square risk. Locally rotated stabilizer probes lose a power even with protected stabilizer memory.

**Conditions and limits.** The phase acts once per sensor. The receiver learns which sites were lost. The separation concerns a designed mask family and allows unrestricted connectivity.

[Original source](https://github.com/GoGoKo699/Quantum-Sensing-Beyond-Stabilizers/blob/6465351650c015e278554ee63421cfd6868dcf8a/README.md#L3-L23) · [Project record](../projects/Quantum-Sensing-Beyond-Stabilizers.json)

**Terminology** · correlated erasures · phase sensing · stabilizer metrology

## Quantum-Sensing-Without-Bath-Resets

**Can repeated sensing reach shot-noise precision without resetting a finite environment?**

An explicit protocol bounds mean-square frequency error by a constant divided by the number of repetitions, uniformly over initial bath states.

**Conditions and limits.** The joint Lindblad model is known and the signal acts only on the probe. The general construction needs increasingly frequent ideal local recovery.

[Original source](https://github.com/GoGoKo699/Quantum-Sensing-Without-Bath-Resets/blob/163a77ea959ec73058440866ae05b9b6a7123ecb/README.md#L3-L15) · [Project record](../projects/Quantum-Sensing-Without-Bath-Resets.json)

**Terminology** · bath qubit · repeated collisions

**References and methods used** · [Can two uncalibrated collisions identify an inaccessible qubit’s channel?](../answers/dynamics-m-r.md#quantum-collision-memory-readout)

**Referenced by** · [Can two uncalibrated collisions identify an inaccessible qubit’s channel?](../answers/dynamics-m-r.md#quantum-collision-memory-readout)

## Quantum-Spatial-Noise-Search

**Does identifying an unknown fluctuating spatial profile require more snapshots than detection?**

Detection and identification both require order max(1, m/(n²v)) snapshots for m possible Walsh patterns, n sensors and field variance v. Known-pattern detection removes the factor m from the second term.

**Conditions and limits.** Equal sensor groups experience one parallel interaction per snapshot. The Gaussian amplitude refreshes independently, variance is known and the null is the identity. The target success is at least two thirds.

[Original source](https://github.com/GoGoKo699/Quantum-Spatial-Noise-Search/blob/60f520a555e89ec11776025206efec717af5fd81/README.md#L3-L13) · [Project record](../projects/Quantum-Spatial-Noise-Search.json)

**Terminology** · Gaussian spatial noise · sensor arrays · Walsh profiles

## Quantum-Superresolution-Memory

**Can a classical record alone distinguish unresolved sources of different separations but equal image width?**

The best limiting accuracy needs exactly one qubit retained between photons alongside classical feedback.

**Conditions and limits.** The wider pair has a four-to-one brightness ratio. Both scenes have the same centroid, a known Gaussian response and separations shrinking with photon count.

[Original source](https://github.com/GoGoKo699/Quantum-Superresolution-Memory/blob/86bb6b5ff003d04b2659218c6d0e7f0fd32edbca/README.md#L3-L9) · [Project record](../projects/Quantum-Superresolution-Memory.json)

**Terminology** · memory loss · optical resolution

**Open at this revision.** [In the 4-to-1 telescope experiment, what is the exact limiting success probability with only classical information retained between the two exposure halves?](https://github.com/GoGoKo699/Quantum-Superresolution-Memory/blob/86bb6b5ff003d04b2659218c6d0e7f0fd32edbca/README.md#L9-L19)

**References and methods used** · [Can weak measurement improve comparisons when quantum storage may fail?](../answers/learning-a-f.md#erasure-hedged-quantum-readout)

**Referenced by** · [Can weak measurement improve comparisons when quantum storage may fail?](../answers/learning-a-f.md#erasure-hedged-quantum-readout)

## Quantum-Thermometer-Dynamic-Range

**What is the smallest worst-case log-temperature error for one equilibrium reading of n spins?**

For interval width L ≥ 1 the minimax squared log error is Θ(L/n + (L/n)²). Geometric gaps suffice and attain (1+o(1))L/(n ln 2) when L grows and L/n vanishes. Keeping the dense-grid error order requires energy width of at least order n/L in units of the highest temperature.

**Conditions and limits.** The design is fixed beforehand. The bound counts spins and leaves gap ratios, measurement resolution and equilibration time unconstrained.

[Original source](https://github.com/GoGoKo699/Quantum-Thermometer-Dynamic-Range/blob/881c90656099bfe34b2da267bee106cfee343cde/README.md#L3-L16) · [Project record](../projects/Quantum-Thermometer-Dynamic-Range.json)

**Terminology** · adaptive gap selection · geometric level spacing · single-shot thermometry · temperature range · two-stage thermometry

## Quantum-Thermometry-Feedback

**How many rounds of thermometry feedback yield inverse-square global risk?**

With N thermalized qubit uses, the sharp batch count is the base-two logarithm of the natural logarithm of N up to an additive constant.

**Conditions and limits.** Temperature lies in a fixed positive bounded interval. Calibration counts toward the budget and Hamiltonians change only between batches.

[Original source](https://github.com/GoGoKo699/Quantum-Thermometry-Feedback/blob/6e1753171c1a235449fc7e7a60650cf5011849fb/README.md#L3-L13) · [Project record](../projects/Quantum-Thermometry-Feedback.json)

**Terminology** · Gibbs preparation

**Open at this revision.** [For a fixed number of Gibbs preparation batches and a pathwise budget of thermalized qubits, what are the optimal leading constants in worst-case squared log-temperature risk?](https://github.com/GoGoKo699/Quantum-Thermometry-Feedback/blob/6e1753171c1a235449fc7e7a60650cf5011849fb/README.md#L55-L59)

**Related questions**

- [Can I determine absolute temperature without calibrating every coupling?](../routes/thermometer-calibration.md)

## Quantum-Thermometry-Locality

**How accurately can a local thermometer infer the initial temperature of an extended bath?**

The optimal squared log-temperature error scales inversely with contact length plus the distance set by the exchange scale and elapsed time.

**Conditions and limits.** A semi-infinite XX chain is prepared once. Access stays within the first sites and inverse temperature lies in a fixed positive compact interval.

[Original source](https://github.com/GoGoKo699/Quantum-Thermometry-Locality/blob/c8aee5d544a7fdbc9c127f4238fb671706523be6/README.md#L3-L13) · [Project record](../projects/Quantum-Thermometry-Locality.json)

**Terminology** · cold thermometry · quadratic band edge · spin thermometer

**Open at this revision.** [At a quadratic band edge, can a single sensor spin attain the low-temperature law? How does the precision change when the field approaches the edge with temperature?](https://github.com/GoGoKo699/Quantum-Thermometry-Locality/blob/c8aee5d544a7fdbc9c127f4238fb671706523be6/README.md#L94-L98)

## Quantum-Tick-Window

**How reliably can a static clock put its first tick in the last window before a deadline?**

For dimension d, initial rank r, window w, deadline L and monitoring budget Γ, put c=dw/(rL) and g=ΓL/d. The maximum tends to min(c(1−exp(−g)), 1−exp(−gc)) as r grows with positive finite limiting ratios. One monitored port suffices.

**Conditions and limits.** The initial state is uniform on a chosen subspace. Hidden noise is unital. The budget bounds the trace of the monitoring effect. There is no feedback or bandwidth cap.

[Original source](https://github.com/GoGoKo699/Quantum-Tick-Window/blob/83de817760c0340e61f63c89f58eb36c5272b0d7/README.md#L3-L27) · [Project record](../projects/Quantum-Tick-Window.json)

**Terminology** · autonomous clock · first passage time · time concentration

## Quantum-Trajectory-Reference-Threshold

**How many idle qubits enable fault localization without wrong answers?**

At least one idle qubit per affected site is needed for nonzero normalized success. For a single fault, the square root of sensor count rounded up matches full gain.

**Conditions and limits.** The pulse has known axis and unknown angle. A number-conserving receiver can abstain and at most half the sensors are affected.

[Original source](https://github.com/GoGoKo699/Quantum-Trajectory-Reference-Threshold/blob/41e1fa4e9ed063b4b3e284f623846af99cd2a14c/README.md#L3-L14) · [Project record](../projects/Quantum-Trajectory-Reference-Threshold.json)

**Terminology** · disturbance localization

## Ramsey-Pattern-Readout

**Can an extra exposure replace joint readout of a Ramsey sensor array?**

With two exposures separate sites have limiting success at most one quarter. Three exposures allow individual measurements with vanishing error.

**Conditions and limits.** Each exposure adds a fresh uniform common phase. The task is to recover a fixed binary sign pattern up to global reversal.

[Original source](https://github.com/GoGoKo699/Ramsey-Pattern-Readout/blob/c6f7c495cc5d7e18bb7d96dc3fa730ae3d735b9b/README.md#L3-L10) · [Project record](../projects/Ramsey-Pattern-Readout.json)

**Terminology** · critical phase flips · random common phase · relative signs · whole-pattern success

**Open at this revision.** [Are the two-exposure upper bounds attainable for sites partitioned into groups of bounded size?](https://github.com/GoGoKo699/Ramsey-Pattern-Readout/blob/c6f7c495cc5d7e18bb7d96dc3fa730ae3d735b9b/README.md#L10-L10)
