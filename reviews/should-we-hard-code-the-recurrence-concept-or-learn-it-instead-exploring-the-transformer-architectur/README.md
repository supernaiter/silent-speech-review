# Should we Hard-Code the Recurrence Concept or Learn it Instead? Exploring the Transformer Architecture for Audio-Visual Speech Recognition

George Sterpu, Christian Saam, Naomi Harte. Interspeech 2020, pp. 3506-3509. [doi:10.21437/Interspeech.2020-2480](https://doi.org/10.21437/Interspeech.2020-2480) · [arXiv:2005.09297](https://arxiv.org/abs/2005.09297)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced broadcast speech video | Voiced video |  | ● Standard (LRS2, as in AVSR benchmark practice.) |
| M02 Teacher signal | Action-unit regression loss from the companion paper | Transcripts only |  | ● Standard (Taken from the [concurrent] same-group paper [@sterpu2020teach]; it carries every audio-visual gain here.) |
| M03 Train / calibrate | Four-stage cafeteria-noise curriculum, no pre-training | Supervised, noise-augmented |  | ● Standard (Recipe of the group's LSTM studies; no visual pre-training, unlike [@petridis2018hybrid] and [@afouras2018deep].) |
| M04 Use-time act | Noisy speech with lip video | Overt speech |  | ● Standard (Cafeteria noise at 10, 0 and -5 dB.) |
| M05 Sensing | Log-mel audio; 36x36 RGB lip crops | Mic plus camera |  | ● Standard (Low-resolution crops from OpenFace.) |
| M06 Decoding | Transformer encoders and decoder; one-block cross-modal Align stack | Recurrent sequence model; fusion by feature concatenation | 17 of 86 | ● Standard (Transformer AVSR on LRS2 existed in TM-seq2seq; the Align stack ports the authors' AV Align; no gain without the action-unit loss; the gain over the LSTM is confounded by a larger model.) |
| M07 Runtime aids | Decoding not described | Mixed: some LRS2 systems add an external LM |  | ✕ Not reported (Beam width and language model are not stated, though the closest comparators differ on them.) |
| M08 Output | Graphemes | Characters or subwords |  | ● Standard (Character output.) |
| M09 Confirmation | None | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | None | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRS2 test set | Benchmark splits |  | ● Standard (Number of test sentences after face-detection failures not stated.) |
| M12 Evaluation | One value per cell; no run spread | Stated SNRs, no run variability |  | ● Standard (Relative gains in the text use the wrong reference row; clean-speech differences are within the spread the companion paper found over five runs.) |
| M13 Hardware & limits | Audio Transformer 25 MB, AV 36 MB, audio LSTM 9.3 MB; no timing | Rarely reported |  | ● Standard (Speed claims rest on no measurement.) |

</details>

## Verdict

At publication the best system here reached 12.08% CER on clean LRS2 [[1]](#ref-1), more than three times the 3.6% CER reported 19 months earlier with a word-pretrained visual front end and an external language model [[2]](#ref-2), with audio-only baselines of 13.65% and 4.4%<!--calc-->; today a clean LRS2 audio-visual system reaches 1.3% WER [[3]](#ref-3) [later]; the paper improves only on its own group's LSTM (15.57%). The one changed component, the sequence model and fusion (M06), is standard: a Transformer audio-visual recogniser had already been trained on LRS2 [[4]](#ref-4), which the paper cites but never compares against, and the Align stack is the authors' AV Align [[5]](#ref-5) with residual instead of concatenation fusion (§2.1). As the authors report (§3.3), without the action-unit loss the audio-visual Transformer is level with the audio one (13.06% against 13.65% clean, 43.28% against 43.71% at -5 dB); the audio-visual gain appears only with the loss taken from the [concurrent] companion paper [[6]](#ref-6). The title question stays open: the audio Transformer is 25 MB against 9.3 MB for the audio LSTM, as the authors concede (§3.3), with no size-matched run and no timing. The relative gains of 7.5% and 26.6% quoted over the audio Transformer match the audio-visual Transformer row instead; against the audio model they are 11.5% and 27.4%<!--calc-->.

## Against the field, component by component

### M06 Processing: Transformer backbone and cross-modal Align stack

**Usual approach:** Of 86 earlier audio-visual recognisers (Appendix), 17 name a recurrent sequence model, 7 a temporal convolution and one a Transformer: TM-seq2seq, with one Transformer encoder per stream and separate decoder attention to each [[4]](#ref-4). For fusion, 56 of the 86 mention feature concatenation, and none puts cross-modal attention between the two encoders except AV Align [[5]](#ref-5), which earlier papers only cite or re-implement as a baseline (Appendix). The paper keeps AV Align's single audio-over-video attention (§2.1, §3.2) with Transformer layers and residual addition.

**State of the art:** on clean LRS2, USR 2.0 (2026) reaches 1.3% audio-visual WER without an external language model, from 656 h labelled and 2,649 h unlabelled video [[3]](#ref-3). At the paper's date the best LRS2 result was 3.6% CER [[2]](#ref-2) against the paper's 12.08%; today's leaders report WER, not the paper's metric.

The backbone switch was not new here: TM-seq2seq on LRS2 gave 9.4% audio-visual against 10.5% audio-only WER clean and 35.9% against 58.0% under 0 dB babble, without a language model [[4]](#ref-4): a Transformer that learned from video with no auxiliary loss, after visual pre-training and with babble injected in training. The finding that Transformers "suffer from the same visual convergence problems as the LSTM model" (Abstract) therefore holds for its own recipe (no visual pre-training described, 36x36 crops, one attention head), not for Transformers. Cross-modal Transformer attention also predates it outside speech recognition: the authors contrast their single Align block with MulT's attention at every layer (§2.1) [[7]](#ref-7). No earlier AVSR decoder combines cross-modal attention with a Transformer (Appendix), but this recombines the authors' own prior design [[5]](#ref-5) with cross-modal Transformer attention already in MulT [[7]](#ref-7), and the residual fusion is the Transformer default (§2.1); it is not a new design. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced broadcast speech video | Voiced video | – | standard |
| M02 Training-only supervision | Action-unit regression loss from the companion paper | Transcripts only | – | standard |
| M03 Training and adaptation | Four-stage cafeteria-noise curriculum, no pre-training | Supervised, noise-augmented | – | standard |
| M04 Use-time action | Noisy speech with lip video | Overt speech | – | standard |
| M05 Sensors | Log-mel audio; 36x36 RGB lip crops | Mic plus camera | – | standard |
| M06 Processing and decoding | Transformer encoders and decoder; one-block cross-modal Align stack | Recurrent sequence model (prior AVSR, 86) (17) | [[3]](#ref-3) (2026): 1.3% clean LRS2 AV WER (paper reports CER), no external LM, 656 h labelled + 2,649 h unlabelled | standard |
| M07 Lexicon and LM | Decoding not described | Mixed: some LRS2 systems add an external LM | – | not reported |
| M08 Output | Graphemes | Characters or subwords | – | standard |
| M09 Confirmation | None | Offline | – | not applicable |
| M10 Correction | None | Offline | – | not applicable |
| M11 Reference construction | LRS2 test set | Benchmark splits | – | standard |
| M12 Evaluation | One value per cell; no run spread | Stated SNRs, no run variability | – | standard |
| M13 Device and cost | Audio Transformer 25 MB, AV 36 MB, audio LSTM 9.3 MB; no timing | Rarely reported | – | standard |

## Where the claims outrun the evidence

- The text credits the AV Transformer + AU with 7.5% to 26.6% over "the Audio Transformer" (§3.3); these match the AV Transformer row of Table 2, and the gains over audio are 11.5% clean and 27.4% at -5 dB<!--calc-->.
- "Thus, the visual modality brings similar levels of relative improvements over the audio-only modality to both the Transformer and the LSTM" (§3.3): clean, 11.5% against 4.9% from the target's own Table 2, or 6.4% in the companion paper's text [[6]](#ref-6); at -5 dB, 27.4% against 30.8%<!--calc-->. Each Transformer cell is one value, while the companion paper's five LRS2 runs gave overlapping 95% confidence intervals in clean speech, as its authors state [[6]](#ref-6); the clean comparison is not established.
- The audio Transformer beats the audio LSTM by 16.7% relative (13.65% against 16.38%)<!--calc-->, but its file is 2.7 times larger<!--calc-->; the authors say so (§3.3, §4), yet the closing question on learning recurrence (§4) leans on this gap.
- "Faster computation speeds than LSTM on modern hardware" (§4) and the width and depth ablation (§3.2) come with no times, sizes or error rates.
- LRS2 is chosen to allow "comparison of results with more recent work" (§3.1), but Table 2 holds only the group's own systems; Petridis et al. had listed the LSTM AV Align at 14.1% against 14.3% audio-only CER on LRS2 [[2]](#ref-2).
- Decoding (beam, language model) is not described (§2-3), though the comparators differ on it [[2]](#ref-2).

## What the field needs next

- M06: size-matched LSTM and Transformer AV Align on one split, three or more seeds, with training and decoding time.
- M03 and M06: the audio-visual Transformer with word-level visual pre-training and babble injection [[4]](#ref-4), with and without the action-unit loss, to test whether the convergence problem is architectural.

## Questions for the authors

- Which Table 2 row is the reference for the 7.5% and 26.6% figures?
- How many runs stand behind each cell, and how was the checkpoint chosen?
- What beam width and language model, if any, were used at decoding?

## Appendix: literature search

- Shared population for both topics: lip-reading, VSR and AVSR decoders named in title or classification, non-decoders removed by title or on reading, versions merged, the three versions of the target excluded. Dated against 2020-05 (arXiv v1, 19 May 2020): prior before 2019-11, [concurrent] 2019-11 to 2020-11, [later] after 2020-11. 605 unique studies (prior 194, [concurrent] 28, [later] 381, date unresolved 2); AVSR subset 256 (prior 86, [concurrent] 9, [later] 161), 0 unclassified. Counts are main-text keyword matches (mention counts, upper bounds) unless marked on reading. Every AVSR or lip-reading decoder the target cites that is in the collection is in the population (refs. 2, 4, 15, 16, 17): known-item recall 1.0 (5 of 5). The target's other citations are audio-only ASR (refs. 11-13), emotion recognition (refs. 6, 7), toolkits and surveys, excluded from the count. Ref. 3 is AV Align [[5]](#ref-5); ref. 8 is a [concurrent] multimodal Transformer recogniser [[8]](#ref-8), counted below as [concurrent].
- M06, sentence-lipreading-encoder-architecture (topic table, appended). Inclusion rule: AVSR subset classified for recurrent (LSTM, BLSTM, GRU), Transformer, Conformer and temporal-convolution sequence models; the prior Transformer match read. M06 slot-filled for 7,345 unique studies; 633 keyword matches in the topic table, whose original run had known-item recall 0.83. Prior of 86: recurrent 17, temporal convolution 7, Transformer 1 (TM-seq2seq [[4]](#ref-4), read), Conformer 0; 67 name none of these<!--calc-->. [Concurrent] of 9: recurrent 8, Transformer 4 matches (the companion paper [[6]](#ref-6) only mentions it; its systems are LSTMs), temporal convolution 4; plus ref. 8, a Transformer. Read: [[4]](#ref-4), [[2]](#ref-2) (prior); [[3]](#ref-3) (state of the art).
- M06, avsr-stream-fusion-and-weighting (topic table, appended). Inclusion rule: AVSR subset classified for feature concatenation, cross-modal attention, and cross-modal attention together with a Transformer; every prior cross-modal match read; a citation or re-implemented baseline of AV Align is not a new design. M06 slot-filled for 7,345 unique studies; 349 keyword matches in the topic table. Prior of 86: feature concatenation 56; cross-modal attention 4 matches, 0 new designs (two reference-list citations, one listing of the AV Align LRS2 result [[2]](#ref-2), one AV Align baseline); with a Transformer 0. [Concurrent] of 9: cross-modal attention 2, with a Transformer 1 match, a mention in the companion paper; plus ref. 8. Read: [[2]](#ref-2), [[4]](#ref-4) (prior); [[3]](#ref-3) (state of the art); [[6]](#ref-6) ([concurrent], LRS2 run spread).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Sterpu, G., Saam, C., Harte, N. “Should we Hard-Code the Recurrence Concept or Learn it Instead? Exploring the Transformer Architecture for Audio-Visual Speech Recognition.” *Interspeech 2020*, 2020, 3506-3509. doi:[10.21437/Interspeech.2020-2480](https://doi.org/10.21437/Interspeech.2020-2480). arXiv:[2005.09297](https://arxiv.org/abs/2005.09297). Target. [wiki: arxiv-2005.09297](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.09297/article.md) [wiki: isca-sterpu20-transformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sterpu20-transformer/article.md) [wiki: isca-sterpu20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sterpu20_interspeech/article.md)
2. <a id="ref-2"></a>Petridis, S., Stafylakis, T., Ma, P., Tzimiropoulos, G., Pantic, M. “Audio-Visual Speech Recognition with a Hybrid CTC/Attention Architecture.” *IEEE Spoken Language Technology Workshop (SLT)*, 2018, 513-520. doi:[10.1109/SLT.2018.8639643](https://doi.org/10.1109/SLT.2018.8639643). arXiv:[1810.00108](https://arxiv.org/abs/1810.00108). Prior; best LRS2 audio-visual CER at the target date, LRW word pre-training and external language model; lists AV Align on LRS2 (M06, M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-with-a-hybrid-ctc-attention-architecture) [wiki: arxiv-1810.00108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.00108/article.md) [wiki: doi-10.1109-slt.2018.8639643](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-slt.2018.8639643/article.md)
3. <a id="ref-3"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Clean LRS2 audio-visual WER without an external language model, Table 8 (M06). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/pay-attention-to-ctc-fast-and-robust-pseudo-labelling-for-unified-speech-recognition) [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
4. <a id="ref-4"></a>Afouras, T., Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Deep Audio-Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2018, 44(12), 8717-8727. doi:[10.1109/TPAMI.2018.2889052](https://doi.org/10.1109/TPAMI.2018.2889052). arXiv:[1809.02108](https://arxiv.org/abs/1809.02108). Prior; TM-seq2seq, a Transformer audio-visual recogniser on LRS2 with separate decoder attention per modality (M06); early access 2018, issue 44(12) 2022. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-audio-visual-speech-recognition) [wiki: arxiv-1809.02108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.02108/article.md) [wiki: doi-10.1109-tpami.2018.2889052](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tpami.2018.2889052/article.md)
5. <a id="ref-5"></a>Sterpu, G., Saam, C., Harte, N. “Attention-based Audio-Visual Fusion for Robust Automatic Speech Recognition.” *Proceedings of the 20th ACM International Conference on Multimodal Interaction (ICMI)*, 2018, 111-115. doi:[10.1145/3242969.3243014](https://doi.org/10.1145/3242969.3243014). arXiv:[1809.01728](https://arxiv.org/abs/1809.01728). Prior; same authors; LSTM AV Align cross-modal attention (M06); target ref. [3].
6. <a id="ref-6"></a>Sterpu, G., Saam, C., Harte, N. “How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2020, 28, 1052-1064. doi:[10.1109/TASLP.2020.2980436](https://doi.org/10.1109/TASLP.2020.2980436). arXiv:[2004.08250](https://arxiv.org/abs/2004.08250). Same authors; action-unit loss and LSTM LRS2 rows of the target's Table 2; five runs with 95% confidence intervals (M02, M12); target ref. [4]. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/how-to-teach-dnns-to-pay-attention-to-the-visual-modality-in-speech-recognition) [wiki: arxiv-2004.08250](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2004.08250/article.md)
7. <a id="ref-7"></a>Tsai, Y. H., Bai, S., Liang, P. P., Kolter, J. Z., Morency, L., Salakhutdinov, R. “Multimodal Transformer for Unaligned Multimodal Language Sequences.” *Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics (ACL)*, 2019, 6558-6569. doi:[10.18653/v1/P19-1656](https://doi.org/10.18653/v1/P19-1656). arXiv:[1906.00295](https://arxiv.org/abs/1906.00295). Prior; cross-modal Transformer attention at every layer for multimodal sentiment and emotion sequences (M06); target ref. [6].
8. <a id="ref-8"></a>Paraskevopoulos, G., Parthasarathy, S., Khare, A., Sundaram, S. “Multimodal and Multiresolution Speech Recognition with Transformers.” *Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics (ACL)*, 2020, 2381-2387. doi:[10.18653/v1/2020.acl-main.216](https://doi.org/10.18653/v1/2020.acl-main.216). Target ref. [8]; multimodal Transformer speech recogniser (M06). [concurrent]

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
- [`components/M06/avsr-stream-fusion-and-weighting.csv`](../../components/M06/avsr-stream-fusion-and-weighting.csv): M06 topic "avsr-stream-fusion-and-weighting", every candidate paper with its decision (7345 slot-filled, 349 pattern match, usual design in 26, 5 read in full)
- [`components/M06/sentence-lipreading-encoder-architecture.csv`](../../components/M06/sentence-lipreading-encoder-architecture.csv): M06 topic "sentence-lipreading-encoder-architecture", every candidate paper with its decision (7345 slot-filled, 633 pattern match, usual design in 233, 6 read in full)


## More reviews in Lip & face video

- [ASR is all you need: cross-modal distillation for lip reading](../asr-is-all-you-need-cross-modal-distillation-for-lip-reading/) (2020). ASR-teacher labels replaced transcribed-data alignment targets; standard: LRS2 parity holds, but effects differ across datasets, one WER each, and distillation is not isolated.
- [Audio-visual Multi-channel Recognition of Overlapped Speech](../audio-visual-multi-channel-recognition-of-overlapped-speech/) (2020). First to train a lip-steered microphone-array front end jointly with a lip-fed recognizer: 16.85% vs 39.07% WER on replayed two-talker speech; video in the recognizer alone gives most of that gain.
- [Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset](../audio-visual-recognition-of-overlapped-speech-for-the-lrs2-dataset/) (2020). Gated AV fusion for overlapped speech is standard: AV-driven fusion weights (2006) and mixture recognition with lips (2016) came first; 15.20% to 10.31% WER, no seeds; test interferers unstated.
- [Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition](../can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition/) (2020). Face Cutout is ahead but untested on mouth crops; the face RoI is standard, as face and mouth were compared before; the GRID 2.9% claim relies on an LM.
- [Deformation Flow Based Two-Stream Network for Lip Reading](../deformation-flow-based-two-stream-network-for-lip-reading/) (2020). Learned deformation-flow stream and two-way distillation: standard; flow ties PWC-Net in a like pipeline; 0.06-point LRW margin omits a prior 84.33%; LRW-1000 +3.74.
- [Disentangling Homophemes in Lip Reading using Perplexity Analysis](../disentangling-homophemes-in-lip-reading-using-perplexity-analysis/) (2020). First pre-trained language model as a lip-reading word stage, but tested only on perfect visemes from transcripts (18.0% LRS2 WER); no bigram baseline, and a later GRU halves the error.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
