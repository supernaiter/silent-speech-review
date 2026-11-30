# Evaluator: a language model separate from the writer

Target: Ma, Martinez, Petridis, Pantic, "Towards Practical Lipreading with Distilled and Efficient Models", ICASSP 2021, pp. 7608-7612, arXiv 2007.06504. Evaluated 2026-11-30 against the wiki source (`papers/arxiv-2007.06504/source/paper.pdf`, arXiv v3 of 2 Jun 2021, sha256 e2be0f6b...; tables read from the `pdftotext -layout` rendering), the comparator sources in the wiki, the audit files in the work folder, and Crossref.

Version check: the wiki PDF is the target article (arXiv v3, five pages, same title, authors and tables as the ICASSP paper). The wiki manifest is wrong on two fields: it says `version: v2` and gives DOI 10.1109/ICASSP39728.2021.9414567, which Crossref resolves to "End-To-End Audio-Visual Speech Recognition with Conformers" (pp. 7613-7617). The writer's DOI 10.1109/ICASSP39728.2021.9415063 is correct (Crossref: this title, these four authors, pp. 7608-7612, 2021-06-06). The review needs no change here. The wiki manifest needs correcting outside this review.

## Claim check

| # | Claim (review location) | Where checked | Result | Note |
|---|---|---|---|---|
| 1 | LRW teacher 85.3, students 87.4/87.8/87.9/87.7, ensemble 88.5 (Verdict, M02) | Target Table 1 | correct | |
| 2 | LRW-1000 cited 41.4, retrained teacher 43.2, students 45.3/44.7, ensemble 46.6 (M02, "outrun" 1) | Target Table 2 | correct | |
| 3 | +2.6 on LRW, 18% fewer errors; +2.1 on LRW-1000 against 43.2 (M02) | Tables 1-2, arithmetic | correct | (14.7-12.1)/14.7 = 17.7% |
| 4 | 3.9 and 5.2 points against 41.4; 1.8 points from retraining (outrun 1) | §4, Table 2 | correct numbers; attribution too specific | See finding 8 |
| 5 | Separable head saves 43% of FLOPs at no cost on LRW (Verdict, M06) | Table 3: 2.23 to 1.26 G, 84.4 / 84.4 without KD | correct for rows without KD | With KD 85.5 to 85.3; see finding 2 |
| 6 | 3% FLOPs at a 1.6-point loss on LRW-1000 (Verdict, M06) | Table 4: TCN(1x) 1.73 G 40.7 to DS-TCN(1x) 1.68 G 39.1; §4 "further drop of 1.6 %" | correct numbers; wrong comparison | A different head from the one on LRW; see finding 2 |
| 7 | Text claims 50% FLOPs cut and 1.9-point drop; Table 3 gives 43% and 2.9 (outrun 5) | §4; Table 3 (81.0 to 78.1 without KD) | correct | A real inconsistency in the target. 3.4 = 84.4 - 81.0 also checks |
| 8 | 8.2x / 3.9x, 17.8x / 12.5x, 22.9x / 18.8x (used implicitly) | Tables 3-4 | correct | 10.31/1.26 = 8.18; 36.4/9.3 = 3.91 |
| 9 | MobiVSR-1 72.2% at 10.75 GFLOPs (M06 SotA) | Target Table 3; MobiVSR arXiv Table 1; MobiVSR Interspeech Table 1 | insufficient attribution | Neither MobiVSR version reports this pair; see finding 4 |
| 10 | Panagos 2025: 88.1% at 2.0 GFLOPs, 14.0 M; "1.6 times the FLOPs" (M06 SotA) | Panagos Tables 1, 2, 4 | numbers correct; ratio wrong | FLOPs conventions differ; see finding 1 |
| 11 | Ma 2022: 90.4 / 91.6 without WB; teacher 92.1, 92.8 single, 93.4 ensemble with WB; +0.6 to 0.7 (M02, M12, Verdict) | [4] Tables 2-3, §4 | correct | All "Scratch" (LRW only) |
| 12 | [4]'s authors attribute the smaller gain to a stronger teacher (M02) | [4] §4 "probably due to the much better teacher model" | correct, hedge dropped | See finding 9 |
| 13 | SyncVSR 93.2% uses audio-model targets pretrained on outside data (M12) | [12] Table 1, §4 | correct; correctly tagged non-comparable | 93.2 is without WB (95.0 with WB) |
| 14 | 0 of 156 prior and 0 of 22 concurrent use self-distillation; 0 of 3,897 whole-wiki hits (M02, Appendix) | audit `dated_pattern_counts_`, `tools/build_audits.py`; my own grep of wiki full texts for "born-again / self-distill" | credible | No pre-2020 hit in the wiki; I know of no earlier born-again or self-distillation lip reader in or outside the wiki |
| 15 | 2 of 156 prior distil, both with an ASR teacher [5], [6] (M02) | audit; [6] §1.1 | incomplete | Li et al. 2019 is missing; see finding 10 |
| 16 | Nearest concurrent design: bidirectional distillation between two video branches [8] (M02) | [8] Abstract; arXiv 2003.05709 (2020-03) | correct, correctly tagged | |
| 17 | MobiVSR: channel shuffle with depthwise-separable 3D conv; MobiLipNet: temporal depthwise conv (M06) | MobiVSR §3.1; MobiLipNet §2.1 | correct but ambiguous | MobiLipNet's temporal extent is in the 3D front end; it models time with a TDNN; see finding 11 |
| 18 | [10] is a concurrent depthwise-separable 1D temporal counterpart (M06) | [10] Fig. 3 "non-upsample convolution layers are all depthwise separable"; arXiv 2005.05592 | correct, correctly tagged | |
| 19 | The MS-TCN lineage costs less than MobiVSR-1, as the authors note (M06) | Target §4 | correct, properly credited | |
| 20 | FLOPs in 3 of 156 prior; device latency 0 (M13) | audit M13 (MobiVSR, MobiLipNet, IEEE Access 2019) | plausible; table cell overstated | See finding 7 |
| 21 | M13 SotA: FLOPs and parameters without device latency, 2019 and 2025 (M13) | Panagos Table 4; Appendix "[later] device timing 16" | not supported as state of the art | See finding 3 |
| 22 | No hardware timing in the target (M13) | Target §1-§5, Tables 3-4 | correct | |
| 23 | Intermediate-teacher claim has no number; teacher of each Table 3-4 student not listed (Verdict, outrun 4) | Target §1, §4, Tables 3-4 | correct | |
| 24 | Stopping and ensemble split not stated; no seeds; no epoch-matched teacher (outrun 2-3) | Target §2-§4 | correct | |
| 25 | All DOIs [1]-[15] | Crossref | correct | Every DOI resolves to the stated title and authors. [7] has no DOI (ICML PMLR), which is acceptable |

## Findings

### Major

**1. (major) M06 state of the art, "2.8 points higher at 1.6 times the FLOPs (inference)".**
Evidence: Panagos et al. count FLOPs on a different scale. Their own ResNet-18 + 4-layer TCN baseline is 31.2 GFLOPs, with 30.8 G in the CNN alone (Table 1, 29 frames at 88x88, §4.2). The target's ResNet-18 + MS-TCN is 10.31 GFLOPs (Target Table 3). Their Table 4 then sets their own 2.0 GFLOPs beside 10.31 and 2.23, values copied from the target. On the target's scale, 2.0 Panagos-GFLOPs is about 0.66 G (inference). That would make the 2025 model cheaper than the target's 1.26 G, not 1.6 times more expensive. The writer noted the convention problem in the JSON `open_items`, but the published sentence states the ratio without qualification.
Fix: drop the FLOPs ratio. Compare on parameters, which share one convention: 88.1% at 14.0 M against 85.3% at 9.3 M. Add one clause saying the FLOPs follow a different counting convention (their ResNet-18 baseline is 31.2 G against 10.31 G in the target). Apply the same fix to the M06 table row ("2.0 GFLOPs").

**2. (major) Verdict, "the separable head saves 43% of FLOPs at no cost on LRW but 3% at a 1.6-point loss on LRW-1000", repeated in M06 as "Its value is uneven".**
Evidence: the two figures compare different heads under different FLOPs inputs. On LRW the comparison is MS-TCN (3x) against DS-MS-TCN (3x), with FLOPs at 88x88 (Table 3). On LRW-1000 it is single-branch TCN (1x) against DS-TCN (1x), with FLOPs at 112x112 (Table 4). The target never runs the 3-branch MS-TCN with ShuffleNet on LRW-1000. A single-branch head is a smaller share of total FLOPs, so the 3% saving is mostly a property of the configuration, not of the dataset. "At no cost" also holds only for the rows without distillation (84.4 / 84.4). With distillation the rows are 85.5 against 85.3. On LRW-1000 with distillation the loss is 1.0 point (41.4 to 40.4), not 1.6.
Fix: name the heads in both clauses, e.g. "on LRW the 3-branch separable head cuts FLOPs by 43% at equal accuracy without distillation (0.2 points lower with it). On LRW-1000 only a single-branch head was tested, saving 3% of FLOPs for 1.6 points (1.0 with distillation)". Do not present the contrast as a dataset effect.

**3. (major) M13 state of the art, "FLOPs and size or parameters without device latency, in 2019 [2], [3] and in [later] 2025 work [9]".**
Evidence: the review's own Appendix counts 16 [later] lip readers with device timing (pattern match), and none of those hits was read. The line therefore names a FLOPs-only paper as the best current practice without checking the papers that would beat it. The pattern count is also unreliable: arxiv-2502.04834 is in the 16-paper list, but its text has no device timing, only the phrase "higher latency" in the introduction.
Fix: read the [later] device-timing hits and cite the best one that times a lip reader on a named device, with the device and value. If none does, say so with the count of hits read: "of 16 pattern hits, n read, none times a lip reader on a named device". Until then, cut "state of the art" to what was read.

### Minor

**4. (minor) M06 state of the art, "MobiVSR-1 gave 72.2% on LRW at 10.75 GFLOPs".**
Evidence: the target's Table 3 row (72.2%, 4.5 M, 10.75 G) mixes two versions of MobiVSR. The arXiv version (1905.03968, Table 1) gives MobiVSR-1 72.2%, 4.5 M, 11.0 GFLOPs. The Interspeech version cited as [2] (doi 10.21437/Interspeech.2019-3273, Table 1) gives 70.1%, 4.4 M, 10.75 GFLOPs.
Fix: attribute the value to the target ("as listed in the target's Table 3"). Alternatively, quote the version cited as [2]: "70.1% at 10.75 GFLOPs (Interspeech; 72.2% at 11.0 in the arXiv version)". This is a small inconsistency in the target that the review can report.

**5. (minor) Verdict "trails like-for-like work by 2.5 points" and M12 state of the art "today (2022) ... 90.4% single and 91.6% ensemble".**
Evidence: a [later] study in the wiki does better on the same video-only test setting, without word boundaries and with LRW as the only data: MTLAM (Yeo et al., arXiv 2305.04542, Table 2). It reports 91.7% with DC-TCN and 90.1% with MS-TCN (the target's own back end), and 54.3% on LRW-1000. It uses LRW's own audio at training only; the test input is video only. The SyncVSR table also lists it at 91.7 (157 video hours). "Like-for-like" holds only if the boundary is "no audio at training either", and that boundary is not stated. M02 and M12 give no current value for LRW-1000, the second dataset.
Fix: state the boundary ("no audio at training or test") and add MTLAM as the [later] best result with training-only in-dataset audio: 91.7% LRW, 54.3% LRW-1000. Tag [4] as [later] in the M12 sentence too, as in M02.

**6. (minor) M12 state of the art.**
Evidence: the M12 step is evaluation practice (single runs). The line reports accuracies, not practice. [12], which the review already cites, reports every value as a mean ± SD over three random seeds (Table 1 caption; §3, "average of three random seeds"). That is the state of the art for this step. [12] is also missing from the M12 "Read:" list in the Appendix.
Fix: add "[later] SyncVSR reports mean ± SD over three seeds (93.2 ± 0.1) [12]" and list [12] as read.

**7. (minor) M13 table cell, "No cost reported, prior n=156 (pattern match 153)", and Usual approach, "no inference cost".**
Evidence: the M13 audit `usual_approach` gives parameter counts in 25 of 156 prior studies (mentions). The review's own inclusion rule counts parameters as a cost. 153 is the number without FLOPs, not the number without any cost figure.
Fix: write "No FLOPs, prior n=156 (pattern match 153); parameter counts in 25 (mentions)".

**8. (minor) "Where the claims outrun the evidence" 1: "1.8 of the 3.9 points come from the new recipe (§3), not distillation", and the M02 repetition claim.**
Evidence: under the same recipe change the LRW teacher reproduces the cited 85.3 exactly (Table 1), so the 1.8-point LRW-1000 gap could be recipe, run-to-run variance or another difference. The target does not say which. The same gap bears on the repetition claim. The second dataset's gain (+2.1 against one teacher run) is about the size of the 1.8 points separating two runs of the same architecture. Only one generation helps on LRW-1000: Student 2 drops to 44.7.
Fix: write "come from retraining the teacher (§3 changes only the optimiser)". In M02, write "the direction repeats on two datasets, single runs; on LRW-1000 the 2.1-point gain is about the size of the 1.8-point gap between two teacher runs" (inference). The "ahead" verdict can stand, since the rule's dataset repetition is met, but the sentence should report its strength honestly.

**9. (minor) M02, "which its authors attribute to a stronger teacher, show the effect shrinks on stronger baselines".**
Evidence: [4] §4 says "probably due to the much better teacher model". The comparison is one pair across different recipes (DC-TCN with word boundaries against MS-TCN without), so "show" is stronger than the evidence.
Fix: "which its authors attribute, probably, to the much stronger teacher (§4), suggesting smaller gains on stronger baselines".

**10. (minor) M02 Usual approach, "the two that distil use a speech-recognizer teacher [5], [6]", and Appendix "Distillation used: 2 of 156 prior".**
Evidence: Li, Wang, Lei, Siniscalchi, Lee, "Improving Audio-visual Speech Recognition Performance with Cross-modal Student-teacher Training", ICASSP 2019, pp. 6560-6564, doi:10.1109/ICASSP.2019.8682868 (Crossref) is a prior distillation design: an audio teacher's soft targets train an audio-visual student. Ref. [6] names it in §1.1 as its closest work, and the review quotes that same sentence in claim-table row 6 ("Wei et al. [31]", which is [6]'s ref. [31], Wei Li et al.). It is not in the wiki. It does not affect the self-distillation count (still 0), but the distillation-in-general count and its "both" wording omit it.
Fix: name it as an out-of-ledger prior found through [6] §1.1 ("plus one audio-visual student outside the ledger, cited by [6]"). Alternatively, state that audio-visual decoders are outside the population.

**11. (minor) M06 body, "temporal depthwise convolution in MobiLipNet [3], and the separable temporal head has a [concurrent] counterpart [10]".**
Evidence: in MobiLipNet the depthwise kernels span adjacent frames inside the 3D visual front end (§2.1). Its temporal model is a TDNN, so the phrase can be read as a prior for a separable temporal back end, which the Usual approach itself counts as 0. The authors call DS-TCN "novel" (Abstract, §1), and the review checks that only against a concurrent lip reader. In acoustic speech recognition, separable 1D temporal convolution predates the target: QuartzNet (Kriman et al., arXiv 1910.10261, ICASSP 2020, pp. 6124-6128, doi:10.1109/ICASSP40776.2020.9053889), and depthwise 1D convolution for on-device ASR (Park et al., NeurIPS 2018, cited in MobiVSR §2).
Fix: write "spatio-temporal depthwise convolution in MobiLipNet's front end". Add one clause naming QuartzNet as the earlier acoustic-ASR use of time-channel separable 1D convolution. The "standard" verdict is unaffected.

**12. (minor) M02, "It comes from image classification [7], as the authors state (§1)".**
Evidence: the authors credit three sources for same-architecture generations: [14] Furlanello 2018 and [15] Yang et al. 2019, "Training deep neural networks in generations" (AAAI) in §1, plus [22] Bagherinezhad et al. 2018, Label Refinery, in §2. They credit the sequential teacher-student scheme to [19] Martinez et al., ICLR 2020 (§1). Rules require crediting the authors' own statements in full.
Fix: "It comes from image classification [7] and Yang et al. 2019, as the authors state (§1, §2); the sequential-teacher scheme follows their [19] (§1)."

**13. (minor) Appendix wording.**
Evidence: "self-distillation 0 of 156 prior, 0 of 22 [concurrent], 18 [later]". The 18 is a regex count that includes mentions: MTLAM (2305.04542) and the multi-head visual-audio memory study (2204.01725) cite the target rather than self-distil. "(published table, appended)" in the M02 and M12 lines describes the writer's ledger workflow, which counts as process narration.
Fix: "18 [later] (pattern match, mentions included)", and delete "(published table, appended)".

**14. (minor) M02 state of the art "at the time (2020), the paper's 87.9% on LRW".**
Evidence: concurrent DC-TCN (Ma et al., arXiv 2009.14233, WACV 2021; listed in [4] Table 3 and [12] Table 1) reaches 88.4% on LRW as a single model without distillation, within three months of the target.
Fix: add "[concurrent] DC-TCN reached 88.4% without distillation" so the "at the time" line does not read as the best result of 2020.

**15. (minor) Reference list, bibliographic completeness.**
Evidence: [3] MobiLipNet has no pages. The target's ref. [11] gives Interspeech 2019, pp. 2763-2767, and Crossref has none. [15] Suzuki et al. has no pages, while Crossref gives 461-465. Everything else matches Crossref: [2] author order (Shrivastava, Saxena, Kumar, Shah, Stent, Mahata, Kaur, Zimmermann, given as "et al."), and the pages of [1], [4]-[6], [8], [10]-[14].
Fix: add pp. 2763-2767 to [3] and pp. 461-465 to [15] in the .md and the .bib.

**16. (minor) Row JSON `verification_status` (towards-practical-lipreading-with-distilled-and-efficient-models.json).**
Evidence: the field holds process narration and a model reference: "The free-model reader was unavailable (limit) at run time, so the reader step was done by the writer model." It also holds open items, one of which (the FLOPs convention) contradicts the published text. The rules forbid process narration and model names in published outputs.
Fix: if this field is published, remove the reader/model sentence. Resolve the FLOPs item in the text (finding 1) rather than leaving it as an open item.

## Required fixes, ordered by impact

1. Replace the cross-convention FLOPs ratio with a parameter comparison and a convention note (finding 1).
2. Rewrite the LRW against LRW-1000 head comparison in the Verdict and M06 with the heads named and the distilled rows given (finding 2).
3. Read the [later] device-timing hits and restate the M13 state of the art, or limit it to what was read (finding 3).
4. State the like-for-like boundary and add MTLAM (91.7% LRW, 54.3% LRW-1000, training-only LRW audio) (finding 5).
5. Soften the recipe attribution and report the strength of the repetition honestly (finding 8). Keep [4]'s "probably" (finding 9).
6. Add Li et al. 2019 to the distillation priors as an out-of-ledger prior via [6] (finding 10). Name QuartzNet as the acoustic-ASR prior of separable 1D temporal convolution and fix the MobiLipNet wording (finding 11).
7. Fix the M12 state of the art to cover evaluation practice, citing the three-seed reporting in [12] (finding 6). Correct the M13 table cell (finding 7).
8. MobiVSR version attribution (finding 4), credit for [15]/[22]/[19] (finding 12), Appendix labels and process wording (finding 13), concurrent DC-TCN (finding 14), pages (finding 15), JSON process note (finding 16).

On the M02 "ahead" verdict: it follows the rules. The Appendix gives the count (0 of 156 prior, 0 of 22 concurrent, plus a whole-wiki check). The deciding priors [5], [6] and [8] were read. The effect repeats in direction on two datasets. I found no earlier self-distillation, born-again or sequential-generation lip reader or visual-speech model inside or outside the wiki. Hearing Lips [5], ASR is All You Need [6] and Li et al. 2019 all distil from an audio teacher. Furlanello 2018 is general machine learning and is credited. "0 of 156" is credible. The repetition wording needs the qualification in finding 8.

## Scores

- Procedure: 7/10. The target numbers, chronology, DOIs and the absence search are all sound. The writer saw the FLOPs-convention problem and did not carry it into the text. The M13 state of the art was asserted without reading the hits.
- Final text: 7/10. Every target number checks against the rendered tables, and the target's internal inconsistencies (50% against 43%, 1.9 against 2.9, 43.2 against 41.4) are reported correctly. Two comparisons are not like-for-like (findings 1-2), and one state-of-the-art line is unsupported (finding 3).

Counts: major 3, minor 13.
