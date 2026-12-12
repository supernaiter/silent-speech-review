# Lip reading using deep learning in Turkish language

Hadi Pourmousa, Üstün Özen. IAES International Journal of Artificial Intelligence (IJ-AI) 13(3), 3250-3261, 2024. [doi:10.11591/ijai.v13.i3.pp3250-3261](https://doi.org/10.11591/ijai.v13.i3.pp3250-3261)

## Verdict

The headline accuracies, 75%, 71.88% and 79.69% on self-recorded Turkish adjectives (19 classes), nouns (33) and verbs (19) [[1]](#ref-1), share no measure with earlier work; the closest earlier task, 111 Turkish words from 24 speakers, had reached 84.5% with ResNet-18 and a Bi-LSTM [[2]](#ref-2), [[3]](#ref-3), still the highest Turkish word figure today (Appendix). Both changed components are standard: the corpus (M01) is not the first Turkish lip-reading data, as the abstract claims, and the tiled-frame network (M06) drops the recurrent layer that 5 of 9 earlier classifiers of self-recorded word sets use (Appendix) without testing one on the same data. The evaluation (M12) is the weakest part: each test accuracy is computed on one batch from the test generator (Figs. 9, 13, 16), whole numbers of 64ths rather than scores on the stated test set<!--calc-->, so the ranking of verbs above nouns rests on five clips. The claim that the result is good because most word-level studies stay below 75% is contradicted by figures the paper itself cites (Sec. 2).

## Against the field, component by component

### M06 Recognition network: a 2D CNN on tiled frames

**Usual approach:** 5 of 9 earlier classifiers of closed word sets recorded by their authors put a recurrent layer after a convolutional front-end (Appendix), among them Lu and Li [[4]](#ref-4) and Atila and Sabaz [[2]](#ref-2); the same group's 2022 Turkish numbers study used a convolutional network alone (56.25%) [[5]](#ref-5). The paper tiles the 48 lip frames of a word into one 7 × 7 grid for a 2D network, so time survives only as tile position.

**State of the art:** no corpus is shared; the closest matched task is Atila and Sabaz (2022), 84.5% on 111 Turkish words from 24 speakers, as Berkol et al. [[3]](#ref-3) and the paper (Sec. 2) report it; Lu and Li (2019) reached 88.2% with attention and 84.9% with a plain CNN-LSTM on ten English digits [[4]](#ref-4).

The tiling is not new: the paper's ref. 30 placed all lip frames of a MIRACL-VC1 word "sequentially in a single photograph" (Sec. 2). At 224 × 224 grayscale each frame of the grid keeps about 32 pixels per side<!--calc-->. The only baselines are pretrained VGG on adjectives (10%, near the 5.3% chance level<!--calc-->) and Inception-v3 on verbs (64.06%), one subset each (Table 3); a VGG near chance signals failed training, not a better network. Verdict: standard; the paper does not measure what dropping the temporal layer costs or gains (Table 3).

### M12 Evaluation: which test clips were scored

**Usual approach:** 7 of 7 earlier self-recorded word classifiers with source text keep no test set apart from tuning data or do not state the division (Appendix). On paper the target does better: at least 295 training, 25 validation and 20 test clips per class, the test data "not found in the training and validation dataset" (Sec. 3.2).

**State of the art:** the [concurrent] study of Aripin and Setiawan (2024) reports 95.42% on a held-out 10% test portion of ten Indonesian words, every speaker in every portion [[6]](#ref-6).

Figs. 9, 13 and 16 show each test accuracy printed by `model.evaluate` on one batch from `test_generator.next()`; 75%, 71.88%, 79.69% and 64.06% are 48, 46, 51 and 41 sixty-fourths, while Sec. 3.2 implies at least 380 verb and 660 noun test clips<!--calc-->. The model "was run 3 times as there were different results" (Sec. 6), yet one figure per subset is given. On 64 clips the 7.81-point lead of verbs over nouns is five clips, about one standard error of the difference<!--calc-->, so "The verbs dataset performed better than other datasets" (Sec. 6) is not supported. Verdict: standard; a separate test set is described, but only one batch of it is scored.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced Turkish words, 71 words from 72 people, videos sent in by participants | Voiced words recorded by the authors | – | standard |
| M02 Training-only supervision | Prompted word labels | Prompted class labels | – | standard |
| M03 Training and adaptation | Supervised training from scratch, 50 epochs; five rotated copies per video | Supervised training on the authors' recordings | – | standard |
| M04 Use-time action | Voiced word video, audio removed | Voiced speech video | – | standard |
| M05 Sensors | Participant cameras; MediaPipe lip crop, 64 x 64 | Frontal camera with a mouth-region crop | – | standard |
| M06 Processing and decoding | 2D CNN on 48 lip frames tiled into one 7 x 7 grid; no temporal layer | Convolutional front-end with an LSTM or GRU back-end (5) | – | standard |
| M07 Lexicon and LM | Closed sets of 19, 33 and 19 words, scored separately | Closed class set | – | standard |
| M08 Output | Word class | Word or digit class | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Prompted word as reference | Prompted label | – | standard |
| M12 Evaluation | Separate test set stated; each figure from one test batch; speakers not stated; one of three runs | No test set kept apart from training and tuning data, or division not stated (7) | – | standard |
| M13 Device and cost | Offline evaluation | Offline evaluation | – | standard |

## Where the claims outrun the evidence

- **No Turkish data.** "There is no dataset in Turkish for lip reading" (Abstract), yet Sec. 2 describes the authors' own corpus of 20 numbers [[5]](#ref-5) and Atila and Sabaz's word and sentence corpora [[2]](#ref-2); Berkol et al. released 2,335 Turkish instances in January 2023 [[3]](#ref-3).
- **"Good level".** Sec. 7 says most word-level studies stay below 75%; Sec. 2 lists 84.5% [[2]](#ref-2), 85.5% (ref. 30) and 88.5% (ref. 32).
- **Shifting citations.** Ma et al.'s 88.5% is on LRW in Sec. 2 and LRW-1000 in Sec. 6; Elrefaei et al. [[7]](#ref-7) get 79% in Sec. 2 and 70.09% in Sec. 6.
- **Headline.** The abstract gives 71.8% for adjectives, Table 3 gives 75%.

The authors state that the set is small, mostly produced by copying and recorded with many speakers not facing the camera (Sec. 6-7).

## What the field needs next

- M12: scores on the whole test set, with test speakers absent from training and rotated copies kept with their source, as mean and spread over runs.
- M06: on the same division, the tiled-grid network against a frame-sequence model with a Bi-LSTM as in [[2]](#ref-2).
- M01: release of the 71-word corpus, or results on the released set of [[3]](#ref-3), as a shared measure.

## Questions for the authors

- Why is each test figure computed on one batch from the test generator (Figs. 9, 13, 16), and were the test speakers absent from training?
- Do the five rotated copies of a recording stay on one side of the division?
- Which of the three runs is reported, and what did the others give?
- Which devices and frame rates did participants use, and will the corpus be released?

## Appendix: literature search

- **M06 self-recorded-word-lipreading-cnn-recurrent.** Inclusion rule: deep-network classifiers of closed word, phrase or digit sets from camera video recorded by the authors (public benchmarks excluded), dated against the target's first public 2024-09 (issue date; DOI registered 2024-07): prior before 2024-03, [concurrent] 2024-03 to 2025-03; each labelled from its method section: convolutional front-end followed by an LSTM or GRU back-end / other. Population and include decisions from the topic table on self-recorded word lip reading (keyword matches 407 unique studies; slot-filled 6,960); the target and its second copy excluded. Prior population 9: CNN with recurrent back-end 5 (Lu and Li 2019, Jeon and Kim 2022 twice, Axyonov et al. 2023, Atila and Sabaz 2022); other 4 (VGG16 on frame images 2, convolutional network with no temporal layer described 1, LSTM with a feed-forward network 1); none tiles the frames of a word into one image. Atila and Sabaz 2022 and Pourmousa and Özen 2022 have no source text in the collection and are labelled from the descriptions in the target and in Berkol et al.; Elrefaei et al. 2019 (ref. 28) is included but unclassified. Aripin and Setiawan 2024 is [concurrent]. Works the target cites: MIRACL-VC1, LRW, LRW-1000, GRID and AVLetters decoders (refs. 7, 8, 9, 30, 31, 32), Urdu sentence transcription (ref. 52), pre-2016 work (refs. 5, 10), dataset papers (refs. 3, 11-27) and non-decoders excluded; refs. 1 and 4 unclassified. Recall check: a title scan for Turkish over the whole collection added none (the other Turkish entries are a YouTube dataset without a classifier, a [concurrent] YouTube word study and an AVLetters study). Tier: confirmed (design labels per study). Read in full: [[1]](#ref-1), [[3]](#ref-3), [[4]](#ref-4). Known-item recall: 1 of 1 (1.0; Lu and Li 2019).
- **M12 self-recorded-word-lipreading-test-separation.** Inclusion rule: the 7 studies of the topic table with source text first public 2016-01 to 2024-02, labelled from the passage describing the data division: test set kept apart from training and tuning data / training and validation, or train/test with no tuning set / not stated; the three studies labelled from a description in the M06 topic are unclassified here. Keyword matches 407 unique studies (slot-filled 6,960). Test set kept apart 0 of 7; training/validation or train/test only 2; not stated 5. Target label: test set kept apart on paper (at least 295/25/20 clips per class), speaker separation and the side of rotated copies not stated, each reported accuracy computed on one batch of the test generator and equal to a whole number of 64ths, one figure from three runs. Tier: confirmed. Read in full: [[1]](#ref-1), [[6]](#ref-6). State of the art: 95.42% [concurrent] [[6]](#ref-6). Known-item recall: 1 of 1 (1.0).

## References

Numbered by first citation. BibTeX in the same order and keys: [lip-reading-using-deep-learning-in-turkish-language.bib](lip-reading-using-deep-learning-in-turkish-language.bib).

1. <a id="ref-1"></a>Pourmousa, H., Özen, Ü. “Lip reading using deep learning in Turkish language.” *IAES International Journal of Artificial Intelligence (IJ-AI)*, 2024, 13(3), 3250-3261. doi:[10.11591/ijai.v13.i3.pp3250-3261](https://doi.org/10.11591/ijai.v13.i3.pp3250-3261). Target. Vol. 13, No. 3, September 2024. [wiki: ijai-2024-turkish](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ijai-2024-turkish/article.md) [wiki: w4400733400-turkish24](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w4400733400-turkish24/article.md)
2. <a id="ref-2"></a>Atila, Ü., Sabaz, F. “Turkish lip-reading using Bi-LSTM and deep learning models.” *Engineering Science and Technology, an International Journal*, 2022, 35, 101206. doi:[10.1016/j.jestch.2022.101206](https://doi.org/10.1016/j.jestch.2022.101206). Prior; Turkish word (111) and sentence (113) corpora, 24 speakers; ResNet-18 with Bi-LSTM, 84.5% on words, as reported by the target (Sec. 2) and Berkol et al. 2023 (Sec. 1).
3. <a id="ref-3"></a>Berkol, A., Tümer-Sivri, T., Pervan-Akman, N., Çolak, M., Erdem, H. “Visual Lip Reading Dataset in Turkish.” *Data*, 2023, 8(1), 15. doi:[10.3390/data8010015](https://doi.org/10.3390/data8010015). Prior; released Turkish word and phrase set of 2,335 YouTube instances; no classifier of its own. [wiki: data8010015-turkish-lr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/data8010015-turkish-lr/article.md)
4. <a id="ref-4"></a>Lu, Y., Li, H. “Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory.” *Applied Sciences*, 2019, 9(8), 1599. doi:[10.3390/app9081599](https://doi.org/10.3390/app9081599). Prior; ten self-recorded English digits, six speakers, random 80/20 division; 88.2% with attention, 84.9% CNN-LSTM. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/automatic-lip-reading-system-based-on-deep-convolutional-neural-network-and-attention-based-long-sho) [wiki: doi-10.3390-app9081599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-app9081599/article.md)
5. <a id="ref-5"></a>Pourmousa, H., Özen, Ü. “Lip reading using CNN for Turkish numbers.” *Journal of Business in The Digital Age*, 2022, 5(2), 155-160. doi:[10.46238/jobda.1100903](https://doi.org/10.46238/jobda.1100903). Prior, same group; 20 Turkish numbers, 70 speakers, CNN, 56.25%, as described in the target (Sec. 2).
6. <a id="ref-6"></a>Aripin, Setiawan, A. “Indonesian Lip-Reading Detection and Recognition Based on Lip Shape Using Face Mesh and Long-Term Recurrent Convolutional Network.” *Applied Computational Intelligence and Soft Computing*, 2024, 6479124. doi:[10.1155/2024/6479124](https://doi.org/10.1155/2024/6479124). Self-recorded Indonesian words; 95.42% on a held-out 10% test portion, every speaker in every portion. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/indonesian-lip-reading-detection-and-recognition-based-on-lip-shape-using-face-mesh-and-long-term-re) [wiki: acisc-6479124-inlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acisc-6479124-inlip/article.md)
7. <a id="ref-7"></a>Elrefaei, L. A., Alhassan, T. Q., Omar, S. S. “An Arabic Visual Dataset for Visual Speech Recognition.” *Procedia Computer Science*, 2019, 163, 400-409. doi:[10.1016/j.procs.2019.12.122](https://doi.org/10.1016/j.procs.2019.12.122). Prior; ten Arabic words recorded by 22 people on smartphones; cited by the target with 79% (Sec. 2) and 70.09% (Sec. 6).
