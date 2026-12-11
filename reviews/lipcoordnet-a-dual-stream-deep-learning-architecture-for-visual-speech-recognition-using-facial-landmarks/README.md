# LIPCOORDNET: A Dual-Stream Deep Learning Architecture for Visual Speech Recognition Using Facial Landmarks

Wissem Karous, Hanen Lajnef, Tehani Dammak. Malaysian Journal of Computer Science 38(4), 2026. [DOI 10.22452/mjcs.vol38no4.4](https://doi.org/10.22452/mjcs.vol38no4.4)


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
| M03 Train / calibrate | 1,000 GRID videos; initialised from the baseline | Training on the target corpus |  | ● Standard (Differs between compared models.) |
| M04 Use-time act | Voiced speech, video only | Voiced speech video |  | ● Standard (As in the field.) |
| M05 Sensing | Grayscale lip crops plus dlib lip points | Mouth crops from face video |  | ● Standard (As in the field.) |
| M06 Decoding | Lip-point Bi-GRU plus 3D-CNN video stream, CTC | Pixel-only front end; of 47 prior GRID decoders | 42 of 47 | ● Standard (Fused in 3 prior decoders; gain confounded (Table 2).) |
| M07 Runtime aids | CTC; search and language model not stated | Greedy or beam CTC, with or without a language model |  | ✕ Not reported (Bears on every compared number.) |
| M08 Output | Sentence text | Text |  | ● Standard (As in the field.) |
| M09 Confirmation | None | None in offline studies |  | – Not applicable (Offline study.) |
| M10 Correction | None | None in offline studies |  | – Not applicable (Offline study.) |
| M11 Eval reference | GRID transcripts | Corpus transcripts |  | ● Standard (As in the field.) |
| M12 Evaluation | Own 1,000/202/240 split; five seeds | WER on a shared GRID split |  | ▼ Behind (At least 3 read priors meet it; CFLip lowest WER.) |
| M13 Hardware & limits | 287 ms per video on GPU | Offline GPU inference |  | ● Standard (Authors: live use needs optimisation.) |

</details>

## Verdict

The 1.7% GRID word error rate (WER) of LipCoordNet [[1]](#ref-1) was not the best result when it appeared in 2026: on the overlapped-speaker protocol of the rows it claims to beat, CFLip [[2]](#ref-2) had reached 1.01% and LipFormer [[3]](#ref-3) 1.45%, so the lowest-error claim fails on that protocol and has no matched support under the paper's own speaker-disjoint split, then and today. The one component it changes, a GRU over lip-landmark coordinates concatenated with a 3D-CNN video stream (M06), is standard: 3 of 47 earlier GRID decoders already fused landmark or shape coordinates with pixels (Appendix). Its WER, character error rate and validation loss equal, at the paper's reported precision, those of a public LipCoordNet model released in December 2023 [[4]](#ref-4) and labelled there as overlapped-speaker validation results, whereas the paper claims a speaker-disjoint split (Table 1) and does not cite the release. Evaluation (M12) is behind: the paper ranks an unshared split against rows from other protocols and datasets (Tables 3 and 4).

## Against the field, component by component

### M06 Processing: landmark-coordinate stream beside the video stream

**Usual approach:** 42 of 47 earlier GRID decoders use pixels only, with landmarks at most for cropping, as LipNet [[5]](#ref-5) and LCANet [[6]](#ref-6) do (Appendix). LipCoordNet adds a bidirectional GRU over dlib lip points 49–67, concatenated with the video features before a CTC output layer (Fig. 6).

**State of the art:** The best landmark-plus-pixel GRID system read is LipFormer (2023) [[3]](#ref-3), 1.45% WER on overlapped and 9.64% on unseen speakers (Table V); LipCoordNet's 1.7% is 17% higher<!--calc-->, and no [concurrent] landmark system reports lower (Appendix).

LipFormer joins a 3D-CNN lip stream with a landmark stream [[3]](#ref-3), and Wu et al. feed lip-landmark coordinate differences beside landmark-centred patches, reaching 1.83% WER on overlapped speakers; neither is among the paper's 66 references<!--calc-->. Wu et al. [[7]](#ref-7) already combine 3D convolution, a landmark stream and hybrid CTC/attention, which contradicts the paper's claim that no prior work joined the three at sentence level (Appendix); LipFormer has both streams with sequence-to-sequence decoding, and the paper's two cited precedents [[8]](#ref-8), [[9]](#ref-9) use landmarks only to crop.

The 76.1% WER reduction credited to landmarks does not survive Table 2: against the 7.1% baseline, LipCoordNet also swaps LSTM for GRU, lowers the learning rate from 0.0001 to 2×10⁻⁵, raises the batch from 2 to 8, starts from the trained baseline and is tested on 240 rather than 220 videos. Verdict: standard.

### M12 Evaluation: GRID split and the comparison table

**Usual approach:** Earlier GRID decoders report error on a shared split, overlapped speakers or held-out speakers 1, 2, 20 and 22, and compare within it, as LipNet [[5]](#ref-5), LipFormer [[3]](#ref-3) and Wu et al. [[7]](#ref-7) do; LipCoordNet uses its own split with unlisted "disjoint" speakers (Table 1).

**State of the art:** On overlapped speakers, CFLip's 1.01% WER (2025) [[2]](#ref-2), LipFormer's 1.45% (2023) [[3]](#ref-3) and SIFLip's 0.79 (2025, labelled CER) [[10]](#ref-10) were below 1.7% before this paper; [concurrent] LinProVSR reports 0.99% WER in the same table [[11]](#ref-11). On unseen speakers the best earlier figure is 6.23 (SIFLip, labelled CER).

At least three of the 47 earlier GRID decoders meet this condition (LipNet, LipFormer, Wu et al., read), with CFLip lowest, so the verdict is behind against the best comparable work; it undoes the paper's lowest-error conclusion (Sec. 5.1). Read as unseen-speaker, 1.7% would cut SIFLip's 6.23 (labelled CER) by 73% from 1,000 training videos<!--calc-->, unexplained; read as overlapped-speaker, as the release labels the same values on 7,187 validation videos from its 24 training speakers<!--calc-->, it trails CFLip and LipFormer. The compared rows are also wrong: the "LipNet" row (2.0/5.6) is LipNet's no-language-model baseline, the pair the release lists as "Original", not LipNet's 1.9/4.8 [[5]](#ref-5); the Afouras et al. GRID row is "estimated" for an LRS2-only study [[12]](#ref-12); Ma et al.'s 2.3% is an audio-only and audio-visual LRS3 figure (visual-only 43.3%) [[13]](#ref-13). Verdict: behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | GRID read sentences | Public read-speech video corpora | – | standard |
| M02 Training-only supervision | Character transcripts, CTC | Character or subword transcripts | – | standard |
| M03 Training and adaptation | 1,000 GRID videos; initialised from the baseline | Training on the target corpus | – | standard |
| M04 Use-time action | Voiced speech, video only | Voiced speech video | – | standard |
| M05 Sensors | Grayscale lip crops plus dlib lip points | Mouth crops from face video | – | standard |
| M06 Processing and decoding | Lip-point Bi-GRU plus 3D-CNN video stream, CTC | Pixel-only front end; of 47 prior GRID decoders (42) | [[3]](#ref-3) 1.45% WER, GRID overlapped (2023) | standard |
| M07 Lexicon and LM | CTC; search and language model not stated | Greedy or beam CTC, with or without a language model | – | not reported |
| M08 Output | Sentence text | Text | – | standard |
| M09 Confirmation | None | None in offline studies | – | not applicable |
| M10 Correction | None | None in offline studies | – | not applicable |
| M11 Reference construction | GRID transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | Own 1,000/202/240 split; five seeds | WER on a shared GRID split | [[2]](#ref-2) 1.01% WER (2025); [[10]](#ref-10) 0.79 seen speakers (labelled CER) | behind |
| M13 Device and cost | 287 ms per video on GPU | Offline GPU inference | – | standard |

## Where the claims outrun the evidence

- The release checkpoint, named with the same loss, WER and CER (options.py), takes three-channel 128×64 input through 32/64/96-filter convolutions with batch 40 (model.py, options.py, README) [[4]](#ref-4); the paper reports the same figures for grayscale 46×140 input, 128/256/75 filters and batch 8 (Sec. 4, Table 2) without explaining the match.
- The abstract claims significance testing, but Sec. 5.2 gives no test; cross-validation, LSTM against GRU and fusion variants come without numbers; and the 95% interval for WER (1.66% to 1.82%) equals the mean plus or minus the stated spread; if that spread is a standard deviation, a t interval over five runs is about ±0.10 points<!--calc-->.

## What the field needs next

- M12: speaker lists and GRID WER on both shared splits with stated decoding.
- M06: a matched ablation with and without the coordinate stream on unseen speakers.

## Questions for the authors

- Which speakers form each set, and why does the baseline use 220 test videos (Table 2)?
- How does the paper relate to the December 2023 LipCoordNet release with the same WER, CER and loss?
- Is CTC decoding greedy or beam search, with a language model?

## Appendix: literature search

Target first public 2026-05 (journal issue 38(4), issued 2026-05-21, submitted 2025-12-17); prior means first public before 2025-11, [concurrent] 2025-11 to 2026-11. One population serves both topics.

- Population: the 117 GRID records of the shared GRID-protocol topic table (records whose classified study text names optical-camera input, GRID and lip reading), merged by title into 84 studies<!--calc-->, plus Margam et al. [[14]](#ref-14), a GRID decoder the target cites, and Lan et al. 2009 [[15]](#ref-15), a GRID decoder with an untitled record; both were missed by the keyword rule. Every topic-table record and both added studies received a decision: 61 GRID text decoders<!--calc--> included (47 prior, 6 [concurrent], 8 from 2026 with month not resolved, concurrent or later); 25 excluded (synthesis or enhancement without a text decoder, LRW or LRS only, datasets, surveys, analyses without a decoder, and the target's two versions). Known-item recall over the GRID decoders the target cites (LipNet, LCANet, Wand et al. 2016, WLAS, Margam et al.): 4 of 5 (0.8); Margam et al. was missed and added.
- M06, lip-landmark-geometric-stream. Inclusion rule: GRID sentence-level text decoders labelled by whether landmark coordinates or geometric lip features enter the recognizer next to the pixel stream; landmarks used only to crop or align do not count. Topic-table counts: slot-filled 7,345 unique studies; keyword matches 1,116 unique lip-reading, VSR or AVSR studies, of which 368 name a pixel-only front end (mention count, all years). Design labels over the 47 prior GRID decoders (confirmed): no landmark stream 42; landmark or shape coordinates fused with pixels 3 (Lan et al. 2009, AAM shape with appearance parameters [[15]](#ref-15); LipFormer [[3]](#ref-3); Wu et al. [[7]](#ref-7)); geometric features without a pixel stream 1; unclassified 1. [concurrent] or later: 1 landmark-plus-pixel study (NestLipGNN, LRW result). Outside the collection: the 2023 LipCoordNet release [[4]](#ref-4), same design; GUSLip (2024) [[16]](#ref-16), a visual and landmark two-stream sentence decoder (abstract); CFLip (2025) [[2]](#ref-2), GRID WER taken from LinProVSR Table 3. Read in full or at the matching passage: [[3]](#ref-3), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9).
- M12, grid-sentence-lipreading-protocol. Inclusion rule: the same 47 prior GRID decoders; condition: error rate reported on a named split shared with other studies and compared within it. Topic-table counts: slot-filled 6,960 unique studies; keyword matches 93 unique GRID studies. Known-item recall over the cited GRID decoders: 0.8, as above (the topic table's own seed set, which adds LipFormer, gives 1.0). Deciding studies read: [[5]](#ref-5), [[3]](#ref-3), [[7]](#ref-7); state of the art read at the matching passage: [[10]](#ref-10), [[11]](#ref-11); comparison rows checked: [[12]](#ref-12), [[13]](#ref-13).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Karous, W., Lajnef, H., Dammak, T. “LIPCOORDNET: A Dual-Stream Deep Learning Architecture for Visual Speech Recognition Using Facial Landmarks.” *Malaysian Journal of Computer Science*, 2026, 38(4), 354-369. doi:[10.22452/mjcs.vol38no4.4](https://doi.org/10.22452/mjcs.vol38no4.4). [wiki: doi-10.22452-mjcs.vol38no4.4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.22452-mjcs.vol38no4.4/article.md) [wiki: mjcs-38-4-lipcoordnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/mjcs-38-4-lipcoordnet/article.md)
2. <a id="ref-2"></a>Li, Y., Xue, F., Guo, D., Tang, S., Li, P., Li, S., et al. “CFLip: Generalizing Lipreading to Unseen Speakers by Learning Common Features.” *IEEE Transactions on Computational Social Systems*, 2025. doi:[10.1109/TCSS.2025.3586845](https://doi.org/10.1109/TCSS.2025.3586845). Early access 2025-08; GRID WER as listed in LinProVSR Table 3.
3. <a id="ref-3"></a>Xue, F., Li, Y., Liu, D., Xie, Y., Wu, L., Hong, R. “LipFormer: Learning to Lipread Unseen Speakers Based on Visual-Landmark Transformers.” *IEEE Transactions on Circuits and Systems for Video Technology*, 2023, 33(9), 4507-4517. doi:[10.1109/TCSVT.2023.3282224](https://doi.org/10.1109/TCSVT.2023.3282224). arXiv:[2302.02141](https://arxiv.org/abs/2302.02141). [wiki: arxiv-2302.02141](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.02141/article.md) [wiki: doi-10.1109-tcsvt.2023.3282224](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tcsvt.2023.3282224/article.md)
4. <a id="ref-4"></a>SilentSpeak “LipCoordNet: Enhanced Lip Reading with Landmark Coordinates (model release with code, README and checkpoint).” *Hugging Face model repository*, 2023. <https://huggingface.co/SilentSpeak/LipCoordNet> Public model release, December 2023; not cited by the target.
5. <a id="ref-5"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
6. <a id="ref-6"></a>Xu, K., Li, D., Cassimatis, N., Wang, X. “LCANet: End-to-End Lipreading with Cascaded Attention-CTC.” *IEEE International Conference on Automatic Face and Gesture Recognition (FG)*, 2018, 548-555. arXiv:[1803.04988](https://arxiv.org/abs/1803.04988). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lcanet-end-to-end-lipreading-with-cascaded-attention-ctc) [wiki: arxiv-1803.04988](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1803.04988/article.md)
7. <a id="ref-7"></a>Wu, L., Zhang, X., Zhang, Y., Zheng, C., Liu, T., Xie, L., et al. “Landmark-Guided Cross-Speaker Lip Reading with Mutual Information Regularization.” *arXiv preprint*, 2024. arXiv:[2403.16071](https://arxiv.org/abs/2403.16071). [wiki: arxiv-2403.16071](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.16071/article.md)
8. <a id="ref-8"></a>Lu, Y., Li, H. “Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory.” *Applied Sciences*, 2019, 9(8), 1599. doi:[10.3390/app9081599](https://doi.org/10.3390/app9081599). [wiki: doi-10.3390-app9081599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-app9081599/article.md)
9. <a id="ref-9"></a>Yang, S., Zhang, Y., Feng, D., Yang, M., Wang, C., Xiao, J., et al. “LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild.” *14th IEEE International Conference on Automatic Face & Gesture Recognition (FG 2019)*, 2019, 1-8. doi:[10.1109/FG.2019.8756582](https://doi.org/10.1109/FG.2019.8756582). arXiv:[1810.06990](https://arxiv.org/abs/1810.06990). [wiki: arxiv-1810.06990](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.06990/article.md)
10. <a id="ref-10"></a>Li, Y., Xue, F., Li, S., Zhang, J., Yang, S., Guo, D., et al. “Learning Speaker-Invariant Visual Features for Lipreading.” *arXiv preprint*, 2025. arXiv:[2506.07572](https://arxiv.org/abs/2506.07572). [wiki: arxiv-2506.07572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.07572/article.md)
11. <a id="ref-11"></a>Xue, F., Zhu, B., Jia, W., Li, S., Li, Y., Zhang, J., et al. “LinProVSR: Linguistics-Knowledge Guided Progressive Disambiguation Network for Visual Speech Recognition.” *Proceedings of the AAAI Conference on Artificial Intelligence (AAAI-26)*, 2026. doi:[10.1609/aaai.v40i14.38133](https://doi.org/10.1609/aaai.v40i14.38133). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/linprovsr-linguistics-knowledge-guided-progressive-disambiguation-network-for-visual-speech-recognition) [wiki: aaai-38133-linprovsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/aaai-38133-linprovsr/article.md)
12. <a id="ref-12"></a>Afouras, T., Chung, J. S., Zisserman, A. “Deep Lip Reading: a comparison of models and an online application.” *Proc. Interspeech 2018*, 2018. arXiv:[1806.06053](https://arxiv.org/abs/1806.06053). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-lip-reading-a-comparison-of-models-and-an-online-application) [wiki: arxiv-1806.06053](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1806.06053/article.md)
13. <a id="ref-13"></a>Ma, P., Petridis, S., Pantic, M. “End-to-End Audio-Visual Speech Recognition with Conformers.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7613-7617. doi:[10.1109/ICASSP39728.2021.9414567](https://doi.org/10.1109/ICASSP39728.2021.9414567). arXiv:[2102.06657](https://arxiv.org/abs/2102.06657). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-with-conformers) [wiki: arxiv-2102.06657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.06657/article.md)
14. <a id="ref-14"></a>Margam, D. K., Aralikatti, R., Sharma, T., Thanda, A., K, P. A., Roy, S., et al. “LipReading with 3D-2D-CNN BLSTM-HMM and word-CTC models.” *arXiv preprint*, 2019. arXiv:[1906.12170](https://arxiv.org/abs/1906.12170). [wiki: arxiv-1906.12170](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1906.12170/article.md)
15. <a id="ref-15"></a>Lan, Y., Harvey, R., Theobald, B., Ong, E., Bowden, R. “Comparing Visual Features for Lipreading.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP 2009)*, 2009. <https://www.isca-archive.org/avsp_2009/lan09_avsp.html> [wiki: isca-lan09_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lan09_avsp/article.md)
16. <a id="ref-16"></a>Li, Y., Xue, F., Wu, L., Xie, Y., Li, S. “Generalizing sentence-level lipreading to unseen speakers: a two-stream end-to-end approach.” *Multimedia Systems*, 2024. doi:[10.1007/s00530-023-01226-3](https://doi.org/10.1007/s00530-023-01226-3).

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
- [`components/M12/grid-sentence-lipreading-protocol.csv`](../../components/M12/grid-sentence-lipreading-protocol.csv): M12 topic "grid-sentence-lipreading-protocol", every candidate paper with its decision (6960 slot-filled, 93 pattern match, usual design in 54, 5 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
