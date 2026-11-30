# Evaluator: a language model separate from the writer

Review: advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset.md (target arXiv 2412.18839v2 / ICASSP 2025). Date: 2026-11-30.
Checked against: the target text and the PDF in layout mode (Tables I-II), the wiki source texts of arxiv-2407.18541, isca-shah25_interspeech, isca-tran08_interspeech, isca-heracleous10_interspeech, doi-10.1088-1742-6596-1237.2.022106, doi-10.7488-ds-2994 (README), isca-toda05_interspeech, isca-nakagiri06_interspeech, the three audit files, the row JSON, and Crossref/DataCite.

## Verified, no change needed

- Table II values (PDF layout, column header Converted/Simulated, rows MFA-TTS all-speaker / per-speaker, Lipvoicer GT, Diff-NAM): 32.39 vs 26.38 (S1 converted WER), 38.94 vs 32.61 (S2), 17.24 vs 12.37 and 21.73 vs 19.64 (simulated), 27.01 (Lipvoicer GT simulated S1), 56.65 / 69.45 (per-speaker converted). Table I: CSTR HuBERT-Hifi 23.77 WER / 14.00 CER; MFA-TTS S1 5.84. All match.
- 56.65 / 69.45 equal the StethoSpeech MultiNAM rows of isca-shah25_interspeech Table 1 (speaker-specific, 5% test set, whisper-medium). Correct.
- 7.96 h, two speakers, off-the-shelf stethoscope, 40 minutes CSTR (§II); AV-HuBERT fine-tuned on all (video, text) pairs (§III-C); ground-truth text at inference (§III-C); no split, seed or recognizer size anywhere in §II-IV. Correct.
- Counts recomputed from the M02 audit population list (21 entries): 12 NAM / 9 whisper; parallel recorded target 16, unpaired 2, no voiced target 2, not stated 1, synthesized 0; evaluation listener 14, spectral 12, ASR 4, none 3. M05: 23 = 21 converters + 2 corpora (CSTR, Zhou 2019); video in 2 (Tran 2008, Zhou 2019). All match the review. Spot-checks: Toda 2005 (ten Japanese listeners, word correct; parallel speech), Nakagiri 2006 (whisper as target), Tran 2008 (audiovisual conversion) agree with their classification.
- Tran 2008 §4: 120 training / 25 test sentences, one Japanese speaker; spectral distortion "decreased by 2.3%", voiced/unvoiced error "decreases by 16.5 %". Zhou 2019 Table 1-2: 11, 111 and 10 speakers. Correct.
- Later-paper conditions: 17.85 / 40.10 (Table 2), whisper-medium, 5% split, 83.52 h, StethoText 4.38 h + 4.18 h + 7 h from ten speakers, S11 27.72% zero-shot (Table 4), "generalization and intelligibility issues". All in the source.
- DOIs (Crossref): 10.1109/ICASSP49660.2025.10890101 (Shah, Karande, Gandhi; pp. 1-5), 10.21437/Interspeech.2024-672 (pp. 2470-2474), 10.1145/3678515 (IMWUT 8(3), issued 2024-08-22), 10.21437/Interspeech.2025-1537 (pp. 5608-5612), 10.21437/Interspeech.2008-422, 10.1088/1742-6596/1237/2/022106, 10.21437/Interspeech.2005-611, 10.21437/Interspeech.2006-583 (Nakagiri, Toda, Kashioka, Shikano), 10.1109/ICASSP40776.2020.9052966, 10.21437/Interspeech.2010-717: all resolve with matching titles and authors. 10.7488/ds/2994 is a DataCite DOI (not Crossref), resolves to Edinburgh DataShare; DataCite issued year 2021, README "Version 0.8, RELEASE May 2012" - the 2012 year is defensible.
- M12 verdict value `not_reported` (rendered "not reported") is a valid verdict under SKILL.md step 4 and is justified: the test split and the Whisper model size are unstated, and AV-HuBERT is fine-tuned on all video-text pairs.
- M02 standard and M05 standard: the verdicts are right (Diff-NAM loses to the pooled NAM-plus-text target on both speakers in Table II; the corpus adds video, which Tran 2008 recorded, and is smaller than the group's StethoText). The reasons need the changes in findings 1-3.
- No Japanese, model names or process wording in the review body, References, Appendix, bib or slots. Gate rerun: 0 FAIL, 1 WARN (11 papers read in full, budget 8), body 6,992 characters.

## Findings

### 1. Same-group papers labelled [concurrent] although the target builds on them
- Severity: major
- Location: Verdict sentence 2; M02 "Usual approach" and third paragraph; References [2], [3]; Appendix M02 ("[Concurrent]: 5, two of them same-group synthesized targets"); row `delta_from_canon`.
- Evidence: arXiv 2407.18541 (2024-07) and StethoSpeech (IMWUT, issued 2024-08-22) both precede the target (2024-12). The target cites them as existing methods it extends: §I "Shah et al. [13] leverage self-supervised methods to simulate ground-truth speech..." and "deriving phoneme-level alignments between NAMs and text and feeding these durations into a TTS module [14]"; §III-A/B reuse them as HuBERT-HiFi and MFA-TTS; the abstract opens "Current Non-Audible Murmur (NAM)-to-speech techniques rely on voice cloning to simulate ground-truth speech". The review rules require the authors' own earlier distinct designs to be counted as same-group priors. The ±6-month window is meant for independent parallel work, not for the target's own baselines. The audits are also inconsistent: the M02 and M12 audits list arxiv-2407.18541 under `read_prior`, while the review calls it [concurrent]. As written, "16 of 21 ... none a synthesized target" and "Here every target is synthesized" present an inherited design as the paper's change.
- Fix: label [2] and [3] "same-group prior (earlier, cited by the target as [13], [14])" and count them in the M02 tally: synthesized target 2 of 23 prior, both same group, or recorded 16 of 23. State that the target's own M02 change is Diff-NAM, the video-derived target, with no prior (video as training target 0 in the audit), and that MFA-TTS and HuBERT-HiFi are inherited. Keep the M02 verdict standard: Diff-NAM is beaten by the inherited pooled MFA-TTS target. Apply the same relabelling to the M05 StethoText line (finding 4) and the M12 CSTR line.

### 2. The M02 state-of-the-art comparison is not like-for-like
- Severity: moderate
- Location: M02 "State of the art"; table row M02 ("17.85% WER S1, 2025").
- Evidence: in isca-shah25_interspeech Table 2 / §4.2, 17.85% (S1) and 40.10% (S2) come from training on all StethoText and MultiNAM pairs plus synthetic data (83.52 h), with targets passed "directly ... to the FastSpeech2 TTS model" (no alignment), whisper-medium, and a 5% split. The target trains on MultiNAM only, with an unstated split and Whisper size. In the same Table 2, StethoSpeech (= MFA-TTS) pooled gives 75.89% / 135.30% on MultiNAM, against 26.38% / 32.61% for pooled MFA-TTS in the target's Table II. The two setups therefore differ greatly, and "better for S1 and worse for S2" is not supported.
- Fix: name the slot-relevant condition (target built by TTS from text without alignment) and the training data (83.52 h across 14 speakers incl. synthetic), and say that the target's numbers are not comparable because its split, recognizer and data differ, citing the 75.89 / 26.38 discrepancy. Drop the better/worse sentence or mark it as not comparable.

### 3. M05 "contradicted" is too broad and misses the authors' framing
- Severity: moderate
- Location: Verdict sentence 5; M05 third paragraph; row `canon_before`, `position_in_field`.
- Evidence: the full §I sentence is "Additionally, current methods and datasets overlook the potential of visual modalities, which could offer a fresh perspective." It closes a paragraph about the unavailability of ground-truth speech, and the target uses video to simulate the training target (§III-C). Tran 2008 uses face markers as a conversion input, so the literal "methods" claim is contradicted for NAM conversion; this part of the review is correct. But (a) no prior uses video to build the target (M02 audit: video_as_training_target 0 of 21), which the review does not credit; (b) the three audiovisual whisper corpora contain no NAM channel, so they do not contradict a claim about NAM datasets; (c) Heracleous 2010 tracked 112 coloured beads on a filmed face (§2.2), which is marker-based facial capture rather than "facial video", and it is a recognizer outside the population.
- Fix: "overstated for conversion methods: Tran 2008 fused face-marker features with NAM-captured whisper (spectral distortion -2.3%, voicing error -16.5%) [5]; NAM recognition fused lip-marker features [11]; audiovisual whisper corpora exist without a NAM channel [6]. No prior converter used video to build the training target (0 of 21, Appendix)." Use "contradicted" only for the method part.

### 4. The StethoText corpus is cited to the [later] paper but labelled [concurrent]
- Severity: minor
- Location: M05 "State of the art"; table row M05.
- Evidence: StethoText comes from StethoSpeech [3] (2024-08); [4] is Interspeech 2025 and is labelled [later] in References. Only the sizes come from [4] §4.
- Fix: "The group's StethoText corpus [3] (2024; sizes from [4] §4) ..." with the label from finding 1.

### 5. The later paper's claim is quoted without its qualifier
- Severity: minor
- Location: Verdict sentence 3.
- Evidence: isca-shah25_interspeech §1: "the StethoSpeech [1] method remains the current best solution for simulating speaker-specific aligned ground-truth speech." The review shortens this to "names StethoSpeech the best simulation".
- Fix: quote it in full, or write "the best simulation of speaker-specific aligned targets".

### 6. Wrong location for Mspec-Net
- Severity: minor
- Location: "Where the claims outrun the evidence", bullet 4.
- Evidence: Mspec-Net appears only as a row of Table II (converted WER 141.23 / 156.19). The §IV-B text never discusses it.
- Fix: replace "(§IV-B)" with "(Table II)".

### 7. CSTR corpus size stated as the corpus size
- Severity: minor
- Location: M05 "Usual approach" ("gives 40 minutes from one speaker (§II)").
- Evidence: the CSTR README lists 421 newspaper sentences, 460 TIMIT sentences and 18 words from one speaker. The target (§II) uses the 421 sentences, about 40 minutes. The row JSON already says "40 minutes used here".
- Fix: "one speaker; 40 minutes (421 sentences) used here (§II)".

### 8. The split attached to the HuBERT-HiFi CSTR rates
- Severity: minor
- Location: M12 third paragraph ("24.73% and 12.43% with a 13% random test split").
- Evidence: arxiv-2407.18541 §5 gives the simulated-target rates (CER 12.43%, WER 24.73%) without naming the set. The random 13% split (§4) is defined for the conversion test.
- Fix: "24.73% and 12.43% in [2], whose test set is a random 13% split", or ask the reader which set those rates use.

### 9. The overreach bullet needs the authors' own disclosure and the strongest contrast
- Severity: minor
- Location: Verdict sentence 4; "Where the claims outrun the evidence", bullet 1.
- Evidence: the authors themselves say that Diff-NAM is "conditioned on simulated NAMs and video" (§I last paragraph, §III-C), so the text reports this honestly and the §V wording overstates it. The sharper contrast is §IV-B: it motivates the video route with patients "unable to murmur or whisper", yet Table II lists Diff-NAM's modality as "Lip, NAM, text".
- Fix: add "(disclosed in §I and §III-C)" and cite the §IV-B motivation together with the Table II modality column.

### 10. Process note in the row JSON
- Severity: minor
- Location: `<slug>.row.json` / `<slug>.json` field `review_confidence`.
- Evidence: "Based on the full text of arXiv v2 (the accepted ICASSP 2025 version), Fig. 1 and Tables I-II; ..." describes what was read.
- Fix: keep only the paper-side finding ("The paper does not state the test split or recognizer size"). Move the version and read scope to `component_review` / `verification_status`.

### 11. Reading budget
- Severity: minor (hand-off item, not in the text)
- Location: gate output.
- Evidence: check_review.py gives WARN "11 papers read in full besides the target (budget 8)".
- Fix: answer it in one line in the hand-off, or trim `read_fulltext` to the papers the review cites.
