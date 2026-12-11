# VisG AV-HuBERT: Viseme-Guided AV-HuBERT

Aristeidis Papadopoulos, Rishabh Jain, Naomi Harte. Pattern Recognition, ICPR 2026, LNCS 16812, pp. 667-682, 2026. [doi:10.1007/978-3-032-31335-5_45](https://doi.org/10.1007/978-3-032-31335-5_45) [arXiv:2604.00982](https://arxiv.org/abs/2604.00982)

## Verdict

On the LRS3 noisy benchmark of four noise types at five SNRs, VisG AV-HuBERT Large [[1]](#ref-1) averages 5.49% WER (clean 1.38%) <!--calc-->, against 5.8% published for AV-HuBERT Large [[2]](#ref-2) and 4.2% for the best earlier system on an AV-HuBERT encoder [[3]](#ref-3), which remains the best reported value today: below the best at publication and now. The one changed component, a frame-level viseme CTC head on the audio-visual encoder (M02), is standard: viseme-target AV-HuBERT fine-tuning [[4]](#ref-4), an auxiliary viseme classifier [[5]](#ref-5) and the same lab's articulatory loss on the AVSR visual stream [[6]](#ref-6) predate it. The headline 51.4% relative gain at -10 dB speech noise belongs to the noise recipe, not the viseme head: the authors' baseline retrained with the new recipe reaches 6.29% in that cell, better than VisG's 6.60% (Table 7). With the recipe matched, the viseme head moves average noisy WER by 4% relative for Large and not at all for Base, with one trained model per side <!--calc-->.

## Against the field, component by component

### M02 Training-only supervision: viseme CTC head on the audio-visual encoder

**Usual approach:** 233 of 237 earlier AVSR decoders train on the text loss alone, with no articulatory target on the encoder or visual stream (Appendix). VisG adds a 14-class viseme CTC head to the fused encoder output (Sec. 3.2).

**State of the art:** Training-only video targets on the same AV-HuBERT Large backbone reached 4.9% average noisy WER in 2024 [[7]](#ref-7); VisG Large is 0.6 points behind at 5.49% <!--calc-->.

Of the four exceptions, three carry the target group's action-unit loss, which regresses lip action units from the visual stream jointly with the character loss and gave 7% to 30% improvements depending on noise level [[6]](#ref-6); the target cites that paper only for its sentence-complexity analysis (Sec. 6.2). The fourth fine-tunes AV-HuBERT's visual stream on viseme sequences for an AVSR model, cutting Persian AVSR WER from 45.12% to 42.63% [[4]](#ref-4). In word-level lip reading an auxiliary viseme classifier added 0.4% accuracy [[5]](#ref-5). Sec. 2.2's statement that earlier multi-task AVSR "again supervises only word/character outputs" is true of the works it names, not of the field. What is new is the placement, a joint viseme loss on the fused encoder, which none of the 237 earlier and 40 [concurrent] AVSR decoders use (Appendix). The first author's probing study had shown that AV-HuBERT already encodes visemes [[8]](#ref-8), so a small marginal effect is unsurprising. Verdict: standard, a recombination of read priors with a matched-recipe effect below plausible training spread.

### M03 Training: noise-augmentation recipe

**Usual approach:** AV-HuBERT fine-tuning mixes noise at 0 dB with probability 0.25 [[2]](#ref-2); VisG uses 0.3 at -2.5 dB for both sizes (Sec. 4.2).

**State of the art:** MoHAVE with cross-modal-attention training, 4.2% average noisy WER (2025) [[3]](#ref-3).

This change carries the headline. The Table 3 baseline keeps the original recipe and scores 13.59% at -10 dB speech noise (Large); retrained with VisG's recipe (Table 7) it scores 6.29%, a 54% relative cut from the recipe alone <!--calc-->. Over the 20 noisy cells the matched Large baseline averages 5.72% and VisG 5.49%, with VisG better in 11 cells and worse in 9; for Base the averages are 10.29% and 10.27% <!--calc-->. The authors concede that the gains come from "optimized training hyperparameters and targeted viseme guidance, rather than the auxiliary task alone" (Sec. 9.1); the abstract and Sec. 5 still credit the speech-noise gain to visual articulatory cues. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Fine-tuning noise-pretrained AV-HuBERT Base (30 h) and Large (433 h) on LRS3 | Fine-tuning a self-supervised audio-visual encoder | – | standard |
| M02 Training-only supervision | Frame-level viseme CTC head on the fused encoder | No articulatory training target, 233 of 237 earlier AVSR decoders (233) | [[7]](#ref-7) 4.9% average noisy WER, training-only video targets on AV-HuBERT Large (2024) | standard |
| M03 Training and adaptation | Noise probability 0.3 at -2.5 dB instead of 0.25 at 0 dB | AV-HuBERT noise recipe [[2]](#ref-2) | [[3]](#ref-3) 4.2% average noisy WER on an AV-HuBERT encoder (2025) | standard |
| M04 Use-time action | Voiced speech, face visible | Voiced speech | – | standard |
| M05 Sensors | Microphone and face video, LRS3 and LRS2 | Camera plus microphone | – | standard |
| M06 Processing and decoding | AV-HuBERT encoder with Transformer decoder | Self-supervised encoder with attention decoder | – | standard |
| M07 Lexicon and LM | No language model, beam 50 (released configuration) | Varies | – | standard |
| M08 Output | 1,000 unigram subwords | Subword units | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | LRS3 and LRS2 transcripts; viseme labels from forced alignment | Corpus transcripts | – | standard |
| M12 Evaluation | Four noise types at five SNRs on LRS3; per-utterance paired t-tests | Stated-SNR additive noise, one value per condition | [[3]](#ref-3) 4.2% average noisy WER (2025) | standard |
| M13 Device and cost | 162M (Base) and 484M (Large) parameters | Reported parameter count | – | standard |

## Where the claims outrun the evidence

- The 51.4% WER and 58.0% CER reductions (Sec. 5, Sec. 9.4) compare models trained with different noise recipes; the matched Table 7 has no significance markers and no clean row.
- The paired t-tests run per utterance over one trained model per side, without multiplicity correction (Sec. 5); they capture test-set, not training, variation. Retraining the Large baseline with the new recipe moves Babble at -10 dB from 30.00% to 33.26%, more than most VisG gains.
- Sec. 9.1 reports a 22% relative gain for Large at -10 dB speech noise on LRS2; Table 6 gives 27.1% to 24.13%, an 11% cut, and 22% fits the Base row (39.89% to 31.09%) <!--calc-->.
- The re-evaluated AV-HuBERT Large scores 13.59% at -10 dB speech noise against 11.4% in the original paper [[2]](#ref-2): the test-noise mixing differs from the published protocol.

## What the field needs next

- M02: the viseme head against a matched-recipe baseline over several training seeds, with clean and noisy rows, so that a 4% relative change can be told from training noise.
- M02: the head against a phoneme head and a viseme-only visual stage [[4]](#ref-4), to test whether the many-to-one viseme map adds anything beyond a phonetic target.
- M03: noise recipes reported as part of the method in AVSR comparisons; here a recipe change alone halves the hardest speech-noise cell.

## Questions for the authors

- What are the clean WERs and paired tests for the Table 7 matched-recipe models?
- Which data selected α, the noise recipe and the checkpoint?
- Which seed generated the LRS2 babble and speech-noise files, and how many utterances enter each condition?

## Appendix: literature search

- Dating and population: target first public 2026-04 (arXiv:2604.00982 v1); prior before 2025-10, [concurrent] 2025-10 to 2026-10. One population for every slot: AVSR decoders named in the title or study summary, with surveys, datasets, perception studies and non-decoders removed and versions merged, AV-HuBERT (arXiv:2201.02184) added after the title filter missed it, target excluded: 281 unique studies (237 prior, 40 [concurrent], 4 date unresolved). Same-group priors: [[6]](#ref-6) and two further action-unit-loss decoders (arXiv:2005.09297, arXiv:2012.07467); [[8]](#ref-8). Known-item recall over the AVSR decoders the target cites: 1.0 (9 of 9, one added after the filter).
- M02, avsr-visual-stream-auxiliary-supervision (topic table, appended). Inclusion rule: decoders of the population classified by a training-only articulatory target on the encoder or visual stream besides the text loss (viseme or phoneme class targets as auxiliary, multi-task or CTC losses; action-unit or landmark regression); self-supervised cluster targets in pre-training, phonemes or visemes as the main output, action units as input features and landmarks used for cropping excluded; every prior and [concurrent] keyword match read at the matching passage. Counts: 31 unique studies slot-filled for M02; the topic table holds 349 unique AVSR studies (pattern match). Prior (237): action-unit auxiliary loss 3 (all same group), viseme-target fine-tuning of the visual stream 1, phoneme or viseme auxiliary loss on a fused encoder 0; usual design, no articulatory target, 233 of 237 (pattern match, every match read). [Concurrent] (40): 0. Whole collection (7,388 unique studies, all signal types), viseme near auxiliary, multi-task, CTC or loss wording: 19 matches (13 prior, 5 [concurrent], 1 date unresolved), all classified; prior viseme training targets in [[4]](#ref-4) and [[5]](#ref-5); [concurrent] ones only in visual-only lip reading. Read in full: [[6]](#ref-6), [[4]](#ref-4), [[5]](#ref-5), [[8]](#ref-8), [[2]](#ref-2) (prior); [[7]](#ref-7), [[3]](#ref-3) (state of the art). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [visg-av-hubert-viseme-guided-av-hubert.bib](visg-av-hubert-viseme-guided-av-hubert.bib).

1. <a id="ref-1"></a>Papadopoulos, A., Jain, R., Harte, N. “VisG AV-HuBERT: Viseme-Guided AV-HuBERT.” *Pattern Recognition. ICPR 2026, Lecture Notes in Computer Science, vol. 16812*, 2026, 667-682. doi:[10.1007/978-3-032-31335-5_45](https://doi.org/10.1007/978-3-032-31335-5_45). arXiv:[2604.00982](https://arxiv.org/abs/2604.00982). Target; first public as arXiv:2604.00982 v1 (2026-04). [wiki: arxiv-2604-00982-visg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604-00982-visg/article.md) [wiki: arxiv-2604.00982](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.00982/article.md) [wiki: arxiv-2604.00982-visg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.00982-visg/article.md)
2. <a id="ref-2"></a>Shi, B., Hsu, W., Mohamed, A. “Robust Self-Supervised Audio-Visual Speech Recognition.” *Interspeech 2022*, 2022, 2118-2122. doi:[10.21437/Interspeech.2022-99](https://doi.org/10.21437/Interspeech.2022-99). arXiv:[2201.01763](https://arxiv.org/abs/2201.01763). Prior; the AV-HuBERT noise recipe and noisy benchmark the target follows. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-self-supervised-audio-visual-speech-recognition) [wiki: isca-shi22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22_interspeech/article.md) [wiki: arxiv-2201.01763](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.01763/article.md) [wiki: isca-shi22-robustav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22-robustav/article.md)
3. <a id="ref-3"></a>Kim, S., Jang, K., Bae, S., Cho, S., Yun, S. “MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition.” *Proceedings of the 42nd International Conference on Machine Learning (ICML 2025), PMLR 267*, 2025. arXiv:[2502.10447](https://arxiv.org/abs/2502.10447). Prior; best average noisy WER on the LRS3 benchmark with an AV-HuBERT encoder. [wiki: arxiv-2502.10447](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.10447/article.md)
4. <a id="ref-4"></a>Peymanfard, J., Saeedi, V., Mohammadi, M. R., Zeinali, H., Mozayani, N. “Leveraging Visemes for Better Visual Speech Representation and Lip Reading.” *arXiv preprint*, 2023. arXiv:[2307.10157](https://arxiv.org/abs/2307.10157). Prior; viseme-target fine-tuning of AV-HuBERT for lip reading and AVSR. [wiki: arxiv-2307.10157](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.10157/article.md)
5. <a id="ref-5"></a>Hao, B., Zhou, D., Li, X., Zhang, X., Xie, L., Wu, J., et al. “LipGen: Viseme-Guided Lip Video Generation for Enhancing Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10889163](https://doi.org/10.1109/ICASSP49660.2025.10889163). arXiv:[2501.04204](https://arxiv.org/abs/2501.04204). Prior; auxiliary viseme classification in word-level lip reading. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipgen-viseme-guided-lip-video-generation-for-enhancing-visual-speech-recognition) [wiki: arxiv-2501.04204](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04204/article.md)
6. <a id="ref-6"></a>Sterpu, G., Saam, C., Harte, N. “How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2020, 28, 1052-1064. doi:[10.1109/TASLP.2020.2980436](https://doi.org/10.1109/TASLP.2020.2980436). arXiv:[2004.08250](https://arxiv.org/abs/2004.08250). Prior, same group; auxiliary action-unit loss on the AVSR visual stream. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/how-to-teach-dnns-to-pay-attention-to-the-visual-modality-in-speech-recognition) [wiki: arxiv-2004.08250](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2004.08250/article.md)
7. <a id="ref-7"></a>Kim, S., Jang, K., Bae, S., Kim, H., Yun, S. “Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition.” *2024 IEEE Spoken Language Technology Workshop (SLT)*, 2024, 447-454. doi:[10.1109/SLT61566.2024.10832305](https://doi.org/10.1109/SLT61566.2024.10832305). arXiv:[2407.03563](https://arxiv.org/abs/2407.03563). Prior; training-only video temporal-dynamics targets on AV-HuBERT Large, same noisy benchmark. [wiki: arxiv-2407.03563](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.03563/article.md)
8. <a id="ref-8"></a>Papadopoulos, A., Harte, N. “Interpreting the Role of Visemes in Audio-Visual Speech Recognition.” *2025 IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2025, 1-8. doi:[10.1109/ASRU65441.2025.11434749](https://doi.org/10.1109/ASRU65441.2025.11434749). arXiv:[2509.16023](https://arxiv.org/abs/2509.16023). Prior, same first author; probing of viseme information in AV-HuBERT. [wiki: arxiv-2509-16023-visemes](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509-16023-visemes/article.md)
