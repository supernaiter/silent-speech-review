Evaluator: a language model separate from the writer

# Evaluation: On Robustness to Missing Video for Audiovisual Speech Recognition (arxiv-2312.10088)

Sources checked: wiki source text of the target (arXiv v2 PDF, header "Published in Transactions on Machine Learning Research (08/2022)", sha256 f6aaca14...), Makino 2019 (arxiv-1911.04890), Shi 2022 robust AV-HuBERT (arxiv-2201.01763), AV-HuBERT (arxiv-2201.02184), Serdyuk 2022 (arxiv-2201.10439), LP Conformer (arxiv-2302.10915), Dai et al. CVPR 2024 (arxiv-2403.04245), M2S-AVSR (arxiv-2606.05763), the M03 audit, verdict.json, slots.json, <slug>.json, claims.md; the TMLR paper list at jmlr.org (lists the paper as "August 2022"); Crossref for all DOIs.

## Findings

1. **Major. The standing's prior comparison is not the strongest matched prior and the "basis" is contradicted by the target's own Table 1.**
   Text at fault (Verdict sentence 1; verdict.json `prior_best`, `basis`): "whereas the closest prior system, the same group's RNN-T, fell from 21.5% audio-only to 24.0%" / "the nearest prior failed the simplest such test."
   Evidence: the target's Table 1 lists Shi et al. (2022) [AV-HuBERT, Table 4 there] with Metric(M_AV, Test_AO) = 1.3 WER against Metric(M_AO, Test_AO) = 1.5 WER, i.e. a prior audio-visual model that already passed the all-video-missing endpoint test (App. C names the source). In addition, the target's own runs of the earlier recipes are robust on the concatenation conformer: Dropout Utt is ✓ in all four noise conditions and AV Dropout Utt (the Chung 2017 / Shi 2022 three-way dropout) ✓ in three of four (Table 3). Makino 2019 is therefore the weakest, not the closest, prior on this test. The "first of its kind" standing holds only for consistency across architectures (Conformer CAT, Conformer CM, LSTM) and the six ordered suites, not for "never below its audio-only baseline" as such.
   Fix: in Verdict sentence 1 and `standing`, state that at the endpoint (all video missing) AV-HuBERT already sat below its audio-only baseline (1.3% vs 1.5% LRS3, per the target's Table 1) and that the earlier dropout recipes pass on the concatenation conformer in this paper's own runs; restate the "first" as "first shown robust across all three architectures, four noise levels and six ordered missing-video suites"; replace `basis` ("the nearest prior failed the simplest such test") accordingly.

2. **Major. "Today" standing misses a later matched re-test that reverses the headline, and the audit misclassifies that paper.**
   Text at fault: verdict.json `today`: "no matched later number"; M03 **State of the art** line (only M2S-AVSR); M03 table row State of the art "–"; audit decision for arxiv-2403.04245: "keyword matches are mentions or test conditions, no missing-video training design".
   Evidence: Dai et al., "A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition", CVPR 2024 (arXiv:2403.04245, in the collection, binned [later]), re-implements Cascade Utt "following [17]" with comparable parameters on MISP2021 and reports CER at test dropout 0/0.25/0.5/0.75/1.0 of 22.54/23.89/25.23/26.05/28.15 (Table 3), against an audio-only baseline A0 of 25.13% (Sec. 7.1: "surpassing A0 for the first time (24.94% vs. 25.13%)"). The cascade is therefore worse than its audio-only baseline with all video missing there, and worst of the four methods at every rate; Dai's MDA-KD plus MS-Adapters (a learned switch of decision pattern for audio-only input, i.e. a missing-video training design) reaches 21.11-24.94%. Dai also states the target's binary metric "overly emphasizes relative robustness trends, neglecting absolute performance" (Sec. 2). This is the direct later comparator on the review's own question and supports its "robustness bought with accuracy" point.
   Fix: set `today` to the Dai 2024 result (MISP2021 CER, re-implementation, one run each), add it to the M03 State-of-the-art line and table cell as [later], relabel Dai in the audit as a missing-video training design (distillation + adapter switch), recount the [later] design tally, and add one sentence in "Where the claims outrun the evidence" that an independent re-implementation found the cascade above its audio-only baseline at full video loss.

3. **Minor. The concurrent same-group LP Conformer result is reported only partly.**
   Text at fault: "the group's own [concurrent] LP Conformer returned to 50% video dropout [[10]]".
   Evidence: arxiv-2302.10915 Sec. 5.3: trained "by randomly dropping the video with 50% probability like in [1, 10]" and "Like the VGG Conformer, the LP Conformer was found to be robust to all the missing video test suites", with 0.9% WER on TED-LRS3 (Table 2). So plain utterance dropout passed the target's own framework on a conformer in the authors' next paper, and a 0.9% LRS3 result is concurrent with the 0.92% "record".
   Fix: say that the LP Conformer passed all five suites with plain 50% video dropout and reached 0.9% on LRS3; mention it next to the 0.92% claim in the Verdict and in "The LRS3 record is an audio result".

4. **Minor. First-public date note in JSON is wrong in its consequence and is a process note.**
   Text at fault (<slug>.json `verification_status`): "the OpenReview submission may be earlier, which would not change any prior/concurrent label used here."
   Evidence: the TMLR paper list confirms publication in August 2022, so 2022-08 is defensible. But the review's prior/concurrent boundary is 2022-02; AV-HuBERT (arXiv 2201.02184), robust AV-HuBERT (2201.01763, the 1.4% "prior best") and Serdyuk 2022 (2201.10439) are all January 2022. If the public OpenReview submission was in July 2022 or earlier, these move to [concurrent], changing the "prior best 1.4%" label and the prior design count (AV-HuBERT is one of the 3). The OpenReview forum could not be opened from here (challenge page).
   Fix: delete the sentence from `verification_status` (process note), and either confirm the OpenReview submission date or keep 2022-08 without the claim that an earlier date changes nothing.

5. **Minor. Wrong location and missing condition for the LSTM numbers.**
   Text at fault: "On LSTMs, training with video raised audio-only-test WER from 46.38% to 51.53%; dropout brought it to 48.13% (Sec. 1.1)."
   Evidence: these values appear only in the 0 dB appendix Tables 22-27 (LSTM CAT Audio Baseline 46.38, Vanilla 51.53, Dropout Utt 48.13 at 1.0 dropped); Sec. 1.1 contains none of them.
   Fix: "At 0 dB on LSTMs, ... (Tables 22-27)".

6. **Minor. "outlasts" is wrong at 0 dB on the concatenation conformer.**
   Text at fault: "at 0 dB with full video it trails the plain dropout variants it outlasts (26.12% against 23.64%)".
   Evidence: Table 3, Conformer CAT, 0 dB: Dropout Utt ✓ and AV Dropout Utt ✓; Table 2 with all video dropped: Cascade 31.08 ± 0.40, Dropout Utt 31.67 ± 0.40 (overlapping intervals).
   Fix: "it trails the dropout variants, which are also robust in this setting (Table 3)".

7. **Minor. Depth confound omits the authors' own control.**
   Text at fault: "It carries 25 encoder layers against 17 in the audio-only baseline (Sec. 5)."
   Evidence: the paper trains a "Vanilla (25L)" model (Sec. 5; rows in Tables 4-27) to match the cascade's 17+8 layers; the confound remains only for the audio-only baseline, which stays at 17 layers.
   Fix: credit the Vanilla (25L) control and restrict the point to the audio-only baseline (and to the comparison with 17-layer dropout models).

8. **Minor. "First" should be bounded against the older catastrophic-fusion goal.**
   Text at fault: Verdict "the first audio-visual recogniser shown never to fall below its own audio-only baseline".
   Evidence: the requirement that an audio-visual system never be worse than its best unimodal system ("catastrophic fusion", Chibelushi et al. 2002) is old; e.g. "Adaptive Decision Fusion for Audio-Visual Speech Recognition" (2008, doi:10.5772/6364, in the collection) states it as a design target, and reliability-weighted fusion (Yu, Zeiler, Kolossa, Sensors 2022, [concurrent]) re-implements dynamic stream weighting "to reliably prevent any instances of catastrophic fusion". These are noise-robustness, not missing-video, designs, so they do not undo the M03 verdict, but the wording "first ... never to fall below" is broader than the evidence.
   Fix: "the first end-to-end recogniser shown never to fall below its own audio-only baseline across ordered missing-video suites".

9. **Minor. State-of-the-art cells not condition-matched.**
   Text at fault: table row M12 State of the art "[[4]] (2026): clean LRS3 0.65%"; row M03 "–".
   Evidence: M12 here is the missing-video evaluation design on a YouTube test set; clean LRS3 full-video WER is a different task condition. M03 does have a matched later comparator (finding 2).
   Fix: M12 cell "–"; M03 cell Dai et al. 2024 (MISP2021 CER under test video dropout).

10. **Minor. Body length over the cap.**
    Text at fault: body from "## Verdict" to the Appendix is 7,105 characters (own count).
    Evidence: format rule 2,500-7,000.
    Fix: trim, e.g. the duplicate M2S sentence in the Verdict (already in the M03 section) or the enhancement-switch sentence.

Checked and correct: all quoted values in Tables 2, 3, 4, 10, 16, 28 (31.08/33.54, 26.12/23.64/24.33, 17.34/17.27, 17.48/17.47, 18.47/19.05, 0.92 ± 0.26 vs 0.99, LSTM 1.8 vs 4.82); Makino 20.5/24.0/21.5 and the "not robust to these different input conditions" quote; Sterpu "do not fall back to audio-only"; Shi 2022 1.4% clean LRS3 as best prior AVSR before 2022-08; M2S-AVSR 0.65% (0.68% without multi-view data) and missing ratios 0.1/0.3 in its Table III; Serdyuk 1.6% audio-only; the 2.48-point and 1.79-point gaps; the "optimal" dropout search (App. hyper-parameter section) and oracle missing-frame flag (Sec. 5, App. D). All 17 checked DOIs resolve to the stated titles, venues and years. `short` has no slot codes; no pipeline words before the Appendix.

Count: 10 findings (2 major, 8 minor).
