Evaluator: a language model separate from the writer

# Evaluation: attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit

Checked against: the target text in the wiki (papers/arxiv-2608-26213-agrs/source/text.txt; the Interspeech copy papers/isca-kim26h_interspeech has the same numbers), MMS-LLaMA (acl-2025-mms-llama, Table 1, Table 5), Yang et al. 2025 (isca-yang25e_interspeech, Table 1, Sec. 3.1), Llama-AVSR (arxiv-2409.12319), Crossref for all five DOIs, the arXiv API for all five arXiv ids, and web pages for AVCD (arXiv:2505.20862), Audio-Aware Decoding (arXiv:2506.07233) and Gated CD (EMNLP 2026). Gate: check_review.py reports 0 FAIL, 0 WARN, body 6,809 characters.

All Table 1/2/3 numbers and the derived figures check out: means 13.48/13.53/13.43/13.63/14.98, 13.42 for the JS-only row, gaps of 1.37/2.19, 0.02/0.23, 71-108%, 2.87-21.83%, 30 cells, Omni 1.42/1.32/1.11. The three quotes are exact. MMS-LLaMA 0.72% at 1,759 h, Yang 0.56%, and Llama-AVSR 0.95%/0.77% with beam width 15 all match their sources.

## Findings

1. **Major. M06 "ahead": the nearest precedent is misidentified, and cross-domain precedents for the same operation are missing.**
   Text: "subtracting the model's own audio-only log-probabilities has no precedent among 234 earlier audio-visual recognisers (Appendix), the nearest operation being classifier-free guidance on video in lip-to-speech synthesis [4]"; also "The step itself ... is classifier-free guidance as LipVoicer used it".
   Evidence: the target cites its own closer precedent. Its ref. [21], Hsu, Lu, Chiang and Lee, "Reducing object hallucination in large audio-language models via audio-aware decoding" (arXiv:2506.07233, v1 8 Jun 2025; ASRU 2025, doi:10.1109/ASRU65441.2025.11434595), contrasts token logits from the same LLM with and without the audio input, which is Eq. (1)/(2) of the target with the dropped modality swapped. AVCD (Jung, Jang, Chung, arXiv:2505.20862, 27 May 2025; NeurIPS 2025) is a training-free contrastive decoding method for audio-visual LLMs: it masks the dominant modality and adds entropy-guided adaptive decoding. Visual contrastive decoding (Leng et al., CVPR 2024, arXiv:2311.16922) is the image-LLM version. All three are prior by more than 6 months. The "any signal" search found only LipVoicer because it covered only the collection.
   Fix: keep "ahead" only as the first demonstration inside audio-visual transcription. Say this in one sentence that names [21]/Hsu 2025 and AVCD 2025 as the prior same-model modality-ablation contrast in audio-LLMs and AV-LLMs, and drop "nearest operation being classifier-free guidance in lip-to-speech synthesis". Rephrase "no precedent" as "no precedent among audio-visual recognisers". Add Hsu 2025 and AVCD 2025 to the references. Apply the same change to linkedin.txt, where "Its nearest relative is classifier-free guidance in lip-to-speech synthesis" is wrong.

2. **Major. A concurrent same-group AVSR paper uses the same contrast, and the review says none does.**
   Text: "None of the 36 [concurrent] recognisers uses it either (Appendix)"; Appendix "[Concurrent] (36): 0 contrast designs."
   Evidence: Da-Hee Yang and Joon-Hyuk Chang (co-authors of the target), "Gated Contrastive Decoding via Local Candidate Geometry for Audio-Visual Speech Recognition", EMNLP 2026 main, pp. 23767-23778 (ACL Anthology 2026.emnlp-main.1035, October 2026). Its abstract contrasts audio-visual with audio-only predictive distributions in AVSR and gates the contrastive term per step with margin-support and dispersion-risk signals. It evaluates on LRS3 and LRS2 under noise across model scales and reports lower sensitivity to the coefficient than uniform CD. It is within 6 months of the target (Aug 2026), so it is [concurrent], and it is a same-group design. It is not in the collection, so the count missed it. It also bears on the second M06 part: a concurrent per-step gate from the same group is an alternative to the attention-based scaling.
   Fix: change to "One [concurrent] recogniser from the same group uses the same contrast with a different per-step gate [n, concurrent]". Change the Appendix count to 1 design (same group, outside the 36 counted). In the per-token-scaling section, mention that the concurrent gate (margin and dispersion) reports reduced sensitivity to the coefficient, which is the property Table 2 fails to show here.

3. **Major. The standing anchor and the M06 state-of-the-art cell mix conditions.**
   Text: "the 0.56% of a Whisper large-v2 recogniser trained on 433 hours [3], still the best today"; table M06 SOTA "[3] 0.56% clean LRS3"; verdict.json "today": "0.56%".
   Evidence: the target's headline 0.82% comes from a Llama-AVSR checkpoint trained on LRS3+VoxCeleb2 (1,756 h, Sec. 3.2), a Whisper-Medium encoder and greedy decoding (Sec. 3.3). MMS-LLaMA's 0.72% uses the same 1,759-h LRS3+VoxCeleb2 pseudo-labelled set, with beam size 5 (MMS-LLaMA Sec. 4.1, 4.2). That is the matched-data anchor and is correctly called the same data. Yang 0.56% comes from fine-tuning Whisper large-v2 (680k h of weakly supervised pretraining) on 433 h of LRS3. Its own Table 1 shows its fine-tuned audio-only Whisper large-v2 at 0.54%, lower than the audio-visual 0.56%. So it is a different encoder and data condition, and the 433-h row shows that clean LRS3 differences of about 0.1 points sit at the floor. "433 labelled hours" without mentioning the large pretrained encoder understates the data.
   Fix: lead with the matched comparison: 0.82% against 0.72% for MMS-LLaMA on the same LRS3+VoxCeleb2 data (and 0.76% Whisper-Flamingo at 1,759 h in the same MMS-LLaMA Table 1). Then cite 0.56% as the lowest clean value under a different condition (Whisper large-v2, 433 h, where its own audio-only model reaches 0.54%). In the M06 table cell, write "[2] 0.72% clean LRS3, 1,759 h" or state the Yang condition in the cell. Note the decoding difference (greedy, Sec. 3.3, against beam 5/15 in the anchors).

4. **Minor. Venue and year are out of date.**
   Text: header "arXiv preprint, 2026"; ref. 1; JSON "venue": "arXiv preprint".
   Evidence: the paper appeared at Interspeech 2026, doi:10.21437/Interspeech.2026-929 (Crossref title matches; issued 2026-09-27). The wiki holds that version (isca-kim26h_interspeech), with the same tables.
   Fix: give "Interspeech 2026" and add that DOI in the header, ref. 1, .bib and JSON. Keep the arXiv id.

5. **Minor. The authors' own credit for adaptive contrast is understated.**
   Text: "the authors credit adaptive strength to text generation (Sec. 1)".
   Evidence: Sec. 1 cites [17] adaptive contrastive decoding (Kim et al., EMNLP Findings 2024) and [18] AdaCAD (Wang et al., NAACL 2025). AdaCAD sets a per-token contrast weight from the Jensen-Shannon divergence between the two conditioned distributions, which is the target's w(JS) cue (Eq. 7-8) without the Gaussian band. AVCD's entropy-guided adaptivity (finding 1) is another prior.
   Fix: "the JS cue follows divergence-weighted contrast in retrieval-augmented text generation that the authors cite (Sec. 1, refs. 17-18)". This strengthens the "standard" judgment.

6. **Minor. The clean comparison with λ = 0.1 is worded the wrong way round.**
   Text: "the static 0.1 matches the clean result within 0.01 points".
   Evidence: Table 2 shows λ = 0.1 at 0.0081 against 0.0082 for the adaptive rule, so the static weight is better on clean.
   Fix: "the static 0.1 is 0.01 points better on clean<!--calc-->".

7. **Minor. The absence claim has no recall sample.**
   Location: audit "recall_sample": [], "fulltext_pattern": null.
   Evidence: the rules require the full-text step with a recall sample for absence or novelty claims. Only known-item recall (6 seeds; 15 of 15 cited recognisers) is recorded, and findings 1-2 show what the keyword route missed.
   Fix: record a recall sample over the 234 (contrastive decoding, audio-aware decoding, modality-dropped logits, guidance) and report it in the Appendix.

8. **Minor. Process notes and a script name appear in published JSON.**
   Text: <slug>.json verification_status "gates": "check_review, verify_quotes, audit_tally" and open_items "The DOI recorded for Yang et al. 2025 in the collection (10.21437/Interspeech.2025-1431) does not resolve; the review uses 10.21437/Interspeech.2025-606."
   Evidence: script names and notes about the collection's records are banned in published JSON. The replacement DOI itself is correct: Crossref resolves 10.21437/Interspeech.2025-606 to "Visually-Adaptive Guided Robust Speech Recognition with Parameter-Efficient Adaptation" (Yang, Jiang, Yeo, Fu ...; Interspeech 2025), and 2025-1431 does not resolve.
   Fix: drop both entries from the published JSON and keep the DOI note in work files only.

9. **Minor. linkedin.txt carries findings 1-3 and needs the same fixes.**
   Text: "none of 234 earlier recognisers"; "Its nearest relative is classifier-free guidance in lip-to-speech synthesis"; "above the earlier 0.72% of MMS-LLaMA and the 0.56% of a Whisper large-v2 recogniser" (no conditions given); "arXiv, August 2026".
   Fix: "new for audio-visual recognition; the same with/without-modality contrast was used earlier in audio and audio-visual LLMs (Hsu 2025, AVCD 2025), and the authors' group has a concurrent gated variant (EMNLP 2026)". Give the matched anchor first (0.72% on the same LRS3+VoxCeleb2 data). Say "Interspeech 2026". "Reproduced ... weaker" should add that the paper decodes greedily while the 0.77% used beam width 15.

Checked and correct: arXiv ids 2608.26213, 2503.11315, 2306.03258, 2007.14223 and 2409.12319 match their titles. DOIs findings-acl.1065, ICASSP49660.2025.10889251, Eurospeech.2001-293 and Interspeech.2025-606 match theirs. Prior labels for [2]-[7] are right. Body length is within 2,500-7,000. There is no banned wording before the Appendix. `short` has no slot codes. No M12 section is raised.

Count: 9 findings (3 major, 6 minor).
