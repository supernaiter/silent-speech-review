# Analysis of Lip Reading of Assamese Digits using Deep Learning

Rabinder Kumar Prasad, Dhiraj Kalita, Zakariya Momin Mondal, M. Tiken Singh, S Md S Askari, Chandan Kalita. Science and Technology Journal 13(1), 207-216, 2025. [doi:10.22232/stj.2025.13.01.18](https://doi.org/10.22232/stj.2025.13.01.18)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced Assamese digits 0 to 10, 30 self-recorded speakers, three repetitions each | Voiced words or digits recorded by the authors |  | ● Standard (No release of the corpus is stated.) |
| M02 Teacher signal | Prompted digit labels | Prompted class labels |  | ● Standard |
| M03 Train / calibrate | Supervised training from scratch, RMSprop, 100 epochs | Supervised training on the authors' recordings |  | ● Standard |
| M04 Use-time act | Voiced digit video, visual stream only | Voiced speech video |  | ● Standard |
| M05 Sensing | Frontal camera, 1920 x 1080 at 15 frames per second; dlib lip crop | Frontal camera with a mouth-region crop |  | ● Standard |
| M06 Decoding | 3D-convolution front-end with two LSTM layers on lip frames tiled into one 224 x 224 image | Convolutional front-end with an LSTM or GRU back-end | 6 of 10 | ● Standard (Baselines in Table 5 are not described.) |
| M07 Runtime aids | Closed set of digit classes (10 scored; 0 to 10 recorded) | Closed class set |  | ● Standard |
| M08 Output | Digit class | Word or digit class |  | ● Standard |
| M09 Confirmation | None (offline) | None |  | – Not applicable |
| M10 Correction | None (offline) | None |  | – Not applicable |
| M11 Eval reference | Prompted digit as reference | Prompted label |  | ● Standard |
| M12 Evaluation | 83% test accuracy; 20% test and 10% validation portions named (test set kept apart on paper), divided after augmentation, speaker separation not stated; one run per network | No test set kept apart from training and tuning data, or division not stated | 7 of 8 | ● Standard (Independence of the test set not shown; does not support the real-time deployment claim.) |
| M13 Hardware & limits | Offline evaluation; real-time readiness claimed without latency or hardware | Offline evaluation |  | ✕ Not reported (Real-time claim without a timing measurement.) |

</details>

## Verdict

The 83% test accuracy on self-recorded Assamese digits [[1]](#ref-1) shares no measure with earlier work; the closest earlier task, ten self-recorded English digits from six speakers with up to 100 repetitions each, an ImageNet-initialised VGG19 and a random 80/20 division with no validation portion, gave 84.9% for a CNN-LSTM and 88.2% with attention [[2]](#ref-2), and that remains the closest comparison today. The recognition network (M06) is standard: 6 of 10 earlier classifiers of self-recorded word or digit sets put a recurrent layer after a convolutional front-end (Appendix), and its 7-point lead over its baselines<!--calc--> rests on two undescribed networks. Evaluation (M12) is standard: on paper the target keeps a 20% test set apart, which only 1 of 8 earlier studies with source text does while 7 keep none apart or do not state the division (Appendix), but it lists augmentation before the division and never says that speakers or augmented copies are kept apart, so the 83% does not support its conclusion that the model is ready for real-time deployment. The 30-speaker dataset is the lasting contribution, but no release is stated.

## Against the field, component by component

### M06 Recognition network: 3D convolution with two LSTM layers

**Usual approach:** 6 of 10 earlier classifiers of self-recorded word, phrase or digit sets pair a convolutional front-end with an LSTM or GRU (Appendix), among them Lu and Li on English digits [[2]](#ref-2), Aripin and Setiawan's LRCN on Indonesian words [[3]](#ref-3) and Jeon and Kim's 3D CNN with a bidirectional GRU [[4]](#ref-4). The paper's network (Conv3D layers in Table 4, then two LSTM layers) is of this family.

**State of the art:** no result shares the target's data; the closest matched task and design is Lu and Li (2019), 88.2% on ten English digits [[2]](#ref-2); the other earlier digit study, on 20 Turkish numbers from 70 speakers with a plain CNN, reached 56.25%, as described by Pourmousa and Özen ([concurrent]) [[5]](#ref-5). The paper cites neither.

The ranking against "RNN+LSTM" (76%) and "RNN+CNN" (68%) in Table 5 is not interpretable: the baselines are undescribed and run once each; Lu and Li's attention ablation is the controlled contrast this paper lacks [[2]](#ref-2). Verdict: standard.

### M12 Evaluation: a named test set, divided after augmentation

**Usual approach:** 7 of 8 earlier self-recorded word classifiers with source text keep no test set apart from training and tuning data or state no division (Appendix); Lu and Li divide recordings randomly 80/20 [[2]](#ref-2). Aripin and Setiawan are the one exception [[3]](#ref-3); Pourmousa and Özen ([concurrent]) also keep test data "not found in the training and validation dataset" [[5]](#ref-5).

**State of the art:** 95.42% on a held-out 10% test set beside a 10% validation set, ten Indonesian words (2024) [[3]](#ref-3), with speaker separation not stated; the [later] Dual-Stream Former tests ten participants "not involved in dataset construction", 4.06% mean character error rate [[6]](#ref-6).

On paper the target keeps a test set apart: it names 20% test and 10% validation portions. Its preprocessing, however, runs augmentation as step (d) and then divides the concatenated images "into training, validation, and testing groups", and Table 3 sizes only the whole set: 2,230 before augmentation, 4,500 after augmentation and 6,200 after "Data Gain". The text calls augmentation "synthetic training images", but neither order nor sizes show it was confined to training data. With copies of one recording possibly on both sides and no speaker separation stated, neither the test set nor the narrow training-validation gap (Fig. 9) shows independence. This undoes the conclusion that the model "is now ready for real-time deployment". Verdict: standard; behind would need at least three earlier studies with a stricter verified division, and only one exists (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced Assamese digits 0 to 10, 30 self-recorded speakers, three repetitions each | Voiced words or digits recorded by the authors | – | standard |
| M02 Training-only supervision | Prompted digit labels | Prompted class labels | – | standard |
| M03 Training and adaptation | Supervised training from scratch, RMSprop, 100 epochs | Supervised training on the authors' recordings | – | standard |
| M04 Use-time action | Voiced digit video, visual stream only | Voiced speech video | – | standard |
| M05 Sensors | Frontal camera, 1920 x 1080 at 15 frames per second; dlib lip crop | Frontal camera with a mouth-region crop | – | standard |
| M06 Processing and decoding | 3D-convolution front-end with two LSTM layers on lip frames tiled into one 224 x 224 image | Convolutional front-end with an LSTM or GRU back-end (6) | – | standard |
| M07 Lexicon and LM | Closed set of digit classes (10 scored; 0 to 10 recorded) | Closed class set | – | standard |
| M08 Output | Digit class | Word or digit class | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Prompted digit as reference | Prompted label | – | standard |
| M12 Evaluation | 83% test accuracy; 20% test and 10% validation portions named (test set kept apart on paper), divided after augmentation, speaker separation not stated; one run per network | No test set kept apart from training and tuning data, or division not stated (7) | – | standard |
| M13 Device and cost | Offline evaluation; real-time readiness claimed without latency or hardware | Offline evaluation | – | not reported |

## Where the claims outrun the evidence

- **Noise.** Effectiveness "in noisy environments" is claimed (Abstract; Table 5 discussion) with no noise condition tested.
- **Features.** The Abstract promises geometric lip features (Fig. 2), but the input is the lip frames tiled into one 224x224 image (Fig. 5).
- **Classes.** Speakers say 0 to 10 (Table 2), Table 5 scores 10 classes, and Fig. 8 shows digits 0-9.
- **Size.** Thirty speakers, eleven digits and three repetitions (Table 2) give 990 recordings<!--calc-->, while Table 3 lists 2,230 before augmentation.

The authors themselves call for a larger, more diverse dataset (Sec. 5, Conclusion).

## What the field needs next

- M12: a speaker-disjoint test on the Assamese digits, augmentation applied after the division to training data only, repeated runs.
- M01: release of the 30-speaker corpus as a shared measure.
- M06: the proposed network against one pretrained on a large lip-reading corpus, on the same division.

## Questions for the authors

- Were augmented copies made before or after the division?
- Are any test speakers absent from training?
- Are ten or eleven classes scored, and how many test samples?
- How do 30 speakers with three repetitions per digit yield 2,230 samples?

## Appendix: literature search

- **M06 self-recorded-word-lipreading-cnn-recurrent.** Inclusion rule: deep-network classifiers of closed word, phrase or digit sets from camera video recorded by the authors, first public 2016-01 to 2024-06 (target first public 2025-01: the January 2025 issue was published in print and released online on 2025-09-29; [concurrent] 2024-07 to 2025-07), labelled from the method section: convolutional front-end followed by an LSTM or GRU back-end / other. Population and include decisions from the topic table on self-recorded word lip reading (keyword matches 407 unique studies; slot-filled 6,960), with Pourmousa and Özen 2024 (online 2024-09) moved to [concurrent]. Prior population 10: CNN with recurrent back-end 6 (Lu and Li 2019, Aripin and Setiawan 2024, Jeon and Kim 2022 twice, Axyonov et al. 2023, Atila and Sabaz 2022); other 4 (convolutional network only 3, among them Pourmousa and Özen 2022 on Turkish numbers; LSTM over lip coordinates 1). Atila and Sabaz 2022 and Pourmousa and Özen 2022 have no source text in the collection and are labelled from the description in [[5]](#ref-5). Tier: confirmed (design labels per study). Works the target cites: decoders on public benchmarks (LipNet, Stafylakis and Tzimiropoulos, Fenghour et al., Vakhshiteh et al., Garg et al., Shirakata and Saitoh), Urdu sentence transcription (Faisal and Manzoor), enhancement (Adeel et al.), pre-2016 work and non-decoders excluded; Chickerur et al. 2019, Zhu et al. 2019, Abrar et al. 2019 and Miled et al. (online 2022-06; CNN with Bi-GRU at 90.38% in the target's description, data source not stated) have no source text in the collection and are unclassified. Recall check: a main-text scan for digit classes with lip-reading terms returned 119 studies, none added. Read in full: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5). Known-item recall: 1 of 1 (1.0; Lu and Li 2019).
- **M12 self-recorded-word-lipreading-test-separation.** Inclusion rule: the 8 prior studies of the topic table first public before 2024-07, labelled from the passage describing the data division: test set kept apart from training and tuning data / training and validation only, or train/test with no tuning set / not stated; the two studies labelled from a description are unclassified. Keyword matches 407 unique studies (slot-filled 6,960). Test set kept apart 1 of 8; training/validation or train/test only 2; not stated 5. Target label: test set kept apart on paper (20% test, 10% validation), divided after augmentation, speaker separation not stated. Tier: confirmed. Read in full: [[2]](#ref-2), [[3]](#ref-3), [[5]](#ref-5), [[6]](#ref-6). State of the art: 95.42% [[3]](#ref-3). Known-item recall: 1 of 1 (1.0).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Prasad, R. K., Kalita, D., Mondal, Z. M., Singh, M. T., Askari, S. M. S., Kalita, C. “Analysis of Lip Reading of Assamese Digits using Deep Learning.” *Science and Technology Journal*, 2025, 13(1), 207-216. doi:[10.22232/stj.2025.13.01.18](https://doi.org/10.22232/stj.2025.13.01.18). Target. Vol. 13 Issue 1, January 2025, first published in print; digital release online 29 September 2025. [wiki: stj-13-1-18-assamese-lip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/stj-13-1-18-assamese-lip/article.md)
2. <a id="ref-2"></a>Lu, Y., Li, H. “Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory.” *Applied Sciences*, 2019, 9(8), 1599. doi:[10.3390/app9081599](https://doi.org/10.3390/app9081599). Prior; ten self-recorded English digits, six speakers, random 80/20 division; 88.2% with attention, 84.9% CNN-LSTM. [wiki: doi-10.3390-app9081599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-app9081599/article.md)
3. <a id="ref-3"></a>Aripin, Setiawan, A. “Indonesian Lip-Reading Detection and Recognition Based on Lip Shape Using Face Mesh and Long-Term Recurrent Convolutional Network.” *Applied Computational Intelligence and Soft Computing*, 2024, 6479124. doi:[10.1155/2024/6479124](https://doi.org/10.1155/2024/6479124). Prior; self-recorded Indonesian words; LRCN; 95.42% on a separate 10% test set. [wiki: acisc-6479124-inlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acisc-6479124-inlip/article.md)
4. <a id="ref-4"></a>Jeon, S., Kim, M. S. “Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications.” *Sensors*, 2022, 22(20), 7738. doi:[10.3390/s22207738](https://doi.org/10.3390/s22207738). Prior; self-recorded keywords; 3D CNN front-end with a bidirectional GRU. [wiki: doi-10.3390-s22207738](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22207738/article.md)
5. <a id="ref-5"></a>Pourmousa, H., Özen, Ü. “Lip reading using deep learning in Turkish language.” *IAES International Journal of Artificial Intelligence*, 2024, 13(3), 3250-3261. doi:[10.11591/ijai.v13.i3.pp3250-3261](https://doi.org/10.11591/ijai.v13.i3.pp3250-3261). Self-recorded Turkish words; test set disjoint from training and validation data; describes Pourmousa and Özen 2022 (Turkish numbers, CNN) and Atila and Sabaz 2022 (ResNet-18 with Bi-LSTM). [concurrent] [wiki: w4400733400-turkish24](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w4400733400-turkish24/article.md)
6. <a id="ref-6"></a>Jeon, S., Lee, J., Lee, Y. “Dual-Stream Former: A Dual-Branch Transformer Architecture for Visual Speech Recognition.” *AI*, 2025, 6(9), 222. doi:[10.3390/ai6090222](https://doi.org/10.3390/ai6090222). Separate test on ten participants not involved in dataset construction; mean CER 4.06%. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/dual-stream-former-a-dual-branch-transformer-architecture-for-visual-speech-recognition) [wiki: doi-10.3390-ai6090222](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-ai6090222/article.md)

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
- [`components/M06/self-recorded-word-lipreading-cnn-recurrent.csv`](../../components/M06/self-recorded-word-lipreading-cnn-recurrent.csv): M06 topic "self-recorded-word-lipreading-cnn-recurrent", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/self-recorded-word-lipreading-test-separation.csv`](../../components/M12/self-recorded-word-lipreading-test-separation.csv): M12 topic "self-recorded-word-lipreading-test-separation", every candidate paper with its decision (6960 slot-filled, 407 pattern match, usual design in 7, 4 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models](../adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models/) (2025). Behind the best noisy results at publication (6.4% against 4.0% word error, 0 dB babble); first noise-specific adapter switching in AVSR, but its gain is not separated from extra stored parameters.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [AlignVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition](../alignvsr-audio-visual-cross-modal-alignment-for-visual-speech-recognition/) (2025). New best LRS2 lip reading without extra video (30.2% vs 33.6% WER), level with concurrent SyncVSR; its alignment loss repeats a 2021 design, and its 0.5-point edge over SyncVSR is within run spread.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
