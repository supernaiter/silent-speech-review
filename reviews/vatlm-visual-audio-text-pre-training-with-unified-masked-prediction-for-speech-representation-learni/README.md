# VATLM: Visual-Audio-Text Pre-Training with Unified Masked Prediction for Speech Representation Learning

Qiushi Zhu, Long Zhou, Ziqiang Zhang, Shujie Liu, Binxing Jiao, Jie Zhang, Lirong Dai, Daxin Jiang, Jinyu Li, Furu Wei. IEEE Transactions on Multimedia, 2024. [doi:10.1109/TMM.2023.3275873](https://doi.org/10.1109/TMM.2023.3275873) [arXiv:2211.11275](https://arxiv.org/abs/2211.11275)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced LRS3 and VoxCeleb2 video; GigaSpeech and TED-LIUM3 audio | Voiced speech recorded for training |  | ● Standard (Unchanged (AV-HuBERT lineage); extra audio-only and audio-text corpora are counted under M03 and M02.) |
| M02 Teacher signal | Unpaired text and TED-LIUM3 transcripts as unit targets | Text only in an external LM; 262 of 266 prior decoders (upper bound) |  | ● Standard (Route new among lip-reading decoders (0 of 266 prior, 0 of 37 concurrent); text loss worth 0.3 VSR points at one budget, no spread reported.) |
| M03 Train / calibrate | 3,846 h GigaSpeech audio in pre-training | No audio-only corpus; 261 of 266 prior decoders (upper bound) |  | ● Standard (5 prior decoders used an audio-only corpus; u-HuBERT (concurrent) added one to the same objective.) |
| M04 Use-time act | Voiced speech video at test; video only for VSR | Voiced speech at use time |  | ● Standard (Unchanged.) |
| M05 Sensing | 96x96 mouth ROI; log filterbanks | Camera mouth region plus microphone |  | ● Standard (Unchanged (AV-HuBERT input pipeline).) |
| M06 Decoding | Shared Transformer encoder and decoder | CNN front end plus sequence model |  | ● Standard (Unchanged (AV-HuBERT lineage).) |
| M07 Runtime aids | No external LM, beam 50 | LM in decoding varies |  | ● Standard (Unchanged; some Table II comparators use an LM.) |
| M08 Output | Text, 1,000 SentencePiece units | Text output |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | Mostly absent |  | – Not applicable (Offline benchmark study.) |
| M10 Correction | None (offline) | Mostly absent |  | – Not applicable (Offline benchmark study.) |
| M11 Eval reference | LRS3 and LRS2 test sets | Public benchmark split |  | ● Standard (Unchanged; test-talk overlap with TED-LIUM3 and Cantab-TEDLIUM not stated.) |
| M12 Evaluation | LRS3 and LRS2 WER, no seeds or run spread | One WER per condition; 18 of 21 prior LRS3 decoders |  | ● Standard (3 of 21 prior report a variability estimate (1 run spread); yardstick typical of the field: standard.) |
| M13 Hardware & limits | 32 V100 or A100 GPUs, 3 to 6 days | Offline GPU training |  | ● Standard (Unchanged.) |

</details>

## Verdict

The paper [[1]](#ref-1) adds two training components to AV-HuBERT [[2]](#ref-2): unpaired text as unit targets (M02) and an audio-only corpus (M03). The text route is new for lip reading (0 of 266 prior, Appendix), but its loss is worth 0.3 VSR WER points at one budget, no spread reported<!--calc-->: standard. M03 is standard: five prior decoders used an audio-only corpus (Appendix), as did u-HuBERT [[3]](#ref-3) [concurrent]. The main confound is labels: the "only 30h labeled LRS3 data" framing (Sec. I) and the "-" under "Extra labeled" in Table I omit 452 h of transcribed TED-LIUM3 audio, whose loss gives 2.6 of the 3.8-point VSR gain at the 433 h budget (Table III)<!--calc-->. Pseudo-labelling without extra data now reaches 21.5% against VATLM's self-trained 26.2% VSR WER at the same hours (503M against 332M parameters) [[4]](#ref-4) [later].

## Against the field, component by component

### M02 Training-only supervision: unpaired text as unit targets

**Usual approach:** 262 of 266 prior decoders use extra text, if at all, only in an external language model (regex term search, upper bound, Appendix). Four train on text with no recording, three via synthesized lip video such as DualLip [[5]](#ref-5), one via a text-trained viseme stage [[6]](#ref-6). VATLM maps text to AV-HuBERT units with a phoneme-to-unit model credited to SpeechLM [[7]](#ref-7) and SpeechUT [[8]](#ref-8) [concurrent], from overlapping authors (Sec. III-C): 0 of 266 prior and 0 of 37 [concurrent] decoders do this (Appendix).

**State of the art:** In 2026 USR 2.0 [[4]](#ref-4) [later] reaches 21.5% VSR and 1.0% AVSR WER (Large, 503M, LRS3 plus VoxCeleb2 unlabelled, 433 h labelled, CTC-attention beam 40) against 26.2% and 1.2% for VATLM Large with self-training (332M, beam 50, no LM, Table I): 18% and 17% lower<!--calc-->.

Without the text loss VSR WER moves from 48.0% to 48.3%, AVSR from 3.6% to 3.7% (Table III, Base, 30 h). The authors find extra speech more useful than extra text (Sec. VII). DualLip showed its text gain (GRID CER 10.9% to 2.66% with duration, 10% paired, speaker-dependent) [[5]](#ref-5). Against the 266 prior decoders (Appendix) their hedged claim holds: "To the best of our knowledge, this is the first work to integrate both visual information and textual information into speech representation learning in a unified framework" (Sec. VI). VATT [[9]](#ref-9), which they cite, joined video, audio and text outside speech recognition. Standard.

### M03 Training: audio-only corpus in audio-visual pre-training

**Usual approach:** 261 of the 266 prior decoders train without an audio-only corpus (regex term search, upper bound, Appendix), as AV-HuBERT does [[2]](#ref-2). Five used one: external audio-only databases [[10]](#ref-10), an auxiliary audio-only set [[11]](#ref-11), a LibriSpeech-trained recognizer stage [[12]](#ref-12), [[13]](#ref-13), a Libri-Light front end [[14]](#ref-14). VATLM adds 3,846 h of GigaSpeech to one jointly pre-trained encoder (Table I footnote).

**State of the art:** In 2026 the USR 2.0 gap above holds with no audio-only corpus [[4]](#ref-4) [later]. In 2022 u-HuBERT [[3]](#ref-3) [concurrent], adding the same TED-LIUM3 audio without transcripts, reached 29.1% VSR WER against 28.6% for AV-HuBERT and 28.4% for VATLM (Large, 433 h, USR 2.0 Table 2).

Without VATLM's audio loss AVSR WER rises from 3.6% to 3.9% (Table III). On LRS2 the prior Libri-Light design [[14]](#ref-14) reaches 43.2% VSR and 2.6% AVSR WER, VATLM Large 24.3% and 2.3% (Table II). Standard.

### M12 Evaluation: comparability and repetition

**Usual approach:** 18 of 21 prior LRS3 decoders report one WER per condition (regex term search, Appendix); three report a variability estimate, among them AV-HuBERT [[2]](#ref-2) and Ma et al. [[15]](#ref-15) (ten runs, Sec. 1.3). VATLM gives no seeds or runs (Sec. IV-B).

**State of the art:** In 2026 USR 2.0 reports 36.2±0.5% VSR and 2.9±0.1% AVSR WER over three seeds (86M Base, LRS3 only, 30 h, Table 13) [[4]](#ref-4) [later].

Ma et al. report 0.2- to 0.5-point SDs on LRS3 (Table 2); Table I lists their best-of-ten values (37.9%, 31.5%), not the means (38.6%, 32.1%). VATLM's 0.2- to 0.3-point margins sit inside that spread<!--calc-->. On the typical-of-the-field yardstick (18 of 21) M12 is standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced LRS3 and VoxCeleb2 video; GigaSpeech and TED-LIUM3 audio | Voiced speech recorded for training | – | standard |
| M02 Training-only supervision | Unpaired text and TED-LIUM3 transcripts as unit targets | Text only in an external LM; 262 of 266 prior decoders (upper bound) | [[4]](#ref-4) 21.5% VSR WER, Large, 433 h (VATLM 26.2% with self-training) | standard |
| M03 Training and adaptation | 3,846 h GigaSpeech audio in pre-training | No audio-only corpus; 261 of 266 prior decoders (upper bound) | [[4]](#ref-4) 21.5% VSR, 1.0% AVSR WER, Large, 433 h, no audio-only corpus | standard |
| M04 Use-time action | Voiced speech video at test; video only for VSR | Voiced speech at use time | – | standard |
| M05 Sensors | 96x96 mouth ROI; log filterbanks | Camera mouth region plus microphone | – | standard |
| M06 Processing and decoding | Shared Transformer encoder and decoder | CNN front end plus sequence model | – | standard |
| M07 Lexicon and LM | No external LM, beam 50 | LM in decoding varies | – | standard |
| M08 Output | Text, 1,000 SentencePiece units | Text output | – | standard |
| M09 Confirmation | None (offline) | Mostly absent | – | not applicable |
| M10 Correction | None (offline) | Mostly absent | – | not applicable |
| M11 Reference construction | LRS3 and LRS2 test sets | Public benchmark split | – | standard |
| M12 Evaluation | LRS3 and LRS2 WER, no seeds or run spread | One WER per condition; 18 of 21 prior LRS3 decoders | [[4]](#ref-4) mean ± SD over 3 seeds, 86M Base, 30 h | standard |
| M13 Device and cost | 32 V100 or A100 GPUs, 3 to 6 days | Offline GPU training | – | standard |

## Where the claims outrun the evidence

- §I credits the gain to "only 30h labeled LRS3 data", Table I lists no extra labels; the 452 h audio-text loss alone lowers VSR WER from 51.8% (AV-HuBERT Base, Table I) to 49.2% (§V-D). The text route also rests on these transcripts, a limitation the authors list (§VII).
- §I gives 8.4% relative VSR reduction for 42.6% against 46.1%, which is 7.6%<!--calc-->, and AVSR 3.8% where Table I has 4.0%.
- §V-D says WER "rises significantly" without both unpaired losses (48.0% to 49.2% VSR), untested.
- §V-C assigns 24.3 to AVSR and 2.3 to VSR; Table II lists them the other way.
- Paired audio and LRS3 both come from TED talks (§IV-A); test-talk overlap is not addressed.

## What the field needs next

- M02: a text-only ablation with TED-LIUM3 transcripts removed, three seeds, LRS3 and LRS2.
- M12: seed spread per Table III row.

## Questions for the authors

- How many runs underlie each cell of Tables I and III?
- Is the phoneme-to-unit model trained on 452 h or 433 h of TED-LIUM3 (§IV-A, §IV-B)?
- Do TED-LIUM3 or Cantab-TEDLIUM contain LRS3 test talks?
- Were the AV-HuBERT rows of Table I re-run?

## Appendix: literature search

- Dating and population: target first public 2022-11 (arXiv:2211.11275 v1); prior before 2022-05, [concurrent] 2022-05 to 2023-05, [later] after 2023-05; month from the arXiv id or venue, else year (2022 or 2023 without a month: date unresolved). One shared population for every slot, the one used by the published lip-reading reviews: lip-reading, VSR and AVSR decoders named in the title or study summary, surveys, datasets, perception, enhancement, synthesis and keyword spotting removed, versions merged, target excluded: 606 unique studies (266 prior, 37 [concurrent], 260 [later], 43 date unresolved). Verdict yardstick: typical of the field for every slot. M12 uses the LRS3 subset because its protocol is benchmark-specific. The text-to-unit route comes from audio-only speech pre-training outside this population: SpeechLM [[7]](#ref-7) and SpeechUT [[8]](#ref-8) [concurrent], and SpeechT5 [[16]](#ref-16) (prior), all from overlapping authors. A same-group prior decoder, arXiv:2202.07428, matches neither the M02 nor the M03 term search.
- M02, text-in-visual-speech-pretraining. Inclusion rule: decoders of the shared population classified by whether text with no matching recording enters recognizer training beyond the transcripts of the recorded data; text used only for an external language model is excluded; synthesis, a text-trained decoding stage and unit targets count, unit targets in shared-encoder pre-training counted apart. Counts: 31 unique studies slot-filled for M02 (sparse slot); 1,157 unique studies match the lip-reading term search of study summaries. Prior (266): 22 term-search matches (mention count); 4 include (synthesis [[17]](#ref-17), [[5]](#ref-5), [[18]](#ref-18); text-trained stage [[6]](#ref-6)), 18 exclude (language model or remarks), 244 without a match; text-to-unit targets 0. A term search of every source text in the collection (text-to-unit, phoneme-to-unit, unpaired text, text-to-lip or text-to-video) matches 18 studies; one is a prior lip-reading decoder, DualLip [[5]](#ref-5). [Concurrent] (37): 8 matches, 1 include (synthesis, arXiv:2303.17200), unit targets 0. Date unresolved (43): 5 matches, 1 include. Usual design 262 of 266 (upper bound). Read in full: [[5]](#ref-5) (prior); [[4]](#ref-4) (state of the art). Known-item recall 1.0.
- M03, audio-only-speech-corpus-in-non-acoustic-recognizer-training (published table, appended). Inclusion rule: decoders of the shared population classified by whether an audio-only speech corpus enters training of the recognizer (shared encoder, pre-trained front end, joint pre-training or the recognition stage of a cascade); language-model corpora, teachers, labellers, filters, interfering speech and synthetic video excluded. Counts: 1,526 unique studies slot-filled for M03; published table 23 unique studies by term search. Prior (266): 21 term-search matches (mention count); 5 include ([[10]](#ref-10), [[11]](#ref-11), [[12]](#ref-12), [[13]](#ref-13), [[14]](#ref-14)), 16 exclude, 245 without a match; one encoder jointly pre-trained on audio-visual and audio-only data 0. [Concurrent] (37): 8 matches, 1 include [[3]](#ref-3). Date unresolved (43): 5 matches, 2 include after merging versions. Usual design 261 of 266 (upper bound). Read in full: [[2]](#ref-2), [[14]](#ref-14) (prior); [[3]](#ref-3) ([concurrent] comparator); [[4]](#ref-4) (state of the art).
- M12, avsr-noise-and-run-variability-protocol (published table, appended). Inclusion rule: decoders of the shared population whose study summary names LRS3 (162 unique studies: 21 prior, 20 [concurrent], 114 [later], 7 date unresolved), classified by whether the paper reports a variability estimate for its error rates (run spread or a test-set interval); standard deviations for normalisation or filtering excluded. Counts: 6,960 unique studies slot-filled for M12; published table 349 unique AVSR studies by term search. Prior (21): 5 term-search matches (mention count); 3 report any variability estimate (test-set spread [[2]](#ref-2), a test-set interval in arXiv:1911.04890, run spread [[15]](#ref-15)), 18 one value per condition. Read in full: [[15]](#ref-15) (prior); [[4]](#ref-4) (state of the art). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhu, Q., Zhou, L., Zhang, Z., Liu, S., Jiao, B., Zhang, J., et al. “VATLM: Visual-Audio-Text Pre-Training with Unified Masked Prediction for Speech Representation Learning.” *IEEE Transactions on Multimedia*, 2024, 26, 1055-1064. doi:[10.1109/TMM.2023.3275873](https://doi.org/10.1109/TMM.2023.3275873). arXiv:[2211.11275](https://arxiv.org/abs/2211.11275). Target; first public as arXiv:2211.11275 (2022-11). [wiki: arxiv-2211.11275](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2211.11275/article.md)
2. <a id="ref-2"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). Prior; the pre-training method the target extends. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
3. <a id="ref-3"></a>Hsu, W., Shi, B. “u-HuBERT: Unified Mixed-Modal Speech Pretraining and Zero-Shot Transfer to Unlabeled Modality.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2022, 21157-21170. doi:[10.52202/068431-1538](https://doi.org/10.52202/068431-1538). arXiv:[2207.07036](https://arxiv.org/abs/2207.07036). Audio-only TED-LIUM3 added to AV-HuBERT pre-training. arXiv title: A Single Self-Supervised Model for Many Speech Modalities Enables Zero-Shot Modality Transfer. [concurrent] [wiki: arxiv-2207.07036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.07036/article.md)
4. <a id="ref-4"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). State of the art for M02, M03 and M12. [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
5. <a id="ref-5"></a>Chen, W., Tan, X., Xia, Y., Qin, T., Wang, Y., Liu, T. “DualLip: A System for Joint Lip Reading and Generation.” *Proceedings of the 28th ACM International Conference on Multimedia (MM)*, 2020, 1985-1993. doi:[10.1145/3394171.3413623](https://doi.org/10.1145/3394171.3413623). arXiv:[2009.05784](https://arxiv.org/abs/2009.05784). Prior; deciding prior for M02 (lip video generated from unlabelled text). [wiki: arxiv-2009.05784](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.05784/article.md)
6. <a id="ref-6"></a>Peymanfard, J., Mohammadi, M. R., Zeinali, H., Mozayani, N. “Lip reading using external viseme decoding.” *International Conference on Machine Vision and Image Processing (MVIP)*, 2022. doi:[10.1109/MVIP53647.2022.9738749](https://doi.org/10.1109/MVIP53647.2022.9738749). arXiv:[2104.04784](https://arxiv.org/abs/2104.04784). Prior; viseme-to-character stage trained on external text. [wiki: arxiv-2104.04784](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.04784/article.md)
7. <a id="ref-7"></a>Zhang, Z., Chen, S., Zhou, L., Wu, Y., Ren, S., Liu, S., et al. “SpeechLM: Enhanced Speech Pre-Training With Unpaired Textual Data.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2024, 32, 2177-2187. doi:[10.1109/TASLP.2024.3379877](https://doi.org/10.1109/TASLP.2024.3379877). arXiv:[2209.15329](https://arxiv.org/abs/2209.15329). Overlapping authors; source of the text-to-unit model (audio-only speech pre-training). [concurrent]
8. <a id="ref-8"></a>Zhang, Z., Zhou, L., Ao, J., Liu, S., Dai, L., Li, J., et al. “SpeechUT: Bridging Speech and Text with Hidden-Unit for Encoder-Decoder Based Speech-Text Pre-training.” *arXiv preprint*, 2022. arXiv:[2210.03730](https://arxiv.org/abs/2210.03730). Overlapping authors; second source the target credits for the phoneme-to-unit model (Sec. III-C). [concurrent]
9. <a id="ref-9"></a>Akbari, H., Yuan, L., Qian, R., Chuang, W., Chang, S., Cui, Y., et al. “VATT: Transformers for Multimodal Self-Supervised Learning from Raw Video, Audio and Text.” *Advances in Neural Information Processing Systems*, 2021, 34, 24206-24221. arXiv:[2104.11178](https://arxiv.org/abs/2104.11178). Prior; joint video, audio and text learning outside speech recognition, cited by the target.
10. <a id="ref-10"></a>Kalantari, S., Dean, D., Ghaemmaghami, H., Sridharan, S., Fookes, C. “Cross Database Training of Audio-Visual Hidden Markov Models for Phone Recognition.” *Interspeech*, 2015. doi:[10.21437/Interspeech.2015-202](https://doi.org/10.21437/Interspeech.2015-202). Prior; audio-stream models trained on external audio-only databases. [wiki: isca-kalantari15-xdb](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kalantari15-xdb/article.md) [wiki: isca-kalantari15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kalantari15_interspeech/article.md)
11. <a id="ref-11"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). Prior; auxiliary audio-only training set. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md)
12. <a id="ref-12"></a>Qu, L., Weber, C., Wermter, S. “LipSound: Neural Mel-spectrogram Reconstruction for Lip Reading.” *Interspeech*, 2019. doi:[10.21437/Interspeech.2019-1393](https://doi.org/10.21437/Interspeech.2019-1393). Prior; recognizer stage pre-trained on LibriSpeech. [wiki: isca-qu19-lipsound](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-qu19-lipsound/article.md)
13. <a id="ref-13"></a>Qu, L., Weber, C., Wermter, S. “LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading.” *IEEE Transactions on Neural Networks and Learning Systems*, 2024, 35, 2772-2782. doi:[10.1109/TNNLS.2022.3191677](https://doi.org/10.1109/TNNLS.2022.3191677). arXiv:[2112.04748](https://arxiv.org/abs/2112.04748). Prior; recognizer stage pre-trained on LibriSpeech. [wiki: arxiv-2112.04748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.04748/article.md)
14. <a id="ref-14"></a>Pan, X., Chen, P., Gong, Y., Zhou, H., Wang, X., Lin, Z. “Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition.” *Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2022, 4491-4503. doi:[10.18653/v1/2022.acl-long.308](https://doi.org/10.18653/v1/2022.acl-long.308). arXiv:[2203.07996](https://arxiv.org/abs/2203.07996). Prior; deciding prior for M03 (wav2vec 2.0 front end pre-trained on Libri-Light). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/leveraging-unimodal-self-supervised-learning-for-multimodal-audio-visual-speech-recognition) [wiki: arxiv-2203.07996](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2203.07996/article.md) [wiki: doi-10.18653-v1-2022.acl-long.308](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2022.acl-long.308/article.md)
15. <a id="ref-15"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Prior; deciding prior for M12 (ten runs per experiment, mean and standard deviation). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md)
16. <a id="ref-16"></a>Ao, J., Wang, R., Zhou, L., Wang, C., Ren, S., Wu, Y., et al. “SpeechT5: Unified-Modal Encoder-Decoder Pre-Training for Spoken Language Processing.” *Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2022, 5723-5738. doi:[10.18653/v1/2022.acl-long.393](https://doi.org/10.18653/v1/2022.acl-long.393). arXiv:[2110.07205](https://arxiv.org/abs/2110.07205). Prior from overlapping authors; speech-text pre-training without video.
17. <a id="ref-17"></a>Kumar, Y., Sahrawat, D., Maheshwari, S., Mahata, D., Stent, A., Yin, Y., et al. “Harnessing GANs for Zero-Shot Learning of New Classes in Visual Speech Recognition.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2020, 34, 2645-2652. doi:[10.1609/aaai.v34i03.5649](https://doi.org/10.1609/aaai.v34i03.5649). arXiv:[1901.10139](https://arxiv.org/abs/1901.10139). Prior; TTS-driven synthetic training video. [wiki: arxiv-1901.10139](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1901.10139/article.md)
18. <a id="ref-18"></a>Sen, B., Agarwal, A., Mukhopadhyay, R., Namboodiri, V., Jawahar, C. V. “Personalized One-Shot Lipreading for an ALS Patient.” *arXiv preprint*, 2021. arXiv:[2111.01740](https://arxiv.org/abs/2111.01740). Prior; TTS-driven synthetic training video. [wiki: arxiv-2111.01740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2111.01740/article.md)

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
- [`components/M02/text-in-visual-speech-pretraining.csv`](../../components/M02/text-in-visual-speech-pretraining.csv): M02 topic "text-in-visual-speech-pretraining", every candidate paper with its decision (31 slot-filled, 1157 pattern match, usual design in 262, 2 read in full)
- [`components/M03/audio-only-speech-corpus-in-non-acoustic-recognizer-training.csv`](../../components/M03/audio-only-speech-corpus-in-non-acoustic-recognizer-training.csv): M03 topic "audio-only-speech-corpus-in-non-acoustic-recognizer-training", every candidate paper with its decision (1526 slot-filled, 23 pattern match, usual design in 1254, 2 read in full)
- [`components/M12/avsr-noise-and-run-variability-protocol.csv`](../../components/M12/avsr-noise-and-run-variability-protocol.csv): M12 topic "avsr-noise-and-run-variability-protocol", every candidate paper with its decision (6960 slot-filled, 349 pattern match, usual design in 183, 3 read in full)


## More reviews in Lip & face video

- [A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction](../a-data-efficient-and-easy-to-use-lip-language-interface-based-on-wearable-motion-capture-and-speech/) (2024). First wearable sentence decoder trained only on sentences spliced from word recordings: 92.0% on 93 spoken sentences; but trials were voiced and it can only pick among those 93 sentences.
- [A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition](../a-study-of-dropout-induced-modality-bias-on-robustness-to-missing-video-frames-for-audio-visual-spee/) (2024). Best MISP2021 audio-visual result without external data at publication (21.53% vs 24.58% CER), likely carried by a retrained baseline; its missing-video distillation repeats an earlier teacher idea.
- [AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model](../akvsr-audio-knowledge-empowered-visual-speech-recognition-by-compressing-audio-knowledge-of-a-pretrained-model/) (2024). The quantized audio memory is a standard memory-recall design; its gains repeat over a no-memory baseline, but the LRS3 state-of-the-art claim and the edge over distillation do not hold.
- [AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation](../av2av-direct-audio-visual-speech-to-audio-visual-speech-translation-with-unified-audio-visual-speech/) (2024). New best on LRS3-T audio-visual speech translation (50.9 vs 45.2 BLEU) and the first direct system to output translated speech with a face; the lead rests on far more training speech.
- [Conformers are All You Need for Visual Speech Recognition](../conformers-are-all-you-need-for-visual-speech-recognition/) (2024). New best LRS3 lip-reading WER at release (12.8% vs 17.0%), still the lowest in recent comparison tables; the gain comes from training throughput and private data, not better visual features.
- [Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation](../efficient-training-for-multilingual-visual-speech-recognition-pre-training-with-discretized-visual-s/) (2024). New best mTEDx lip-reading WER in four languages with one model (42.7% vs 56.3% Spanish); gains come mostly from more labels and a multilingual encoder; the time saving is unproven.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
