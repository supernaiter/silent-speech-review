# Self-Supervised Adaptive AV Fusion Module for Pre-Trained ASR Models

Christopher Simic, Tobias Bocklet. ICASSP 2024. [doi:10.1109/ICASSP48485.2024.10448047](https://doi.org/10.1109/ICASSP48485.2024.10448047), [arXiv:2312.13873](https://arxiv.org/abs/2312.13873)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech (LRS3) | Voiced speech |  | ● Standard |
| M02 Teacher signal | Whisper's clean-audio outputs as targets; no transcripts | Transcript labels |  | ● Standard |
| M03 Train / calibrate | Whisper frozen while a 13M front-end trains, then joint fine-tuning | Recogniser trained further with video | 5 of 8 | ● Standard |
| M04 Use-time act | Voiced speech, noisy audio with lip video | Voiced speech |  | ● Standard |
| M05 Sensing | Microphone and lip-region video | Microphone and camera |  | ● Standard |
| M06 Decoding | Cross-attention front-end rewriting Whisper's log-mel input | Visual stream fused inside the recogniser |  | ● Standard |
| M07 Runtime aids | Whisper decoder; beam and normalisation not stated | Decoding settings stated |  | ✕ Not reported |
| M08 Output | English text | Text |  | ● Standard |
| M09 Confirmation | None | None |  | – Not applicable |
| M10 Correction | None | None |  | – Not applicable |
| M11 Eval reference | LRS3 test transcripts | Corpus transcripts |  | ● Standard |
| M12 Evaluation | WER, four noise types, -10 to 10 dB, relative averages | Additive-noise test without run spread |  | ● Standard |
| M13 Hardware & limits | Parameter counts and training GPU-days | Parameter count |  | ● Standard |

</details>

## Verdict

At publication the best system of this paper [[1]](#ref-1) reached 16.3% WER on LRS3 with babble at 0 dB, behind the AV-HuBERT Large 30 h row of its own Table 1 on the same test inputs (12.8%); with 30 h of labels under AV-HuBERT's SNR definition the best earlier value is 6.36% (MSRL [[2]](#ref-2); 7.3% for AV-HuBERT itself [[3]](#ref-3)). With more labels the gap closed: the authors' module retrained with VoxCeleb2 and 430 h reaches 4.7% against 5.8% copied from AV-HuBERT's paper [[4]](#ref-4), and AVGER reaches 3.7% with LLM error correction on its own 270 h LRS3 re-split [[5]](#ref-5) (both [later]). The changed components are standard: a 13M audio-visual front-end rewriting Whisper's log-mel input (M06), trained with Whisper frozen on its clean-audio outputs instead of transcripts (M03, M02); enhancement guided by video [[6]](#ref-6), visual modules for a frozen recogniser [[7]](#ref-7), a mel generator trained through one [[8]](#ref-8) and a front-end reproducing a fixed recogniser's clean-speech outputs [[9]](#ref-9) came earlier. The headline "average improvement of 8.3 %" averages per-cell relative changes; pooled over both size pairs (15 noisy cells each) mean WER is 21.0% against 20.3% for AV-HuBERT, and 20.7% against 17.7% for the larger pair<!--calc-->. There is no audio-only control.

## Against the field, component by component

### M03 Training: frozen Whisper behind a trained front-end, then joint fine-tuning

**Usual approach:** of 8 earlier AVSR designs reusing a recogniser pretrained on audio alone, 5 train it further with the visual stream, 1 keeps it frozen with modules inside it (AVFormer [[7]](#ref-7)) and 2 keep it frozen without trained visual modules; none in AVSR keeps it frozen behind a module that rewrites its input (Appendix). The paper trains its 13M module with Whisper frozen (Sec. 3.1), then unfreezes Whisper.

**State of the art:** at 30 h of labels, 6.36% at MUSAN babble 0 dB (MSRL [[2]](#ref-2), 2022) against 16.3% here under the paper's own SNR definition; with 430 h the authors' own module reaches 4.7% [[4]](#ref-4) (2025).

Kim et al. [[8]](#ref-8) trained a video-to-mel generator through a frozen recogniser, and mimic loss [[9]](#ref-9) trained an audio-only front-end so a fixed recogniser imitates its clean-speech outputs, as the paper's encoder and decoder losses do. Recogniser outputs in place of transcripts (M02) were shown for lip reading [[10]](#ref-10) and for AVSR by Auto-AVSR [[11]](#ref-11), which the target cites. The frozen stage beats its baseline (babble 0 dB: 49.0% to 28.6%, base.en, Table 1), but the authors concede that AV-HuBERT "shows significantly higher recognition rates" at low SNR without fine-tuning (Sec. 4). Verdict: standard, not ahead by design: [[8]](#ref-8) already rewrites a frozen recogniser's input from video, only the joint audio-video input is new, and no matched result favours it.

### M06 Processing: cross-attention front-end that rewrites the log-mel input

**Usual approach:** none of the 8 earlier reuse designs feeds the recogniser an audio-visual rewrite of its input features (Appendix); visually guided enhancement ahead of recognition dates back to AE-MSR [[6]](#ref-6), and V-CAFE [[12]](#ref-12) already builds a noise-reduction mask for audio features from visual context, trained jointly with the recogniser. Here video queries audio in 12 cross-attention layers with log-mel-shaped output (Sec. 3.1).

**State of the art:** as for M03; AVGER [[5]](#ref-5) (2025) corrects errors after the recogniser instead.

The module also sees the noisy log-mel and learns clean-speech outputs, as an audio-only front-end can [[9]](#ref-9); Table 1 has neither the module without video nor Whisper fine-tuned on the noisy audio, so the lips' share is unmeasured. At 0 dB the larger system beats AV-HuBERT Large on sidespeaker (13.8% against 14.4%) and music+natural (4.9% against 6.5%) and loses on babble (16.3% against 12.8%, Table 1). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech (LRS3) | Voiced speech | – | standard |
| M02 Training-only supervision | Whisper's clean-audio outputs as targets; no transcripts | Transcript labels | – | standard |
| M03 Training and adaptation | Whisper frozen while a 13M front-end trains, then joint fine-tuning | Recogniser trained further with video (5) | [[2]](#ref-2) 6.36% at MUSAN babble 0 dB, 30 h labels | standard |
| M04 Use-time action | Voiced speech, noisy audio with lip video | Voiced speech | – | standard |
| M05 Sensors | Microphone and lip-region video | Microphone and camera | – | standard |
| M06 Processing and decoding | Cross-attention front-end rewriting Whisper's log-mel input | Visual stream fused inside the recogniser | [[2]](#ref-2) 6.36% at MUSAN babble 0 dB, 30 h labels | standard |
| M07 Lexicon and LM | Whisper decoder; beam and normalisation not stated | Decoding settings stated | – | not reported |
| M08 Output | English text | Text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | LRS3 test transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | WER, four noise types, -10 to 10 dB, relative averages | Additive-noise test without run spread | – | standard |
| M13 Device and cost | Parameter counts and training GPU-days | Parameter count | – | standard |

## Where the claims outrun the evidence

**The 8.3% average.** It matches the mean of three category averages of per-cell relative changes, sidespeaker 11.2%, music+natural 22.4% and babble -8.8% (Sec. 4)<!--calc-->, so a 10 dB cell weighs as much as the -10 dB babble cell where the larger system is 39.5 points behind (100.9% against 61.4%, Table 1)<!--calc-->. On mean WER, "can keep up with" AV-HuBERT (Sec. 5) holds for the base pair (21.2% against 22.9%), not the larger pair (20.7% against 17.7%)<!--calc-->.

**Labels and pretraining.** AV-HuBERT is fine-tuned on 30 h (Sec. 3.2); Whisper brings "enormous amounts of mostly clean speech data" (Sec. 4).

**SNR definition.** The authors state that ignoring pauses "leads to an relative SNR shift" (Sec. 3.2); AV-HuBERT Large 30 h gives 12.8% at babble 0 dB in Table 1 against 7.3% in its own paper [[3]](#ref-3), and the paper does not say how these rows were produced.

**Compute.** One A100 for 2.5 to 4.8 days is set against 32/64 V100 GPUs for AV-HuBERT pre-training (Sec. 3.2), leaving out Whisper's pretraining.

## What the field needs next

- M06: the same module without video, and Whisper fine-tuned on the same noisy audio, to isolate the visual gain.
- M12: mean WER per noise type under AV-HuBERT's noise and SNR recipe.
- M03: the frozen front-end against a fine-tuned public AV-HuBERT at equal labels and compute.

## Questions for the authors

- Were the AV-HuBERT rows of Table 1 decoded on your mixtures, and from which checkpoint?
- Which beam width and normalisation produce Table 1, and how many runs per cell?

## Appendix: literature search

**M03 avsr-pretrained-audio-recognizer-extension.** Inclusion rule: AVSR studies of one filtered population (349 unique studies pattern match naming audio-visual speech recognition in title or record text; 1,526 unique studies slot-filled for M03; surveys, corpora, datasets, benchmarks and perception studies excluded, leaving 314 without the target), dated against 2023-12: prior 165, [concurrent] 35, [later] 114. Each study is labelled by whether it reuses a recogniser pretrained on audio alone and where the trained visual module sits; a pretrained model named only in related work, used to transcribe data, or an audio-visual model pretrained from scratch is excluded. Prior studies with source text 124, without 41 (unclassified). Keyword matches in the main text of prior studies 23; excluded 18 (V-CAFE among them: audio-visual training from scratch, no audio-only recogniser reused). Reuse designs 8 (7 in the population plus AVFormer [[7]](#ref-7), scene video): trained further with video 5; frozen with modules inside the recogniser 1; frozen without trained visual modules 2 (lattice rescoring, prompting with object words); frozen behind a front-end module that rewrites the input features 0. [Concurrent]: trained further 3, frozen with modules inside 1 (Whisper-Flamingo). [Later]: the same group's adapter extension [[4]](#ref-4) keeps this paper's front-end. Recall check: main text of 3,411 collection studies first public before 2023-06, two keyword sets (a frozen or fixed recogniser near visual terms; enhancement before a pretrained or off-the-shelf recogniser), 13 matches, 0 with the same design; one counterexample outside AVSR, lip-to-speech through a frozen recogniser [[8]](#ref-8). Counterexample outside the collection: audio-only mimic loss [[9]](#ref-9). Known-item recall 0.71 (5 of 7 AVSR works the target cites; AV-HuBERT and Auto-AVSR are outside the population and contain no reuse design); 0.67 for the seeds of the adapter extension [[4]](#ref-4). Read: [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), [[6]](#ref-6), [[3]](#ref-3), [[2]](#ref-2), [[12]](#ref-12), [[11]](#ref-11) (prior); [[4]](#ref-4), [[5]](#ref-5) ([later]).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Simic, C., Bocklet, T. “Self-Supervised Adaptive AV Fusion Module for Pre-Trained ASR Models.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 12787-12791. doi:[10.1109/ICASSP48485.2024.10448047](https://doi.org/10.1109/ICASSP48485.2024.10448047). arXiv:[2312.13873](https://arxiv.org/abs/2312.13873). Target. First public as arXiv:2312.13873v1 (21 Dec 2023). [wiki: arxiv-2312.13873](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.13873/article.md)
2. <a id="ref-2"></a>Chen, C., Hu, Y., Zhang, Q., Zou, H., Zhu, B., Chng, E. S. “Leveraging Modality-Specific Representations for Audio-Visual Speech Recognition via Reinforcement Learning.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2023, 37(11), 12607-12615. doi:[10.1609/aaai.v37i11.26484](https://doi.org/10.1609/aaai.v37i11.26484). arXiv:[2212.05301](https://arxiv.org/abs/2212.05301). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/leveraging-modality-specific-representations-for-audio-visual-speech-recognition-via-reinforcement-l) [wiki: arxiv-2212.05301](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.05301/article.md)
3. <a id="ref-3"></a>Shi, B., Hsu, W., Mohamed, A. “Robust Self-Supervised Audio-Visual Speech Recognition.” *Interspeech 2022*, 2022, 2118-2122. doi:[10.21437/Interspeech.2022-99](https://doi.org/10.21437/Interspeech.2022-99). arXiv:[2201.01763](https://arxiv.org/abs/2201.01763). Prior; cited by the target as [24]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-self-supervised-audio-visual-speech-recognition) [wiki: arxiv-2201.01763](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.01763/article.md) [wiki: isca-shi22-robustav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22-robustav/article.md)
4. <a id="ref-4"></a>Simic, C., Riedhammer, K., Bocklet, T. “Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10889566](https://doi.org/10.1109/ICASSP49660.2025.10889566). arXiv:[2502.01709](https://arxiv.org/abs/2502.01709). Later; same group. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models) [wiki: arxiv-2502.01709](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.01709/article.md)
5. <a id="ref-5"></a>Liu, R., Yuan, H., Gao, G., Li, H. “Listening and Seeing Again: Generative Error Correction for Audio-Visual Speech Recognition.” *Information Fusion*, 2025, 120, 103077. doi:[10.1016/j.inffus.2025.103077](https://doi.org/10.1016/j.inffus.2025.103077). arXiv:[2501.04038](https://arxiv.org/abs/2501.04038). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/listening-and-seeing-again-generative-error-correction-for-audio-visual-speech-recognition) [wiki: arxiv-2501.04038](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04038/article.md)
6. <a id="ref-6"></a>Xu, B., Lu, C., Guo, Y., Wang, J. “Discriminative Multi-Modality Speech Recognition.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2020, 14421-14430. doi:[10.1109/CVPR42600.2020.01444](https://doi.org/10.1109/CVPR42600.2020.01444). arXiv:[2005.05592](https://arxiv.org/abs/2005.05592). Prior; cited by the target as [18]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/discriminative-multi-modality-speech-recognition) [wiki: cvf-xu20-msr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-xu20-msr/article.md) [wiki: cvf-xu20-aemsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-xu20-aemsr/article.md)
7. <a id="ref-7"></a>Seo, P. H., Nagrani, A., Schmid, C. “AVFormer: Injecting Vision into Frozen Speech Models for Zero-Shot AV-ASR.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 22922-22931. doi:[10.1109/CVPR52729.2023.02195](https://doi.org/10.1109/CVPR52729.2023.02195). arXiv:[2303.16501](https://arxiv.org/abs/2303.16501). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/avformer-injecting-vision-into-frozen-speech-models-for-zero-shot-av-asr) [wiki: cvf-seo23-avformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-seo23-avformer/article.md)
8. <a id="ref-8"></a>Kim, M., Hong, J., Ro, Y. M. “Lip-to-Speech Synthesis in the Wild with Multi-Task Learning.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10095582](https://doi.org/10.1109/ICASSP49357.2023.10095582). arXiv:[2302.08841](https://arxiv.org/abs/2302.08841). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-to-speech-synthesis-in-the-wild-with-multi-task-learning) [wiki: arxiv-2302.08841](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.08841/article.md)
9. <a id="ref-9"></a>Bagchi, D., Plantinga, P., Stiff, A., Fosler-Lussier, E. “Spectral Feature Mapping with Mimic Loss for Robust Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018, 5609-5613. doi:[10.1109/ICASSP.2018.8462622](https://doi.org/10.1109/ICASSP.2018.8462622). arXiv:[1803.09816](https://arxiv.org/abs/1803.09816). Prior; audio only.
10. <a id="ref-10"></a>Afouras, T., Chung, J. S., Zisserman, A. “ASR is All You Need: Cross-Modal Distillation for Lip Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 2143-2147. doi:[10.1109/ICASSP40776.2020.9054253](https://doi.org/10.1109/ICASSP40776.2020.9054253). arXiv:[1911.12747](https://arxiv.org/abs/1911.12747). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/asr-is-all-you-need-cross-modal-distillation-for-lip-reading) [wiki: arxiv-1911.12747](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.12747/article.md)
11. <a id="ref-11"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). Prior; cited by the target as [22]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
12. <a id="ref-12"></a>Hong, J., Kim, M., Yoo, D., Ro, Y. M. “Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition.” *Interspeech 2022*, 2022, 2838-2842. doi:[10.21437/Interspeech.2022-11311](https://doi.org/10.21437/Interspeech.2022-11311). arXiv:[2207.06020](https://arxiv.org/abs/2207.06020). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-context-driven-audio-feature-enhancement-for-robust-end-to-end-audio-visual-speech-recognition) [wiki: arxiv-2207.06020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.06020/article.md) [wiki: isca-hong22-viscontext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hong22-viscontext/article.md) [wiki: isca-hong22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hong22_interspeech/article.md)

## Materials

Data behind this review. Full texts of the papers are not included.

- [`review.md`](review.md): the review text (source)
- [`refs.bib`](refs.bib): references (BibTeX)
- [`slots.json`](slots.json): for each of the 13 components: this paper's choice, field practice, number of matching papers, verdict
- [`figures.json`](figures.json): figure definitions
- [`evaluation.md`](evaluation.md): independent evaluation by a second reviewer
- [`triage.md`](triage.md): how each evaluation finding was checked against the sources and resolved
- [`process/log.json`](process/log.json): process record: each step, who did it (reader, script, writer, evaluator), when, the checks run and the input versions
- [`process/notes.json`](process/notes.json): reading notes on the target and comparator papers: claims, numbers, conditions and what is not stated, with locations
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M03/avsr-pretrained-audio-recognizer-extension.csv`](../../components/M03/avsr-pretrained-audio-recognizer-extension.csv): M03 topic "avsr-pretrained-audio-recognizer-extension", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction](../a-data-efficient-and-easy-to-use-lip-language-interface-based-on-wearable-motion-capture-and-speech/) (2024). First wearable sentence decoder trained only on sentences spliced from word recordings: 92.0% on 93 spoken sentences; but trials were voiced and it can only pick among those 93 sentences.
- [A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition](../a-study-of-dropout-induced-modality-bias-on-robustness-to-missing-video-frames-for-audio-visual-spee/) (2024). Best MISP2021 audio-visual result without external data at publication (21.53% vs 24.58% CER), likely carried by a retrained baseline; its missing-video distillation repeats an earlier teacher idea.
- [AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model](../akvsr-audio-knowledge-empowered-visual-speech-recognition-by-compressing-audio-knowledge-of-a-pretrained-model/) (2024). The quantized audio memory is a standard memory-recall design; its gains repeat over a no-memory baseline, but the LRS3 state-of-the-art claim and the edge over distillation do not hold.
- [AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation](../av2av-direct-audio-visual-speech-to-audio-visual-speech-translation-with-unified-audio-visual-speech/) (2024). New best on LRS3-T audio-visual speech translation (50.9 vs 45.2 BLEU) and the first direct system to output translated speech with a face; the lead rests on far more training speech.
- [Conformers are All You Need for Visual Speech Recognition](../conformers-are-all-you-need-for-visual-speech-recognition/) (2024). New best LRS3 lip-reading WER at release (12.8% vs 17.0%), still the lowest in recent comparison tables; the gain comes from training throughput and private data, not better visual features.
- [Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation](../efficient-training-for-multilingual-visual-speech-recognition-pre-training-with-discretized-visual-s/) (2024). New best mTEDx lip-reading WER in four languages with one model (42.7% vs 56.3% Spanish); gains come mostly from more labels and a multilingual encoder; the time saving is unproven.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
