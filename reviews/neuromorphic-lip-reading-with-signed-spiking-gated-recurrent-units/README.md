# Neuromorphic Lip-Reading with Signed Spiking Gated Recurrent Units

Manon Dampfhoffer, Thomas Mesquida. IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops (CVPRW), 2024, pp. 2141-2151. [doi:10.1109/CVPRW63382.2024.00219](https://doi.org/10.1109/CVPRW63382.2024.00219)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Spoken words, 40 speakers, event camera | Spoken-word video corpora |  | ● Standard (Corpus from MSTP 2022.) |
| M02 Teacher signal | Word labels only | Word labels |  | ● Standard (–) |
| M03 Train / calibrate | Spatial masks, zoom, 6 time masks; spike-loss fine-tuning | No time masking | 4 of 4 | ● Standard (Transfer of RGB time masking; one run on the ANN, setting chosen on test accuracy.) |
| M04 Use-time act | Spoken words, video only | Same |  | ● Standard (–) |
| M05 Sensing | Event camera, 90 bins of 13 ms | Event camera, DVS-Lip |  | ● Standard (Sensor and split from MSTP 2022.) |
| M06 Decoding | Spiking ResNet-18 + signed spiking GRU | Unsigned spikes, recurrent or stateful units | 3 of 3 | ● Standard (Signed output new for speech; 7.0-point gain from one run per variant, compared on the test speakers.) |
| M07 Runtime aids | Closed 100-word softmax | Same |  | ● Standard (–) |
| M08 Output | Word class | Same |  | ● Standard (–) |
| M09 Confirmation | Offline | – |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | – |  | – Not applicable (Offline study.) |
| M11 Eval reference | Dataset labels | Same |  | ● Standard (–) |
| M12 Evaluation | Top-1 accuracy, 10 test speakers, one run, test-set tuning | One accuracy per model, no repeats | 2 of 2 | ● Standard (No validation split; leads of 0.2 to 3.2 points are unranked.) |
| M13 Hardware & limits | Modelled operations and energy | Model size or operations |  | ● Standard (No hardware measurement; the authors defer it (Sec. 5).) |

</details>

## Verdict

On DVS-Lip (100 words, 10 unseen test speakers, top-1 accuracy) the spiking model's 75.3% [[1]](#ref-1) was the best published result when it appeared in June 2024, 3.2 points above the non-spiking MSTP at 72.1% [[2]](#ref-2) and 15.1 points above the best earlier spiking model at 60.2% [[3]](#ref-3); today it trails TVTA at 77.49% [[4]](#ref-4) [later] but remains the top spiking entry in that 2026 comparison<!--calc-->. The ablations credit two components, both standard here because each effect is one run per configuration compared on the test speakers: the signed spiking GRU backend (M06) adds 7.0 points over a stateful backend with the same frontend and setting (68.1% to 75.1%, Table 5), and time masking (M03), a transfer from RGB lip reading [[5]](#ref-5), lifts the ANN from 70.1% to 75.1% with spatial masking (Table 3)<!--calc-->. The strongest overreach is that every setting behind the headline, including the mask count (Table 4) and the spike-loss weight (Table 2), was chosen on the test speakers with no repeated runs. SNN-ANN parity is shown only at 200 against 100 epochs (Sec. 3.5), and the energy gain is modelled, not measured (Sec. 4.2, Sec. 5).

## Against the field, component by component

### M06 Decoding: spiking temporal backend

**Usual approach:** Earlier spiking speech decoders use unsigned spikes with recurrent or stateful temporal units (3 of 3, Appendix): Bulzomi et al. settled on stateful synapses because a spiking BiGRU with spiking gates reached only 46.3% [[3]](#ref-3), Jia et al. add recurrent connections to a spiking hidden layer for spoken digits [[6]](#ref-6), and the group's own 2022 SpikGRU already kept the spike only at the cell output, unsigned (Sec. 2.1). The departure is the signed output spike, traced only to ANN-to-SNN conversion (Sec. 2.1), plus a reset gate.

**State of the art:** The paper itself: in the 2026 DVS-Lip comparison of TVTA [[4]](#ref-4) [later] it is still the highest spiking entry at 75.30%, against 60.20% for Spiking MSTP.

The printed comparison is not matched (30 against 90 time bins, lighter augmentation [[3]](#ref-3)); the authors re-run the stateful backend in their own setting at 68.1% (Table 5), so of the 15.1-point lead, 7.9 points come from the setting and 7.0 from the backend<!--calc-->. The signed output carries most of it: signed output alone 74.2%, reset gate alone 70.6%, both 75.1%, against 68.7% for SpikGRU (Table 5); signing the convolutional frontend too gives 72.3% (Table 6). No earlier speech decoder signs its spikes (Appendix); the closest non-speech case, an EEG decoder, sets positive and negative encoding thresholds but maps both to positive spikes [[7]](#ref-7), and [concurrent] spiking decoders [[8]](#ref-8), [[9]](#ref-9) test none. Verdict: standard. The design is new for speech and yields the first spiking model above the best earlier ANN on event lip reading (Appendix), but the 7.0-point effect is one run per variant on one dataset, compared on the test speakers.

### M03 Training: augmentation of event frames

**Usual approach:** None of the 4 earlier event-camera speech decoders masks time intervals or patches (Appendix): MSTP crops and flips [[2]](#ref-2), LIPSFUS shifts and enlarges the temporal window around each word [[10]](#ref-10), and Bulzomi et al. [[3]](#ref-3) and Kanamaru et al. [[11]](#ref-11) name no augmentation. RGB lip reading used several time masks per sequence two years earlier [[5]](#ref-5).

**State of the art:** TVTA, 77.49% on DVS-Lip in 2026 [[4]](#ref-4) [later]. At publication the paper's ANN with this augmentation (75.1%) was above every earlier result and level with the [concurrent] MTGA at 75.08% [[12]](#ref-12) and MSTP++ at 75.06% (TVTA Table 1 [[4]](#ref-4)).

The record is an augmentation gain, as the authors say (Sec. 4.1): their ANN with MSTP's crop and flip scores 70.1%, below MSTP's 72.1%. Time masks alone give 73.1% (Table 3) and the 18-frame settings 73.2% to 75.1% (Table 4): the direction is stable, but the setting was picked by test accuracy and the lead over MSTP is 1.1 to 3.0 points<!--calc-->. Verdict: standard: a transfer of RGB time masking [[5]](#ref-5), shown once on the ANN only, with the setting chosen on the test speakers.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Spoken words, 40 speakers, event camera | Spoken-word video corpora | – | standard |
| M02 Training-only supervision | Word labels only | Word labels | – | standard |
| M03 Training and adaptation | Spatial masks, zoom, 6 time masks; spike-loss fine-tuning | No time masking (4) | 77.49% [[4]](#ref-4) [later] | standard |
| M04 Use-time action | Spoken words, video only | Same | – | standard |
| M05 Sensors | Event camera, 90 bins of 13 ms | Event camera, DVS-Lip | – | standard |
| M06 Processing and decoding | Spiking ResNet-18 + signed spiking GRU | Unsigned spikes, recurrent or stateful units (3) | 75.30%, best spiking entry in [[4]](#ref-4) | standard |
| M07 Lexicon and LM | Closed 100-word softmax | Same | – | standard |
| M08 Output | Word class | Same | – | standard |
| M09 Confirmation | Offline | – | – | not applicable |
| M10 Correction | Offline | – | – | not applicable |
| M11 Reference construction | Dataset labels | Same | – | standard |
| M12 Evaluation | Top-1 accuracy, 10 test speakers, one run, test-set tuning | One accuracy per model, no repeats (2) | 77.49% [[4]](#ref-4) [later] | standard |
| M13 Device and cost | Modelled operations and energy | Model size or operations | – | standard |

## Where the claims outrun the evidence

- Leaderboard claims rest on test-set selection: mask setting (Table 4), spike-loss weight (Table 2) and backend variants (Table 5) are compared on the 10 test speakers, with no validation split or repeated runs.
- Parity with the ANN (Abstract) is shown only at unequal schedules, 200 epochs for the SNN and 100 for the ANN (Sec. 3.5); the authors attribute this to slower SNN convergence, but no ANN on the longer schedule is reported.
- The abstract's 25% and 4% are relative; in points they are 15.1 and 3.2 (Table 1)<!--calc-->. The SNN's 0.2-point edge over the ANN follows the test-selected spike-loss weight (Table 2).
- The FC baseline is said to gain 11% over the earlier result (Sec. 4.3); 68.1% against 60.2% is 7.9 points, 13% relative<!--calc-->.
- Temporal augmentation is called less explored (Sec. 2.3); RGB lip reading used several time masks per sequence [[5]](#ref-5), and event lip data had seen temporal window shifts [[10]](#ref-10).

## What the field needs next

- M12 and M03: DVS-Lip results over several seeds with validation speakers from the 30 training speakers, and the augmentation ablation on the spiking model; leads of 0.2 to 3.2 points (Table 1) need them.
- M06: SpikGRU2+ against a matched-epoch ANN over several seeds, and on sentence-level or non-visual speech.
- M13: measured energy and latency on neuromorphic hardware, including the frontend that carries most operations (Sec. 4.2).

## Questions for the authors

- Were mask settings (Table 4), spike-loss weights (Table 2) and backend variants (Table 5) compared on the 10 test speakers only?
- What does the ANN reach with the SNN's 200-epoch schedule?

## Appendix: literature search

- M06 spiking-neural-network-decoder. Inclusion rule: spiking decoders of speech from any signal (lip video, event stream, audio, EEG), classified by temporal unit and spike sign; versions count once; prior before 2023-12, [concurrent] 2023-12 to 2024-12, [later] after. Counts: 7345 slot-filled; 29 unique studies by keyword matches (main text), merged to 28 by title. Included 7: 2 prior, 2 [concurrent], 2 [later], the target; 21 excluded (reviews, editorials and perspectives 6; "SNN" meaning a Siamese network 2; SNNS simulator 2; no spiking decoder or not speech 11, among them [[7]](#ref-7)). Usual design at the target's time: unsigned spikes with recurrent or stateful temporal units, 3 of 3 prior (confirmed): 2 in the collection (stateful synapses 1, recurrent hidden layer 1) and the group's own SpikGRU of 2022 as the paper describes it (Sec. 2.1); signed spikes 0 of 3. Four further prior spiking speech works cited by the paper (a spiking LSTM, adaptive spiking recurrent networks, a spiking CNN for speech commands, the group's 2023 keyword spotter) lie outside the collection and are unclassified. Keyword search over all source texts for signed, negative or ternary spikes and spiking GRU or LSTM: 16 texts, no prior speech decoder with signed spiking activations. Read: [[3]](#ref-3), [[6]](#ref-6), [[9]](#ref-9), [[7]](#ref-7), [[4]](#ref-4). Known-item recall 1.0 (2 of 2).
- M03 event-lip-reading-training-augmentation. Inclusion rule: lip reading or audio-visual speech recognition from event streams, classified by named training augmentation; speech enhancement, facial action units and speaker recognition excluded. Counts: 1526 slot-filled; 11 unique studies by keyword matches (main text), plus 2 added; 9 included (4 prior, 2 [concurrent], 2 [later], the target), 4 excluded. Usual design: no time masking, 4 of 4 prior (confirmed): crop and flip 1, temporal window shift 1, no augmentation named 2. Two prior works cited by the target outside the collection unclassified. Read: [[2]](#ref-2), [[3]](#ref-3), [[11]](#ref-11), [[10]](#ref-10), [[5]](#ref-5), [[4]](#ref-4). Known-item recall 0.67 (2 of 3; the missed item added).
- M12 dvs-lip-benchmark. Inclusion rule: DVS-Lip studies, classified by measure and protocol. Counts: 6 unique studies by keyword matches (main text). Usual design: one top-1 accuracy per model on the fixed 10-speaker test split, no repeated runs or validation split, 2 of 2 prior (confirmed). Read: [[2]](#ref-2), [[12]](#ref-12), [[4]](#ref-4). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Dampfhoffer, M., Mesquida, T. “Neuromorphic Lip-Reading with Signed Spiking Gated Recurrent Units.” *2024 IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops (CVPRW)*, 2024, 2141-2151. doi:[10.1109/CVPRW63382.2024.00219](https://doi.org/10.1109/CVPRW63382.2024.00219). Target. [wiki: cea-4613773-sgrulip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cea-4613773-sgrulip/article.md)
2. <a id="ref-2"></a>Tan, G., Wang, Y., Han, H., Cao, Y., Wu, F., Zha, Z. “Multi-Grained Spatio-Temporal Features Perceived Network for Event-Based Lip-Reading.” *2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2022, 20062-20071. doi:[10.1109/CVPR52688.2022.01946](https://doi.org/10.1109/CVPR52688.2022.01946). Prior; DVS-Lip dataset and best earlier result (72.10%). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multi-grained-spatio-temporal-features-perceived-network-for-event-based-lip-reading) [wiki: cvf-tan22-dvs-lip-mstp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-tan22-dvs-lip-mstp/article.md) [wiki: cvf22-tan_eventlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf22-tan_eventlip/article.md)
3. <a id="ref-3"></a>Bulzomi, H., Schweiker, M., Gruel, A., Martinet, J. “End-to-End Neuromorphic Lip-Reading.” *2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops (CVPRW)*, 2023, 4101-4108. doi:[10.1109/CVPRW59228.2023.00431](https://doi.org/10.1109/CVPRW59228.2023.00431). Prior; best earlier spiking result on DVS-Lip (60.2%). [wiki: hal-4183135-neurolip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/hal-4183135-neurolip/article.md)
4. <a id="ref-4"></a>Zheng, J., Ren, H., Wu, X. “TVTA: Trajectory-Aware Viseme-Guided Temporal Aggregation for Event-Based Lip Reading.” *arXiv preprint*, 2026. arXiv:[2607.08236](https://arxiv.org/abs/2607.08236). Later; best DVS-Lip accuracy today (77.49%). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/tvta-trajectory-aware-viseme-guided-temporal-aggregation-for-event-based-lip-reading) [wiki: arxiv-2607-08236-tvta](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607-08236-tvta/article.md) [wiki: arxiv-2607.08236](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.08236/article.md) [wiki: arxiv-2607.08236-tvta](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.08236-tvta/article.md)
5. <a id="ref-5"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Prior; several time masks per sequence in RGB lip reading. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md)
6. <a id="ref-6"></a>Jia, S., Zhang, T., Zuo, R., Xu, B. “Explaining cocktail party effect and McGurk effect with a spiking neural network improved by Motif-topology.” *Frontiers in Neuroscience*, 2023, 17, 1132269. doi:[10.3389/fnins.2023.1132269](https://doi.org/10.3389/fnins.2023.1132269). Prior; spiking spoken-digit recognition with recurrent hidden-layer connections. [wiki: doi-10.3389-fnins.2023.1132269](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2023.1132269/article.md)
7. <a id="ref-7"></a>Kumarasinghe, K., Kasabov, N., Taylor, D. “Brain-inspired spiking neural networks for decoding and understanding muscle activity and kinematics from electroencephalography signals during hand movements.” *Scientific Reports*, 2021, 11, 2486. doi:[10.1038/s41598-021-81805-4](https://doi.org/10.1038/s41598-021-81805-4). Prior; non-speech spiking EEG decoder that encodes both threshold polarities as positive spikes. [wiki: pmc-7844055-spikingkinematics](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7844055-spikingkinematics/article.md)
8. <a id="ref-8"></a>Liu, Q., Wang, J., Wang, Y., Yang, X., Pan, G., Li, H. “Human-Inspired Computing for Robust and Efficient Audio-Visual Speech Recognition.” *arXiv preprint*, 2024. arXiv:[2408.16564](https://arxiv.org/abs/2408.16564). Concurrent; spiking audio-visual recognition. [concurrent] [wiki: arxiv-2408.16564](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2408.16564/article.md)
9. <a id="ref-9"></a>Sun, S. “A hybrid neural network based on the small-world network for inner speech recognition.” *Applied and Computational Engineering 42 (Proceedings of the 2023 International Conference on Machine Learning and Automation)*, 2024. doi:[10.54254/2755-2721/42/20230786](https://doi.org/10.54254/2755-2721/42/20230786). Concurrent; SNN-CNN hybrid on inner-speech EEG. [concurrent] [wiki: doi-10.54254-2755-2721-42-20230786](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.54254-2755-2721-42-20230786/article.md)
10. <a id="ref-10"></a>Rios-Navarro, A., Piñero-Fuentes, E., Canas-Moreno, S., Javed, A., Harkin, J., Linares-Barranco, A. “LIPSFUS: A neuromorphic dataset for audio-visual sensory fusion of lip reading.” *arXiv preprint*, 2023. arXiv:[2304.01080](https://arxiv.org/abs/2304.01080). Prior; event and spiking-audio digit dataset with a CNN result and temporal window-shift augmentation. [wiki: arxiv-2304.01080](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2304.01080/article.md)
11. <a id="ref-11"></a>Kanamaru, T., Arakane, T., Saitoh, T. “Isolated single sound lip-reading using a frame-based camera and event-based camera.” *Frontiers in Artificial Intelligence*, 2023, 5, 1070964. doi:[10.3389/frai.2022.1070964](https://doi.org/10.3389/frai.2022.1070964). Prior; event-camera lip reading, no augmentation named. [wiki: doi-10.3389-frai.2022.1070964](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-frai.2022.1070964/article.md)
12. <a id="ref-12"></a>Zhang, W., Wang, J., Luo, Y., Yu, L., Yu, W., He, Z., et al. “MTGA: Multi-View Temporal Granularity Aligned Aggregation for Event-Based Lip-Reading.” *arXiv preprint (AAAI 2025)*, 2024. arXiv:[2404.11979](https://arxiv.org/abs/2404.11979). Concurrent; 75.08% on DVS-Lip. [concurrent] [wiki: arxiv-2404.11979](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2404.11979/article.md)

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
- [`components/M03/event-lip-reading-training-augmentation.csv`](../../components/M03/event-lip-reading-training-augmentation.csv): M03 topic "event-lip-reading-training-augmentation", every candidate paper with its decision (1526 slot-filled, 11 pattern match, usual design in 4, 6 read in full)
- [`components/M06/spiking-neural-network-decoder.csv`](../../components/M06/spiking-neural-network-decoder.csv): M06 topic "spiking-neural-network-decoder", every candidate paper with its decision (7345 slot-filled, 29 pattern match, usual design in 3, 3 read in full)
- [`components/M12/dvs-lip-benchmark.csv`](../../components/M12/dvs-lip-benchmark.csv): M12 topic "dvs-lip-benchmark", every candidate paper with its decision (6960 slot-filled, 6 pattern match, usual design in 6, 4 read in full)


## More reviews in Lip & face video

- [A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction](../a-data-efficient-and-easy-to-use-lip-language-interface-based-on-wearable-motion-capture-and-speech/) (2024). First wearable sentence decoder trained only on sentences spliced from word recordings: 92.0% on 93 spoken sentences; but trials were voiced and it can only pick among those 93 sentences.
- [A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition](../a-study-of-dropout-induced-modality-bias-on-robustness-to-missing-video-frames-for-audio-visual-spee/) (2024). Best MISP2021 audio-visual result without external data at publication (21.53% vs 24.58% CER), likely carried by a retrained baseline; its missing-video distillation repeats an earlier teacher idea.
- [AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model](../akvsr-audio-knowledge-empowered-visual-speech-recognition-by-compressing-audio-knowledge-of-a-pretrained-model/) (2024). The quantized audio memory is a standard memory-recall design; its gains repeat over a no-memory baseline, but the LRS3 state-of-the-art claim and the edge over distillation do not hold.
- [Conformers are All You Need for Visual Speech Recognition](../conformers-are-all-you-need-for-visual-speech-recognition/) (2024). New best LRS3 lip-reading WER at release (12.8% vs 17.0%), still the lowest in recent comparison tables; the gain comes from training throughput and private data, not better visual features.
- [Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation](../efficient-training-for-multilingual-visual-speech-recognition-pre-training-with-discretized-visual-s/) (2024). New best mTEDx lip-reading WER in four languages with one model (42.7% vs 56.3% Spanish); gains come mostly from more labels and a multilingual encoder; the time saving is unproven.
- [Enhancing Lip Reading with Multi-Scale Video and Multi-Encoder](../enhancing-lip-reading-with-multi-scale-video-and-multi-encoder/) (2024). Second in the 2024 ChatCLR lip-reading challenge (78.2% vs 77.6% character error) on challenge data alone, a gap no test resolves; its crops, encoders and fusion repeat the authors' 2023 system.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
