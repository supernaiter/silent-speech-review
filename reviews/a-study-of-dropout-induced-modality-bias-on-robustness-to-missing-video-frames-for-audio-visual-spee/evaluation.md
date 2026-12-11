Evaluator: a language model separate from the writer

# Evaluation: A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for AVSR (arxiv-2403.04245)

Sources checked: target text (papers/arxiv-2403.04245/source/text.txt, Secs. 6, 7.1-7.4, 9, Appendix 10-14, Tables 1-5); Dai et al. ICME 2023 (arxiv-2308.08488, Table 3 and Sec. III-3); MLCA-AVSR (arxiv-2401.03424, Table 4); M2S-AVSR (arxiv-2606.05763, Table IV); Hourglass-AVSR (arxiv-2312.08850, Table 3); Multichannel AV-wav2vec2 (arxiv-2401.03468); AV2vec (arxiv-2212.02782); AV-data2vec (arxiv-2302.06419); Chang et al. (arxiv-2312.10088); the other MISP-related wiki texts (MISP 2025 challenge, Interspeech 2025 MISP-Meeting system); Crossref for all 16 DOIs; a web search for later MISP2021 results.

## What holds

- Standing at publication: the comparison against the best earlier system is correct. 24.58% (Dai et al. ICME 2023, ROVER of A0/AV7/AV12/AV15, MISPoriginal, 500 h, no extra data) is the lowest earlier MISP2021 far-field CER I can find; the challenge winners NIO 25.07% and XIAOMI 27.17% used LRW-1000 and 3,000-3,300 h, MC-AVSR 25.1% (dev21, Hourglass Table 3), Hourglass-AVSR 26.1%. The verdict holds whichever evaluation set the target used: on MISPupdate the same group's earlier ROVER was 25.96%, which is also above 21.53%. The label "new best" is right.
- Today figure: M2S-AVSR Table IV gives 21.95% single and 18.82% ROVER (Whisper-initialised, LRS3+VoxCeleb2 English pre-training, "600†" h). It lists the target at 22.13% with a footnote that its ROVER result is 21.53%. No later MISP2021 result without external data below 22.13% turned up in the collection or in the web search, so "remains the best matched result" stands.
- Table 3 figures (22.00, 25.46, 28.15, 21.11, 24.94), Table 1 (21.14, 21.11, 21.53, 23.26), Table 2 arithmetic (0.51 = 0.10 + 0.27 + 0.14), Table 5 (55.65 vs 63.80), GFLOPS 3.89/12.64, Chang et al. 31.08 vs 33.54, and the AV4/AV5 mislabel in Secs. 7.1-7.2 all match the paper.
- CVPR DOI 10.1109/CVPR52733.2024.02591 resolves to this title, CVPR 2024, pp. 27435-27445; the other 15 DOIs also match their titles, venues and pages.
- AV2vec as the "not ahead by design" counterexample is correct: its student gets modality dropout and the EMA teacher "always accepts full clean audio and visual input". AV-data2vec does not qualify (its teacher input is set to audio-only), so 1 of 12 is right.

## Findings

1. **Major. The M03 "ahead on result" verdict is not earned, and the Verdict argues against itself.**
   Text: "is ahead on result: on the same backbone it is lower than three earlier dropout recipes at every test missing rate (Table 3), and the system lead repeats on MISP2022" and "Verdict: ahead on result (rule b), on two corpora".
   Evidence: (a) Table 3 is one corpus (MISP2022 with oracle segmentation and the 17% naturally missing segments removed, Secs. 6-7.1), one run per row, no spread reported. The "two corpora" are the system benchmarks in Table 4, and the review itself says those leads come from the retrained baseline, not from M03. Using them as repetition for M03 contradicts the last Verdict sentence. (b) The review notes that the authors' own plain dropout fine-tuned from AV0 (AV3: 21.53 / 22.47 / 23.65 / 24.55 / 25.90) already beats the best Table 3 prior recipe at rates 0.00, 0.25 and 0.50, and the Table 3 baselines' initialisation is not stated (Sec. 7.3). So much of the margin over the prior recipes may come from the initialisation and training recipe, not from the component. What the component adds over matched plain dropout is 0.42 / 0.87 / 0.45 points in one run each. (c) The Table 3 rows are the authors' reimplementations. Chang et al. report their own recipe beating their audio-only baseline with all video missing, so the prior work is not uniformly beaten under its own conditions. The design is not new (AV2vec). That leaves no result on a matched condition with repetition, which is what rules.txt requires for "ahead".
   Fix: set M03 to `standard`: the design was shown before by AV2vec, and the result margin over prior recipes rests on single runs on one corpus with baselines whose initialisation is not stated. Say that the gain over matched plain dropout is 0.42-0.87 points, one run each. Drop "on two corpora" and the MISP2022 system lead as M03 evidence. Update slots.json, verdict.json `position`, extra.json `verdicts`, the row's expert_take_long and the 13-components table. If you keep `ahead`, you must name a matched-condition repetition, and none exists in the paper.

2. **Major. "So the 3.05-point MISP2021 lead comes from a retrained baseline" is stated as fact, but it is an inference across corpora.**
   Text (Verdict): "Distillation adds nothing on complete input (21.11% against 21.14% without dropout, Table 1), so the 3.05-point MISP2021 lead comes from a retrained baseline ..." The same claim appears in `short`: "a retrained baseline carries the lead; the missing-video distillation adds nothing on full video".
   Evidence: Table 1 is MISP2022 with oracle segmentation and the naturally missing segments excluded (Sec. 6: "segments with naturally missing video frames (17%) are systematically excluded"; Sec. 7.1: "on the MISP2022 dataset"). The MISP2021 benchmark set keeps its naturally missing frames, and on missing frames AV5/AV6 do beat AV0 in Table 1 (e.g. 22.78 vs 25.57 at rate 0.50). The paper reports no MISP2021 CER for AV0, so the share of the 3.05 points owed to the baseline is not observed. The ROVER also includes A0 and AV0, which supports the suspicion but does not prove it.
   Fix: word it as an inference and name the corpus. For example: "On MISP2022 with missing segments removed, distillation leaves complete-input CER unchanged (21.11% against 21.14%, Table 1); since the paper reports no MISP2021 result for its retrained baseline, most of the 3.05-point lead plausibly comes from that baseline (twice the training hours, intermediate CTC, GPU source separation), which the paper never isolates." Soften `short` the same way ("likely carried by a retrained baseline").

3. **Minor. verdict.json `standing.basis` contradicts the body on MISP2022 and claims a run spread that does not exist.**
   Text: "repeats on MISP2022 (28.06% cpCER against 29.58% for the 2022 challenge winner)" and "far beyond run spread".
   Evidence: the body compares against the [concurrent] MLCA-AVSR at 29.13% (ROVER, Eval_sd, MLCA Table 4). The target reports no run spread.
   Fix: use the same comparator as the body: 29.13% [concurrent], or 29.58% as the prior best with external data, and name it as prior. Replace "far beyond run spread" with "large for a single run; no run spread is reported".

4. **Minor. Internal tag in the body.**
   Text: "Verdict: ahead on result (rule b), on two corpora".
   Evidence: "rule b" is a process label from SKILL.md and appears before the Appendix.
   Fix: delete "(rule b)". This sentence changes anyway under Finding 1.

5. **Minor. Wrong concurrent window, which mislabels a reference.**
   Text: audit/extra.json `"concurrent": "2023-09-07 to 2024-09-30"`; reference 19 (Cappellazzo et al., arXiv 2409.12319, first public 18 Sep 2024) is labelled [concurrent].
   Evidence: ±6 months from 2024-03-07 ends 2024-09-07. The window note says "all 2024-09 ids counted as concurrent", so ids from 8-30 Sep 2024 are mis-binned.
   Fix: end the window at 2024-09-07, relabel ref 19 as [later], and re-bin the other Sep 2024 ids in the population counts (concurrent 57 / later 205 may shift; the prior counts do not change).

6. **Minor. The author list does not match the venue cited.**
   Text: header "Dai, Chen, Du, Wang, Chen, Ma, Wang, Lee. IEEE/CVF CVPR, 2024. DOI:10.1109/CVPR52733.2024.02591" and ref 1 "Dai, Y., Chen, H., Du, J., Wang, R., Chen, S., Ma, J., et al. ... CVPR".
   Evidence: Crossref for the CVPR DOI lists seven authors (Dai, Chen, Du, Wang, Chen, Wang, Lee), without Jiefeng Ma. The eight-author list is arXiv v1. The ref note acknowledges this, but the header still pairs the arXiv authors with the CVPR DOI.
   Fix: either give the CVPR author list with the DOI, or keep eight authors and mark them as the arXiv v1 list. In ref 1, drop Ma from the CVPR citation (or move him to the arXiv note).

7. **Minor. A deciding prior was not read.**
   Text: "with AV2vec, Chang et al. and Makino et al. read as the deciding priors"; the Appendix "Read" list omits [9].
   Evidence: one of the three Table 3 recipes ("AV Dropout Utt [19]", whole-modality dropout, p2 = 0.25) is AV-HuBERT (Shi et al. 2022), ref [9]. For an `ahead` claim against that recipe, its source is a deciding prior.
   Fix: read AV-HuBERT's modality-dropout setting (fine-tuning p_m / p_a) and list it as read, or stop claiming the result margin over that recipe.

8. **Minor. Process notes in extra.json.**
   Text: `open_items`: "Figure-only values (Figs. 1-3, 7-9) are not used"; "... are counted from their citation in the target".
   Evidence: these describe the review process, not gaps in the paper (writer_lessons: no process notes in JSON; "named by citation" family wording).
   Fix: remove both items. Keep "The MISP2021 evaluation set version behind 21.53% is not stated in the paper", which is a gap in the paper.

9. **Minor. Prior-best wording omits that the target's evaluation set is unknown.**
   Text (standing.prior_best): "24.58% CER, ROVER of four systems, original evaluation set, 500 h".
   Evidence: the target does not name its MISP2021 evaluation set (the review raises this in its Questions). The same group's ROVER on MISPupdate was 25.96% (ICME 2023, Sec. III-3).
   Fix: add "(25.96% on the updated set; the target does not name its set, and either way 21.53% is lower)". This makes the standing robust as stated.

Count: 9 findings (2 major, 7 minor).
