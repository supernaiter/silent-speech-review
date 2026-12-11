# A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms

Pamidi Eswar, A. C. Priya Ranjani, Tummapudi Sunil, Patchala Srinivas, Cherukuri Usha. International Journal of Computer Information Systems and Industrial Management Applications 18(6s), 2026. [DOI 10.70917/ijcisim-2026-2986](https://doi.org/10.70917/ijcisim-2026-2986)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | GRID read sentences | Public read-speech video corpora |  | ● Standard (No new recording.) |
| M02 Teacher signal | Character transcripts, CTC | Character or subword transcripts |  | ● Standard (As in LipNet.) |
| M03 Train / calibrate | GRID only, from scratch; flips and frame dropping | Training on the target corpus |  | ● Standard (As in the field.) |
| M04 Use-time act | Voiced speech, video only | Voiced speech video |  | ● Standard (As in the field.) |
| M05 Sensing | Grayscale 96x96 mouth crops | Mouth crops from face video |  | ● Standard (As in the field.) |
| M06 Decoding | 3D ResNet-18, pooled attention vector, Bi-GRU, CTC | No attention over time steps; of 42 prior GRID decoders | 28 of 42 | ● Standard (Attention in 12 prior recognizers; gain not isolated.) |
| M07 Runtime aids | Beam width 5, GRID trigram language model | Beam search with an n-gram language model, as in LipNet |  | ● Standard (LM data versus test sentences not stated.) |
| M08 Output | Sentence text | Text |  | ● Standard (As in the field.) |
| M09 Confirmation | None | None in offline studies |  | – Not applicable (Offline study.) |
| M10 Correction | None | None in offline studies |  | – Not applicable (Offline study.) |
| M11 Eval reference | GRID transcripts | Corpus transcripts |  | ● Standard (As in the field.) |
| M12 Evaluation | Own 28/2/3 speaker split, test speakers unnamed; five runs | WER on LipNet's held-out GRID speakers (strongest prior) |  | ▼ Behind (Uncited rows; shared-split priors left out.) |
| M13 Hardware & limits | 18 ms per sentence on GPU, 85 MB | Offline GPU inference |  | ● Standard (Per-sentence time and frame rate disagree.) |

</details>

## Verdict

The headline 3.0% word error rate (WER) on unseen GRID speakers, 1.8% with a trigram language model [[1]](#ref-1), is lower than the best earlier figure without adaptation to the test speakers, 5.059% on LipNet's held-out speakers 1, 2, 20 and 22 [[2]](#ref-2), which still stands today without adaptation, but it comes from three unnamed test speakers of the paper's own split, so it has no matched counterpart at publication or now. The one changed component, soft attention between a 3D ResNet-18 and a Bi-GRU with CTC (M06), is standard: 12 of 42 earlier GRID decoders already learn attention over video time steps in the recognizer, LCANet with a 3D-CNN, Bi-GRU and CTC stack and attention in a cascaded decoder [[3]](#ref-3) (Appendix). As written (Sec. 3.3, 3.4), it appends one clip-level vector to every frame, and its credited gain also swaps the recurrent unit. Evaluation (M12) is behind: the paper ranks itself against two uncited rows while two works it cites report error on the shared split [[2]](#ref-2), [[4]](#ref-4).

## Against the field, component by component

### M06 Processing: attention between the 3D front end and the Bi-GRU

**Usual approach:** 28 of 42 earlier GRID decoders, from HMM systems to LipNet's spatiotemporal convolutions, Bi-GRU and CTC [[5]](#ref-5), learn no weighting over time steps; the 3D-convolution-plus-ResNet front end comes from word-level work [[6]](#ref-6).

**State of the art:** The lowest unseen-speaker GRID WER without test-speaker adaptation, then and now, is 5.059% (2021) [[2]](#ref-2), from a multi-CNN front end without attention; LCANet (2018), the closest attention design, reports 3.0% WER on overlapped speakers [[3]](#ref-3).

WLAS's decoder uses attention to select the relevant period of the visual input [[7]](#ref-7), LCANet cascades attention with CTC over Bi-GRU states [[3]](#ref-3), and attention on the inputs of a recurrent back end was used on word-level data to "select important frames" [[8]](#ref-8). The paper's module is weaker: its score depends only on each encoder state, one softmax runs over the clip, and the pooled vector is concatenated with every frame (Sec. 3.3, 3.4), so frames enter the Bi-GRU unweighted and the "temporal filter" of Sec. 3.3 is not what the equations compute. It is not behind, because no matched result isolates it and it feeds the usual Bi-GRU-CTC decoder. Verdict: standard.

### M12 Evaluation: GRID split and the comparison table

**Usual approach:** The strongest earlier GRID decoders report WER on LipNet's held-out speakers 1, 2, 20 and 22 [[5]](#ref-5), also used by Jeon et al. [[2]](#ref-2) and by speaker-adaptive padding [[4]](#ref-4), both cited by the paper, and compare within that split. The paper calls its 28/2/3-speaker split "standard" (Sec. 5) without naming the test speakers.

**State of the art:** On LipNet's unseen split, 5.059% WER (2021) [[2]](#ref-2), against LipNet's 11.4% with a character language model [[5]](#ref-5) and 11.12% for the unadapted baseline of [[4]](#ref-4); with 5 minutes of labelled test-speaker video, 3.59% (2023) [[9]](#ref-9), a different condition; no [concurrent] or [later] GRID decoder in the Appendix population reports lower on that split without adaptation.

Three read earlier works meet the shared-split condition, Jeon et al. lowest, so the verdict is behind against the best comparable work. It undoes the conclusion that 3.0% is "better than 2D and 3D baselines" (Sec. 7): Table 2 holds only an unattributed "Baseline Model" (7.3%) and "Existing 3D Model" (4.1%) with no source or split, while the cited works with shared-split numbers are left out. Verdict: behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | GRID read sentences | Public read-speech video corpora | – | standard |
| M02 Training-only supervision | Character transcripts, CTC | Character or subword transcripts | – | standard |
| M03 Training and adaptation | GRID only, from scratch; flips and frame dropping | Training on the target corpus | – | standard |
| M04 Use-time action | Voiced speech, video only | Voiced speech video | – | standard |
| M05 Sensors | Grayscale 96x96 mouth crops | Mouth crops from face video | – | standard |
| M06 Processing and decoding | 3D ResNet-18, pooled attention vector, Bi-GRU, CTC | No attention over time steps; of 42 prior GRID decoders (28) | [[2]](#ref-2) 5.059% WER, GRID unseen speakers, no adaptation (2021) | standard |
| M07 Lexicon and LM | Beam width 5, GRID trigram language model | Beam search with an n-gram language model, as in LipNet | – | standard |
| M08 Output | Sentence text | Text | – | standard |
| M09 Confirmation | None | None in offline studies | – | not applicable |
| M10 Correction | None | None in offline studies | – | not applicable |
| M11 Reference construction | GRID transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | Own 28/2/3 speaker split, test speakers unnamed; five runs | WER on LipNet's held-out GRID speakers (strongest prior) | [[2]](#ref-2) 5.059% WER, unseen speakers 1, 2, 20, 22, no adaptation (2021) | behind |
| M13 Device and cost | 18 ms per sentence on GPU, 85 MB | Offline GPU inference | – | standard |

## Where the claims outrun the evidence

- The gain over the 3D ResNet-LSTM row is 1.1 points, 27% relative<!--calc-->, not the stated "2.7%" (Sec. 6.3), and that row also uses LSTM rather than Bi-GRU (Table 2), so it is not evidence for attention.
- The text describing Fig. 6.2 names "blue"/"due" and "place"/"play" (Sec. 6.3), two words outside GRID's fixed vocabulary [[5]](#ref-5), as is the demo output "A cat" (Sec. 6.4), so neither shows GRID test transcripts.
- Table 3 gives 18 ms per sentence and calls it 55 fps (Sec. 6.4); a GRID sentence has 75 frames, so 18 ms per sentence would be about 4,200 fps, while 55 fps means about 18 ms per frame<!--calc-->.
- The trigram model is trained on "the GRID Corpus transcripts" (Sec. 5.3.2) with no exclusion of test sentences; under GRID's fixed grammar the 3.0% to 1.8% drop shows a grammar prior, not that residual errors are "primarily due to decoding errors only" (Sec. 7). LipNet already decoded with a character 5-gram [[5]](#ref-5).
- The reference list gives wrong authors for speaker-adaptive padding and Hearing Lips [[4]](#ref-4), [[10]](#ref-10), a wrong volume and article number for Jeon et al. [[2]](#ref-2), and unrelated entries (References).

The authors themselves note that only GRID, with its constrained vocabulary, was tested, and plan LRS2 and LRS3 (Sec. 7).

## What the field needs next

- M12: WER on LipNet's held-out speakers beside [[2]](#ref-2) and [[5]](#ref-5), with and without the language model.
- M06: an ablation removing only the attention under the same Bi-GRU, and per-step attention or frame gating that can down-weight frames.
- M07: a language model trained on transcripts disjoint from the test sentences.

## Questions for the authors

- Which three speakers form the test set, and why is the 28/2/3 split called standard?
- What are the sources, splits and decoding of the Table 2 rows?
- Were the test sentences in the language-model training transcripts?

## Appendix: literature search

Target first public 2026-07 (IJCISIM 18(6s), issued 2026-07-08, online 2026-07-10); prior means first public before 2026-01, [concurrent] 2026-01 to 2027-01. One population serves both topics.

- Population: the 117 GRID records of the shared GRID-protocol topic table (records whose classified study text names optical-camera input, GRID and lip reading), merged by title, plus the GRID decoders the target cites. Every record received a decision: 42 prior GRID text decoders included, 11 [concurrent] or later (LinProVSR, LipCoordNet and 2026 records without a month), and the rest excluded (synthesis or enhancement without a text decoder, GRID used only for lip-to-speech synthesis, audio-only GRID results, an unnamed evaluation corpus, word-level or LRS-only studies, the Lombard GRID corpus, studies that only mention GRID, datasets, surveys and the target's two versions). Known-item recall over the GRID decoders the target cites that are in the collection (Jeon et al., speaker-adaptive padding): 1.0; its other references are not GRID decoders or are not in the collection under the cited titles.
- M06, grid-cmlr-lipreading-front-end-attention. Inclusion rule: the prior GRID decoders above, labelled by whether the recognizer learns weights over video time steps (frame attention or attention pooling before the sequence model, an attention or attention-CTC decoder over visual encoder states, or a self-attention temporal encoder); attention named only in related or future work does not count, and attention inside a video-to-speech stage whose output goes to an audio recognizer is counted separately. Topic-table counts: slot-filled 7,345 unique studies; keyword matches 104 unique GRID or CMLR studies; the topic table's own seed set gives known-item recall 0.875. Design labels over the 42 prior GRID decoders (confirmed): no learned attention over time steps 28, from HMM systems to 3D-CNN front ends; attention over time steps in the recognizer 12 (WLAS, LCANet, 3D-FPA, LipFormer, SimulLR, FastLR, the landmark-guided reader, SIFLip and four others); attention only in a video-to-speech stage 2 (LipSound, LipSound2). Read in full or at the matching passage: [[3]](#ref-3), [[7]](#ref-7), [[8]](#ref-8), [[6]](#ref-6), [[5]](#ref-5); state of the art: [[2]](#ref-2).
- M12, grid-sentence-lipreading-protocol. Inclusion rule: the same 42 prior GRID decoders; condition: error rate reported on LipNet's held-out speakers and compared within that split. No population count is given, because several prior decoders use their own random or single-speaker splits; the behind rule is met by three read prior studies on the shared split (LipNet, Jeon et al., speaker-adaptive padding), best Jeon et al. Topic-table counts: slot-filled 6,960 unique studies; keyword matches 93 unique GRID studies. Known-item recall 1.0, as above. Deciding studies read: [[5]](#ref-5), [[2]](#ref-2), [[4]](#ref-4); speaker-adapted result read at the matching passage: [[9]](#ref-9); attribution of Hearing Lips checked against [[10]](#ref-10).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Eswar, P., Priya Ranjani, A. C., Sunil, T., Srinivas, P., Usha, C. “A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms.” *International Journal of Computer Information Systems and Industrial Management Applications*, 2026, 18(6s), 782-796. doi:[10.70917/ijcisim-2026-2986](https://doi.org/10.70917/ijcisim-2026-2986). [wiki: ijcisim-2026-2986](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ijcisim-2026-2986/article.md) [wiki: ijcisim-2986-3dconv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ijcisim-2986-3dconv/article.md)
2. <a id="ref-2"></a>Jeon, S., Elsharkawy, A., Kim, M. S. “Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition.” *Sensors*, 2022, 22(1), 72. doi:[10.3390/s22010072](https://doi.org/10.3390/s22010072). Cited by the target as [11] with another volume and article number. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-architecture-based-on-multiple-convolutional-neural-networks) [wiki: pmc-8747278-multicnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-multicnn/article.md) [wiki: pmc-8747278-mcnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-mcnnlip/article.md) [wiki: doi-10.3390-s22010072](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22010072/article.md)
3. <a id="ref-3"></a>Xu, K., Li, D., Cassimatis, N., Wang, X. “LCANet: End-to-End Lipreading with Cascaded Attention-CTC.” *IEEE International Conference on Automatic Face and Gesture Recognition (FG)*, 2018, 548-555. doi:[10.1109/FG.2018.00088](https://doi.org/10.1109/FG.2018.00088). arXiv:[1803.04988](https://arxiv.org/abs/1803.04988). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lcanet-end-to-end-lipreading-with-cascaded-attention-ctc) [wiki: arxiv-1803.04988](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1803.04988/article.md)
4. <a id="ref-4"></a>Kim, M., Kim, H., Ro, Y. M. “Speaker-adaptive Lip Reading with User-dependent Padding.” *Computer Vision – ECCV 2022*, 2022. doi:[10.1007/978-3-031-20059-5_33](https://doi.org/10.1007/978-3-031-20059-5_33). arXiv:[2208.04498](https://arxiv.org/abs/2208.04498). Cited by the target as [15] under other author names. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-adaptive-lip-reading-with-user-dependent-padding) [wiki: arxiv-2208.04498](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.04498/article.md) [wiki: ecva-kim22-udp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ecva-kim22-udp/article.md)
5. <a id="ref-5"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
6. <a id="ref-6"></a>Stafylakis, T., Tzimiropoulos, G. “Combining Residual Networks with LSTMs for Lipreading.” *Proc. Interspeech 2017*, 2017. doi:[10.21437/Interspeech.2017-85](https://doi.org/10.21437/Interspeech.2017-85). arXiv:[1703.04105](https://arxiv.org/abs/1703.04105). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/combining-residual-networks-with-lstms-for-lipreading) [wiki: arxiv-1703.04105](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1703.04105/article.md) [wiki: isca-stafylakis17-resnetlstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17-resnetlstm/article.md) [wiki: isca-stafylakis17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17_interspeech/article.md) [wiki: isca-stafylakis17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17_lipread/article.md)
7. <a id="ref-7"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md)
8. <a id="ref-8"></a>Wang, C. “Multi-Grained Spatio-temporal Modeling for Lip-reading.” *British Machine Vision Conference (BMVC)*, 2019. arXiv:[1908.11618](https://arxiv.org/abs/1908.11618). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multi-grained-spatio-temporal-modeling-for-lip-reading) [wiki: arxiv-1908.11618](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.11618/article.md)
9. <a id="ref-9"></a>Luo, S., Yang, S., Shan, S., Chen, X. “Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading.” *British Machine Vision Conference (BMVC)*, 2023. arXiv:[2310.05058](https://arxiv.org/abs/2310.05058). [wiki: arxiv-2310.05058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.05058/article.md)
10. <a id="ref-10"></a>Zhao, Y., Xu, R., Wang, X., Hou, P., Tang, H., Song, M. “Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2020, 34(4). doi:[10.1609/aaai.v34i04.6174](https://doi.org/10.1609/aaai.v34i04.6174). arXiv:[1911.11502](https://arxiv.org/abs/1911.11502). Cited by the target as [20] under other author names and another arXiv number. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/hearing-lips-improving-lip-reading-by-distilling-speech-recognizers) [wiki: arxiv-1911.11502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.11502/article.md) [wiki: doi-10.1609-aaai.v34i04.6174](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v34i04.6174/article.md)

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
- [`components/M06/grid-cmlr-lipreading-front-end-attention.csv`](../../components/M06/grid-cmlr-lipreading-front-end-attention.csv): M06 topic "grid-cmlr-lipreading-front-end-attention", every candidate paper with its decision (7345 slot-filled, 104 pattern match, usual design in 36, 7 read in full)
- [`components/M12/grid-sentence-lipreading-protocol.csv`](../../components/M12/grid-sentence-lipreading-protocol.csv): M12 topic "grid-sentence-lipreading-protocol", every candidate paper with its decision (6960 slot-filled, 93 pattern match, usual design in 54, 5 read in full)


## More reviews in Lip & face video

- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Audio-Visual Fusion Model for Noise-Robust Speech Recognition](../attention-guided-audio-visual-fusion-model-for-noise-robust-speech-recognition/) (2026). Cannot be placed on any benchmark: the test corpus is unnamed. Read as LRS2, its 6.2% clean WER trails 4.2% (2021) and 1.4% (2024). Its two-way cross-attention fusion has earlier uses.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
