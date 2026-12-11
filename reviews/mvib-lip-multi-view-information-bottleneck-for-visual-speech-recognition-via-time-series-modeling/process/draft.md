# MVIB-Lip: Multi-View Information Bottleneck for Visual Speech Recognition via Time Series Modeling

Yuzhe Li, Haocheng Sun, Jiayi Cai, Jin Wu. Entropy 27(11), 1121, 2025. [doi:10.3390/e27111121](https://doi.org/10.3390/e27111121)

## Verdict

At publication its 86.2% on LRW [[1]](#ref-1) sat 4.2 points below the best earlier comparable single model, 90.4% without word boundaries or audio supervision [[2]](#ref-2), and 7.0 points below SyncVSR's 93.2% [[3]](#ref-3), still the best matched figure today; on LRW-1000 its 42.1% trailed 45.3% [[4]](#ref-4)<!--calc-->. Its one changed component, landmark trajectories plus a recurrence-plot view fused under information-bottleneck penalties, is standard: landmarks alone had fed three earlier LRW lip readers (Appendix) and an information-bottleneck lip reader appeared in 2022 [[5]](#ref-5), while the recurrence-plot view, new in this population (Appendix), rests on one ablation row. The state-of-the-art claim fails: the comparison set stops at a 2020 result, two baseline cells are labelled expected or estimated, and the LipFormer figures it quotes are absent from LipFormer [[6]](#ref-6). The 82.3% reported for 12 landmarks alone would beat every earlier landmark-only LRW result by a wide margin, yet no landmark step is described for LRW or LRW-1000.

## Against the field, component by component

### M06 Processing: landmark trajectories, recurrence plot and bottleneck fusion

**Usual approach:** 89 of 95 earlier word-level lip readers on LRW-type benchmarks read mouth-crop pixels with no landmark input [[4]](#ref-4), [[2]](#ref-2); 4 add landmarks beside pixels [[7]](#ref-7), [[6]](#ref-6), [[8]](#ref-8), [[9]](#ref-9) and 3 use landmarks alone [[9]](#ref-9), [[10]](#ref-10), [[3]](#ref-3) (Appendix). MVIB-Lip drops pixels, adds a recurrence-plot image of the 12-point series, and fuses both views by product of experts with KL and Rényi-2 penalties.

**State of the art:** SyncVSR (2024) reaches 93.2% from pixels without word boundaries, and 75.1% from landmarks alone [[3]](#ref-3); a [later] landmark graph beside pixels (2026) reaches 92.3 ± 0.2% [[11]](#ref-11). MVIB-Lip is 7.0 points below the pixel best, while its landmark-only row would sit 7.2 points above the landmark-only best<!--calc-->.

That landmark-only row is unsupported. Pouthier et al. report 53.3% from 20 lip points [[10]](#ref-10); MVIB-Lip claims 82.3% from 12 (Table 4), 29 points higher, without explanation<!--calc-->. Sec. 4.1 describes only 96 × 96 grayscale crops for LRW and supplied mouth crops for LRW-1000, so how the 12 landmarks and 30-frame inputs arise from 29-frame LRW clips [[10]](#ref-10) is not stated<!--calc-->.

The recurrence plot is defined over pairs of time indices (Eq. 6-8), which gives 30 × 30 for 30 frames, yet Sec. 4 feeds "12 × 12 RP images", the size of the landmark set. No earlier study among the 1,116 lip-reading, VSR and AVSR studies uses a recurrence plot (Appendix); the view's evidence is one LRW ablation (80.7% alone, 85.4% with the time series, Table 4). The bottleneck adds 0.8 points (Table 4)<!--calc-->, but its stated aim, discarding speaker identity (Sec. 1), is not tested on unseen speakers, and the uncited 2022 bottleneck lip reader [[5]](#ref-5) leaves the novelty to the word multi-view. Verdict: standard.

### M12 Evaluation: comparison set and baseline values

**Usual approach:** one top-1 value per system (145 of 155 LRW studies name no repeated-run statistic, Appendix), compared with the best earlier results under the same word-boundary condition, as in Ma et al. 2021, Ma et al. 2022 and SyncVSR [[4]](#ref-4), [[2]](#ref-2), [[3]](#ref-3). MVIB-Lip's Table 3 stops at Multi-Scale TCN, called "the current state-of-the-art" at 85.3% and 41.4%.

**State of the art:** SyncVSR (2024): 93.2% on LRW and 58.2% on LRW-1000 with audio-token targets [[3]](#ref-3); without audio supervision or extra data, 90.4% single and 91.6% ensemble on LRW (2022) [[2]](#ref-2) and 45.3% single on LRW-1000 (2020) [[4]](#ref-4). MVIB-Lip trails these label-matched values by 4.2 and 3.2 points<!--calc-->.

Table 3 also carries two LRW-1000 cells (28.0%, 38.7%) the authors call "expected" and "estimated", and the text credits LipFormer with 87.3% on LRW, although LipFormer's arXiv version evaluates on CMLR and GRID (Sec. IV) [[6]](#ref-6). Verdict: behind, against the best comparable work: each of the three read priors lists results above 85.3% that MVIB-Lip omits, which undoes its conclusion of "state-of-the-art performance on both LRW and LRW-1000" (Sec. 4.2, Sec. 5).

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
| M12 Evaluation | Comparison set ends at 2020; two estimated cells | Best earlier results listed under the same word-boundary condition | [[3]](#ref-3) (2024): 93.2% LRW, 58.2% LRW-1000 | behind |
| M13 Device and cost | 200 frames per second; no parameter count | Parameter and speed reporting | – | standard |

## Where the claims outrun the evidence

- The abstract claims better speaker-independent generalization, but OuluVS and the own data are speaker-dependent (Sec. 4.1), and no speaker-independent test isolates the method.
- Table 2 is "averaged over 10 subjects", while OuluVS has 20 speakers (Sec. 4.1).
- Either view alone is said to work "without significant performance loss" (Sec. 4.2), yet the single-view rows lose 3.9 and 5.5 points (Table 4)<!--calc-->.
- The authors concede the system "is not yet optimized" (Sec. 4.2).

## What the field needs next

- M06: a landmark-only LRW run with extraction, point count, frames and word-boundary use stated, against the 75.1% point-cloud model [[3]](#ref-3).
- M06: the recurrence-plot view added to a pixel front end, and the bottleneck switched on and off on held-out speakers.
- M12: LRW and LRW-1000 against the label-matched single models (90.4%, 45.3%), with repeated runs and no estimated cells.

## Questions for the authors

- How are the 12 landmarks obtained on LRW and LRW-1000, and is the recurrence plot 30 × 30 or 12 × 12?
- Are word-boundary indicators used on LRW?
- Which source reports LipFormer's 87.3% on LRW?
- Which 10 OuluVS speakers enter Table 2, and what is the validation set?
- How many seeds stand behind each value?

## Appendix: literature search

**M06, topic lip-landmark-geometric-stream.** Topic table population: 7345 slot-filled, 1116 pattern match (unique studies). Inclusion rule: word-level lip-reading recognizers of the LRW population of the M12 topic below (191 records, 154 unique studies after merging versions by title) plus three landmark-input lip readers cited by the target or the read priors; each labelled by whether landmarks enter the recognizer (not at all, beside pixels, alone), every keyword-matched study at the matching passage; landmarks used only to crop, align or frontalize count as no landmark input; surveys, datasets, synthesis, enhancement, separation and forgery or attack detection excluded. Dated against 2025-10: prior before 2025-04. Prior: 95 included (89 no landmark input, 4 landmarks beside pixels, 3 landmarks alone; one study has both designs), 39 excluded; [concurrent] 9 included (2 landmark graphs beside pixels); [later] 4 (1); date unresolved 4 (1). Keyword step over the 1,116 lip-reading, VSR and AVSR studies (main text): recurrence plot in the target alone; information bottleneck as a regulariser of a visual-only recognizer 0 besides the target; outside the collection, one information-bottleneck lip reader [[5]](#ref-5). Recurrence plots over all 7,388 unique studies (any signal): 16 records, none an image of articulator trajectories fed to a speech-content decoder; closest, Markov-transition-field images and recurrence-quantification features of EEG. Usual design: no landmark input, 89 of 95 (confirmed per-study labels). Read in full: [[10]](#ref-10), [[3]](#ref-3), [[6]](#ref-6), [[11]](#ref-11). Known-item recall of this run 0.86 (6 of 7; the 2020 lip-graph system lies outside the LRW population); earlier run of the topic table 1.0.

**M12, topic lrw-word-accuracy.** Population: 155 unique studies (pattern match), 6,960 slot-filled; prior 92 included. Inclusion rule: the design compared is the reference set of an LRW / LRW-1000 results table (best earlier results under the same word-boundary, extra-data and audio-supervision condition; reported versus estimated values). Usual design: one top-1 value per system, no repeated-run statistic, 145 of 155 (pattern match, all years). Read in full: [[2]](#ref-2), [[4]](#ref-4), [[3]](#ref-3), [[6]](#ref-6). Known-item recall 0.75 (3 of 4 LRW comparators the target cites; LipFormer reports no LRW result).

## References

Numbered by first citation. BibTeX in the same order and keys: [mvib-lip-multi-view-information-bottleneck-for-visual-speech-recognition-via-time-series-modeling.bib](mvib-lip-multi-view-information-bottleneck-for-visual-speech-recognition-via-time-series-modeling.bib).

1. <a id="ref-1"></a>Li, Y., Sun, H., Cai, J., Wu, J. “MVIB-Lip: Multi-View Information Bottleneck for Visual Speech Recognition via Time Series Modeling.” *Entropy*, 2025, 27(11), 1121. doi:[10.3390/e27111121](https://doi.org/10.3390/e27111121). Target. [wiki: doi-10.3390-e27111121](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-e27111121/article.md) [wiki: entropy-27-01121-mviblip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/entropy-27-01121-mviblip/article.md) [wiki: entropy-27-1121-mvib](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/entropy-27-1121-mvib/article.md) [wiki: pmc-12651204-mviblip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12651204-mviblip/article.md)
2. <a id="ref-2"></a>Ma, P., Wang, Y., Petridis, S., Shen, J., Pantic, M. “Training Strategies for Improved Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 8472-8476. doi:[10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706). arXiv:[2209.01383](https://arxiv.org/abs/2209.01383). Prior; 90.4% on LRW without word boundaries, single model trained from scratch on LRW. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/training-strategies-for-improved-lip-reading) [wiki: arxiv-2209.01383](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01383/article.md)
3. <a id="ref-3"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Prior; audio-token targets in training; 93.2% on LRW without word boundaries over three seeds; landmark point-cloud model 75.1% (Table 2). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: in24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-syncvsr/article.md) [wiki: isca-ahn24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24_interspeech/article.md)
4. <a id="ref-4"></a>Ma, P., Martinez, B., Petridis, S., Pantic, M. “Towards Practical Lipreading with Distilled and Efficient Models.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7608-7612. doi:[10.1109/ICASSP39728.2021.9415063](https://doi.org/10.1109/ICASSP39728.2021.9415063). arXiv:[2007.06504](https://arxiv.org/abs/2007.06504). Prior; 45.3% on LRW-1000 with a single model and no external data. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-practical-lipreading-with-distilled-and-efficient-models) [wiki: arxiv-2007.06504](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2007.06504/article.md)
5. <a id="ref-5"></a>Sheng, C., Liu, L., Deng, W., Bai, L., Liu, Z., Lao, S., et al. “Importance-Aware Information Bottleneck Learning Paradigm for Lip Reading.” *IEEE Transactions on Multimedia*, 2023, 25, 6563-6574. doi:[10.1109/TMM.2022.3210761](https://doi.org/10.1109/TMM.2022.3210761). Prior; information-bottleneck learning with a variational temporal mask, evaluated on LRW and LRW-1000.
6. <a id="ref-6"></a>Xue, F., Li, Y., Liu, D., Xie, Y., Wu, L., Hong, R. “LipFormer: Learning to Lipread Unseen Speakers Based on Visual-Landmark Transformers.” *IEEE Transactions on Circuits and Systems for Video Technology*, 2023, 33(9), 4507-4517. doi:[10.1109/TCSVT.2023.3282224](https://doi.org/10.1109/TCSVT.2023.3282224). arXiv:[2302.02141](https://arxiv.org/abs/2302.02141). Prior; landmark stream beside a lip-motion stream; CMLR and GRID experiments. [wiki: arxiv-2302.02141](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.02141/article.md)
7. <a id="ref-7"></a>Liu, H., Chen, Z., Yang, B. “Lip Graph Assisted Audio-Visual Speech Recognition Using Bidirectional Synchronous Fusion.” *Proc. Interspeech 2020*, 2020, 3520-3524. doi:[10.21437/Interspeech.2020-3146](https://doi.org/10.21437/Interspeech.2020-3146). [wiki: isca-liu20r-lipgraph](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu20r-lipgraph/article.md) [wiki: isca-liu20r_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu20r_interspeech/article.md)
8. <a id="ref-8"></a>Daou, S., Ben-Hamadou, A., Rekik, A., Kallel, A. “Cross-Attention Fusion of Visual and Geometric Features for Large-Vocabulary Arabic Lipreading.” *Technologies*, 2025, 13(1), 26. doi:[10.3390/technologies13010026](https://doi.org/10.3390/technologies13010026). arXiv:[2402.11520](https://arxiv.org/abs/2402.11520). [wiki: arxiv-2402.11520](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.11520/article.md)
9. <a id="ref-9"></a>Sheng, C., Zhu, X., Xu, H., Pietikainen, M., Liu, L. “Adaptive Semantic-Spatio-Temporal Graph Convolutional Network for Lip Reading.” *IEEE Transactions on Multimedia*, 2022, 24, 3545-3557. doi:[10.1109/TMM.2021.3102433](https://doi.org/10.1109/TMM.2021.3102433). Prior; landmark graph alone and beside an appearance stream on LRW.
10. <a id="ref-10"></a>Pouthier, B., Pilati, L., Valenti, G., Bouveyron, C., Precioso, F. “Another Point of View on Visual Speech Recognition.” *Proc. Interspeech 2023*, 2023, 4089-4093. doi:[10.21437/Interspeech.2023-969](https://doi.org/10.21437/Interspeech.2023-969). Prior; landmark-only graph network on LRW. [wiki: isca-pouthier23-povvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-pouthier23-povvsr/article.md) [wiki: isca-pouthier23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-pouthier23_interspeech/article.md) [wiki: interspeech-2023-969-pov](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/interspeech-2023-969-pov/article.md)
11. <a id="ref-11"></a>Hoang, V. T., Dinh, N., Phuong, L. Q., Tran-Trung, K., Hong, H. D. T., Van, B. N., et al. “NestLipGNN: A Hierarchical Graph Neural Network Framework with Nested Multi-Granularity Learning for Robust Visual Speech Recognition.” *Computers, Materials & Continua*, 2026, 1-10. doi:[10.32604/cmc.2026.078089](https://doi.org/10.32604/cmc.2026.078089). Later; landmark graph beside pixels, 92.3 +- 0.2% on LRW over five runs. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/nestlipgnn-a-hierarchical-graph-neural-network-framework-with-nested-multi-granularity-learning-for) [wiki: cmc-nestlipgnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cmc-nestlipgnn/article.md)
