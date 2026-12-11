# Dr. SHAP-AV: Decoding Relative Modality Contributions via Shapley Attribution in Audio-Visual Speech Recognition

Cappellazzo, Petridis, Pantic. arXiv preprint, 2026. [arXiv:2603.12046](https://arxiv.org/abs/2603.12046)

## Verdict

At publication [[1]](#ref-1) was the first Shapley attribution of audio and video shares in speech recognition and the broadest analysis of its kind (Appendix), with audio shares of 63-73% in clean speech and 39-46% at -10 dB for most of six models on LRS3 (Sec. 4.1); the best earlier measurement, gradient saliency on one GRID word classifier, had already shown the same shift (audio saliency 1.50 to 1.19, video 4.00 to 6.05 from clean to -5 dB babble) [[2]](#ref-2), and no later study has a matched measure. The paper changes one component, the analysis of a trained recognizer, and is ahead there by design: none of the 6 earlier studies that measure per-modality reliance uses Shapley values, and 4 of them remove or mask one modality at inference (Appendix). Its central finding, a shift toward video under noise, replicates the 2018 result across architectures. The reported audio bias rests on shares built from absolute Shapley values, which count noisy audio that lowers the output probability as contribution (Sec. 2.3.1)<!--calc-->. Cross-model rankings are not like-for-like, because the masking point, the masking granularity and the babble source differ between models (Secs. 3.3, 4.1). The shares are not set against the paper's own drop-modality test (Fig. 1), so the call to adopt them as a standard diagnostic (Sec. 5) is not yet supported.

## Against the field, component by component

### M06 Processing: measuring modality reliance in a trained recognizer

**Usual approach:** Of the 6 earlier studies that measure how much a trained audio-visual recognizer relies on each modality (Appendix), 4 remove or mask one modality at inference and read the change in error, for example missing-video tests [[3]](#ref-3), [[4]](#ref-4) and mouth occlusion with effective SNR gain [[5]](#ref-5); 1 uses gradient saliency [[2]](#ref-2) and 1 sweeps a modality weight. The paper instead attributes the log-probability of each generated token to every audio and video feature with Shapley values and sums absolute values per modality (Sec. 2.3.1).

**State of the art:** No later study measures modality shares across more models or noise levels; the closest [concurrent] work (2026) [[6]](#ref-6) applies Integrated Gradients to two variants of one model and compares only their video attributions (Sec. 4.4).

None of the 6 earlier studies uses Shapley values (Appendix). Six models, two benchmarks and SNRs from -10 dB to clean exceed every earlier study: the saliency study covered one speaker-dependent word classifier [[2]](#ref-2), the representation study one Mandarin system [[4]](#ref-4), the occlusion study three systems [[5]](#ref-5). Verdict: ahead, by design, with these three deciding priors read.

The design is not yet shown to beat the simpler measure: Lin and Harte had proposed effective SNR gain as the visual-contribution measure to report alongside WER and found Auto-AVSR lowest, at 2.5 dB on LRS3 [[5]](#ref-5); for the same model the paper reports a flat audio share near 57% (Sec. 4.1) and does not test whether its shares track that gain.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech corpora | Voiced speech | – | standard |
| M02 Training-only supervision | Transcripts of the checkpoints | Transcripts | – | standard |
| M03 Training and adaptation | No training | Training | – | not applicable |
| M04 Use-time action | Voiced speech | Voiced speech | – | standard |
| M05 Sensors | Lip video and microphone | Camera and microphone | – | standard |
| M06 Processing and decoding | Shapley shares per token | Remove or mask a modality (4) | – | ahead |
| M07 Lexicon and LM | Decoders of the six models | Model decoders | – | standard |
| M08 Output | Text tokens | Text | – | standard |
| M09 Confirmation | None | Confirmation | – | not applicable |
| M10 Correction | None | Correction | – | not applicable |
| M11 Reference construction | LRS2, LRS3 transcripts | Transcripts | – | standard |
| M12 Evaluation | Shares without spread | Spread over utterances | – | not reported |
| M13 Device and cost | Offline analysis | Device constraints | – | not applicable |

## Where the claims outrun the evidence

- **Absolute values.** Global SHAP sums absolute values "regardless of whether it increases or decreases the prediction probability" (Sec. 2.3.1). At -10 dB, audio features that push the token probability down still add to the audio share, so the 39-46% bounds useful reliance from above and the audio bias of Finding 1 is partly harmful influence<!--calc-->.
- **Shares against necessity.** Dropping video in clean speech leaves WER "close to the full AVSR system" (Sec. 1, Fig. 1), yet Global SHAP gives video 27-37% of the attribution in clean conditions<!--calc-->. The shares measure output sensitivity, not how much accuracy depends on a modality, and the two results are not reconciled.
- **Cross-model comparisons.** The authors concede that zero vectors may not match absent features, then state that consistent masking ensures "genuine differences in modality utilization rather than artifacts of the masking strategy" (Sec. 3.3). Masking sits after the projection for the LLM models, before fusion for AV-HuBERT and Auto-AVSR, and on cross-attended features with grouped audio frames for Whisper-Flamingo (Sec. 3.3); babble comes from NOISEX for four models and MUSAN for two (Sec. 4.1). Llama-SMoP's "greatest visual reliance" rests on 39% audio against 40% for Whisper-Flamingo under different noise sources (Sec. 4.1), with no spread for Fig. 3 or Table 1.
- **Approximation check.** Permutation and Sampling SHAP agreeing (Sec. 4.1) shows convergence under one zero baseline, not validity<!--calc-->.
- **Generation and alignment.** Generative SHAP uses the 20 longest utterances (Sec. 4.2); the alignment analysis shows only AV-HuBERT and its diagonal alignment score (2.90 clean, 1.70 at -10 dB) is undefined (Sec. 4.3).
- **Mechanisms.** The attention, MLP-fusion and pre-training explanations (Sec. 4.1; the first offered by the authors as a conjecture) have no ablation.

## What the field needs next

- M06: signed audio and video shares beside the absolute ones at each SNR, so that helpful and harmful audio influence separate.
- M06: shares checked against interventions on the same checkpoints: drop-modality WER, effective SNR gain [[5]](#ref-5), and video replaced by noise as a negative control.
- M12: one masking point, granularity and noise source for all models, with intervals over utterances and permutation seeds before architectures are ranked.

## Questions for the authors

- How many test utterances enter Fig. 3 and Table 1, and what is the spread of the per-utterance shares?
- How do the shares change with learned mask tokens or dataset means instead of zeros?
- How is the diagonal alignment score computed?

## Appendix: literature search

**M06, avsr-modality-contribution-analysis.** Inclusion rule: studies that measure how much a trained audio-visual speech recognizer (talker face or lip video plus audio, text output) relies on each modality, by input attribution (gradients, saliency, Shapley values), inference-time removal, masking or occlusion of one modality in the trained joint model, sweeps of modality weights at inference, attention inspection, or hidden-layer probing. Comparisons of separately trained audio-only, video-only and audio-visual systems, fusion or training designs whose own gates are not analysed post hoc, visual-only recognizers, enhancement, separation and synthesis, and human perception studies are excluded; versions of one study count once. Counts: M06 slot filled in 7,345 unique studies; 51 keyword matches (unique studies), extended by a keyword search of the main text of every camera-plus-microphone paper and by the target's reference list to 150 candidate entries, each with an include or exclude decision. Included: 11 unique studies, 6 prior (first public before 2025-09), 4 [concurrent] and the target. Usual design among the 6 prior studies (confirmed): inference-time removal or masking of one modality 4 [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5) and a 2024 Branchformer study; gradient attribution 1 [[2]](#ref-2); modality-weight sweep 1; Shapley attribution 0. Concurrent: hidden-layer probing 1, attention inspection 1, gradient attribution 1 [[6]](#ref-6), design unresolved 1. Shapley absence: a keyword search for "Shapley" or "SHAP" over the whole collection returns 46 entries; apart from the target, none is an audio-visual recognizer analysed with Shapley values. Read in full: [[2]](#ref-2), [[4]](#ref-4) and [[5]](#ref-5) (deciding priors), [[6]](#ref-6) (state of the art). Known-item recall: 1.0 (3 of 3).

## References

Numbered by first citation. BibTeX in the same order and keys: [dr-shap-av-decoding-relative-modality-contributions-via-shapley-attribution-in-audio-visual-speech-r.bib](dr-shap-av-decoding-relative-modality-contributions-via-shapley-attribution-in-audio-visual-speech-r.bib).

1. <a id="ref-1"></a>Cappellazzo, U., Petridis, S., Pantic, M. “Dr. SHAP-AV: Decoding Relative Modality Contributions via Shapley Attribution in Audio-Visual Speech Recognition.” *arXiv preprint*, 2026. arXiv:[2603.12046](https://arxiv.org/abs/2603.12046). arXiv v1 [wiki: arxiv-2603-12046-drshapav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-12046-drshapav/article.md) [wiki: arxiv-2603.12046](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.12046/article.md)
2. <a id="ref-2"></a>Wand, M., Vu, N. T., Schmidhuber, J. “Investigations on End-to-End Audiovisual Fusion.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018. arXiv:[1804.11127](https://arxiv.org/abs/1804.11127). [wiki: arxiv-1804.11127](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1804.11127/article.md)
3. <a id="ref-3"></a>Chang, O., Braga, O., Liao, H., Serdyuk, D., Siohan, O. “On Robustness to Missing Video for Audiovisual Speech Recognition.” *Transactions on Machine Learning Research*, 2022. arXiv:[2312.10088](https://arxiv.org/abs/2312.10088). [wiki: arxiv-2312.10088](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.10088/article.md)
4. <a id="ref-4"></a>Dai, Y., Chen, H., Du, J., Wang, R., Chen, S., Ma, J., et al. “A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2024, 27445–27455. arXiv:[2403.04245](https://arxiv.org/abs/2403.04245). [wiki: arxiv-2403.04245](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.04245/article.md) [wiki: cvf-dai24-modalbias](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-dai24-modalbias/article.md) [wiki: cvf-dai24-modalitybias](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-dai24-modalitybias/article.md) [wiki: cvf24-dai_modality](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf24-dai_modality/article.md)
5. <a id="ref-5"></a>Lin, Z., Harte, N. “Uncovering the Visual Contribution in Audio-Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. arXiv:[2412.17129](https://arxiv.org/abs/2412.17129). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/uncovering-the-visual-contribution-in-audio-visual-speech-recognition) [wiki: arxiv-2412.17129](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17129/article.md)
6. <a id="ref-6"></a>Buitrago, P., Gálvez, P., Hernando, J. “Improving Audiovisual Speech Recognition through Synthetic Visual Data Augmentation.” *arXiv preprint*, 2026. arXiv:[2609.31961](https://arxiv.org/abs/2609.31961). arXiv v1 [concurrent] [wiki: arxiv-2609.31961](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.31961/article.md)
