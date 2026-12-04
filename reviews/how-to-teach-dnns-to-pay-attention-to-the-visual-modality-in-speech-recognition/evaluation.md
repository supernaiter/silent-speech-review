# Evaluator: a language model separate from the writer

Target: Sterpu, Saam, Harte, "How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition", IEEE/ACM TASLP 28 (2020) 1052-1064, doi 10.1109/TASLP.2020.2980436, arXiv 2004.08250 (wiki pid arxiv-2004.08250).
Date of evaluation: 2026-12-04. Sources checked: target text.txt; arxiv-2005.09297, arxiv-1810.00108, arxiv-1809.02108, arxiv-1811.05250, arxiv-1701.04224, arxiv-2406.10082, arxiv-2602.19316, arxiv-1708.01565, w2076462394-ngiamavsr, arxiv-1805.11685, arxiv-1805.11688 (passages only); Crossref records of all eleven DOIs; the released code copy at commit b124bee; the population files behind the counts; the three audits.

Totals: 2 high, 9 medium, 10 low (21 findings).

## Findings

### 1. High: M12 and M06 state-of-the-art lines give a 2022 result to Whisper-Flamingo, and 2.9% is not the best value in that table
- Location: M12 "State of the art" ("Whisper-Flamingo (2024) gives 2.9% WER under 0 dB babble with no spread reported [10]"); 13-components table rows M06 and M12 ("[10] (2024): 2.9% LRS3 WER, 0 dB babble"); slots.json `sota` for M06 and M12; the M06 and M12 audit `state_of_the_art_<slug>` entries.
- Evidence: Whisper-Flamingo Table 3 (arxiv-2406.10082, text lines 293-301): the row is "VIT 3D [17] NoiseX - 90k 1.6 6.1 1.6 2.9", and [17] is "D. Serdyuk, O. Braga, and O. Siohan, Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Muti-Person Video, in Interspeech, 2022." Whisper-Flamingo's own noisy AVSR results are 5.6-7.2% (rows "Whisper-Flamingo, Fine-tuned w/ noise"). In the same table, "LP Conformer [28] NoiseX - 100k - - 0.9 1.9" gives a lower audio-visual WER under the same 0 dB babble. The caption also states: "Noisy WER from methods using different noise datasets are not directly comparable." The M06 section words it correctly ("tabulates a 90k-hour model"). The M12 section and both table cells do not, and the year 2024 belongs to the tabulating paper, not the result.
- Fix: Cite the primary source. Serdyuk et al. 2022 is in the wiki and has a published review (transformer-based-video-front-ends-for-audio-visual-speech-recognition-for-single-and-multi-person-video). If it stays cited through [10], write "as tabulated by Whisper-Flamingo" with year 2022 for the result in the M12 line and both table cells. For an absolute-WER state of the art, give LP Conformer at 1.9% (or explain why the A/AV pair is needed). For M12, see finding 9.

### 2. High: verbatim code lines and the authors' local file paths are in claims.md, which is published
- Location: claims.md rows 18, 23 and 24 (also compact.md lines 117, 122 and 123, and draft-before-evaluation/claims.md). These come from the notes.json quotes of t45, t46 and t52.
- Evidence: Published reviews carry `process/claims.md` (for example reviews/naturall2s-.../process/claims.md), and snapshot_draft.py copies claims.md. The rows quote a multi-line block from avsr/avsr.py:307-314 (`if epoch % 5 == 0: save_path = self._train_model.model.saver.save(...)`) and two full tfrecord paths that contain the authors' local user directory (`/run/media/john_tukey/...`). The rules say: "Never place downloaded code or full text in published outputs." The review text itself is clean, because it names only file names.
- Fix: Replace the t45, t46 and t52 quotes with a one-line description plus a line reference. Examples: "experiment_lrs2.py:9-12 defines only train and test record paths"; "avsr/avsr.py:307-314 saves a checkpoint every 5 epochs and calls evaluate() on the test records"; "test_success.txt has 1,100 lines". Then regenerate claims.md and compact.md, and replace the snapshot copy.

### 3. Medium: first-public date is 2020-03 (IEEE early access), not 2020-04, so the window and every prior and [concurrent] count shift
- Location: Appendix first bullet ("Dated by first public month against 2020-04 ... prior before 2019-10, [concurrent] 2019-10 to 2020-10"); extra.json `first_public` and `window`; plan.json `first_public_note` ("Crossref gives the year only"); every audit `dated_pattern_counts_<slug>`; build_refs `--target-date 2020-04`.
- Evidence: Crossref for 10.1109/TASLP.2020.2980436 has `created` 2020-03-13T20:28:42Z, with the Xplore article number 9035650 registered then. The arXiv v1 page header (17 Apr 2020) reads "This is the author's version of an article that has been published in this journal", so the early-access version came first. The plan's note that Crossref gives only the year is wrong. The correct window is prior before 2019-09, [concurrent] 2019-09 to 2020-09, [later] after 2020-09.
  - AVSR subset: isca-liu19j-bayesianav (Interspeech 2019, dated 2019-09) moves from prior to [concurrent], so prior becomes 85.
  - Interspeech 2020 papers (Crossref issued 2020-10-25: isca-liu20d_interspeech, isca-liu20r-lipgraph, isca-wand20-fusionarch) move to [later] unless an earlier preprint exists. The [concurrent] count becomes about 7.
  - Lip-reading population: six 2019-09 studies move out of prior (arxiv-1909.07147, isca-kandala19-vivectors, isca-koumparoulis19-mobilipnet, isca-liu19j-bayesianav, isca-qu19-lipsound, isca-saitoh19_avsp), so prior becomes 189.
  - isca-liu19j-bayesianav is in the prior M06 lists for concatenation, gating, alignment and cross-modal attention, so those become 55, 37, 21 and 3.
  - The group's own Interspeech 2020 paper stays [concurrent] (arXiv 2005.09297).
  - Verdicts do not change.
- Fix: Set first_public to 2020-03 and record the early-access evidence. Re-date with the 2020-03 window. Rerun the dated counts and replace every count in the text, the table, slots.json, extra.json and the appended audit entries. Rerun build_refs with `--target-date 2020-03`. Also remove the process note "work-aux tools/pop.py" from plan.json `population`.

### 4. Medium: same-group priors are incomplete
- Location: Appendix first bullet ("Same-group priors: AV Align [4] (named by citation)").
- Evidence: Two earlier designs by the same group are in the wiki, and the target cites both: arxiv-1805.11685 (Sterpu, Saam, Harte, "Can DNNs Learn to Lipread Full Sentences?", ICIP 2018; target ref [40]) and arxiv-1805.11688 (Sterpu, Harte, "Towards Lipreading Sentences with Active Appearance Models", AVSP 2017; target ref [37]). The rules say: "Search for the authors' own earlier papers and count distinct earlier designs as same-group priors." Neither paper uses an action-unit or auxiliary visual target. A grep of 1805.11685 finds "multi-task" only in its reference list.
- Fix: List all three as same-group priors (2 in the wiki, 1 named by citation). Say in one clause that none has an auxiliary visual target. Add them to refs only if they are cited in the text.

### 5. Medium: M02 precedents for training targets on the visual representation are missed or filed under another slot; the novelty is the target type, not the idea of an auxiliary visual loss
- Location: M02 "Usual approach" ("85 of 86 prior AVSR decoders train on the transcript loss alone ...; the exception, am-LSTM ..."); M02 verdict sentence; Appendix M02 bullet (only action units are searched in the 195-study lip-reading population).
- Evidence:
  - (a) The target's own §II-b says Tao and Busso [31] optimise the visual representations "to minimise the reconstruction error of the acoustic features from the visual features". That is a training-only regression target on the visual stream in a prior AVSR system. The review cites [11] only for M06.
  - (b) §II-d describes Ngiam et al. [16] learning shared representations "which allow cross-modal reconstructions". That paper is w2076462394-ngiamavsr, a prior in the lip-reading population and an auxiliary/multi-task pattern hit ("This model can be viewed as an instance of multitask learning").
  - (c) Wand and Schmidhuber 2017, "Improving Speaker-Independent Lipreading with Domain-Adversarial Training" (arxiv-1708.01565 = isca-wand17_interspeech), adds an adversarial speaker loss on the visual stream. It is among the 12 prior lip-reading auxiliary hits, which the review never classifies.
  - (d) am-LSTM gives the same motivation as the target: its auxiliary connection "accelerates the convergence and prevents overfitting" (arxiv-1701.04224 Sec. 3).
  - None of these regresses facial action units or landmarks. A broad scan of the 195 lip-reading priors (landmark, lip contour, mouth or lip shape or viseme within reach of loss, regression or target; auxiliary, multi-task, adversarial, distillation, teacher) finds no such target. The action-unit absence and the "ahead" verdict therefore hold. The usual-approach sentence, however, presents am-LSTM as the only exception and leaves out the reconstruction and adversarial precedents.
- Fix: In M02 "Usual approach", name Tao and Busso [11] (named by citation, target §II-b) and Ngiam et al. (in the wiki) as earlier visual-stream reconstruction targets, and Wand and Schmidhuber 2017 as an adversarial visual-stream loss in lip-reading. Say that what is new is the facial action-unit target, not a visual-stream auxiliary loss for convergence. Classify the 12 lip-reading prior auxiliary hits in the Appendix (at least 2 match only in reference lists: isca-kandala19-vivectors and arxiv-1906.12170, both citing Thanda and Venkatesan).

### 6. Medium: the 85-of-86 usual-approach count contradicts its own paragraph and has the wrong tier label
- Location: M02 "Usual approach" first sentence; table row M02 "(pattern match 85)"; slots.json M02 `matched: 85`, `matched_tier: pattern match`.
- Evidence: 85 = 86 minus the one study read as having a visual-stream auxiliary loss. It counts the studies with no auxiliary hit, not studies that match a pattern. It also includes Petridis et al. [3] and Afouras et al. [7]. The next sentence of the same paragraph, and the audit (`visual_word_level_pretraining`: arxiv-1810.00108, arxiv-1809.02108), say these two add word-level visual pre-training. That is a training-only supervision of the visual front end, so they do not "train on the transcript loss alone". The table rules require a design count with a stated base and tier.
- Fix: Define the usual design as "no auxiliary target on the visual stream". Either count 85 under that design with a tier like "complement of pattern match (lower bound on absence)", or count "transcript loss only, no visual pre-training" as 83 of 86 (82 of 85 after finding 3). Label the tier accordingly in the text, the table and slots.json.

### 7. Medium: the Verdict's repetition evidence is mis-cited and overstated
- Location: Verdict sentence 2 ("the gain repeats over five runs and three architectures [2]"); slots.json M02 note; verdict.short ("gains repeat").
- Evidence:
  - The five runs come from the target §IV-D ("We repeat each experiment 5 times and report the mean error of the best system"), not from [2]. The Interspeech 2020 paper reports one set of values with no repetition, seeds or intervals (no "repeat", "seed", "five" or "confidence" in arxiv-2005.09297 outside the architecture description).
  - The number of AV Cat runs is not stated in §IV-H.
  - On TCD-TIMIT SD, AV Align + AU "achieves a similar performance to AV Align" (§IV-D.1).
  - The LRS2 clean intervals overlap (§IV-D.3).
  - The review's own M12 point (the test set is scored every 5 epochs, and the "best system" rule is unstated) weakens these runs as evidence for M02, but the M02 verdict does not mention it.
- Assessment of "ahead": the rule is still met in its letter. Action units are new (0 of the prior AVSR studies, 0 of the 195 lip-reading studies, none earlier in the whole wiki). The control is the same model without the loss at equal conditions. The effect repeats over five initialisations on LRS2 and transfers to a second architecture (AV Cat, LRS2 and TCD-TIMIT SD), with a third in the [concurrent] same-group Transformer. "Ahead" is defensible only if the text states the repetition accurately.
- Fix: Rewrite as: "the gain over the same model without the loss holds across five initialisations on LRS2 (§IV-D.3), carries over to AV Cat (§IV-H) and to the group's [concurrent] Transformer [2], is clearest in noise, and is absent for AV Align on TCD-TIMIT SD (§IV-D.1)." Add one clause that the test-set scoring in the released code (M12) bears on these runs. Move [2] to the Transformer clause.

### 8. Medium: "On TCD-TIMIT the loss adds no gain" is too broad
- Location: M02 section, last paragraph ("On TCD-TIMIT the loss adds no gain (§IV-D.1, §IV-D.2)").
- Evidence: §IV-H: "Additionally, we train AV Cat and AV Cat + AU on the SD partition of TCD-TIMIT ... The same trend can be seen as in the case of LRS2" (Fig. 12), so for AV Cat the loss helps on TCD-TIMIT SD. On the speaker-independent split the authors report: "We can see that the variance in performance is reduced by introducing the AU loss" (§IV-D.2). That is the authors' own claim, and the review does not credit it.
- Fix: Write "For AV Align on TCD-TIMIT the loss gives no mean gain (SD, §IV-D.1; SI, §IV-D.2, where the authors report lower variance); for AV Cat on TCD-TIMIT SD it does (§IV-H, Fig. 12)."

### 9. Medium: the M12 state of the art picks a result with no spread when a later result with seed spread is already in the review
- Location: M12 "State of the art"; table row M12 (cell: "no spread reported").
- Evidence: M12 is the evaluation-protocol slot (repetitions, noise types). The M12 audit read_fulltext holds arxiv-2602.19316 Table 13: "Mean and standard deviation over three random seeds are reported for the ...". That is the same paper as [8], cited in M02. Citing a result "with no spread reported" as the state of the art for run variability says nothing about the best protocol today. The rules also require the state of the art to name the result's step and conditions.
- Fix: Use [8] (2026) for M12: three seeds with mean and standard deviation (Table 13), stating its test condition. Keep the 0 dB babble value only as a noise-robustness reference, attributed per finding 1.

### 10. Medium: authors' own caveats and justifications are presented as the reviewer's findings or left out
- Location: Verdict sentence 4 ("its failure on in-the-wild data was already published [5]"); M06 paragraph ("The diagnosed failure was public"); M12 "Usual approach" ("trains at the test SNRs of one noise type (§IV-C)"); M06 ("AV Cat drops WLAS pre-training and alternating training").
- Evidence:
  - The authors state the problem themselves: "The AV Align architecture suffers from the same aforementioned convergence problem of the visual front-end, as hinted in Sterpu et al. [20]" (§I). §IV-H says AV Cat "performs just slightly worse than the audio system, as in [20]".
  - Zhou et al. [5] write "This phenomenon also happens in task LRS2 of [26]", where [26] is the authors' own ICMI 2018 paper. Zhou's own corpus is about 150 h of Mandarin broadcast news with added white Gaussian noise (arxiv-1811.05250 lines 322-323), not in-the-wild video.
  - For one noise type, the authors justify the choice: "as this noise type was found the most challenging in [20], and the noise source did not influence the conclusions" (§IV-C). The notes quote t58 cuts this off before the justification.
  - The AV Cat omissions (pre-training on 224,528 sentences, curriculum learning, alternating training) are the authors' own disclosure (§IV-H).
- Fix:
  - Verdict: "its earlier LRS2 result, which the authors concede (§I), already showed no gain (14.1% against 14.3% CER, 30.5% against 29.9% WER, as tabulated in [3]); Zhou et al. reproduce the failure on Mandarin broadcast speech in white noise [5]."
  - M12: credit the authors' justification before criticising it.
  - M06: write "as the authors state, AV Cat omits ...".
  - Extend the t58 quote to the full sentence.

### 11. Medium: the M02 absence claim has no recall sample
- Location: M02 audit (`fulltext_pattern: null`, `recall_sample: []`); Appendix M02.
- Evidence: The rules require that absence or novelty claims rest on "the full-text step in its usual form (fulltext_pattern, recall sample)". The design-regex scan over the population replaces the pattern step, but no recall sample of non-hits was read. Known-item recall (5 of 5) checks only the seeds. My own wider scans of the 195 lip-reading priors and of the whole wiki found no missed action-unit or landmark target. A sentence-level pairing of "action unit" with loss, regression or auxiliary finds 10 texts rather than 7, adding arxiv-2007.14223 ([concurrent], citing the target), arxiv-2302.04024 and pmc-12033406-virtualav ([later]). None is prior, so the verdict stands.
- Fix: Run `--fulltext-pattern` for the action-unit and landmark designs with a recall sample and record it in the audit. State the whole-wiki pairing count with its method, or drop "7" and keep "none prior".

### 12. Low: the M06 state-of-the-art gap compares different SNRs, corpora, noise types and metrics
- Location: M06 "State of the art" ("52% relative (inference) ...; the paper's best is 31% in Cafeteria noise on LRS2 (§IV-D.3)").
- Evidence: 52% is at 0 dB babble on LRS3 in WER. The target's 31% is its largest relative gain, which by the authors' Interspeech table is at -5 dB (49.08 to 33.98, 30.8%). At 0 dB the same table gives (36.27-26.57)/36.27 = 26.7% (inference). Whisper-Flamingo itself warns that noisy WERs from different noise sets are not comparable.
- Fix: Compare at 0 dB (26.7%, inference, from [2] Table 2), and say in the same sentence that corpus, noise type and metric differ, so the figures show scale, not rank.

### 13. Low: the §II contradiction drops the authors' qualifier
- Location: "Where the claims outrun the evidence", bullet 1.
- Evidence: §II-b reads "this can be thought of as the first attempt at modeling the alignment in neural-based AVSR systems, although this alignment is the indirect result of aligning the output with each input modality." The §I claim is about "the inherent alignment between the auditory and visual modalities". So the WLAS part is not a contradiction. The Tao and Busso part is one: §II-b describes an LSTM that extracts "a visual context vector at every frame".
- Fix: Keep only Tao and Busso as the contradiction, or quote the "indirect" qualifier.

### 14. Low: the time-reversal criticism misstates what the authors infer
- Location: "Where the claims outrun the evidence", bullet 2 ("so the control cannot show that alignment carries the gain").
- Evidence: The authors conclude only that representations "are aligned only by their content, and not because the system implicitly learned to exploit the monotonicity of speech to guess where to look" (§IV-F). They do not claim the control shows that alignment carries the gain. The valid point is that the control cannot fail: attention over the whole memory with no positional term (§III-A), applied to reversed encoder outputs, gives the same context vectors, so identical error follows by construction (inference).
- Fix: "Because attention over the full visual memory ignores order (§III-A), identical error after reversing the encoder outputs follows by construction and cannot separate content-based from position-based alignment (inference)."

### 15. Low: "hand-made targets" contradicts the review's own description
- Location: M02 "State of the art" ("not hand-made targets").
- Evidence: The Verdict says the units are "estimated by OpenFace" and come "from an external face model". Notes t19 and t20 record OpenFace estimates. Nothing is annotated manually.
- Fix: "not targets from an external face model".

### 16. Low: en.json limitations asserts "best of five runs"
- Location: en.json and row.json `en.limitations` ("best of five runs with unstated selection").
- Evidence: The paper says "report the mean error of the best system" (§IV-D), which is ambiguous between the mean over runs and one selected run. The review body correctly says it "leaves the choice among runs open".
- Fix: "five runs, with 'mean error of the best system' undefined".

### 17. Low: a [concurrent] work is recorded with role "prior" in the published tables
- Location: M02 audit read_fulltext (arxiv-2005.09297, role "prior", timing "concurrent", two entries); M12 audit entry by this review (same); M02 `tally.read_prior` lists arxiv-2005.09297.
- Evidence: The rules say [concurrent] work does not count as prior. These audits are published as topic tables.
- Fix: Use role "concurrent" (or "other" with timing) for these entries and recompute the tally.

### 18. Low: duplicate versions are counted in the 195-study lip-reading population
- Location: Appendix (lip-reading and AVSR population, "0 of 195 prior"); shared population counts.
- Evidence: arxiv-1708.01565 and isca-wand17_interspeech are the same paper (Wand and Schmidhuber 2017), and both are in prior. arxiv-1710.01169 (ICASSP paper) and arxiv-1710.01288 (PhD thesis), both "Decoding visemes", report the same work. Two of the four "date unresolved" studies can be dated: the LipNet record doi-10.54105-ijdm.a1632.04010524 duplicates LipNet (2016), and doi-10.1109-access.2020.3040906 is an IEEE Access 2020 article whose DOI suffix puts it in late 2020, so [later].
- Fix: Merge the versions, resolve those dates and restate the counts. The action-unit absence is unaffected.

### 19. Low: a target reference on M06 gating is not named
- Location: M06 section and Appendix.
- Evidence: The target's §II-c cites Tao and Busso, "Gating neural network for large vocabulary audiovisual speech recognition", IEEE/ACM TASLP 26(7), 2018 (target ref [33]): "[33] demonstrate the benefit of introducing a gating unit to scale audio-visual features before concatenation". This is a prior gating design for the paper's own gated variant M4 (§IV-G). It is not in the wiki and not named. The rules ask for priors in the target's reference list to be named when they are missing from the ledger.
- Fix: Add one clause in M06 naming it (named by citation, through §II-c), with DOI 10.1109/TASLP.2018.2815268 (Crossref: vol. 26, no. 7, pp. 1290-1302).

### 20. Low: the code description should say which configuration the example script runs
- Location: M12 paragraph ("the released script scores the test set every 5 epochs and has no validation records (experiment_lrs2.py; avsr/avsr.py)"); Verdict last sentence.
- Evidence: experiment_lrs2.py calls run_experiment with `architecture='unimodal'` and logfile 'lrs2_audio', which is the audio-only configuration. The training loop (avsr/avsr.py:307-314) does save a checkpoint every 5 epochs and evaluate it on the test records, and the script defines no validation records. That is a fact about the code. It is not shown that the paper's figures came from this script.
- Fix: "the released LRS2 example (audio-only configuration) defines only train and test records, and its training loop scores the test set every 5 epochs". Keep the λ point (§III-B "found empirically on our evaluation data") as the paper's own statement.

### 21. Low: small bibliographic and condition gaps
- Location: References [5] and [7]; M06 paragraph; Verdict sentence 3.
- Evidence and fix:
  - Afouras et al. [7]: Crossref gives TPAMI 44(12):8717-8727, issued 2022 (early access 2018). Add volume and pages and keep 2018 as the first-public year.
  - Zhou et al. [5]: ICASSP 2019 pages 6565-6569 are missing.
  - M06: give the noise type for Zhou (white Gaussian).
  - Verdict: in the 15.57% against 3.6% comparison, add that the audio-only baselines differ by about the same factor (16.38% [2] against 4.4% [3], from the same table rows), so most of the absolute gap comes from the audio system and training data, not the fusion. Also note the different LRS2 test sizes (1,222 stated in the target, 1,243 in [3] Table 1).

## Checks passed
- Quotes in the review body match the target text: "a fraction of the training data" (§V), "both data and model invariant" (§IV-H), "identical" (§IV-F), "do not fall back to audio-only performance" (§IV-I), "attempt at modeling the alignment" (§II). Exception: "The mean error of the best system" has a capital T where the source has "the". All notes.json quotes from wiki sources match after whitespace normalisation, except t40 ("although" is hyphenated across a line in the source; t40 is not used in the review).
- DOIs: all ten Crossref DOIs resolve to the right titles and authors. 10.48550/arXiv.1701.04224 is a DataCite DOI and resolves to Tian and Ji. Pages for [1], [2], [3], [4] and [10] match.
- Petridis et al. 2018: Table 2 gives "A [30] 14.3 29.9", "A + V [30] 14.1 30.5", "A + V (Early Fusion) 3.6 7.0", audio-only "A 4.4 8.3"; Table 1 gives validation 1,082 and test 1,243; babble is added at 0, 5 and 10 dB in training, and the eight other test noise types are listed (Sec. 6); LRW pre-training is in Sec. 5.1. All as described.
- Afouras et al. 2018: MV-LRS word pre-training (Sec. 5.1) and 0 dB babble with pn = 0.25 (Sec. 5.3), as described.
- am-LSTM: video and audio auxiliary losses on the same classification target; AVLetters2 and AVDigits. As described.
- Zhou et al.: AV Align 19.21% against LAS 18.65% at 0 dB, WLAS 12.34%, "relative 33.8%", about 150 h. As described.
- Interspeech 2020 Table 2: 16.38/15.57 clean and 49.08/33.98 at -5 dB; Transformer 13.65/13.06/12.08. The arithmetic of 4.9% and 30.8% is correct, and Table 2 attributes these values to ref [4] = the target.
- Code: 1,100 lines in test_success.txt and 37,824 in train_success.txt; beam_width=10 default; files dated 16 Apr 2020. The publishable review files (review .md, slots.json, verdict.json, row/json, extra.json) name only file names.
- ICMI 2018 AV Align ([4]) and Tao and Busso ICME 2018 ([11]) are labelled "named by citation" in the text and in the reference notes.
- No banned wording, process notes, model names or Japanese, Chinese or Korean characters in the review, JSON files (verification_status included), plan.json, bib, refs, or this review's audit entries. "free model" does not appear anywhere.
- Body 6,898 characters (gate count). check_review.py: 0 FAIL, 1 WARN (read budget, caused by reused tables).
