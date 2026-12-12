# Self-Supervised Adaptive AV Fusion Module for Pre-Trained ASR Models

Christopher Simic, Tobias Bocklet. ICASSP 2024. [doi:10.1109/ICASSP48485.2024.10448047](https://doi.org/10.1109/ICASSP48485.2024.10448047), [arXiv:2312.13873](https://arxiv.org/abs/2312.13873)

## Verdict

At publication the best system of this paper [[1]](#ref-1) reached 16.3% WER on LRS3 with babble at 0 dB, behind AV-HuBERT Large with 30 h of labels on the same mixtures (12.8%, Table 1; 7.3% under its own SNR definition [[2]](#ref-2)); today the best LRS3 result with MUSAN babble at 0 dB is 3.7% (AVGER [[3]](#ref-3), [later]), and the authors' own module retrained on 430 h reaches 4.7% [[4]](#ref-4) ([later]). The changed components are standard: a 13M audio-visual front-end that rewrites Whisper's log-mel input (M06), trained with Whisper frozen on its own clean-audio outputs instead of transcripts (M03, M02); visually guided enhancement before recognition [[5]](#ref-5), visual modules for a frozen recogniser [[6]](#ref-6), a mel generator trained through a frozen recogniser [[7]](#ref-7) and a front-end trained to reproduce a fixed recogniser's clean-speech outputs [[8]](#ref-8) all came earlier. The headline "average improvement of 8.3 %" averages per-cell relative changes; over the same 30 noisy cells mean WER is 21.0% against 20.3% for AV-HuBERT, and 20.7% against 17.7% for the larger pair<!--calc-->. The comparison is not label-matched and lacks an audio-only control.

## Against the field, component by component

### M03 Training: frozen Whisper behind a trained front-end, then joint fine-tuning

**Usual approach:** of 8 earlier AVSR designs reusing a recogniser pretrained on audio alone, 5 train it further with the visual stream, 1 keeps it frozen with modules inside it (AVFormer [[6]](#ref-6)) and 2 keep it frozen without trained visual modules; none keeps it frozen behind a module that rewrites its input (Appendix). The paper trains its 13M module with Whisper frozen (Sec. 3.1), then unfreezes Whisper.

**State of the art:** in 2025, 3.7% at MUSAN babble 0 dB on LRS3 (AVGER [[3]](#ref-3)); the authors' module with Whisper small, retrained with VoxCeleb2 and 430 h of LRS3, reaches 4.7% [[4]](#ref-4), against 16.3% here under the paper's own SNR definition.

The placement is new in AVSR reuse; the mechanism is not. Kim et al. [[7]](#ref-7) trained a video-to-mel generator through a pretrained recogniser kept frozen, and mimic loss [[8]](#ref-8) trained an audio-only front-end so that a fixed recogniser imitates its clean-speech outputs, the role of the paper's encoder and decoder losses. Recogniser outputs in place of transcripts (M02) were shown for lip reading by Afouras et al. [[9]](#ref-9). The frozen stage beats its own baseline (babble 0 dB: 49.0% to 28.6% for base.en, 31.9% to 22.9% for small.en, Table 1), but the authors concede that AV-HuBERT "shows significantly higher recognition rates" at low SNR without fine-tuning (Sec. 4). Verdict: standard.

### M06 Processing: cross-attention front-end that rewrites the log-mel input

**Usual approach:** none of the 8 earlier reuse designs feeds the recogniser an audio-visual rewrite of its input features (Appendix); visually guided enhancement ahead of recognition dates back to AE-MSR [[5]](#ref-5). Here video features query audio features in 12 cross-attention layers whose output has the log-mel shape (Sec. 3.1).

**State of the art:** 3.7% at MUSAN babble 0 dB on LRS3 (AVGER [[3]](#ref-3), 2025), correcting errors after the recogniser.

The module also sees the noisy log-mel and learns clean-speech outputs, as an audio-only front-end can [[8]](#ref-8); Table 1 has neither the module without video nor Whisper fine-tuned on the same noisy audio, so the lips' share of the gain is unmeasured. At 0 dB the larger system beats AV-HuBERT Large on sidespeaker (13.8% against 14.4%) and music+natural (4.9% against 6.5%) and loses on babble (16.3% against 12.8%, Table 1). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech (LRS3) | Voiced speech | – | standard |
| M02 Training-only supervision | Whisper's clean-audio outputs as targets; no transcripts | Transcript labels | – | standard |
| M03 Training and adaptation | Whisper frozen while a 13M front-end trains, then joint fine-tuning | Recogniser trained further with video (5) | [[3]](#ref-3) 3.7% (MUSAN babble, 0 dB) | standard |
| M04 Use-time action | Voiced speech, noisy audio with lip video | Voiced speech | – | standard |
| M05 Sensors | Microphone and lip-region video | Microphone and camera | – | standard |
| M06 Processing and decoding | Cross-attention front-end rewriting Whisper's log-mel input | Visual stream fused inside the recogniser | [[3]](#ref-3) 3.7% (MUSAN babble, 0 dB) | standard |
| M07 Lexicon and LM | Whisper decoder; beam and normalisation not stated | Decoding settings stated | – | not reported |
| M08 Output | English text | Text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | LRS3 test transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | WER, four noise types, -10 to 10 dB, relative averages | Additive-noise test without run spread | – | standard |
| M13 Device and cost | Parameter counts and training GPU-days | Parameter count | – | standard |

## Where the claims outrun the evidence

**The 8.3% average.** It is the mean of three category averages of per-cell relative changes, sidespeaker 11.2%, music+natural 22.4% and babble -8.8% (Sec. 4)<!--calc-->, so a 10 dB cell weighs as much as the -10 dB babble cell where the larger system is 39.5 points behind (100.9% against 61.4%, Table 1)<!--calc-->. On mean WER, "can keep up with" AV-HuBERT (Sec. 5) holds for the base pair (21.2% against 22.9%), not the larger pair (20.7% against 17.7%)<!--calc-->.

**Labels and pretraining.** AV-HuBERT is fine-tuned on 30 h (Sec. 3.2), while Whisper brings "enormous amounts of mostly clean speech data", to which the authors attribute its clean-audio lead (Sec. 4); the noisy comparison carries the same imbalance.

**SNR definition.** The authors state that ignoring pauses "leads to an relative SNR shift" (Sec. 3.2); AV-HuBERT Large 30 h gives 12.8% at babble 0 dB in Table 1 against 7.3% in its own paper [[2]](#ref-2), and the paper does not say how these rows were produced.

**Compute.** One A100 for 2.5 to 4.8 days is set against 32/64 V100 GPUs for AV-HuBERT pre-training (Sec. 3.2); Whisper's pretraining is left out; fine-tuning the public AV-HuBERT checkpoint is the fair cost.

## What the field needs next

- M06: the same module without video, and Whisper fine-tuned on the same noisy audio, to isolate the visual gain.
- M12: mean WER per noise type under AV-HuBERT's SNR definition, as the authors' later retraining [[4]](#ref-4) adopted.
- M03: the frozen front-end against fine-tuning the public AV-HuBERT checkpoint at equal labels and compute.

## Questions for the authors

- Were the AV-HuBERT rows of Table 1 decoded on your mixtures, and from which checkpoint?
- Which beam width and text normalisation produce Table 1, and how many runs stand behind each cell?
- What does the module reach when the video input is replaced by zeros?

## Appendix: literature search

**M03 avsr-pretrained-audio-recognizer-extension.** Inclusion rule: AVSR studies of one filtered population (349 unique studies pattern match naming audio-visual speech recognition in title or record text; 1,526 unique studies slot-filled for M03; surveys, corpora, datasets, benchmarks and perception studies excluded, leaving 314 without the target), dated against 2023-12: prior 165, [concurrent] 35, [later] 114. Each study is labelled by whether it reuses a recogniser pretrained on audio alone and where the trained visual module sits; a pretrained model named only in related work, used to transcribe data, or an audio-visual model pretrained from scratch is excluded. Prior studies with source text 124, without 41 (unclassified). Keyword matches in the main text of prior studies 23; excluded 18. Reuse designs 8 (7 in the population plus AVFormer [[6]](#ref-6), scene video): trained further with video 5; frozen with modules inside the recogniser 1; frozen without trained visual modules 2 (lattice rescoring, prompting with object words); frozen behind a front-end module that rewrites the input features 0. [Concurrent]: trained further 3, frozen with modules inside 1 (Whisper-Flamingo). [Later]: the same group's adapter extension [[4]](#ref-4) keeps this paper's front-end. Recall check: main text of 3,411 collection studies first public before 2023-06, two keyword sets (a frozen or fixed recogniser near visual terms; enhancement before a pretrained or off-the-shelf recogniser), 13 matches, 0 with the same design; one counterexample outside AVSR, lip-to-speech through a frozen recogniser [[7]](#ref-7). Counterexample outside the collection: audio-only mimic loss [[8]](#ref-8). Known-item recall 0.71 (5 of 7 AVSR works the target cites; AV-HuBERT and Auto-AVSR are outside the population and contain no reuse design); 0.67 for the seeds of the adapter extension [[4]](#ref-4). Read: [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[5]](#ref-5), [[2]](#ref-2) (prior); [[4]](#ref-4), [[3]](#ref-3) ([later]).

## References

Numbered by first citation. BibTeX in the same order and keys: [self-supervised-adaptive-av-fusion-module-for-pre-trained-asr-models.bib](self-supervised-adaptive-av-fusion-module-for-pre-trained-asr-models.bib).

1. <a id="ref-1"></a>Simic, C., Bocklet, T. “Self-Supervised Adaptive AV Fusion Module for Pre-Trained ASR Models.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 12787-12791. doi:[10.1109/ICASSP48485.2024.10448047](https://doi.org/10.1109/ICASSP48485.2024.10448047). arXiv:[2312.13873](https://arxiv.org/abs/2312.13873). Target. First public as arXiv:2312.13873v1 (21 Dec 2023). [wiki: arxiv-2312.13873](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.13873/article.md)
2. <a id="ref-2"></a>Shi, B., Hsu, W., Mohamed, A. “Robust Self-Supervised Audio-Visual Speech Recognition.” *Interspeech 2022*, 2022, 2118-2122. doi:[10.21437/Interspeech.2022-99](https://doi.org/10.21437/Interspeech.2022-99). arXiv:[2201.01763](https://arxiv.org/abs/2201.01763). Prior; cited by the target as [24]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-self-supervised-audio-visual-speech-recognition) [wiki: arxiv-2201.01763](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.01763/article.md) [wiki: isca-shi22-robustav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22-robustav/article.md)
3. <a id="ref-3"></a>Liu, R., Yuan, H., Gao, G., Li, H. “Listening and Seeing Again: Generative Error Correction for Audio-Visual Speech Recognition.” *Information Fusion*, 2025, 120, 103077. doi:[10.1016/j.inffus.2025.103077](https://doi.org/10.1016/j.inffus.2025.103077). arXiv:[2501.04038](https://arxiv.org/abs/2501.04038). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/listening-and-seeing-again-generative-error-correction-for-audio-visual-speech-recognition) [wiki: arxiv-2501.04038](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04038/article.md)
4. <a id="ref-4"></a>Simic, C., Riedhammer, K., Bocklet, T. “Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10889566](https://doi.org/10.1109/ICASSP49660.2025.10889566). arXiv:[2502.01709](https://arxiv.org/abs/2502.01709). Later; same group. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models) [wiki: arxiv-2502.01709](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.01709/article.md)
5. <a id="ref-5"></a>Xu, B., Lu, C., Guo, Y., Wang, J. “Discriminative Multi-Modality Speech Recognition.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2020, 14421-14430. doi:[10.1109/CVPR42600.2020.01444](https://doi.org/10.1109/CVPR42600.2020.01444). arXiv:[2005.05592](https://arxiv.org/abs/2005.05592). Prior; cited by the target as [18]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/discriminative-multi-modality-speech-recognition) [wiki: cvf-xu20-msr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-xu20-msr/article.md) [wiki: cvf-xu20-aemsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-xu20-aemsr/article.md)
6. <a id="ref-6"></a>Seo, P. H., Nagrani, A., Schmid, C. “AVFormer: Injecting Vision into Frozen Speech Models for Zero-Shot AV-ASR.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 22922-22931. doi:[10.1109/CVPR52729.2023.02195](https://doi.org/10.1109/CVPR52729.2023.02195). arXiv:[2303.16501](https://arxiv.org/abs/2303.16501). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/avformer-injecting-vision-into-frozen-speech-models-for-zero-shot-av-asr) [wiki: cvf-seo23-avformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-seo23-avformer/article.md)
7. <a id="ref-7"></a>Kim, M., Hong, J., Ro, Y. M. “Lip-to-Speech Synthesis in the Wild with Multi-Task Learning.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10095582](https://doi.org/10.1109/ICASSP49357.2023.10095582). arXiv:[2302.08841](https://arxiv.org/abs/2302.08841). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-to-speech-synthesis-in-the-wild-with-multi-task-learning) [wiki: arxiv-2302.08841](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.08841/article.md)
8. <a id="ref-8"></a>Bagchi, D., Plantinga, P., Stiff, A., Fosler-Lussier, E. “Spectral Feature Mapping with Mimic Loss for Robust Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018, 5609-5613. doi:[10.1109/ICASSP.2018.8462622](https://doi.org/10.1109/ICASSP.2018.8462622). arXiv:[1803.09816](https://arxiv.org/abs/1803.09816). Prior; audio only.
9. <a id="ref-9"></a>Afouras, T., Chung, J. S., Zisserman, A. “ASR is All You Need: Cross-Modal Distillation for Lip Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 2143-2147. doi:[10.1109/ICASSP40776.2020.9054253](https://doi.org/10.1109/ICASSP40776.2020.9054253). arXiv:[1911.12747](https://arxiv.org/abs/1911.12747). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/asr-is-all-you-need-cross-modal-distillation-for-lip-reading) [wiki: arxiv-1911.12747](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.12747/article.md)
