# Personalized One-Shot Lipreading for an ALS Patient

Sen, B., Agarwal, A., Mukhopadhyay, R., Namboodiri, V., Jawahar, C. V. · BMVC 2021 · 2021 · [arXiv:2111.01740](https://arxiv.org/abs/2111.01740)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Mouthed words (ALS patient); YouTube speech of four other speakers | Voiced speech, healthy speakers |  | ● Standard (Patient filmed at home.) |
| M02 Teacher signal | Word labels | Word labels |  | ● Standard (Generated clips take the synthesised word as label.) |
| M03 Train / calibrate | One real clip per word plus Wav2Lip clips of the user; Variational Encoders loss | Recorded video only, among 375 prior | 370 of 375 | ● Standard (Generated clips [@kumar2020harnessing] and one-shot enrolment [@stafylakis2018embeddings] predate it.) |
| M04 Use-time act | Isolated words, offline | Voiced isolated words |  | ● Standard (Mouthed (patient) or voiced.) |
| M05 Sensing | RGB lip crops, 88x88 grey | Camera, mouth crop |  | ● Standard (dlib landmarks.) |
| M06 Decoding | ResNet-18 with BiGRU or TCN | ResNet with recurrent or TCN back end |  | ● Standard (Backbone of [@feng2020lrwp].) |
| M07 Runtime aids | Personal vocabularies, 70-200 words | Fixed corpus vocabulary |  | ● Standard (Patient list chosen with family.) |
| M08 Output | Word class, top-1/top-5 | Word class |  | ● Standard (No sentences.) |
| M09 Confirmation | None evaluated (website used to collect labels) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Self-collected; patient 200 train, 320 test | Public corpus splits |  | ● Standard (Website labels could be picked from displayed predictions; release not stated.) |
| M12 Evaluation | Top-1/top-5, one run, no validation split | One value per condition |  | ● Standard (No validation split; amount of generated data chosen from accuracy plots.) |
| M13 Hardware & limits | Not stated for the deployed website | Model size or compute often stated |  | ✕ Not reported (No model size or latency.) |

</details>

## Verdict

The headline, 83.2% top-5 and 68.1% top-1 on 200 words mouthed by one ALS patient with one real clip per word [[1]](#ref-1), shares no measure with other work: the nearest earlier one-shot lip-reading figure is 43.8% top-1 error on 150 LRW words held out of training [[2]](#ref-2), the nearest later one 81.7% on 30 silent commands enrolled from one voiced example each by 16 healthy users [[3]](#ref-3). The training recipe (M03) is standard: lip clips generated from text-to-speech audio for words with no recording [[4]](#ref-4) and one-shot recognition of unseen words [[2]](#ref-2) predate it uncited, which contradicts the paper's broad claim of priority for one-shot lipreading (Sec. 1, Appendix), while its narrower claim for personalised vocabularies stands. Gains split across three steps: on the patient's top-5, generated clips add 5.5 points, augmentation 7.1 and the Variational Encoders 8.0 (Table 2)<!--calc-->. The abstract's 62.6% for "comparable methods" is the authors' baseline without generated data, and 120 of the 320 patient test clips were labelled through a website that showed a model's predictions, where the helper could pick a displayed word or type one (Sec. 3).

## Against the field, component by component

### M03 Training: one real clip per word plus generated clips of the user

**Usual approach:** Of 375 earlier lip-reading, VSR and AVSR decoders, 370 train on recorded video only; 2 of the other 5 use lip video generated from text or speech, Kumar et al. with text-to-speech audio driving a GAN for unrecorded phrases [[4]](#ref-4) and DualLip [[5]](#ref-5), and none renders the test user's face (Appendix). Of 4 earlier few-shot or unseen-word decoders, 3 enrol words absent from training, 2 of them lip readers: embedding matching with 1 to 16 examples [[2]](#ref-2) and generated clips alone [[4]](#ref-4); none fine-tunes on one real clip per word (Appendix). The paper fine-tunes an LRW-pretrained lip reader [[6]](#ref-6) on one real clip per word plus Wav2Lip clips [[7]](#ref-7) of the speaker's own face, about 1 hour of generated clips per speaker (Sec. 2).

**State of the art:** No benchmark is shared. Closest prior figures (2017, 2019): 43.8% one-shot top-1 error on 150 unseen LRW words [[2]](#ref-2), and 13.3% to 40% top-1 on 10 unseen OuluVS2 phrases with generated clips only [[4]](#ref-4). Later (2023): 81.7% one-shot on 30 silent commands with a frozen encoder and per-user linear head [[3]](#ref-3) [later]; at scale, generated video lowers LRS3 WER from 36.7% to 27.9% [[8]](#ref-8) [later].

Generated clips add 9.6 top-1 and 7.1 top-5 points on the five-speaker average with the same real labels (33.0% to 42.6%, 51.6% to 58.7%, Table 2)<!--calc-->, and two text-to-speech engines beat either alone on the patient (61.38% against 56.83% and 57.56%, Table 3). The Variational Encoders add 2.8 top-1 but 8.1 top-5 points over plain classification with augmentation, yet lose top-1 on Spk-2 (33.4% to 31.2%) and Joe Biden (64.5% to 61.4%, Table 2)<!--calc-->; the authors report the Biden failure and homophene confusion (Sec. 3.1). Dropping the distance term costs 1.3 top-1 but 4.8 top-5 points on average, 6.5 on the patient (Supplementary Table 1)<!--calc-->, as the authors note (Supplementary Sec. 1.2). The paper states the generated amount but not how much unlabelled footage each speaker needs, so no saving can be stated against the 20 hours per speaker of the group's earlier personal model [[9]](#ref-9) (Sec. 1).

Verdict standard, as a judgment that the difference is not supported well enough to call. Rendering on the user's own face, the one design no earlier decoder has (Appendix), joins Kumar et al.'s text-to-speech clips to a talking-face generator run on the test speaker, and no run compares own-face with other-face clips, so its gain is unattributed (Table 2). The Variational Encoders vary the VAE and adversarial adaptation the authors cite (Sec. 2.1).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Mouthed words (ALS patient); YouTube speech of four other speakers | Voiced speech, healthy speakers | – | standard |
| M02 Training-only supervision | Word labels | Word labels | – | standard |
| M03 Training and adaptation | One real clip per word plus Wav2Lip clips of the user; Variational Encoders loss | Recorded video only, among 375 prior (370) | – | standard |
| M04 Use-time action | Isolated words, offline | Voiced isolated words | – | standard |
| M05 Sensors | RGB lip crops, 88x88 grey | Camera, mouth crop | – | standard |
| M06 Processing and decoding | ResNet-18 with BiGRU or TCN | ResNet with recurrent or TCN back end | – | standard |
| M07 Lexicon and LM | Personal vocabularies, 70-200 words | Fixed corpus vocabulary | – | standard |
| M08 Output | Word class, top-1/top-5 | Word class | – | standard |
| M09 Confirmation | None evaluated (website used to collect labels) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Self-collected; patient 200 train, 320 test | Public corpus splits | – | standard |
| M12 Evaluation | Top-1/top-5, one run, no validation split | One value per condition | – | standard |
| M13 Device and cost | Not stated for the deployed website | Model size or compute often stated | – | not reported |

## Where the claims outrun the evidence

- Contribution 3 (Sec. 1), priority for one-shot lipreading, is contradicted by [[2]](#ref-2), which recognised 150 unseen LRW words from one example each in 2017 (Appendix); the Sec. 3.1 claim for personalised vocabularies stands.
- With the same generated and augmented data, plain classification reaches 75.2% top-5 and 61.3% top-1 on the patient, so the method's margin is 8.0 top-5 points in one run, not the abstract's gap to 62.6% (Table 2)<!--calc-->.
- Labels of the 120 website clips picked from displayed words would lean toward the displaying model, most at top-5 (Sec. 3); the paper does not say how many were picked rather than typed. 200 clips from the same sessions train the two-shot model reported at 89.36% top-5 on this set (Table 3).

## What the field needs next

- M03: clips rendered over the user's face against clips over other speakers at equal count, and frozen-encoder enrolment (PLDA [[2]](#ref-2) or a per-user linear head [[3]](#ref-3)) on the same patient words.
- M11: a patient test set labelled without model output on screen, with a validation split for every selected setting.

## Questions for the authors

- How much unlabelled footage per speaker did Wav2Lip use, and was it disjoint from the videos the test clips were cut from?
- Which model's predictions did the website display, and how many of the 120 test labels were chosen from displayed words rather than typed?
- On which data was the amount of generated data per speaker selected, and how much do the Table 2 values vary across seeds?

## Appendix: literature search

Population: lip-reading, VSR and AVSR studies whose title or component record names lip reading, visual speech recognition or audio-visual speech recognition, merged by real title, target excluded (1,055 unique studies). Dating against 2021-11 (arXiv v1, 2 Nov 2021): prior before 2021-05, [concurrent] 2021-05 to 2022-05, [later] after; months from arXiv ids, else year. Decoders after removing surveys, reviews, datasets, perception studies, records with no decoding task and one talking-face generator: 375 prior, 23 [concurrent], 62 date unresolved, 433 [later].

**M03, synthetic-biosignal-training-data** (topic table, appended). Inclusion rule: recognisers trained on visual input generated by a model (lip or face video driven by text or speech, visual features generated from audio, real clips re-rendered in new poses), alone or with recorded video, each labelled by whose face the generated clips show; generators with no recogniser trained on their output, frames generated only inside a loss, perception studies and related-work mentions excluded. Topic counts: slot-filled M03 1526 unique studies; keyword matches 13 unique studies (topic table). Over the 375 prior decoders, main-text keyword matches for generated visual input near training or augmentation, or for talking-face tools: 19 prior studies, each decided: 5 included (lip video generated from text or speech 2 [[4]](#ref-4), [[5]](#ref-5); re-rendered real clips 1 [[10]](#ref-10); visual features generated from audio for AVSR 2, Su et al. 2018 and Liu et al. 2020, the latter decided on its record without source text), 14 excluded; 4 [concurrent] matches, none included. Usual design: recorded video only, 370 of 375 (pattern match, unique studies). Generated clips of the test user's own face: 0 of 375. Known-item recall 1.0 (2 of 2: Kumar et al. 2019, DualLip). Read for this topic: [[4]](#ref-4); earlier reads of the topic table include [[5]](#ref-5) and [[10]](#ref-10).

**M03, few-shot-user-vocabulary-enrollment** (topic table, appended). Inclusion rule: word or command decoders from any non-acoustic signal that enrol words absent from network training (from a few real examples, from generated examples, or through sub-word units) or apply few-shot or metric matching to word classes, from the topic table population plus a main-text search of the lip-reading population (one-shot, few-shot, low-shot, zero-shot, unseen words or classes, personalised lip models, user-defined vocabularies); keyword spotting from text queries and speaker adaptation on trained words excluded. Topic counts: slot-filled M03 1526 unique studies; keyword matches 30 unique studies (topic table). Lip population search: 12 matches among prior, [concurrent] and date-unresolved decoders, 2 qualifying. Design labels (confirmed, 4 prior unique studies): embedding matching of unseen words 1 [[2]](#ref-2), generated clips only 1 [[4]](#ref-4), sub-word units 1 (surface EMG, 2006), metric matching on trained classes 1 (EEG, 2020); network fine-tuned on one real example per new word 0. [Concurrent]: 2 metric-matching decoders on trained classes (EEG, surface EMG). Known-item recall 1.0 (2 of 2). Read for this topic: [[2]](#ref-2), [[4]](#ref-4), [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Sen, B., Agarwal, A., Mukhopadhyay, R., Namboodiri, V., Jawahar, C. V. “Personalized One-Shot Lipreading for an ALS Patient.” *British Machine Vision Conference (BMVC)*, 2021. arXiv:[2111.01740](https://arxiv.org/abs/2111.01740). Target. [wiki: arxiv-2111.01740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2111.01740/article.md)
2. <a id="ref-2"></a>Stafylakis, T., Tzimiropoulos, G. “Deep Word Embeddings for Visual Speech Recognition.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2018)*, 2018, 4974-4978. doi:[10.1109/ICASSP.2018.8461347](https://doi.org/10.1109/ICASSP.2018.8461347). arXiv:[1710.11201](https://arxiv.org/abs/1710.11201). Prior; one-shot to 16-shot recognition of 150 LRW words held out of training. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-word-embeddings-for-visual-speech-recognition) [wiki: arxiv-1710.11201](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.11201/article.md)
3. <a id="ref-3"></a>Su, Z., Fang, S., Rekimoto, J. “LipLearner: Customizable Silent Speech Interactions on Mobile Devices.” *Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems*, 2023. doi:[10.1145/3544548.3581465](https://doi.org/10.1145/3544548.3581465). arXiv:[2302.05907](https://arxiv.org/abs/2302.05907). Later; one-shot enrolment of silent commands with a frozen encoder. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/liplearner-customizable-silent-speech-interactions-on-mobile-devices) [wiki: arxiv-2302-05907-liplearner](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302-05907-liplearner/article.md) [wiki: arxiv-2302.05907](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.05907/article.md) [wiki: doi-10.1145-3544548.3581465](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3544548.3581465/article.md)
4. <a id="ref-4"></a>Kumar, Y., Sahrawat, D., Maheshwari, S., Mahata, D., Stent, A., Yin, Y., et al. “Harnessing GANs for Zero-Shot Learning of New Classes in Visual Speech Recognition.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2020, 34(3), 2645-2652. doi:[10.1609/aaai.v34i03.5649](https://doi.org/10.1609/aaai.v34i03.5649). arXiv:[1901.10139](https://arxiv.org/abs/1901.10139). Prior; text-to-speech audio drives a GAN to generate clips of unseen phrases. [wiki: arxiv-1901.10139](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1901.10139/article.md)
5. <a id="ref-5"></a>Chen, W., Tan, X., Xia, Y., Qin, T., Wang, Y., Liu, T. “DualLip: A System for Joint Lip Reading and Generation.” *Proceedings of the 28th ACM International Conference on Multimedia (MM)*, 2020, 1985-1993. doi:[10.1145/3394171.3413623](https://doi.org/10.1145/3394171.3413623). arXiv:[2009.05784](https://arxiv.org/abs/2009.05784). Prior; generated lip video from unlabelled text trains the lip reader. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/duallip-a-system-for-joint-lip-reading-and-generation) [wiki: arxiv-2009.05784](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.05784/article.md)
6. <a id="ref-6"></a>Feng, D., Yang, S., Shan, S., Chen, X. “Learn an Effective Lip Reading Model without Pains.” *arXiv preprint*, 2020. arXiv:[2011.07557](https://arxiv.org/abs/2011.07557). Prior; backbone used by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learn-an-effective-lip-reading-model-without-pains) [wiki: arxiv-2011.07557](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.07557/article.md)
7. <a id="ref-7"></a>Prajwal, K. R., Mukhopadhyay, R., Namboodiri, V. P., Jawahar, C. V. “A Lip Sync Expert Is All You Need for Speech to Lip Generation In the Wild.” *Proceedings of the 28th ACM International Conference on Multimedia (MM)*, 2020, 484-492. doi:[10.1145/3394171.3413532](https://doi.org/10.1145/3394171.3413532). Prior; talking-face generator used to render the training clips.
8. <a id="ref-8"></a>Liu, X., Lakomkin, E., Vougioukas, K., Ma, P., Chen, H., Xie, R., et al. “SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18806-18815. doi:[10.1109/CVPR52729.2023.01803](https://doi.org/10.1109/CVPR52729.2023.01803). arXiv:[2303.17200](https://arxiv.org/abs/2303.17200). Later; generated lip video at scale for VSR training. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/synthvsr-scaling-up-visual-speech-recognition-with-synthetic-supervision) [wiki: arxiv-2303.17200](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.17200/article.md) [wiki: cvf23-liu_synthvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-liu_synthvsr/article.md)
9. <a id="ref-9"></a>Prajwal, K. R., Mukhopadhyay, R., Namboodiri, V. P., Jawahar, C. V. “Learning Individual Speaking Styles for Accurate Lip to Speech Synthesis.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2020. doi:[10.1109/CVPR42600.2020.01381](https://doi.org/10.1109/CVPR42600.2020.01381). arXiv:[2005.08209](https://arxiv.org/abs/2005.08209). Prior; same group, speaker-specific lip-to-speech model. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-individual-speaking-styles-for-accurate-lip-to-speech-synthesis) [wiki: arxiv-2005.08209](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.08209/article.md) [wiki: cvf-prajwal20-lip2wav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-prajwal20-lip2wav/article.md)
10. <a id="ref-10"></a>Cheng, S., Ma, P., Tzimiropoulos, G., Petridis, S., Bulat, A., Shen, J., et al. “Towards Pose-Invariant Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 4357-4361. doi:[10.1109/ICASSP40776.2020.9054384](https://doi.org/10.1109/ICASSP40776.2020.9054384). arXiv:[1911.06095](https://arxiv.org/abs/1911.06095). Prior; re-rendered training clips. [wiki: arxiv-1911.06095](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.06095/article.md) [wiki: doi-10.1109-icassp40776.2020.9054384](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp40776.2020.9054384/article.md)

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
- [`components/M03/few-shot-user-vocabulary-enrollment.csv`](../../components/M03/few-shot-user-vocabulary-enrollment.csv): M03 topic "few-shot-user-vocabulary-enrollment", every candidate paper with its decision (1526 slot-filled, 30 pattern match, usual design in 7, 3 read in full)
- [`components/M03/synthetic-biosignal-training-data.csv`](../../components/M03/synthetic-biosignal-training-data.csv): M03 topic "synthetic-biosignal-training-data", every candidate paper with its decision (1526 slot-filled, 13 pattern match, usual design in 8, 3 read in full)


## More reviews in Lip & face video

- [An Attention Self-supervised Contrastive Learning based Three-stage Model for Hand Shape Feature Representation in Cued Speech](../an-attention-self-supervised-contrastive-learning-based-three-stage-model-for-hand-shape-feature-rep/) (2021). No shared measure: 20.37% French phoneme error vs 29.12% before, both on undocumented random splits; contrastive hand-encoder pretraining helps single frames, barely whole sentences.
- [Analysis of Visual Features for Continuous Lipreading in Spanish](../analysis-of-visual-features-for-continuous-lipreading-in-spanish/) (2021). No shared measure: 23.7% WER on Spanish TV video, but with a language model built from the 120 test sentences; open decoding exceeded 90%. The feature ranking is within the error bars.
- [Audio-Visual Information Fusion Using Cross-modal Teacher-Student Learning for Voice Activity Detection in Realistic Environments](../audio-visual-information-fusion-using-cross-modal-teacher-student-learning-for-voice-activity-detect/) (2021). No shared benchmark: 95.73% frame accuracy on a private car test set, 0.99 points over its own audio-only detector. Bilinear fusion and teacher-student training each add under a point.
- [Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party](../audio-visual-multi-talker-speech-recognition-in-a-cocktail-party/) (2021). With a same-conference rival, first to transcribe two overlapping talkers from every face in one encoder: 9.10% WER, half its audio-only baseline. No matched earlier result or face-order control.
- [Audio-Visual Speech Recognition is Worth 32x32x8 Voxels](../audio-visual-speech-recognition-is-worth-32x32x8-voxels/) (2021). Tubelet-transformer lip-reading front end with no prior match (decoding, Appendix), but standard: 5.3x baseline parameters, no spread; video-only gain on two test sets, AV gain absent.
- [Automatic Lip-Reading with Hierarchical Pyramidal Convolution and Self-Attention for Image Sequences with No Word Boundaries](../lip-reading-with-hierarchical-pyramidal-convolution-and-self-attention/) (2021). New LRW best over prior work in 2020 (86.83% vs 85.3%), already behind concurrent systems; the multi-scale front end carries the gain, while the attention pooling repeats earlier frame weighting.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
