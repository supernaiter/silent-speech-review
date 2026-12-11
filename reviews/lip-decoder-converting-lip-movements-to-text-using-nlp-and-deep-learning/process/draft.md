# LIP DECODER: Converting Lip Movements to Text Using NLP and Deep Learning

V Priya, Sayanthi Mondal, Mouli Janghel, Dhraavani K, Gayatri Tanuja G. International Research Journal of Modernization in Engineering Technology and Science 7(9), 3068-3074, 2025. [doi:10.56726/IRJMETS83126](https://doi.org/10.56726/IRJMETS83126)

## Verdict

The paper's 82.6% average word recognition accuracy, 78.9% for Kannada to 85.2% for English [[1]](#ref-1), shares no measure with any other result, at publication or today: HT2K, its corpus, is used by no other study and its speakers, vocabulary, size and test partition are never given (Appendix), whereas the nearest earlier Indian-language results, 84.6% on 500 Bengali words [[2]](#ref-2) and 91.90% on five Kannada words [[3]](#ref-3), describe their corpora. The changed component, the training corpus (M01), is not reported: none of 6 earlier Indian-language lip readers covers more than one Indian language (Appendix), so five languages would be new, but only the language list can be checked. Evaluation (M12) is behind: 4 of those 6 state corpus size and test partition (Appendix), the paper states neither, and the LRS2, LRS3 and LRW evaluation announced in the Abstract has no result. Every word error rate in Table 4.1 is exactly 100 minus the accuracy beside it<!--calc-->, so the table carries one measure, not two.

## Against the field, component by component

### M01 Training data: one corpus for five languages

**Usual approach:** each earlier Indian-language lip reader records its own corpus for one Indian language and states its size, from 12 Marathi words by 10 speakers [[4]](#ref-4) to 500 Bengali words by 150 speakers [[2]](#ref-2); 6 of 6 state size and 2 add English [[5]](#ref-5) [[6]](#ref-6) (Appendix). The paper pools Hindi, Tamil, Telugu, Kannada and English in HT2K [[1]](#ref-1).

**State of the art:** LipBengal (2024), the largest earlier Indian-language corpus with a decoder result: 150 speakers, LipNet at 84.6% word accuracy on a 60/20/20 split [[2]](#ref-2); no study reports on HT2K (Appendix).

No section counts HT2K's speakers, videos, words or hours. The authors themselves attribute the lower Kannada and Telugu accuracy to "limited data" (Sec. 4.1), so the per-language amounts are the main confound of Table 4.1, and they are absent. The paper's own survey credits the multilingual design to Singh et al. (2024), who "developed a multilingual back end for Hindi, Tamil, and Telugu lip reading" (Sec. 2.3, reference 9); that reference gives no DOI, and no paper of that title appeared at ICME 2024. Verdict: not reported; the design is new among the 6 earlier studies (Appendix), but a corpus that is only named cannot carry an advance.

### M12 Evaluation: undisclosed test set, announced benchmarks without results

**Usual approach:** splits of 70/30 [[4]](#ref-4), 60/20/20 [[2]](#ref-2) and 80/20 [[7]](#ref-7), or 12 held-out speakers [[5]](#ref-5): 4 of 6 earlier Indian-language lip readers state size and partition together (Appendix). The paper states neither.

**State of the art:** LipBengal's 84.6% (2024) on a stated split is the nearest reference [[2]](#ref-2); it does not compare with 82.6%, because vocabulary, speakers and split differ or are unknown.

The missing partition undoes three conclusions. "Speaker independence was validated" (Sec. 4.2) rests on no speaker split. Sec. 4.3 says the system "achieved higher accuracy for Indian languages" and that LRW- and LRS2-trained models "performed poorly on Indian lip movements", with no number or named model. The announced LRS2, LRS3 and LRW evaluation (Abstract) has no result in Sec. IV. Word error rate counts insertions, so it equals 100 minus word accuracy only when none occur; identical complements in all five rows indicate the error column was derived from the accuracy column<!--calc-->. Verdict: behind against the best comparable work: four earlier studies, all read, state the partition the paper omits.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | HT2K: Hindi, Tamil, Telugu, Kannada and English videos; speakers, words, size and recording conditions not stated | Own corpus for one Indian language with its size stated (6) | LipBengal: 500 Bengali words, 150 speakers, LipNet 84.6% word accuracy (2024) [[2]](#ref-2) | not reported |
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
| M12 Evaluation | Accuracy and its complement as WER on HT2K; no partition or test size; LRS2, LRS3, LRW announced without results | Corpus size and test partition stated together (4) | LipBengal 84.6% word accuracy on a 60/20/20 split (2024) [[2]](#ref-2) | behind |
| M13 Device and cost | 0.9 s per video sequence; hardware not stated | Offline evaluation | – | standard |

## Where the claims outrun the evidence

- **Novelty.** "A novel approach to multilingual lip-reading" (Abstract) sits beside the paper's own reference 9 and a published Marathi and Gujarati tool, reference 21 [[8]](#ref-8); lip reading followed by machine translation, also without a translation score, appeared in 2024 [[9]](#ref-9) (Appendix).
- **Which network.** Sec. 3.2 to 3.4 give backbones, decoders and detectors as alternatives, and Sec. V adds Bi-GRUs; Table 4.1 is tied to none.
- **Translation and language model.** Sec. I promises text "in the user's selected language" and Sec. 3.4 a decoder "trained with language models"; Sec. IV scores neither.
- **References.** Reference 4 is listed as Interspeech 2018; it appeared at Interspeech 2017 [[10]](#ref-10). Reference 21 names only its sixth author [[8]](#ref-8).

## What the field needs next

- M01: a datasheet for HT2K: speakers, utterances, words and hours per language, and release terms.
- M12: a speaker-disjoint split with per-language test sizes, word error rate with insertions, the LRS2, LRS3 and LRW numbers, and a same-data baseline such as LipNet [[2]](#ref-2).

## Questions for the authors

- How many speakers, videos and distinct words or sentences does HT2K hold per language, and is it available?
- How were training and test data separated?
- Which backbone, decoder and face detector produced Table 4.1?
- Where are the LRS2, LRS3 and LRW results?
- Which publication is reference 9?

## Appendix: literature search

- **M01 indian-language-lip-reading-corpora.** Inclusion rule: lip-reading decoders (visual or audio-visual input, text or word-class output) whose own experiments use a language of the Indian subcontinent, first public before 2025-03 (prior to the target's 2025-09; [concurrent] 2025-03 to 2026-03); labelled by the corpus passage: number of Indian languages, corpus size stated or not. Excluded: speech synthesis from lip video, perception studies, reviews, studies that name a language only in related work, studies with no lip-reading result, versions merged by title. Keyword matches: 15 unique studies on the record text (slot-filled 3,882) and 15 records in the main text only. Population: 6 prior studies with source text (Borde et al. 2014, Kumar et al. 2019, Shashidhar et al. 2021, Rudregowda et al. 2023, LipBengal 2024, Prasad et al. 2025) and 2 prior studies from the target's references without source text (Kulkarni and Kirange 2024, Marathi; Naik et al. 2025, Marathi and Gujarati). Corpus size stated: 6 of 6; one Indian language: 6 of 6 (with English added in 2); more than one Indian language: 0 of 6, 1 of 2 without source text by title. Excluded: an Urdu study of 2018 (lip-reading network not trained, reported accuracies from the audio network), Hush-Hush Speak 2019 (speech output), PRAV 2017 (corpus, no Indian-language decoder), a 2021 lip-reading review, Persian, Turkish, Tagalog and Arabic studies, McGurk and neural studies; the target's references 3 and 9 match no published work. [concurrent] and [later]: Kannada, Bangla and Urdu single-language studies, 2026; none covers more than one Indian language. Other studies naming HT2K: 0. Tier: confirmed (design labels per study). Read in full: [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[3]](#ref-3), [[2]](#ref-2), [[7]](#ref-7). Known-item recall: the two real Indian-language decoders in the target's references, 0 of 2 in the collection; both added to the population.
- **M12 indian-language-lip-reading-evaluation.** Inclusion rule: the M01 population, labelled by whether the text states corpus size and test partition (split ratio or held-out speakers) together. Stated: 4 of 6 (Borde et al., Kumar et al., LipBengal, Prasad et al.); size only: 2 of 6 (Shashidhar et al., Rudregowda et al.). Tier: confirmed. Read in full: [[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2), [[7]](#ref-7). Translation after lip reading: [[9]](#ref-9), read at the results passage.

## References

Numbered by first citation. BibTeX in the same order and keys: [lip-decoder-converting-lip-movements-to-text-using-nlp-and-deep-learning.bib](lip-decoder-converting-lip-movements-to-text-using-nlp-and-deep-learning.bib).

1. <a id="ref-1"></a>Priya, V., Mondal, S., Janghel, M., K, D., Tanuja G, G. “LIP DECODER: Converting Lip Movements to Text Using NLP and Deep Learning.” *International Research Journal of Modernization in Engineering Technology and Science (IRJMETS)*, 2025, 7(9), 3068-3074. doi:[10.56726/IRJMETS83126](https://doi.org/10.56726/IRJMETS83126). Target. Volume 07, Issue 09, September 2025. [wiki: irjmets-83126-lipdecoder](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/irjmets-83126-lipdecoder/article.md)
2. <a id="ref-2"></a>Sahed, M. T. R., Aronno, M. H. I., Nyeem, M. M. A., Wahed, M. A., Ahsan, M. M. R., Islam, M. N., et al. “LipBengal: Pioneering Bengali lip-reading dataset for pronunciation mapping through lip gestures.” *Data in Brief*, 2025, 58, 111254. doi:[10.1016/j.dib.2024.111254](https://doi.org/10.1016/j.dib.2024.111254). Prior. 500 Bengali words from 150 speakers; LipNet baseline 84.6% word accuracy on a 60/20/20 split. [wiki: pmc-11750490-lipbengal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11750490-lipbengal/article.md) [wiki: doi-10.1016-j.dib.2024.111254](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.dib.2024.111254/article.md)
3. <a id="ref-3"></a>Rudregowda, S., Patil Kulkarni, S., H L, G., Ravi, V., Krichen, M. “Visual Speech Recognition for Kannada Language Using VGG16 Convolutional Neural Network.” *Acoustics*, 2023, 5(1), 343-353. doi:[10.3390/acoustics5010020](https://doi.org/10.3390/acoustics5010020). Prior. Five Kannada words, VGG16, 91.90% accuracy; no train/test partition stated. [wiki: doi-10.3390-acoustics5010020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-acoustics5010020/article.md)
4. <a id="ref-4"></a>Borde, P., Varpe, A., Manza, R., Yannawar, P. “Recognition of Isolated Words using Zernike and MFCC Features for Audio Visual Speech Recognition.” *International Journal of Speech Technology*, 2014. doi:[10.1007/s10772-014-9257-1](https://doi.org/10.1007/s10772-014-9257-1). arXiv:[1407.1165](https://arxiv.org/abs/1407.1165). Prior. Twelve Marathi city words, 10 speakers, 1,200 utterances, 70/30 split; visual-only 63.88%. [wiki: arxiv-1407.1165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1407.1165/article.md)
5. <a id="ref-5"></a>Kumar, Y., Sahrawat, D., Maheshwari, S., Mahata, D., Stent, A., Yin, Y., et al. “Harnessing GANs for Zero-Shot Learning of New Classes in Visual Speech Recognition.” *arXiv preprint*, 2019. arXiv:[1901.10139](https://arxiv.org/abs/1901.10139). Prior. English OuluVS2 phrases plus three Hindi phrases; 35/5/12 speaker split. [wiki: arxiv-1901.10139](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1901.10139/article.md)
6. <a id="ref-6"></a>Shashidhar, R., Patilkulkarni, S., Murthy, N. S. “Visual Speech Recognition using VGG16 Convolutional Neural Network.” *Research Square preprint*, 2021. doi:[10.21203/rs.3.rs-177220/v1](https://doi.org/10.21203/rs.3.rs-177220/v1). Prior. Kannada and English custom word sets, 24 subjects; 91.90% Kannada, 90.10% English; partition not stated. [wiki: doi-10.21203-rs.3.rs-177220-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-177220-v1/article.md)
7. <a id="ref-7"></a>Prasad, R. K., Kalita, D., Mondal, Z. M., Singh, M. T., Askari, S. M. S., Kalita, C. “Analysis of Lip Reading of Assamese Digits using Deep Learning.” *Science and Technology Journal*, 2025, 13(1). doi:[10.22232/stj.2025.13.01.18](https://doi.org/10.22232/stj.2025.13.01.18). Prior (issue dated January 2025). Ten Assamese digits from 30 volunteers, 80/20 split, CNN+LSTM 83%. [wiki: stj-13-1-18-assamese-lip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/stj-13-1-18-assamese-lip/article.md)
8. <a id="ref-8"></a>Naik, R. R., Verma, J., Zuhair, M., Mehta, P., Kotadia, T., Gautam, S. “Design and Development of a Working Tool for Visual Speech and Speaker Recognition for Marathi and Gujarati Languages.” *Computing, Communication and Learning (CoCoLe 2024), Communications in Computer and Information Science 2317*, 2025, 115-125. doi:[10.1007/978-3-031-79041-6_10](https://doi.org/10.1007/978-3-031-79041-6_10). Prior; the target's reference 21, listed there under Gautam, S. alone.
9. <a id="ref-9"></a>Putcha, S. T. K., Rajam, Y. S. V., Sugamya, K., Gopala, S. “Text Extraction and Translation Through Lip Reading using Deep Learning.” *International Journal of Advanced Computer Science and Applications (IJACSA)*, 2024, 15(6). doi:[10.14569/IJACSA.2024.01506156](https://doi.org/10.14569/IJACSA.2024.01506156). Prior. GRID lip reading followed by machine translation; 75% accuracy, no translation score. [wiki: doi-10.14569-ijacsa.2024.01506156](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.14569-ijacsa.2024.01506156/article.md)
10. <a id="ref-10"></a>Stafylakis, T., Tzimiropoulos, G. “Combining Residual Networks with LSTMs for Lipreading.” *Interspeech 2017*, 2017, 3652-3656. doi:[10.21437/Interspeech.2017-85](https://doi.org/10.21437/Interspeech.2017-85). arXiv:[1703.04105](https://arxiv.org/abs/1703.04105). Prior; the target's reference 4, listed there as Interspeech 2018, Hyderabad. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/combining-residual-networks-with-lstms-for-lipreading) [wiki: arxiv-1703.04105](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1703.04105/article.md) [wiki: isca-stafylakis17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17_lipread/article.md) [wiki: isca-stafylakis17-resnetlstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17-resnetlstm/article.md)
