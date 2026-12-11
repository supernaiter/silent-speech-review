Evaluator: a language model separate from the writer

# Evaluation: brain-inspired-cascaded-eeg-speech-decoding-with-conformal-calibration-and-adaptive-exit-simulation

Target: Chen, Research Square preprint v1 (posted 2026-09-25), doi:10.21203/rs.3.rs-11134147/v1; wiki pid doi-10.21203-rs.3.rs-11134147-v1 (PDF identical to the duplicate folder doi-10.21203-rs.3.rs-11134147v1; sha256 db7ccb64...; 11 pages, all read, incl. Tables 1-5).

Scope: in scope. The paper trains and tests decoders on real listening EEG (OpenNeuro ds004279): ridge/MLP envelope regression, listen-versus-rest square-wave regression, and stage-6 temporal TRF/CCA/word-onset ERP. Listening-EEG decoding is within docs/discovery_scope.md. But, on the author's own analysis, no real-EEG result shows speech-envelope tracking at the individual level (Sec. 3.3, Sec. 4.2 "segment-level ERD rather than speech tracking", Table 4). Most of the positive "mechanism" evidence comes from simulation (Sec. 3.1) and from square-wave labels that encode task state, not speech. The review should say this plainly (finding 2).

Gate check run by the evaluator: check_review.py 0 FAIL, 2 WARN (no state of the art for the M08 audit; 9 papers read besides the target). Body 6,902 characters.

## Findings

1. **Major. The standing rests on a false premise.**
   - Text at fault (Verdict, sentence 1, and verdict.json `standing.basis`): "No earlier decoder reports on these recordings" / "No earlier or later decoder reports on these recordings".
   - Evidence: earlier decoders do use ds004279.
     - Rastogi et al., Interspeech 2025 (wiki: isca-rastogi25-imagsent / isca-rastogi25_interspeech) uses the "Large Spanish Speech EEG Dataset" (56 participants, 30 sentences) and reports "48.92% accuracy" for sentence generation from EEG.
     - The dataset owners' own decoder is Valle, Mendez-Orellana, Herff & Rodriguez-Fernandez, "Identification of perceived sentences using deep neural networks in EEG", J. Neural Eng. 2024, doi:10.1088/1741-2552/ad88a3. Rastogi's ref. [29] cites it; it is not in the wiki.
     - Both are prior to the target. Neither reports envelope correlation or coverage, so "no shared measure" may still be the right label, but the stated reason is wrong.
   - Fix: replace the clause with "Earlier decoders on these recordings identify or generate sentences (Valle 2024; Rastogi 2025), a different task and metric, so the envelope result has no shared measure". Cite both, read at least Valle 2024's task and metric, and update `standing.basis`.

2. **Major. The headline r is shown as an envelope reconstruction, although the paper's own analysis says it is not one. An internal inconsistency is also missed.**
   - Text at fault (Verdict): "the best real-data envelope reconstruction is |r| = 0.194 in one of three listeners ... while a subject-independent decoder on other data reaches mean r = 0.167 [2], a contrast, not a ranking".
   - Evidence:
     - Sec. 3.3: the lag scan "is completely flat, diagnosing the correlation as a segment-level ERD effect rather than millisecond-scale speech tracking".
     - Sec. 4.2: "absolute decoding strength is limited (|r| ≤ 0.21, segment-level ERD rather than speech tracking)".
     - Sec. 3.7.1 / F10a: the same subject's raw-pipeline temporal TRF r = −0.2212 "zero[s] out after 2 Hz high-pass (+0.013/0.034)—the 'signal' is segment-level slow-drift artifact". The stage-3 pipeline (Sec. 2.4: channel selection and downsampling only, no ICA or high-pass) is the kind the author later calls crude. So the paper itself gives two incompatible explanations for sub-009's ~0.2 magnitude: ERD in Sec. 3.3, drift artifact in Sec. 3.7.1. The review reports neither the conflict nor the artifact diagnosis.
     - Setting 0.194 beside 0.167 invites a level-with-the-field reading that the paper itself rules out.
     - The comparator is also mismatched. ADT's 0.167 is a zero-shot cross-dataset number: "DTU dataset, which was completely invisible to the models during training". The target fits per-subject models, and the subject-specific yardstick in the papers already read is VLAAI after fine-tuning: "from 0.18 to 0.25 median Pearson correlation" (pmc-9842721-vlaai, Abstract).
   - Fix:
     - Open with: "No real-EEG result in the paper tracks the speech envelope at the individual level. The author attributes the largest value (|r| = 0.194, sub-009, negative) to segment-level ERD (Sec. 3.3), and the same subject's raw-pipeline value of a similar size vanishes after a 2 Hz high-pass (Sec. 3.7.1, F10a). Time-locked tracking appears only as a group effect with individual r < 0.03 (Table 4)."
     - Drop the 0.167 contrast or replace it with the per-subject VLAAI value, labelled as another dataset.
     - Add the ERD-versus-drift inconsistency under "Where the claims outrun the evidence".
     - Rephrase `short` and `en.key_result` the same way.

3. **Major. The M06 `behind` argument is counterexampled by the review's own population. The 0.5-2 Hz condition does not separate the target from the field.**
   - Text at fault (Verdict and M06 section): "a 2-50 Hz band-pass drop the 0.5-2 Hz range that earlier envelope decoders keep [3], [4], [2]"; "Three earlier decoders keep the band it loses"; "Verdict: behind, against the best comparable work [2]".
   - Evidence: several of the 27 earlier linear decoders listed in the M06 audit use a lower edge of 1-2 Hz.
     - 2-8 Hz: pmc-4961688-ceegrid ("filtered between 2 and 8 Hz"), pmc-6657402-selatt ("bandpass filter from 2 to 8 Hz"), pmc-7828508-onlineaad ("2–8 Hz frequency band"), pmc-8032942-hanoisereduction ("between 2 and 8 Hz"), doi-10.3389-fnhum.2020.557534 ("2–8").
     - 2-32 Hz: pmc-9305413-alpha ("[2,32] Hz").
     - 2 Hz high-pass: doi-10.3389-fnins.2021.760611 ("high-pass filtered ... at a cutoff frequency of 2 Hz").
     - 1-8 / 1-9 Hz: avsp-tan19b-corttrack4yo, pmc-10158587-envf0.
     - A 2 Hz lower edge is therefore a common design in the O'Sullivan 2015 line, not a deficit against "earlier envelope decoders". Three decoders that keep 0.5 Hz show a variant, not a condition the field meets and the target lacks.
   - The author also states a reason that the review does not credit: "2 Hz high-pass is the cure for drift artifact" (Sec. 3.7.2). The 2-50 Hz chain follows the dataset's official pipeline (Sec. 2.5, F10c).
   - The band-power half of the argument misreads F2. F2 says δ/θ were never sampled and that "zero-padding repair changes gain −0.080 → +0.042". That is a defect the author repaired, not a standing concession ("The paper concedes that delta and theta were not sampled"). Sec. 2.4 describes the zero-padded five-band features as the repaired version.
   - Fix: drop the 0.5-2 Hz argument. If `behind` is kept, rebase it on a condition the target really lacks: time-domain (phase-preserving) EEG input in the main stages, which is the design of the linear backward decoders counted at the target's time (see finding 4). Back it with the author's own evidence that band-power features carry no time-locked structure (flat lag scan, Sec. 3.3; F12; Sec. 3.7.4). Name the best such prior read. Otherwise set M06 to standard, and keep "the cascade loses to its own linear baseline (Sec. 3.6)" as a separate finding.

4. **Major. The M06 usual-approach count is taken at the wrong date.**
   - Text at fault: "used by 27 of 33 envelope decoders first public before March 2022 (Appendix)"; Appendix "Design labels per study for the 33 decoders first public before 2022-03".
   - Evidence: the audit key `at_target_time_<slug>` reuses the VLAAI review's window, whose `prior_time_tally_decoding-of-the-speech-envelope-...` says "prior = first public before 2022-03". The target's own window is "prior before 2026-03". Four years of decoders are left out, including VLAAI (2022-09 preprint) and ADT (2024), which the review then uses as its yardsticks. The rules require the usual approach to be judged at the target's time.
   - Fix: recount the design labels for decoders first public before 2026-03. Give the denominator and the number unclassified, and use that count in the M06 "Usual approach" line and the Appendix.

5. **Major. The M08 `standard` verdict rests on a prior read only at its abstract and contradicts the review's own novelty count.**
   - Text at fault: "conformal confidence for speech decoding dates to 2020 with EMG [5]"; "Verdict: standard; new among neural decoders, not shown to work where it is needed"; Appendix "one of them read at the abstract [5]".
   - Evidence:
     - The audit records Zhang 2020 as `read: "abstract"`. The rules say not to rest a verdict on a paper that has not been read.
     - The review's own tally gives conformal calibration 0 of 4 and online recalibration 0 of 4 among prior neural decoders, and says "adaptive conformal inference appears in no other decoder" across the collection.
     - Under SKILL step 4 rule (a), the online adaptive conformal recalibration (Eq. 3) is `ahead` by design, even counting EMG precedents. Zhang 2020 is static inductive conformal prediction for classification, not online recalibration of a regression error bound.
     - "Not shown to work where it is needed" is a limitation of use. The skill says `ahead` by design is not withheld for such reasons; they are stated as separate findings.
   - Fix: read Zhang 2020 in full, or replace it with a read conformal precedent. Then either:
     - (a) set M08 to `ahead` (design: online adaptive conformal recalibration of the exit bound, none of 4 prior neural decoders and none in the collection), with the label-feedback requirement and the over-coverage as findings in the same section; or
     - (b) keep `standard` and state explicitly the clause used ("difference not supported well enough to call") and why, without the contradictory "new among neural decoders".

6. **Minor. The Eq. 3 claim is correct but needs one qualification.**
   - Text: "Its update needs |y_t − ŷ_t| at every step (Eq. 3), which a production decoder never observes"; Verdict "needs the true envelope at every step (Eq. 3)".
   - Evidence: Eq. 3, κ_{t+1} = κ_t + γ(α − 1{|y_t − ŷ_t| > κ_t ê_t}), does need y_t at every step. This is inherent to Gibbs–Candès ACI, which the paper cites as [4]. In the paper's own listening task the stimulus envelope is known at use time, so the limitation bites the speech-prosthesis framing (Sec. 1), not auditory-tracking uses such as objective audiometry.
   - Fix: add "true for any decoder of produced or imagined speech, the framing of Sec. 1; in listening tasks the envelope is available".

7. **Minor. Inference marked as arithmetic.**
   - Text: "a bound covering 99% instead of 85% exits less often at a fixed tolerance<!--calc-->".
   - Evidence: no arithmetic is involved. It is an inference from the exit rule κ·ê ≤ ε (Sec. 2.2): a larger κ lowers the share of frames that pass. Rules: inferences worded as inferences; `<!--calc-->` only for the review's own arithmetic.
   - Fix: "Because exit requires κ·ê ≤ ε (Sec. 2.2), the larger κ behind 99% coverage implies fewer exits at the same ε" (no calc marker).

8. **Minor. The static-coverage numbers in the Verdict are from before the paper's own repair step.**
   - Text: "a real-data record of 7-29% static coverage, 99.1% and 99.7% after recalibration".
   - Evidence: 7-29% is stage 3 (Sec. 3.3). After the three-segment/block repair, static coverage is bimodal, 0.1-99.8% (Sec. 3.4): Table 3 gives 13.8%, 98.3% and 0.1%. So sub-002's 99.7% follows 98.3% static. The M08 section states this, but the Verdict does not.
   - Fix: "static coverage 7-29% before and 0.1-98.3% after block repair (Sec. 3.3, Table 3); recalibration reaches 99.1% and 99.7% ...".

9. **Minor. The M06 state-of-the-art line reports only the negative stage-6 test.**
   - Text: "the stage-6 temporal TRF is null at group level (t = −0.810, p = 0.444, 0 of 9 subjects)".
   - Evidence: Table 4 also gives temporal CCA t = 5.240, p = 0.0004 (group, 0/11 individuals with r < 0.03) and word-onset ERP p = 0.028 (3/9). The review cites r < 0.03 but not the group significance.
   - Fix: add "temporal CCA is significant only at group level (t = 5.24, p = 0.0004, n = 11) with every individual r below 0.03".

10. **Minor. The M08 population boundary is inconsistent and the wording is field-wide.**
    - Text: "all 4 earlier neural decoders that gate output on confidence"; Appendix "perception decoders count when they gate their output on confidence, as here".
    - Evidence:
      - The topic table's stored inclusion rule excludes "motor, perception and neurofeedback tasks".
      - Candidates were screened under that rule. For example, pmc-8846581-aphasiabci (2022, auditory-ERP word selection with "dynamic stopping") was excluded with reason "... motor or perception task".
      - The widened boundary printed in the Appendix was not applied to the screen.
      - Kim 2025 [9] was classified from its abstract only (nosrc).
      - Mainsah 2015 (dynamic stopping, P300 speller), cited in several wiki texts, is not accounted for.
    - Fix: rescreen the excluded perception/attention records under the stated boundary and report the denominator with the number unclassified. Write "4 earlier decoders in the screened population" rather than "all 4 earlier neural decoders".

11. **Minor. Process-like wording in the Appendix.**
    - Text: "two EMG silent-speech classifiers known through citation, one of them read at the abstract [5]".
    - Evidence: this belongs to the same family as the banned "read as snippets" and "described through"; it reports reading depth.
    - Fix: "two EMG silent-speech classifiers (Zhang 2020 [5]; a 2021 Bi-LSTM conformal predictor)". After finding 5 is resolved, the reading-depth note is no longer needed.

12. **Minor. A quote is altered.**
    - Text: "\"Validated both in simulation and real-EEG scenarios\"".
    - Evidence: the Abstract, Conclusions, reads "The proposed cascaded framework with conformal calibration and adaptive exit is validated both in simulation and real-EEG scenarios, with ACI effectively repairing coverage under distribution shifts."
    - Fix: quote the full sentence, or write "is validated both in simulation and real-EEG scenarios" (Abstract).

Verified without findings:
- All other numbers checked against the paper: 85.0% four-scenario coverage incl. the PhysioNet MI control (Table 2), 0.0427/0.0282/0.0245 (Sec. 3.2), κ 0.83-4.98 (Sec. 3.4), 99.1/99.7/0.1% (Table 3), −0.177 vs −0.207 (Sec. 3.6), exit rates 19.9-96.4% (F4), 38% simulated energy (Sec. 3.1), 50/10/40 split with 5 s buffers, 16 channels at 128 Hz, 14 channels in stage 6, n = 9-11 of 56.
- Prior/concurrent labels: Kim 2025 arXiv v1 2025-11-11 and Li 2026 arXiv v1 2026-01-28 are both prior to 2026-09-25.
- Citations and DOIs: all match their titles, venues and years on Crossref/arXiv (Zhang 2020 JNE 17(6) 066019; ADT Trends Hear 28; Vanthornhout JARO 19(2) 181-191; VLAAI Sci Rep 13:812; Oken NNR 28(4) 387-394, online 2013-12; Chandravadia PLOS ONE 20(2) e0303390; Kim BCI 2026 doi:10.1109/BCI69045.2026.11435059).
- Format: English only, no pipeline words before the Appendix, `short` has no slot codes, state-of-the-art cells are "–", no M12 section.

Count: 12 findings (5 major, 7 minor).
