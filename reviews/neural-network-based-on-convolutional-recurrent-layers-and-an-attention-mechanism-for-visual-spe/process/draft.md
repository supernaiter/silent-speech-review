# Neural Network Based on Convolutional, Recurrent Layers and an Attention Mechanism for Visual Speech Recognition

Darya Makar, Maxim Vashkevich. Doklady BGUIR 24(1), 75-82, 2026 (in Russian). [doi:10.35596/1729-7648-2026-24-1-75-82](https://doi.org/10.35596/1729-7648-2026-24-1-75-82)

## Verdict

On AVLetters2 with five-fold speaker-held-out testing, the paper's 14.3% mean accuracy [[1]](#ref-1) was 22.5 points below the best earlier result at publication, the 36.8% mean of ten runs that Petridis et al. obtained on the same three-train, one-validation, one-test split [[2]](#ref-2), and no later result on this protocol has moved that mark (Appendix)<!--calc-->. The one changed component, a CNN encoder with a bidirectional GRU and attention pooling, is behind: all four earlier systems evaluated on this protocol score higher, and the design is the deep lip-reading recipe the paper itself cites [[3]](#ref-3). The claimed gain over the corpus authors does not hold: the paper credits them with 8.0%, while their own text gives 0.21 speaker-independent [[4]](#ref-4). The explanation offered for the gap to Petridis et al., that they feed difference frames, is contradicted by their own table, where raw images alone give the 36.8%.

## Against the field, component by component

### M06 Network: CNN, bidirectional GRU and attention pooling for speaker-independent letter lip-reading

**Usual approach:** of 12 earlier AVLetters2 recognizers, 8 use hand-engineered features with an HMM, kernel or random-forest classifier, 4 learn their features, and none combines a CNN with a recurrent back end (Appendix). The paper trains its CNN-GRU-attention model end to end from scratch. Outside this corpus the combination is ordinary: a CNN encoder, LSTM and attention over the visual sequence were the core of [[3]](#ref-3), which the paper cites for attention.

**State of the art:** Petridis et al. (2019) report 36.8% (s.d. 2.9, ten runs; best run 42.6%) with a fully connected encoder and BLSTM, video only, on the same split [[2]](#ref-2). The gap is 22.5 points, about eight times their run-to-run spread<!--calc-->. Even the paper's best fold, 31.9%, is below that mean (Fig. 5). Higher AVLetters2 numbers use other conditions: 75.87% with audio in training and four training speakers [[5]](#ref-5), 91.2% speaker-dependent [[6]](#ref-6), and 98.65% with no stated speaker separation [[7]](#ref-7).

Four earlier results on the five-fold speaker-held-out protocol exceed 14.3%: the corpus authors' 0.21 for active appearance models with HMMs (Sec. 3 of [[4]](#ref-4)), 25.9% for LBP-TOP with a kernel sparse classifier [[8]](#ref-8), 31.2% for a temporal multimodal RBM [[9]](#ref-9), and 36.8% [[2]](#ref-2), the last three as listed in Table 4 of [[2]](#ref-2). Being the first CNN-recurrent model on this corpus (Appendix) earns nothing when a fully connected model on the same split scores more than twice as high<!--calc-->. Verdict: behind, against the best comparable work.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced letters filmed for the AVLetters2 corpus | Corpus recordings [[4]](#ref-4) | – | standard |
| M02 Training-only supervision | Letter labels only | Utterance class labels | – | standard |
| M03 Training and adaptation | From scratch; TPE hyperparameter search | From-scratch supervised training | – | standard |
| M04 Use-time action | Voiced letters, video only at test | Video of voiced speech | – | standard |
| M05 Sensors | Lip-region crop, 64x96; normalization not stated | Mouth-region video crops | – | standard |
| M06 Processing and decoding | Three conv blocks, bidirectional GRU, intra-attention pooling | Hand-crafted features with HMM, kernel or forest classifier, of 12 prior (8) | [[2]](#ref-2) (2019): 36.8%, same split, ten runs | behind |
| M07 Lexicon and LM | Closed set of 26 letters, no language model | Closed-set classifier | – | standard |
| M08 Output | One of 26 letters | 26-way letter class | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Corpus labels | Corpus labels | – | standard |
| M12 Evaluation | Five folds, 3 train / 1 validation / 1 test speaker; one run per fold | Split of [[2]](#ref-2), which runs ten times | – | standard |
| M13 Device and cost | No parameter count or cost | Not stated | – | not reported |

## Where the claims outrun the evidence

- "Significant improvement" over the corpus authors (Experiments): the 8.0% attributed to Cox et al. matches neither of their figures. Their Sec. 3 gives a best speaker-independent mean of 0.21 for their best HMM configuration, above 14.3%; their Table 2 held-out column averages 0.083, and Petridis et al. list 8.3 [[4]](#ref-4), [[2]](#ref-2)<!--calc-->. The 6.3-point difference is called a relative improvement; relative to 8.0% it is 79%<!--calc-->. With one run per fold and fold accuracies from 3.9% to 31.9%, no test of the difference is given.
- The gap to Petridis et al. is explained by their "current frame and difference frame" input (Experiments), hence the conclusion that preprocessing matters. In their Table 4 the raw-image stream alone gives 36.8%, the two-stream model 35.0% and the difference stream 28.9% [[2]](#ref-2). The step they do take against speaker appearance, subtracting each utterance's mean image before z-normalization (Sec. 5.2), is not mentioned, and the paper states no normalization of its own.
- Fold 5 (3.9%, chance about 3.85%) is attributed to the test speaker's dark skin (Experiments; Fig. 5). One held-out speaker confounds skin tone with every other trait of that speaker; no colour, grayscale or normalization control is run. The authors themselves propose speaker adaptation and pretrained features (Conclusion, item 4) and concede the accuracy is too low for practical use (item 3).
- The paper says few works report this protocol (Experiments) and cites two; Table 4 of Petridis et al. lists two more [[8]](#ref-8), [[9]](#ref-9). "Comparable" with early work (Conclusion, item 3) understates the gap: the first result on this protocol, 0.21 in 2008 [[4]](#ref-4), is higher.

## What the field needs next

- M05 and M06: the same CNN-GRU-attention model with the per-utterance mean-image subtraction and z-normalization of [[2]](#ref-2), on the same split, to separate architecture from input normalization.
- M12: ten runs per fold as in [[2]](#ref-2), hyperparameters searched on the validation speaker only, and all five fold accuracies reported.
- M03: a pretrained visual front end, as the authors propose, tested on fold 5 to tell appearance from the small number of training speakers.

## Questions for the authors

- On which data was the TPE objective computed: each fold's validation speaker or the test folds? How many trials, and does one configuration serve all five folds?
- Is the input colour or grayscale, which lip detector is used, and is any per-utterance or per-speaker normalization applied?
- Which figure in Cox et al. gives 8.0%?
- How many parameters does the model have?

## Appendix: literature search

Population: every record whose main text or component text names AVLetters2, merged by real title (28 candidate studies in the collection, each decided: 10 included with the target, 18 excluded for audio at test, unsupervised-only use, mention only, a thesis collecting included papers, surveys, or other corpora), plus AVLetters2 decoders cited by the target and earlier results listed in Table 4 of [[2]](#ref-2) (3 included from outside the collection). Dated against 2026-03: prior before 2025-09, [concurrent] 2025-09 to 2026-09, [later] after; 12 prior studies, 0 [concurrent] besides the target, 0 [later]. Keyword scan over every source text (reference lists cut): avletters 2, avletters-2, avl2; every match read at the matching passage.

- M06, avletters2-speaker-independent-letter-recognition; inclusion rule: recognizers that report a visual-only test result on AVLetters2 (any protocol, the A-F subset included), labelled by design and by protocol (five-fold speaker-held-out 26-letter accuracy of [[4]](#ref-4), or another split); audio at test, unsupervised-only use, mention-only records, theses and surveys excluded. Topic table: pattern match 28 unique studies, slot-filled 7,345. Labels, prior (12): hand-engineered features with HMM, kernel or forest classifier 8; learned features 4 [[9]](#ref-9), [[5]](#ref-5), [[2]](#ref-2), [[7]](#ref-7); CNN with a recurrent back end 0; attention over the sequence 0. On the five-fold speaker-held-out protocol 4 of 12, all above 14.3% (Cox et al. by Sec. 3; its Table 2 column averages 0.083). Known-item recall 1.0 (2 of 2 AVLetters2 decoders cited by the target and present in the collection). Read: [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5), [[3]](#ref-3), [[7]](#ref-7).
- Standing: AVLetters2 26-letter accuracy, five-fold speaker-held-out, video only in training and test; audio-trained, speaker-dependent and unstated splits reported separately.

## References

Numbered by first citation. BibTeX in the same order and keys: [neural-network-based-on-convolutional-recurrent-layers-and-an-attention-mechanism-for-visual-spe.bib](neural-network-based-on-convolutional-recurrent-layers-and-an-attention-mechanism-for-visual-spe.bib).

1. <a id="ref-1"></a>Makar, D., Vashkevich, M. “Neural Network Based on Convolutional, Recurrent Layers and an Attention Mechanism for Visual Speech Recognition.” *Doklady BGUIR*, 2026, 24(1), 75-82. doi:[10.35596/1729-7648-2026-24-1-75-82](https://doi.org/10.35596/1729-7648-2026-24-1-75-82). Target; in Russian with an English abstract. [wiki: bguir-2026-makarvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/bguir-2026-makarvsr/article.md) [wiki: w7133723049-doklady](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w7133723049-doklady/article.md)
2. <a id="ref-2"></a>Petridis, S., Wang, Y., Ma, P., Li, Z., Pantic, M. “End-to-End Visual Speech Recognition for Small-Scale Datasets.” *Pattern Recognition Letters*, 2020, 131, 421-427. doi:[10.1016/j.patrec.2020.01.022](https://doi.org/10.1016/j.patrec.2020.01.022). arXiv:[1904.01954](https://arxiv.org/abs/1904.01954). Fully connected encoder and BLSTM; 36.8% mean of ten runs on the AVLetters2 five-fold speaker-held-out protocol. [wiki: arxiv-1904.01954](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.01954/article.md)
3. <a id="ref-3"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017, 3444-3453. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). CNN visual encoder, LSTM and attention; cited by the target as [4]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md) [wiki: cvf-chung17-lipreadwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-chung17-lipreadwild/article.md)
4. <a id="ref-4"></a>Cox, S., Harvey, R., Lan, Y., Newman, J., Theobald, B. “The challenge of multispeaker lip-reading.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP 2008)*, 2008, 179-184. <https://www.isca-archive.org/avsp_2008/cox08_avsp.html> AVLetters2 corpus and its five-fold speaker-held-out protocol. [wiki: isca-cox08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cox08_avsp/article.md)
5. <a id="ref-5"></a>Hu, D., Nie, F., Li, X. “Dense Multimodal Fusion for Hierarchically Joint Representation.” *arXiv preprint*, 2018. arXiv:[1810.03414](https://arxiv.org/abs/1810.03414). 75.87% on AVLetters2 with video-only input after audio-visual training, four speakers train. [wiki: arxiv-1810.03414](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.03414/article.md)
6. <a id="ref-6"></a>Pei, Y., Kim, T., Zha, H. “Unsupervised Random Forest Manifold Alignment for Lipreading.” *IEEE International Conference on Computer Vision (ICCV)*, 2013, 129-136. doi:[10.1109/ICCV.2013.23](https://doi.org/10.1109/ICCV.2013.23). Speaker-dependent AVLetters2 split; cited by the target as [6].
7. <a id="ref-7"></a>Ait Khayi, Y., El Ogri, O., El-Mekkaoui, J., Benslimane, M., Hjouji, A. “Automatic lipreading using convolutional neural networks and orthogonal moments.” *Mathematical Modeling and Computing*, 2025, 12(1), 90-100. doi:[10.23939/mmc2025.01.090](https://doi.org/10.23939/mmc2025.01.090). 98.65% on AVLetters2 with a split not stated as speaker-held-out. [wiki: doi-10.23939-mmc2025.01.090](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.23939-mmc2025.01.090/article.md)
8. <a id="ref-8"></a>Frisky, A. Z. K., Wang, C., Santoso, A., Wang, J. “Lip-based visual speech recognition system.” *International Carnahan Conference on Security Technology (ICCST)*, 2015, 315-319. doi:[10.1109/CCST.2015.7389703](https://doi.org/10.1109/CCST.2015.7389703). LBP-TOP with a kernel sparse representation classifier; 25.9% on the AVLetters2 speaker-held-out protocol as listed by Petridis et al.
9. <a id="ref-9"></a>Hu, D., Li, X., Lu, X. “Temporal Multimodal Learning in Audiovisual Speech Recognition.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2016, 3574-3582. doi:[10.1109/CVPR.2016.389](https://doi.org/10.1109/CVPR.2016.389). Recurrent temporal multimodal RBM; 31.2% on AVLetters2 as listed by Petridis et al.
