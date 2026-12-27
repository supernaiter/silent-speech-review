# Lip reading using deep learning in Turkish language

Hadi Pourmousa, Üstün Özen. IAES International Journal of Artificial Intelligence (IJ-AI) 13(3), 3250-3261, 2024. [doi:10.11591/ijai.v13.i3.pp3250-3261](https://doi.org/10.11591/ijai.v13.i3.pp3250-3261)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced Turkish words, 71 words from 72 people, videos sent in by participants | Voiced words recorded by the authors |  | ● Standard (Earlier Turkish word corpora exist; no release stated.) |
| M02 Teacher signal | Prompted word labels | Prompted class labels |  | ● Standard |
| M03 Train / calibrate | Supervised training from scratch, 50 epochs; five rotated copies per video | Supervised training on the authors' recordings |  | ● Standard |
| M04 Use-time act | Voiced word video, audio removed | Voiced speech video |  | ● Standard |
| M05 Sensing | Participant cameras; MediaPipe lip crop, 64 x 64 | Frontal camera with a mouth-region crop |  | ● Standard |
| M06 Decoding | 2D CNN on 48 lip frames tiled into one 7 x 7 grid; no temporal layer | Convolutional front-end with an LSTM or GRU back-end | 5 of 9 | ● Standard (Baselines: pretrained VGG and Inception-v3, one subset each.) |
| M07 Runtime aids | Closed sets of 19, 33 and 19 words, scored separately | Closed class set |  | ● Standard |
| M08 Output | Word class | Word or digit class |  | ● Standard |
| M09 Confirmation | None (offline) | None |  | – Not applicable |
| M10 Correction | None (offline) | None |  | – Not applicable |
| M11 Eval reference | Prompted word as reference | Prompted label |  | ● Standard |
| M12 Evaluation | Separate test set stated; each figure from one test batch (64 clips nouns and verbs, 97-128 adjectives); speakers not stated; one of three runs | No test set kept apart from training and tuning data, or division not stated | 7 of 7 | ● Standard (Subset ranking within one standard error and confounded by class count.) |
| M13 Hardware & limits | Offline evaluation | Offline evaluation |  | ● Standard |

</details>

## Verdict

The headline accuracies, 75%, 71.88% and 79.69% on self-recorded Turkish adjectives (19 classes), nouns (33) and verbs (19) [[1]](#ref-1), share no measure with earlier work; the closest earlier task, 111 Turkish words, had reached 84.5% [[2]](#ref-2), still the highest figure on a Turkish word vocabulary among the studies in the Appendix; the [concurrent] 94.53% of Erbey and Barışçı is on Turkish digits [[3]](#ref-3). Both changed components are standard: the corpus (M01) is not the first Turkish lip-reading data, as the abstract claims, and the tiled-frame network (M06) drops the recurrent layer that 5 of 9 earlier classifiers of self-recorded word sets use (the other 4 have none; Appendix) without testing one on the same data. The evaluation (M12) is the weakest part: each test accuracy is computed on one batch from the test generator (Figs. 9, 13, 16), 64 clips for nouns and verbs and at most 128 for adjectives, a fraction of the stated test set<!--calc-->, so the ranking of verbs above nouns rests on five clips.

## Against the field, component by component

### M06 Recognition network: a 2D CNN on tiled frames

**Usual approach:** 5 of 9 earlier classifiers of closed word sets recorded by their authors put a recurrent layer after a convolutional front-end (Appendix), among them Lu and Li [[4]](#ref-4); the same group's 2022 Turkish numbers study used a convolutional network alone (56.25%) [[5]](#ref-5). The paper tiles the 48 lip frames of a word into one 7 × 7 grid for a 2D network.

**State of the art:** no corpus is shared; the closest matched task is Atila and Sabaz (2022), 84.5% on 111 Turkish words [[2]](#ref-2), from 24 speakers according to Berkol et al. [[6]](#ref-6), division not described; the same group's [later] study gives no accuracy in its public record [[7]](#ref-7). On self-recorded Turkish digits the [concurrent] work of Erbey and Barışçı reaches 94.53% with 3D-CNN ensembles, against 67.12% for a frame-level CNN [[3]](#ref-3).

The tiling is not new: the paper's ref. 30 placed all lip frames of a MIRACL-VC1 word "sequentially in a single photograph" (Sec. 2). The only baselines are pretrained VGG on adjectives (10%, near the 5.3% chance level<!--calc-->) and Inception-v3 on verbs (64.06%), one subset each (Table 3). Verdict: standard; the cost of dropping the temporal layer is not measured (Table 3).

### M12 Evaluation: which test clips were scored

**Usual approach:** 7 of 7 earlier self-recorded word classifiers with source text keep no test set apart from tuning data or do not state the division (Appendix). The target states at least 295 training, 25 validation and 20 test clips per class, the test data kept apart (Sec. 3.2).

**State of the art:** the [concurrent] study of Aripin and Setiawan (2024) reports 95.42% on a held-out 10% test portion of ten Indonesian words [[8]](#ref-8).

Figs. 9, 13 and 16 show each test accuracy printed by `model.evaluate` on one batch from `test_generator.next()`; the nouns and verbs runs take 2 steps, so with the default batch of 32 their 71.88% and 79.69% are 46 and 51 of 64 clips, and the adjectives run takes 4 steps, 97 to 128 clips, while Sec. 3.2 implies at least 380 clips per 19-class subset<!--calc-->. The model "was run 3 times as there were different results" (Sec. 6), yet one figure per subset is given. The 7.81-point lead of verbs over nouns is five clips, about one standard error of the difference, and verbs have 19 classes against 33<!--calc-->, so "The verbs dataset performed better than other datasets" (Sec. 6) is not supported. Verdict: standard; a separate test set is described, which 0 of 7 earlier studies have (Appendix), but only one batch of it is scored.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced Turkish words, 71 words from 72 people, videos sent in by participants | Voiced words recorded by the authors | – | standard |
| M02 Training-only supervision | Prompted word labels | Prompted class labels | – | standard |
| M03 Training and adaptation | Supervised training from scratch, 50 epochs; five rotated copies per video | Supervised training on the authors' recordings | – | standard |
| M04 Use-time action | Voiced word video, audio removed | Voiced speech video | – | standard |
| M05 Sensors | Participant cameras; MediaPipe lip crop, 64 x 64 | Frontal camera with a mouth-region crop | – | standard |
| M06 Processing and decoding | 2D CNN on 48 lip frames tiled into one 7 x 7 grid; no temporal layer | Of 9 earlier: convolutional front-end with an LSTM or GRU back-end (5) | – | standard |
| M07 Lexicon and LM | Closed sets of 19, 33 and 19 words, scored separately | Closed class set | – | standard |
| M08 Output | Word class | Word or digit class | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Prompted word as reference | Prompted label | – | standard |
| M12 Evaluation | Separate test set stated; each figure from one test batch (64 clips nouns and verbs, 97-128 adjectives); speakers not stated; one of three runs | Of 7 earlier: no test set kept apart from training and tuning data, or division not stated (7) | – | standard |
| M13 Device and cost | Offline evaluation | Offline evaluation | – | standard |

## Where the claims outrun the evidence

- **No Turkish data.** "There is no dataset in Turkish for lip reading" (Abstract), yet Sec. 2 describes the authors' own corpus of 20 numbers [[5]](#ref-5) and Atila and Sabaz's word and sentence corpora [[2]](#ref-2); Berkol et al. released 2,335 Turkish instances in January 2023 [[6]](#ref-6). Atila and Sabaz had made the same claim in 2022 [[2]](#ref-2).
- **"Good level".** Sec. 7 says most word-level studies stay below 75%; Sec. 2 lists 84.5% [[2]](#ref-2), 85.5% (ref. 30) and 88.5% (ref. 32).
- **Shifting citations.** Ma et al.'s 88.5% is on LRW in Sec. 2 and LRW-1000 in Sec. 6; Elrefaei et al. [[9]](#ref-9) get 79% in Sec. 2 and 70.09% in Sec. 6.
- **Headline.** The abstract gives 71.8% for adjectives, Table 3 gives 75%.

The authors state that the set is small, mostly produced by copying and recorded with many speakers not facing the camera (Sec. 6-7).

## What the field needs next

- M12: scores on the whole test set, with test speakers absent from training and rotated copies kept with their source, as mean and spread over runs.
- M06: on the same division, the tiled-grid network against a frame-sequence model with a Bi-LSTM as in [[2]](#ref-2).
- M01: release of the 71-word corpus, or results on the released set of [[6]](#ref-6).

## Questions for the authors

- Why is each test figure computed on one batch from the test generator (Figs. 9, 13, 16), and were the test speakers absent from training?
- Do the five rotated copies of a recording stay on one side of the division?
- Which of the three runs is reported, and what did the others give?
- Will the corpus be released?

## Appendix: literature search

- **M06 self-recorded-word-lipreading-cnn-recurrent.** Inclusion rule: deep-network classifiers of closed word, phrase or digit sets from camera video recorded by the authors (public benchmarks excluded), dated against the target's first public 2024-07 (DOI registered 2024-07-17; issue 2024-09): prior before 2024-01, [concurrent] 2024-01 to 2025-01; each labelled from its method section: convolutional front-end followed by an LSTM or GRU back-end / other. Population and include decisions from the topic table on self-recorded word lip reading (keyword matches 407 unique studies; slot-filled 6,960); the target and its second copy excluded. Prior population 9: CNN with recurrent back-end 5 (Lu and Li 2019, Jeon and Kim 2022 with two distinct designs, Axyonov et al. 2023, Atila and Sabaz 2022); other 4 (VGG16 on frame images 2, convolutional network with no temporal layer described 1, LSTM with a feed-forward network 1); none tiles the frames of a word into one image. Atila and Sabaz 2022 (labelled from its abstract) and Pourmousa and Özen 2022 (labelled from the target's description) have no source text in the collection; Elrefaei et al. 2019 (ref. 28) is included but unclassified. [concurrent]: Aripin and Setiawan 2024; Erbey and Barışçı 2025 (Turkish digits, 3D-CNN ensemble). [later]: Sabaz et al. 2026. Works the target cites: MIRACL-VC1, LRW, LRW-1000, GRID and AVLetters decoders (refs. 7, 8, 9, 30, 31, 32), Urdu sentence transcription (ref. 52), pre-2016 work (refs. 5, 10), dataset papers (refs. 3, 11-27) and non-decoders excluded; refs. 1 and 4 unclassified. Recall check: a title scan for Turkish over the whole collection added none (the other Turkish entries are a YouTube dataset without a classifier, a [concurrent] YouTube word study and an AVLetters study). Tier: confirmed (design labels per study). Read in full: [[1]](#ref-1), [[6]](#ref-6), [[4]](#ref-4). Known-item recall: 1 of 1 (1.0; Lu and Li 2019).
- **M12 self-recorded-word-lipreading-test-separation.** Inclusion rule: the 7 studies of the topic table with source text first public 2016-01 to 2023-12, labelled from the passage describing the data division: test set kept apart from training and tuning data / training and validation, or train/test with no tuning set / not stated; the three studies labelled from a description in the M06 topic are unclassified here. Keyword matches 407 unique studies (slot-filled 6,960). Test set kept apart 0 of 7; training/validation or train/test only 2; not stated 5. Target label: test set kept apart on paper (at least 295/25/20 clips per class), speaker separation and the side of rotated copies not stated, each reported accuracy computed on one batch of the test generator (64 clips for nouns and verbs, 97 to 128 for adjectives), one figure from three runs. Tier: confirmed. Read in full: [[1]](#ref-1), [[8]](#ref-8). State of the art: 95.42% [concurrent] [[8]](#ref-8). Known-item recall: 1 of 1 (1.0).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Pourmousa, H., Özen, Ü. “Lip reading using deep learning in Turkish language.” *IAES International Journal of Artificial Intelligence (IJ-AI)*, 2024, 13(3), 3250-3261. doi:[10.11591/ijai.v13.i3.pp3250-3261](https://doi.org/10.11591/ijai.v13.i3.pp3250-3261). Target. Vol. 13, No. 3, September 2024; online 2024-07. [wiki: ijai-2024-turkish](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ijai-2024-turkish/article.md) [wiki: w4400733400-turkish24](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w4400733400-turkish24/article.md)
2. <a id="ref-2"></a>Atila, Ü., Sabaz, F. “Turkish lip-reading using Bi-LSTM and deep learning models.” *Engineering Science and Technology, an International Journal*, 2022, 35, 101206. doi:[10.1016/j.jestch.2022.101206](https://doi.org/10.1016/j.jestch.2022.101206). Prior; Turkish word (111) and sentence (113) corpora; ResNet-18 with Bi-LSTM, 84.5% on words (Abstract); 24 speakers according to Berkol et al. 2023 (Sec. 1); division not described.
3. <a id="ref-3"></a>Erbey, A., Barışçı, N. “Lip-Reading Classification of Turkish Digits Using Ensemble Learning Architecture Based on 3DCNN.” *Applied Sciences*, 2025, 15(2), 563. doi:[10.3390/app15020563](https://doi.org/10.3390/app15020563). Self-recorded Turkish digits; CNN 67.12%, I3D 93.24%, ensemble 94.53% on the lip region (Abstract). [concurrent]
4. <a id="ref-4"></a>Lu, Y., Li, H. “Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory.” *Applied Sciences*, 2019, 9(8), 1599. doi:[10.3390/app9081599](https://doi.org/10.3390/app9081599). Prior; ten self-recorded English digits, six speakers, random 80/20 division; 88.2% with attention, 84.9% CNN-LSTM. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/automatic-lip-reading-system-based-on-deep-convolutional-neural-network-and-attention-based-long-sho) [wiki: doi-10.3390-app9081599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-app9081599/article.md)
5. <a id="ref-5"></a>Pourmousa, H., Özen, Ü. “Lip reading using CNN for Turkish numbers.” *Journal of Business in The Digital Age*, 2022, 5(2), 155-160. doi:[10.46238/jobda.1100903](https://doi.org/10.46238/jobda.1100903). Prior, same group; 20 Turkish numbers, 70 speakers, CNN, 56.25%, as described in the target (Sec. 2).
6. <a id="ref-6"></a>Berkol, A., Tümer-Sivri, T., Pervan-Akman, N., Çolak, M., Erdem, H. “Visual Lip Reading Dataset in Turkish.” *Data*, 2023, 8(1), 15. doi:[10.3390/data8010015](https://doi.org/10.3390/data8010015). Prior; released Turkish word and phrase set of 2,335 YouTube instances; no classifier of its own. [wiki: data8010015-turkish-lr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/data8010015-turkish-lr/article.md)
7. <a id="ref-7"></a>Sabaz, F., Atila, Ü., Dörterler, M., Uçan, A. “Challenges and enhancements in Turkish automatic lip reading using deep learning models.” *Signal, Image and Video Processing*, 2026, 20(4), 237. doi:[10.1007/s11760-026-05252-2](https://doi.org/10.1007/s11760-026-05252-2). Same group as Atila and Sabaz 2022; no accuracy in its public bibliographic record. [later]
8. <a id="ref-8"></a>Aripin, Setiawan, A. “Indonesian Lip-Reading Detection and Recognition Based on Lip Shape Using Face Mesh and Long-Term Recurrent Convolutional Network.” *Applied Computational Intelligence and Soft Computing*, 2024, 6479124. doi:[10.1155/2024/6479124](https://doi.org/10.1155/2024/6479124). Self-recorded Indonesian words; 95.42% on a held-out 10% test portion, every speaker in every portion. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/indonesian-lip-reading-detection-and-recognition-based-on-lip-shape-using-face-mesh-and-long-term-re) [wiki: acisc-6479124-inlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acisc-6479124-inlip/article.md)
9. <a id="ref-9"></a>Elrefaei, L. A., Alhassan, T. Q., Omar, S. S. “An Arabic Visual Dataset for Visual Speech Recognition.” *Procedia Computer Science*, 2019, 163, 400-409. doi:[10.1016/j.procs.2019.12.122](https://doi.org/10.1016/j.procs.2019.12.122). Prior; ten Arabic words recorded by 22 people on smartphones; cited by the target with 79% (Sec. 2) and 70.09% (Sec. 6).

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
- [`components/M06/self-recorded-word-lipreading-cnn-recurrent.csv`](../../components/M06/self-recorded-word-lipreading-cnn-recurrent.csv): M06 topic "self-recorded-word-lipreading-cnn-recurrent", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/self-recorded-word-lipreading-test-separation.csv`](../../components/M12/self-recorded-word-lipreading-test-separation.csv): M12 topic "self-recorded-word-lipreading-test-separation", every candidate paper with its decision (6960 slot-filled, 407 pattern match, usual design in 7, 4 read in full)


## More reviews in Lip & face video

- [A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction](../a-data-efficient-and-easy-to-use-lip-language-interface-based-on-wearable-motion-capture-and-speech/) (2024). First wearable sentence decoder trained only on sentences spliced from word recordings: 92.0% on 93 spoken sentences; but trials were voiced and it can only pick among those 93 sentences.
- [A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition](../a-study-of-dropout-induced-modality-bias-on-robustness-to-missing-video-frames-for-audio-visual-spee/) (2024). Best MISP2021 audio-visual result without external data at publication (21.53% vs 24.58% CER), likely carried by a retrained baseline; its missing-video distillation repeats an earlier teacher idea.
- [AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model](../akvsr-audio-knowledge-empowered-visual-speech-recognition-by-compressing-audio-knowledge-of-a-pretrained-model/) (2024). The quantized audio memory is a standard memory-recall design; its gains repeat over a no-memory baseline, but the LRS3 state-of-the-art claim and the edge over distillation do not hold.
- [AudioVSR: Enhancing Video Speech Recognition with Audio Data](../audiovsr-enhancing-video-speech-recognition-with-audio-data/) (2024). Below the best LRS3 lip reading at 433 labelled hours without a language model (26.0% vs 24.4%, BRAVEn 20.9% with more unlabelled data); zero-shot it trails OpenSR, and the generator saw LRS2 video.
- [AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation](../av2av-direct-audio-visual-speech-to-audio-visual-speech-translation-with-unified-audio-visual-speech/) (2024). New best on LRS3-T audio-visual speech translation (50.9 vs 45.2 BLEU) and the first direct system to output translated speech with a face; the lead rests on far more training speech.
- [Comparison of Conventional Hybrid and CTC/Attention Decoders for Continuous Visual Speech Recognition](../comparison-of-conventional-hybrid-and-ctc-attention-decoders-for-continuous-visual-speech-recognition/) (2024). The hybrid decoder leads with little training data. With the full English sets the order reverses, and the crossover differs between corpora.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
