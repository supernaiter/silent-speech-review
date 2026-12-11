# Two Heads Are Better Than One: Audio-Visual Speech Error Correction with Dual Hypotheses

Sungnyun Kim, Kangwook Jang, Sungwoo Cho, Joon Son Chung, Hoirin Kim, Se-Young Yun. Findings of ACL 2026 (arXiv preprint 2025). [doi:10.18653/v1/2026.findings-acl.26](https://doi.org/10.18653/v1/2026.findings-acl.26) · [arXiv:2510.13281](https://arxiv.org/abs/2510.13281)

## Verdict

On LRS2 with both streams corrupted (audio SNR −10 to 10 dB, half of the video occluded), DualHyp with reliability prompts reached 13.2% WER at publication, a new best among LLM error correctors run under that protocol, against 23.3% for GER on Auto-AVSR hypotheses and 24.7% for LipGER (Table 3a) [[1]](#ref-1); today the best on the same protocol is 7.9%, the same framework on an end-to-end robust AVSR head in the first author's [concurrent] dissertation, where that head alone scores 13.6% [[2]](#ref-2). The changed second pass (M07), an LLM composing separate ASR and VSR N-best lists, is ahead: the three earlier AVSR systems with LLM correction each correct one recogniser's list (Appendix) [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), and against the label-matched audio-only corrector WER falls from 24.6% to 14.2%. The reliability tokens (M06) are standard: time-resolved stream reliability guided fusion in 12 earlier AVSR systems (Appendix) [[6]](#ref-6), [[7]](#ref-7), and as prompt text it buys about one point. The main overreach is the baseline set: the headline 57.7% gain is against zero-shot Whisper, and no end-to-end AVSR model trained under the adopted corruption protocol is compared, although such a model matches DualHyp on LRS2 (13.6% against 13.2%) and is 2.6 times better on LRS3 (4.0% against 10.5%) [[2]](#ref-2)<!--calc-->.

## Against the field, component by component

### M07 Use-time second pass: LLM composition of separate ASR and VSR hypotheses

**Usual approach:** three of 237 earlier AVSR studies correct recogniser output with an LLM (UADF, LipGER, AVGER), each from the N-best list of one recogniser with acoustic, lip or audio-visual features added in embedding space [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5) (Appendix); separate audio and visual recognisers were combined below the text level, for example by a decision fusion net on LRS2 and LRS3 [[7]](#ref-7). DualHyp gives the LLM two text lists instead.

**State of the art:** 7.9% WER on LRS2 under the Table 3a protocol, DualHyp with reliability prompts on an end-to-end CAV-MoHAVE head, 2025 [concurrent] [[2]](#ref-2), against 13.2% here; on LRS3, 3.4% against 10.5%.

The gain belongs to the second stream. With the same LLM and labels, the audio-only corrector reaches 24.6% and DualHyp 14.2%, a 42% relative cut<!--calc-->, while ten hypotheses from one audio-visual recogniser give 22.6% (Table 8). The Findings version adds ROVER over the same two lists at 22.0%, so the LLM removes about 35% of the errors left by classic system combination [[1]](#ref-1)<!--calc-->. An LLM composing several recognisers' candidates has one precedent outside AVSR, LISA, over EMG models of one modality [[8]](#ref-8); among the 237 earlier AVSR studies the target is the earliest to feed separate audio and visual hypotheses to an LLM (Appendix), and it beats the reimplemented LipGER by 11.5 points<!--calc-->, repeated on LRS3 and under visual corruption (Tables 3b, 14). Verdict: ahead, by design and result. As the authors note (Limitations), accuracy is bounded by the recognisers: on a strong LRS3 head composition adds 15% [[2]](#ref-2).

### M06 Stream reliability passed to the LLM

**Usual approach:** a use-time estimate of each stream's time-varying reliability that weights features or decisions inside the recogniser, in 12 of 237 earlier AVSR studies, such as AV-RelScore [[6]](#ref-6) and a reliability-driven decision fusion net [[7]](#ref-7); none of them passes it to an LLM as text (Appendix). RelPrompt sends three discrete tokens per 0.4 s segment, trained from synthetic corruption masks (Sec. 4.1).

**State of the art:** the 2025 result of 7.9% on LRS2 above, which uses these tokens [[2]](#ref-2).

Gains are small: 14.2% to 13.2%, 11.9% to 11.3%, 12.9% to 12.3% with Llama-3.2, and 11.5% to 9.9% with noisy audio and clean video (Tables 3, 4, 5), each from one training run. On the audio stream alone the Findings version gives 24.5% against 24.6% [[1]](#ref-1), so the tokens matter only when a second list exists. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech (LRS2, LRS3, MuAViC) | Voiced speech | – | standard |
| M02 Training-only supervision | Transcripts; corruption masks label segment reliability | Transcripts | – | standard |
| M03 Training and adaptation | Frozen Whisper and BRAVEn heads; LoRA-tuned LLM | Frozen recognisers, LoRA-tuned LLM | – | standard |
| M04 Use-time action | Voiced speech; synthetic corruption at test | Voiced speech | – | standard |
| M05 Sensors | Mouth video plus single microphone | Camera plus microphone | – | standard |
| M06 Processing and decoding | Clean/Noisy/Mixed tokens per 0.4 s, as prompt text | Reliability weighting inside the recogniser (12 of 237) (12) | 7.9% WER, corrupted LRS2 [[2]](#ref-2) | standard |
| M07 Lexicon and LM | LLM composes separate ASR and VSR 5-best lists | LLM corrects one N-best list (3 of 237) (3) | 7.9% WER, corrupted LRS2 [[2]](#ref-2) | ahead |
| M08 Output | Word sequence | Word sequence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Dataset transcripts | Dataset transcripts | – | standard |
| M12 Evaluation | WER per noise type, no run spread, no end-to-end AVSR baseline | WER on LRS2 or LRS3 with added noise | – | standard |
| M13 Device and cost | Two beam searches plus LLM; latency not measured | Often not reported | – | not reported |

## Where the claims outrun the evidence

- No matched end-to-end robust AVSR baseline. The paper adopts the CAV2vec corruption protocol (Sec. 5.1) [[9]](#ref-9) but compares only with Whisper and LLM correctors; CAV-MoHAVE trained on the same data reaches 13.6% (LRS2) and 4.0% (LRS3) against 13.2% and 10.5% [[2]](#ref-2). Against the audio-only corrector, the abstract's "up to 57.7%" (Table 3b) is 52.7%<!--calc-->.
- The correction baselines saw only SNR ≥ 0 dB audio in training (Appendix B.3); the authors state it and report that same-data training made them worse by up to 5 points, so the 10-point gap survives.
- Sec. 5.4 reports wins in three of four MuAViC languages; Table 13 shows DualHyp worse than Whisper in five of eight. The authors attribute this to the ASR-VSR gap (Appendix D.3), which limits the multilingual claim of Sec. 1 to languages with a usable VSR model.

## What the field needs next

- M07: compose a matched end-to-end robust AVSR head with an independent VSR head, against that head alone, over repeated runs.
- M06: test reliability tokens on corruption outside the training generator (real occlusion, recorded noise) and against numeric scores.
- M13: report latency of two beam searches at beam 50 plus LLM decoding, which the authors concede is slower than one end-to-end model (Limitations).

## Questions for the authors

- For LRS2, was BRAVEn-large fine-tuned on LRS2 or used as trained on LRS3?
- How much does WER vary across seeds and across the random padding of short hypothesis lists?
- Why was CAV2vec, whose protocol the paper follows, not an end-to-end baseline?

## Appendix: literature search

- M07, topic "avsr-separate-recognizer-hypothesis-composition". Inclusion rule: AVSR and lip-reading decoders whose study record names audio-visual speech recognition (349 unique studies by pattern match on the study record, 119 slot-filled in M07 across the collection; target, 24 non-decoders and 3 duplicate records excluded; 321 included), each labelled by its use-time second pass (none or external language model; LLM correction of one recogniser N-best list; decision-level fusion of separate recognisers; LLM composition of separate audio and visual N-best lists). Dated against 2025-10: 237 prior, 38 [concurrent], 25 [later], 21 date unresolved. Design labels: LLM correction of one N-best list 3 of 237 prior (UADF [[3]](#ref-3), LipGER [[4]](#ref-4), AVGER [[5]](#ref-5), all read); LLM composition of separate audio and visual lists 0 of 237; the other 234 name no LLM correction (keyword absence)<!--calc-->. Recall check over the whole collection: an LLM-near-N-best phrase search returned the target, its dissertation version and one unrelated VSR paper; LISA [[8]](#ref-8) is found through its own wording and read. Known-item recall 1.0 (3 of 3). Read: [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[8]](#ref-8), [[7]](#ref-7), [[9]](#ref-9), [[2]](#ref-2).
- M06, topic "avsr-time-resolved-modality-reliability". Inclusion rule: same population (349 unique studies by pattern match), labelled by whether the system estimates each stream's reliability over time at use time and uses it to guide fusion, and whether the estimate is passed to an LLM as text; fixed or oracle weights and related-work mentions do not count. All 21 prior keyword matches were read at the matching passage: 12 use-time reliability estimates, 7 mentions or fixed weights, 2 non-decoders; reliability passed to an LLM 0 of 237 prior. Known-item recall 1.0 (2 of 2). Read: [[6]](#ref-6), [[7]](#ref-7), [[2]](#ref-2).
- Target versions: arXiv v1 (15 Oct 2025) is the fixed version; v2, the Findings version, leaves the headline numbers unchanged and adds the ROVER and audio-only RelPrompt rows cited above.

## References

Numbered by first citation. BibTeX in the same order and keys: [two-heads-are-better-than-one-audio-visual-speech-error-correction-with-dual-hypotheses.bib](two-heads-are-better-than-one-audio-visual-speech-error-correction-with-dual-hypotheses.bib).

1. <a id="ref-1"></a>Kim, S., Jang, K., Cho, S., Chung, J. S., Kim, H., Yun, S. “Two Heads Are Better Than One: Audio-Visual Speech Error Correction with Dual Hypotheses.” *Findings of the Association for Computational Linguistics: ACL 2026*, 2026. doi:[10.18653/v1/2026.findings-acl.26](https://doi.org/10.18653/v1/2026.findings-acl.26). arXiv:[2510.13281](https://arxiv.org/abs/2510.13281). Values from arXiv v1 (15 Oct 2025); v2 is the Findings version. [wiki: arxiv-2510-13281-twoheads](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-13281-twoheads/article.md) [wiki: arxiv-2510.13281](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.13281/article.md)
2. <a id="ref-2"></a>Kim, S. “Scalable Frameworks for Real-World Audio-Visual Speech Recognition.” *PhD dissertation, KAIST (arXiv preprint)*, 2025. arXiv:[2512.14083](https://arxiv.org/abs/2512.14083). Dissertation of the target's first author; Tables 6.2 and 6.3. [concurrent] [wiki: arxiv-2512.14083](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.14083/article.md) [wiki: arxiv-2512.14083-scalableavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.14083-scalableavsr/article.md)
3. <a id="ref-3"></a>Chen, C., Li, R., Hu, Y., Siniscalchi, S. M., Chen, P., Chng, E. S., et al. “It's Never Too Late: Fusing Acoustic Information into Large Language Models for Automatic Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2402.05457](https://arxiv.org/abs/2402.05457). Prior. [wiki: arxiv-2402.05457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.05457/article.md)
4. <a id="ref-4"></a>Ghosh, S., Kumar, S., Seth, A., Chiniya, P., Tyagi, U., Duraiswami, R., et al. “LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition.” *Interspeech*, 2024, 1920–1924. doi:[10.21437/interspeech.2024-1918](https://doi.org/10.21437/interspeech.2024-1918). Prior. [wiki: in24-lipger](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-lipger/article.md) [wiki: isca-ghosh24b-lipger](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghosh24b-lipger/article.md) [wiki: isca-ghosh24b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghosh24b_interspeech/article.md)
5. <a id="ref-5"></a>Liu, R., Yuan, H., Gao, G., Li, H. “Listening and Seeing Again: Generative Error Correction for Audio-Visual Speech Recognition.” *Information Fusion*, 2025, 120, 103077. doi:[10.1016/j.inffus.2025.103077](https://doi.org/10.1016/j.inffus.2025.103077). arXiv:[2501.04038](https://arxiv.org/abs/2501.04038). Prior. [wiki: arxiv-2501.04038](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04038/article.md)
6. <a id="ref-6"></a>Hong, J., Kim, M., Choi, J., Ro, Y. M. “Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18783–18794. doi:[10.1109/CVPR52729.2023.01801](https://doi.org/10.1109/CVPR52729.2023.01801). arXiv:[2303.08536](https://arxiv.org/abs/2303.08536). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/watch-or-listen-robust-audio-visual-speech-recognition-with-visual-corruption-modeling) [wiki: arxiv-2303.08536](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.08536/article.md) [wiki: cvf-hong23-avrelscore](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-avrelscore/article.md) [wiki: cvf-hong23-watchlisten](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-watchlisten/article.md) [wiki: cvf-hong23-wol](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-wol/article.md) [wiki: doi-10.1109-cvpr52729.2023.01801](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-cvpr52729.2023.01801/article.md)
7. <a id="ref-7"></a>Yu, W., Zeiler, S., Kolossa, D. “Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition.” *Sensors*, 2022, 22(15), 5501. doi:[10.3390/s22155501](https://doi.org/10.3390/s22155501). Prior. [wiki: doi-10.3390-s22155501](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22155501/article.md) [wiki: pmc-9370936-reliability-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9370936-reliability-avsr/article.md)
8. <a id="ref-8"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). Prior; outside the AVSR population (EMG). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
9. <a id="ref-9"></a>Kim, S., Cho, S., Bae, S., Jang, K., Yun, S. “Multi-Task Corrupted Prediction for Learning Robust Audio-Visual Speech Representation.” *International Conference on Learning Representations (ICLR)*, 2025. arXiv:[2504.18539](https://arxiv.org/abs/2504.18539). Prior; the target adopts its corruption protocol. [wiki: arxiv-2504.18539](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.18539/article.md)
