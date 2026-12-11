# MVIB-Lip: Multi-View Information Bottleneck for Visual Speech Recognition via Time Series Modeling

Yuzhe Li, Haocheng Sun, Jiayi Cai, Jin Wu. Entropy 27(11), 1121, 2025. [doi:10.3390/e27111121](https://doi.org/10.3390/e27111121)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | OuluVS, own 10-speaker set, LRW, LRW-1000 | Overt-speech video corpora |  | ● Standard (Standard benchmarks.) |
| M02 Teacher signal | Word or phrase labels only | Word labels only |  | ● Standard (No training-only supervision.) |
| M03 Train / calibrate | Supervised from scratch, AdamW | Supervised training from scratch |  | ● Standard (Validation split not described.) |
| M04 Use-time act | Overt speech video; audio unused | Overt-speech video |  | ● Standard (Visual only at test.) |
| M05 Sensing | RGB video; 12 lip landmarks | Mouth-crop video |  | ● Standard (No landmark step stated for LRW.) |
| M06 Decoding | Landmark trajectories plus recurrence plot, bottleneck fusion | Pixel-only front end; landmarks alone in 4 earlier lip readers | 89 of 95 | ● Standard (Recurrence plot new but shown in one ablation.) |
| M07 Runtime aids | Closed class set, no language model | Closed-set classification |  | ● Standard (No decoding step to report.) |
| M08 Output | Word class (LRW, LRW-1000) or phrase class (OuluVS) | Word or phrase class |  | ● Standard (Standard outputs.) |
| M09 Confirmation | Offline | Not applicable (offline) |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Not applicable (offline) |  | – Not applicable (Offline study.) |
| M11 Eval reference | Dataset labels | Dataset labels |  | ● Standard (Standard references.) |
| M12 Evaluation | Comparison set ends at 2020; two estimated cells | Best earlier results listed under the same word-boundary condition |  | ▼ Behind (State-of-the-art claim fails.) |
| M13 Hardware & limits | 200 frames per second; no parameter count | Parameter and speed reporting |  | ● Standard (Speed given, size not.) |

</details>

## Verdict

At publication its 86.2% on LRW [[1]](#ref-1) sat 4.2 points below the best earlier comparable single model, 90.4% without word boundaries or audio supervision [[2]](#ref-2), and 7.0 points below SyncVSR's 93.2% with audio-derived targets [[3]](#ref-3), still the best LRW-only figure today; on LRW-1000 its 42.1% trailed the earlier 48.0% without word boundaries [[4]](#ref-4)<!--calc-->. Its one changed component, landmark trajectories plus a recurrence-plot view fused under information-bottleneck penalties, is standard: landmarks alone had fed four earlier LRW lip readers (Appendix), and multi-view fusion and an information-bottleneck lip reader [[5]](#ref-5) both predate it, while the recurrence-plot view, new in this population (Appendix), rests on one ablation row. The state-of-the-art claim fails: the comparison set stops at a 2020 result, two baseline cells are labelled expected or estimated, and the LipFormer figures it quotes are not in LipFormer's own experiments [[6]](#ref-6). Its 82.3% from 12 landmarks alone would beat every earlier landmark-only LRW result, yet the paper does not say how those landmarks were obtained on LRW or LRW-1000.

## Against the field, component by component

### M06 Processing: landmark trajectories, recurrence plot and bottleneck fusion

**Usual approach:** 89 of 95 earlier lip readers (92 from LRW tables, 3 cited) read mouth-crop pixels with no landmark input [[7]](#ref-7), [[2]](#ref-2); 4 add landmarks beside pixels [[8]](#ref-8), [[6]](#ref-6), [[9]](#ref-9), [[10]](#ref-10) and 4 use landmarks alone [[8]](#ref-8), [[10]](#ref-10), [[11]](#ref-11), [[3]](#ref-3) (Appendix).

**State of the art:** SyncVSR (2024) reaches 93.2% from pixels without word boundaries, and 75.1% from landmarks alone [[3]](#ref-3); a [later] landmark graph beside pixels reaches 92.3% [[12]](#ref-12). Its landmark-only row would sit 7.2 points above the landmark-only best<!--calc-->.

Pouthier et al. report 53.3% from 20 lip points and Liu et al. 49.31% from a lip graph [[11]](#ref-11), [[8]](#ref-8); MVIB-Lip claims 82.3% from 12 (Table 4), 29 points above the 20-point system, without explanation<!--calc-->. Landmark tracking is described only in general (Sec. 3.1); the paper does not say how the 12 points were obtained on LRW clips or on LRW-1000's supplied mouth crops, or how 29-frame LRW clips [[11]](#ref-11) become 30-frame inputs<!--calc-->; the 96 × 96 crops of Sec. 4.1 feed neither view.

The recurrence plot is defined over time indices (Eq. 6-8), giving 30 × 30 for 30 frames, yet Sec. 4 feeds "12 × 12 RP images". No earlier study among the 1,116 lip-reading, VSR and AVSR studies uses a recurrence plot (Appendix); the view's evidence is one LRW ablation (80.7% alone, 85.4% with the time series, Table 4). The bottleneck adds 0.8 points on LRW (Table 4)<!--calc-->; its stated aim, discarding speaker identity (Sec. 1), gets no on/off comparison on LRW-1000 or on held-out OuluVS speakers. Multi-view fusion for lip reading (its own ref. 35) and an information-bottleneck lip reader [[5]](#ref-5) predate it. Verdict: standard.

### M12 Evaluation: comparison set and baseline values

**Usual approach:** results tables split earlier results by word-boundary and extra-data condition and list the best of each [[7]](#ref-7), [[2]](#ref-2), [[4]](#ref-4), [[3]](#ref-3). MVIB-Lip's Table 3 stops at Multi-Scale TCN, called "the current state-of-the-art" at 85.3% and 41.4%.

**State of the art:** without audio supervision or extra data, 90.4% on LRW (2022) [[2]](#ref-2) and 48.0% on LRW-1000 with a 40-frame window (2020) [[4]](#ref-4), which MVIB-Lip trails by 4.2 and 5.9 points<!--calc-->; with audio-token targets, 93.2% and 58.2% (2024) [[3]](#ref-3); [concurrent] 52.01% on LRW-1000 [[13]](#ref-13).

Table 3 carries two LRW-1000 cells the authors call "expected" (28.0%) and "estimated" (38.7%), although the LRW baseline's reported LRW-1000 result is 25.7% [[4]](#ref-4); and the text credits LipFormer with 87.3% on LRW and 45.2% on LRW-1000, while LipFormer reports CMLR and GRID experiments only (Sec. IV) [[6]](#ref-6); 45.2% equals a 2020 face-cutout result [[4]](#ref-4). Verdict: behind, against the best comparable work: the read priors list results above 85.3% that it omits, undoing its conclusion of "state-of-the-art performance on both LRW and LRW-1000" (Sec. 4.2, Sec. 5).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | OuluVS, own 10-speaker set, LRW, LRW-1000 | Overt-speech video corpora | – | standard |
| M02 Training-only supervision | Word or phrase labels only | Word labels only | – | standard |
| M03 Training and adaptation | Supervised from scratch, AdamW | Supervised training from scratch | – | standard |
| M04 Use-time action | Overt speech video; audio unused | Overt-speech video | – | standard |
| M05 Sensors | RGB video; 12 lip landmarks | Mouth-crop video | – | standard |
| M06 Processing and decoding | Landmark trajectories plus recurrence plot, bottleneck fusion | Pixel-only front end, prior n=95 (89) | [[3]](#ref-3) (2024): 93.2% LRW from pixels; landmarks only 75.1% | standard |
| M07 Lexicon and LM | Closed class set, no language model | Closed-set classification | – | standard |
| M08 Output | Word class (LRW, LRW-1000) or phrase class (OuluVS) | Word or phrase class | – | standard |
| M09 Confirmation | Offline | Not applicable (offline) | – | not applicable |
| M10 Correction | Offline | Not applicable (offline) | – | not applicable |
| M11 Reference construction | Dataset labels | Dataset labels | – | standard |
| M12 Evaluation | Comparison set ends at 2020; two estimated cells | Best earlier results listed under the same word-boundary condition | [[2]](#ref-2) (2022): 90.4% LRW without audio; [[4]](#ref-4) (2020): 48.0% LRW-1000 | behind |
| M13 Device and cost | 200 frames per second; no parameter count | Parameter and speed reporting | – | standard |

## Where the claims outrun the evidence

- The abstract claims better speaker-independent generalization, but OuluVS and the own data are speaker-dependent (Sec. 4.1), and the bottleneck on/off comparison exists only on LRW.
- Either view alone works "without significant performance loss" (Sec. 4.2), yet single-view rows lose 3.9 and 5.5 points (Table 4)<!--calc-->.
- The authors concede it "is not yet optimized" (Sec. 4.2).

## What the field needs next

- M06: a landmark-only LRW run with extraction, frames and word-boundary use stated, against the 75.1% point-cloud model [[3]](#ref-3).
- M06: the recurrence-plot view added to a pixel front end; the bottleneck switched off on held-out speakers.
- M12: LRW and LRW-1000 against the label-matched single models (90.4%, 48.0%), with repeated runs and no estimated cells.

## Questions for the authors

- How are the 12 landmarks obtained on LRW and LRW-1000, is the recurrence plot 30 × 30 or 12 × 12, and are word boundaries used?
- Which source reports LipFormer's 87.3% on LRW, and how many seeds stand behind each value?
- Table 2 averages "over 10 subjects" of OuluVS's 20 speakers (Sec. 4.1): which 10, and what is the validation set?

## Appendix: literature search

**M06, topic lip-landmark-geometric-stream.** Topic table population: 7345 slot-filled, 1116 pattern match (unique studies). Inclusion rule: word-level lip-reading recognizers of the LRW population of the M12 topic below (191 records, 154 unique studies after merging versions by title) plus three landmark-input lip readers cited by the target or the read priors; each labelled by whether landmarks enter the recognizer (not at all, beside pixels, alone), every keyword-matched study at the matching passage; landmarks used only to crop, align or frontalize count as no landmark input; surveys, datasets, synthesis, enhancement, separation and forgery or attack detection excluded. Dated against 2025-10: prior before 2025-04. Prior: 95 included (89 no landmark input, 4 landmarks beside pixels, 4 landmarks alone; two studies have both designs), 39 excluded; [concurrent] 9 included (2 landmark graphs beside pixels); [later] 4 (1); date unresolved 4 (1). Keyword step over the 1,116 lip-reading, VSR and AVSR studies (main text): recurrence plot in the target alone; information bottleneck as a regulariser of a visual-only recognizer 0 besides the target; outside the collection, one information-bottleneck lip reader [[5]](#ref-5). Recurrence plots over all 7,388 unique studies (any signal): 16 records, none an image of articulator trajectories fed to a speech-content decoder; closest, Markov-transition-field images and recurrence-quantification features of EEG. Usual design: no landmark input, 89 of 95 (confirmed per-study labels). Read in full: [[11]](#ref-11), [[3]](#ref-3), [[6]](#ref-6), [[8]](#ref-8), [[12]](#ref-12). Known-item recall of this run 0.86 (6 of 7; the 2020 lip-graph system lies outside the LRW population); earlier run of the topic table 1.0.

**M12, topic lrw-word-accuracy.** Population: 155 unique studies (pattern match), 6,960 slot-filled; prior 92 included. Inclusion rule: the design compared is the reference set of an LRW / LRW-1000 results table (best earlier results under the same word-boundary, extra-data and audio-supervision condition; reported versus estimated values). Run reporting: one top-1 value per system, no repeated-run statistic, 145 of 155 (pattern match, keyword matches, all years). Read in full: [[2]](#ref-2), [[7]](#ref-7), [[4]](#ref-4), [[3]](#ref-3), [[6]](#ref-6), [[13]](#ref-13) ([concurrent]); also RAL (2024, arXiv 2409.05307), 46.5% on LRW-1000 without word boundaries. Known-item recall 0.75 (3 of 4 LRW comparators the target cites; LipFormer reports no LRW result).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Li, Y., Sun, H., Cai, J., Wu, J. “MVIB-Lip: Multi-View Information Bottleneck for Visual Speech Recognition via Time Series Modeling.” *Entropy*, 2025, 27(11), 1121. doi:[10.3390/e27111121](https://doi.org/10.3390/e27111121). Target. [wiki: doi-10.3390-e27111121](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-e27111121/article.md) [wiki: entropy-27-01121-mviblip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/entropy-27-01121-mviblip/article.md) [wiki: entropy-27-1121-mvib](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/entropy-27-1121-mvib/article.md) [wiki: pmc-12651204-mviblip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12651204-mviblip/article.md)
2. <a id="ref-2"></a>Ma, P., Wang, Y., Petridis, S., Shen, J., Pantic, M. “Training Strategies for Improved Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 8472-8476. doi:[10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706). arXiv:[2209.01383](https://arxiv.org/abs/2209.01383). Prior; 90.4% on LRW without word boundaries, single model trained from scratch on LRW. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/training-strategies-for-improved-lip-reading) [wiki: arxiv-2209.01383](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01383/article.md)
3. <a id="ref-3"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Prior; audio-token targets in training; 93.2% on LRW without word boundaries over three seeds; landmark point-cloud model 75.1% (Table 2). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: in24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-syncvsr/article.md) [wiki: isca-ahn24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24_interspeech/article.md)
4. <a id="ref-4"></a>Feng, D., Yang, S., Shan, S., Chen, X. “Learn an Effective Lip Reading Model without Pains.” *arXiv preprint*, 2020. arXiv:[2011.07557](https://arxiv.org/abs/2011.07557). Prior; 48.0% on LRW-1000 without word boundaries (40-frame window), 55.7% with. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learn-an-effective-lip-reading-model-without-pains) [wiki: arxiv-2011.07557](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.07557/article.md)
5. <a id="ref-5"></a>Sheng, C., Liu, L., Deng, W., Bai, L., Liu, Z., Lao, S., et al. “Importance-Aware Information Bottleneck Learning Paradigm for Lip Reading.” *IEEE Transactions on Multimedia*, 2023, 25, 6563-6574. doi:[10.1109/TMM.2022.3210761](https://doi.org/10.1109/TMM.2022.3210761). Prior; information-bottleneck learning with a variational temporal mask, evaluated on LRW and LRW-1000.
6. <a id="ref-6"></a>Xue, F., Li, Y., Liu, D., Xie, Y., Wu, L., Hong, R. “LipFormer: Learning to Lipread Unseen Speakers Based on Visual-Landmark Transformers.” *IEEE Transactions on Circuits and Systems for Video Technology*, 2023, 33(9), 4507-4517. doi:[10.1109/TCSVT.2023.3282224](https://doi.org/10.1109/TCSVT.2023.3282224). arXiv:[2302.02141](https://arxiv.org/abs/2302.02141). Prior; landmark stream beside a lip-motion stream; CMLR and GRID experiments. [wiki: arxiv-2302.02141](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.02141/article.md)
7. <a id="ref-7"></a>Ma, P., Martinez, B., Petridis, S., Pantic, M. “Towards Practical Lipreading with Distilled and Efficient Models.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7608-7612. doi:[10.1109/ICASSP39728.2021.9415063](https://doi.org/10.1109/ICASSP39728.2021.9415063). arXiv:[2007.06504](https://arxiv.org/abs/2007.06504). Prior; 45.3% on LRW-1000 with a single model and no external data. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-practical-lipreading-with-distilled-and-efficient-models) [wiki: arxiv-2007.06504](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2007.06504/article.md)
8. <a id="ref-8"></a>Liu, H., Chen, Z., Yang, B. “Lip Graph Assisted Audio-Visual Speech Recognition Using Bidirectional Synchronous Fusion.” *Proc. Interspeech 2020*, 2020, 3520-3524. doi:[10.21437/Interspeech.2020-3146](https://doi.org/10.21437/Interspeech.2020-3146). [wiki: isca-liu20r-lipgraph](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu20r-lipgraph/article.md) [wiki: isca-liu20r_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu20r_interspeech/article.md)
9. <a id="ref-9"></a>Daou, S., Ben-Hamadou, A., Rekik, A., Kallel, A. “Cross-Attention Fusion of Visual and Geometric Features for Large-Vocabulary Arabic Lipreading.” *Technologies*, 2025, 13(1), 26. doi:[10.3390/technologies13010026](https://doi.org/10.3390/technologies13010026). arXiv:[2402.11520](https://arxiv.org/abs/2402.11520). [wiki: arxiv-2402.11520](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.11520/article.md)
10. <a id="ref-10"></a>Sheng, C., Zhu, X., Xu, H., Pietikainen, M., Liu, L. “Adaptive Semantic-Spatio-Temporal Graph Convolutional Network for Lip Reading.” *IEEE Transactions on Multimedia*, 2022, 24, 3545-3557. doi:[10.1109/TMM.2021.3102433](https://doi.org/10.1109/TMM.2021.3102433). Prior; landmark graph alone and beside an appearance stream on LRW.
11. <a id="ref-11"></a>Pouthier, B., Pilati, L., Valenti, G., Bouveyron, C., Precioso, F. “Another Point of View on Visual Speech Recognition.” *Proc. Interspeech 2023*, 2023, 4089-4093. doi:[10.21437/Interspeech.2023-969](https://doi.org/10.21437/Interspeech.2023-969). Prior; landmark-only graph network on LRW. [wiki: isca-pouthier23-povvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-pouthier23-povvsr/article.md) [wiki: isca-pouthier23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-pouthier23_interspeech/article.md) [wiki: interspeech-2023-969-pov](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/interspeech-2023-969-pov/article.md)
12. <a id="ref-12"></a>Hoang, V. T., Dinh, N., Phuong, L. Q., Tran-Trung, K., Hong, H. D. T., Van, B. N., et al. “NestLipGNN: A Hierarchical Graph Neural Network Framework with Nested Multi-Granularity Learning for Robust Visual Speech Recognition.” *Computers, Materials & Continua*, 2026, 1-10. doi:[10.32604/cmc.2026.078089](https://doi.org/10.32604/cmc.2026.078089). Later; landmark graph beside pixels, 92.3 +- 0.2% on LRW over five runs. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/nestlipgnn-a-hierarchical-graph-neural-network-framework-with-nested-multi-granularity-learning-for) [wiki: cmc-nestlipgnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cmc-nestlipgnn/article.md)
13. <a id="ref-13"></a>Lee, B. H., Shin, W., Han, S. W. “TD3Net: A Temporal Densely Connected Multi-Dilated Convolutional Network for Lipreading.” *arXiv preprint*, 2025. arXiv:[2506.16073](https://arxiv.org/abs/2506.16073). Concurrent; 52.01% on LRW-1000 without word boundaries. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/td3net-a-temporal-densely-connected-multi-dilated-convolutional-network-for-lipreading) [wiki: arxiv-2506.16073](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.16073/article.md)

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
- [`components/M06/lip-landmark-geometric-stream.csv`](../../components/M06/lip-landmark-geometric-stream.csv): M06 topic "lip-landmark-geometric-stream", every candidate paper with its decision (7345 slot-filled, 1116 pattern match, usual design in 368, 5 read in full)
- [`components/M12/lrw-word-accuracy.csv`](../../components/M12/lrw-word-accuracy.csv): M12 topic "lrw-word-accuracy", every candidate paper with its decision (6960 slot-filled, 155 pattern match, usual design in 90, 2 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models](../adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models/) (2025). Behind the best noisy results at publication (6.4% against 4.0% word error, 0 dB babble); first noise-specific adapter switching in AVSR, but its gain is not separated from extra stored parameters.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Automatic lipreading using convolutional neural networks and orthogonal moments](../automatic-lipreading-using-convolutional-neural-networks-and-orthogonal-moments/) (2025). Its 98.65% AVLetters2 letter accuracy has no stated test split; the baselines it beats by 39 points are AVLetters results from a different corpus.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
