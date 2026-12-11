# Neural Network Based on Convolutional, Recurrent Layers and an Attention Mechanism for Visual Speech Recognition

Darya Makar, Maxim Vashkevich. Doklady BGUIR 24(1), 75-82, 2026 (in Russian). [doi:10.35596/1729-7648-2026-24-1-75-82](https://doi.org/10.35596/1729-7648-2026-24-1-75-82)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced letters filmed for the AVLetters2 corpus | Corpus recordings [@cox2008challenge] |  | ● Standard (Corpus used as released.) |
| M02 Teacher signal | Letter labels only | Utterance class labels |  | ● Standard (No auxiliary targets.) |
| M03 Train / calibrate | From scratch; TPE hyperparameter search | From-scratch supervised training |  | ● Standard (Search objective data not stated.) |
| M04 Use-time act | Voiced letters, video only at test | Video of voiced speech |  | ● Standard (Audio unused.) |
| M05 Sensing | Lip-region crop, 64x96; normalization not stated | Mouth-region video crops |  | ● Standard (Per-utterance mean-image subtraction of [@petridis2020endtoend] not used or not reported.) |
| M06 Decoding | Three conv blocks, bidirectional GRU, intra-attention pooling | Hand-crafted features with HMM, kernel or forest classifier, of 12 prior | 8 of 12 | ▼ Behind (Four earlier results on the same protocol exceed 14.3%; best 36.8% [@petridis2020endtoend].) |
| M07 Runtime aids | Closed set of 26 letters, no language model | Closed-set classifier |  | ● Standard (Isolated, pre-segmented utterances.) |
| M08 Output | One of 26 letters | 26-way letter class |  | ● Standard (Chance about 3.85%.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Corpus labels | Corpus labels |  | ● Standard (No relabelling.) |
| M12 Evaluation | Five folds, 3 train / 1 validation / 1 test speaker; one run per fold | Split of [@petridis2020endtoend], which runs ten times |  | ● Standard (Same split as the best prior; no repeated runs; claims discussed below.) |
| M13 Hardware & limits | No parameter count or cost | Not stated |  | ✕ Not reported (Model size not given.) |

</details>

## Verdict

On AVLetters2 with five-fold speaker-held-out testing, the paper's 14.3% mean accuracy [[1]](#ref-1) was 22.5 points below the best earlier result at publication, the 36.8% mean of ten runs that Petridis et al. obtained on the same three-train, one-validation, one-test split [[2]](#ref-2), and no later result on this protocol has moved that mark (Appendix)<!--calc-->. The one changed component, a CNN encoder with a bidirectional GRU and attention pooling, is behind: the one earlier system on the identical split scores more than twice as high, three earlier speaker-held-out results under looser protocols also score higher, and the CNN-recurrent-attention combination follows [[3]](#ref-3), with attention used for pooling rather than decoding<!--calc-->. The claimed gain over the corpus authors rests on a figure, 8.0%, that appears nowhere in their paper: against their best speaker-independent mean (0.21) the gain reverses, and only against the held-out column of their Table 2 (0.083) does it survive [[4]](#ref-4)<!--calc-->. Its explanation of that gap, difference frames, is contradicted by Petridis et al.'s own table.

## Against the field, component by component

### M06 Network: CNN, bidirectional GRU and attention pooling for speaker-independent letter lip-reading

**Usual approach:** of 12 earlier AVLetters2 recognizers, 8 use hand-engineered features with an HMM, kernel or random-forest classifier, 4 learn their features, and none combines a CNN with a recurrent back end (Appendix). Outside this corpus the combination is ordinary: a CNN encoder, LSTM and attention were the core of [[3]](#ref-3), which the paper cites; there attention serves character decoding, here it pools for one label.

**State of the art:** Petridis et al. (2019) report 36.8% (s.d. 2.9, ten runs; best run 42.6%) with a fully connected encoder and BLSTM, video only, on the same split [[2]](#ref-2). The gap is 22.5 points, about eight times their run-to-run spread<!--calc-->. Even the paper's best fold, 31.9%, is below that mean (Fig. 5). Higher AVLetters2 numbers use other conditions: 75.87% with audio in training and four training speakers [[5]](#ref-5), 91.2% speaker-dependent [[6]](#ref-6), and 98.65% with no stated speaker separation [[7]](#ref-7).

Only Petridis et al. use the identical split. Three other earlier speaker-held-out results exceed 14.3%; the first two train on four speakers with no validation speaker: the corpus authors' 0.21 for active appearance models with HMMs, the best of their configurations (Sec. 3 of [[4]](#ref-4)); 31.2% for a temporal multimodal RBM whose weights are initialised from an audio-visual autoencoder (Secs. 4.1, 4.3 of [[8]](#ref-8)); and 25.9% for LBP-TOP with a kernel sparse classifier, whose split is known only from Petridis et al.'s listing [[9]](#ref-9). Petridis et al. list the last two in the maximum column of their Table 4. Verdict: behind, against the best comparable work, with the three looser-protocol results pointing the same way.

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

- "Significant improvement" over the corpus authors (Experiments): the 8.0% attributed to Cox et al. matches neither of their figures: Sec. 3 gives 0.21 for their best HMM configuration, above 14.3%; Table 2 held-out column averages 0.083, and Petridis et al. list 8.3 [[4]](#ref-4), [[2]](#ref-2)<!--calc-->. The 6.3-point difference is called a relative improvement; relative to 8.0% it is 79%<!--calc-->. With one run per fold and fold accuracies from 3.9% to 31.9%, no test of the difference is given.
- The gap to Petridis et al. is explained by their "current frame and difference frame" input (Experiments), hence the conclusion that preprocessing matters. In their Table 4 the raw-image stream alone gives 36.8%, the two-stream model 35.0% and the difference stream 28.9% [[2]](#ref-2). The step they do take against speaker appearance, subtracting each utterance's mean image before z-normalization (Sec. 5.2), is not mentioned, and the paper states no normalization of its own.
- Fold 5 (3.9%, chance about 3.85%) is attributed to the test speaker's dark skin (Experiments; Fig. 5). One held-out speaker confounds skin tone with every other trait of that speaker; no colour, grayscale or normalization control is run. The authors themselves propose speaker adaptation and pretrained features (Conclusion, item 4) and concede the accuracy is too low for practical use (item 3).
- "Few" works report this setting (Experiments): two more are listed in Table 4 of Petridis et al. [[9]](#ref-9), [[8]](#ref-8). "Comparable" with early work (Conclusion, item 3) understates the gap: the 2008 result, 0.21 [[4]](#ref-4), is higher.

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

Population: every record whose main text or component text names AVLetters2, merged by real title (34 candidate studies in the collection, each decided: 10 included with the target, 24 excluded for audio at test, unsupervised-only use, mention only, a thesis collecting included papers, surveys, or other corpora), plus AVLetters2 decoders cited by the target and earlier results listed in Table 4 of [[2]](#ref-2) (3 included from outside the collection). Dated against 2026-03: prior before 2025-09, [concurrent] 2025-09 to 2026-09, [later] after; 12 prior studies, 0 [concurrent] besides the target, 0 [later]. Keyword scan over every source text (reference lists cut): avletters2 with optional spaces or hyphen (including the extracted spelling "A VLetters2"), avl2; every match read at the matching passage.

- M06, avletters2-speaker-independent-letter-recognition; inclusion rule: recognizers that report a visual-only test result on AVLetters2 (any protocol, the A-F subset included), labelled by design and by protocol (five-fold speaker-held-out 26-letter accuracy of [[4]](#ref-4), or another split); audio at test, unsupervised-only use, mention-only records, theses and surveys excluded. Topic table: pattern match 34 unique studies, slot-filled 7,345. Labels, prior (12): hand-engineered features with HMM, kernel or forest classifier 8; learned features 4 [[8]](#ref-8), [[5]](#ref-5), [[2]](#ref-2), [[7]](#ref-7); CNN with a recurrent back end 0; attention over the sequence 0. Speaker-held-out 26-letter accuracy: 1 of 12 on the identical split [[2]](#ref-2), 3 held out under looser protocols (four training speakers in [[4]](#ref-4), [[8]](#ref-8); split of [[9]](#ref-9) as listed by Petridis et al.), all above 14.3% (Cox et al. by Sec. 3; its Table 2 column averages 0.083). Bear et al. 2015 (included, hand-engineered) train on one speaker and score word correctness, so its 15.2 cross-speaker figure listed in Table 2 of [[8]](#ref-8) is not used for standing. Known-item recall 1.0 (2 of 2 AVLetters2 decoders cited by the target and present in the collection). Read: [[2]](#ref-2), [[4]](#ref-4), [[8]](#ref-8), [[5]](#ref-5), [[3]](#ref-3), [[7]](#ref-7); [[9]](#ref-9) as listed by Petridis et al.
- Standing: AVLetters2 26-letter accuracy, five-fold speaker-held-out, video only in training and test; audio-trained, speaker-dependent and unstated splits reported separately.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Makar, D., Vashkevich, M. “Neural Network Based on Convolutional, Recurrent Layers and an Attention Mechanism for Visual Speech Recognition.” *Doklady BGUIR*, 2026, 24(1), 75-82. doi:[10.35596/1729-7648-2026-24-1-75-82](https://doi.org/10.35596/1729-7648-2026-24-1-75-82). Target; in Russian with an English abstract. [wiki: bguir-2026-makarvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/bguir-2026-makarvsr/article.md) [wiki: w7133723049-doklady](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w7133723049-doklady/article.md)
2. <a id="ref-2"></a>Petridis, S., Wang, Y., Ma, P., Li, Z., Pantic, M. “End-to-End Visual Speech Recognition for Small-Scale Datasets.” *Pattern Recognition Letters*, 2020, 131, 421-427. doi:[10.1016/j.patrec.2020.01.022](https://doi.org/10.1016/j.patrec.2020.01.022). arXiv:[1904.01954](https://arxiv.org/abs/1904.01954). Fully connected encoder and BLSTM; 36.8% mean of ten runs on the AVLetters2 five-fold speaker-held-out protocol. [wiki: arxiv-1904.01954](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.01954/article.md)
3. <a id="ref-3"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017, 3444-3453. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). CNN visual encoder, LSTM and attention; cited by the target as [4]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md) [wiki: cvf-chung17-lipreadwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-chung17-lipreadwild/article.md)
4. <a id="ref-4"></a>Cox, S., Harvey, R., Lan, Y., Newman, J., Theobald, B. “The challenge of multispeaker lip-reading.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP 2008)*, 2008, 179-184. <https://www.isca-archive.org/avsp_2008/cox08_avsp.html> AVLetters2 corpus and its five-fold speaker-held-out protocol. [wiki: isca-cox08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cox08_avsp/article.md)
5. <a id="ref-5"></a>Hu, D., Nie, F., Li, X. “Dense Multimodal Fusion for Hierarchically Joint Representation.” *arXiv preprint*, 2018. arXiv:[1810.03414](https://arxiv.org/abs/1810.03414). 75.87% on AVLetters2 with video-only input after audio-visual training, four speakers train. [wiki: arxiv-1810.03414](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.03414/article.md)
6. <a id="ref-6"></a>Pei, Y., Kim, T., Zha, H. “Unsupervised Random Forest Manifold Alignment for Lipreading.” *IEEE International Conference on Computer Vision (ICCV)*, 2013, 129-136. doi:[10.1109/ICCV.2013.23](https://doi.org/10.1109/ICCV.2013.23). Speaker-dependent AVLetters2 split; cited by the target as [6].
7. <a id="ref-7"></a>Ait Khayi, Y., El Ogri, O., El-Mekkaoui, J., Benslimane, M., Hjouji, A. “Automatic lipreading using convolutional neural networks and orthogonal moments.” *Mathematical Modeling and Computing*, 2025, 12(1), 90-100. doi:[10.23939/mmc2025.01.090](https://doi.org/10.23939/mmc2025.01.090). 98.65% on AVLetters2 with a split not stated as speaker-held-out. [wiki: doi-10.23939-mmc2025.01.090](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.23939-mmc2025.01.090/article.md)
8. <a id="ref-8"></a>Hu, D., Li, X., Lu, X. “Temporal Multimodal Learning in Audiovisual Speech Recognition.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2016, 3574-3582. doi:[10.1109/CVPR.2016.389](https://doi.org/10.1109/CVPR.2016.389). Recurrent temporal multimodal RBM initialised from an audio-visual autoencoder; four AVLetters2 speakers train, one tests; 31.21% visual.
9. <a id="ref-9"></a>Frisky, A. Z. K., Wang, C., Santoso, A., Wang, J. “Lip-based visual speech recognition system.” *International Carnahan Conference on Security Technology (ICCST)*, 2015, 315-319. doi:[10.1109/CCST.2015.7389703](https://doi.org/10.1109/CCST.2015.7389703). LBP-TOP with a kernel sparse representation classifier; 25.9% on the AVLetters2 speaker-held-out protocol as listed by Petridis et al.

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
- [`components/M06/avletters2-speaker-independent-letter-recognition.csv`](../../components/M06/avletters2-speaker-independent-letter-recognition.csv): M06 topic "avletters2-speaker-independent-letter-recognition", every candidate paper with its decision (7345 slot-filled, 34 pattern match, usual design in 8, 6 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
