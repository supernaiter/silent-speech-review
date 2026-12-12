# FastLR: Non-Autoregressive Lipreading Model with Integrate-and-Fire

Jinglin Liu, Yi Ren, Zhou Zhao, Chen Zhang, Baoxing Huai, Nicholas Jing Yuan. ACM Multimedia (MM '20), 2020. DOI [10.1145/3394171.3413740](https://doi.org/10.1145/3394171.3413740) · arXiv [2008.02516](https://arxiv.org/abs/2008.02516)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech video: LRS2 and GRID | Voiced speech video corpus |  | ● Standard (Back end trained on LRS2 pretrain and main sets only; the LRS2 front end was pretrained on MV-LRS (Sec. 4.2).) |
| M02 Teacher signal | Text transcripts only | Text only |  | ● Standard (The auxiliary autoregressive decoder and CTC head are trained on the same transcripts.) |
| M03 Train / calibrate | Joint CTC and autoregressive auxiliary training, then a non-autoregressive stage | Hybrid CTC/attention training |  | ● Standard (Repeats the hybrid CTC/attention recipe [@petridis2018hybrid]; without the auxiliary task the I&F model does not converge (Table 6).) |
| M04 Use-time act | Offline, voiced speech video | Offline recognition |  | ● Standard (–) |
| M05 Sensing | Mouth crops; frozen MV-LRS-pretrained front end (LRS2) | Mouth video, pretrained CNN front end |  | ● Standard (Front end released by Afouras et al., pretrained on non-public MV-LRS.) |
| M06 Decoding | Integrate-and-fire length prediction, parallel decoder | Autoregressive attention or transducer decoder; CTC output layer in 6 of 13 | 8 of 13 | ● Standard (New to lip reading (no earlier lip reader predicts length without CTC, Appendix) but transferred from translation and audio ASR; 73.2% WER without rescoring trails the earlier parallel CTC decoders (64.8%, 65.0%), whose back ends also saw MV-LRS; the CTC head on FastLR's own encoder is not reported.) |
| M07 Runtime aids | Nine length variants rescored by the TM-seq2seq decoder | External language model in beam search |  | ● Standard (Lowers WER from 73.2% to 67.2% and the speedup from 11.94x to 5.81x (Table 5); no comparison with language-model fusion of a CTC path.) |
| M08 Output | 1k BPE subwords (LRS2); characters (GRID) | Character output |  | ● Standard (Authors call BPE rare in lip reading (Sec. 3.5); BPE alone moves WER from 93.1% to 75.7% in the ablation chain (Table 6).) |
| M09 Confirmation | None (offline) | – |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | – |  | – Not applicable (Offline study.) |
| M11 Eval reference | Dataset transcripts | Corpus transcripts |  | ● Standard (–) |
| M12 Evaluation | One WER per system; own autoregressive baseline at 61.7% | One error rate per system |  | ● Standard (The 5.5-point gap is to the authors' reproduction, weaker than the published model by their own account (footnote 5).) |
| M13 Hardware & limits | GPU latency, batch size 1, front end excluded | Parameter counts or batch timing |  | ● Standard (No latency for a CTC decoder, the relevant parallel comparator; earlier CTC timing in [@afouras2018deeplip].) |

</details>

## Verdict

On the LRS2 visual-only test set, FastLR's 67.2% WER (73.2% without rescoring) [[1]](#ref-1) was below the best earlier result, 48.3% for TM-seq2seq with a language model [[2]](#ref-2), and below the earlier parallel CTC decoders, 64.8% greedy [[3]](#ref-3) and 65.0% without a language model [[2]](#ref-2); today the best is the [later] 12.6% of USR 2.0 [[4]](#ref-4), and the best non-autoregressive lip reader reaches 16.8% [[5]](#ref-5) [later]. The decoder (M06) is new to lip reading, since none of the 13 earlier sentence-level lip readers in the Appendix predicts the output length and fills every position without CTC, but standard by result: it is borrowed from audio ASR, trails the earlier parallel CTC decoders, and is never compared with the CTC head on its own encoder (Section 4.5). The autoregressive-teacher rescoring (M07) is standard N-best rescoring that buys 6 points of WER by halving the speedup (Table 5). The claim of no data beyond GRID and LRS2 (Section 4.6) does not hold for LRS2, whose front end was pretrained on MV-LRS (Section 4.2).

## Against the field, component by component

### M06 Decoder: integrate-and-fire length prediction with parallel decoding

**Usual approach:** Of the 13 earlier sentence-level lip-reading or audio-visual decoders in the Appendix, 8 decode autoregressively with attention or a transducer, for example WAS [[6]](#ref-6), TM-seq2seq [[2]](#ref-2) and hybrid CTC/attention [[7]](#ref-7); 6 use a CTC output layer, which emits all positions at once, for example LipNet [[8]](#ref-8) and FC-15 [[3]](#ref-3). FastLR takes integrate-and-fire from audio ASR, as the authors credit (Sec. 1) [[9]](#ref-9), to fix the length and one embedding per token, then fills every position in one pass.

**State of the art:** The [later] diffusion language-model decoder of Yeo et al. (2026) reaches 16.8% WER on LRS2 with length-guided candidates, against 24.7% for an autoregressive decoder on the same encoder [[5]](#ref-5); FastLR is 50.4 points behind<!--calc-->; most of it lies outside the decoder, since an autoregressive decoder on Yeo's encoder reaches 24.7% [[5]](#ref-5) against the authors' 61.7% (Table 4).

Verdict standard. No lip or face video decoder before the target predicts length this way (Appendix), but the mechanism comes from translation and audio ASR, as the authors cite (Sec. 1), and FC-15 [[3]](#ref-3) and TM-CTC [[2]](#ref-2) already decoded lip video in parallel; a transferred component leads only by result, and the result is weaker. Without rescoring FastLR reaches 73.2% (Table 5), against 64.8% for FC-15 greedy [[3]](#ref-3) and 65.0% for TM-CTC [[2]](#ref-2). Those back ends also saw MV-LRS sentences; the label-matched test, the CTC head trained on the same encoder (Sec. 4.4) and discarded at inference (Sec. 4.5), is absent from Tables 3-6, while CTC models sit under "Autoregressive Models" (Tables 3-4). On GRID, FastLR's 4.5% beats LipNet without a language model (5.6%, same split) [[8]](#ref-8) and trails WAS (3.0%, BBC-trained, then fine-tuned on GRID) [[6]](#ref-6).

### M07 Use-time aid: autoregressive-teacher rescoring of length variants

**Usual approach:** Earlier lip readers add a separately trained language model at use time [[8]](#ref-8), [[3]](#ref-3). FastLR lets its trained TM-seq2seq pick one of nine length variants (Sec. 4.5).

**State of the art:** The [later] decoder of Yeo et al. (2026) reranks length candidates by confidence and length scores, 16.8% WER on LRS2 [[5]](#ref-5).

Standard: the authors describe the rescoring as common practice in non-autoregressive translation (Sec. 3.4); their own addition is the length-bias scaling that generates the candidates (Eq. 2). It lowers WER from 73.2% to 67.2% and the speedup from 11.94x to 5.81x (Table 5). Yeo et al. pay a similar price: 17.7% to 16.8% as the real-time factor rises from 0.14 to 0.86 [[5]](#ref-5). The obvious alternative goes untested: an external language model takes FC-15 from 64.8% to 55.0% [[3]](#ref-3).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech video: LRS2 and GRID | Voiced speech video corpus | – | standard |
| M02 Training-only supervision | Text transcripts only | Text only | – | standard |
| M03 Training and adaptation | Joint CTC and autoregressive auxiliary training, then a non-autoregressive stage | Hybrid CTC/attention training | – | standard |
| M04 Use-time action | Offline, voiced speech video | Offline recognition | – | standard |
| M05 Sensors | Mouth crops; frozen MV-LRS-pretrained front end (LRS2) | Mouth video, pretrained CNN front end | – | standard |
| M06 Processing and decoding | Integrate-and-fire length prediction, parallel decoder | Autoregressive attention or transducer decoder; CTC output layer in 6 of 13 (8) | [[5]](#ref-5) [later] 16.8% LRS2 WER, 7B diffusion-LLM decoder on USR 2.0 Huge encoder, 223 h LRS2 fine-tuning (2026) | standard |
| M07 Lexicon and LM | Nine length variants rescored by the TM-seq2seq decoder | External language model in beam search | [[5]](#ref-5) [later] length-candidate reranking, 16.8% (2026) | standard |
| M08 Output | 1k BPE subwords (LRS2); characters (GRID) | Character output | – | standard |
| M09 Confirmation | None (offline) | – | – | not applicable |
| M10 Correction | None (offline) | – | – | not applicable |
| M11 Reference construction | Dataset transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | One WER per system; own autoregressive baseline at 61.7% | One error rate per system | – | standard |
| M13 Device and cost | GPU latency, batch size 1, front end excluded | Parameter counts or batch timing | – | standard |

## Where the claims outrun the evidence

- The claim that existing lip readers "all without exception suffer from high inference latency" (Sec. 1) ignores CTC lip readers, whose decoding "does not require auto-regression" [[2]](#ref-2).
- The "slight WER absolute increase of ... 5.5%" (Abstract) is against the authors' TM-seq2seq at 61.7% (Table 4), which they call weaker than the published model (footnote 5); the published model reaches 49.8% without a language model [[2]](#ref-2).
- The statement that no information from "other datasets beyond GRID and LRS2" is used (Section 4.6) conflicts with the MV-LRS-pretrained LRS2 front end (Section 4.2).
- Latency excludes the front end, uses batch size 1 (Section 4.7.1) and times no CTC decoder, which needs no auto-regression [[2]](#ref-2).

## What the field needs next

1. M06: decode one encoder with its CTC head and with integrate-and-fire, same data, and report WER and latency side by side.
2. M07: compare teacher rescoring with language-model fusion on the CTC path at matched latency.
3. M13: time the whole pipeline, front end included, against greedy CTC.

## Questions for the authors

- What WER does the discarded CTC decoder reach on the LRS2 test set?
- Which LRS2 split was used for the sweep of Fig. 5, and which beam width did TM-seq2seq use in Table 5?
- Does "other datasets beyond GRID and LRS2" (Section 4.6) refer only to the back end?

## Appendix: literature search

- **M06, ctc-vs-attention.** Inclusion rule (topic table): studies that train a CTC decoder and an attention decoder on the same front end and compare them; topic table counts 7345 slot-filled, 114 unique studies by keyword matches; usual approach in the table, hybrid CTC/attention named in 79 of 132 studies (keyword matches); topic table known-item recall 0.5. Inclusion rule for this review: every candidate of the table merged by title across versions, plus every decoder the target cites, 137 entries decided; included are sentence-level lip-reading or audio-visual decoders on lip or face video first public before 2020-02 (target first public 2020-08; [concurrent] 2020-02 to 2021-02). Included: 13. Decoder labels assigned per study (a study can carry two): autoregressive attention or transducer 8, CTC output layer 6, HMM 2, length-predicting non-autoregressive 0. CTC and attention side by side on LRS2: 2 ([[3]](#ref-3), [[2]](#ref-2)). Absence check over every lip or face video paper in the collection (main text, reference lists removed): 37 match non-autoregressive or integrate-and-fire terms; none is earlier than the target; the one [concurrent] match is a separation paper. Known-item recall on the 8 sentence-level decoders the target cites: 0.75 (LipNet and WAS added). Read: [[3]](#ref-3), [[2]](#ref-2), [[8]](#ref-8), [[6]](#ref-6), [[7]](#ref-7), [[5]](#ref-5), [[4]](#ref-4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Liu, J., Ren, Y., Zhao, Z., Zhang, C., Huai, B., Yuan, N. J. “FastLR: Non-Autoregressive Lipreading Model with Integrate-and-Fire.” *Proceedings of the 28th ACM International Conference on Multimedia (MM '20)*, 2020, 4328-4336. doi:[10.1145/3394171.3413740](https://doi.org/10.1145/3394171.3413740). arXiv:[2008.02516](https://arxiv.org/abs/2008.02516). Target. [wiki: arxiv-2008.02516](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.02516/article.md)
2. <a id="ref-2"></a>Afouras, T., Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Deep Audio-Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2022, 44(12), 8717-8727. doi:[10.1109/TPAMI.2018.2889052](https://doi.org/10.1109/TPAMI.2018.2889052). arXiv:[1809.02108](https://arxiv.org/abs/1809.02108). Prior; online 2018, issue 2022. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-audio-visual-speech-recognition) [wiki: arxiv-1809.02108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.02108/article.md) [wiki: doi-10.1109-tpami.2018.2889052](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tpami.2018.2889052/article.md)
3. <a id="ref-3"></a>Afouras, T., Chung, J. S., Zisserman, A. “Deep Lip Reading: A Comparison of Models and an Online Application.” *Proc. Interspeech 2018*, 2018, 3514-3518. doi:[10.21437/Interspeech.2018-1943](https://doi.org/10.21437/Interspeech.2018-1943). arXiv:[1806.06053](https://arxiv.org/abs/1806.06053). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-lip-reading-a-comparison-of-models-and-an-online-application) [wiki: arxiv-1806.06053](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1806.06053/article.md) [wiki: isca-afouras18b-deeplip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras18b-deeplip/article.md) [wiki: isca-afouras18b_deeplipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras18b_deeplipread/article.md) [wiki: isca-afouras18b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras18b_interspeech/article.md)
4. <a id="ref-4"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR 2026)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/pay-attention-to-ctc-fast-and-robust-pseudo-labelling-for-unified-speech-recognition) [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
5. <a id="ref-5"></a>Yeo, J. H., Kim, C. W., Rha, H., Ro, Y. M. “Diffusion Large Language Models for Visual Speech Recognition.” *arXiv preprint arXiv:2605.28456*, 2026. arXiv:[2605.28456](https://arxiv.org/abs/2605.28456). Later. [later] [wiki: arxiv-2605.28456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.28456/article.md) [wiki: arxiv-2605-28456-dllmvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605-28456-dllmvsr/article.md) [wiki: arxiv-2605.28456-dllmvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.28456-dllmvsr/article.md)
6. <a id="ref-6"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *2017 IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017, 3444-3453. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md) [wiki: cvf-chung17-lipreadwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-chung17-lipreadwild/article.md)
7. <a id="ref-7"></a>Petridis, S., Stafylakis, T., Ma, P., Tzimiropoulos, G., Pantic, M. “Audio-Visual Speech Recognition with a Hybrid CTC/Attention Architecture.” *2018 IEEE Spoken Language Technology Workshop (SLT)*, 2018, 513-520. doi:[10.1109/SLT.2018.8639643](https://doi.org/10.1109/SLT.2018.8639643). arXiv:[1810.00108](https://arxiv.org/abs/1810.00108). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-with-a-hybrid-ctc-attention-architecture) [wiki: arxiv-1810.00108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.00108/article.md) [wiki: doi-10.1109-slt.2018.8639643](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-slt.2018.8639643/article.md)
8. <a id="ref-8"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint arXiv:1611.01599*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
9. <a id="ref-9"></a>Dong, L., Xu, B. “CIF: Continuous Integrate-and-Fire for End-to-End Speech Recognition.” *ICASSP 2020 - 2020 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 6079-6083. doi:[10.1109/ICASSP40776.2020.9054250](https://doi.org/10.1109/ICASSP40776.2020.9054250). arXiv:[1905.11235](https://arxiv.org/abs/1905.11235). Prior; audio-only ASR, origin of the integrate-and-fire module.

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
- [`components/M06/ctc-vs-attention.csv`](../../components/M06/ctc-vs-attention.csv): M06 topic "ctc-vs-attention", every candidate paper with its decision (7345 slot-filled, 114 pattern match, usual design in 79, 42 read in full)


## More reviews in Lip & face video

- [ASR is all you need: cross-modal distillation for lip reading](../asr-is-all-you-need-cross-modal-distillation-for-lip-reading/) (2020). ASR-teacher labels replaced transcribed-data alignment targets; standard: LRS2 parity holds, but effects differ across datasets, one WER each, and distillation is not isolated.
- [Audio-visual Multi-channel Recognition of Overlapped Speech](../audio-visual-multi-channel-recognition-of-overlapped-speech/) (2020). First to train a lip-steered microphone-array front end jointly with a lip-fed recognizer: 16.85% vs 39.07% WER on replayed two-talker speech; video in the recognizer alone gives most of that gain.
- [Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset](../audio-visual-recognition-of-overlapped-speech-for-the-lrs2-dataset/) (2020). Gated AV fusion for overlapped speech is standard: AV-driven fusion weights (2006) and mixture recognition with lips (2016) came first; 15.20% to 10.31% WER, no seeds; test interferers unstated.
- [Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition](../can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition/) (2020). Face Cutout is ahead but untested on mouth crops; the face RoI is standard, as face and mouth were compared before; the GRID 2.9% claim relies on an LM.
- [Deformation Flow Based Two-Stream Network for Lip Reading](../deformation-flow-based-two-stream-network-for-lip-reading/) (2020). Learned deformation-flow stream and two-way distillation: standard; flow ties PWC-Net in a like pipeline; 0.06-point LRW margin omits a prior 84.33%; LRW-1000 +3.74.
- [Disentangling Homophemes in Lip Reading using Perplexity Analysis](../disentangling-homophemes-in-lip-reading-using-perplexity-analysis/) (2020). First pre-trained language model as a lip-reading word stage, but tested only on perfect visemes from transcripts (18.0% LRS2 WER); no bigram baseline, and a later GRU halves the error.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
