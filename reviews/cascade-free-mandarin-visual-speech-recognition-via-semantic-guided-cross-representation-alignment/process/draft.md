# Cascade-Free Mandarin Visual Speech Recognition via Semantic-Guided Cross-Representation Alignment

Yang, L., He, Y., Wu, F., Wang, S. · arXiv preprint · 2026 · [doi:10.48550/arXiv.2603.21808](https://doi.org/10.48550/arXiv.2603.21808) · [arXiv:2603.21808](https://arxiv.org/abs/2603.21808)

## Verdict

On the official CMLR split the paper's 20.38% CER [[1]](#ref-1) (Table III) is level with SIFLip's 20.55% [[2]](#ref-2) but more than twice the 9.1% Ma et al. reported in 2022 over ten runs with the same 61 hours of training video [[3]](#ref-3); the [concurrent] VALLR-Pin now reports 7.89% [[4]](#ref-4), and on unseen speakers the paper's 38.23% trails SIFLip's 32.16%. Its parallel phoneme and viseme branches with contrastive alignment, replacing a pinyin cascade (M06), are standard: 2 of 32 classified earlier Mandarin sentence decoders already supervise the visual encoder with phonetic units without a cascade (Appendix). The claim to outperform the state of the art (§I) fails because Table III omits SIFLip and Ma et al., whom the paper cites. Calling intermediate units "essential" (§III-D) rests on a direct baseline at 35.25%, while Ma et al.'s direct-character video model reaches 10.7% on the same data. The within-model effects hold: the branches lower CER to 24.47% even when off at inference, and the alignment loss is worth 3.96 points (Tables IV, V)<!--calc-->.

## Against the field, component by component

### M06 Processing: parallel phoneme and viseme branches instead of a pinyin cascade

**Usual approach:** of 32 classified earlier Mandarin sentence lip-reading decoders, 22 output characters directly, 6 use a pinyin or phonetic cascade, among them LipFormer [[5]](#ref-5) and SIFLip [[2]](#ref-2), and 2 supervise the visual encoder with phonetic units in parallel (Appendix). The paper uses phoneme and viseme CTC branches fused into the character encoder and aligned inside a 5-frame window (§II-B, §III-B).

**State of the art:** the [concurrent] VALLR-Pin (2025) reaches 7.89% CER on CMLR by adding a toneless-pinyin decoder and LLM refinement to Ma et al.'s model [[4]](#ref-4); the best prior without an LLM is 9.1% (2022) [[3]](#ref-3), 11.28 points ahead of the paper<!--calc-->.

Parallel phonetic supervision predates the paper: Dai et al. use "a frame-level subword unit classification task" on Mandarin syllables [[6]](#ref-6), a CNVSRC 2023 system "used phonemes as supplementary modelling units and designed a separate decoder for phoneme recognition" [[7]](#ref-7), and AlignVSR adds "a frame-level local alignment loss" between video frames and audio units [[8]](#ref-8). New here is the phoneme-to-viseme mask inside the contrastive window and dropping the branches at inference.

In label-matched Tables IV and V (§II-A) the alignment loss lowers CER from 24.34% to 20.38% (seen) and 42.13% to 38.23% (unseen). The branch effect is measured from a 35.25% baseline, more than three times the 10.7% of Ma et al.'s predictor-free video model on the same 61 hours [[3]](#ref-3)<!--calc-->, which adds a language model trained on CMLR and news2016zh text. Against cascades on unseen speakers it beats LipFormer's 43.18% (Table III) but loses to SIFLip's 32.16%, also a pinyin cascade [[2]](#ref-2). Cascade-free decoding is not shown to be better. Verdict: standard.

### M12 Evaluation: the CMLR comparison leaves out the strongest results

**Usual approach:** 9 of 10 classified earlier CMLR decoders report one CER per system with no run spread, and 5 of the 6 that appeared after Ma et al. leave its result out of their comparison; JEP-KD lists it at 9.10% [[9]](#ref-9) (Appendix). The paper's LipNet, CSSMCM, LCSNet and LipFormer rows equal SIFLip's Table 1 [[2]](#ref-2), minus SIFLip's own row.

**State of the art:** Ma et al. (2022): 9.1±0.05% over ten runs on the official split, CMLR training only [[3]](#ref-3); unseen speakers: SIFLip (2025), 32.16% [[2]](#ref-2).

The omission undoes the claims of beating the state of the art "even without acoustic and additional information during training" (§I) and "particularly in unseen scenarios" (§IV). The seen split matches: 71,448, 10,206 and 20,418 clips in both [[3]](#ref-3) (Table II). Their predictor-free video model (10.7%) meets the "without acoustic" condition. The unseen split nearly matches: SIFLip follows LipFormer's 2 test speakers with 20,978 sentences [[5]](#ref-5), against s2 and s6 with 20,980 utterances (Table II). Verdict: standard, as the omission is the norm (5 of 6).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Joint multitask training | Joint end-to-end training | – | standard |
| M02 Training-only supervision | Phoneme and viseme labels from transcripts | Transcripts only | – | standard |
| M03 Training and adaptation | Length curriculum, crop, time masking | Standard recipe | – | standard |
| M04 Use-time action | Overt broadcast speech, audio removed | Overt speech video | – | standard |
| M05 Sensors | 3D convolution, ResNet, Conformer | Lip video front end | – | standard |
| M06 Processing and decoding | Parallel phoneme and viseme branches, contrastive alignment | Direct characters (22 of 32); cascade in 6 (22) | [[4]](#ref-4) (2025): CMLR CER 7.89% with LLM; prior [[3]](#ref-3): 9.1% | standard |
| M07 Lexicon and LM | Decoding and language model not stated | Beam search with LM | – | not reported |
| M08 Output | Chinese characters | Characters | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | CMLR references | Corpus references | – | standard |
| M12 Evaluation | Official split, s2/s6 held out, no repeats | One CER without spread (9 of 10) (9) | [[3]](#ref-3) (2022): 9.1±0.05% over ten runs; unseen [[2]](#ref-2): 32.16% | standard |
| M13 Device and cost | Parameters and latency (Table VI) | Not reported | – | standard |

## Where the claims outrun the evidence

- "This design significantly reduces inference latency compared to traditional cascaded structures" (§II-D). The configuration behind 20.38% takes 95.2 ms against 92.7 ms for the dual-stage CTCH-LipNet and 52.3 ms for LipNet (Table VI); the faster visual-only path (79.1 ms) scores 24.47%, worse than CTCH-LipNet's 22.02% (Tables III, V).
- Visemes are said to indicate "speaker-independent features" (§III-E), yet phoneme branches alone do better on unseen speakers, 40.15% against 41.37% (Table V).
- The authors themselves concede persisting homophone errors and the seen-unseen gap (§III-F).

## What the field needs next

- M06: add the branches and alignment loss to a direct-character model at the 10.7% level [[3]](#ref-3), with and without a language model.
- M12: CMLR tables that list Ma et al., state language-model use, publish unseen speaker lists and report run spread.
- M13: latency of the full model against re-run cascades on stated hardware.

## Questions for the authors

- Is a language model or beam search used at inference?
- Why are Ma et al. and SIFLip absent from Table III, and were its baselines re-run or copied?
- Are s2 and s6 the speakers held out in LipFormer's unseen split?
- How many runs stand behind each cell, how was the checkpoint selected, and on what hardware were Table VI latencies measured?

## Appendix: literature search

- M06, mandarin-sentence-lipreading-cascade-free-phonetic-supervision (new). Inclusion rule: Mandarin sentence-level lip-reading decoders, VSR or AVSR systems that take lip or face video at test and output character or subword sequences on a Mandarin sentence corpus (CMLR, CN-CVS, CNVSRC, MISP, Chinese-LiPS, own corpora), including challenge or dataset papers that report decoders and the decoders the target cites; word-level classification, keyword spotting, synthesis, enhancement, perception and neural studies and non-Mandarin decoders excluded; versions merged by title; dated by first public version against 2026-03. Keyword matches in the study records: 236 unique studies (slot-filled 7,345); each candidate decided. Population: 37 prior (32 classified, 5 with no source text), 14 [concurrent], 0 [later], plus the target. Prior designs: direct characters or subwords 22, pinyin or phonetic cascade 6, parallel phonetic supervision 2 [[6]](#ref-6) [[7]](#ref-7), frame-level alignment to audio units 1 [[8]](#ref-8), speech as intermediate 1. Usual design: direct characters, 22 of 32 (confirmed). Read in full: [[3]](#ref-3), [[5]](#ref-5), [[2]](#ref-2), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[4]](#ref-4). Known-item recall 1.0 (9 known studies).
- M12, cmlr-lipreading-comparison-coverage (new). Inclusion rule: lip-reading decoders reporting CER on the CMLR test set (official seen split or an unseen-speaker split), including the five the target cites with no source text (unclassified); labelled by run spread, unseen-speaker test and, after 2022-02, whether the comparison lists Ma et al.; mentions of CMLR without a lip-reading result excluded. Keyword matches: 20 unique studies (slot-filled 6,960), plus 31 records found only in the source texts, all of them other-language lip reading, surveys, a toolkit, an unrelated method sharing the acronym or neural studies. Population: 15 prior (10 classified), 5 [concurrent], 0 [later], plus the target. Prior classified: run spread 1 of 10, unseen-speaker test 3 of 10, Ma et al. listed 1 of 6. Usual design: one CER per system without spread, 9 of 10 (confirmed). Read in full: [[3]](#ref-3), [[2]](#ref-2), [[5]](#ref-5), [[9]](#ref-9). Known-item recall 1.0 (8 known studies).

## References

Numbered by first citation. BibTeX in the same order and keys: [cascade-free-mandarin-visual-speech-recognition-via-semantic-guided-cross-representation-alignment.bib](cascade-free-mandarin-visual-speech-recognition-via-semantic-guided-cross-representation-alignment.bib).

1. <a id="ref-1"></a>Yang, L., He, Y., Wu, F., Wang, S. “Cascade-Free Mandarin Visual Speech Recognition via Semantic-Guided Cross-Representation Alignment.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2603.21808](https://doi.org/10.48550/arXiv.2603.21808). arXiv:[2603.21808](https://arxiv.org/abs/2603.21808). Target. arXiv:2603.21808v1 (23 Mar 2026), the only version. [wiki: arxiv-2603.21808](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.21808/article.md) [wiki: arxiv-2603-21808-mandarin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-21808-mandarin/article.md)
2. <a id="ref-2"></a>Li, Y., Xue, F., Li, S., Zhang, J., Yang, S., Guo, D., et al. “Learning Speaker-Invariant Visual Features for Lipreading.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2506.07572](https://doi.org/10.48550/arXiv.2506.07572). arXiv:[2506.07572](https://arxiv.org/abs/2506.07572). Prior; best earlier CMLR results in the LipFormer lineage, seen and unseen. [wiki: arxiv-2506.07572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.07572/article.md)
3. <a id="ref-3"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Prior; CMLR result over ten runs on the official split. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)
4. <a id="ref-4"></a>Sun, C., Xie, D., Xie, W., Qin, B., Yang, H. “VALLR-Pin: Uncertainty-Factorized Visual Speech Recognition for Mandarin with Pinyin Guidance.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2512.20032](https://doi.org/10.48550/arXiv.2512.20032). arXiv:[2512.20032](https://arxiv.org/abs/2512.20032). Concurrent; best CMLR result now. [concurrent] [wiki: arxiv-2512.20032](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.20032/article.md) [wiki: arxiv-2512-20032-vallrpin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512-20032-vallrpin/article.md)
5. <a id="ref-5"></a>Xue, F., Li, Y., Liu, D., Xie, Y., Wu, L., Hong, R. “LipFormer: Learning to Lipread Unseen Speakers Based on Visual-Landmark Transformers.” *IEEE Transactions on Circuits and Systems for Video Technology*, 2023, 33(9), 4507-4517. doi:[10.1109/TCSVT.2023.3282224](https://doi.org/10.1109/TCSVT.2023.3282224). arXiv:[2302.02141](https://arxiv.org/abs/2302.02141). Prior; pinyin cascade and the CMLR unseen-speaker protocol. [wiki: arxiv-2302.02141](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.02141/article.md) [wiki: doi-10.1109-tcsvt.2023.3282224](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tcsvt.2023.3282224/article.md)
6. <a id="ref-6"></a>Dai, Y., Chen, H., Du, J., Ding, X., Ding, N., Jiang, F., et al. “Improving Audio-Visual Speech Recognition by Lip-Subword Correlation Based Visual Pre-training and Cross-Modal Fusion Encoder.” *IEEE International Conference on Multimedia and Expo (ICME)*, 2023. doi:[10.48550/arXiv.2308.08488](https://doi.org/10.48550/arXiv.2308.08488). arXiv:[2308.08488](https://arxiv.org/abs/2308.08488). Prior; frame-level Mandarin syllable supervision of the visual front end. [wiki: arxiv-2308.08488](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.08488/article.md)
7. <a id="ref-7"></a>Chen, C., Liu, Z., Li, X., Li, L., Wang, D. “CNVSRC 2023: The First Chinese Continuous Visual Speech Recognition Challenge.” *Interspeech*, 2024. doi:[10.48550/arXiv.2406.10313](https://doi.org/10.48550/arXiv.2406.10313). arXiv:[2406.10313](https://arxiv.org/abs/2406.10313). Prior; a participant system with a separate phoneme decoder. [wiki: arxiv-2406.10313](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10313/article.md) [wiki: in24-cnvsrc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-cnvsrc/article.md) [wiki: isca-chen24y-cnvsrc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chen24y-cnvsrc/article.md) [wiki: isca-chen24y_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chen24y_interspeech/article.md)
8. <a id="ref-8"></a>Liu, Z., Li, X., Chen, C., Guo, L., Li, L., Wang, D. “AlignVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2410.16438](https://doi.org/10.48550/arXiv.2410.16438). arXiv:[2410.16438](https://arxiv.org/abs/2410.16438). Prior; frame-level local alignment loss to audio units. [wiki: arxiv-2410.16438](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2410.16438/article.md) [wiki: arxiv-2410-16438-alignvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2410-16438-alignvsr/article.md)
9. <a id="ref-9"></a>Sun, C., Yang, H., Qin, B. “JEP-KD: Joint-Embedding Predictive Architecture Based Knowledge Distillation for Visual Speech Recognition.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2403.18843](https://doi.org/10.48550/arXiv.2403.18843). arXiv:[2403.18843](https://arxiv.org/abs/2403.18843). Prior; CMLR comparison that lists Ma et al. [wiki: arxiv-2403.18843](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.18843/article.md)
