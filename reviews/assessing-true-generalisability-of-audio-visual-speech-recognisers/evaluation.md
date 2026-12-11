Evaluator: a language model separate from the writer

# Evaluation: Assessing True Generalisability of Audio-Visual Speech Recognisers (arxiv-2606-07259-genvsr)

Sources checked: target source text (arXiv v2, 24 Sep 2026; manifest says v1, text header says v2), WildVSR (arxiv-2311.14063), cocktail-party study (arxiv-2506.02178), Makino et al. 2019 (arxiv-1911.04890), Serdyuk et al. 2022 (arxiv-2201.10439 / isca-serdyuk22_interspeech), AVSRBench (arxiv-2609.10366-avsrbench), the M12 audit and its 464 decisions, Crossref for four DOIs/titles. Numbers in Tables 1-7 of the target, the WildVSR Table 1/Table 2/Eq. 4 values and all `<!--calc-->` arithmetic were rechecked and are correct unless listed below.

## Findings

1. **major - prior population misses zero-shot LRS3 tests of large YouTube-trained recognisers; the usual-approach count and one design count are wrong.**
   Text at fault: "before June 2026, 4 of the 6 earlier out-of-domain tests of trained lip-reading or audio-visual recognisers (Appendix) report visual-only WER on WildVSR" and Appendix "audio-only, visual-only and audio-visual WER on one out-of-domain set 1 [5]"; table cell "Visual-only WER on WildVSR (4)"; slots.json M12 `n: 6, matched: 4`.
   Evidence: Makino et al. 2019, "Recurrent Neural Network Transducer for Audio-Visual Speech Recognition" (arxiv-1911.04890, in the collection but absent from the 464 decisions), trains on 31k h of YouTube only and scores LRS3-TED zero-shot in all three modes, Sec. 4.5 / Table 7: "using our models trained only on the YouTube 31khr data set" - V 33.6, A 4.8, A+V 4.5. Serdyuk et al. 2022 (arxiv-2201.10439; isca-serdyuk22_interspeech) trains on YouTube and reports video-only "17.0% on LRS3-TED" (31.4% on YTDEV18) before fine-tuning; it is in the decisions but excluded as "no test outside the training corpus or domain", which is wrong for the video-only result. Both fit the review's own inclusion rule and are prior. With them the population is at least 8, the "AO, VO and AV on one out-of-domain set" count is at least 2, and "4 of 6 on WildVSR" is not a fair statement of the usual approach before 2025-12 (zero-shot LRS3 scoring of web-trained models is at least as common).
   Fix: add both (and re-check Shillingford et al. LSVSR, excluded on the same reason; its later version reports 55.1% VO on LRS3-TED per Makino Table 7) to the decisions; recount the design labels with the new denominator; rewrite the Usual approach line, table cell and slots.json (`n`, `matched`) accordingly. The `ahead` verdict survives (neither matches a test set to a benchmark distribution or redraws it), but name Makino 2019 as a deciding prior.

2. **major - Makino 2019 already did the overlap check the review says is missing; the review should cite it as the established control.**
   Text at fault: "Auto-AVSR's top rank, stability and visual gain are confounded with AVSpeech training data that shares video IDs with the test pool; no overlap check is reported." and the next-step bullet "an overlap audit of MultiVSR validation videos against AVSpeech".
   Evidence: Makino 2019 Sec. 3: "We checked the video IDs to confirm that the videos used in the YTDEV18 and LRS3-TED evaluation sets are not included in the training data." The format asks for "confounds and missing controls established by other papers"; this point is currently argued without a precedent.
   Fix: add "a video-ID check that prior web-scale work ran (Makino et al. 2019 [n])" to the Auto-AVSR confound sentence and to the next-step bullet.

3. **major - misattributed concession and a segmentation claim that contradicts §2.1.**
   Text at fault (Verdict, also in verdict.json `position`, the row `expert_take_long`, and linkedin.txt): "matching seven attributes leaves source, reference labeller and segmentation different, as §9.3 concedes and the Conclusion ignores."
   Evidence: §9.3 concedes "speaker accents ..., speaking style ... and visual noise like occlusion" and "non-transparent lexicon"; it does not concede source, labeller or segmentation. §2.1 says segmentation follows LRS3: "Following the LRS3 curation process, we divided the videos into individual sentence utterances based on transcript punctuation marks". Only the punctuation source (WhisperX output rather than TED captions) differs.
   Fix: "matching seven attributes leaves the video source and the reference labeller (WhisperX, which also sets the punctuation the clips are cut at) different; §9.3 concedes unobserved confounders (accent, speaking style, occlusion, lexicon), yet the Conclusion still calls the drop adaptive overfitting." Apply the same change to linkedin.txt ("and the segmentation" -> "and the punctuation the clips are cut at").

4. **minor - "same checkpoint" is wrong.**
   Text at fault: "WildVSR's visual-only gap for the same checkpoint was 19.5 points but 2.0 times".
   Evidence: WildVSR scores Auto-AVSR's visual-only model (3,448 h, 19.1 -> 38.6); the target's 0.95 -> 14.0 is the audio-visual model. They are different checkpoints of one recipe. Comparing a VO gap with an AV gap is also a cross-protocol comparison.
   Fix: "WildVSR's gap for Auto-AVSR's visual-only model was 19.5 points but 2.0 times".

5. **minor - draw "spread" is a standard deviation.**
   Text at fault: "The five draws spread by 0.3 to 1.0 points (Table 1)".
   Evidence: Table 1 caption: "mean and standard deviation over 5 runs". The Llama-AVSR / Whisper-Flamingo gap (2.1) is about two SDs of Whisper-Flamingo (1.0), so "below every rank gap" is true but thinner than it reads.
   Fix: "The five draws have standard deviations of 0.3 to 1.0 points (Table 1), below every rank gap the paper interprets (the narrowest, 2.1 points, is about two of Whisper-Flamingo's)<!--calc-->".

6. **minor - Llama-AVSR token cap is the authors' own caveat.**
   Text at fault: "Llama-AVSR's 32-token cap (§5.1) confounds its column."
   Evidence: §5.1: "this token limit artificially truncates the output ... caused by a hard architectural bottleneck rather than the data itself." Rules require crediting the authors' caveats.
   Fix: "Llama-AVSR's column is confounded by its 32-token cap, as the authors note (§5.1)."

7. **minor - same-group priors not labelled.**
   Text at fault: reference [4] "Prior; audio-visual test under a speaking-style mismatch (M12)."
   Evidence: [4] is Ma, Petridis, Pantic (two target co-authors). USR (arxiv-2411.02256, counted among the 4 WildVSR studies) and Auto-AVSR are from the same Imperial group; AVSRBench (Jain and Harte, arXiv 2609.10366) is from the target's senior author.
   Fix: label [4] "same group"; state in the Appendix how many of the 6 (or recounted) priors are same-group.

8. **minor - [concurrent] same-group benchmark omitted.**
   Text at fault: M12 section and Appendix name no concurrent multi-condition AV benchmark other than LRS-VoxMM.
   Evidence: AVSRBench (Jain and Harte, arXiv 2609.10366, Sept 2026, within ±6 months) is in the collection, already reviewed, used the same topic table, and cites MV2LRS3 ("Lin et al. [33] use MultiVSR [34] subsets ... even in LRS3-matching environments").
   Fix: add it as [concurrent] in the M12 section or Appendix; it also supports "no other system has been reported on the set" only if it reports no MV2LRS3 result, which should be stated in the Appendix.

9. **minor - "no other system has been reported on the set since (Appendix)" has no Appendix support.**
   Text at fault: Verdict first sentence and verdict.json `standing.today`.
   Evidence: the Appendix records no later-citation search for MV2LRS3.
   Fix: add one Appendix line: whole-collection keyword matches for "MV2LRS3/MultiVSR2LRS3" (main text), with the count and the result (only the target and its versions report results).

10. **minor - M11 verdict and state-of-the-art cell.**
    Text at fault: M11 row "WhisperX transcripts, 1-h check | Human-annotated test transcripts | [[6]] [concurrent]: human-annotated transcripts | standard".
    Evidence: the paper departs from the stated usual approach, so `standard` reads as a contradiction; the closest prior, WildVSR, used Whisper pseudo-transcripts that were "further verified manually" for every clip (Sec. 3.2), a stronger prior design than a 1-h check. A state-of-the-art cell must hold a result on the same task and condition; "human-annotated transcripts" is a design, not a result.
    Fix: set the cell to "–"; change the usual approach to "Pseudo-transcripts verified clip by clip, or human transcripts" citing [2]; keep `standard` only with a one-line reason ("difference not supported well enough to call") or move the point to "Where the claims outrun the evidence".

11. **minor - venues wrong for three references.**
    Text at fault: [2] "*arXiv preprint*, 2023", [3] "*arXiv preprint*, 2024", [4] "*arXiv preprint*, 2019".
    Evidence (Crossref): [2] WACV 2024, doi:10.1109/WACV57701.2024.00650; [3] ICASSP 2025, doi:10.1109/ICASSP49660.2025.10888423; [4] Interspeech 2019, doi:10.21437/Interspeech.2019-2726. [1] and [5] DOIs match their titles; [6] authors match.
    Fix: update venues, years and DOIs in references, refs.json and the .bib (keep arXiv ids).

12. **minor - "the authors flag domain familiarity" should also be credited in linkedin.txt.**
    Text at fault (linkedin.txt): "Auto-AVSR's top rank may reflect its AVSpeech training data, which shares video IDs with the test pool. No overlap check is reported."
    Evidence: §4.1: "the model's higher ranking might benefit from domain familiarity rather than true generalisability." Presented under "Where we disagree", it reads as the review's discovery.
    Fix: "The authors note Auto-AVSR's rank may reflect AVSpeech familiarity, yet still call it the most stable model without an overlap check."

13. **minor - process notes in JSON.**
    Text at fault: extra.json / <slug>.json `verification_status.reading`: "Target read in full (arXiv v2 text, Tables 1-7); v1 table values compared and identical. Comparators read at the passages holding the cited values: ..."; `fixed_version`: "v1 2026-06-05 has the same table values".
    Evidence: lessons ban process notes in JSON fields.
    Fix: drop `reading`; keep `fixed_version` as "arXiv:2606.07259 v2 (Interspeech 2026 camera-ready)". Also align source manifest version (v1) with the text read (v2) in the work-folder metadata.

14. **minor - novelty scope vs the target's own lineage.**
    Text at fault: "Matching measured attributes, with audio, is the step that design lacked."
    Evidence: the target cites ImageNet replication [11] as its model; ImageNetV2's "MatchedFrequency" variant matched a measured per-image statistic to the original validation set. The `ahead` holds within speech and lip-reading recognisers, which is the declared population, but the body should say the matching idea is borrowed.
    Fix: append "; the matching idea comes from image classification, which the authors cite (§1, [11])."

Other checks passed: English only; no banned or pipeline words before the Appendix; body 6,895 characters from Verdict to Appendix; `short` has no slot codes; no M12 seeds section; all quoted target sentences found verbatim; prior/concurrent labels correct (cocktail-party 2025-06 prior, LRS-VoxMM 2026-04 concurrent); WildVSR numbers (4.8 h, 0.9 h, 6,040, 1,997, 19.1, 38.6, slope 1.31, "distribution gap remains the main explanation") match the source; Whisper-Flamingo 0.85 vs 0.86 and the 3-of-5 audio-only count match Table 6.

Count: 14 findings (3 major, 11 minor).
