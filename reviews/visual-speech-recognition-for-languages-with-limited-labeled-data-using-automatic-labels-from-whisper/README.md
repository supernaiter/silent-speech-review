# Visual Speech Recognition for Languages with Limited Labeled Data using Automatic Labels from Whisper

Jeong Hun Yeo, Minsu Kim, Shinji Watanabe, Yong Man Ro. ICASSP 2024 (first public September 2023). [doi:10.1109/ICASSP48485.2024.10446720](https://doi.org/10.1109/ICASSP48485.2024.10446720) · [arXiv:2309.08535](https://arxiv.org/abs/2309.08535)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Found voiced video: mTEDx, VoxCeleb2, AVSpeech | Recorded or found voiced video |  | ● Standard (No new recording.) |
| M02 Teacher signal | Whisper labels for 1,002 h unlabelled video plus 285 h human labels | Human target-language labels; 27 of 27 prior | 27 of 27 | ▲ Ahead (Ahead by design and result; English precedent.) |
| M03 Train / calibrate | English-pretrained lip reader, fine-tuned per language | English pretraining, then fine-tuning |  | ● Standard (Baseline of Kim et al. 2023.) |
| M04 Use-time act | Voiced speech, video only at test | Voiced speech video |  | ● Standard (As in the field.) |
| M05 Sensing | 96x96 mouth crops | Mouth crops |  | ● Standard (As in the field.) |
| M06 Decoding | ResNet-18, Conformer, Transformer decoder, CTC/attention | Conformer CTC/attention |  | ● Standard (Unchanged.) |
| M07 Runtime aids | Beam 40, no external LM | Beam search, optional LM |  | ● Standard (Prior best used an LM.) |
| M08 Output | Text, 1,000 subwords | Text |  | ● Standard (As in the field.) |
| M09 Confirmation | None | None offline |  | – Not applicable (Offline study.) |
| M10 Correction | None | None offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Human mTEDx test transcripts | Human test transcripts |  | ● Standard (Added labels' error unmeasured.) |
| M12 Evaluation | WER and CER, one run per row | One WER per system |  | ● Standard (Leads exceed known spread.) |
| M13 Hardware & limits | 2-4 RTX 3090 GPUs | Hardware stated or omitted |  | ● Standard (As in the field.) |

</details>

## Verdict

At publication the paper [[1]](#ref-1) set the best visual-only mTEDx error rates in all four of its languages, for example Spanish 45.71% word error rate (WER) against 56.30% for the best prior system [[2]](#ref-2); its character error rates also beat prior Zinonos et al. [[3]](#ref-3) (Spanish 25.90% vs 32.80%); today a [concurrent] multilingual model trained on this paper's labels, with 5,512 h of pretraining instead of 3,448 h, leads in Spanish at 42.7%, Italian and French [[4]](#ref-4), while the paper's Portuguese 47.89% remains the best in the comparison set (Appendix). The one component it changes, the source of target-language training labels, is ahead, confirming the authors' priority claim (Sec. 1): none of the 27 earlier continuous lip-reading studies in a language other than English trained on speech-recogniser transcripts (Appendix), although the recipe existed for English [[5]](#ref-5), [[2]](#ref-2). The gain belongs to the added data, not the model: the human-label baseline has the same WERs as Kim et al.'s baseline, and the automatic labels lower it by 6.95 to 14.20 points, against 0.33 to 2.94 points that Kim et al. gain on it from labelled audio-text data<!--calc-->. The claim that automatic labelling can replace human labelling (Sec. 5) outruns its one test, in which French loses 4.08 WER points (Table 3)<!--calc-->. The error of the 1,002 h of labels actually added is never measured (Table 1).

## Against the field, component by component

### M02 Training-only supervision: source of target-language labels

**Usual approach:** All 27 earlier continuous lip-reading studies in a language other than English trained on human-provided target-language labels, as in Mandarin CMLR systems [[6]](#ref-6), the Korean OLKAVS corpus [[7]](#ref-7) and Ma et al. [[2]](#ref-2) (Appendix). The paper instead runs Whisper language identification and transcription over about 4,500 h of unlabelled non-English VoxCeleb2 and AVSpeech video, keeping 1,002 h in four languages.

**State of the art:** Kim, Yeo et al. 2024 [[4]](#ref-4) [concurrent], one multilingual model trained on this paper's labels with 5,512 h of pretraining (3,448 h here), reach 42.7% WER in Spanish, 49.7% in Italian and 55.2% in French on mTEDx, 3.0, 2.1 and 3.1 points below this paper; in Portuguese this paper's 47.89% stays ahead of their 50.6%<!--calc-->.

Recogniser transcripts of unlabelled video were established for English: Afouras et al. discarded non-English VoxCeleb2 clips and trained on transcripts of the rest [[5]](#ref-5), and Ma et al. selected English AVSpeech by language identification and used the 641 h in pre-training every non-English system, including the four mTEDx languages [[2]](#ref-2); [concurrent] Auto-AVSR scaled the English recipe [[8]](#ref-8). The nearest non-English precedents do not close the gap: Hearing Lips distils speech recognisers into a Mandarin lip reader but trains on human CMLR labels [[9]](#ref-9), and CNVSRC 2023 [[10]](#ref-10) [later] builds Mandarin training text with a recogniser plus a manual check. The verdict is ahead by design and by result: on four separate test sets the paper beats the best prior system by 5.61 to 13.61 WER points<!--calc-->, while that system's standard deviation over ten runs is 0.3 points in Spanish and 0.7 in Italian [[2]](#ref-2).

The credit is label-matched on WER: the paper's human-label-only rows (Table 5: French 65.25%, Italian 60.40%, Spanish 59.91%) carry Kim et al.'s baseline values (65.25%, 60.40%, 59.90%) for the same English-pretrained Conformer [[11]](#ref-11), although training hours are stated differently (Portuguese 93 h there, 82 h here). Adding the automatic labels lowers WER by 10.7%, 14.3%, 23.7% and 19.4% relative in French, Italian, Spanish and Portuguese<!--calc-->, most where AVSpeech adds the most hours, 270 h in Spanish and 329 h in Portuguese (Table 1).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Found voiced video: mTEDx, VoxCeleb2, AVSpeech | Recorded or found voiced video | – | standard |
| M02 Training-only supervision | Whisper labels for 1,002 h unlabelled video plus 285 h human labels | Human target-language labels; 27 of 27 prior (27) | [[4]](#ref-4) Es 42.7% WER (5,512 h pretraining); Pt still this paper, 47.89% | ahead |
| M03 Training and adaptation | English-pretrained lip reader, fine-tuned per language | English pretraining, then fine-tuning | – | standard |
| M04 Use-time action | Voiced speech, video only at test | Voiced speech video | – | standard |
| M05 Sensors | 96x96 mouth crops | Mouth crops | – | standard |
| M06 Processing and decoding | ResNet-18, Conformer, Transformer decoder, CTC/attention | Conformer CTC/attention | – | standard |
| M07 Lexicon and LM | Beam 40, no external LM | Beam search, optional LM | – | standard |
| M08 Output | Text, 1,000 subwords | Text | – | standard |
| M09 Confirmation | None | None offline | – | not applicable |
| M10 Correction | None | None offline | – | not applicable |
| M11 Reference construction | Human mTEDx test transcripts | Human test transcripts | – | standard |
| M12 Evaluation | WER and CER, one run per row | One WER per system | – | standard |
| M13 Device and cost | 2-4 RTX 3090 GPUs | Hardware stated or omitted | – | standard |

## Where the claims outrun the evidence

- "The human-labeling process could be replaced by the automated labeling process" (Sec. 5) rests on Table 3, where French trained on Whisper labels reaches 69.33% WER against 65.25% with human labels, 6.3% relative worse, and character error rate rises from 42.93% to 49.22%<!--calc-->. Table 2 lists only the four target languages, so the re-labelled pool appears limited to them, plausibly easier to identify than YouTube video in many languages<!--calc-->.
- "A labeling error of roughly lower than 12% WER is acceptable" (Sec. 2.3) is drawn from four error rates between 7.55% and 11.69% (Table 2); no point above 12% is tested.
- The Portuguese gain over Kim et al. is stated as "about 10.9%" (Sec. 3.4.1); Table 4 gives 58.57% minus 47.89%, or 10.68 points<!--calc-->.
- Sec. 3.4.2 says VoxCeleb2 labels improve all languages, but the Portuguese gain is 0.63 points from 9 h, which the authors call marginal (Sec. 3.4.2) and which is comparable to the 0.3 to 0.7-point standard deviations reported on mTEDx [[2]](#ref-2)<!--calc-->.

## What the field needs next

- M11: a hand-transcribed sample of the added labels per language, and a sweep of injected label error to locate the tolerance the paper asserts.
- M02: a language with no human training labels at all, trained on automatic labels only and tested on human transcripts.
- M12: removal of mTEDx test talks and speakers from the YouTube pools, with repeated runs.

## Questions for the authors

- Were mTEDx test talks or speakers in the automatically labelled clips?
- How many clips did language identification keep per language, and were Whisper outputs filtered beyond the character check (Sec. 2.3)?
- Were the mTEDx-only rows of Table 5 retrained, given hours that differ from Kim et al.'s identical rows, and how many runs stand behind each row?

## Appendix: literature search

**M02, asr-labels-for-non-english-lip-reading.** Inclusion rule: machine text decoders of lip video or audio-visual speech that recognise continuous speech (sentences or phrase sequences) in a language other than English, first public before 2023-03-15 (the target was first public on 2023-09-15; window applied by day); versions merged by title; each study labelled by the source of its target-language training labels, human-provided (prompted scripts, subtitles or manual transcripts) or transcripts produced by a speech recogniser from the video's own audio. Isolated-unit classification (including fixed in-car commands, CI-AVSR), lip-to-speech, perception studies, surveys and English-only decoders are excluded; automatic transcripts of added English video count as English labels; machine-translated targets are not recognition labels.

Counts: 31 unique studies slot filled for this component over 7,388 scanned; keyword candidates (lip-reading terms plus a non-English language or corpus name): 448 records, 327 unique studies; a title scan of the whole collection added six records, and the target's reference list eleven decoders; 465 records decided, 36 records included, 27 unique prior studies. Usual design: human-provided target-language labels, 27 of 27 prior studies (confirmed, unique studies); recogniser transcripts in the target language, 0 of 27; one of the 27 (Ma et al.) adds automatically transcribed English video, and one (Hearing Lips) distils a speech recogniser while training on human labels. 17 of the 27 were checked in their main text for automatic-label wording; 10 have no source text in the collection and are labelled from their recorded corpus description. Prior studies first public in March 2023: MuAViC, MixSpeech, the NPU-ASLP MISP 2022 system and Zinonos et al., all with human labels. [Concurrent]: Auto-AVSR (English automatic labels), Kim et al. 2023 (human labels plus audio-text data), Kim, Yeo et al. 2024 (this paper's labels), Burchi et al. 2024 (Whisper labels) [[12]](#ref-12). [Later]: CNVSRC 2023 (recogniser text with a manual check).

Papers read in full or at the matching passage: [[2]](#ref-2), [[5]](#ref-5) and [[3]](#ref-3) (deciding priors and prior comparator), [[4]](#ref-4) (state of the art, [concurrent]), [[11]](#ref-11) ([concurrent] baseline rows), [[12]](#ref-12) ([concurrent] adopter); [[9]](#ref-9) and [[10]](#ref-10) at the matching passage. Known-item recall: 8 of 8 seeds found, recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Yeo, J. H., Kim, M., Watanabe, S., Ro, Y. M. “Visual Speech Recognition for Languages with Limited Labeled Data using Automatic Labels from Whisper.” *ICASSP 2024 - 2024 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10471-10475. doi:[10.1109/ICASSP48485.2024.10446720](https://doi.org/10.1109/ICASSP48485.2024.10446720). arXiv:[2309.08535](https://arxiv.org/abs/2309.08535). [wiki: arxiv-2309.08535](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.08535/article.md)
2. <a id="ref-2"></a>Ma, P., Petridis, S., Pantic, M. “Visual Speech Recognition for Multiple Languages in the Wild.” *Nature Machine Intelligence*, 2022, 4(11), 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)
3. <a id="ref-3"></a>Zinonos, A., Haliassos, A., Ma, P., Petridis, S., Pantic, M. “Learning Cross-Lingual Visual Speech Representations.” *ICASSP 2023 - 2023 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10094585](https://doi.org/10.1109/ICASSP49357.2023.10094585). arXiv:[2303.09455](https://arxiv.org/abs/2303.09455). [concurrent] [wiki: arxiv-2303.09455](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.09455/article.md)
4. <a id="ref-4"></a>Kim, M., Yeo, J. H., Park, S. J., Rha, H., Ro, Y. M. “Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation.” *Proceedings of the 32nd ACM International Conference on Multimedia (MM '24)*, 2024, 1311-1320. doi:[10.1145/3664647.3681221](https://doi.org/10.1145/3664647.3681221). arXiv:[2401.09802](https://arxiv.org/abs/2401.09802). [concurrent] [wiki: arxiv-2401.09802](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.09802/article.md)
5. <a id="ref-5"></a>Afouras, T., Chung, J. S., Zisserman, A. “ASR is All You Need: Cross-Modal Distillation for Lip Reading.” *ICASSP 2020 - 2020 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 2143-2147. doi:[10.1109/ICASSP40776.2020.9054253](https://doi.org/10.1109/ICASSP40776.2020.9054253). arXiv:[1911.12747](https://arxiv.org/abs/1911.12747). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/asr-is-all-you-need-cross-modal-distillation-for-lip-reading) [wiki: arxiv-1911.12747](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.12747/article.md)
6. <a id="ref-6"></a>Zhao, Y., Xu, R., Song, M. “A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading.” *Proceedings of the ACM Multimedia Asia (MMAsia '19)*, 2019, 1-6. doi:[10.1145/3338533.3366579](https://doi.org/10.1145/3338533.3366579). arXiv:[1908.04917](https://arxiv.org/abs/1908.04917). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cascade-sequence-to-sequence-model-for-chinese-mandarin-lip-reading) [wiki: arxiv-1908.04917](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.04917/article.md) [wiki: doi-10.1145-3338533.3366579](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3338533.3366579/article.md)
7. <a id="ref-7"></a>Park, J., Hwang, J., Choi, K., Lee, S., Ahn, J. H., Park, R., et al. “OLKAVS: An Open Large-Scale Korean Audio-Visual Speech Dataset.” *ICASSP 2024 - 2024 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 6385-6389. doi:[10.1109/ICASSP48485.2024.10446901](https://doi.org/10.1109/ICASSP48485.2024.10446901). arXiv:[2301.06375](https://arxiv.org/abs/2301.06375). [wiki: arxiv-2301.06375](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.06375/article.md)
8. <a id="ref-8"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *ICASSP 2023 - 2023 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
9. <a id="ref-9"></a>Zhao, Y., Xu, R., Wang, X., Hou, P., Tang, H., Song, M. “Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2020, 34(04), 6917-6924. doi:[10.1609/aaai.v34i04.6174](https://doi.org/10.1609/aaai.v34i04.6174). arXiv:[1911.11502](https://arxiv.org/abs/1911.11502). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/hearing-lips-improving-lip-reading-by-distilling-speech-recognizers) [wiki: arxiv-1911.11502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.11502/article.md) [wiki: doi-10.1609-aaai.v34i04.6174](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v34i04.6174/article.md)
10. <a id="ref-10"></a>Chen, C., Liu, Z., Li, X., Li, L., Wang, D. “CNVSRC 2023: The First Chinese Continuous Visual Speech Recognition Challenge.” *arXiv preprint*, 2024. arXiv:[2406.10313](https://arxiv.org/abs/2406.10313). [later] [wiki: arxiv-2406.10313](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10313/article.md)
11. <a id="ref-11"></a>Kim, M., Yeo, J. H., Choi, J., Ro, Y. M. “Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge.” *2023 IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023, 15313-15325. doi:[10.1109/ICCV51070.2023.01409](https://doi.org/10.1109/ICCV51070.2023.01409). arXiv:[2308.09311](https://arxiv.org/abs/2308.09311). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-for-low-resource-languages-by-learning-and-combining-general-speech-knowledge-and-langua) [wiki: arxiv-2308.09311](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.09311/article.md) [wiki: cvf-kim23-lowresource-lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-kim23-lowresource-lipread/article.md) [wiki: cvf23-kim_lowres](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-kim_lowres/article.md) [wiki: doi-10.1109-iccv51070.2023.01409](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-iccv51070.2023.01409/article.md)
12. <a id="ref-12"></a>Burchi, M., Puvvada, K. C., Balam, J., Ginsburg, B., Timofte, R. “Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer.” *ICASSP 2024 - 2024 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10211-10215. doi:[10.1109/ICASSP48485.2024.10445891](https://doi.org/10.1109/ICASSP48485.2024.10445891). arXiv:[2405.12983](https://arxiv.org/abs/2405.12983). [concurrent] [wiki: arxiv-2405.12983](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.12983/article.md)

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
- [`components/M02/asr-labels-for-non-english-lip-reading.csv`](../../components/M02/asr-labels-for-non-english-lip-reading.csv): M02 topic "asr-labels-for-non-english-lip-reading", every candidate paper with its decision (31 slot-filled, 327 pattern match, usual design in 27, 6 read in full)


## More reviews in Lip & face video

- [A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction](../a-data-efficient-and-easy-to-use-lip-language-interface-based-on-wearable-motion-capture-and-speech/) (2024). First wearable sentence decoder trained only on sentences spliced from word recordings: 92.0% on 93 spoken sentences; but trials were voiced and it can only pick among those 93 sentences.
- [A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition](../a-study-of-dropout-induced-modality-bias-on-robustness-to-missing-video-frames-for-audio-visual-spee/) (2024). Best MISP2021 audio-visual result without external data at publication (21.53% vs 24.58% CER), likely carried by a retrained baseline; its missing-video distillation repeats an earlier teacher idea.
- [AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model](../akvsr-audio-knowledge-empowered-visual-speech-recognition-by-compressing-audio-knowledge-of-a-pretrained-model/) (2024). The quantized audio memory is a standard memory-recall design; its gains repeat over a no-memory baseline, but the LRS3 state-of-the-art claim and the edge over distillation do not hold.
- [AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation](../av2av-direct-audio-visual-speech-to-audio-visual-speech-translation-with-unified-audio-visual-speech/) (2024). New best on LRS3-T audio-visual speech translation (50.9 vs 45.2 BLEU) and the first direct system to output translated speech with a face; the lead rests on far more training speech.
- [Conformers are All You Need for Visual Speech Recognition](../conformers-are-all-you-need-for-visual-speech-recognition/) (2024). New best LRS3 lip-reading WER at release (12.8% vs 17.0%), still the lowest in recent comparison tables; the gain comes from training throughput and private data, not better visual features.
- [Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation](../efficient-training-for-multilingual-visual-speech-recognition-pre-training-with-discretized-visual-s/) (2024). New best mTEDx lip-reading WER in four languages with one model (42.7% vs 56.3% Spanish); gains come mostly from more labels and a multilingual encoder; the time saving is unproven.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
