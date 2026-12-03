# Evaluator: a language model separate from the writer

Review: visual-context-driven-audio-feature-enhancement-for-robust-end-to-end-audio-visual-speech-recognition (body 6,993 characters before the Appendix; every fix below says what to cut).
Sources checked: target text (isca-hong22-viscontext/source/text.txt), arXiv API (2207.06020 v1 2022-07-13; 2301.01456 2023-01-04; 2605.01673 2026-05-03), Crossref for all nine DOIs, the released repository (github.com/ms-dot-k/AVSR, HEAD 2a287f5, first commit 2023-09-13), and the wiki texts of arxiv-2303.08536, arxiv-2301.01456, arxiv-2303.14307, arxiv-2605-01673-dpcnet, arxiv-2004.08250, arxiv-2001.01656, arxiv-2204.01726, arxiv-2104.02775, arxiv-1711.08789, isca-afouras18-conversation, isca-afouras19-concealed, arxiv-1804.03619.

Counts: 3 high, 7 medium, 8 low.

## Verified without finding

- Dating: arXiv v1 is 13 Jul 2022, so 2022-07 is correct; window prior < 2022-01, [concurrent] 2022-01 to 2023-01. AVEC (arXiv 2023-01-04) is [concurrent] at the edge of the window; Auto-AVSR (2303.14307), Watch or Listen (2303.08536) and DPC-Net (2605.01673) are [later]. VCA-GAN (NeurIPS 2021) is prior.
- DOIs: all nine resolve on Crossref to the right title and authors; pages for [1], [2], [3], [6], [7], [8], [11] match Crossref (Xu: Crossref 14421-14430, not the 14433-14442 printed in the target's own list).
- Numbers: Table 1 gains 2.79 and 3.32 points at -5 dB (11.06% and 11.66% relative), largest other Table 1 gain 1.42 (LRS2 0 dB), LRS2 10 dB 5.52 for both, LRS3 0-15 dB gains 0.24/0.21/0.24/0.23, clean gains 0.30/0.22; Table 2 Discriminative 5.29 (LRS2 10 dB), 3.92 and 3.28 (LRS3 10, 15 dB); Table 3 4.6/3.2 and 4.3/2.9; Fig. 3 VSR 37.9/43.3; AVEC Table 11 LRS2 AV 25 and AV* 9.7, Table 10 LRS3 33.5 and 11.2; Auto-AVSR Table 5 A+V babble -7.5 dB 5.6, pink 16.2; Watch or Listen Table 3 Conformer 4.7/3.2, V-CAFE 4.5/3.4; DPC-Net Table VII 9.05 ± 0.12 over five runs. All match their sources.
- Characterizations: Yu 2020 (AudioNet outputs gated by a sigmoid of VisualNet outputs, Sec. 3.1.2), Xu 2020 (visually informed sigmoid mask on magnitudes before the recogniser), Sterpu AV Align (acoustic state "correlated with all the entries in oV at every audio timestep", Eqs. 3-5), VCA-GAN (speech-representation queries, global visual context keys and values, scaled dot-product attention) are accurate.
- Quotes: "a simple fusion of audio and visual modalities", "improved for all SNR levels", "better performs in noisy conditions", "considering the visual context can further boost", "is correlated with all the entries", "the overlapping noise type in the training and testing phases", "shows the worst performance than Conformer" are exact apart from sentence-initial capitals and PDF hyphenation.
- Code line: `self._noise = np.load('./src/data/babbleNoise_resample_16K.npy')` is at src/data/dataset.py:31; §3.2 says DEMAND noise is applied in training (see finding 4 for the framing).
- M11 and M13 `not_reported`: allowed under the verdict rules. The paper never names a test partition (§3.1 says only "to evaluate ... LRS2 and LRS3"), and a parameter count matters for an added module. Both cells are correct.
- Banned wording and Japanese: none in the review, compact.md, claims.md, slots, verdict, refs, extra, en.json or this review's audit entries (see 17 and 18 for JSON items).

## Findings

### 1. High: the "large only at -5 dB babble" claim ignores Table 4, which has the paper's largest gains
- Location: Verdict, sentence 3 ("large only at -5 dB babble ... elsewhere at most 1.42 points"); verdict.json short and position; the overlapped-speech experiment is missing from the whole body.
- Evidence: Table 4 (overlapped speech, §4.4): LRS2 baseline 24.90 → V-CAFE 20.00 at -5 dB (4.90 points, 19.7% relative), 16.51 → 13.33 at 0 dB (3.18 points); LRS3 22.35 → 19.30 at -5 dB (3.05 points). Both are above 1.42, so "elsewhere" is false for the paper as a whole. The authors claim effectiveness "not only ... for the environmental noise but also for the overlapped speech" (§4.4). Training here uses overlapped speech, so the interference type is matched in training. Yu 2020 [2] is the LRS2 overlapped-speech prior with a visual gate.
- Fix: say "in Table 1" ("elsewhere in Table 1 at most 1.42 points"), and add one clause: "the largest gain, 4.90 points at -5 dB on LRS2 (Table 4), is on overlapped speech with overlap seen in training." To make room, cut the Auto-AVSR sentence in the M06 State-of-the-art line (about 190 characters; it already says no gap is drawn).

### 2. High: the evidence from [6] is selective; its main table puts V-CAFE ahead of the Conformer at low SNR
- Location: Verdict, last sentence; "Where the claims outrun the evidence", bullets 3 and 4.
- Evidence: the quote in [6] comes from the preliminary analysis (Sec. 3.2, Fig. 3(c)), which tests models trained with audio corruption only ("This shows the risk when only considering the audio corruption during training"). In [6] Table 1, where all models are re-trained with that paper's audio-visual corruption recipe, V-CAFE beats the Conformer at -5 dB in all six cells: LRS2 12.15/11.62/14.07 against 17.30/17.66/20.15 (occlusion / noise / both), and LRS3 9.00/8.69/10.04 against 10.98/10.62/11.82. It trails only at clean and 15 dB on LRS3 (for example 3.39 against 2.93). In [6] Table 3, V-CAFE is also ahead on clean LRS2 (4.5 against 4.7). The Verdict reports only the LRS3 reversal.
- Fix: Verdict: "the group's later re-implementation [6] keeps V-CAFE ahead of the Conformer at -5 dB under joint corruption (LRS2 12.15% against 17.30%, Table 1) but behind it on clean LRS3, 3.4% against 3.2%". Bullet 3: add "with models trained on audio corruption only (Sec. 3.2)". Cut "reversing the LRS3 order" and the duplicated clean numbers from bullet 4 to pay for it.

### 3. High: the run count is asserted, but the paper gives none
- Location: Verdict ("one run each (inference)"); M12 heading ("one run"); M12 Usual approach ("gives one WER per system", which is acceptable); bullet 4 ("come from one run (inference)"); 13-components M12 cell "One run; ..."; verdict.json short ("one run"); en.json limitations ("One run per system").
- Evidence: the target states no run count, seed or spread anywhere (§3.2, §4, Tables 1-4; notes entry n20: "No run count, seed or spread is given for any WER"). The released train.py seeds from the process rank (k3), which does not establish a run count either. "(inference)" does not make this permissible: it is a factual claim about the protocol that the paper does not support.
- Fix: replace each one with "no run count or spread reported" (shorter: "no spread reported"); M12 heading "held-out babble, no spread, mixed baselines"; table cell "No spread; held-out babble; mixed baselines"; verdict.short "... no spread reported, no ablation of attention."

### 4. Medium: the code finding is framed as a contradiction of §3.2, but the repository is the 2023 recipe
- Location: "Where the claims outrun the evidence", bullet 5; slots.json M03 note ("the released code trains on babble instead").
- Evidence: github.com/ms-dot-k/AVSR was first committed on 2023-09-13. Its README puts Watch or Listen (CVPR 2023, AV-RelScore) first, trains all architectures from LRW raw-audio and raw-video DC-TCN front ends (lrw_resnet18_dctcn_audio), not the log-mel 2D-conv front end of §2.2, and uses one babble file for audio corruption, as [6] does ("babble noise ... SNR level from -5dB to 20dB", [6] Sec. 4). en.json and notes.json questions[4] already say "released code follows a later babble-trained recipe". The body bullet implies the paper's own training may have used babble, which would undercut the held-out claim it praises.
- Fix: "The only public code (2023, shared with [6]) trains V-CAFE with babble (src/data/dataset.py:31) and raw-audio front ends, so it cannot reproduce Table 1's held-out condition." This has about the same length. M03 note: "Training noise differs from test noise; the public code follows the later babble-trained recipe of [6]."

### 5. Medium: "held-out babble" holds out a recording, not the noise type
- Location: Verdict ("Holding the test babble out of training (§4.1) is the strongest protocol choice"); M12 Usual approach ("V-CAFE holds it out"); M06 paragraph contrasting AVEC and Auto-AVSR (matched noise type) with V-CAFE.
- Evidence: §3.2 trains with "acoustic noise in diverse environments of DEMAND dataset". DEMAND (Thiemann et al. 2013, the target's [28]) includes public cafeteria, restaurant, café-terrace and meeting recordings (PCAFETER, PRESTO, SCAFE, OMEETING), all with multi-talker background speech. So babble-like noise was in training; only the NOISEX-92 babble recording was held out (§4.1: "not utilized during training"). The Auto-AVSR caveat the review quotes ("overlapping noise type") therefore applies partly to V-CAFE as well.
- Fix: Verdict: "Holding the NOISEX babble recording out of training (§4.1) is the strongest protocol choice, though DEMAND's café and restaurant scenes carry babble-like speech." Pay for it with the cut in finding 6.

### 6. Medium: the "15.3 points against V-CAFE's 2.79" comparison is not like-for-like
- Location: M06 evidence paragraph ("Training on the test noise type moves AVEC from 25% to 9.7% ... 15.3 points against V-CAFE's 2.79 (inference)"); What the field needs next, M12 bullet ("matching moves WER more than the module").
- Evidence: AVEC's non-starred models are trained without added noise. Sec. 3.5 says "we also experiment adding babble noise during training ... and find that it can further improve noise robustness", and only * models were "trained with babble noise" (Fig. 6 caption). So the 15.3 points measure going from no noise augmentation to babble augmentation, not from held-out to matched noise. V-CAFE's 2.79 is measured over a baseline that already trains with DEMAND noise. The two deltas have different starting points, so neither supports "matching moves WER more than the module".
- Fix: delete the sentence with the 15.3-point contrast (about 170 characters saved), and reword the next-steps bullet: "M12: train one model with held-out and with matched babble, since [8] and [9] show noise-type overlap in training sets the low-SNR WER." Keep the Auto-AVSR caveat quote.

### 7. Medium: "0 derive a mask from it" is true only inside AVSR; the counterexample search the Appendix announces found an attention-derived mask
- Location: M06 Usual approach ("3 use audio-queried attention and 0 derive a mask from it"); Appendix M06 inclusion rule ("lip-to-speech and enhancement studies without a recogniser searched for counterexamples (any signal)"), which reports no result of that search; Verdict ("Each element came earlier ...").
- Evidence: CaffNet (Lee, Chung, Kim, Kang, Sohn, "Looking into Your Speech: Learning Cross-modal Affinity for Audio-visual Speech Separation", CVPR 2021, arXiv:2104.02775, wiki arxiv-2104.02775) computes a softmax cross-modal affinity between audio and visual features. It re-aligns the visual features to each audio frame (Eq. 5, "V̂i = Σj (Ai,j + γΓi,j) · (wo V̄j)") and feeds them with the audio features to a decoder that predicts a "spectral soft mask" applied to the mixture. That is an attention-derived mask on audio, prior to the target, from a separation system without a recogniser. Visually driven sigmoid masks on noisy spectrograms also predate Xu 2020: Gabbay et al. 2018 (arxiv-1711.08789), Afouras et al. 2018 "The Conversation" (isca-afouras18-conversation: the sub-network "outputs a soft mask"), Ephrat et al. 2018 (arxiv-1804.03619, complex masks; the target's own reference [5]). Afouras et al. 2019 "My lips are concealed" uses a BLSTM mask, not attention. This makes the "standard" verdict stronger: the combination itself existed outside AVSR.
- Fix: M06 Usual approach: "... and none of the 105 derives a mask from it (Appendix); outside recognition, CaffNet [n] already derives a soft mask from audio-visual affinity." Appendix: report the counterexample result (CaffNet, read Sec. 3.2; Gabbay, Afouras 2018, Ephrat as visually driven masks without attention). Add the reference. Pay for it with the cut in finding 6.

### 8. Medium: the M12 "not behind" verdict uses a narrower boundary than the population without justification
- Location: M12 Usual approach, and the M12 verdict line ("standard, not behind: one prior large-vocabulary decoder repeats training (Appendix), fewer than three").
- Evidence: the audit classifies 8 of 105 prior AVSR decoders as reporting variability or significance on reading. The condition the target fails is "reports any spread". Counting only "repeated training on a large-vocabulary corpus" leaves 1, but Makino et al. 2019 (arxiv-1911.04890, audit: "95% CI on test WER, YouTube/LRS3, large vocabulary") also reports spread on a large-vocabulary corpus, which makes at least 2. The rule needs at least 3 comparable earlier papers. With the population's own boundary (8) the rule is met, and the review must either say why small-vocabulary GRID/AVICAR/13-speaker studies are not comparable or rule "behind". The 8 of 105 (7.6%) also show that no spread is typical of the field, which is the honest reason for "standard".
- Fix: "Verdict: standard. 8 of 105 prior decoders report spread (Appendix), only 2 on large-vocabulary corpora ([4], Makino 2019), fewer than three comparable." This is about the same length.

### 9. Medium: the Table 3 comparison with Ma et al. omits the conditions that differ
- Location: M12 evidence paragraph ("that paper reports 3.7% and 2.3% with LRW plus each dataset [7], below V-CAFE's 4.3% and 2.9%").
- Evidence: Ma et al.'s 3.7%/2.3% come from a raw-waveform 1D ResNet-18 audio front end, a Transformer LM trained on 16.2 million words with β = 0.6, NOISEX babble in training, and LRS3 v0.4 (notes c12-c14, m1-m2). The target's "Baseline [11]" uses the log-mel 2D-conv audio front end of the group's CroMM-VSR ([6] of the target, §2.2), an LSTM LM with β 0.1/0.15, and DEMAND noise. So it is not Ma's architecture, and part of the 4.6 against 3.7 gap is front end and LM. The point that Table 3 hides the published values stands, but "below V-CAFE's" reads as like-for-like.
- Fix: add "(raw-waveform front end, Transformer LM)" after [7], and "whose audio front end differs (§2.2)" after "reproduction". To save space, cut "re-trained under the target's settings (§3.2)" to "(§3.2)".

### 10. Medium: the M12 state of the art states a WER whose condition is undefined in its source
- Location: M12 State of the art ("9.05 ± 0.12% WER"); slots M12 sota.
- Evidence: DPC-Net Table VII does not name the noise type (extra.json open item). Its Table V compiles rows across conditions: its "Conformer [56]" LRS2 row (24.9, 16.5, 10.8, 7.8) is the target's Table 4 overlapped-speech baseline, and its "V-CAFE [58]" LRS3 row (19.3, 12.5, 8.4) is the target's Table 4 overlapped-speech row. The WER cannot be compared with anything in this review.
- Fix: "[Later] DPC-Net (2026) reports mean and standard deviation over five runs (Table VII) [10]; its noise type is not stated." Drop the value (saves about 30 characters).

### 11. Low: "Read in full" overstates what was read
- Location: Appendix, both topics ("Read in full: [2], [4], [5], [3] ...; [8], [9], [6]"; "[7], [4]; [10], [6]").
- Evidence: extra.json verification_status.reading lists "Comparator passages holding the cited designs and values" (for example DPC-Net Table VII only, Auto-AVSR Sec. 4.4 and Table 5 only).
- Fix: "Read (passages holding the cited design or value): ...".

### 12. Low: same-group earlier designs cited by the target are not named
- Location: Appendix, shared paragraph ("Same-group earlier papers: [5] ... and [11]").
- Evidence: the target cites two more earlier designs by the same group: Kim, Hong, Park, Ro, "CroMM-VSR: Cross-modal memory augmented visual speech recognition", IEEE TMM 2021 (target [6], the source of its audio front end, §2.2), and Hong, Kim, Park, Ro, "Speech reconstruction with reminiscent sound via visual voice memory", IEEE/ACM TASLP 29, 2021 (target [4]). Neither has a wiki folder. The rules require naming such priors through the target's citation.
- Fix: append "; through the target's citations, CroMM-VSR (its [6], memory-augmented VSR) and visual voice memory (its [4], lip-to-speech); neither masks noisy audio".

### 13. Low: "so it was re-trained (inference)" is stronger than the evidence
- Location: Where the claims outrun the evidence, bullet 1.
- Evidence: 27.27% against Xu's 31.1% at -5 dB LRS3 (different babble: Xu synthesises babble from 30 LRS3 samples, notes c22) shows the comparator was re-run under NOISEX babble. It does not show whether it was re-trained or the released model was re-evaluated.
- Fix: "so it was re-run under NOISEX babble (inference)".

### 14. Low: the M06 state of the art omits the LM condition
- Location: M06 State of the art.
- Evidence: AVEC is a CTC model that decodes with a 6-gram LM and a Transformer LM (Sec. 3, "Language Models"). The noise tables do not say which LM is used. The target uses an LSTM LM. The rules require the guidance/LM condition on SOTA lines.
- Fix: add "CTC with external LM" after "(818 h)", paid for by the cut in finding 1.

### 15. Low: two known-item recall values for one topic
- Location: Appendix M06 ("Known-item recall 0.8 (published)") against the shared paragraph ("Known-item recall 1.0 (9 of 9 ...)") and extra.json (known_item_recall 1.0).
- Evidence: 0.8 is the earlier published table's seed set; 1.0 is this review's seed set.
- Fix: "Known-item recall 1.0 for this review's seeds (0.8 in the published table's seed set)", or drop the 0.8.

### 16. Low: the Sterpu reference has no pages
- Location: References [4]; bib.
- Evidence: Crossref gives pages 1052-1064 for 10.1109/TASLP.2020.2980436 (vol. 28).
- Fix: add "28, 1052-1064".

### 17. Low: model name in a JSON field
- Location: notes.json, `"reader_model": "openai/gpt-6-luna"`.
- Evidence: the brief forbids model names anywhere, including JSON fields.
- Fix: delete the field.

### 18. Low: process wording in the appended audit table (earlier entry, not this review's)
- Location: M06-avsr-audio-feature-denoising.audit.json line 5262 (note of the 2014-12 dated block from an earlier review): "Feng et al., ICASSP 2014 (not in the wiki)".
- Evidence: banned phrase "not in the wiki". The table is append-only and the entry belongs to an earlier slug.
- Fix: no change to the earlier entry here. Flag it for the published table's owner ("described through the target's citation" wording). This review's own entries are clean.

## Top findings

1. Table 4 is left out: the Verdict's "large only at -5 dB babble ... elsewhere at most 1.42" is false for the paper as a whole (overlapped speech: 4.90 points at -5 dB on LRS2).
2. [6] is used selectively: its Table 1 has V-CAFE ahead of the Conformer at -5 dB in all six joint-corruption cells; the cited "worst" result is from models trained on audio corruption only.
3. "One run" is asserted in the Verdict, heading, table, verdict.short and en.json, but the paper gives no run count. Use "no spread reported".
4. The public code is the 2023 joint repository with [6]'s babble recipe, not evidence against §3.2. "Held-out babble" holds out a recording only, since DEMAND café and restaurant scenes contain babble.
5. The AVEC 15.3-point contrast compares no augmentation with babble augmentation, so it is not evidence that matching beats the module.
6. CaffNet (CVPR 2021) derives a soft mask from audio-visual affinity, so the zero count in M06 must be scoped to AVSR and the announced counterexample search reported.
7. The M12 ≥3 rule rests on an unjustified narrowing: 8 of 105 report spread, and at least 2 of them on large vocabulary.

Net length: the cuts in 1, 6 and 10 (about 390 characters) cover the additions in 1, 2, 5, 7, 9 and 14 if each addition is kept to the wording given.
