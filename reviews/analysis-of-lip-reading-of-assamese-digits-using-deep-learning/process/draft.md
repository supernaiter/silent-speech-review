# Analysis of Lip Reading of Assamese Digits using Deep Learning

Rabinder Kumar Prasad, Dhiraj Kalita, Zakariya Momin Mondal, M. Tiken Singh, S Md S Askari, Chandan Kalita. Science and Technology Journal 13(1), 207-216, 2025. [doi:10.22232/stj.2025.13.01.18](https://doi.org/10.22232/stj.2025.13.01.18)

## Verdict

The 83% test accuracy on self-recorded Assamese digits [[1]](#ref-1) shares no measure with earlier work; on the closest earlier task, a CNN-LSTM on ten self-recorded English digits with the same random 80/20 division reached 84.9% without and 88.2% with attention [[2]](#ref-2), and that remains the closest comparison today. The recognition network (M06) is standard: 5 of 9 earlier classifiers of self-recorded word or digit sets put a recurrent layer after a convolutional front-end (Appendix), and its 7-point lead over its baselines rests on two undescribed networks. Evaluation (M12) is standard against a field where 7 of 9 earlier studies keep no test set apart (Appendix), but the paper lists augmentation before the division into training, validation and test data and never says that speakers or augmented copies are kept apart, so the 83% does not support its conclusion that the model is ready for real-time deployment. The 30-speaker dataset is the contribution that stands, but the paper states no release.

## Against the field, component by component

### M06 Recognition network: 3D convolution with two LSTM layers

**Usual approach:** 5 of 9 earlier classifiers of self-recorded word, phrase or digit sets pair a convolutional front-end with an LSTM or GRU (Appendix), among them Lu and Li on English digits [[2]](#ref-2), Aripin and Setiawan's LRCN on Indonesian words [[3]](#ref-3) and Jeon and Kim's 3D CNN with a bidirectional GRU [[4]](#ref-4). The paper's network (Conv3D layers in Table 4, two LSTM layers in the Results text) is of this family.

**State of the art:** the closest matched task and design is Lu and Li (2019), 88.2% on ten English digits from six speakers [[2]](#ref-2); the best self-recorded word result with a separate test set is 95.42% on ten Indonesian words (2024) [[3]](#ref-3). The paper cites neither.

The ranking against "RNN+LSTM" (76%) and "RNN+CNN" (68%) in Table 5 is not interpretable: the baselines have no layer description and one run each is reported. Lu and Li's CNN-LSTM with and without attention is the controlled contrast this paper lacks [[2]](#ref-2). Verdict: standard.

### M12 Evaluation: random division after augmentation

**Usual approach:** 7 of 9 earlier self-recorded word classifiers keep no test set apart from training and tuning data or state no division (Appendix); Lu and Li divide recordings randomly 80/20 [[2]](#ref-2). Pourmousa and Ozen are one of the two exceptions, with test data "not found in the training and validation dataset" [[5]](#ref-5).

**State of the art:** 95.42% on a held-out 10% test set beside a 10% validation set, ten Indonesian words (2024) [[3]](#ref-3).

The paper names 20% test and 10% validation portions, but its preprocessing runs augmentation as step (d) and then divides the concatenated images "into training, validation, and testing groups", and Table 3 sizes only the whole set, from 2,230 to 6,200 after augmentation. The text calls augmentation "synthetic training images", but neither the order nor the sizes show it was confined to training data. With copies of one recording possibly on both sides and no speaker separation stated, the narrow gap between training and validation curves (Fig. 9) and the 83% measure recognition of seen speakers and possibly seen recordings. This undoes the conclusion that the model "is now ready for real-time deployment". Verdict: standard, because usual practice is no stricter.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced Assamese digits 0 to 10, 30 self-recorded speakers, three repetitions each | Voiced words or digits recorded by the authors | – | standard |
| M02 Training-only supervision | Prompted digit labels | Prompted class labels | – | standard |
| M03 Training and adaptation | Supervised training from scratch, RMSprop, 100 epochs | Supervised training on the authors' recordings | – | standard |
| M04 Use-time action | Voiced digit video, visual stream only | Voiced speech video | – | standard |
| M05 Sensors | Frontal camera, 1920 x 1080 at 15 frames per second; dlib lip crop | Frontal camera with a mouth-region crop | – | standard |
| M06 Processing and decoding | 3D-convolution front-end with two LSTM layers on lip frames tiled into one 224 x 224 image | Convolutional front-end with an LSTM or GRU back-end (5) | Closest matched task: 88.2% on ten self-recorded English digits, six speakers, random 80/20 division (2019) [[2]](#ref-2) | standard |
| M07 Lexicon and LM | Closed set of digit classes (10 scored; 0 to 10 recorded) | Closed class set | – | standard |
| M08 Output | Digit class | Word or digit class | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Prompted digit as reference | Prompted label | – | standard |
| M12 Evaluation | 83% test accuracy; 20% test and 10% validation portions named, augmentation listed before the division, speaker separation not stated; one run per network | No test set kept apart from training and tuning data, or division not stated (7) | – | standard |
| M13 Device and cost | Offline evaluation; real-time readiness claimed without latency or hardware | Offline evaluation | – | not reported |

## Where the claims outrun the evidence

- **Noise.** Effectiveness "in noisy environments" is claimed (Abstract; Table 5 discussion) with no noise condition tested.
- **Features.** The Abstract promises geometric lip features and Fig. 2 measures lip height and width, but the input is the lip frames tiled into one 224x224 image (Fig. 5).
- **Classes.** Speakers say 0 to 10 (Table 2), Table 5 scores 10 classes, and Fig. 8 shows digits 0-9.
- **Size.** Thirty speakers, eleven digits and three repetitions (Table 2) give 990 recordings<!--calc-->, while Table 3 lists 2,230 before augmentation.

The authors themselves note that a larger, more diverse dataset is needed for generalization (Sec. 5, Conclusion).

## What the field needs next

- M12: a speaker-disjoint test on the Assamese digits, augmentation applied after the division to training data only, repeated runs.
- M01: release of the 30-speaker corpus as a shared measure.
- M06: the same division for the proposed network and for one pretrained on a large lip-reading corpus, the transfer route the authors name.

## Questions for the authors

- Were augmented copies made before or after the division?
- Are any test speakers absent from training?
- Are ten or eleven classes scored, and how many test samples?
- What are the layers of the two baselines?
- How do 30 speakers with three repetitions per digit yield 2,230 samples?

## Appendix: literature search

- **M06 self-recorded-word-lipreading-cnn-recurrent.** Inclusion rule: deep-network classifiers of closed word, phrase or digit sets from camera video recorded by the authors, first public 2016-01 to 2025-02 (target first public 2025-09; [concurrent] 2025-03 to 2026-03), labelled from the method section: convolutional front-end followed by an LSTM or GRU back-end / other. Population and include decisions from the topic table on self-recorded word lip reading (keyword matches 407 unique studies; slot-filled 6,960); candidates first public 2024-10 to 2025-02 re-decided with no addition. Prior population 9: CNN with recurrent back-end 5 (Lu and Li 2019, Aripin and Setiawan 2024, Jeon and Kim 2022 twice, Axyonov et al. 2023); other 4 (convolutional network only 3, LSTM over lip coordinates 1). Tier: confirmed (design labels per study). Works the target cites: decoders on public benchmarks (LipNet, Stafylakis and Tzimiropoulos, Fenghour et al., Vakhshiteh et al., Garg et al., Shirakata and Saitoh), Urdu sentence transcription (Faisal and Manzoor), enhancement (Adeel et al.), pre-2016 work and non-decoders excluded; Chickerur et al. 2019, Zhu et al. 2019, Abrar et al. 2019 and Miled et al. 2023 have no source text in the collection and are unclassified, as is Pourmousa and Ozen 2022 on Turkish numbers. Recall check: a main-text scan for digit classes with lip-reading terms returned 119 studies, none added. Read in full: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4). Known-item recall: 1 of 1 (1.0; Lu and Li 2019).
- **M12 self-recorded-word-lipreading-test-separation.** Inclusion rule: the same 9 prior studies, labelled from the passage describing the data division: test set kept apart from training and tuning data / training and validation only, or train/test with no tuning set / not stated. Keyword matches 407 unique studies (slot-filled 6,960). Test set kept apart 2 of 9; training/validation or train/test only 2; not stated 5. Tier: confirmed. Read in full: [[2]](#ref-2), [[3]](#ref-3), [[5]](#ref-5). State of the art: 95.42% [[3]](#ref-3). Known-item recall: 1 of 1 (1.0).

## References

Numbered by first citation. BibTeX in the same order and keys: [analysis-of-lip-reading-of-assamese-digits-using-deep-learning.bib](analysis-of-lip-reading-of-assamese-digits-using-deep-learning.bib).

1. <a id="ref-1"></a>Prasad, R. K., Kalita, D., Mondal, Z. M., Singh, M. T., Askari, S. M. S., Kalita, C. “Analysis of Lip Reading of Assamese Digits using Deep Learning.” *Science and Technology Journal*, 2025, 13(1), 207-216. doi:[10.22232/stj.2025.13.01.18](https://doi.org/10.22232/stj.2025.13.01.18). Target. Issue dated January 2025; published online 29 September 2025. [wiki: stj-13-1-18-assamese-lip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/stj-13-1-18-assamese-lip/article.md)
2. <a id="ref-2"></a>Lu, Y., Li, H. “Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory.” *Applied Sciences*, 2019, 9(8), 1599. doi:[10.3390/app9081599](https://doi.org/10.3390/app9081599). Prior; ten self-recorded English digits, six speakers, random 80/20 division; 88.2% with attention, 84.9% CNN-LSTM. [wiki: doi-10.3390-app9081599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-app9081599/article.md)
3. <a id="ref-3"></a>Aripin, Setiawan, A. “Indonesian Lip-Reading Detection and Recognition Based on Lip Shape Using Face Mesh and Long-Term Recurrent Convolutional Network.” *Applied Computational Intelligence and Soft Computing*, 2024, 6479124. doi:[10.1155/2024/6479124](https://doi.org/10.1155/2024/6479124). Prior; self-recorded Indonesian words; LRCN; 95.42% on a separate 10% test set. [wiki: acisc-6479124-inlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acisc-6479124-inlip/article.md)
4. <a id="ref-4"></a>Jeon, S., Kim, M. S. “Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications.” *Sensors*, 2022, 22(20), 7738. doi:[10.3390/s22207738](https://doi.org/10.3390/s22207738). Prior; self-recorded keywords; 3D CNN front-end with a bidirectional GRU. [wiki: doi-10.3390-s22207738](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22207738/article.md)
5. <a id="ref-5"></a>Pourmousa, H., Özen, Ü. “Lip reading using deep learning in Turkish language.” *IAES International Journal of Artificial Intelligence*, 2024, 13(3), 3250-3261. doi:[10.11591/ijai.v13.i3.pp3250-3261](https://doi.org/10.11591/ijai.v13.i3.pp3250-3261). Prior; self-recorded Turkish words; test set disjoint from training and validation data. [wiki: w4400733400-turkish24](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w4400733400-turkish24/article.md)
