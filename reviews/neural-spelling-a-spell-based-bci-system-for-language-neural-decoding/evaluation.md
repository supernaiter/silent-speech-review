Evaluator: a language model separate from the writer

Target: Jiang et al., "Neural Spelling", IEEE TBME 2026. Wiki pid: doi-10.1109-tbme.2026.3691322. The wiki source is arXiv 2501.17489 v2. I also fetched arXiv v1 (2025-01-29) and compared it. In v1, Top-1 is 33.10 ± 11.54, the BART rows are 38.94/46.68 and 53.54, the claim to be "first to collect" is there, and the NeuroAiR 44.04% sentence is there, so the version check passes. I read NeuroAiR (arXiv 2308.03555 v1, Sec. II-A and III-A) in its own text. I also checked the concurrent arXiv 2503.11202 (Ravishankar, Zajzon, de Sa, 2025-03-14), the later arXiv 2509.03111 and 2510.19832, and Wang 2018, and I looked up the DOIs in Crossref.

## Findings

1. **major: the standing and the M04 reasoning rest on a misreading of NeuroAiR.**
   - Text at fault:
     - "the nearest, 44.04% for 26 air-written letters, used one block per letter" (Verdict, standing).
     - "the full-alphabet two air-write one letter per block [2]" (M04).
     - "since blocks let drift stand in for letters" (M04).
     - verdict.json `basis`: "the only earlier 26-letter writing result used one block per letter, which the target avoids".
     - The same claim appears in the audit `state_of_the_art.metric` and in linkedin.txt ("came from one recording block per letter").
   - Evidence: NeuroAiR Sec. II-A says "Upon pressing the spacebar, a character was displayed ... In this manner, each participant wrote 100 sets of the 26 English uppercase alphabets ... Every letter of the alphabet was recorded separately, and after every five sets of recording, the participant was given a rest period." The recording unit is a set of all 26 letters, repeated 100 times with rests after every five sets. "Recorded separately" means each letter was its own prompted trial. It does not mean a block of one letter. The order within a set is not stated, but it is not blocked by letter.
   - NeuroAiR is therefore a matched-condition prior: 26 executed (air-)written letters, scalp EEG, within-participant 10-fold, 10 participants, 44.04%. The concurrent Ravishankar et al. (arXiv 2503.11202, 2025-03) put the two side by side as the two all-26-letter studies, "around 45% and 31% respectively on the entire letter set".
   - Fix:
     - Set `standing.at_publication` to "below the best". Name the remaining differences: air versus stylus, 31 versus 64 channels, 10 versus 28 participants, and a 10-fold split versus a split the target does not state.
     - Rewrite the first Verdict sentence: 33.10% against the prior 44.04% on 26 executed letters [2], with no later executed-writing result. Drop the drift rationale.
     - Correct the audit metric, `basis`, the slots note and linkedin.txt to match.

2. **major: M02 is wrong in the table.**
   - Text at fault: "M02 Training-only supervision | Letter label only | None".
   - Evidence: Sec. IV-A1. The pen trajectory, passed through a pre-trained ResNet-18 trajectory encoder, enters the training loss ("In the training phase, the final loss ... 0.35×lossCE + 0.65×lossConL"). Inference uses EEG only. So the paper's own headline component, a trajectory used only in training, sits in M02, and the review credits it with 5.87 points (27.23 to 33.10, Table II).
   - Fix:
     - Set M02 to "Pen trajectory, contrastive, training only".
     - Compare it with the kinematic-decoding prior Crell and Müller-Putz [5], which decodes continuous trajectories from EEG to classify letters. Verdict: standard, with Crell as the deciding prior.
     - Move the 5.87-point sentence out of the M04 section into an M02 line.

3. **minor: the M04 verdict is right on substance, but the stated reason is wrong.**
   - Text at fault: "each element existed and no comparison shows it changing a result: standard."
   - Assessment: I judge M04 standard, not ahead.
     - (a) By design: covering all 26 letters was already done in executed writing (NeuroAiR, prior 2023-08). Randomising trial order is routine trial-design practice, and Crell [5] shuffled its ten letters. The conjunction of the two adds no new design element.
     - (b) By result: the target is below NeuroAiR.
     - (c) First demonstration: decoding 26 executed letters from scalp EEG already existed.
     - Ullah [4] and Crell [5] do not decide it. Ullah is imagery, read from its abstract only. Crell has ten letters.
   - Fix: state these three points in the M04 paragraph instead of the drift argument. Keep "standard".

4. **minor: a concurrent paper that supports the review's confound point is missing.**
   - Ravishankar et al. (arXiv 2503.11202, 2025-03-14, [concurrent]) report three relevant results:
     - known movement onset strongly inflates reported letter decoding;
     - NeuroAiR's frontal and temporal electrodes alone (Fp1, Fp2, T8, TP10, P8) reach about 24%, which suggests eye or shoulder movement;
     - one horizontal-eye ICA component alone gives 85.6% on Pei and Ouyang's task.
   - This is direct field evidence for "prefrontal gamma ... without muscle controls" and for "epochs ... 1 s before pen-down". The target epochs on pen-down, which is the onset-known case.
   - Fix: cite it as [concurrent] in "Where the claims outrun the evidence" and in the Verdict's last sentence. It may also replace part of the Wang [6] argument; see finding 5.

5. **minor: the cue-confound wording outruns its evidence.**
   - Text at fault: "in epochs that start 1 s before pen-down, close to a letter cue that EEG decodes on its own [6]".
   - Evidence: Wang 2018 decodes viewed letters 180–380 ms after stimulus onset, and accuracy "faded after 380 ms" to chance. The target's cue onset is at least 2 s before writing begins (§V-C: cue for 2000 ms, then writing within 3000 ms). What can fall inside the −1 s epoch is the cue still on screen and its offset, not the onset response Wang measured.
   - Fix: say that the epoch may contain the end of the 2000 ms cue display and the eye movements that go with it. Support this with Ravishankar [concurrent] and keep the question to the authors. Use Wang only for the narrower point that letter identity is visible in EEG.

6. **minor: the standing omits higher numbers from other 26-letter studies.**
   - Ullah and Halim [4] (prior) report 95.2% over 26 imagined letters, from the abstract.
   - arXiv 2510.19832 ([later], listed in the Appendix population) reports 89.83% on imagined 26 letters plus rest, recorded one block per letter.
   - The review names only the roughly 20% result [3] for today.
   - Fix: in the standing or in the M04 state-of-the-art line, name both with the condition that separates them (imagery; blocked recording or an unknown order). Otherwise a reader sees the field's best 26-letter numbers silently left out.

7. **minor: the review relies on BART rows that it later calls duplicated, and it misses a third copy.**
   - Text at fault:
     - M07: "In simulation the curriculum cuts BART-large WER from 53.54% to 46.68%".
     - Claims section: "Tables III and IV give identical BART-large rows ...".
   - Evidence:
     - The same two BART-large rows (CER/WER 44.96/53.54 and 38.94/46.68) appear in Table III (curriculum no/yes) and in Table IV (space no/yes). This holds in both v1 and v2.
     - Table V's BART-base row at K = 3, which is the default k = 3, is also 58.52 … 44.96 53.54, the same as the BART-large "no curriculum" row.
     - So the default BART-base configuration has three different WERs: 113.22 (Table III), 76.22 (Table IV) and 53.54 (Table V).
   - Fix: in M07, say that the curriculum gain rests on rows that Table IV repeats under the space ablation, so it is unconfirmed. Add Table V to the inconsistency bullet. Do not use 53.54 → 46.68 as an established gain.

8. **minor: the M07 reason uses the wrong criterion.**
   - Text at fault: "Standard: borrowed from error correction for speech recognition (§I), with no gain shown on decoded sentences".
   - Problem: borrowing from another field does not make a component standard (SKILL step 4: a component first made to work for this task is judged under (b) or (c)). The real ground is that the design departs from 0 of 6 earlier decoders, yet it has no comparison with per-step language model coupling and no decoded-sentence evidence. That is "not supported well enough to call". One could argue it is a regression, because it discards per-letter confidence.
   - Fix: drop "borrowed from ..." as the reason and state the actual ground.

9. **minor: the M07 and M12 denominator is understated.**
   - Text at fault: "all 6 earlier neural spelling-type decoders".
   - Problem: scalp EEG P300 and RSVP spellers that fuse letter-level classifier evidence with an n-gram language model meet the inclusion rule (Oken [8] is already included), yet only one is counted. Examples are Speier et al. 2012 (J Neural Eng) and Kindermans et al. 2012. The direction (per-step probabilities, 0 generative correctors) does not change.
   - Fix: write "6 of 6 earlier decoders examined", or add these spellers and report the larger denominator. LinkedIn's "per-letter probabilities" is also inaccurate for Feng [11], which uses syllables; use "per-step".

10. **minor: "fine-tuning and test texts are not separated" states as fact something the paper leaves unstated.**
    - Evidence: §V-F1 says only "All stories are included in our testing set." The fine-tuning corpus is never named.
    - Fix: "the fine-tuning corpus is not named and all 1,320 stories are test items (§V-F1)".

11. **minor: "Averaged confusions drop trial variation and participant differences" is an inference stated as fact.**
    - Evidence: Eq. 6 averages over the samples of each letter. The paper describes subject-specific curricula ("subject-specific letter decoders", §IV-A2a). Whether the averaging is pooled across participants is not stated.
    - Fix: keep trial variation. Turn the participant point into a question, or word it as "if pooled across participants, ...".

12. **minor: the claim of "first with all 26 letters" leans partly on the wrong citation.**
    - Text at fault: "contradicted by its own citation [2] and by [4]".
    - Problem: the target's claim concerns "EEG-based handwriting". Ullah [4] is visual imagery, which does not contradict it. NeuroAiR [2] does.
    - Fix: cite [2] alone, or call [4] imagery.

13. **minor: the audit is internally inconsistent.**
    - Evidence: in the M04 audit `candidates`, the four `cite:` priors that form the population (Pei, NeuroAiR, Ullah, Crell) carry `decision: "exclude"` with the reason "not a scalp EEG decoder (signal: unknown)". Meanwhile `usual_approach` and `read_prior` count them as included.
    - Fix: set their decision to "include" with a reason.

14. **minor: `<!--calc-->` markers are misused.**
    - The markers sit on sentences that contain no arithmetic of the reviewer's own: the M04 "Usual approach" paragraph, M04 "The combination (0 of 4 ...)" and the last question to the authors.
    - The one real calculation (33.10 − 27.23 = 5.87) is marked correctly.
    - Fix: remove the stray markers. If "28" is meant as 32 − 4, cite §V-A for it instead.

15. **minor: linkedin.txt needs changes.**
    - It repeats finding 1 ("came from one recording block per letter"; "No earlier or later study matches the protocol").
    - It says "per-letter probabilities"; see finding 9.
    - The rest matches the review and the paper: 33.10%, 28 participants, random order, CER 38.94% and WER 46.68%, and the duplicated rows.
    - Fix: "The nearest earlier result, 44.04% for 26 air-written letters (NeuroAiR), is higher. The new paper's 33.10% is below it on a similar task." Then update the "Tables" line after finding 7.

## Checks that passed

- **Numbers.** 33.10/27.23/71.46 and ±11.54, 2000 ms cue, −1 s to 3 s epoch from pen-down, 30–70 Hz gamma, prefrontal ROI, ocular-only ICA removal, 1,320 stories, Tables III and IV values (120.32/113.22, 83.10/76.22, 53.54/46.68), the absence of EEGNet in Table II, "not ... verbatim" (§V-F3), and the overt-writing limitation (§VIII, §IX) all match v2. The headline values match v1.
- **Comparators.** Metzger 6.13% median CER, Willett 0.89% CER / 3.4% WER, and Yang & Ouyang's peak near 20% all match their sources.
- **M12 behind** is justified on substance. Five or six earlier decoders score sentences decoded from recordings, and Metzger and Willett were read. The missing element undoes a named claim, the Abstract's "accurate sentence reconstruction across users". The section meets rule 10.
- **Dates.** NeuroAiR (2023-08) and Crell (bioRxiv 2024-04-29) are prior. Yang 2509.03111 is [later]. The ±6-month window is stated correctly.
- **DOIs** (Crossref): TBME, TIM 73:1-13, J Neural Eng 18(4) 046070, Front Neurosci 12:62, Neurorehabil Neural Repair 28(4):387-394, Nat Commun 13:6510, J Neural Eng 17(6) 066015, Nature 593:249-254, Comput Biol Med 182:109132 and bioRxiv 2023.11.05.562313 all match their titles. Feng et al. includes X. Jiang and C.-T. Lin, so the same-group label is correct.
- **Format.** The text is English. There is no pipeline vocabulary before the Appendix or in the JSON fields I scanned. The body without the table is about 6,000 characters. `short` has no slot codes. The state-of-the-art cells are "–".

Count: 15 findings (2 major, 13 minor).
