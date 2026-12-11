# Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition

Jeon, S., Elsharkawy, A., Kim, M. S. · Sensors 22(1), 72 · 2022 (online December 2021) · [doi:10.3390/s22010072](https://doi.org/10.3390/s22010072)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt GRID sentences | Overt speech |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Character transcripts; LipNet augmentation | Transcript labels |  | ● Standard (Word-clip use contradicts itself (Sec. 4.2, 4.3).) |
| M03 Train / calibrate | Scratch on GRID; no seeds | Supervised training |  | ● Standard (Validation set and selection rule unstated.) |
| M04 Use-time act | Overt speech video, whole clip | Overt speech video |  | ● Standard (Unchanged.) |
| M05 Sensing | RGB camera, 100x50 mouth crop | Mouth crop |  | ● Standard (Taken from LipNet.) |
| M06 Decoding | 3D conv, 3D DenseNet-121, three-branch concatenated 3D conv head; Bi-GRU, CTC | 3D convolution named by 14 of 29 GRID decoders before 2021-06 | 14 of 29 | ● Standard (D3D (2018) and two-branch fusion (2019) precede it; no spread reported; dropout and capacity confounds.) |
| M07 Runtime aids | Not stated | Grammar, lexicon or LM |  | ✕ Not reported (LM condition unstated beside an LM row in Table 2; the like-for-like LipNet row would be no-LM.) |
| M08 Output | Character transcript | Text |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | Mostly absent |  | – Not applicable (Offline.) |
| M10 Correction | None | Mostly absent |  | – Not applicable (Offline.) |
| M11 Eval reference | GRID transcripts; LipNet split; unseeded draw | Benchmark splits |  | ● Standard (Overlapped draw not released.) |
| M12 Evaluation | CER/WER; unseen and overlapped speakers; no spread | Overlapped split named by 18 of 29 GRID decoders before 2021-06 | 18 of 29 | ● Standard (No seeds; mixed-LM comparison table.) |
| M13 Hardware & limits | Parameters, epoch time; offline | Offline benchmark |  | ● Standard (Saving given as 10 M and 11.2 M.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes one component, the visual front end (M06): a 3D convolution and a 3D DenseNet-121 in series, then a head of three parallel 3D convolutions whose outputs are concatenated, before LipNet's Bi-GRU and CTC [[2]](#ref-2). It is standard: the first two stages repeat the D3D front end of 2018 [[3]](#ref-3), and parallel fusion of visual CNN branches dates from 2019 [[4]](#ref-4); neither lip-reading precedent is cited (Appendix). The evaluation (M12) follows the LipNet split and is standard. The gain of the new head over Model D is not isolated: no spread is reported, dropout is described only for the head, the head adds 12.1 M parameters<!--calc-->, and no validation or selection rule is stated. The 5.059% unseen-speaker WER is 1.171 points<!--calc--> below the best later result on the same split without target-speaker data [[5]](#ref-5) and is unreplicated; the 1.011% overlapped WER lies inside the later range.

## Against the field, component by component

### M06 Processing: stacked 3D CNN with a fused three-branch head

**Usual approach:** 14 of 29 GRID decoder studies first public before 2021-06 name 3D convolution (mentions included; Appendix); on reading, none uses a deep 3D front end on GRID (0) and none concatenates parallel visual CNN branches (0; Appendix). The paper stacks a 3D DenseNet-121 (Sec. 3.2) and three 64-channel 3D convolutions, concatenated to 192 channels (Sec. 3.3, 3.4).

**State of the art:** On the LipNet split, SIFLip (2025) [[5]](#ref-5) [later] reports 6.23 unseen and 0.79 overlapped with no target-speaker data (its table labels the column CER, its text WER); LSHUC (2023) [[6]](#ref-6) [later] reaches 9.59% unseen WER without adaptation and 6.99% with untranscribed target video. The paper's 5.059% unseen WER is 1.171 points<!--calc--> below SIFLip; its 1.011% overlapped WER is above SIFLip's 0.79.

As worded, the claimed first combination of the three networks (Sec. 5) has no precedent (Appendix), but its first two stages are D3D's design (3D convolution, 3D DenseNet, two bidirectional recurrent layers) at a shallower depth with a word classifier [[3]](#ref-3). Parallel visual branches came earlier: a 52-layer 3D-DenseNet and a ResNet-34 fused, 82.98% against 81.70% per branch on LRW [[4]](#ref-4). The authors credit multi-CNN fusion to image work (Sec. 3.3) and cite a DenseNet lip reader [[7]](#ref-7) and the GRID multi-scale pyramid attention of 3D-FPA [[8]](#ref-8), which turns feature levels into an attention mask, not concatenated branches. The new part is the head. Unseen WER falls from 10.286% (Model D) to 5.059% (Table 2), −50.8%<!--calc-->; overlapped from 8.529% to 1.011%, −88.1%<!--calc-->. No row has a single-branch head, a head without dropout, or a parameter-matched Model D (22.4 M against 34.5 M, Table 1), so fusion, regularisation and capacity are not separated. Verdict: standard; one corpus and no spread fall short of ahead.

### M12 Evaluation: GRID protocol and comparison table

**Usual approach:** Of the 29 prior GRID decoders, 18 name an overlapped-speaker split and 13 an unseen-speaker split; none names seeds or repeated runs (0) and 8 report variability or significance (Appendix). The paper uses LipNet's held-out speakers 1, 2, 20 and 22 and 255 sentences per speaker (Sec. 4.1).

**State of the art:** 6.23 unseen and 0.79 overlapped (2025) [[5]](#ref-5) [later]; 9.64% and 1.45% WER (2023) [[9]](#ref-9) [later].

The state-of-the-art claim (Sec. 4.6) rests on Table 2, which mixes LipNet with a character 5-gram model (4.800% overlapped) and without it (5.600%) [[2]](#ref-2), omits the no-model unseen row (13.6%), lists TVSR-Net at 90.900% where a later table gives 9.1% [[6]](#ref-6), and credits 3D-FPA to a survey. The paper's language-model condition is not stated (Sec. 3.5, 4.3). Against the strongest row, a [concurrent] TCN model at 6.200% unseen and 1.100% overlapped [[10]](#ref-10), the margins are 1.141 and 0.089 points<!--calc-->, with no spread. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training action | Overt GRID sentences | Overt speech | – | standard |
| M02 Supervision | Character transcripts; LipNet augmentation | Transcript labels | – | standard |
| M03 Training/adaptation | Scratch on GRID; no seeds | Supervised training | – | standard |
| M04 Use-time action | Overt speech video, whole clip | Overt speech video | – | standard |
| M05 Sensors | RGB camera, 100x50 mouth crop | Mouth crop | – | standard |
| M06 Decoding | 3D conv, 3D DenseNet-121, three-branch concatenated 3D conv head; Bi-GRU, CTC | 3D convolution: 14 of 29 GRID decoders before 2021-06 (14) | [[5]](#ref-5) 6.23 unseen, 0.79 overlapped, LipNet split; [[6]](#ref-6) 9.59% unseen | standard |
| M07 Lexicon/LM | Not stated | Grammar, lexicon or LM | – | not reported |
| M08 Output | Character transcript | Text | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference | GRID transcripts; LipNet split; unseeded draw | Benchmark splits | – | standard |
| M12 Evaluation | CER/WER; unseen and overlapped speakers; no spread | Overlapped split named: 18 of 29 GRID decoders before 2021-06 (18) | [[5]](#ref-5) 6.23 unseen, 0.79 overlapped; [[9]](#ref-9) 9.64%, 1.45% | standard |
| M13 Device/cost | Parameters, epoch time; offline | Offline benchmark | – | standard |

## Where the claims outrun the evidence

- The retrained baseline's 16.341% unseen WER matches other reproductions, 17.7% [[8]](#ref-8) and 17.5% [[9]](#ref-9); its 14.779% overlapped WER is three times LipNet's 4.800%<!--calc-->, unlike other reproductions, and the authors concede the shortfall (Sec. 4.3). The checkpoint rule is absent (Sec. 4.5).
- The Abstract's 11.282-point WER cut (Table 2) is against that baseline; against LipNet's published 11.4% it is 6.341 points<!--calc-->.
- Sec. 4.2 adds word clips for all models; Sec. 4.3 says they were not used, in wording that follows 3D-FPA's explanation of its own reproduction gap [[8]](#ref-8).
- Sec. 4.5 finds Model E's unseen train/validation gap larger than the baseline's, then calls it the lowest.
- Sec. 4.6 calls Model D's 6.055-point gain over the baseline<!--calc--> "no significant differences" with no test; the 5.227-point head gain<!--calc--> is untested too.
- The parameter saving is 10 M in Sec. 4.7 and 11.2 M in Sec. 5.

## What the field needs next

- M06: Model D plus a single-branch head with the same dropout and parameter count, over several seeds.
- M06: the head on D3D for LRW, against the baselines of [[3]](#ref-3), [[4]](#ref-4).
- M12: a seeded rerun of the 5.059% unseen result with fixed validation speakers, against the 6.23 of [[5]](#ref-5).

## Questions for the authors

- Which data selected the checkpoint, and how many runs were made?
- Did Models A to D use dropout?
- Was an external language model used in decoding, and with what beam width?
- Were individual-word clips used in training?
- Which random draw defines the 255 overlapped-speaker sentences?

## Appendix: literature search

- Setting for both topics: GRID lip-reading decoders (recognition or synthesis), the population of the published M12 GRID table: 87 unique studies after merging versions by real title and removing the target; dated at 2021-12 (first public, Sensors online December 2021): prior before 2021-06, [concurrent] 2021-06 to 2022-06. Prior: 38 keys, minus 9 exclusions (2 surveys, 1 dataset, 2 enhancement, 1 statistics study, 3 that only mention GRID) = 29 decoder studies; [concurrent] decoders 3; [later] 35; date unresolved 1. Counts are full-text pattern matches, mentions included, unless marked as on reading.
- M06, articulator-video-spatiotemporal-front-end (published table, appended). Inclusion rule: the published rule; for this review the 29 prior GRID decoders classified by 3D convolution, a deep 3D network and parallel or multi-stream branches, each match classified on reading; parallel branches count when separate CNN paths are concatenated or fused as features; word-level priors combining a 3D DenseNet with other CNNs read on any dataset. Ledger: 7,345 unique studies slot-filled; 1,342 pattern match (published). Prior: 3D convolution 14, deep 3D network 1 (an LRW experiment; 0 on GRID), parallel or multi-stream 9 (0 visual CNN branches on reading); multi-scale attention 1 ([[8]](#ref-8), cited by the target). Read: [[3]](#ref-3), [[4]](#ref-4) (prior, not cited by the target), [[8]](#ref-8) (prior); [[5]](#ref-5) (state of the art). Known-item recall 1.0 (published).
- M12, grid-sentence-lipreading-protocol (published table, appended). Inclusion rule: the published rule plus a seeds or repeated-runs regex, dated at 2021-06. Ledger: 6,960 unique studies slot-filled; 93 unique studies pattern match (published, target included). Prior: overlapped-speaker 18, unseen-speaker 13, variability or significance 8, seeds or repeated runs 0. Read: [[2]](#ref-2) (prior); [[5]](#ref-5), [[6]](#ref-6), [[9]](#ref-9) (state of the art). Strongest Table 2 row: [[10]](#ref-10) [concurrent]. Known-item recall 1.0 (published).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Jeon, S., Elsharkawy, A., Kim, M. S. “Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition.” *Sensors*, 2022, 22(1), 72. doi:[10.3390/s22010072](https://doi.org/10.3390/s22010072). Target. Version of record, published online 23 December 2021. [wiki: pmc-8747278-multicnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-multicnn/article.md) [wiki: pmc-8747278-mcnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-mcnnlip/article.md) [wiki: doi-10.3390-s22010072](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22010072/article.md)
2. <a id="ref-2"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior; the target's baseline and the source of its split and augmentation. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
3. <a id="ref-3"></a>Yang, S., Zhang, Y., Feng, D., Yang, M., Wang, C., Xiao, J., et al. “LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild.” *14th IEEE International Conference on Automatic Face and Gesture Recognition (FG 2019)*, 2019, 1-8. doi:[10.1109/FG.2019.8756582](https://doi.org/10.1109/FG.2019.8756582). arXiv:[1810.06990](https://arxiv.org/abs/1810.06990). Prior; D3D front end (3D convolution then 3D DenseNet) with a two-layer bidirectional recurrent back end; not cited by the target. [wiki: arxiv-1810.06990](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.06990/article.md)
4. <a id="ref-4"></a>Wang, C. “Multi-Grained Spatio-temporal Modeling for Lip-reading.” *British Machine Vision Conference (BMVC)*, 2019. doi:[10.48550/arXiv.1908.11618](https://doi.org/10.48550/arXiv.1908.11618). arXiv:[1908.11618](https://arxiv.org/abs/1908.11618). Prior; 3D-DenseNet and ResNet-34 branches in parallel, fused; not cited by the target. [wiki: arxiv-1908.11618](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.11618/article.md)
5. <a id="ref-5"></a>Li, Y., Xue, F., Li, S., Zhang, J., Yang, S., Guo, D., et al. “Learning Speaker-Invariant Visual Features for Lipreading.” *arXiv preprint*, 2025. arXiv:[2506.07572](https://arxiv.org/abs/2506.07572). GRID LipNet division, unseen and seen speakers, no target-speaker data; GRID column labelled CER, text names WER. [later] [wiki: arxiv-2506.07572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.07572/article.md)
6. <a id="ref-6"></a>Luo, S., Yang, S., Shan, S., Chen, X. “Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading.” *British Machine Vision Conference (BMVC 2023)*, 2023. arXiv:[2310.05058](https://arxiv.org/abs/2310.05058). GRID unseen speakers 1, 2, 20, 22: 9.59% WER without adaptation, 6.99% with untranscribed target video. [later] [wiki: bmvc23-separable-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/bmvc23-separable-vsr/article.md) [wiki: arxiv-2310.05058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.05058/article.md)
7. <a id="ref-7"></a>Chen, X., Du, J., Zhang, H. “Lipreading with DenseNet and resBi-LSTM.” *Signal, Image and Video Processing*, 2020, 14, 981-989. doi:[10.1007/s11760-019-01630-1](https://doi.org/10.1007/s11760-019-01630-1). Prior; DenseNet lip reader, the target's reference 10.
8. <a id="ref-8"></a>Xiao, J. “3D Feature Pyramid Attention Module for Robust Visual Speech Recognition.” *arXiv preprint*, 2018. arXiv:[1810.06178](https://arxiv.org/abs/1810.06178). Prior; multi-scale spatiotemporal pyramid attention inside LipNet on GRID; the target's reference 15. [wiki: arxiv-1810.06178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.06178/article.md)
9. <a id="ref-9"></a>Xue, F., Li, Y., Liu, D., Xie, Y., Wu, L., Hong, R. “LipFormer: Learning to Lipread Unseen Speakers Based on Visual-Landmark Transformers.” *IEEE Transactions on Circuits and Systems for Video Technology*, 2023, 33(9), 4507-4517. doi:[10.1109/TCSVT.2023.3282224](https://doi.org/10.1109/TCSVT.2023.3282224). arXiv:[2302.02141](https://arxiv.org/abs/2302.02141). GRID unseen and overlapped speakers on the LipNet split. [later] [wiki: arxiv-2302.02141](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.02141/article.md) [wiki: doi-10.1109-tcsvt.2023.3282224](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tcsvt.2023.3282224/article.md)
10. <a id="ref-10"></a>Zhang, T., He, L., Li, X., Feng, G. “Efficient End-to-End Sentence-Level Lipreading with Temporal Convolutional Networks.” *Applied Sciences*, 2021, 11(15), 6975. doi:[10.3390/app11156975](https://doi.org/10.3390/app11156975). The 3D-ResNet50-TCN-CTC row of the target's Table 2 (reference 47). [concurrent]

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
- [`components/M06/articulator-video-spatiotemporal-front-end.csv`](../../components/M06/articulator-video-spatiotemporal-front-end.csv): M06 topic "articulator-video-spatiotemporal-front-end", every candidate paper with its decision (7345 slot-filled, 1342 pattern match, usual design in 380, 5 read in full)
- [`components/M12/grid-sentence-lipreading-protocol.csv`](../../components/M12/grid-sentence-lipreading-protocol.csv): M12 topic "grid-sentence-lipreading-protocol", every candidate paper with its decision (6960 slot-filled, 93 pattern match, usual design in 54, 5 read in full)


## More reviews in Lip & face video

- [Decoding lip language using triboelectric sensors with deep learning](../decoding-lip-language-using-triboelectric-sensors-with-deep-learning/) (2022). Triboelectric mouth sensors and a prototype head are standard; a shuffled split with one described participant and no spread reported is behind.
- [Development and evaluation of a deep learning algorithm for German word recognition from lip movements](../development-and-evaluation-of-a-deep-learning-algorithm-for-german-word-recognition-from-lip-movements/) (2022). No shared benchmark: 87% on seen and 63% on unseen speakers for 18 German words on its own unreleased YouTube set. Seven earlier German lip readers existed, and the seen-speaker split is by clip.
- [Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading](../distinguishing-homophenes-using-multi-head-visual-audio-memory-for-lip-reading/) (2022). Audio memory and multi-head, multi-depth addressing are standard: the memory is the same group's ICCV design, head and depth gains are single LRW runs, and the LRW SOTA margin is 0.1.
- [FastLTS: Non-Autoregressive End-to-End Unconstrained Lip-to-Speech Synthesis](../fastlts-non-autoregressive-end-to-end-unconstrained-lip-to-speech-synthesis/) (2022). Parallel decoder, learned-feature GAN generator and transformer front end are standard; 9.14x mel speedup is real, but evaluation drops the STOI/ESTOI its Lip2Wav baseline reported.
- [Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction](../learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction/) (2022). Set the LRS3 lip-reading record in 2022 (26.9% WER; 32.5% with 30 h of labels against 33.6% from 31,000 h) through audio-visual masked pre-training; later methods reach 21.5% at the same budget.
- [Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition](../leveraging-unimodal-self-supervised-learning-for-multimodal-audio-visual-speech-recognition/) (2022). Unimodal self-supervised front ends were new to AVSR but stay standard: one test set, no spread. The AVSR gain is the audio pipeline's; the visual side lacks an ImageNet control.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
