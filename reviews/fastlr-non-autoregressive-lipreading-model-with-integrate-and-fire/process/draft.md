# FastLR: Non-Autoregressive Lipreading Model with Integrate-and-Fire

Jinglin Liu, Yi Ren, Zhou Zhao, Chen Zhang, Baoxing Huai, Nicholas Jing Yuan. ACM Multimedia (MM '20), 2020. DOI [10.1145/3394171.3413740](https://doi.org/10.1145/3394171.3413740) · arXiv [2008.02516](https://arxiv.org/abs/2008.02516)

## Verdict

On the LRS2 visual-only test set, FastLR's 67.2% WER (73.2% without rescoring) [[1]](#ref-1) was below the best earlier result, 48.3% for TM-seq2seq with a language model [[2]](#ref-2), and below the earlier parallel CTC decoders, 64.8% greedy [[3]](#ref-3) and 65.0% without a language model [[2]](#ref-2); today the best is the [later] 12.6% of USR 2.0 [[4]](#ref-4), and the best non-autoregressive lip reader reaches 16.8% [[5]](#ref-5) [later]. The decoder (M06) is ahead by design: none of the 13 earlier sentence-level lip readers in the Appendix predicts the output length and then fills every position without CTC. It is not shown to beat existing parallel decoders: the paper files CTC models under "Autoregressive Models" (Tables 3-4) and never reports the CTC head it trains on its own encoder (Section 4.5). The autoregressive-teacher rescoring (M07) is standard N-best rescoring that buys 6 points of WER by halving the speedup (Table 5). The claim of no data beyond GRID and LRS2 (Section 4.6) does not hold for LRS2, whose front end was pretrained on MV-LRS (Section 4.2).

## Against the field, component by component

### M06 Decoder: integrate-and-fire length prediction with parallel decoding

**Usual approach:** Of the 13 earlier sentence-level lip-reading or audio-visual decoders in the Appendix, 8 decode autoregressively with attention or a transducer, for example WAS [[6]](#ref-6), TM-seq2seq [[2]](#ref-2) and hybrid CTC/attention [[7]](#ref-7); 6 use a CTC output layer, which emits all positions at once, for example LipNet [[8]](#ref-8) and FC-15 [[3]](#ref-3). FastLR takes integrate-and-fire from audio ASR, as the authors credit (Sec. 1) [[9]](#ref-9), to fix the length and one embedding per token, then fills every position in one pass.

**State of the art:** The [later] diffusion language-model decoder of Yeo et al. (2026) reaches 16.8% WER on LRS2 with length-guided candidates, against 24.7% for an autoregressive decoder on the same encoder [[5]](#ref-5); FastLR is 50.4 points behind, a gap carried mostly by encoder and pretraining data<!--calc-->.

The design is ahead: no lip or face video decoder before the target predicts length this way (Appendix); the closest priors, FC-15 [[3]](#ref-3) and TM-CTC [[2]](#ref-2), decode in parallel without one. The result is weaker. Without rescoring FastLR reaches 73.2% (Table 5), against 64.8% for FC-15 greedy [[3]](#ref-3) and 65.0% for TM-CTC [[2]](#ref-2). Those back ends also saw MV-LRS sentences, so this does not prove integrate-and-fire worse than CTC; the label-matched test, the CTC head trained with weight 0.5 on the same encoder (Sec. 4.4) and discarded at inference (Sec. 4.5), is absent from Tables 3-6. On GRID, FastLR's 4.5% beats LipNet without a language model, 5.6% on the same split [[8]](#ref-8), and trails WAS at 3.0% [[6]](#ref-6).

### M07 Use-time aid: autoregressive-teacher rescoring of length variants

**Usual approach:** Earlier lip readers add a separately trained language model at use time, as in LipNet [[8]](#ref-8) and the CTC and sequence-to-sequence decoders of Afouras et al. [[3]](#ref-3). FastLR lets its trained TM-seq2seq pick one of nine length variants (Sec. 4.5).

**State of the art:** The [later] decoder of Yeo et al. (2026) reranks length candidates by confidence and length scores, 16.8% WER on LRS2 [[5]](#ref-5).

Standard: the authors describe the rescoring as common practice in non-autoregressive translation (Sec. 3.4). It lowers WER from 73.2% to 67.2% and the speedup from 11.94x to 5.81x (Table 5). Yeo et al. pay the same price, 17.7% to 16.8% while the real-time factor rises from 0.14 to 0.86 [[5]](#ref-5). The cheaper alternative goes untested: an external language model takes FC-15 from 64.8% to 55.0% [[3]](#ref-3).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech video: LRS2 and GRID | Voiced speech video corpus | – | standard |
| M02 Training-only supervision | Text transcripts only | Text only | – | standard |
| M03 Training and adaptation | Joint CTC and autoregressive auxiliary training, then a non-autoregressive stage | Hybrid CTC/attention training | – | standard |
| M04 Use-time action | Offline, voiced speech video | Offline recognition | – | standard |
| M05 Sensors | Mouth crops; frozen MV-LRS-pretrained front end (LRS2) | Mouth video, pretrained CNN front end | – | standard |
| M06 Processing and decoding | Integrate-and-fire length prediction, parallel decoder | Autoregressive attention or transducer decoder; CTC output layer in 6 of 13 (8) | [[5]](#ref-5) [later] 16.8% LRS2 WER, non-autoregressive decoder, 223 h LRS2 (2026) | ahead |
| M07 Lexicon and LM | Nine length variants rescored by the TM-seq2seq decoder | External language model in beam search | [[5]](#ref-5) [later] length-candidate reranking, 16.8% LRS2 WER (2026) | standard |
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
- Latency excludes the front end, uses batch size 1 (Section 4.7.1) and times no CTC decoder, though one was reported faster than the Transformer [[3]](#ref-3).
- The nine-candidate setting comes from a sweep (Fig. 5) on an unnamed LRS2 split.

## What the field needs next

1. M06: decode one encoder with its CTC head and with integrate-and-fire, same data, and report WER and latency side by side.
2. M07: compare teacher rescoring with language-model fusion on the CTC path at matched latency.
3. M13: time the whole pipeline, front end included, at several batch sizes, against greedy CTC.

## Questions for the authors

- What WER does the discarded CTC decoder reach on the LRS2 test set?
- Which LRS2 split was used for the sweep of Fig. 5, and which beam width did TM-seq2seq use in Table 5?
- Does "other datasets beyond GRID and LRS2" (Section 4.6) refer only to the back end?
- How much do the LRS2 WERs vary across training runs?

## Appendix: literature search

- **M06, ctc-vs-attention.** Inclusion rule (topic table): studies that train a CTC decoder and an attention decoder on the same front end and compare them; topic table counts 7345 slot-filled, 114 unique studies by keyword matches; usual approach in the table, hybrid CTC/attention named in 79 of 132 studies (keyword matches); topic table known-item recall 0.5. Inclusion rule for this review: every candidate of the table merged by title across versions, plus every decoder the target cites, 137 entries decided; included are sentence-level lip-reading or audio-visual decoders on lip or face video first public before 2020-02 (target first public 2020-08; [concurrent] 2020-02 to 2021-02). Included: 13. Decoder labels assigned per study (a study can carry two): autoregressive attention or transducer 8, CTC output layer 6, HMM 2, length-predicting non-autoregressive 0. CTC and attention side by side on LRS2: 2 ([[3]](#ref-3), [[2]](#ref-2)). Absence check over every lip or face video paper in the collection (main text, reference lists removed): 37 match non-autoregressive or integrate-and-fire terms; none is earlier than the target; the one [concurrent] match is a separation paper. Known-item recall on the 8 sentence-level decoders the target cites: 0.75 (LipNet and WAS added). Read: [[3]](#ref-3), [[2]](#ref-2), [[8]](#ref-8), [[6]](#ref-6), [[7]](#ref-7), [[5]](#ref-5), [[4]](#ref-4).

## References

Numbered by first citation. BibTeX in the same order and keys: [fastlr-non-autoregressive-lipreading-model-with-integrate-and-fire.bib](fastlr-non-autoregressive-lipreading-model-with-integrate-and-fire.bib).

1. <a id="ref-1"></a>Liu, J., Ren, Y., Zhao, Z., Zhang, C., Huai, B., Yuan, N. J. “FastLR: Non-Autoregressive Lipreading Model with Integrate-and-Fire.” *Proceedings of the 28th ACM International Conference on Multimedia (MM '20)*, 2020, 4328-4336. doi:[10.1145/3394171.3413740](https://doi.org/10.1145/3394171.3413740). arXiv:[2008.02516](https://arxiv.org/abs/2008.02516). Target. [wiki: arxiv-2008.02516](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.02516/article.md)
2. <a id="ref-2"></a>Afouras, T., Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Deep Audio-Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2022, 44(12), 8717-8727. doi:[10.1109/TPAMI.2018.2889052](https://doi.org/10.1109/TPAMI.2018.2889052). arXiv:[1809.02108](https://arxiv.org/abs/1809.02108). Prior; online 2018, issue 2022. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-audio-visual-speech-recognition) [wiki: arxiv-1809.02108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.02108/article.md) [wiki: doi-10.1109-tpami.2018.2889052](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tpami.2018.2889052/article.md)
3. <a id="ref-3"></a>Afouras, T., Chung, J. S., Zisserman, A. “Deep Lip Reading: A Comparison of Models and an Online Application.” *Proc. Interspeech 2018*, 2018, 3514-3518. doi:[10.21437/Interspeech.2018-1943](https://doi.org/10.21437/Interspeech.2018-1943). arXiv:[1806.06053](https://arxiv.org/abs/1806.06053). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-lip-reading-a-comparison-of-models-and-an-online-application) [wiki: arxiv-1806.06053](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1806.06053/article.md) [wiki: isca-afouras18b-deeplip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras18b-deeplip/article.md) [wiki: isca-afouras18b_deeplipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras18b_deeplipread/article.md) [wiki: isca-afouras18b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras18b_interspeech/article.md)
4. <a id="ref-4"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR 2026)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/pay-attention-to-ctc-fast-and-robust-pseudo-labelling-for-unified-speech-recognition) [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
5. <a id="ref-5"></a>Yeo, J. H., Kim, C. W., Rha, H., Ro, Y. M. “Diffusion Large Language Models for Visual Speech Recognition.” *arXiv preprint arXiv:2605.28456*, 2026. arXiv:[2605.28456](https://arxiv.org/abs/2605.28456). Later. [later] [wiki: arxiv-2605.28456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.28456/article.md) [wiki: arxiv-2605-28456-dllmvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605-28456-dllmvsr/article.md) [wiki: arxiv-2605.28456-dllmvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.28456-dllmvsr/article.md)
6. <a id="ref-6"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *2017 IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017, 3444-3453. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md) [wiki: cvf-chung17-lipreadwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-chung17-lipreadwild/article.md)
7. <a id="ref-7"></a>Petridis, S., Stafylakis, T., Ma, P., Tzimiropoulos, G., Pantic, M. “Audio-Visual Speech Recognition with a Hybrid CTC/Attention Architecture.” *2018 IEEE Spoken Language Technology Workshop (SLT)*, 2018, 513-520. doi:[10.1109/SLT.2018.8639643](https://doi.org/10.1109/SLT.2018.8639643). arXiv:[1810.00108](https://arxiv.org/abs/1810.00108). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-with-a-hybrid-ctc-attention-architecture) [wiki: arxiv-1810.00108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.00108/article.md) [wiki: doi-10.1109-slt.2018.8639643](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-slt.2018.8639643/article.md)
8. <a id="ref-8"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint arXiv:1611.01599*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
9. <a id="ref-9"></a>Dong, L., Xu, B. “CIF: Continuous Integrate-and-Fire for End-to-End Speech Recognition.” *ICASSP 2020 - 2020 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 6079-6083. doi:[10.1109/ICASSP40776.2020.9054250](https://doi.org/10.1109/ICASSP40776.2020.9054250). arXiv:[1905.11235](https://arxiv.org/abs/1905.11235). Prior; audio-only ASR, origin of the integrate-and-fire module.
