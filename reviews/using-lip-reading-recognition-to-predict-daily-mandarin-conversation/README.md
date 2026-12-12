# Using Lip Reading Recognition to Predict Daily Mandarin Conversation

Muhamad Amirul Haq, Shanq-Jang Ruan, Wen-Jie Cai, Lieber Po-Hung Li. IEEE Access 10, 53481-53489, 2022. [doi:10.1109/ACCESS.2022.3175867](https://doi.org/10.1109/ACCESS.2022.3175867)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced Mandarin sentences, ten speakers | Voiced utterances |  | ● Standard |
| M02 Teacher signal | Prompted sentence labels | Prompted class labels |  | ● Standard |
| M03 Train / calibrate | Supervised, from scratch | Supervised training |  | ● Standard |
| M04 Use-time act | Voiced speech, video only | Voiced speech video |  | ● Standard |
| M05 Sensing | Phone camera, frontal, lip crop | Frontal camera, mouth crop |  | ● Standard |
| M06 Decoding | SE-ResNet-18; Bi-GRU then 1D convolutions | Recurrent or temporal-convolution back end after a ResNet-18 front end |  | ● Standard (No ablation of the 1D convolutions; same-recipe lead over Feng et al. 0.2 / 1.5 points with word boundaries) |
| M07 Runtime aids | 100 fixed sentences | Closed class set |  | ● Standard (Audio-derived segmentation is unavailable to a silent user) |
| M08 Output | One of 100 sentence classes | Class label |  | ● Standard |
| M09 Confirmation | None (offline) | None |  | – Not applicable |
| M10 Correction | None (offline) | None |  | – Not applicable |
| M11 Eval reference | Prompted sentence script | Prompted script |  | ● Standard |
| M12 Evaluation | Random 7:2:1 split, seen speakers | Test set not kept apart from tuning, or division not stated (3 of 3) | 3 of 8,995 | ● Standard (Headline on the random division; seeds and runs not reported) |
| M13 Hardware & limits | Offline, controlled recording | Offline laboratory |  | ● Standard |

</details>

## Verdict

On the shared word benchmarks the model [[1]](#ref-1) was level with the best earlier figure it lists on LRW (88.6% against 88.6% for CE-TSM [[2]](#ref-2); its own Abstract says 86.6%) and below it on LRW-1000 (57.2% against 57.8%), and its 94.2% on its own 100-sentence Mandarin set has no counterpart; today SyncVSR [later] reaches 93.2% on LRW with audio-token training targets [[3]](#ref-3) and SwinLip [later] 59.41% on LRW-1000 from video only [[4]](#ref-4). The recognition network (M06) is standard: its SE-ResNet-18 front end with a bidirectional GRU is the recipe of Feng et al. [[5]](#ref-5), and the paper shows no isolated effect of the added 1D convolutions. Evaluation (M12) is standard: unlike the three earlier classifiers of self-recorded word sets (Appendix), it names a test portion and tests unseen speakers, but its 10,000 samples from 1,000 unique videos are divided at random, so the 94.2% is a seen-speaker figure; unseen speakers reach 69.5%. The Abstract's state-of-the-art claim on LRW and LRW-1000 is contradicted by its own Sec. V.B.2, and "practical in real life" rests on 100 fixed sentences from ten seen speakers.

## Against the field, component by component

### M06 Recognition network: 1D convolutions after a Bi-GRU

**Usual approach:** earlier LRW and LRW-1000 decoders put a recurrent or a temporal-convolution back end after a ResNet-18 front end (Appendix); strong systems before 2022 use temporal convolution, such as MVM at 88.5% on LRW with an MS-TCN [[3]](#ref-3). Front end and bidirectional GRU are those of Feng et al. [[5]](#ref-5); the departure is four 1D convolution layers before the classifier (Sec. IV.B).

**State of the art:** at publication, CE-TSM (2021) at 88.6% / 57.8% as the paper lists it [[2]](#ref-2); Feng et al. (2020) 88.4% / 55.7% with word boundaries, 85.0% / 48.0% without [[5]](#ref-5). [Concurrent]: Training Strategies, 90.4% on LRW without word boundaries [[6]](#ref-6). Today: SyncVSR (2024) 93.2% on LRW without and 95.0% with word boundaries, trained with audio-token targets [[3]](#ref-3); SwinLip (2025) 59.41% on LRW-1000 with word boundaries and no audio data [[4]](#ref-4).

The paper shows no isolated effect of the 1D convolutions: no ablation removes them, and CE-TSM has a different front end. The only same-recipe comparison, Feng et al., gives a lead of 0.2 and 1.5 points with word boundaries, within an unreported run spread, or 3.6 and 9.2 without<!--calc-->, and the paper does not say which condition applies. The 18.1-point lead over CE-TSM on DMCLR (94.2% against 76.1%) is measured against baselines the authors ran themselves, some rebuilt because their "codes are not open-sourced" (Sec. V.B.1), with no ablation of the two changes the authors credit. Verdict: standard.

### M12 Evaluation: random division of 10,000 samples from 1,000 videos

**Usual approach:** none of the three earlier deep classifiers of self-recorded word sets keeps a test set apart from tuning data; Lu and Li divide randomly 80/20 [[7]](#ref-7), the other two state no division (Appendix).

**State of the art:** no other result exists on DMCLR (2022) or on a matching closed-set task (Appendix).

The 10,000 samples are ten times the 1,000 unique videos (Sec. III.A), and the text lists augmentation directly before dividing them "randomly" (Sec. III.C); read together, these passages make it likely that augmented copies of one recording sit on both sides, and every speaker appears in training. The authors' unseen-speaker test shows the size of the effect: 69.5% on average, standard deviation 8.21 across held-out speakers against 2.7 with shared speakers (Sec. V.C, Table 8), a per-subject mean 24.7 points below the pooled headline<!--calc-->. Verdict: standard; not ahead, because the stricter test is a side experiment and the headline uses the random division, and not behind, since none of the three earlier studies has a stricter division (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced Mandarin sentences, ten speakers | Voiced utterances | – | standard |
| M02 Training-only supervision | Prompted sentence labels | Prompted class labels | – | standard |
| M03 Training and adaptation | Supervised, from scratch | Supervised training | – | standard |
| M04 Use-time action | Voiced speech, video only | Voiced speech video | – | standard |
| M05 Sensors | Phone camera, frontal, lip crop | Frontal camera, mouth crop | – | standard |
| M06 Processing and decoding | SE-ResNet-18; Bi-GRU then 1D convolutions | Recurrent or temporal-convolution back end after a ResNet-18 front end | LRW: SyncVSR 2024, 93.2% (audio-token targets) [[3]](#ref-3); LRW-1000: SwinLip 2025, 59.41% with word boundaries, video only [[4]](#ref-4) | standard |
| M07 Lexicon and LM | 100 fixed sentences | Closed class set | – | standard |
| M08 Output | One of 100 sentence classes | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Prompted sentence script | Prompted script | – | standard |
| M12 Evaluation | Random 7:2:1 split, seen speakers | Test set not kept apart from tuning, or division not stated (3 of 3) (3) | – | standard |
| M13 Device and cost | Offline, controlled recording | Offline laboratory | – | standard |

## Where the claims outrun the evidence

- **State of the art.** The Abstract [[1]](#ref-1) claims "state-of-the-art performance" on LRW and LRW-1000 with 86.6% on LRW; Sec. V.B.2 gives 88.6% and 57.2%, level with and below CE-TSM, and the Conclusion says "competitive performance" (Sec. VI).
- **Sentence level.** "No suitable public dataset with sentence-level classes" (Sec. I) holds only for closed sets: the cited CMLR (Sec. II.C) is a transcription corpus [[8]](#ref-8).
- **Why Mandarin sentences are easier.** The 78.9% mean over methods on DMCLR against 44.6% on LRW-1000 (Sec. V.B.3) is credited to sentence length, ignoring a tenth of the classes and ten seen speakers (Sec. III.A) [[9]](#ref-9).
- **Practicality.** "Practical in real life" (Abstract) rests on 100 fixed sentences, seen speakers and clips trimmed by audio timestamps (Sec. III.B); the authors themselves report a "quite steep drop in accuracy compared with prior methods" when frames are lost (Fig. 6).

## What the field needs next

- M12: DMCLR results on a speaker-disjoint division with augmentation confined to training data, and the corpus release promised in Sec. I.
- M06: an LRW-1000 ablation removing the 1D convolutions under a stated word-boundary condition, with repeated runs.
- M07: segmentation of test clips from video alone.

## Questions for the authors

- Are the 10,000 samples augmented copies of the 1,000 videos, and was the 7:2:1 division made by video, sample or speaker?
- Is the LRW figure 86.6% (Abstract) or 88.6% (Sec. V.B.2)?
- Were word boundaries used on LRW and LRW-1000?

## Appendix: literature search

- **M06 word-lipreading-temporal-backend.** Inclusion rule: LRW / LRW-1000 word-level decoders in a shared population of 610 lip-reading, VSR and AVSR decoders (100 name LRW or LRW-1000), dated against the target's first public month 2022-05: prior before 2021-11, [concurrent] 2021-11 to 2022-11, [later] after; classified by the temporal back end the main text names. Every LRW or LRW-1000 work the target cites is in the prior set (LRW, LRW-1000, Chung et al. 2017, Stafylakis and Tzimiropoulos 2017, Wang 2019, Martinez et al. 2020, Zhang et al. 2020, Feng et al. 2020) except CE-TSM (online 2021-09), which has no source text in the collection and is unclassified; LipNet (GRID only) and pre-2016 works are outside the subset. Topic counts: keyword matches 156 unique studies (slot-filled 7,345). Prior decoders 42: recurrent back end named 40, temporal convolution 30, Transformer 12 (pattern match, main-text mentions, upper bounds; not design counts, so no count is given in the text or table). Read in full: [[5]](#ref-5) (prior), [[3]](#ref-3) and [[4]](#ref-4) (state of the art); [[6]](#ref-6) [concurrent] at the matching passage of SyncVSR Table 1. CE-TSM values [[2]](#ref-2) as the target reports them.
- **M12 self-recorded-word-lipreading-test-separation.** Inclusion rule: deep-network classifiers of closed word, phrase or digit sets from camera video recorded by the authors, first public before 2021-11 (target 2022-05; [concurrent] 2021-11 to 2022-11): 3 studies (Lu and Li 2019; two 2021 preprints by Shashidhar and colleagues); Jeon and Kim's two 2022 studies are [concurrent]. The target, classifying 100 whole sentences recorded by its authors, is included as a phrase classifier. Works the target cites use public corpora (GRID, LRW, LRW-1000, OuluVS, AVLetters, CMLR) or predate 2016 and are excluded. Topic counts: keyword matches 407 unique studies (slot-filled 6,960). Labels per study: test set kept apart 0 of 3; train/test only 1; not stated 2; no speaker-held-out test in any of the 3. Tier: confirmed. Target label: test set kept apart on paper (random 7:2:1), division after the augmentation step is described, leave-one-subject-out test 69.5%. Lip-Interact (Sun et al., UIST 2018, phone front-camera commands) has no record in the collection and is unclassified. Read in full: [[7]](#ref-7).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Haq, M. A., Ruan, S., Cai, W., Li, L. P. “Using Lip Reading Recognition to Predict Daily Mandarin Conversation.” *IEEE Access*, 2022, 10, 53481-53489. doi:[10.1109/ACCESS.2022.3175867](https://doi.org/10.1109/ACCESS.2022.3175867). Target. [wiki: ieee-9777678-dmclr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ieee-9777678-dmclr/article.md)
2. <a id="ref-2"></a>Li, H., Mamut, M., Yadikar, N., Zhu, Y., Ubul, K. “Channel Enhanced Temporal-Shift Module for Efficient Lipreading.” *Biometric Recognition (CCBR 2021), Lecture Notes in Computer Science*, 2021, 474-482. doi:[10.1007/978-3-030-86608-2_52](https://doi.org/10.1007/978-3-030-86608-2_52). Prior; LRW and LRW-1000 figures as reported by the target.
3. <a id="ref-3"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Proc. Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). State of the art for LRW; trained with audio-token targets. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md)
4. <a id="ref-4"></a>Park, Y., Park, R., Park, H. “SwinLip: An Efficient Visual Speech Encoder for Lip Reading Using Swin Transformer.” *Neurocomputing*, 2025, 639, 130289. doi:[10.1016/j.neucom.2025.130289](https://doi.org/10.1016/j.neucom.2025.130289). arXiv:[2505.04394](https://arxiv.org/abs/2505.04394). Later; LRW-1000 59.41% with word boundaries, video only. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/swinlip-an-efficient-visual-speech-encoder-for-lip-reading-using-swin-transformer) [wiki: arxiv-2505.04394](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.04394/article.md)
5. <a id="ref-5"></a>Feng, D., Yang, S., Shan, S., Chen, X. “Learn an Effective Lip Reading Model without Pains.” *arXiv preprint*, 2020. arXiv:[2011.07557](https://arxiv.org/abs/2011.07557). Prior; SE-ResNet-18 with BiGRU back end. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learn-an-effective-lip-reading-model-without-pains) [wiki: arxiv-2011.07557](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.07557/article.md)
6. <a id="ref-6"></a>Ma, P., Wang, Y., Petridis, S., Shen, J., Pantic, M. “Training Strategies for Improved Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 8472-8476. doi:[10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706). arXiv:[2209.01383](https://arxiv.org/abs/2209.01383). Concurrent; DC-TCN back end, LRW 90.4% without word boundaries. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/training-strategies-for-improved-lip-reading) [wiki: arxiv-2209.01383](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01383/article.md)
7. <a id="ref-7"></a>Lu, Y., Li, H. “Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory.” *Applied Sciences*, 2019, 9(8), 1599. doi:[10.3390/app9081599](https://doi.org/10.3390/app9081599). Prior; self-recorded digits, random 80/20 division. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/automatic-lip-reading-system-based-on-deep-convolutional-neural-network-and-attention-based-long-sho) [wiki: doi-10.3390-app9081599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-app9081599/article.md)
8. <a id="ref-8"></a>Zhao, Y., Xu, R., Song, M. “A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading.” *Proceedings of the ACM Multimedia Asia*, 2019, 1-6. doi:[10.1145/3338533.3366579](https://doi.org/10.1145/3338533.3366579). arXiv:[1908.04917](https://arxiv.org/abs/1908.04917). Prior; CMLR sentence corpus. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cascade-sequence-to-sequence-model-for-chinese-mandarin-lip-reading) [wiki: doi-10.1145-3338533.3366579](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3338533.3366579/article.md)
9. <a id="ref-9"></a>Yang, S., Zhang, Y., Feng, D., Yang, M., Wang, C., Xiao, J., et al. “LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild.” *2019 14th IEEE International Conference on Automatic Face & Gesture Recognition (FG 2019)*, 2019, 1-8. doi:[10.1109/FG.2019.8756582](https://doi.org/10.1109/FG.2019.8756582). arXiv:[1810.06990](https://arxiv.org/abs/1810.06990). Prior; LRW-1000 benchmark. [wiki: arxiv-1810.06990](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.06990/article.md)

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
- [`components/M06/word-lipreading-temporal-backend.csv`](../../components/M06/word-lipreading-temporal-backend.csv): M06 topic "word-lipreading-temporal-backend", every candidate paper with its decision (7345 slot-filled, 156 pattern match, usual design in 115, 6 read in full)
- [`components/M12/self-recorded-word-lipreading-test-separation.csv`](../../components/M12/self-recorded-word-lipreading-test-separation.csv): M12 topic "self-recorded-word-lipreading-test-separation", every candidate paper with its decision (6960 slot-filled, 407 pattern match, usual design in 7, 4 read in full)


## More reviews in Lip & face video

- [A Single Self-Supervised Model for Many Speech Modalities Enables Zero-Shot Modality Transfer](../a-single-self-supervised-model-for-many-speech-modalities-enables-zero-shot-modality-transfer/) (2022). One model at 1.2/1.4/27.2% LRS3 WER in 2022: level on audio-visual and audio, 0.3 behind the best video result; first to read video from audio-only labels.
- [DAVIS: Driver's Audio-Visual Speech Recognition](../davis-driver-s-audio-visual-speech-recognition/) (2022). Reports no accuracy, so it has no standing; the group's own later system reaches 98.65% on the same 62 car commands, and DAVIS's context-weighted fusion of lips and audio is never tested.
- [Decoding lip language using triboelectric sensors with deep learning](../decoding-lip-language-using-triboelectric-sensors-with-deep-learning/) (2022). Triboelectric mouth sensors and a prototype head are standard; a shuffled split with one described participant and no spread reported is behind.
- [Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading](../distinguishing-homophenes-using-multi-head-visual-audio-memory-for-lip-reading/) (2022). Audio memory and multi-head, multi-depth addressing are standard: the memory is the same group's ICCV design, head and depth gains are single LRW runs, and the LRW SOTA margin is 0.1.
- [End-to-End Sentence-Level Multi-View Lipreading Architecture with Spatial Attention Module Integrated Multiple CNNs and Cascaded Local Self-Attention-CTC](../end-to-end-sentence-level-multi-view-lipreading-architecture-with-spatial-attention-module-integrate/) (2022). Claims the best OuluVS2 ten-phrase result, but its 97.55% is a character-level score set against earlier phrase accuracies (best 93.6% frontal); every new block had a lip-reading precedent.
- [FastLTS: Non-Autoregressive End-to-End Unconstrained Lip-to-Speech Synthesis](../fastlts-non-autoregressive-end-to-end-unconstrained-lip-to-speech-synthesis/) (2022). Parallel decoder, learned-feature GAN generator and transformer front end are standard; 9.14x mel speedup is real, but evaluation drops the STOI/ESTOI its Lip2Wav baseline reported.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
