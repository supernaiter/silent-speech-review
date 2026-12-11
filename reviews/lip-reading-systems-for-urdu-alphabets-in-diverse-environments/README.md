# Lip reading systems for Urdu alphabets in diverse environments

Amanullah Baloch, Mushtaq Ali, Lal Hussain, Ali Daud, Hussain Dawood. Scientific Reports 16, 27134 (2026). [doi:10.1038/s41598-026-53299-5](https://doi.org/10.1038/s41598-026-53299-5)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Own Urdu letter corpus, 40 classes, 15 speakers, indoor and outdoor | Public English letter set | 17 of 21 | ● Standard (Same recording plan as the group's Urdu digits corpus [@baloch2025uldr]; first Urdu letter set, released publicly.) |
| M02 Teacher signal | None | None |  | – Not applicable (Video and letter labels only.) |
| M03 Train / calibrate | Six augmented copies per clip, incl. flips | Training-time augmentation |  | ● Standard (Keeps flips and +10 degree rotation that the group found harmful on digits.) |
| M04 Use-time act | Voiced isolated letters, offline | Voiced speech, offline |  | ● Standard (Isolated letters with pauses.) |
| M05 Sensing | Phone camera, frontal, grayscale mouth crop | Frontal camera, mouth crop |  | ● Standard (Usual mouth-crop front end.) |
| M06 Decoding | 2D-CNN, 2D/3D hybrid or 3D-CNN with LSTM/GRU | CNN + recurrent classifier |  | ● Standard (Same three models as the group's digits study; the text credits CTC that the method does not use.) |
| M07 Runtime aids | None | None |  | – Not applicable (Closed 40-class set.) |
| M08 Output | One of 40 letter classes | Letter class |  | ● Standard (Closed-set classification.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Script labels, clips cut by editors | Script labels |  | ● Standard (Labels follow the recording script.) |
| M12 Evaluation | Seen/unseen accuracy, split undefined | Split by held-out repetitions or speakers | 17 of 21 | ▼ Behind (No definition of seen and unseen; augmented copies in test; no repeated runs.) |
| M13 Hardware & limits | Not given | Often not given |  | – Not applicable (Offline dataset study.) |

</details>

## Verdict

The headline, 81.97% on "unseen" clips of 40 Urdu letters (Table 10) [[1]](#ref-1), has no shared measure: no other system reports on this corpus; English-letter results with held-out speakers run from 36.8% [[2]](#ref-2) to 45.16% [[3]](#ref-3), 14.3% in [concurrent] work [[4]](#ref-4), while seen-speaker figures reach 91.2% [[2]](#ref-2). The one changed component, the corpus (M01), is standard: the same group used the same recording plan, augmentation and three classifiers for Urdu digits in 2025 [[5]](#ref-5). The evaluation (M12) is behind: 17 of 21 earlier letter decoders (Appendix) define the test split by held-out repetitions or held-out speakers, while this paper never says what makes a test clip seen or unseen. That gap undoes the generalization conclusions, and the abstract's claim that the hybrid "excels in generalization" at 69.45% sits 12.52 points below the 2D-CNN in the same table<!--calc-->. The released dataset is the lasting contribution.

## Against the field, component by component

### M01 Training data: an Urdu letter corpus

**Usual approach:** 17 of 21 earlier letter lip-reading decoders use the public English AVLetters or AVLetters2 sets; 7 of 24 record their own corpus (Appendix), among them Arabic letters, 77.5% on 29 single letters [[6]](#ref-6), and Filipino speakers' English letters [[3]](#ref-3). This paper records 15 native speakers, each letter indoors and outdoors: 1,200 clips plus six augmented copies, 8,400 in total, which the paper calls "six times" (§ Augmented dataset)<!--calc-->.

**State of the art:** under stated protocols, 66.3% on AVLetters with seen speakers and 36.8% on AVLetters2 under its speaker-independent protocol (2019) [[2]](#ref-2); [concurrent] work reports 14.3% held-out, 3.9 to 31.9% across speakers [[4]](#ref-4). No Urdu letter result precedes this paper (Appendix); the earlier Urdu attempt used words and phrases [[7]](#ref-7).

A public Urdu letter set (Data availability) is worth more than any accuracy here, but it is a new dataset built to the group's digits recipe (ULDR) [[5]](#ref-5), with Arabic letters already done [[6]](#ref-6), not a new capability, so the verdict is standard. Two choices weaken it. Tables 6 to 8 include blurred, translated, flipped, jittered and rotated clips in every test average, six of seven rows of each 280 clips<!--calc-->. And the group had reported that horizontal flips and +10° rotation degrade accuracy on digits (Related work, ref 38), yet keeps both; they give the worst cells, 15 of 40 flipped clips correct for the 2D-CNN and 4 of 40 for the hybrid on uncontrolled unseen data (Tables 6, 7).

### M12 Evaluation: an undefined test split

**Usual approach:** 17 of 21 earlier letter decoders define the test split by held-out repetitions or by held-out speakers (Appendix). Ozcan and Basturk, cited by the paper, train on the first two repetitions and test on the last, 54.62% on AVLetters [[8]](#ref-8).

**State of the art:** the speaker-independent AVLetters2 protocol of 2008 [[9]](#ref-9), at 36.8% in 2019 [[2]](#ref-2), is the reference for "unseen" letters; its authors call results on seen speakers "of limited use in real applications" [[9]](#ref-9).

No section defines the training and test sets or what separates seen from unseen (§ Dataset, § Results), yet the Generalization section reads unseen as "new speakers or environmental conditions". The paper never states whether unseen clips come from held-out speakers; held-out-speaker letter results range from 36.8% on AVLetters2's five speakers [[2]](#ref-2) to 45.16% with 30 training speakers [[3]](#ref-3), seen-speaker ones reach 91.2% [[2]](#ref-2), so 81.97% cannot be placed. Each cell is 40 clips with no repeated runs, and batch size was picked per model by "better accuracy" on unstated data (§ Results). The verdict is behind: at least three earlier works define the split, the closest being Ozcan and Basturk [[8]](#ref-8). The ranking of the three models likely survives, since on unseen data the 2D-CNN leads by 12.52 and 30.90 points<!--calc-->, but the generalization claims do not.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Own Urdu letter corpus, 40 classes, 15 speakers, indoor and outdoor | Public English letter set (17) | – | standard |
| M02 Training-only supervision | None | None | – | not applicable |
| M03 Training and adaptation | Six augmented copies per clip, incl. flips | Training-time augmentation | – | standard |
| M04 Use-time action | Voiced isolated letters, offline | Voiced speech, offline | – | standard |
| M05 Sensors | Phone camera, frontal, grayscale mouth crop | Frontal camera, mouth crop | – | standard |
| M06 Processing and decoding | 2D-CNN, 2D/3D hybrid or 3D-CNN with LSTM/GRU | CNN + recurrent classifier | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One of 40 letter classes | Letter class | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Script labels, clips cut by editors | Script labels | – | standard |
| M12 Evaluation | Seen/unseen accuracy, split undefined | Split by held-out repetitions or speakers (17) | 36.8%, English letters, held-out speakers (different condition) [[2]](#ref-2) | behind |
| M13 Device and cost | Not given | Often not given | – | not applicable |

## Where the claims outrun the evidence

- The abstract says the hybrid model "excels in generalization, reaching 69.45% accuracy on unfamiliar data", but Table 10 gives the 2D-CNN 81.97% on the same data and Table 14 gives it the higher macro F1 (0.82 against 0.69).
- The discussion credits the 2D-CNN's lead to "Connectionist Temporal Classification (CTC) loss", while the method section trains every model with softmax and cross-entropy (§ Methods, Eq. 16).
- Table 11 and Table 12 compare 10 digits with 40 letters; the 2D-CNN's drop from 90.72% to 81.97% mixes class count and corpus, yet is attributed to viseme overlap without a control.
- Tables disagree: 96.79% (Table 6) against 96.75% (Table 9) for the 2D-CNN controlled seen cell, 73.57% (Table 7) against 73.54% for the hybrid controlled unseen cell.
- The authors concede that "almost all the models were falling in the overfitting problems" (§ Results).

## What the field needs next

- M12: publish the speaker lists of each split and report ULRA under leave-speakers-out folds, comparable with 36.8% on AVLetters2 [[2]](#ref-2).
- M01: keep augmented copies out of the test set; test environment on held-out speakers' outdoor clips.
- M06: train one model with CTC on the same split, so the CTC claim is tested.

## Questions for the authors

- Which speakers or clips form the training, validation and test sets, and what makes a test clip "unseen"?
- Are the augmented test rows copies of training clips?
- On which data were batch size and stopping epoch chosen?
- Does any model use CTC, as the discussion says?

## Appendix: literature search

**M01 letter-lipreading-corpus.** Inclusion rule: isolated-letter lip-reading decoders (video input, visual-only or audio-visual, one letter class per clip) reporting a letter-recognition result, merged by real title, plus every letter decoder the target cites; surveys, corpora without a letter result, related-work mentions, sentence-level systems with character targets and non-video sensors excluded. Candidates: 53 unique studies (71 records) from title, component text or main text (reference lists removed) naming AVLetters, AVLetters2 or letter lip reading (pattern match), each decided; the component is recorded for 3,882 studies in the collection (slot-filled). Dated to the target's first public date (2026-06-14): 24 prior letter decoders, 21 with a record, one [concurrent]. Usual design (confirmed per study): public AVLetters or AVLetters2 in 17 of 21; own letter corpus in 4 of 21 with a record and 7 of 24 including three cited studies without a record (George and Rathore 2014, Cruz et al. 2018, Aljohani and Jaha 2023). No earlier Urdu letter decoder among the 24. Read: Ozcan and Basturk 2019 [[8]](#ref-8), Cox et al. 2008 [[9]](#ref-9), Petridis et al. 2019 [[2]](#ref-2), Makar and Vashkevich 2026 [[4]](#ref-4) [concurrent]. Known-item recall: 2 of 2 cited letter decoders with a record found (1.0).

**M12 letter-lipreading-test-split.** Inclusion rule: the same population, classified by whether the test split is defined by held-out repetitions or held-out speakers (named protocol or folds). Candidate and slot counts as above (53 unique studies by pattern match; 6,960 studies with the component recorded, slot-filled). Usual design (confirmed per study): split defined in 17 of 21 prior decoders with a record; 4 do not define it by repetitions or speakers: Ali et al. 2021 uses a random 75/25 clip split, and Ngiam et al. 2011 (for AVLetters), a 2025 AVLetters2 study and a 2025 letter-articulation study state none in the main text. Deciding prior read: Ozcan and Basturk 2019 [[8]](#ref-8); reference condition: Cox et al. 2008 [[9]](#ref-9) and Petridis et al. 2019 [[2]](#ref-2). Known-item recall: 1.0, as above.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Baloch, A., Ali, M., Hussain, L., Daud, A., Dawood, H. “Lip reading systems for Urdu alphabets in diverse environments.” *Scientific Reports*, 2026, 16, 27134. doi:[10.1038/s41598-026-53299-5](https://doi.org/10.1038/s41598-026-53299-5). Target. [wiki: doi-10.1038-s41598-026-53299-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-026-53299-5/article.md) [wiki: pmc-13527132-ulra](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13527132-ulra/article.md) [wiki: pmc-13527132-urdu](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13527132-urdu/article.md) [wiki: pmc-13527132-urdulip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13527132-urdulip/article.md) [wiki: pmc-13527132-urdulr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13527132-urdulr/article.md) [wiki: w7164654225-urdu](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w7164654225-urdu/article.md)
2. <a id="ref-2"></a>Petridis, S., Wang, Y., Ma, P., Li, Z., Pantic, M. “End-to-end visual speech recognition for small-scale datasets.” *Pattern Recognition Letters*, 2020, 131, 421-427. doi:[10.1016/j.patrec.2020.01.022](https://doi.org/10.1016/j.patrec.2020.01.022). arXiv:[1904.01954](https://arxiv.org/abs/1904.01954). Prior; best visual-only isolated-letter results, AVLetters and AVLetters2 speaker-independent. [wiki: arxiv-1904.01954](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.01954/article.md)
3. <a id="ref-3"></a>Cruz, H. M., Puente, J. K. T., Santos, C., Vea Larry, A., Vairavan, R. “Lip Reading Analysis of English Letters as Pronounced by Filipino Speakers Using Image Analysis.” *Journal of Physics: Conference Series*, 2018, 1019, 012041. doi:[10.1088/1742-6596/1019/1/012041](https://doi.org/10.1088/1742-6596/1019/1/012041). Prior; own letter corpus.
4. <a id="ref-4"></a>Makar, D., Vashkevich, M. “Neural Network Based on Convolutional, Recurrent Layers and an Attention Mechanism for Visual Speech Recognition.” *Doklady BGUIR*, 2026, 24(1), 75-82. doi:[10.35596/1729-7648-2026-24-1-75-82](https://doi.org/10.35596/1729-7648-2026-24-1-75-82). Concurrent; AVLetters2 speaker-independent. [concurrent] [wiki: bguir-2026-makarvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/bguir-2026-makarvsr/article.md) [wiki: w7133723049-doklady](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w7133723049-doklady/article.md)
5. <a id="ref-5"></a>Baloch, A., Ali, M., Hussain, L., Sadiq, T., Alkahtani, B. S. “Urdu Lip Reading Systems for Digits in Controlled and Uncontrolled Environment.” *IEEE Access*, 2025, 13, 24906-24927. doi:[10.1109/ACCESS.2025.3531640](https://doi.org/10.1109/ACCESS.2025.3531640). Prior, same group; Urdu digits with the same three models.
6. <a id="ref-6"></a>Aljohani, N. F., Jaha, E. S. “Visual Lip-Reading for Quranic Arabic Alphabets and Words Using Deep Learning.” *Computer Systems Science and Engineering*, 2023, 46(3), 3037-3058. doi:[10.32604/csse.2023.037113](https://doi.org/10.32604/csse.2023.037113). Prior; Arabic letters (ref 24 of the target).
7. <a id="ref-7"></a>Faisal, M., Manzoor, S. “Deep Learning for Lip Reading using Audio-Visual Information for Urdu Language.” *arXiv*, 2018. arXiv:[1802.05521](https://arxiv.org/abs/1802.05521). Prior; Urdu words and phrases. [wiki: arxiv-1802.05521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1802.05521/article.md)
8. <a id="ref-8"></a>Ozcan, T., Basturk, A. “Lip Reading Using Convolutional Neural Networks with and without Pre-Trained Models.” *Balkan Journal of Electrical and Computer Engineering*, 2019, 7(2), 195-201. doi:[10.17694/bajece.479891](https://doi.org/10.17694/bajece.479891). Prior; AVLetters with a repetition split; deciding prior. [wiki: w2944749979-turkishcnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2944749979-turkishcnn/article.md)
9. <a id="ref-9"></a>Cox, S., Harvey, R., Lan, Y., Newman, J., Theobald, B. “The challenge of multispeaker lip-reading.” *Auditory-Visual Speech Processing (AVSP) 2008*, 2008. <https://www.isca-archive.org/avsp_2008/cox08_avsp.html> Prior; AVLetters2 and the speaker-independent protocol. [wiki: isca-cox08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cox08_avsp/article.md)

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
- [`components/M01/letter-lipreading-corpus.csv`](../../components/M01/letter-lipreading-corpus.csv): M01 topic "letter-lipreading-corpus", every candidate paper with its decision (3882 slot-filled, 53 pattern match, usual design in 17, 4 read in full)
- [`components/M12/letter-lipreading-test-split.csv`](../../components/M12/letter-lipreading-test-split.csv): M12 topic "letter-lipreading-test-split", every candidate paper with its decision (6960 slot-filled, 53 pattern match, usual design in 17, 4 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
