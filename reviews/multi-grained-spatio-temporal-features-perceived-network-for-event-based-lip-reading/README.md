# Multi-grained Spatio-Temporal Features Perceived Network for Event-based Lip-Reading

Ganchao Tan, Yang Wang, Han Han, Yang Cao, Feng Wu, Zheng-Jun Zha. CVPR, 2022. [doi:10.1109/CVPR52688.2022.01946](https://doi.org/10.1109/CVPR52688.2022.01946)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Word classification on DVS-Lip | Supervised corpus training |  | ● Standard (Crop and flip augmentation, 80 epochs.) |
| M02 Teacher signal | Word labels only | Word labels |  | ● Standard (No auxiliary targets.) |
| M03 Train / calibrate | One network per setting | One network with augmentation |  | ● Standard (No pre-training or adaptation.) |
| M04 Use-time act | Spoken isolated words | Overt speech |  | ● Standard (Volunteers read shuffled word lists aloud.) |
| M05 Sensing | DAVIS346 event camera on 40 live speakers; new DVS-Lip corpus | Frame cameras; no earlier event lip reader in the collection (0 of 8 are earlier) |  | ▲ Ahead (First event lip reading from live speakers; closest prior replayed GRID video on a monitor [@li2019dvslip].) |
| M06 Decoding | Two branches at 30 and 210 bins with attention fusion, BiGRU back-end | One event-frame rate per network (1 of 1 earlier event lip reader, Li et al.) |  | ● Standard (Gain over the best single branch 1.21-1.45 points; no validation split.) |
| M07 Runtime aids | None | No language model |  | – Not applicable (Closed 100-word classifier.) |
| M08 Output | One of 100 words | Word class |  | ● Standard (25 confusable pairs plus 50 common words.) |
| M09 Confirmation | None | Mostly absent |  | – Not applicable (Offline study.) |
| M10 Correction | None | Mostly absent |  | – Not applicable (Offline study.) |
| M11 Eval reference | Word boundaries from forced alignment of the simultaneous audio | Corpus labels |  | ● Standard (Mispronounced sequences re-read.) |
| M12 Evaluation | Acc1, Acc2 and overall accuracy, speaker-disjoint 30/10 split, one run | Word accuracy on a held-out split |  | ● Standard (No validation split; test accuracy reported per bin.) |
| M13 Hardware & limits | Offline; events turned into dense voxel frames | Offline lab system |  | ● Standard (No power or latency figure despite the low-power motivation.) |

</details>

## Verdict

At publication the paper's 72.10% word accuracy on its new DVS-Lip test split [[1]](#ref-1) had no earlier result on the same data; it led the strongest re-trained event baseline, ACTION-Net at 68.84%, by 3.26 points and the best video lip reader on the same camera's 25 fps intensity frames, 65.51%, by 6.59 points, and the highest DVS-Lip accuracy reported today, 79.85% in the EventLip abstract [[2]](#ref-2), is 7.75 points higher<!--calc-->. The sensor (M05) carries the paper and is ahead as a first demonstration: the one earlier event-camera lip reader [[3]](#ref-3) filmed GRID videos replayed on a monitor, so its events held no motion finer than 25 fps, while DVS-Lip films 40 live speakers. The paper's claim to be the first event-based lip-reading work (Sec. 1) is wrong against that uncited 2019 study; the first live-speaker corpus is the defensible claim. The two-rate network (M06) is standard: it transfers SlowFast's design [[4]](#ref-4), and its gain over the best single branch is 1.45 points, not the 2.53 of Table 3, and 1.21 points at a matched 90-bin setting (Fig. 5), with no validation split described (Sec. 4.1)<!--calc-->. Events beat video only against the same sensor's 25 fps intensity frames.

## Against the field, component by component

### M05 Sensors: an event camera on live speakers

**Usual approach:** frame cameras, as in every earlier word-level corpus the paper surveys (Sec. 2, Table 1). Of the 8 event-camera lip-reading decoders in the collection, 0 predate the paper (Appendix). The one earlier event lip reader, Li et al. [[3]](#ref-3), placed a DAVIS 240C 20 cm from a monitor replaying GRID video at 25 fps.

**State of the art:** EventLip [[2]](#ref-2), 79.85% overall DVS-Lip accuracy as reported in its abstract (2025), against 77.49% for TVTA [[5]](#ref-5) (2026); 7.75 points above this paper<!--calc-->.

Li et al. reach 38.26% with DVS input alone and 61.64% after joint training with audio spikes, on 51 GRID words by a bag-of-words sentence score (Sec. III.B), which does not compare with DVS-Lip's isolated words. The design gap is what counts: replayed video caps lip motion at the source's 25 fps, and their 40 ms bins match it (Sec. II.C). Microsecond timing of real lip motion (Sec. 1) needs live recordings; DVS-Lip supplies 19,871 samples from 40 speakers with a speaker-disjoint 30/10 split (Sec. 4.1). Verdict: ahead as a first demonstration (closest prior: Li et al.), resting on one dataset and one run per model.

### M06 Processing: two event-frame rates fused by attention

**Usual approach:** one event representation per network, as in the 1 earlier event lip reader, Li et al. (40 ms bins) [[3]](#ref-3), and each event baseline in Table 2. The low-rate branch with a BiGRU (Sec. 3.2.3) follows frame lip readers [[6]](#ref-6), [[7]](#ref-7); the departure is a SlowFast-style second branch at 210 bins with a quarter of the channels and attention fusion (Sec. 3.2.2).

**State of the art:** EventLip [[2]](#ref-2), 79.85% (2025, abstract).

The low-rate branch alone (69.57%) beats every re-trained baseline, so 0.73 of the 3.26-point lead over ACTION-Net needs no second rate (Tables 2, 3)<!--calc-->. Table 3 runs the high-rate branch alone at 210 bins (69.49%), near its worst setting; at 90 bins it reaches 70.65% (Fig. 5), which cuts the two-rate gain over the best single branch to 1.45 points, or 1.21 against MSTP's own 71.86% at 90 bins<!--calc-->. The message-flow module adds 0.99 points over plain lateral connections (71.11% to 72.10%, Table 3), under two binomial standard errors of one accuracy on 4,975 test samples (about 0.64 points)<!--calc-->. Full MSTP is flat at 71.82–71.90% from 90 to 180 bins; no validation split is described (Sec. 4.1) and Fig. 5 reports test accuracy per bin, so the 210-bin headline, 0.20 points above that plateau, was in effect selected on the test speakers<!--calc-->. Verdict: standard: the design case rests on one earlier event lip reader (Appendix) and SlowFast, and a result case lacks any prior DVS-Lip value or run spread.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Word classification on DVS-Lip | Supervised corpus training | – | standard |
| M02 Training-only supervision | Word labels only | Word labels | – | standard |
| M03 Training and adaptation | One network per setting | One network with augmentation | – | standard |
| M04 Use-time action | Spoken isolated words | Overt speech | – | standard |
| M05 Sensors | DAVIS346 event camera on 40 live speakers; new DVS-Lip corpus | Frame cameras; no earlier event lip reader in the collection (0 of 8 are earlier) | 79.85% DVS-Lip accuracy [[2]](#ref-2) | ahead |
| M06 Processing and decoding | Two branches at 30 and 210 bins with attention fusion, BiGRU back-end | One event-frame rate per network (1 of 1 earlier event lip reader, Li et al.) | 79.85% DVS-Lip accuracy [[2]](#ref-2) | standard |
| M07 Lexicon and LM | None | No language model | – | not applicable |
| M08 Output | One of 100 words | Word class | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | Word boundaries from forced alignment of the simultaneous audio | Corpus labels | – | standard |
| M12 Evaluation | Acc1, Acc2 and overall accuracy, speaker-disjoint 30/10 split, one run | Word accuracy on a held-out split | – | standard |
| M13 Device and cost | Offline; events turned into dense voxel frames | Offline lab system | – | standard |

## Where the claims outrun the evidence

- The first-work claim (Sec. 1) is contradicted by Li et al. [[3]](#ref-3), uncited, who trained a DVS lip reader on an event re-recording of GRID in 2019; the dataset claim (Sec. 4.1) holds as the first live-speaker event corpus.
- Events versus video (Sec. 4.3.1): the video baselines use the DAVIS346 intensity output at 25 fps (Sec. 4.1). The closest matched pair, the low-rate branch (69.57%) against Feng et al.'s ResNet-18 recurrent model (63.40%), gives events 6.17 points over that sensor's frames<!--calc-->. No experiment isolates the stated cause, less redundancy (Sec. 4.3.1).
- The message-flow module is said to help confusable words most (Sec. 4.3.2): 1.48 points on that half and 0.48 on the rest, one run each (Table 3)<!--calc-->.
- Low power motivates the sensor (Sec. 1), yet the decoder turns events into dense voxel frames for a ResNet-18 and reports no power, latency or sparsity figure (Secs. 3–4).

## What the field needs next

- M05: film the same speakers with an event camera and a frame camera at 100 fps or more.
- M06: choose bins on a validation split of training speakers, report seed spread, and compare against the best single-rate model.

## Questions for the authors

- Why does Table 3 use the high-rate branch at 210 bins rather than at 90, where Fig. 5 gives 70.65%?
- Which data selected the 210-bin setting, the learning-rate schedule and the 80 epochs?
- What is the seed-to-seed spread of MSTP?
- Were the video baselines trained with MSTP's augmentation and schedule?

## Appendix: literature search

**M05 event-camera-lip-reading.** Inclusion rule: lip reading or visual or audio-visual speech recognition whose visual input is an event stream from an event camera or converted from video; event cameras on faces without speech recognition are excluded; versions count once. For this review each study is labelled by first-public date against 2022-06 and by event source. Keyword matches: 11 unique studies in the main-text records; slot-filled base 7,329. Decisions on all 15 records: the target (2 versions); 6 [later] decoders included (MTGA, the audio-visual spiking network, SGRU, Bulzomi et al., OT-CFM, TVTA, versions merged); 4 excluded (speech enhancement, facial analysis, action units, speaker identity). Kanamaru et al. and LIPSFUS, found through the paper-text keyword records of the M06 topic, are added as [later], giving 8 [later] decoders. Earlier: 0; [concurrent] in the collection: 0. Outside the collection: Li et al. [[3]](#ref-3) (2019-05), read in full, events re-recorded from a monitor; Yu et al., ICONIP 2022 (doi:10.1007/978-981-99-1645-0_46), DVS audio-visual recognition, [concurrent] (presented 2022-11). Read in full: Li et al., MTGA [[8]](#ref-8), SGRU [[9]](#ref-9), TVTA [[5]](#ref-5); EventLip [[2]](#ref-2) at its abstract. Known-item recall of this search 0.75 (6 of 8 seeds; Kanamaru et al. and LIPSFUS enter through the paper-text keyword records); 1.0 (4 of 4) for the four DVS-Lip seeds of the topic table.

**M06 event-lip-temporal-aggregation.** Inclusion rule: decoders that recognise speech from lip event streams recorded by an event camera, visual-only or audio-visual; frame-video lip readers that only cite event work, speech enhancement and reviews are excluded; versions count once. The design compared here is the number of event-frame rates fed to the network. Candidates: 11 unique studies by keyword matches in the main-text records and 14 further records by keyword matches in the paper texts; slot-filled base 7,345. All 30 records decided: 8 [later] decoders (the 6 above plus Kanamaru et al. and LIPSFUS), the target, and the rest excluded as in the inclusion rule. Earlier decoders in the collection: 0 of 8; outside it, Li et al. use one rate (40 ms bins). The 14 paper-text keyword records hold no earlier event-camera lip reader. Known-item recall of this search 0.88 (7 of 8 seeds; LIPSFUS missed); 0.83 (5 of 6) for the six seeds of the topic table.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Tan, G., Wang, Y., Han, H., Cao, Y., Wu, F., Zha, Z. “Multi-grained Spatio-Temporal Features Perceived Network for Event-based Lip-Reading.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2022, 20062–20071. doi:[10.1109/CVPR52688.2022.01946](https://doi.org/10.1109/CVPR52688.2022.01946). [wiki: cvf-tan22-dvs-lip-mstp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-tan22-dvs-lip-mstp/article.md) [wiki: cvf22-tan_eventlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf22-tan_eventlip/article.md)
2. <a id="ref-2"></a>Zhang, X., Sun, J., Zhang, C., Yue, X., Xiao, T., Cai, S., et al. “EventLip: Enhancing Event-Based Lip Reading via Frequency-Aware Spatiotemporal Hypergraph Modeling.” *Proc. 33rd ACM International Conference on Multimedia*, 2025, 8263–8272. doi:[10.1145/3746027.3755404](https://doi.org/10.1145/3746027.3755404). [later]
3. <a id="ref-3"></a>Li, X., Neil, D., Delbruck, T., Liu, S. “Lip Reading Deep Network Exploiting Multi-Modal Spiking Visual and Auditory Sensors.” *Proc. IEEE International Symposium on Circuits and Systems (ISCAS)*, 2019. doi:[10.1109/ISCAS.2019.8702565](https://doi.org/10.1109/ISCAS.2019.8702565).
4. <a id="ref-4"></a>Feichtenhofer, C., Fan, H., Malik, J., He, K. “SlowFast Networks for Video Recognition.” *Proc. IEEE/CVF International Conference on Computer Vision (ICCV)*, 2019, 6201–6210. doi:[10.1109/ICCV.2019.00630](https://doi.org/10.1109/ICCV.2019.00630). arXiv:[1812.03982](https://arxiv.org/abs/1812.03982).
5. <a id="ref-5"></a>Zheng, J., Ren, H., Wu, X. “TVTA: Trajectory-Aware Viseme-Guided Temporal Aggregation for Event-Based Lip Reading.” *arXiv preprint*, 2026. arXiv:[2607.08236](https://arxiv.org/abs/2607.08236). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/tvta-trajectory-aware-viseme-guided-temporal-aggregation-for-event-based-lip-reading) [wiki: arxiv-2607-08236-tvta](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607-08236-tvta/article.md) [wiki: arxiv-2607.08236](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.08236/article.md) [wiki: arxiv-2607.08236-tvta](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.08236-tvta/article.md)
6. <a id="ref-6"></a>Feng, D., Yang, S., Shan, S., Chen, X. “Learn an Effective Lip Reading Model without Pains.” *arXiv preprint*, 2020. arXiv:[2011.07557](https://arxiv.org/abs/2011.07557). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learn-an-effective-lip-reading-model-without-pains) [wiki: arxiv-2011.07557](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.07557/article.md)
7. <a id="ref-7"></a>Martinez, B., Ma, P., Petridis, S., Pantic, M. “Lipreading Using Temporal Convolutional Networks.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 6319–6323. doi:[10.1109/ICASSP40776.2020.9053841](https://doi.org/10.1109/ICASSP40776.2020.9053841). arXiv:[2001.08702](https://arxiv.org/abs/2001.08702). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-temporal-convolutional-networks) [wiki: arxiv-2001.08702](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.08702/article.md)
8. <a id="ref-8"></a>Zhang, W., Wang, J., Luo, Y., Yu, L., Yu, W., He, Z., et al. “MTGA: Multi-View Temporal Granularity Aligned Aggregation for Event-Based Lip-Reading.” *Proc. AAAI Conference on Artificial Intelligence*, 2025, 39(10), 10176–10184. doi:[10.1609/aaai.v39i10.33104](https://doi.org/10.1609/aaai.v39i10.33104). arXiv:[2404.11979](https://arxiv.org/abs/2404.11979). [later] [wiki: arxiv-2404.11979](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2404.11979/article.md)
9. <a id="ref-9"></a>Dampfhoffer, M., Mesquida, T. “Neuromorphic Lip-Reading with Signed Spiking Gated Recurrent Units.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops (CVPRW)*, 2024, 2141–2151. doi:[10.1109/CVPRW63382.2024.00219](https://doi.org/10.1109/CVPRW63382.2024.00219). [later] [wiki: cea-4613773-sgrulip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cea-4613773-sgrulip/article.md)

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
- [`components/M05/event-camera-lip-reading.csv`](../../components/M05/event-camera-lip-reading.csv): M05 topic "event-camera-lip-reading", every candidate paper with its decision (7329 slot-filled, 11 pattern match, usual design in 7, 4 read in full)
- [`components/M06/event-lip-temporal-aggregation.csv`](../../components/M06/event-lip-temporal-aggregation.csv): M06 topic "event-lip-temporal-aggregation", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [Decoding lip language using triboelectric sensors with deep learning](../decoding-lip-language-using-triboelectric-sensors-with-deep-learning/) (2022). Triboelectric mouth sensors and a prototype head are standard; a shuffled split with one described participant and no spread reported is behind.
- [Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading](../distinguishing-homophenes-using-multi-head-visual-audio-memory-for-lip-reading/) (2022). Audio memory and multi-head, multi-depth addressing are standard: the memory is the same group's ICCV design, head and depth gains are single LRW runs, and the LRW SOTA margin is 0.1.
- [FastLTS: Non-Autoregressive End-to-End Unconstrained Lip-to-Speech Synthesis](../fastlts-non-autoregressive-end-to-end-unconstrained-lip-to-speech-synthesis/) (2022). Parallel decoder, learned-feature GAN generator and transformer front end are standard; 9.14x mel speedup is real, but evaluation drops the STOI/ESTOI its Lip2Wav baseline reported.
- [Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction](../learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction/) (2022). Set the LRS3 lip-reading record in 2022 (26.9% WER; 32.5% with 30 h of labels against 33.6% from 31,000 h) through audio-visual masked pre-training; later methods reach 21.5% at the same budget.
- [Learning Contextually Fused Audio-visual Representations for Audio-visual Speech Recognition](../learning-contextually-fused-audio-visual-representations-for-audio-visual-speech-recognition/) (2022). Best LRW lip-reading accuracy when posted in 2022 (88.9% vs 88.4%) via masked audio-visual pre-training; now 93.2%. Concurrent AV-HuBERT is far stronger, and noise robustness is never tested.
- [Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition](../leveraging-unimodal-self-supervised-learning-for-multimodal-audio-visual-speech-recognition/) (2022). Unimodal self-supervised front ends were new to AVSR but stay standard: one test set, no spread. The AVSR gain is the audio pipeline's; the visual side lacks an ImageNet control.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
