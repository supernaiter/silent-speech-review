Evaluator: a language model separate from the writer

Scope: review .md, verdict.json, slots.json, <slug>.json, the M06/M08 audits, claims.md, notes.json, plan.json, linkedin.txt. Sources checked: target text (wiki isca-makishima25b-unifiedav, Interspeech 2025 version, pp. 1838-1842), follow-up (isca-makishima26b_interspeech, ISCA PDF), Rose & Siohan 2022 (isca-rose22_interspeech), Wu et al. 2021 (isca-wu21e-cocktail), NPU-ASLP MISP 2022 system (arxiv-2303.06341), HumanOmni-Speaker, Nguyen 2025/2026, MISP 2025. DOIs checked against the DOI registry; arXiv ids against the arXiv API. No arXiv preprint of the target found, so first public 2025-08 is right and the prior/concurrent/later windows are right.

## Findings

1. **major — "first of its kind" standing and the M08 count ignore Rose & Siohan 2022's per-face "when".**
   Text at fault: Verdict "No earlier system had been scored on which face spoke when and what (Appendix)"; M08 "0 of 8 output utterance timestamps"; Appendix "utterance timestamps 0 of 8 (timestamp terms absent from all 8 main texts)"; audit fulltext_step "diariz in 3 of 8, all related-work mentions"; verdict.json `at_publication: "first of its kind"`; linkedin "none of the 8 earlier ... emitted utterance timing with face attribution".
   Evidence: Rose & Siohan 2022 [9], Sec. 2.3, read the VCAM attention weights as per-mouth-track activity in overlapped utterances and scored it: "A mAP score of 95.8% was obtained on this set where 27.7% of the frames correspond to overlapping speech", alongside per-face WER. Its conclusion: "The VCAM model was also shown to have the potentional of performing end-to-end speaker diarization for overlapping speech along with multi-talker speech-to-text." So an earlier single model was already scored on which face is active when (frame level, mAP) and which face said what (per-face WER) in overlapped speech. The "0 of 8" count comes from timestamp keywords and misses this synonym ("active speech is detected for a given visual frame"). The "diariz ... related-work mentions" label is wrong for Rose 2022, where diarization appears in the conclusion as a claim about its own model.
   Fix: change the count to "frame-level per-face activity 1 of 8 [9]; utterance start/end output 0 of 8; one face-tagged sequence 0 of 8". Change the standing to "first to emit utterance start and end tokens with face tags in one sequence and to score them (VTER/VWER); Rose & Siohan 2022 had already scored per-face activity in overlapped speech (95.8% mAP) with per-face transcripts from one model, on other data and metrics". Keep M08 `ahead` only on the narrower design point: utterance-level timing tokens, one serialized pass and a variable talker count, against [9]'s one pass per mouth track and frame-level activity read from attention maps. Update short/standing/linkedin to match.

2. **major — earlier audio-visual "who spoke when and what" cascades on real recordings are missing; MISP 2025 is presented as if this route only appeared alongside the target.**
   Text at fault: M08 State of the art: "On real recordings the same output comes from a diarization-then-recognition cascade [12] [concurrent]"; the population ("8 prior") and the Verdict's "No earlier system".
   Evidence: the MISP 2022 Challenge Track 2 (Audio-Visual Diarization and Recognition, Wang et al., 2023) asked for "who spoken what when" from far-field audio and video, with audio-visual speaker diarization then recognition, ranked by cpCER. Participant systems are in the collection: NPU-ASLP, arXiv 2303.06341 (ICASSP 2023, cpCER 28.13% Dev / 31.21% Eval, inference "segmented by a speaker diarization (SD) model ... based on the released baseline system"). These systems are prior (early 2023) and fit the review's own inclusion rule (two or more transcribed talkers, transcripts tied to talkers, audio-visual). The M08 audit note even mentions "its earlier MISP cascade" but leaves it out of the population, and the 117 candidates do not include 2303.06341 (its title has no multi-talker term). The target's own introduction also says conventional methods "have to combine speech separation, active speaker detection, and audio-visual speech recognition". So cascaded AV who/when/what systems existed and were scored before the target. What was new was the single model and face-tag-level scoring (cpCER is permutation-based, not face-tagged).
   Fix: add MISP 2022 AVDR (overview plus at least the NPU-ASLP system) as prior to the population, with the denominators recomputed (e.g. "9 or more prior"). Reword the State of the art line to "cascades of audio-visual diarization and recognition since MISP 2022 (prior), continued in MISP 2025 [concurrent]". State that the target's novelty over them is the single model and face-tagged scoring, not the task itself.

3. **major — the "today" standing reports the follow-up as the state of the art without noting that it is worse on VTER than the target's own method.**
   Text at fault: Verdict "today the same group's follow-up reports 27.9% and 3.6% for its extension and re-runs this method at 28.8% and 3.2%"; M08 State of the art "the 2026 follow-up, 27.9% VWER and 3.6% VTER"; table SOTA cell "27.9% VWER, 3.6% VTER ... [2]".
   Evidence: follow-up Table 1, two utterances, all speakers on screen: Multi-talker AVSASR (the target's method) 25.8 / 28.8 / 3.2 (WER/VWER/VTER); proposed 25.4 / 27.9 / 3.6. On "when" the best result today on that test is the target's own method (3.2%), not the follow-up. With three utterances the follow-up leads on both (37.9/5.4 against 38.3/5.6). Both follow-up figures are on two-utterance mixtures, not "two-talker" mixtures; the follow-up counts utterances.
   Fix: "today: the follow-up lowers two-utterance VWER to 27.9% (from 28.8% for this method re-run) but raises VTER to 3.6% (from 3.2%), so on timing this method is still the best reported result; with three utterances the follow-up leads on both (37.9%/5.4% against 38.3%/5.6%)". Mirror this in the M08 SOTA cell and verdict.json `today`.

4. **minor — the follow-up's test set is described more firmly than the follow-up describes it.**
   Text at fault: verdict.json `today` "on the same resplit"; ref 2 note "re-runs the target on the same resplit".
   Evidence: the follow-up states the split follows [12] and that "the simulated training and evaluation datasets are expanded from those of [12]". It does not restate the 0.5 s start-gap constraint, and its cascade VWER changes (27.5 to 28.9 at identical WER 25.8). So it is the same split procedure, possibly an altered test set.
   Fix: "on the same split procedure, with expanded test sets". The question about the 26.7% to 28.8% drift can stay.

5. **minor — the onset-order point is stated more strongly in places than the follow-up supports, and the evidence cuts both ways.**
   Text at fault: linkedin "so onset order alone identifies the speaker"; Claims bullet 3 "Face assignment is easy in these mixtures" (not credited there).
   Evidence: the follow-up (Sec. 4.4) says only "A possible reason ... the model can simply associate the video with the speech in the order of lip movement onset". The 0.5 s start gap and the copied-frame padding are in target Sec. 4.1, and the target itself defers silent and off-screen faces (Sec. 4.4). The onset-based lip-movement cascade still scores 2.8% VTER and a 1.7-point VWER−WER gap<!--calc--> with two talkers, so onset order does not make assignment trivial in practice.
   Fix: in linkedin say "onset order can largely identify the speaker, as the authors' follow-up suggests". In Claims bullet 3 add "as the follow-up itself suggests [2]" so the point is credited to the authors.

6. **minor — the VWER margin is quoted only at its smallest.**
   Text at fault: Verdict "VWER improves by 0.8 points, one run each".
   Evidence: Table 1. Tag-front with two talkers is 26.7 vs 27.5 (0.8). Tag-end is 26.4 (1.1). Three talkers is 35.6 vs 37.0 (1.4). The Claims section gives both talker counts; the Verdict does not.
   Fix: "by 0.8 to 1.4 points across talker counts and tag orders, one run each".

7. **minor — `<!--calc-->` is used to mark inferences, not arithmetic.**
   Text at fault: "At 5 fps (Sec. 4.1) the faces probably supply onset timing more than phonetic detail<!--calc-->." and "padding with copied frames (Sec. 4.1) makes a frozen face mark silence<!--calc-->."
   Evidence: neither sentence contains own arithmetic. These are inferences, and the first is already worded as one ("probably"). The second states an inference as fact.
   Fix: remove the markers. Reword the second as "so a frozen face probably marks silence".

8. **minor — HumanOmni-Speaker is cited as showing something it argues.**
   Text at fault: "later work shows that benchmarks with visual shortcuts inflate audio-visual speaker scores [13]".
   Evidence: [13] says existing tasks "inadvertently allow models to bypass true cross-modal understanding through 'shortcut learning'" and motivates its benchmark by "eliminating visual shortcuts". It is a motivating argument, not a measured inflation of these mixtures' scores.
   Fix: "later work argues that visual shortcuts let models bypass audio-visual binding [13]".

9. **minor — table cells.**
   Text at fault: M06 SOTA cell "Same encoder in the 2026 follow-up [[2]]"; M07 row "No language model or lexicon | – | – | standard".
   Evidence: a SOTA cell should give a result on the slot's task and condition or "–". It is not a design note. M07 is `standard` with no usual approach given.
   Fix: M06 SOTA "–" (or the follow-up figures with conditions). M07: give the usual approach ("No external LM in end-to-end overlapped AV recognizers") or set the verdict to not applicable.

## Checks that passed
- All numbers from target Table 1 (19.8/18.8, 27.5/25.8, 26.7 vs 27.5, 35.6 vs 37.0, VTER 2.8→1.5, 1.3/1.5, 1.6/2.6), the 0.5 s start gap, 5 fps, 96×96 grayscale, copied-frame padding, and the quotes "outperforms the combined system in terms of both VTER and VWER" and "a naive approach" match the target.
- Follow-up figures 27.9/3.6, 28.8/3.2, 28.9/4.6 and the lip-onset sentence match the ISCA PDF. Interspeech 2026 is [later].
- Rose 2022 quote "each of the decoded transcriptions to the face" matches (hyphenation aside). Wu 2021 fixed-order, no-separation joint encoder is supported ("permutation prejudged by the visual inputs ... fixed label order"). M06 `standard` via Wu 2021 holds, and the 5-of-8 separation/masking count matches the audit labels (Rose 2022 is mask-based).
- Quotes from [13], [15] and [16] match. [12] and [16] are [concurrent] (arXiv May/June 2025), and [13] and [15] are [later].
- All 15 DOIs resolve to the stated titles and pages; 2026-1592 resolves to the ISCA page. The 7 arXiv ids match their titles.
- English only. No banned or process wording before the Appendix or in the JSON (checked). The `short` has no slot codes. There is no M12 section. Body length is within limits when citation links are counted as [n].

Count: 9 findings (3 major, 6 minor).
