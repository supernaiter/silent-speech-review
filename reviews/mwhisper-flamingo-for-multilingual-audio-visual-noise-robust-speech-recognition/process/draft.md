# mWhisper-Flamingo for Multilingual Audio-Visual Noise-Robust Speech Recognition

Andrew Rouditchenko, Samuel Thomas, Hilde Kuehne, Rogerio Feris, James Glass. IEEE Signal Processing Letters, 2025. [doi:10.1109/LSP.2025.3569210](https://doi.org/10.1109/LSP.2025.3569210) [arXiv:2502.01547](https://arxiv.org/abs/2502.01547)

## Verdict

On clean MuAViC, the paper's [[1]](#ref-1) 20.4% average word error rate (WER) over the eight non-English languages was a new best for audio-visual models fine-tuned on the corpus's 1,141 hours, against 26.4% for XLAVS-R 2B [[2]](#ref-2), and no later study reports lower (Appendix; the [concurrent] MoHAVE reports 29.2% [[3]](#ref-3)); in babble from the same corpus at 0 dB it stands below that prior, 34.6% against 24.5% over Spanish, French, Italian and Portuguese (Table A2) <!--calc-->. The one changed component, training (M03), is ahead: none of 20 earlier multilingual lip-reading and audio-visual recognizers initialises from Whisper (Appendix), and that initialisation carries the clean result, since audio-only fine-tuned Whisper reaches 20.1% (Table I, §III-B), as the authors say. Their own decoder modality dropout cuts noisy WER from 44.6% to 36.6% (Table III), shown only for the small model on five languages. The strongest overreach is the "noise-robust" framing: all noisy comparisons are against audio-only Whisper (Table II, Fig. 2), none against XLAVS-R, whose published noisy numbers are lower. Gains "on all languages" in noise fail for Arabic (Table II).

## Against the field, component by component

### M03 Training: Whisper initialisation and decoder modality dropout

**Usual approach:** Of 20 earlier multilingual lip-reading and audio-visual recognition studies with source text, 15 start from no pretrained audio model, one from a self-supervised audio model (XLAVS-R [[2]](#ref-2)), and four use Whisper only to label data or identify the language, such as Yeo et al. [[4]](#ref-4) and Fast Conformer [[5]](#ref-5); none initialises from Whisper (Appendix). Three of the 20 use modality dropout, all before fusion into one encoder: AV-HuBERT [[6]](#ref-6), XLAVS-R and Fast Conformer (Appendix). mWhisper-Flamingo fine-tunes Whisper and zeroes the audio or video stream at the decoder's separate cross-attention layers (§II).

**State of the art:** This paper (2025), 20.4% clean (Table I); the [concurrent] MoHAVE-Large (2025) reports 29.2% [[3]](#ref-3). In 0 dB multilingual babble, XLAVS-R 2B (2024) reports 23.9, 23.5, 24.6 and 26.1% on Spanish, French, Italian and Portuguese [[2]](#ref-2) and MoHAVE about 21% on average [[3]](#ref-3) <!--calc-->, against 32.2, 30.7, 37.0 and 38.6% here (Table A2).

The clean lead over XLAVS-R 2B is 6.0 points, 23% relative <!--calc-->, on the same fine-tuning videos and test sets. It comes from initialisation, not vision. Whisper medium zero-shot already beats XLAVS-R 2B, 22.9% against 26.4% (§III-B), and adding video moves clean WER from 20.1% to 20.4% (Table I). The sides are not label-matched: Whisper brings 680k hours of transcribed audio (§I), XLAVS-R 436K hours of unlabelled audio [[2]](#ref-2). It is ahead by result on the matched task, data and test; earlier multilingual systems use Whisper only as a labeller or a baseline [[4]](#ref-4), [[5]](#ref-5). The closest prior design is the same group's Whisper-Flamingo, with English input only [[7]](#ref-7).

Decoder modality dropout is the paper's own contribution. Without it, the fine-tunable model scores 44.6%, the same as audio-only Whisper at 44.4%, so the decoder ignores the video; training half the time on video-only inputs gives 36.6% (Table III), 18% relative <!--calc-->. Audio-only dropout, the fine-tuning recipe of XLAVS-R (50% audio-visual, 50% audio-only [[2]](#ref-2)), gives no gain here (44.6%, Table III), which the authors trace to Whisper's first-stage audio fine-tuning (§III-D). Alone it would be standard: a new placement of a common device, shown on one model size and five of nine languages (§III-D).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced TED speech, 9 languages | Voiced speech | – | standard |
| M02 Training-only supervision | Native-script transcripts | Text labels | – | standard |
| M03 Training and adaptation | Whisper initialised; decoder modality dropout | No pretrained audio initialisation; of 20 prior (15) | This paper, 20.4% clean; [[2]](#ref-2) 26.4% before | ahead |
| M04 Use-time action | Voiced speech, added noise | Voiced speech | – | standard |
| M05 Sensors | Lip crops; log-Mel audio | Camera plus microphone | – | standard |
| M06 Processing and decoding | Gated decoder cross-attention; multilingual AV-HuBERT | Early fusion into one encoder | – | standard |
| M07 Lexicon and LM | No external language model | Neural LM or none | – | standard |
| M08 Output | One model, 9 languages | One multilingual model | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | MuAViC test splits | Public split | – | standard |
| M12 Evaluation | One run each; ablation on 5 languages | One run | – | standard |
| M13 Device and cost | 651M / 1.39B parameters; 4 GPUs | Cost often reported | – | standard |

## Where the claims outrun the evidence

- **Noise robustness against the field.** XLAVS-R published noisy MuAViC results [[2]](#ref-2); on the four languages both report, its 2B model averages 24.5% and its 300M model 28.8%, against 34.6% here <!--calc-->. Both use MuAViC babble, but XLAVS-R also trains on it, while mWhisper-Flamingo trains on MUSAN babble and English LRS3 speech (§III-A); the training noise is the likelier cause of the gap <!--calc-->. The mixtures are not shown to be identical.
- **"All languages."** For Arabic with the small models the relative change is -0.8% (Table II, §III-C), and Arabic WER is near 100% for every system.
- **Hours in Table I.** Whisper-based rows list no training hours, hiding 680k hours of transcribed audio (§I); Fast Conformer is listed at 1,141 hours, but its multilingual model trains on 3,735 hours including generated English transcriptions [[5]](#ref-5).
- **Dropout settings chosen on the reported table.** The probabilities are the best Table III result (§II), and the table does not say whether it reports validation or test data. This leaves the 44.6% to 36.6% gap intact but not the choice of 36.6% over 36.9% (§III-D).

## What the field needs next

- M03: the dropout ablation on the medium model and all eight non-English languages, and video-only dropout in an early-fusion model such as XLAVS-R, to separate placement from the share of video-only training.
- M12: a shared noisy MuAViC protocol with released mixtures, scoring XLAVS-R, MoHAVE and mWhisper-Flamingo at the same SNR with equal training noise.
- M03: a label-matched comparison of Whisper-initialised and self-supervised-audio-initialised audio-visual models with the same fine-tuning data and noise.

## Questions for the authors

- Is Table III computed on the validation or the test split?
- How was the "Babble (MuAViC)" noise of Tables A1 and A2 built, and is it the mixture XLAVS-R used?
- How does the model score when trained with MuAViC babble instead of MUSAN babble and LRS3 speech?
- Does the medium model without decoder modality dropout also ignore the video?

## Appendix: literature search

- Setting: multilingual lip-reading and audio-visual recognizers with text output that share or transfer a model across two or more languages, the population of the multilingual run-spread topic table (172 studies merged by real title, one decision each), re-dated against 2025-02 (prior before 2024-08, [concurrent] 2024-08 to 2025-08, [later] after 2025-08; no study changes bin), plus Li et al. (ASRU 2023), reference 48 of the target, which the collection lacks. Prior 25 (20 with source text), [concurrent] 6 including the target, [later] 1, excluded 142. English-only systems the target cites are excluded by the setting rule; Whisper-Flamingo [[7]](#ref-7) is named separately as the same group's English-input prior.
- M03, pretrained-asr-initialisation-multilingual-avsr (new topic). Inclusion rule: each prior study with source text labelled, from keyword matches read at the matching passage, by how its recognizer is initialised and by whether and where training withholds a whole modality. 1,526 unique studies slot-filled in M03 across the collection; 95 unique studies matched the population keywords. Prior 20 with source text: Whisper initialisation 0; self-supervised audio initialisation 1 (XLAVS-R); Whisper for labels or language identification only 4; other designs 15 (confirmed). Modality dropout: before fusion into one encoder 3; at the decoder's cross-attention 0; not stated 17 (confirmed). Earlier clean eight-language MuAViC audio-visual results: 3 studies (MuAViC, Intuitive Multilingual [[8]](#ref-8), XLAVS-R); best XLAVS-R 2B 26.4%. Whole-collection keyword search (Whisper with multilingual and lip or audio-visual terms): 154 studies, 0 of them first public before 2024-08 with a Whisper-initialised multilingual lip-based recognizer. Read: [[2]](#ref-2), [[5]](#ref-5), [[4]](#ref-4), [[7]](#ref-7), [[6]](#ref-6) (prior); [[3]](#ref-3) ([concurrent]). Known-item recall 1.0 (9 of 9 decoders the target cites that the collection holds).

## References

Numbered by first citation. BibTeX in the same order and keys: [mwhisper-flamingo-for-multilingual-audio-visual-noise-robust-speech-recognition.bib](mwhisper-flamingo-for-multilingual-audio-visual-noise-robust-speech-recognition.bib).

1. <a id="ref-1"></a>Rouditchenko, A., Thomas, S., Kuehne, H., Feris, R., Glass, J. “mWhisper-Flamingo for Multilingual Audio-Visual Noise-Robust Speech Recognition.” *IEEE Signal Processing Letters*, 2025, 32, 2144-2148. doi:[10.1109/LSP.2025.3569210](https://doi.org/10.1109/LSP.2025.3569210). arXiv:[2502.01547](https://arxiv.org/abs/2502.01547). Target. [wiki: arxiv-2502.01547](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.01547/article.md)
2. <a id="ref-2"></a>Han, H., Anwar, M., Pino, J., Hsu, W., Carpuat, M., Shi, B., et al. “XLAVS-R: Cross-Lingual Audio-Visual Speech Representation Learning for Noise-Robust Speech Perception.” *Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2024, 12896-12911. doi:[10.18653/v1/2024.acl-long.697](https://doi.org/10.18653/v1/2024.acl-long.697). arXiv:[2403.14402](https://arxiv.org/abs/2403.14402). Prior; best earlier clean MuAViC result; published noisy MuAViC results. [wiki: arxiv-2403.14402](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.14402/article.md)
3. <a id="ref-3"></a>Kim, S., Jang, K., Bae, S., Cho, S., Yun, S. “MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition.” *Proceedings of the 42nd International Conference on Machine Learning (ICML)*, 2025. arXiv:[2502.10447](https://arxiv.org/abs/2502.10447). Concurrent; clean and noisy MuAViC results. [concurrent] [wiki: arxiv-2502.10447](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.10447/article.md)
4. <a id="ref-4"></a>Yeo, J. H., Kim, M., Watanabe, S., Ro, Y. M. “Visual Speech Recognition for Languages with Limited Labeled Data Using Automatic Labels from Whisper.” *ICASSP 2024 - 2024 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10471-10475. doi:[10.1109/ICASSP48485.2024.10446720](https://doi.org/10.1109/ICASSP48485.2024.10446720). arXiv:[2309.08535](https://arxiv.org/abs/2309.08535). Prior; Whisper as labeller only. [wiki: arxiv-2309.08535](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.08535/article.md)
5. <a id="ref-5"></a>Burchi, M., Puvvada, K. C., Balam, J., Ginsburg, B., Timofte, R. “Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer.” *ICASSP 2024 - 2024 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10211-10215. doi:[10.1109/ICASSP48485.2024.10445891](https://doi.org/10.1109/ICASSP48485.2024.10445891). arXiv:[2405.12983](https://arxiv.org/abs/2405.12983). Prior; early fusion with modality dropout; Whisper as labeller and baseline. [wiki: arxiv-2405.12983](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.12983/article.md)
6. <a id="ref-6"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). Prior; modality dropout before fusion. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
7. <a id="ref-7"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech 2024*, 2024. doi:[10.21437/Interspeech.2024-322](https://doi.org/10.21437/Interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Prior; same group; English audio-visual input. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md) [wiki: isca-rouditchenko24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24-whisperflamingo/article.md) [wiki: in24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-whisperflamingo/article.md)
8. <a id="ref-8"></a>Hong, J., Park, S. J., Ro, Y. M. “Intuitive Multilingual Audio-Visual Speech Recognition with a Single-Trained Model.” *Findings of the Association for Computational Linguistics: EMNLP 2023*, 2023, 4886-4890. doi:[10.18653/v1/2023.findings-emnlp.324](https://doi.org/10.18653/v1/2023.findings-emnlp.324). arXiv:[2310.14946](https://arxiv.org/abs/2310.14946). Prior; clean eight-language MuAViC result. [wiki: arxiv-2310.14946](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.14946/article.md)
