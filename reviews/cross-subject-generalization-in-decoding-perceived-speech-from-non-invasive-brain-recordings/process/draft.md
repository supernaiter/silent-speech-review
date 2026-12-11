# Cross-Subject Generalization in Decoding Perceived Speech from Non-Invasive Brain Recordings

Zhang A, Wang B, Wu X, Cheng H, Chen J. arXiv preprint, 2026. [arXiv:2608.22420](https://arxiv.org/abs/2608.22420)

## Verdict

No earlier result shares CPSD's measure: it reaches 39.9% Top-10 among 128 candidate segments on Broderick 2018 EEG [[1]](#ref-1), while the only earlier result on that dataset, 17.7% among 1,842 segments, came from one model trained on all listeners [[2]](#ref-2); under the paper's protocol CPSD is level with that pooled model re-run (39.2%) on Broderick and 8.6 points above it on the three-subject Armeni MEG set<!--calc-->, and the same group's [concurrent] SICMD scores CPSD at 71.9% Top-10 on another dataset [[3]](#ref-3). Both changed components are standard. The training scheme (M03), pretraining on other listeners and fine-tuning on the new listener's labelled data, is absent from 16 earlier heard-speech EEG and MEG decoders (Appendix) but known from imagined-speech EEG [[4]](#ref-4), and the paper's own baselines run the same two stages. The input layer (M06) re-parameterises the sensor-position spatial attention of Défossez et al. [[2]](#ref-2), whose encoder the paper copies but whose spatial layer it never mentions. The claim that cross-subject perceived speech decoding is unaddressed is wrong: 9 of the 16 earlier decoders test listeners held out of training (Appendix), one on Broderick EEG [[5]](#ref-5).

## Against the field, component by component

### M03 Training: adapting to a new listener

**Usual approach:** Of 16 earlier EEG and MEG decoders of heard natural speech, 9 apply a model to held-out listeners without their data, e.g. VLAAI on 26 unseen subjects [[6]](#ref-6); 5 pool all listeners with the test listener in training, two of them behind a per-listener layer [[2]](#ref-2), [[7]](#ref-7); 2 train on one listener; 0 fine-tune a pretrained model on a held-out listener (Appendix). CPSD does the last, initialising the new subject layer from correlated components of the source layers.

**State of the art:** No earlier work reports this protocol (Appendix); the [concurrent] SICMD (2026) adopts it on another dataset, 82.7% against 71.9% Top-10 for CPSD [[3]](#ref-3). Against the pooled model of Défossez et al. (2023), re-run on the paper's splits, CPSD leads by 8.6, 3.9 and 0.7 Top-10 points on Armeni, PKUEEG and Broderick<!--calc-->, and CPSD's own pooled version beats CPSD by 1.7, 2.5 and 6.1 points, as the authors state (§IV-F7).

Outside heard speech the scheme is old: a CNN pretrained on source subjects was transferred to a new subject for imagined-speech EEG in 2021 [[4]](#ref-4), and heard-word cues in sleep were fine-tuned on unseen subjects in 2023 [[8]](#ref-8). Earlier heard-speech work fine-tuned only listeners seen in training; Bollens et al. called new-subject fine-tuning "the most realistic case" and left it undone [[9]](#ref-9). CPSD applies a known recipe to a new task (Appendix), and it does not beat pooled training; its gain is cost, 7.5% and 15.6% of the pooled training steps (§IV-F4). No ablation isolates the subject-layer initialisation (Table III). Verdict: standard.

### M06 Input mapping: positional-encoding spatial attention

**Usual approach:** 12 of the 16 earlier decoders feed a fixed sensor vector; 4 map sensors onto virtual channels by position with the spatial attention of Défossez et al. [[2]](#ref-2), also used by d'Ascoli et al. [[7]](#ref-7) (Appendix). PESA keeps its positions (same MNE layout function) and its softmax onto 270 virtual channels (§III-B1), replacing the learned Fourier functions with an MLP scored against fixed sinusoidal vectors.

**State of the art:** In Défossez et al. (2023), removing spatial attention cost 2.3 Top-10 points on Broderick (17.7 to 15.4%) [[2]](#ref-2)<!--calc-->; no work compares the two parameterisations.

PESA adds 11.0, 13.8 and 4.6 points on top of the two-stage scheme (Table III)<!--calc-->, but its "Base" is the target-only model "without utilizing the PESA module" (§IV-F2), and the paper does not say whether that model keeps the original spatial attention. If not, the gain is that of any position-based spatial layer, already known; with target-only training PESA moves Broderick by 0.4 points (18.1 vs 17.7%)<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Story listening | Story listening | – | standard |
| M02 Training-only supervision | wav2vec 2.0 XLSR-53 features | wav2vec 2.0 features | – | standard |
| M03 Training and adaptation | Pretrain on others, fine-tune on new listener | Held-out listeners without their data (9 of 16) (9) | – | standard |
| M04 Use-time action | Listening | Listening | – | standard |
| M05 Sensors | MEG 275 ch; EEG 64 and 128 ch | Public EEG/MEG sets | – | standard |
| M06 Processing and decoding | Positional-encoding spatial attention | Fixed sensor vector (12 of 16) (12) | – | standard |
| M07 Lexicon and LM | None (segment retrieval) | Retrieval | – | not applicable |
| M08 Output | Heard 3 s segment, 128 or 1024 candidates | Segment retrieval | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Stimulus timing | Stimulus timing | – | standard |
| M12 Evaluation | Leave-one-subject-out; no repeated runs | Subject-wise test | – | standard |
| M13 Device and cost | Offline, one GPU | Offline | – | not applicable |

## Where the claims outrun the evidence

- "This is the first cross-subject decoding framework specifically designed for perceived speech decoding" (§I) and "has not been addressed in previous work" (§IV-C) conflict with nine earlier held-out-listener decoders (Appendix), including subject-independent match-mismatch on Broderick [[5]](#ref-5). What is new is fine-tuning with the new listener's data; zero-shot use beats chance in 21 of 47 subjects (§IV-F5), and the authors name it future work (§VI).
- The abstract's margins of 6.8, 15.4 and 15.8 points are against CL-CS, an emotion-recognition method (Table II, §IV-F1). Against the pooled model the encoder comes from, the Broderick margin is 0.7 points with across-subject SDs of 12.4 to 15.3 (Tables II, V)<!--calc-->.
- The t-test gives p < 0.001 on every dataset, including Armeni with three subjects, without naming its unit (§IV-F1); no repeated training runs are reported (§IV-D).
- PESA's hyperparameters were set on Broderick by "the highest Top-10 accuracy" without naming the selection set (§IV-F6).

## What the field needs next

- M06: PESA against the original spatial attention and against no spatial layer, inside the same two-stage training.
- M03: the subject-layer initialisation against random and mean initialisation, and accuracy against the new listener's labelled minutes, down to zero.
- M12: Broderick scored over all 1,842 test segments as in Défossez et al. [[2]](#ref-2), so numbers compare across papers.

## Questions for the authors

- Do Base and Brainmagic keep the Fourier spatial attention of the original model?
- What is the unit of the paired t-test, and how is p < 0.001 reached with three Armeni subjects?
- Were PESA's hyperparameters chosen on validation or test data?
- How many minutes of the new listener's data does personal specialization use?

## Appendix: literature search

M03 perceived-speech-noninvasive-new-listener-adaptation. Inclusion rule: EEG or MEG decoders of heard natural speech (stories, audiobooks or sentences; segment identification, match-mismatch, or reconstruction of envelope, spectrogram, speech features or words) whose records match cross-listener terms, plus every such decoder the target cites, first public before 2026-02-23 (target 2026-08-23); auditory attention decoding, isolated syllable, vowel or cue classification, imagery, reading, fMRI and fNIRS, analyses without a decoder, datasets, competitions and reviews excluded; versions merged. Counts: 1526 unique studies slot filled for M03; 85 unique studies (102 records) by keyword match on the study records, plus 9 records found by title search or cited by the target; every candidate has an include, exclude or [concurrent] decision. A main-text keyword search for pretraining on other listeners with fine-tuning on a new listener matched only the [concurrent] SICMD. Prior population: 16 unique studies, unclassified 0. Design counts: held-out listeners without their data 9 of 16; pooled over listeners, test listener in training 5 of 16; own listener only 2 of 16; pretraining on other listeners plus fine-tuning on the held-out listener 0 of 16 (VLAAI and Bollens et al. fine-tune seen listeners only). Closest designs outside the population: Panachakel and Ganesan 2021 (imagined-speech EEG), Zheng et al. 2023 (heard-word cues in sleep). Read in full or at the deciding passage: [[2]](#ref-2), [[6]](#ref-6), [[9]](#ref-9), [[5]](#ref-5), [[7]](#ref-7), [[4]](#ref-4), [[8]](#ref-8), [[3]](#ref-3). Known-item recall (decoders cited by the target and in the collection): 1.0 (2 of 2).

M06 perceived-speech-noninvasive-sensor-position-input-mapping. Inclusion rule: the same 16-study population; 7345 unique studies slot filled for M06, 85 unique studies by keyword match. Design counts: fixed sensor vector 12 of 16; position-conditioned spatial attention onto virtual channels 4 of 16 (Défossez et al. 2022, d'Ascoli et al. 2024, Jayalath et al. 2025, LibriBrain 2025), each confirmed at the method passage. Read: [[2]](#ref-2), [[7]](#ref-7). Known-item recall: 1.0 (1 of 1).

## References

Numbered by first citation. BibTeX in the same order and keys: [cross-subject-generalization-in-decoding-perceived-speech-from-non-invasive-brain-recordings.bib](cross-subject-generalization-in-decoding-perceived-speech-from-non-invasive-brain-recordings.bib).

1. <a id="ref-1"></a>Zhang, A., Wang, B., Wu, X., Cheng, H., Chen, J. “Cross-Subject Generalization in Decoding Perceived Speech from Non-Invasive Brain Recordings.” *arXiv preprint*, 2026. arXiv:[2608.22420](https://arxiv.org/abs/2608.22420). Target. arXiv 2608.22420v1 (2026-08-23), IEEE/ACM TASLP manuscript format. [wiki: arxiv-2608.22420](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.22420/article.md)
2. <a id="ref-2"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5(10), 1097–1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Prior; cited by the target as Brainmagic; the target copies its encoder. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
3. <a id="ref-3"></a>Zhang, A., Chen, J. “Subject-Invariant Cross-Modal Decoding of Perceived Speech from Brain Recordings.” *arXiv preprint*, 2026. arXiv:[2609.30832](https://arxiv.org/abs/2609.30832). Concurrent; same group; adopts the target's protocol. [concurrent] [wiki: arxiv-2609.30832](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.30832/article.md) [wiki: arxiv-2609-30832-xmodal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-30832-xmodal/article.md)
4. <a id="ref-4"></a>Panachakel, J. T., Ganesan, R. A. “Decoding Imagined Speech From EEG Using Transfer Learning.” *IEEE Access*, 2021, 9, 135370–135385. doi:[10.1109/ACCESS.2021.3116196](https://doi.org/10.1109/ACCESS.2021.3116196). Prior; imagined-speech EEG; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-from-eeg-using-transfer-learning) [wiki: doi-10.1109-access.2021.3116196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2021.3116196/article.md)
5. <a id="ref-5"></a>Soman, A., Sinha, V., Ganapathy, S. “Enhancing the EEG Speech Match Mismatch Tasks With Word Boundaries.” *Proc. Interspeech 2023*, 2023, 5177–5181. doi:[10.21437/Interspeech.2023-2378](https://doi.org/10.21437/Interspeech.2023-2378). Prior; Broderick EEG, subject-independent evaluation; not cited by the target. [wiki: isca-soman23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-soman23_interspeech/article.md) [wiki: isca-soman23-matchmismatch](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-soman23-matchmismatch/article.md)
6. <a id="ref-6"></a>Accou, B., Vanthornhout, J., Van hamme, H., Francart, T. “Decoding of the speech envelope from EEG using the VLAAI deep neural network.” *Scientific Reports*, 2023, 13(1), 812. doi:[10.1038/s41598-022-27332-2](https://doi.org/10.1038/s41598-022-27332-2). Prior; cited by the target as a baseline; first public as bioRxiv 10.1101/2022.09.28.509945. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network) [wiki: doi-10.1038-s41598-022-27332-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-27332-2/article.md) [wiki: pmc-9842721-vlaai](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9842721-vlaai/article.md)
7. <a id="ref-7"></a>d'Ascoli, S., Bel, C., Rapin, J., Banville, H., Benchetrit, Y., Pallier, C., et al. “Towards decoding individual words from non-invasive brain recordings.” *Nature Communications*, 2025, 16, 10521. doi:[10.1038/s41467-025-65499-0](https://doi.org/10.1038/s41467-025-65499-0). arXiv:[2412.17829](https://arxiv.org/abs/2412.17829). Prior; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41467-025-65499-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-65499-0/article.md) [wiki: pmc-12658044-word-meg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-word-meg/article.md) [wiki: pmc-12658044-worddec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-worddec/article.md)
8. <a id="ref-8"></a>Zheng, H., Chen, Z., Wang, H., Zhou, J., Zheng, L., Lin, P., et al. “SI-SD: Sleep Interpreter through awake-guided cross-subject Semantic Decoding.” *arXiv preprint*, 2023. arXiv:[2309.16457](https://arxiv.org/abs/2309.16457). Prior; heard-word cues during sleep; not cited by the target. [wiki: arxiv-2309.16457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.16457/article.md)
9. <a id="ref-9"></a>Bollens, L., Accou, B., Van hamme, H., Francart, T. “Contrastive representation learning with transformers for robust auditory EEG decoding.” *Scientific Reports*, 2025, 15, 28744. doi:[10.1038/s41598-025-13646-4](https://doi.org/10.1038/s41598-025-13646-4). Prior; preprint Research Square 10.21203/rs.3.rs-5013011/v1 (2024-10); not cited by the target. [wiki: scirep-13646-eegcontrast](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/scirep-13646-eegcontrast/article.md) [wiki: pmc-12329020-contrastaad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12329020-contrastaad/article.md)
