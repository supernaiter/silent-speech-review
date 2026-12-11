# E-commerce video & content understanding via vision: a comprehensive study on lip reading and visual speech recognition for enhanced shopping experience

Hau Nguyen Trung, Vinh Truong Hoang, Nghia Dinh, Luu Quang Phuong, Ha Duong Thi Hong, Bay Nguyen Van, Thien Ho Huong. Scientific Reports, 2026. [doi:10.1038/s41598-026-62988-0](https://doi.org/10.1038/s41598-026-62988-0)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRS2, LRS3, GRID | Voiced-speech corpora |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Transcripts | Transcripts |  | ● Standard (Unchanged.) |
| M03 Train / calibrate | Three-stage fine-tuning reported; pre-training data not stated | Staged fine-tuning (lineage recipe) |  | ✕ Not reported (Pre-training data unnamed; Table 9 single-corpus rows give the headline values.) |
| M04 Use-time act | Voiced speech video, offline clips | Voiced speech |  | ● Standard (No live stream tested.) |
| M05 Sensing | 96x96 grayscale lip crop | Mouth crop |  | ● Standard (Lineage recipe.) |
| M06 Decoding | 3D conv + ResNet-18, 6-block Conformer, joint CTC/attention | Same design in the cited lineage |  | ● Standard (Auto-AVSR's design gave 33.0% LRS3 from 818 h [@ma2023autoavsr].) |
| M07 Runtime aids | E-commerce n-gram LM, 46,000-word closed vocabulary | Transformer LM on general text, subword units |  | ● Standard (Credited 1.3 points on BBC news; never tested on e-commerce speech.) |
| M08 Output | Word transcript; per-speaker subtitle streams | Transcript |  | ● Standard (Multi-speaker output not evaluated.) |
| M09 Confirmation | None evaluated | None |  | – Not applicable (Offline benchmark.) |
| M10 Correction | None | None |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | Corpus transcripts | Corpus transcripts |  | ● Standard (No e-commerce test set (authors' caveat).) |
| M12 Evaluation | Prior values misquoted; Auto-AVSR labelled audio-visual | Prior values quoted from their sources |  | ▼ Behind (Four of seven earlier rows misquoted or mislabelled; USR (cited) omitted.) |
| M13 Hardware & limits | RTF 0.35 on A100; 95.6M parameters | Offline benchmark |  | ● Standard (No streaming latency.) |

</details>

## Verdict

LiveVSR-Net's headline visual-only word error rates, 25.1% on LRS3 and 23.5% on LRS2 [[1]](#ref-1), were below the best when they appeared: earlier systems reached 12.8% on LRS3 with 100k h of non-public video [[2]](#ref-2), 16.9% with public data [[3]](#ref-3), and 19.1% (LRS3) and 14.6% (LRS2) with 3,448 h [[4]](#ref-4), and the [concurrent] USR 2.0 reports 17.6% and 12.6% [[5]](#ref-5). The claim to the best vision-only result (Sec. 5.3) holds only because Table 4 leaves out earlier results the authors cite, such as USR's 21.5% (LRS3) and 15.4% (LRS2) [[6]](#ref-6), and labels Auto-AVSR's 19.1% and 14.6% audio-visual, though both are visual-only [[4]](#ref-4). The encoder and decoder repeat Auto-AVSR's design, and the e-commerce language model is ordinary fusion that is not tested on e-commerce speech (Sec. 6.3); both are standard. Table 9's LRS3-only 25.1% would be 5.0 points below the best earlier LRS3-only result, GLip's 30.1% [[7]](#ref-7)<!--calc-->, with the architecture that gave Auto-AVSR 33.0% [[4]](#ref-4); nothing the paper describes accounts for that gap, and Sec. 3.6.3 describes a different, three-stage training, so the lead is not credited. Four of the seven earlier rows in Table 4 misquote or mislabel their sources [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10).

## Against the field, component by component

### M06 Processing: 3D convolution, ResNet-18, Conformer, joint CTC/attention

**Usual approach:** in the lineage the paper builds on (Sec. 1.4), a spatio-temporal convolution with ResNet-18, a Conformer and a Transformer decoder trained with joint CTC/attention [[4]](#ref-4), [[8]](#ref-8). LiveVSR-Net keeps this design (Secs. 3.3-3.5).

**State of the art:** 12.8% on LRS3 from a Conformer behind a linear front-end, 100k h of non-public video (2023) [[2]](#ref-2); 16.9% with public data (2023) [[3]](#ref-3).

The same design trained by Auto-AVSR on 818 h of LRW, LRS2 and LRS3 gave 27.9% on LRS2 and 33.0% on LRS3 [[4]](#ref-4). LiveVSR-Net is 4.4 and 7.9 points lower with 662 h of named labelled video plus unnamed pre-training data<!--calc-->, a gap its design changes do not explain. Verdict: standard.

### M07 Lexicon and language model: e-commerce vocabulary and n-gram model

**Usual approach:** the lineage fuses a Transformer language model trained on 166 million characters of general text, including LRS2 and LRS3 transcripts [[4]](#ref-4), [[8]](#ref-8); Auto-AVSR emits 5,000 subword units. LiveVSR-Net uses an n-gram model on 10 million e-commerce tokens and a closed 46,000-word output vocabulary (Secs. 1.2, 3.6).

**State of the art:** 12.8% on LRS3 with no external language model and non-public data (2023) [[2]](#ref-2); with public data, 17.6% without one ([concurrent], 2026) [[5]](#ref-5) and 16.9% with one [[3]](#ref-3).

On BBC news the e-commerce model is credited with 1.3 points and beats a "general LM" by 0.6 (Table 8). A product-talk model beating general text on news points to a weak general model or to overlap with the e-commerce corpus, whose source is not stated (Sec. 3.6.2); stage 3 fine-tunes on clips filtered for e-commerce transcripts (Sec. 3.6.3). The closed word list leaves no way to output a new brand name, and the authors attribute 18% of errors to out-of-vocabulary terms (Sec. 5.9). Verdict: standard.

### M12 Evaluation: the benchmark comparison

**Usual approach:** comparison tables quote each earlier system's visual-only error as its source reports it, with training hours, as Auto-AVSR, Ma et al. and SyncVSR do [[4]](#ref-4), [[8]](#ref-8), [[11]](#ref-11).

**State of the art:** 12.8% on LRS3 (2023) [[2]](#ref-2); [concurrent] 17.6% on LRS3 and 12.6% on LRS2 [[5]](#ref-5).

Of eight earlier studies with visual-only LRS3 results confirmed at source, four are below 25.1%: 12.8%, 16.9%, 19.1% and 21.5% (Appendix). Table 4 omits three and labels Auto-AVSR audio-visual, and Sec. 5.6 credits Auto-AVSR's robustness to "the audio modality", which its visual-only model lacks. The Ma et al. row (26.1%, 32.3%, 1.2% on GRID) matches nothing in that paper [[8]](#ref-8), AV-HuBERT's two LRS3 values appear as its LRS2 and LRS3 results [[9]](#ref-9), and Conformer-VSR's 32.4% and 34.1% differ from the 37.9% and 43.3% reported [[10]](#ref-10). This undoes the conclusions that LiveVSR-Net is "the best result among vision-only methods" on LRS2 and beats all vision-only baselines on LRS3 (Sec. 5.3). Verdict: behind; Auto-AVSR, Ma et al. and SyncVSR quote earlier values as reported, and the target misquotes or mislabels four of its seven earlier rows.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS2, LRS3, GRID | Voiced-speech corpora | – | standard |
| M02 Training-only supervision | Transcripts | Transcripts | – | standard |
| M03 Training and adaptation | Three-stage fine-tuning reported; pre-training data not stated | Staged fine-tuning (lineage recipe) | – | not reported |
| M04 Use-time action | Voiced speech video, offline clips | Voiced speech | – | standard |
| M05 Sensors | 96x96 grayscale lip crop | Mouth crop | – | standard |
| M06 Processing and decoding | 3D conv + ResNet-18, 6-block Conformer, joint CTC/attention | Same design in the cited lineage | 12.8% LRS3 WER, 100k h non-public [[2]](#ref-2) | standard |
| M07 Lexicon and LM | E-commerce n-gram LM, 46,000-word closed vocabulary | Transformer LM on general text, subword units | 12.8% LRS3 WER without external LM, non-public data [[2]](#ref-2) | standard |
| M08 Output | Word transcript; per-speaker subtitle streams | Transcript | – | standard |
| M09 Confirmation | None evaluated | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Corpus transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | Prior values misquoted; Auto-AVSR labelled audio-visual | Prior values quoted from their sources | – | behind |
| M13 Device and cost | RTF 0.35 on A100; 95.6M parameters | Offline benchmark | – | standard |

## Where the claims outrun the evidence

- No livestream video is tested (authors' caveat, Sec. 6.3), yet the conclusion claims production readiness. The Sec. 1.2 targets (latency under 500 ms, word accuracy above 85% on e-commerce vocabulary) are not measured; 23.5% WER is 76.5% word accuracy<!--calc-->.
- Sec. 3.6.3 trains on LRS3, then LRS2, then filtered data, but Table 9's single-corpus rows reproduce the headline values (LRS2 only 23.5%, LRS3 only 25.1%, GRID only 0.9%), while joint training gives 22.8% and 24.6%. The "pre-training" worth 11.7 points (Table 8) uses unnamed data.
- "Real-time" is a real-time factor of 0.35 on whole A100 clips, defined against "audio" duration (Sec. 5.1.3); gap filling uses the next frame (Sec. 3.2.3).

## What the field needs next

- M11: an annotated livestream test set, the authors' stated priority (Sec. 6.3).
- M12: released code reproducing the single-corpus LRS3 result.

## Questions for the authors

- Which model produces Table 4: the three-stage model of Sec. 3.6.3 or the single-corpus models of Table 9?
- What data does the pre-training ablated in Table 8 use?
- Which baseline rows in Table 4 did you run, and where do the others come from?

## Appendix: literature search

Target first public 2026-07 (online 2026-07-25); other works dated by first arXiv version. Bins: prior before 2026-01, [concurrent] 2026-01 to 2027-01, [later] after; versions merged by real title. Known-item seeds: five decoders the target cites (Auto-AVSR, AV-HuBERT, Ma et al., USR, Kim et al. 2024).

- M06, topic sentence-lipreading-encoder-architecture (topic table, appended). Inclusion rule: sentence-level lip-reading decoders classified by temporal encoder; the deciding prior is the encoder of the target's cited lineage (spatio-temporal convolution with ResNet-18, Conformer, joint CTC/attention). Counts: slot-filled 7,345 unique studies; keyword matches 633 unique studies (main text). Known-item recall 1.0 (five of five); the table's earlier six-seed run gave 0.83. Read: [[4]](#ref-4).
- M07, topic use-time-language-model-visual-speech (topic table, appended). Inclusion rule: sentence-level lip-reading decoders classified by the use-time language information they name; a domain-specific language model tested on its own domain counts as the same design. Counts: slot-filled 119 unique studies; keyword matches 633 unique studies (main text). Known-item recall 1.0. Read: [[4]](#ref-4), [[8]](#ref-8), [[5]](#ref-5).
- M12, topic lrs3-visual-only-wer (topic table, appended). Inclusion rule: visual-only WER on the LRS3 test set, any training regime; earlier results confirmed at their source passage and classified below or above 25.1%; values the target quotes for earlier systems checked against those sources. Counts: slot-filled 6,960 unique studies; keyword matches 258 unique studies. Earlier studies confirmed at source: 8; below 25.1%: 12.8% [[2]](#ref-2), 16.9% [[3]](#ref-3), 19.1% [[4]](#ref-4), 21.5% [[6]](#ref-6); above: 26.9% [[9]](#ref-9), 30.1% LRS3 only [[7]](#ref-7), 31.2% LRS3 only [[11]](#ref-11), 31.5% [[8]](#ref-8); [concurrent] 17.6% [[5]](#ref-5). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Trung, H. N., Hoang, V. T., Dinh, N., Phuong, L. Q., Hong, H. D. T., Van, B. N., et al. “E-commerce video & content understanding via vision: a comprehensive study on lip reading and visual speech recognition for enhanced shopping experience.” *Scientific Reports*, 2026. doi:[10.1038/s41598-026-62988-0](https://doi.org/10.1038/s41598-026-62988-0). Target. [wiki: doi-10.1038-s41598-026-62988-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-026-62988-0/article.md) [wiki: scirep-62988-livevsr-net](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/scirep-62988-livevsr-net/article.md)
2. <a id="ref-2"></a>Chang, O., Liao, H., Serdyuk, D., Shah, A., Siohan, O. “Conformer is All You Need for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10136-10140. doi:[10.1109/ICASSP48485.2024.10446532](https://doi.org/10.1109/ICASSP48485.2024.10446532). arXiv:[2302.10915](https://arxiv.org/abs/2302.10915). Prior; best LRS3 visual-only result, non-public data. [wiki: arxiv-2302.10915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.10915/article.md)
3. <a id="ref-3"></a>Liu, X., Lakomkin, E., Vougioukas, K., Ma, P., Chen, H., Xie, R., et al. “SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023. doi:[10.1109/CVPR52729.2023.01803](https://doi.org/10.1109/CVPR52729.2023.01803). arXiv:[2303.17200](https://arxiv.org/abs/2303.17200). Prior; best public-data LRS3 visual-only result. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/synthvsr-scaling-up-visual-speech-recognition-with-synthetic-supervision) [wiki: arxiv-2303.17200](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.17200/article.md) [wiki: cvf23-liu_synthvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-liu_synthvsr/article.md)
4. <a id="ref-4"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). Prior; same architecture; visual-only 19.1% LRS3 and 14.6% LRS2. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
5. <a id="ref-5"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. doi:[10.48550/arXiv.2602.19316](https://doi.org/10.48550/arXiv.2602.19316). arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/pay-attention-to-ctc-fast-and-robust-pseudo-labelling-for-unified-speech-recognition) [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
6. <a id="ref-6"></a>Haliassos, A., Mira, R., Chen, H., Landgraf, Z., Petridis, S., Pantic, M. “Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. doi:[10.48550/arXiv.2411.02256](https://doi.org/10.48550/arXiv.2411.02256). arXiv:[2411.02256](https://arxiv.org/abs/2411.02256). Prior; cited by the target (ref. 24), omitted from its Table 4. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unified-speech-recognition-a-single-model-for-auditory-visual-and-audiovisual-inputs) [wiki: arxiv-2411.02256](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.02256/article.md)
7. <a id="ref-7"></a>Wang, T., Yang, S., Shan, S., Chen, X. “GLip: A Global-Local Integrated Progressive Framework for Robust Visual Speech Recognition.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2509.16031](https://doi.org/10.48550/arXiv.2509.16031). arXiv:[2509.16031](https://arxiv.org/abs/2509.16031). Prior; best earlier single-corpus LRS2 and LRS3 results. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/glip-a-global-local-integrated-progressive-framework-for-robust-visual-speech-recognition) [wiki: arxiv-2509-16031-glip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509-16031-glip/article.md) [wiki: arxiv-2509.16031](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.16031/article.md)
8. <a id="ref-8"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Prior; the target's main vision-only baseline; ten runs. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)
9. <a id="ref-9"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. doi:[10.48550/arXiv.2201.02184](https://doi.org/10.48550/arXiv.2201.02184). arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). Prior; LRS3 results only. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
10. <a id="ref-10"></a>Ma, P., Petridis, S., Pantic, M. “End-to-End Audio-Visual Speech Recognition with Conformers.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7613-7617. doi:[10.1109/ICASSP39728.2021.9414567](https://doi.org/10.1109/ICASSP39728.2021.9414567). arXiv:[2102.06657](https://arxiv.org/abs/2102.06657). Prior; the target's Conformer-VSR row (ref. 18). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-with-conformers) [wiki: arxiv-2102.06657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.06657/article.md)
11. <a id="ref-11"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Prior; single-corpus results, three runs. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: in24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-syncvsr/article.md) [wiki: isca-ahn24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24_interspeech/article.md)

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
- [`components/M06/sentence-lipreading-encoder-architecture.csv`](../../components/M06/sentence-lipreading-encoder-architecture.csv): M06 topic "sentence-lipreading-encoder-architecture", every candidate paper with its decision (7345 slot-filled, 633 pattern match, usual design in 233, 6 read in full)
- [`components/M07/use-time-language-model-visual-speech.csv`](../../components/M07/use-time-language-model-visual-speech.csv): M07 topic "use-time-language-model-visual-speech", every candidate paper with its decision (119 slot-filled, 633 pattern match, usual design in 143, 4 read in full)
- [`components/M12/lrs3-visual-only-wer.csv`](../../components/M12/lrs3-visual-only-wer.csv): M12 topic "lrs3-visual-only-wer", every candidate paper with its decision (6960 slot-filled, 258 pattern match, usual design in 18, 1 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
