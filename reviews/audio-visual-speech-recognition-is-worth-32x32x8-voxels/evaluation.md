# Evaluator: a language model separate from the writer

Review: audio-visual-speech-recognition-is-worth-32x32x8-voxels (Serdyuk, Braga, Siohan, ASRU 2021; arXiv 2109.09536v1).
Date: 2026-12-08. Checked against the target text (arXiv v1, sha256 8edc066f…), notes.json, the three local topic audits, the published topic tables in silent-speech-review/components, the published review of the extended Interspeech 2022 version, and the source passages of Chang et al. 2023 (arxiv-2302.10915, Sec. 5.1, Table 2) and Chang et al. 2022 (arxiv-2312.10088, App. F, Table 28).

Summary: 15 findings: 2 major, 5 moderate, 8 minor. No fabricated numbers. Every DOI resolves to the stated title and pages. The reused topic tables are append-only: no published key changed, `tally` included, and every published `read_fulltext` and `added_pattern_counts` item is kept. No Japanese and no tool or model names in the published text. The banned-word scan found nothing in the review body; the only hits are generated wiki links, the CVPR venue name, the `wiki_commit` key and the `matched_tier` value (finding 12). The body is 6,984 characters, so each fix below names a cut of about the same size.

Verified correct: 90k h YouTube with TED videos excluded (§4.2), so the LRS3-TED results are zero-shot. Also verified: 28.2/25.9 and 40.5/38.8 (Table 1); 8% and 4% relative; 5.4 of 7.7 points; 23% and 40% (§4.1); Table 4 (299.3/520.7 GFLOPS, 7.0/37.2 M, ratio 5.3); the two-layer LSTM RNN-T decoder and stacked log-mel audio features (§3.1), so "fully-transformer" is an overstatement; Table 3 3.9/3.6/2.3; extended version 3.3/3.3 (x_t63, x_t64); Makino 31k h and 33.6% with 95% CI; Ma 2.3% audio-only at 438 h and 43.3% at 595 h; Sterpu five runs; Chang 2023 12.8% vs 13.2% (18 vs 8 days), 1.6 M LP and the "not necessary" quote (Sec. 5.1); Chang 2022 1.9 ± 0.36 at 0 dB NoiseX babble (Table 28); the YTDEV18 ViT−VGG range −0.3 to +0.7; the concurrent window 2021-03 to 2022-03; ViViT (2021-03) correctly labelled [concurrent].

---

## 1. Major: the authors' own LRS3-TED variance caveat is not credited, and the Verdict calls the LRS3-TED gain "the clean result"
- **Location:** Verdict, sentence 3; Where the claims outrun the evidence, bullet 3 (3.6% vs 3.9%); M12 section, last paragraph.
- **Evidence:** The authors write twice that LRS3-TED results have high variance. §4 Datasets: "the results on LSR3-TED tend to have high variance". §4.2: "eval set is smaller than YTDEV18, which usually leads to a higher variance in the results" (notes t55, t58). The review rests its "clean result" on the LRS3-TED 28.2→25.9 change, uses the 3.6→3.3 disappearance against the paper, and in M12 faults the paper for dropping intervals, but never reports that the authors themselves flagged this variance. The published review of the extended version credits it ("a set the workshop paper called high-variance"). The rules say to credit the authors' own caveats and not to present them as the reviewer's findings. The stronger support is the agreement across the two test sets: YTDEV18 40.5→38.8 and LRS3-TED 28.2→25.9.
- **Fix:** Verdict: "The video-only gain holds on both test sets (YTDEV18 40.5% to 38.8%; LRS3-TED 28.2% to 25.9%, no LRS3 training, a set the authors call high-variance, §4)". Bullet 3: add "on a set the authors call high-variance (§4.2)". Cut "with data, encoder, decoder and schedule fixed" from the Verdict's first sentence. That clause repeats §1 and is already implied by "changes one component".

## 2. Major: the M12 run-spread count includes a perception study, which contradicts the review's own Appendix and inclusion rule and the published review
- **Location:** M12 "Usual approach" ("5 of 100, 2 of them large-vocabulary systems"); slots.json M12 `n` 100 / `matched` 51; Appendix M12.
- **Evidence:** The Appendix splits the 5 into 4 AVSR systems and 1 perception study (doi-10.31234-osf.io-gcxwp). The inclusion rule says "perception studies are not AVSR systems". The published review of the extended version says "4 of 106" in its text. The 100-study population and the 51 and 36 counts also contain perception studies: doi-10.1037-pag0000094, pmc-4910521-lifespan, doi-10.3758-s13423-014-0774-3 and doi-10.31234-osf.io-gcxwp are all in the prior SNR or babble pid lists of the M12 audit. The rules require populations of decoders only. The "behind" reasoning is also left implicit. Four prior AVSR systems report a spread, which meets the "at least 3" threshold unless the setting is narrowed to large vocabulary, and the text never says that the narrowing is why the verdict is standard.
- **Fix:** Write "4 of 100" and label the population an upper bound that still includes perception studies, or recount 100/51/36 without them. Replace "Standard. The large-vocabulary systems with a spread are…" with "Standard, not behind: of the four AVSR systems with a spread, only two are large-vocabulary, below the three the rule needs: [3] … and [10] …". This change is about the same length.

## 3. Moderate: the Appendix says the prior (2+1)D matches include no mouth front end, which conflicts with the published topic table and the target's own Table 3
- **Location:** Appendix M06 ("(2+1)D 2 (neither a mouth front end)"); extra.json `dated_counts` factorized_2plus1d prior_n 2.
- **Evidence:** The published table (components/M06/articulator-video-spatiotemporal-front-end.json, note by the extended-version review) lists cvf-xu20-aemsr as a prior (2+1)D mouth front end. That paper is Xu et al., CVPR 2020: "we introduce a pseudo-3D residual convolution (P3D)-based visual front-end". The target cites it as [32] and reports it in Table 3 (EG-s2s, 6.8%). It is dated 2020, before 2021-03, yet it is in neither the prior nor the concurrent (2+1)D list of this review's audit. It probably fell into "date unresolved". The published review says "(2+1)D 6 (3 of them mouth or ultrasound front ends)" before 2021-07. The two reviews now disagree on whether factorised mouth front ends existed before the target.
- **Fix:** Appendix: "(2+1)D 3, one a mouth front end (Xu et al. 2020, cited by the target as [32])". Set the audit date of cvf-xu20-aemsr to 2020 and its `prior_n` to 3. No body change is needed, and the Appendix does not count toward the body length.

## 4. Moderate: the source of the video-transformer design is credited only to a concurrent work, while the target cites prior video transformers
- **Location:** M06 section ("The tubelet design comes from video classification … ViViT [2] [concurrent]"); Verdict sentence 2 ("transfer from video classification [2]").
- **Evidence:** §1 of the target: "The ViT architecture was extended to video inputs in [12, 13]". §2 adds [20, 21]. Reference [13] is TimeSformer (arXiv 2102.05095, 2021-02) and [21] is VTN (arXiv 2102.00719, 2021-02). Both are more than six months before 2021-09 and so are prior. ViViT [12] (2021-03-29) and [20] (2021-03-25) are concurrent. The rules say to check the target's own reference list for priors missing from the collection and to name them, labelled. The novelty sentence credits the transfer to a concurrent paper only.
- **Fix:** M06: "…comes from video classification: TimeSformer and VTN (cited by the target as [13], [21], prior, outside the collection) and ViViT [2] [concurrent], which the authors call its model (§1)". To make room, cut "None of the 561 prior studies applies a transformer to pixel patches of mouth video (Appendix)." from the M06 section, since the Verdict already states it with the same count. Alternatively, keep that sentence in M06 and shorten the Verdict's version to "new (Appendix)".

## 5. Moderate: verdict.short says "First" with no Appendix reference
- **Location:** verdict.json `short`; row.json `expert_take_short` and `en.summary`.
- **Evidence:** "First tubelet-transformer lip-reading front end (M06)…". The rules allow "first" only when the Appendix supports it and the same sentence refers to the Appendix. The body itself avoids "first". The Appendix searched priors only, while the concurrent window holds 5 transformer-front-end matches (arxiv-2110.07603, arxiv-2110-15957-vkwsattn, doi-10.21203-rs.3.rs-1386805-v1 and the two Serdyuk papers), and those were not classified. The published review hedges the same point as "earliest such front end (Appendix)".
- **Fix:** "Tubelet-transformer lip-reading front end with no prior match (M06, Appendix), but standard: …". Keep the result under 200 characters.

## 6. Moderate: comparisons leave out the language-model condition on one side
- **Location:** M06 "State of the art" ("With public data only, 16.9% (2023) [7]"); Where the claims outrun the evidence, bullets 2 and 3; Verdict sentence 5.
- **Evidence:** SynthVSR's 16.9% uses an external LM, and the same system gives 18.2% without one. The published lrs3-visual-only-wer table records this in several entries ("SynthVSR LARGE 16.9% with LM, 18.2% without"). Ma et al. decode with a transformer LM (notes p9) for both the 43.3% video-only result behind the "40%" gain and the 2.3% result. The target states no LM (t65), and Chang 2023 uses none (x_l7). The rules require each compared number to name its LM condition.
- **Fix:** "With public data only, 16.9% with an external LM (2023) [7] [later]". In bullet 2, change "mix training data, encoder and front end" to "mix training data, encoder, LM and front end". About +30 characters in total; cut "(inference)" duplicates or drop "as the authors say:" in M06.

## 7. Moderate: "the best LRS3-TED figure of its time" conflicts with the authors' own concurrent 17.0%
- **Location:** Where the claims outrun the evidence, bullet 1 ("The unfine-tuned 25.9% was the best LRS3-TED figure of its time").
- **Evidence:** The extended version (2022-01, inside this review's concurrent window 2021-03 to 2022-03) reports 17.0% (x_t52). The published review calls that 17.0% "the best LRS3 lip-reading figure of its time". "Of its time" includes the concurrent window, so the two published reviews contradict each other. The Appendix supports only "best prior" (33.6, 43.3, 55.1 read).
- **Fix:** "The unfine-tuned 25.9% beat every prior LRS3-TED figure (Appendix), at 90k hours against 31k [3] and 595 [4]." The length is about the same.

## 8. Minor: the M06 state-of-the-art cell and line do not show that Chang 2023 is fine-tuned and uses much more compute
- **Location:** 13-components table, M06 State of the art cell (slots.json M06 `sota`); M06 "State of the art" ("At matched data scale").
- **Evidence:** Chang 2023 Sec. 5.1: "training on YT, and fine-tuning on TED-LRS3 … trained for 300k steps using a global batch size of 16,384". The target trains for 300k iterations at batch 1024 (§4) with no LRS3 training, which is 16 times fewer samples (inference). The cell "12.8% LRS3 VSR WER, linear projection, 100k h" invites a like-for-like reading against 25.9%. The body line states the fine-tuning, but "At matched data scale" overstates how close the conditions are.
- **Fix:** In slots.json `sota`, write "…linear projection, 100k h, LRS3 fine-tuned". In the body, replace "At matched data scale" with "At similar data scale (100k h, 16× the target's batch; inference)". Alternatively drop "At matched data scale," with no replacement, which also saves characters.

## 9. Minor: the conditions of Chang 2022 are incomplete
- **Location:** M12 "State of the art" ("trained on 100k hours"); slots.json M12 `sota`.
- **Evidence:** Chang 2022, App. F: the LRS3 models (Conformer CAT, Cascade Utt) are initialised from the 100k-hour YouTube model and then trained on TED-LRS3 for 35k steps ("we initialize our models from pre-trained weights"). So the 1.9 ± 0.36 result is LRS3-trained, unlike the target's zero-shot LRS3 rows.
- **Fix:** "…trained on 100k hours and then on LRS3 (App. F) [8] [later]". About +25 characters, covered by the cut in finding 8.

## 10. Minor: "concedes" misstates how the authors present Table 4
- **Location:** M06 section ("its caption concedes it fits 'significantly more parameters'").
- **Evidence:** The authors present the extra parameters as a benefit, not a limitation. §4.3: "we can fit a much higher number of trainable parameters into the same memory due to the large feature maps when using convolution". The capacity confound is the reviewer's point, and the fairness rule separates the two.
- **Fix:** Replace "concedes" with "notes". This saves 3 characters.

## 11. Minor: the Verdict's audio-visual sentence picks only the cases that support it
- **Location:** Verdict sentence 4 ("clean YTDEV18 is 14.4% for both, overlap worse with the transformer").
- **Evidence:** In Table 2 the ViT is lower at 0 dB (23.1 vs 23.4), and in Table 3 it is lower on LRS3-TED (3.6 vs 3.9). The review gives the full range only in M12 (−0.3 to +0.7). The published review's Verdict gives that range.
- **Fix:** "Audio-visual differences stay within −0.3 to +0.7 points on YTDEV18 (Table 2; inference), with no spread." This is shorter than the current sentence.

## 12. Minor: the tier label in slots.json is not the fixed one
- **Location:** slots.json M06 and M12 `matched_tier`: "fulltext term search (unique studies)".
- **Evidence:** The fixed tier from the glossary, used in the published review of the extended version, is "pattern match (unique studies, prior)". The current value also contains "fulltext", which is close to the banned "full text". The rendered table already prints "pattern match".
- **Fix:** Set both values to "pattern match (unique studies, prior)".

## 13. Minor: the Appendix does not give the no-match count behind the "usual approach"
- **Location:** M06 "Usual approach"; Appendix M06.
- **Evidence:** 3D convolution covers 78 of 561 prior studies (14%). The Appendix does not say how many of the 561 match none of the four counted designs. The published review gives "501 match no pattern" for its 600. The inclusion rule names frame-wise 2D CNN plus RNN, TCN and ConvLSTM as classes but gives no count for them, so the reader cannot judge whether 3D convolution is really the plurality design.
- **Fix:** Add "N of the 561 match none of the four designs" to the Appendix, taking N from the audit. This is Appendix only.

## 14. Minor: same-group priors from the reference list are not named
- **Location:** Appendix M06 and M12.
- **Evidence:** The rules ask for the authors' earlier papers to be counted as same-group priors. The review names Makino 2019 [3] and Shillingford 2018 [5]. It leaves out Braga et al. 2020 [33] and Braga and Siohan 2021 [34], both cited by the target, prior, multi-person AV-ASR from the same group and outside the collection. It also leaves out the group's concurrent overlap study (isca-rose21-overlapav, Rose et al., Interspeech 2021), which bears on the overlap test where the ViT degrades. That study is already in the published M12 table's read list.
- **Fix:** Add one Appendix line: "Same-group earlier work: [3], [5]; Braga et al. 2020 and Braga and Siohan 2021 (cited by the target as [33], [34], outside the collection, multi-person); Rose et al. 2021 [concurrent], overlapped speech." This is Appendix only.

## 15. Minor: verification_status holds process notes
- **Location:** extra.json and `<slug>.json` `verification_status.gates` ("check_review, verify_quotes and audit_tally run to 0 FAIL") and `verification_status.claim_table` ("filled from notes.json").
- **Evidence:** These values name scripts and working steps. The brief rules out process notes in JSON values. The open_items entries are fine.
- **Fix:** Keep only `open_items`, or reduce the other two values to neutral states such as "passed" and "complete".

---

## Consistency with the published review of the extended version
- **Consistent:** the M06 and M12 verdicts are standard in both. Both give the 5.3-fold parameter gap (inference), the 37.2 M / 520.7 GFLOPS vs 7.0 M / 299.3 GFLOPS figures, the YTDEV18 range of −0.3 to +0.7, the dropped 95% CIs of Makino, the Chang 2023 numbers 12.8 and 13.2 with the "not necessary" quote, and the 3.9/3.6 → 3.3/3.3 change. The extended version names babble noise while the target names no source; this review records that difference correctly.
- **Contradictions:** the prior (2+1)D mouth front ends (finding 3); the run-spread numerator, 5 here against 4 in the published review (finding 2); whose LRS3 figure was the "best of its time" (finding 7). The published review credits the authors' high-variance caveat, and this review does not (finding 1).
- **Shared weakness, no new contradiction:** the M13 verdict differs (standard here, not_reported there), which is consistent because only the target reports cost. The `en` fields "Not stated" for speaker, session and mode repeat the published row's pattern. The target does state that LRS3-TED speakers are disjoint (§4.2) and that the study is offline, so both rows could be filled.
