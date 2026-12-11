# LIP DECODER: Converting Lip Movements to Text Using NLP and Deep Learning

V Priya, Sayanthi Mondal, Mouli Janghel, Dhraavani K, Gayatri Tanuja G. International Research Journal of Modernization in Engineering Technology and Science 7(9), 3068-3074, 2025. [doi:10.56726/IRJMETS83126](https://doi.org/10.56726/IRJMETS83126)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | HT2K: Hindi, Tamil, Telugu, Kannada and English videos; speakers, words, size and recording conditions not stated | Own corpus for one Indian language with its size stated | 4 of 4 | ✕ Not reported (One earlier study, known by title, covers two Indian languages (Appendix); the corpus is only named.) |
| M02 Teacher signal | Transcription per sequence | Human transcripts |  | ● Standard |
| M03 Train / calibrate | Supervised training on HT2K with cropping, flipping and temporal jitter | Supervised training on the study's own corpus |  | ● Standard |
| M04 Use-time act | Voiced speech video | Voiced speech video |  | ● Standard |
| M05 Sensing | Lip crop after Dlib or MTCNN face detection, grayscale or RGB | Mouth-region crop video |  | ● Standard |
| M06 Decoding | 3D-CNN, ResNet-18 or MobileNet; Transformer encoder; Transformer or CTC decoder; configuration behind the results not named | Convolutional front-end with a recurrent or Transformer back-end |  | ✕ Not reported |
| M07 Runtime aids | Decoder trained with an unnamed language model; subword tokens | Language model named with its weight |  | ✕ Not reported |
| M08 Output | Text in the target language; translation layer described, no translation evaluated | Text in the spoken language |  | ● Standard (Lip reading followed by machine translation appeared in 2024 [@putcha2024translation].) |
| M09 Confirmation | None (offline) | None |  | – Not applicable |
| M10 Correction | None (offline) | None |  | – Not applicable |
| M11 Eval reference | Corpus transcriptions as reference | Corpus transcripts |  | ● Standard |
| M12 Evaluation | Accuracy and its complement as WER on HT2K; no partition or test size; LRS2, LRS3, LRW announced without results | Corpus size and test partition stated together | 3 of 4 | ▼ Behind (Borde et al., Kumar et al. and LipBengal state the partition.) |
| M13 Hardware & limits | 0.9 s per video sequence; hardware not stated | Offline evaluation |  | ● Standard |

</details>

## Verdict

The paper's 82.6% average word recognition accuracy, 78.9% for Kannada to 85.2% for English [[1]](#ref-1), shares no measure with any other result, at publication or today: HT2K, its corpus, is used by no other study and its speakers, vocabulary, size and test partition are never given (Appendix); the nearest earlier Indian-language results, 84.6% on 500 Bengali words [[2]](#ref-2) and 91.90% on five Kannada words [[3]](#ref-3), describe their corpora. The changed component, the training corpus (M01), is not reported: of 6 earlier Indian-language lip readers, one, a Marathi and Gujarati tool [[4]](#ref-4), covers two Indian languages and the rest one each (Appendix), so five would be new, but only the language list can be checked. Evaluation (M12) is behind: 3 of the 4 earlier studies examined state corpus size and test partition (Appendix), the paper states neither, and the LRS2, LRS3 and LRW evaluation announced in the Abstract has no result. Table 4.1's word error rate is exactly 100 minus the accuracy in every row<!--calc-->, so the table carries one measure, not two.

## Against the field, component by component

### M01 Training data: one corpus for five languages

**Usual approach:** each earlier Indian-language lip reader records its own corpus for one Indian language and states its size, from 12 Marathi words by 10 speakers [[5]](#ref-5) to 500 Bengali words by 150 speakers [[2]](#ref-2); 4 of 4 examined state size, 2 add English [[6]](#ref-6) [[7]](#ref-7), and one study known by its title covers Marathi and Gujarati [[4]](#ref-4) (Appendix). The paper pools Hindi, Tamil, Telugu, Kannada and English in HT2K [[1]](#ref-1).

**State of the art:** LipBengal (2024), the largest earlier Indian-language corpus with a decoder result: 150 speakers, LipNet at 84.6% word accuracy on a 60/20/20 split [[2]](#ref-2); no study reports on HT2K (Appendix).

No section counts HT2K's speakers, videos, words or hours; the authors themselves attribute the lower Kannada and Telugu accuracy to "limited data" (Sec. 4.1), so the per-language amounts are the main confound of Table 4.1 The survey's own multilingual precedent, Singh et al. (2024) on Hindi, Tamil and Telugu (Sec. 2.3, reference 9), is among the survey references that match no publication (below). Verdict: not reported; five languages would exceed the two of the earlier Marathi and Gujarati tool (Appendix), but a corpus that is only named cannot carry an advance.

### M12 Evaluation: undisclosed test set, announced measures without results

**Usual approach:** splits of 70/30 [[5]](#ref-5) and 60/20/20 [[2]](#ref-2), or 12 held-out speakers [[6]](#ref-6): 3 of 4 earlier Indian-language lip readers examined state size and partition together (Appendix), as does the [concurrent] Assamese study [[8]](#ref-8). The paper states neither.

**State of the art:** LipBengal's 84.6% (2024) on a stated split is the nearest reference [[2]](#ref-2), not comparable with 82.6%: vocabulary, speakers and split differ or are unknown.

"Speaker independence was validated" (Sec. 4.2) rests on no speaker split. Sec. 4.3 says the system "achieved higher accuracy for Indian languages" and that English-trained models "performed poorly on Indian lip movements", with no number. The announced LRS2, LRS3 and LRW evaluation (Abstract) has no result in Sec. IV, nor do the character error rate and sentence accuracy that Sec. I names as metrics. The paper does not define word recognition accuracy; the error column is its exact complement in all five rows<!--calc-->. Verdict: behind, typical of the field: three earlier studies, all read [[5]](#ref-5) [[6]](#ref-6) [[2]](#ref-2), state size and partition together; the best of them, LipBengal, uses a 60/20/20 split.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | HT2K: Hindi, Tamil, Telugu, Kannada and English videos; speakers, words, size and recording conditions not stated | Own corpus for one Indian language with its size stated (4) | – | not reported |
| M02 Training-only supervision | Transcription per sequence | Human transcripts | – | standard |
| M03 Training and adaptation | Supervised training on HT2K with cropping, flipping and temporal jitter | Supervised training on the study's own corpus | – | standard |
| M04 Use-time action | Voiced speech video | Voiced speech video | – | standard |
| M05 Sensors | Lip crop after Dlib or MTCNN face detection, grayscale or RGB | Mouth-region crop video | – | standard |
| M06 Processing and decoding | 3D-CNN, ResNet-18 or MobileNet; Transformer encoder; Transformer or CTC decoder; configuration behind the results not named | Convolutional front-end with a recurrent or Transformer back-end | – | not reported |
| M07 Lexicon and LM | Decoder trained with an unnamed language model; subword tokens | Language model named with its weight | – | not reported |
| M08 Output | Text in the target language; translation layer described, no translation evaluated | Text in the spoken language | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Corpus transcriptions as reference | Corpus transcripts | – | standard |
| M12 Evaluation | Accuracy and its complement as WER on HT2K; no partition or test size; LRS2, LRS3, LRW announced without results | Corpus size and test partition stated together (3) | – | behind |
| M13 Device and cost | 0.9 s per video sequence; hardware not stated | Offline evaluation | – | standard |

## Where the claims outrun the evidence

- **Novelty.** "A novel approach to multilingual lip-reading" (Abstract) sits beside a published Marathi and Gujarati tool, reference 21 [[4]](#ref-4); lip reading followed by machine translation, also without a translation score, appeared in 2024 [[9]](#ref-9) (Appendix).
- **Average.** The five accuracies of Table 4.1 average 81.9%<!--calc-->, not the stated 82.6% (Sec. 4.1), and no weighting is given.
- **Unscored parts.** Backbones, decoders and detectors are given as alternatives (Sec. 3.2 to 3.4); the translation layer and language model are not scored (Sec. IV).
- **References.** Of survey references 1 to 11, references 1-3 and 5-10 match no publication with the stated title, authors and venue; reference 9 sets ICME 2024 in Brisbane, which hosted ICME 2023. Reference 4 appeared at Interspeech 2017 in Stockholm, not 2018 in Hyderabad, and combines residual networks with LSTMs, not the Bi-GRUs Sec. 2.2 gives it [[10]](#ref-10).

## What the field needs next

- M01: a datasheet for HT2K: speakers, words and hours per language.
- M12: a speaker-disjoint split with per-language test sizes, defined accuracy and error measures, the LRS2, LRS3 and LRW numbers, and a same-data baseline such as LipNet [[2]](#ref-2).

## Questions for the authors

- How many speakers and words does HT2K hold per language?
- How were training and test data separated, and how is the 82.6% average weighted?
- Where are the LRS2, LRS3 and LRW results, and the character error rate and sentence accuracy?
- Which publications are references 1-3 and 5-10?

## Appendix: literature search

- **M01 indian-language-lip-reading-corpora.** Inclusion rule: lip-reading decoders (visual or audio-visual input, text or word-class output) whose own experiments use a language of the Indian subcontinent, first public before 2025-03 (prior to the target's 2025-09; [concurrent] 2025-03 to 2026-03); labelled by the corpus passage: number of Indian languages, corpus size stated or not. Excluded: speech synthesis from lip video, perception studies, reviews, studies that name a language only in related work, studies with no lip-reading result; versions merged by title, and reports of one group's experiment on one corpus counted once. Keyword matches: 15 unique studies (slot-filled 3,882), plus 15 records from the main text. Population: 4 prior studies examined (Borde et al. 2014; Kumar et al. 2019; the Kannada group's three reports of one corpus, 2021 to 2023; LipBengal 2024) and 2 prior studies known from the target's references, classified by title (Kulkarni and Kirange 2024, Marathi; Naik et al. 2025, Marathi and Gujarati). Corpus size stated: 4 of 4; one Indian language: 4 of 4 (English added in 2); two Indian languages: 1 of 2 classified by title. Excluded: an Urdu study of 2018 (lip-reading network not trained), Hush-Hush Speak 2019 (speech output), PRAV 2017 (no Indian-language decoder), a 2021 review, Persian, Turkish, Tagalog and Arabic studies, McGurk and neural studies; target references 3 and 9 match no publication. [concurrent]: the Assamese study (online 2025-09) [[8]](#ref-8), one language; Zero-AVSR [[11]](#ref-11) trains on 82 languages including Hindi, Tamil, Telugu and Kannada, with no Indian-language test result. [later]: Kannada, Bangla and Urdu single-language studies, 2026. Other studies naming HT2K: 0. Tier: confirmed (design labels per study). Read in full: [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[3]](#ref-3), [[2]](#ref-2). Known-item recall: the two real Indian-language decoders in the target's references, 0 of 2 in the collection; both added to the population.
- **M12 indian-language-lip-reading-evaluation.** Inclusion rule: the M01 population, labelled by whether the text states corpus size and test partition (split ratio or held-out speakers) together. Stated: 3 of 4 (Borde et al., Kumar et al., LipBengal); size only: 1 of 4 (the Kannada group). [concurrent] Assamese study: both stated. Tier: confirmed. Read in full: [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2), [[8]](#ref-8). Translation after lip reading: [[9]](#ref-9), read at the results passage.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Priya, V., Mondal, S., Janghel, M., K, D., Tanuja G, G. “LIP DECODER: Converting Lip Movements to Text Using NLP and Deep Learning.” *International Research Journal of Modernization in Engineering Technology and Science (IRJMETS)*, 2025, 7(9), 3068-3074. doi:[10.56726/IRJMETS83126](https://doi.org/10.56726/IRJMETS83126). Target. Volume 07, Issue 09, September 2025. [wiki: irjmets-83126-lipdecoder](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/irjmets-83126-lipdecoder/article.md)
2. <a id="ref-2"></a>Sahed, M. T. R., Aronno, M. T. I., Nyeem, H., Wahed, M. A., Ahsan, T., Islam, R. R., et al. “LipBengal: Pioneering Bengali lip-reading dataset for pronunciation mapping through lip gestures.” *Data in Brief*, 2025, 58, 111254. doi:[10.1016/j.dib.2024.111254](https://doi.org/10.1016/j.dib.2024.111254). Prior. 500 Bengali words from 150 speakers; LipNet baseline 84.6% word accuracy on a 60/20/20 split. [wiki: pmc-11750490-lipbengal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11750490-lipbengal/article.md) [wiki: doi-10.1016-j.dib.2024.111254](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.dib.2024.111254/article.md)
3. <a id="ref-3"></a>Rudregowda, S., Patil Kulkarni, S., H L, G., Ravi, V., Krichen, M. “Visual Speech Recognition for Kannada Language Using VGG16 Convolutional Neural Network.” *Acoustics*, 2023, 5(1), 343-353. doi:[10.3390/acoustics5010020](https://doi.org/10.3390/acoustics5010020). Prior. Five Kannada words, VGG16, 91.90%; same group and Kannada corpus as the 2021 reports; no train/test partition stated. [wiki: doi-10.3390-acoustics5010020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-acoustics5010020/article.md)
4. <a id="ref-4"></a>Naik, R. R., Verma, J., Zuhair, M., Mehta, P., Kotadia, T., Gautam, S. “Design and Development of a Working Tool for Visual Speech and Speaker Recognition for Marathi and Gujarati Languages.” *Computing, Communication and Learning (CoCoLe 2024), Communications in Computer and Information Science 2317*, 2025, 115-125. doi:[10.1007/978-3-031-79041-6_10](https://doi.org/10.1007/978-3-031-79041-6_10). Prior; the target's reference 21, listed there under Gautam, S. alone.
5. <a id="ref-5"></a>Borde, P., Varpe, A., Manza, R., Yannawar, P. “Recognition of Isolated Words using Zernike and MFCC Features for Audio Visual Speech Recognition.” *International Journal of Speech Technology*, 2014. doi:[10.1007/s10772-014-9257-1](https://doi.org/10.1007/s10772-014-9257-1). arXiv:[1407.1165](https://arxiv.org/abs/1407.1165). Prior. Twelve Marathi city words, 10 speakers, 1,200 utterances, 70/30 split; visual-only 63.88%. [wiki: arxiv-1407.1165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1407.1165/article.md)
6. <a id="ref-6"></a>Kumar, Y., Sahrawat, D., Maheshwari, S., Mahata, D., Stent, A., Yin, Y., et al. “Harnessing GANs for Zero-Shot Learning of New Classes in Visual Speech Recognition.” *arXiv preprint*, 2019. arXiv:[1901.10139](https://arxiv.org/abs/1901.10139). Prior. English OuluVS2 phrases plus three Hindi phrases; 35/5/12 speaker split. [wiki: arxiv-1901.10139](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1901.10139/article.md)
7. <a id="ref-7"></a>Shashidhar, R., Patilkulkarni, S., Murthy, N. S. “Visual Speech Recognition using VGG16 Convolutional Neural Network.” *Research Square preprint*, 2021. doi:[10.21203/rs.3.rs-177220/v1](https://doi.org/10.21203/rs.3.rs-177220/v1). Prior; earlier report of the same group's Kannada and English corpus (24 subjects); 91.90% Kannada; partition not stated. [wiki: doi-10.21203-rs.3.rs-177220-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-177220-v1/article.md)
8. <a id="ref-8"></a>Prasad, R. K., Kalita, D., Mondal, Z. M., Singh, M. T., Askari, S. M. S., Kalita, C. “Analysis of Lip Reading of Assamese Digits using Deep Learning.” *Science and Technology Journal*, 2025, 13(1). doi:[10.22232/stj.2025.13.01.18](https://doi.org/10.22232/stj.2025.13.01.18). [concurrent] (published online 2025-09-29; issue labelled January 2025). Ten Assamese digits from 30 volunteers, 80/20 split, CNN+LSTM 83%. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/analysis-of-lip-reading-of-assamese-digits-using-deep-learning) [wiki: stj-13-1-18-assamese-lip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/stj-13-1-18-assamese-lip/article.md)
9. <a id="ref-9"></a>Putcha, S. T. K., Rajam, Y. S. V., Sugamya, K., Gopala, S. “Text Extraction and Translation Through Lip Reading using Deep Learning.” *International Journal of Advanced Computer Science and Applications (IJACSA)*, 2024, 15(6). doi:[10.14569/IJACSA.2024.01506156](https://doi.org/10.14569/IJACSA.2024.01506156). Prior. GRID lip reading followed by machine translation; 75% accuracy, no translation score. [wiki: doi-10.14569-ijacsa.2024.01506156](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.14569-ijacsa.2024.01506156/article.md)
10. <a id="ref-10"></a>Stafylakis, T., Tzimiropoulos, G. “Combining Residual Networks with LSTMs for Lipreading.” *Interspeech 2017*, 2017, 3652-3656. doi:[10.21437/Interspeech.2017-85](https://doi.org/10.21437/Interspeech.2017-85). arXiv:[1703.04105](https://arxiv.org/abs/1703.04105). Prior; the target's reference 4, listed there as Interspeech 2018, Hyderabad, pp. 3658-3662, and described as 3D-CNNs with Bi-GRUs. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/combining-residual-networks-with-lstms-for-lipreading) [wiki: arxiv-1703.04105](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1703.04105/article.md) [wiki: isca-stafylakis17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17_lipread/article.md) [wiki: isca-stafylakis17-resnetlstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17-resnetlstm/article.md)
11. <a id="ref-11"></a>Yeo, J. H., Kim, M., Kim, C. W., Petridis, S., Ro, Y. M. “Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations.” *arXiv preprint*, 2025. arXiv:[2503.06273](https://arxiv.org/abs/2503.06273). [concurrent]. Audio-visual training corpus of 82 languages, including Hindi, Tamil, Telugu and Kannada; no Indian-language test result. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/zero-avsr-zero-shot-audio-visual-speech-recognition-with-llms-by-learning-language-agnostic-speech-r) [wiki: arxiv-2503.06273](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.06273/article.md)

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
- [`components/M01/indian-language-lip-reading-corpora.csv`](../../components/M01/indian-language-lip-reading-corpora.csv): M01 topic "indian-language-lip-reading-corpora", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/indian-language-lip-reading-evaluation.csv`](../../components/M12/indian-language-lip-reading-evaluation.csv): M12 topic "indian-language-lip-reading-evaluation", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models](../adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models/) (2025). Behind the best noisy results at publication (6.4% against 4.0% word error, 0 dB babble); first noise-specific adapter switching in AVSR, but its gain is not separated from extra stored parameters.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Analysis of Lip Reading of Assamese Digits using Deep Learning](../analysis-of-lip-reading-of-assamese-digits-using-deep-learning/) (2025). Its 83% on self-recorded Assamese digits shares no measure with earlier work (closest: 88.2% on English digits); augmentation before the data split leaves generalization untested.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
