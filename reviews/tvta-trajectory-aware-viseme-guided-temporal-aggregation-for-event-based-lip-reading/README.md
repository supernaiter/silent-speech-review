# TVTA: Trajectory-Aware Viseme-Guided Temporal Aggregation for Event-Based Lip Reading

Jingrong Zheng, Hongwei Ren, Xiangqian Wu. arXiv preprint, 2026. [arXiv:2607.08236](https://arxiv.org/abs/2607.08236)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Word classification on DVS-Lip | Supervised corpus training |  | ● Standard (Augmentation follows SGRU (Sec. 4.2).) |
| M02 Teacher signal | Word labels plus viseme CTC targets | Word labels; EventLip adds viseme soft labels |  | ● Standard (Viseme table from EventLip.) |
| M03 Train / calibrate | EMA teacher, KL consistency | One network with augmentation |  | ● Standard (Teacher adds 0.82 points; robustness not tested.) |
| M04 Use-time act | Spoken isolated words | Overt speech |  | ● Standard (DVS-Lip volunteers articulate each word.) |
| M05 Sensing | DAVIS-346 events, polarity voxels | DVS-Lip camera events |  | ● Standard (Same dataset as all compared systems.) |
| M06 Decoding | Per-location Mamba before pooling; viseme-guided pooling | Spatial pooling before the sequence model (5 of 7 with text; 6 cited unclassified) |  | ● Standard (4 of 6 earlier decoders already process time locally before pooling.) |
| M07 Runtime aids | None | No language model |  | – Not applicable (Closed 100-word classifier.) |
| M08 Output | One of 100 words | Word class |  | ● Standard (Viseme string is an auxiliary output.) |
| M09 Confirmation | None | Mostly absent |  | – Not applicable (Offline benchmark study.) |
| M10 Correction | None | Mostly absent |  | – Not applicable (Offline benchmark study.) |
| M11 Eval reference | DVS-Lip word labels; visemes from a fixed table | Corpus labels |  | ● Standard (Word selection set by DVS-Lip.) |
| M12 Evaluation | Acc1/Acc2/overall, official split, one run | Word accuracy, official split, one run (4 of 4 with text; 6 cited unclassified) |  | ● Standard (2.36 points below EventLip; 0.43 above HFR-Lip.) |
| M13 Hardware & limits | One RTX 3090 GPU; no deployment hardware | Offline lab system |  | ● Standard (Offline GPU study, like the compared systems.) |

</details>

## Verdict

At publication the paper's 77.49% DVS-Lip word accuracy [[1]](#ref-1) was 2.36 points below the best prior result, 79.85% for EventLip [[2]](#ref-2), which the paper cites but leaves out of Table 1; it is 0.43 points above the best entry in its own table, HFR-Lip at 77.06% [[3]](#ref-3), and EventLip's 79.85% remains the best DVS-Lip accuracy today<!--calc-->. Its three changes, per-location temporal modelling with viseme-guided pooling (M06), viseme training targets (M02) and an averaged-weight teacher (M03), are standard. The claim of surpassing the state of the art (Sec. 5) is false against a system the authors cite. Even within Table 1 the lead over HFR-Lip is smaller than the 0.67-point gap between the paper's own student and teacher, and every loss weight and module choice is reported on the test split with no validation data named (Sec. 4.1; Tables 3–7)<!--calc-->. Calling temporal modelling before pooling underexplored (Sec. 2.2) overstates the gap: short-range versions are standard [[4]](#ref-4), [[5]](#ref-5), and only the full-length per-location model is new.

## Against the field, component by component

### M06 Processing: temporal modelling before spatial pooling

**Usual approach:** 5 of the 7 earlier event-camera lip-reading decoders with available text pool each frame spatially, then run a Bi-GRU or temporal convolution and average over time [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8); 6 further cited decoders are unclassified (Appendix). The paper runs a bidirectional Mamba over time at each location before weighted pooling.

**State of the art:** EventLip [[2]](#ref-2), 79.85% DVS-Lip accuracy (2025, as reported in its abstract); this paper 77.49%, 2.36 points below<!--calc-->.

Short-range temporal processing before pooling is already present in 4 of the 6 classified earlier decoders, through 3D temporal kernels [[4]](#ref-4), [[8]](#ref-8), [[5]](#ref-5) or leaky spiking neurons with state at every location [[5]](#ref-5), [[7]](#ref-7). None of the 6 runs a full-length sequence model per location (Appendix), which is the real departure. Its gain is small: 0.63 points alone and 0.76 points on top of DropPath and the teacher (Table 2)<!--calc-->. The viseme-guided pooling carries more, 1.62 points alone and 0.95 points as the last step<!--calc-->. Each is one test-split run. Verdict: standard.

### M02 Training-only supervision: viseme sequence targets

**Usual approach:** earlier event lip readers train on word labels only, classifying the time-averaged recurrent output [[5]](#ref-5); EventLip [[2]](#ref-2) smooths word labels by a viseme-level edit distance. The paper adds CTC on viseme strings from a dictionary and EventLip's table (Sec. 3.3).

**State of the art:** EventLip [[2]](#ref-2), 79.85% with viseme-aware soft labels (2025).

Learned viseme structure is shown on one decoded word in 12 segments (Fig. 6), with no viseme error. Verdict: standard.

### M03 Training: averaged-weight teacher

**Usual approach:** one network trained with event augmentation, here taken from SGRU (Sec. 4.2); the teacher follows Mean Teacher and DINO (Sec. 3.4).

**State of the art:** – (as of 2026)

The teacher adds 0.82 points, and the KL weight alone moves the student by 0.65 to 1.11 points (Table 4)<!--calc-->. Robustness to perturbation (Sec. 5) is not tested: the test input is a clean centre crop (Sec. 4.2). Verdict: standard.

### M12 Evaluation: the DVS-Lip claim

**Usual approach:** the 4 earlier DVS-Lip studies with available text report word accuracy on the official split with one run each [[4]](#ref-4), [[7]](#ref-7), [[6]](#ref-6), [[5]](#ref-5); 6 further cited DVS-Lip studies are unclassified (Appendix). The paper matches.

**State of the art:** EventLip [[2]](#ref-2), 79.85% (2025); OT-CFM [[9]](#ref-9) [concurrent] reports 22.3% WER instead (2026).

This undoes "surpassing previous state-of-the-art methods" (Sec. 5) first through the 2.36-point deficit to EventLip<!--calc-->. Against the table it does show, the 0.43-point lead over HFR-Lip falls to 0.21 points with the GRU segment model (77.27%) and vanishes with a CTC ratio of 0.5 (76.34%), all on the 4,975 test samples (Tables 3, 6)<!--calc-->. Verdict: standard; the protocol matches the field, the claim outruns it.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Word classification on DVS-Lip | Supervised corpus training | – | standard |
| M02 Training-only supervision | Word labels plus viseme CTC targets | Word labels; EventLip adds viseme soft labels | 79.85%, viseme soft labels [[2]](#ref-2) | standard |
| M03 Training and adaptation | EMA teacher, KL consistency | One network with augmentation | – | standard |
| M04 Use-time action | Spoken isolated words | Overt speech | – | standard |
| M05 Sensors | DAVIS-346 events, polarity voxels | DVS-Lip camera events | – | standard |
| M06 Processing and decoding | Per-location Mamba before pooling; viseme-guided pooling | Spatial pooling before the sequence model (5 of 7 with text; 6 cited unclassified) | 79.85% DVS-Lip accuracy [[2]](#ref-2) | standard |
| M07 Lexicon and LM | None | No language model | – | not applicable |
| M08 Output | One of 100 words | Word class | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | DVS-Lip word labels; visemes from a fixed table | Corpus labels | – | standard |
| M12 Evaluation | Acc1/Acc2/overall, official split, one run | Word accuracy, official split, one run (4 of 4 with text; 6 cited unclassified) | 79.85% DVS-Lip accuracy [[2]](#ref-2) | standard |
| M13 Device and cost | One RTX 3090 GPU; no deployment hardware | Offline lab system | – | standard |

## Where the claims outrun the evidence

- Sec. 4.3 calls the 67.23% Acc1 "close to the best previously reported result", a result absent from Table 1; EventLip [[2]](#ref-2), cited in Sec. 1, reports 79.85% overall and has no row, nor does the triplane network [[10]](#ref-10), so Table 1 and the Sec. 5 claim leave out the strongest prior system.
- "Meaningful viseme-aware structure" (Sec. 4.3) rests on one word (Fig. 6).
- Robustness "under strong event perturbations" (Sec. 5) is argued from training curves (Fig. 5), not a perturbed test set.

## What the field needs next

- M12: seeded repeats and a validation split from the training speakers, with EventLip re-run under the same protocol.
- M06: swap the per-location Mamba for a temporal convolution of equal receptive field to separate full-length modelling from locality.
- M02: compare CTC viseme targets with EventLip's viseme soft labels on one backbone, and report viseme error.

## Questions for the authors

- Why is EventLip's 79.85% DVS-Lip result omitted from Table 1, and which result is the "best previously reported" Acc1?
- Which data selected the loss weights, segment ratio and segment model?
- What is the seed-to-seed spread of the full model?
- Are the HFR-Lip and STCNet values copied from their papers or re-run?

## Appendix: literature search

**M06 event-lip-temporal-aggregation.** Inclusion rule: decoders that recognise speech from lip event streams recorded by an event camera, visual-only or audio-visual; the design compared is where temporal modelling sits relative to spatial pooling; event-camera face studies without speech recognition, speech enhancement, frame-video lip readers that only cite event work, and reviews are excluded; versions count once. Candidates: 11 unique studies by keyword matches in the main-text records, 14 further records by keyword matches in the paper texts (all decided), and 1 known item added (LIPSFUS); slot-filled base 7,345. Included: 7 earlier decoders with source text [[4]](#ref-4), [[8]](#ref-8), [[11]](#ref-11), [[7]](#ref-7), [[6]](#ref-6), [[5]](#ref-5), [[12]](#ref-12), 1 [concurrent] [[9]](#ref-9) and the target; 6 earlier decoders cited by the target are unclassified for lack of text (MSTP++, SSE-Net, E-Mamba, STCNet, EventLip, HFR-Lip) and the triplane network [[10]](#ref-10) is [concurrent] (Feb 2026). Usual design (confirmed, per-study labels): spatial pooling before the sequence-level temporal model, 5 of 7; no sequence model 1; not classified 1 (the audio-visual spiking network). Local temporal processing before pooling: 4 of the 6 classified; full-length sequence model at each location: 0 of 6. Read in full: the 6 classified decoders. Known-item recall 0.83 (5 of 6; LIPSFUS missed).

**M12 dvs-lip-benchmark.** Inclusion rule: studies reporting a recognition result on DVS-Lip (100 isolated words, 40 speakers, speaker-disjoint 30/10 split); other event datasets excluded unless DVS-Lip is also reported; versions count once. Keyword matches: 6 unique studies (pattern match tier); slot-filled base 6,960. Included: 4 earlier studies with source text, all word accuracy on the official split with no seeds or intervals (confirmed); 1 [concurrent] reporting WER; the audio-visual spiking network excluded (audio-augmented set). 6 further earlier DVS-Lip studies cited by the target are unclassified; values for HFR-Lip, STCNet, MSTP++, SSE-Net and E-Mamba are as listed in Table 1 of the target, and EventLip's 79.85% is from its abstract [[2]](#ref-2). Known-item recall 1.0 (4 of 4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zheng, J., Ren, H., Wu, X. “TVTA: Trajectory-Aware Viseme-Guided Temporal Aggregation for Event-Based Lip Reading.” *arXiv preprint*, 2026. arXiv:[2607.08236](https://arxiv.org/abs/2607.08236). [wiki: arxiv-2607-08236-tvta](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607-08236-tvta/article.md) [wiki: arxiv-2607.08236](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.08236/article.md) [wiki: arxiv-2607.08236-tvta](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.08236-tvta/article.md)
2. <a id="ref-2"></a>Zhang, X., Sun, J., Zhang, C., Yue, X., Xiao, T., Cai, S., et al. “EventLip: Enhancing Event-Based Lip Reading via Frequency-Aware Spatiotemporal Hypergraph Modeling.” *Proc. 33rd ACM International Conference on Multimedia*, 2025. doi:[10.1145/3746027.3755404](https://doi.org/10.1145/3746027.3755404).
3. <a id="ref-3"></a>Zhang, Y., Liu, X., Zhou, J., Liu, Y., Tan, H. “Semantics-Aware High-Frequency Enhancement for Event-Based Lip-Reading.” *Information Sciences*, 2026, 742, 123026. doi:[10.1016/j.ins.2025.123026](https://doi.org/10.1016/j.ins.2025.123026). online 2025-12; issue June 2026
4. <a id="ref-4"></a>Tan, G., Wang, Y., Han, H., Cao, Y., Wu, F., Zha, Z. “Multi-grained Spatio-Temporal Features Perceived Network for Event-based Lip-Reading.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2022, 20062–20071. doi:[10.1109/CVPR52688.2022.01946](https://doi.org/10.1109/CVPR52688.2022.01946). [wiki: cvf-tan22-dvs-lip-mstp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-tan22-dvs-lip-mstp/article.md) [wiki: cvf22-tan_eventlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf22-tan_eventlip/article.md)
5. <a id="ref-5"></a>Dampfhoffer, M., Mesquida, T. “Neuromorphic Lip-Reading with Signed Spiking Gated Recurrent Units.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops (CVPRW)*, 2024, 2141–2151. doi:[10.1109/CVPRW63382.2024.00219](https://doi.org/10.1109/CVPRW63382.2024.00219). [wiki: cea-4613773-sgrulip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cea-4613773-sgrulip/article.md)
6. <a id="ref-6"></a>Zhang, W., Wang, J., Luo, Y., Yu, L., Yu, W., He, Z., et al. “MTGA: Multi-View Temporal Granularity Aligned Aggregation for Event-Based Lip-Reading.” *Proc. AAAI Conference on Artificial Intelligence*, 2025, 39(10), 10176–10184. doi:[10.1609/aaai.v39i10.33104](https://doi.org/10.1609/aaai.v39i10.33104). arXiv:[2404.11979](https://arxiv.org/abs/2404.11979). [wiki: arxiv-2404.11979](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2404.11979/article.md)
7. <a id="ref-7"></a>Bulzomi, H., Schweiker, M., Gruel, A., Martinet, J. “End-to-end Neuromorphic Lip Reading.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops (CVPRW)*, 2023. doi:[10.1109/CVPRW59228.2023.00431](https://doi.org/10.1109/CVPRW59228.2023.00431). [wiki: hal-4183135-neurolip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/hal-4183135-neurolip/article.md)
8. <a id="ref-8"></a>Kanamaru, T., Arakane, T., Saitoh, T. “Isolated single sound lip-reading using a frame-based camera and event-based camera.” *Frontiers in Artificial Intelligence*, 2023, 5, 1070964. doi:[10.3389/frai.2022.1070964](https://doi.org/10.3389/frai.2022.1070964). [wiki: doi-10.3389-frai.2022.1070964](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-frai.2022.1070964/article.md) [wiki: pmc-9874941-eventcam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9874941-eventcam/article.md)
9. <a id="ref-9"></a>Chen, L., Fang, J., Liu, H., Xu, C., Chen, J., Li, X., et al. “A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR.” *Computer Vision – ECCV 2026, Lecture Notes in Computer Science*, 2026, 133–151. doi:[10.1007/978-3-032-37281-9_8](https://doi.org/10.1007/978-3-032-37281-9_8). arXiv:[2606.31225](https://arxiv.org/abs/2606.31225). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr) [wiki: arxiv-2606-31225-otcfm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606-31225-otcfm/article.md) [wiki: arxiv-2606.31225](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.31225/article.md)
10. <a id="ref-10"></a>Ju, H., Zheng, Z., Zheng, X., Chen, W., Wang, L., Wang, D., et al. “Event-based Lip Reading with Triplane Fusion Network.” *ACM Transactions on Multimedia Computing, Communications and Applications*, 2026. doi:[10.1145/3787856](https://doi.org/10.1145/3787856). [concurrent]
11. <a id="ref-11"></a>Rios-Navarro, A., Piñero-Fuentes, E., Canas-Moreno, S., Javed, A., Harkin, J., Linares-Barranco, A. “LIPSFUS: A neuromorphic dataset for audio-visual sensory fusion of lip reading.” *arXiv preprint*, 2023. arXiv:[2304.01080](https://arxiv.org/abs/2304.01080). [wiki: arxiv-2304.01080](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2304.01080/article.md)
12. <a id="ref-12"></a>Liu, Q., Wang, J., Wang, Y., Yang, X., Pan, G., Li, H. “Human-Inspired Computing for Robust and Efficient Audio-Visual Speech Recognition.” *arXiv preprint*, 2024. arXiv:[2408.16564](https://arxiv.org/abs/2408.16564). [wiki: arxiv-2408.16564](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2408.16564/article.md)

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
- [`components/M06/event-lip-temporal-aggregation.csv`](../../components/M06/event-lip-temporal-aggregation.csv): M06 topic "event-lip-temporal-aggregation", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/dvs-lip-benchmark.csv`](../../components/M12/dvs-lip-benchmark.csv): M12 topic "dvs-lip-benchmark", every candidate paper with its decision (6960 slot-filled, 6 pattern match, usual design in 6, 4 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
