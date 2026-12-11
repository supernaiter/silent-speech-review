# AVFormer: Injecting Vision into Frozen Speech Models for Zero-Shot AV-ASR

Paul Hongsuck Seo, Arsha Nagrani, Cordelia Schmid. CVPR 2023. [doi:10.1109/CVPR52729.2023.02195](https://doi.org/10.1109/CVPR52729.2023.02195), [arXiv:2303.16501](https://arxiv.org/abs/2303.16501)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech in web video (HowTo100M) | Voiced speech |  | ● Standard |
| M02 Teacher signal | ASR transcripts of HowTo100M as targets | Transcript labels |  | ● Standard |
| M03 Train / calibrate | Frozen BEST-RQ and CLIP; adapters, then a visual projection, trained in two phases | No audio-only pretrained recogniser, of 114 earlier AVSR studies | 111 of 114 | ▲ Ahead |
| M04 Use-time act | Voiced speech | Voiced speech |  | ● Standard |
| M05 Sensing | Microphone and full-frame scene video | Microphone and camera |  | ● Standard |
| M06 Decoding | CLIP features of 4 frames projected into the audio tokens | Visual features fused inside the recogniser |  | ● Standard |
| M07 Runtime aids | RNN-T, 1,024 WordPieces, no external LM named | Recogniser's own decoder |  | ● Standard |
| M08 Output | English text | Text |  | ● Standard |
| M09 Confirmation | None | None |  | – Not applicable |
| M10 Correction | None | None |  | – Not applicable |
| M11 Eval reference | Corpus transcripts of four test sets | Corpus transcripts |  | ● Standard |
| M12 Evaluation | Zero-shot WER on four test sets; five runs for AVFormer, headline included, none for baselines | WER on a held-out test set |  | ● Standard |
| M13 Hardware & limits | 4M trained parameters | Parameter count |  | ● Standard |

</details>

## Verdict

AVFormer [[1]](#ref-1) was the first to report AV-ASR on How2, VisSpeech and Ego4D trained only on web pseudo-labels, at 13.69, 16.60 and 64.75% WER against 17.23, 35.59 and 71.97% for AVATAR run the same way (Table 3); today the lowest VisSpeech value is 7.60% from the [concurrent] training-free Whisper prompting of Peng et al. [[2]](#ref-2) (508 clips, against 503 here), and the lowest Ego4D value 56.5% from the [later] How2-supervised BPO-AVASR [[3]](#ref-3). The changed component, M03, is ahead: none of 114 earlier AVSR studies keeps a pretrained audio-only recogniser frozen in the final model while training modules inside it (Appendix), and this beats full fine-tuning of the same recogniser on How2 and Ego4D. Most of the gain is audio-domain adaptation, not vision: adapters without video take How2 from 21.90 to 14.66, and video adds 1.03 points (Table 1)<!--calc-->. The claim to outperform BEST-RQ "on all" benchmarks rests on 0.09 points on VisSpeech, about half AVFormer's own spread of 0.17, and the visual gain on Ego4D (0.82) is about one run spread (0.79)<!--calc-->. AVFormer leads AVATAR only when both are kept from How2 labels: with How2 fine-tuning AVATAR is ahead on VisSpeech (11.28 [[4]](#ref-4)) and How2 (9.11 against 10.22, Table 4).

## Against the field, component by component

### M03 Training: frozen recogniser with inserted adapters and visual projection

**Usual approach:** in early 2023 an AV recogniser was trained on audio-visual data with no audio-only pretrained recogniser: 111 of 114 earlier AVSR studies (Appendix). The two that reuse one train it further, either a wav2vec 2.0 front-end (Pan et al. [[5]](#ref-5)) or an audio DNN re-updated after visual adaptive training (Miao and Metze [[6]](#ref-6)); Sari et al. [[7]](#ref-7) keep the recogniser fixed but only rescore its lattices with visual posteriors. Outside this population, Oneata and Cucu [[8]](#ref-8) fine-tune a pretrained ASR system on How2, and LLD [[9]](#ref-9), named by the authors as closest, fine-tunes "the entire audiovisual model end-to-end" (Sec. 2). AVFormer freezes BEST-RQ [[10]](#ref-10) and CLIP and trains 24 bottleneck adapters, then a linear visual projection, on ASR pseudo-labels; VAT had trained its visual network against a fixed DNN but then re-trained the DNN [[6]](#ref-6); the authors credit frozen-LLM vision-language work (Sec. 2).

**State of the art:** on VisSpeech, Peng et al. [[2]](#ref-2) ([concurrent], 2023) reach 7.60% by prompting a frozen Whisper Medium.en with CLIP-derived object words, without training; on Ego4D validation, BPO-AVASR [[3]](#ref-3) ([later], 2024) reaches 56.5%, 8.25 points below AVFormer<!--calc-->, after How2 fine-tuning of an OWSM model (about 180K hours of speech), with 14.5% on VisSpeech; EVA [[11]](#ref-11) ([later]) reports 14.8 and 57.2.

The matched comparison is the authors' own: BEST-RQ fine-tuned end-to-end on all of HowTo100M against AVFormer trained on 5% of it, both starting from the LibriSpeech-trained BEST-RQ (Table 3 caption). AVFormer wins on How2 (13.69 against 15.32, 11% relative) and Ego4D (64.75 against 68.34, 5% relative), beyond its five-run spreads of 0.17 and 1.05 (Table 2)<!--calc-->, and loses less on LibriSpeech (4.36 against 5.60). Whisper-Flamingo [[12]](#ref-12) ([later]) carried the design to a frozen Whisper. Verdict: ahead by design and by matched result.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech in web video (HowTo100M) | Voiced speech | – | standard |
| M02 Training-only supervision | ASR transcripts of HowTo100M as targets | Transcript labels | – | standard |
| M03 Training and adaptation | Frozen BEST-RQ and CLIP; adapters, then a visual projection, trained in two phases | No audio-only pretrained recogniser, of 114 earlier AVSR studies (111) | [[2]](#ref-2) 7.60% VisSpeech without training; [[3]](#ref-3) 56.5% Ego4D validation after How2 fine-tuning | ahead |
| M04 Use-time action | Voiced speech | Voiced speech | – | standard |
| M05 Sensors | Microphone and full-frame scene video | Microphone and camera | – | standard |
| M06 Processing and decoding | CLIP features of 4 frames projected into the audio tokens | Visual features fused inside the recogniser | – | standard |
| M07 Lexicon and LM | RNN-T, 1,024 WordPieces, no external LM named | Recogniser's own decoder | – | standard |
| M08 Output | English text | Text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Corpus transcripts of four test sets | Corpus transcripts | – | standard |
| M12 Evaluation | Zero-shot WER on four test sets; five runs for AVFormer, headline included, none for baselines | WER on a held-out test set | – | standard |
| M13 Device and cost | 4M trained parameters | Parameter count | – | standard |

## Where the claims outrun the evidence

**VisSpeech margin.** Sec. 4.3 says AVFormer "outperforms AVATAR and BEST-RQ on all". On VisSpeech the fully fine-tuned BEST-RQ gives 16.69 against 16.60, a 0.09 lead at about half AVFormer's own spread of 0.17 (Tables 2, 3)<!--calc-->; the baselines carry no spread at all (Table 3).

**What vision adds.** With adapters fixed, visual tokens lower WER by 1.03, 0.79 and 0.82 points (Table 1)<!--calc-->; on Ego4D the 0.82 gain is about one run spread (0.79)<!--calc-->. The only control is no visual tokens; no shuffled frames are tested (Table 1, Fig. 4).

**Selection on the evaluation sets.** B = 64 and M = 4 visual tokens are chosen on How2, VisSpeech and Ego4D themselves (Sec. 4.3, Figs. 3, 4); Ego4D results are on its validation set (Sec. 4.2). No separate selection set is named.

**AVATAR baseline.** The authors ran the baselines themselves, as they state (footnote 4). Their AVATAR gets 35.59 on VisSpeech; AVATAR's paper reports 11.28 after 5K iterations of How2 fine-tuning [[4]](#ref-4). The authors concede AVFormer is "not too much worse" on How2 after fine-tuning (Table 4).

**Backbone level.** Audio-only Whisper Medium.en already gives 8.35 on VisSpeech [[2]](#ref-2), below every VisSpeech value in Table 3.

## What the field needs next

- M03: the same recipe on a stronger frozen recogniser under this protocol, to separate recipe from backbone.
- M12: shuffled-frame controls, run spreads for every baseline, and a selection set apart from the test sets.
- M06: visual tokens against object-word text prompts on the same frozen recogniser, the alternative of Peng et al. [[2]](#ref-2).
- M02: the pseudo-label recogniser named, and its error rate varied.

## Questions for the authors

- Which ASR model produced the HowTo100M pseudo-labels (Sec. 3.2, 4.2)?
- Why does vanilla BEST-RQ score 31.61 on VisSpeech in Table 1 and 28.62 in Table 3?
- Which split of each dataset was used to choose B = 64, M = 4 and the iteration counts?
- What WER does AVFormer reach with frames from another clip at the same token count?
- What spread do the AVATAR and BEST-RQ rows of Table 3 have over repeated runs?

## Appendix: literature search

**M03 avsr-pretrained-audio-recognizer-extension.** Inclusion rule: AVSR studies of the topic's filtered population (349 unique studies naming audio-visual speech recognition in title or record text, 1,526 unique studies slot-filled for M03; surveys, corpora, datasets, benchmarks and perception studies excluded, leaving 314; AVFormer is outside it, with scene video and no such wording), dated against 2023-03: prior before 2022-09 114, [concurrent] 32, [later] 135, date unresolved 4, undated 29. Each study is labelled from every main-text passage that names a pretrained audio-only model (Whisper, wav2vec 2.0, HuBERT, BEST-RQ, OWSM, a pretrained or off-the-shelf ASR model): reuse with further training on video, kept frozen with trained modules inside it, or kept frozen with no trained visual module. Boundary: transcription-only use, related-work mentions and audio-visual self-supervised models trained from scratch are excluded; every scene-video AV-ASR system the target cites is decided. Prior labels: no audio-only pretrained recogniser named 111 (keyword matches, upper bound); trained further 2 (Pan et al. [[5]](#ref-5), Miao and Metze [[6]](#ref-6)); frozen without trained visual module 1 (Sari et al. [[7]](#ref-7)); frozen with trained modules inside 0. Boundary of the keyword set: scene-video work worded as multimodal or context-aware speech recognition can fall outside it, as AVFormer does; such a prior, Oneata and Cucu [[8]](#ref-8) (2022-04), fine-tunes a pretrained ASR system on How2 (trained further). Cited scene-video systems outside the collection (LLD [[9]](#ref-9), Caglayan 2019, Gupta 2017, Palaskar 2018, Srinivasan 2020, Paraskevopoulos 2020): none frozen, as the target describes them. [Concurrent]: trained further 4, frozen without trained visual module 1 (Peng et al. [[2]](#ref-2)). [Later] frozen designs with trained visual modules: Whisper-Flamingo [[12]](#ref-12), Adaptive AV [[13]](#ref-13) (front-end module), Llama-AVSR [[14]](#ref-14) (frozen encoders, low-rank adapters in the language model). Recall check over the main text of 4,708 studies first public before 2022-09: a frozen-recogniser pattern near visual terms gives 2 matches (a whispered-speech recogniser, a frozen u-HuBERT for speaker verification), an adapter or prompt-tuning pattern near ASR and visual terms gives 0; same design 0. Known-item recall 1.0 (8 of 8 AVSR works the target cites that are in the collection); 0.67 in the topic table's earlier run, whose one miss was AVFormer. State of the art: [[2]](#ref-2), 7.60% VisSpeech WER without training; [[3]](#ref-3), 56.5% Ego4D validation WER after How2 fine-tuning. Read: [[4]](#ref-4), [[6]](#ref-6), [[7]](#ref-7), [[5]](#ref-5) (prior); [[2]](#ref-2) ([concurrent]); [[11]](#ref-11), [[3]](#ref-3) ([later]).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Seo, P. H., Nagrani, A., Schmid, C. “AVFormer: Injecting Vision into Frozen Speech Models for Zero-Shot AV-ASR.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 22922-22931. doi:[10.1109/CVPR52729.2023.02195](https://doi.org/10.1109/CVPR52729.2023.02195). arXiv:[2303.16501](https://arxiv.org/abs/2303.16501). Target. First public as arXiv:2303.16501v1 (29 Mar 2023). [wiki: cvf-seo23-avformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-seo23-avformer/article.md)
2. <a id="ref-2"></a>Peng, P., Yan, B., Watanabe, S., Harwath, D. “Prompting the Hidden Talent of Web-Scale Speech Models for Zero-Shot Task Generalization.” *Interspeech 2023*, 2023, 396-400. doi:[10.21437/Interspeech.2023-2032](https://doi.org/10.21437/Interspeech.2023-2032). arXiv:[2305.11095](https://arxiv.org/abs/2305.11095). Concurrent. [concurrent] [wiki: arxiv-2305.11095](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.11095/article.md)
3. <a id="ref-3"></a>Wu, Y., Lu, Y., Peng, Y., Wang, X., Song, R., Watanabe, S. “Enhancing Audiovisual Speech Recognition through Bifocal Preference Optimization.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2025, 25516-25524. doi:[10.1609/aaai.v39i24.34741](https://doi.org/10.1609/aaai.v39i24.34741). arXiv:[2412.19005](https://arxiv.org/abs/2412.19005). Later; best VisSpeech and Ego4D values without fine-tuning on either. [later] [wiki: arxiv-2412.19005](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.19005/article.md)
4. <a id="ref-4"></a>Gabeur, V., Seo, P. H., Nagrani, A., Sun, C., Alahari, K., Schmid, C. “AVATAR: Unconstrained Audiovisual Speech Recognition.” *Interspeech 2022*, 2022, 2818-2822. doi:[10.21437/Interspeech.2022-776](https://doi.org/10.21437/Interspeech.2022-776). arXiv:[2206.07684](https://arxiv.org/abs/2206.07684). Prior; same group. [wiki: isca-gabeur22-avatar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gabeur22-avatar/article.md) [wiki: isca-gabeur22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gabeur22_interspeech/article.md) [wiki: arxiv-2206.07684](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2206.07684/article.md)
5. <a id="ref-5"></a>Pan, X., Chen, P., Gong, Y., Zhou, H., Wang, X., Lin, Z. “Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition.” *Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics (ACL)*, 2022, 4491-4503. doi:[10.18653/v1/2022.acl-long.308](https://doi.org/10.18653/v1/2022.acl-long.308). arXiv:[2203.07996](https://arxiv.org/abs/2203.07996). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/leveraging-unimodal-self-supervised-learning-for-multimodal-audio-visual-speech-recognition) [wiki: arxiv-2203.07996](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2203.07996/article.md)
6. <a id="ref-6"></a>Miao, Y., Metze, F. “Open-Domain Audio-Visual Speech Recognition: A Deep Learning Approach.” *Interspeech 2016*, 2016, 3414-3418. doi:[10.21437/Interspeech.2016-412](https://doi.org/10.21437/Interspeech.2016-412). Prior; cited by the target as [25]. [wiki: isca-miao16-opendomain](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miao16-opendomain/article.md) [wiki: isca-miao16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miao16_interspeech/article.md)
7. <a id="ref-7"></a>Sari, L., Hasegawa-Johnson, M., S, K., Stemmer, G., Nair, K. N. “Speaker Adaptive Audio-Visual Fusion for the Open-Vocabulary Section of AVICAR.” *Interspeech 2018*, 2018, 3524-3528. doi:[10.21437/Interspeech.2018-2359](https://doi.org/10.21437/Interspeech.2018-2359). Prior. [wiki: isca-sari18-avicar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sari18-avicar/article.md) [wiki: isca-sari18_avicar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sari18_avicar/article.md)
8. <a id="ref-8"></a>Oneata, D., Cucu, H. “Improving Multimodal Speech Recognition by Data Augmentation and Speech Representations.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops (CVPRW)*, 2022, 4578-4587. doi:[10.1109/CVPRW56347.2022.00504](https://doi.org/10.1109/CVPRW56347.2022.00504). arXiv:[2204.13206](https://arxiv.org/abs/2204.13206). Prior.
9. <a id="ref-9"></a>Ghorbani, S., Gaur, Y., Shi, Y., Li, J. “Listen, Look and Deliberate: Visual Context-Aware Speech Recognition Using Pre-Trained Text-Video Representations.” *IEEE Spoken Language Technology Workshop (SLT)*, 2021, 621-628. doi:[10.1109/SLT48900.2021.9383466](https://doi.org/10.1109/SLT48900.2021.9383466). Prior; cited by the target as [12].
10. <a id="ref-10"></a>Chiu, C., Qin, J., Zhang, Y., Yu, J., Wu, Y. “Self-Supervised Learning with Random-Projection Quantizer for Speech Recognition.” *Proceedings of the 39th International Conference on Machine Learning (ICML), PMLR 162*, 2022. arXiv:[2202.01855](https://arxiv.org/abs/2202.01855). Prior; the frozen recogniser, cited by the target as [6].
11. <a id="ref-11"></a>Wu, Y., Peng, Y., Lu, Y., Chang, X., Song, R., Watanabe, S. “Robust Audiovisual Speech Recognition Models with Mixture-of-Experts.” *IEEE Spoken Language Technology Workshop (SLT)*, 2024, 43-48. doi:[10.1109/SLT61566.2024.10832196](https://doi.org/10.1109/SLT61566.2024.10832196). arXiv:[2409.12370](https://arxiv.org/abs/2409.12370). Later. [later] [wiki: arxiv-2409.12370](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12370/article.md)
12. <a id="ref-12"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech 2024*, 2024, 2420-2424. doi:[10.21437/Interspeech.2024-322](https://doi.org/10.21437/Interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md) [wiki: isca-rouditchenko24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24-whisperflamingo/article.md) [wiki: in24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-whisperflamingo/article.md) [wiki: isca-rouditchenko24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24_interspeech/article.md)
13. <a id="ref-13"></a>Simic, C., Bocklet, T. “Self-Supervised Adaptive AV Fusion Module for Pre-Trained ASR Models.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 12787-12791. doi:[10.1109/ICASSP48485.2024.10448047](https://doi.org/10.1109/ICASSP48485.2024.10448047). arXiv:[2312.13873](https://arxiv.org/abs/2312.13873). Later. [later] [wiki: arxiv-2312.13873](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.13873/article.md)
14. <a id="ref-14"></a>Cappellazzo, U., Kim, M., Chen, H., Ma, P., Petridis, S., Falavigna, D., et al. “Large Language Models are Strong Audio-Visual Speech Recognition Learners.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10889251](https://doi.org/10.1109/ICASSP49660.2025.10889251). arXiv:[2409.12319](https://arxiv.org/abs/2409.12319). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-language-models-are-strong-audio-visual-speech-recognition-learners) [wiki: arxiv-2409.12319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12319/article.md) [wiki: doi-10.1109-icassp49660.2025.10889251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp49660.2025.10889251/article.md)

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
- [`process/plan.json`](process/plan.json): plan: which components the paper changes and the topics it is compared on
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M03/avsr-pretrained-audio-recognizer-extension.csv`](../../components/M03/avsr-pretrained-audio-recognizer-extension.csv): M03 topic "avsr-pretrained-audio-recognizer-extension", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [Audio-Visual Efficient Conformer for Robust Speech Recognition](../audio-visual-efficient-conformer-for-robust-speech-recognition/) (2023). Intermediate CTC and Efficient Conformer back-ends: standard, each shown once; LRS3 1.8% is not state of the art on public data against prior AV-HuBERT 1.4%.
- [Audio-visual video-to-speech synthesis with synthesized input audio](../audio-visual-video-to-speech-synthesis-with-synthesized-input-audio/) (2023). A second synthesis pass on first-pass speech and modality dropout are standard; gains are small and inconsistent, earlier systems keep lower WER, and no equal-training control exists.
- [Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels](../auto-avsr-audio-visual-speech-recognition-with-automatic-labels/) (2023). ASR transcripts as training labels are standard (Afouras 2020, Ma 2022); scale cuts LRS3 VSR WER to 19.1%, but no run spread is reported and USR 2.0 reaches 17.6%.
- [AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations](../av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ/) (2023). AV-data2vec moves data2vec's EMA-teacher objective into one AV encoder: standard, as concurrent AV2vec matched it; targets are audio-only and an ASR tie undercuts 'all settings'.
- [Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition](../cross-modal-global-interaction-and-local-alignment-for-audio-visual-speech-recognition/) (2023). Cross-attention with a bottleneck and AV contrastive alignment are standard; the Transformer baseline trails the published from-scratch row, cutting its noisy gain to 9.8%.
- [DiffV2S: Diffusion-based Video-to-Speech Synthesis with Vision-guided Speaker Embedding](../diffv2s-diffusion-based-video-to-speech-synthesis-with-vision-guided-speaker-embedding/) (2023). 39.2% LRS3 word error from silent video (2023), behind ReVISE's 33.9%; the first diffusion video-to-speech model, but no test credits diffusion and its video speaker embedding adds little.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
