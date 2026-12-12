# Synchronous Bidirectional Learning for Multilingual Lip Reading

Mingshuang Luo, Shuang Yang, Xilin Chen, Zitao Liu, Shiguang Shan. British Machine Vision Conference (BMVC), 2020. [DOI 10.5244/C.34.172](https://doi.org/10.5244/C.34.172) · [arXiv:2005.03846](https://arxiv.org/abs/2005.03846)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRW and LRW-1000 broadcast word clips | Public word-level benchmarks |  | ● Standard (No new recording.) |
| M02 Teacher signal | Phoneme sequences (56 shared units) plus a language token | Word labels only; of 19 prior LRW / LRW-1000 decoders | 19 of 19 | ● Standard (Unit not compared with word or character targets.) |
| M03 Train / calibrate | One model trained on the union of LRW and LRW-1000 | No joint training on real video of two languages; 1 prior multilingual lip reader | 0 of 1 | ▲ Ahead (No equal-data control; weak monolingual baseline.) |
| M04 Use-time act | Voiced speech, video only | Voiced speech video |  | ● Standard (As in the field.) |
| M05 Sensing | Grayscale mouth crops, 88x88 random crops | Mouth crops from broadcast video |  | ● Standard (As in the field.) |
| M06 Decoding | ResNet-18 front end, Transformer encoder, two-direction phoneme decoder | Word classification; of 19 prior LRW / LRW-1000 decoders | 17 of 19 | ● Standard (New to lip reading; mechanism from translation (SB-NMT).) |
| M07 Runtime aids | No lexicon or language model; free phoneme strings | Closed-set word classification |  | ● Standard (Out-of-vocabulary strings: scoring not stated.) |
| M08 Output | One phoneme string per word clip | Word class |  | ● Standard (Scored as exact phoneme-string match.) |
| M09 Confirmation | None | None in offline studies |  | – Not applicable (Offline study.) |
| M10 Correction | None | None in offline studies |  | – Not applicable (Offline study.) |
| M11 Eval reference | Words converted to phoneme strings (Mandarin syllables without tones) | Corpus word labels |  | ● Standard (Dictionaries not named.) |
| M12 Evaluation | 1 - WER on phoneme strings, one value per row | Top-1 word classification accuracy, one value per system |  | ● Standard (Same quantity as top-1; extra training data.) |
| M13 Hardware & limits | Offline GPU; size not given | Offline GPU inference |  | ● Standard (No compute or size figures.) |

</details>

## Verdict

At publication its 87.32% on LRW and 56.85% on LRW-1000 [[1]](#ref-1) were the best word-level figures, above the prior 85.2% (with LRS2 pre-training) [[2]](#ref-2) and 38.19% [[3]](#ref-3) and 2.02 and 11.61 points above the [concurrent] 85.3% [[4]](#ref-4) and 45.24% [[5]](#ref-5); today, without word-boundary input, LRW stands at 93.2% and LRW-1000 at 58.2% [[6]](#ref-6) ([later])<!--calc-->. Both figures come from one model trained on both datasets, so the margins over single-dataset classifiers are extra-data comparisons; the phoneme-string scorer (Sec. 4.1) is no more lenient than top-1, since LRW-1000 classes are themselves syllable strings [[3]](#ref-3). The decoder generating left to right and right to left in every block (M06) is new among 19 earlier LRW or LRW-1000 decoders (Appendix) and adds 2.69 and 3.56 points over two separate one-direction decoders with data fixed (Tables 3, 4), but its design matches synchronous bidirectional decoding from translation [[7]](#ref-7), uncited, so it is standard. Joint English-Mandarin training (M03) is ahead as a first demonstration at benchmark scale, as the authors state (Sec. 1, Sec. 5) and the Appendix confirms; the one earlier multilingual lip reader added GAN-generated Hindi phrases to an English classifier [[8]](#ref-8). With no equal-data control, language transfer is not separated from data volume. Phoneme targets (M02) are standard: phoneme units for lip-read word recognition predate the paper [[9]](#ref-9).

## Against the field, component by component

### M06 Processing and decoding: two-direction decoder

**Usual approach:** 17 of 19 earlier LRW or LRW-1000 decoders classify each clip into one word [[10]](#ref-10); WAS [[11]](#ref-11) and Zhang et al. [[12]](#ref-12) generate sequences, left to right only (Appendix). The paper sums a reversed right-to-left branch into the left-to-right one in every block (Sec. 3.2) and keeps the lower-entropy branch per step (Sec. 3.3).

**State of the art:** 93.2% on LRW without word boundaries (SyncVSR, 2024, [later]) [[6]](#ref-6), 5.88 points above the paper<!--calc-->; on LRW-1000, 59.41% with word boundaries and 48.09% without (SwinLip, 2025, [later]) [[13]](#ref-13).

With data, targets and language token fixed, separate one-direction decoders reach 84.63% and 53.29%, the synchronous decoder 87.32% and 56.85% (Tables 3, 4): 17.5% and 7.6% fewer errors<!--calc-->. The design matches synchronous bidirectional decoding published for translation a year earlier [[7]](#ref-7), which the paper does not cite (References). Verdict: standard (a transfer, new to lip reading).

### M03 Training and adaptation: one model for two languages

**Usual approach:** One language per lip reader; the one earlier multilingual study added GAN-generated Hindi phrases to an OuluVS2 classifier [[8]](#ref-8), and no earlier decoder trained on real video of two languages (Appendix).

**State of the art:** Later multilingual lip reading (2022-2023, [later]) trains per-language sentence-level models [[14]](#ref-14), [[15]](#ref-15) or one audio-visual model [[16]](#ref-16); none trains on LRW and LRW-1000 together, and single-language SyncVSR (2024) reaches 93.2% and 58.2% [[6]](#ref-6).

Joint training lifts the baseline from 76.22% to 81.03% on LRW and from 41.83% to 44.58% on LRW-1000 (Table 3), also on phonemes unique to each language (Table 1). The authors themselves credit "both the quantity and the diversity" of samples (Sec. 4.2), and no monolingual model gets equal extra data. On LRW the baseline sits 6.78 points below the 83.0% ResNet-LSTM [[10]](#ref-10); on LRW-1000 it already exceeds the prior 38.19% [[3]](#ref-3), and joint training adds 2.75 points there<!--calc-->. Verdict: ahead (first demonstration, Appendix).

### M02 Training-only supervision: phonemes and a language token

**Usual approach:** Word labels in 19 of 19 earlier LRW or LRW-1000 decoders (Appendix); phoneme classifiers beat viseme classifiers for lip-read words in 2015 [[9]](#ref-9).

**State of the art:** 93.2% on LRW (2024, [later]) [[6]](#ref-6) with audio-token targets.

Phonemes let one output layer serve both languages (56 units, Sec. 4.1), but no word-class or character version is reported; the language token adds 1.14 and 0.54 points on LRW (Tables 3, 4)<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRW and LRW-1000 broadcast word clips | Public word-level benchmarks | – | standard |
| M02 Training-only supervision | Phoneme sequences (56 shared units) plus a language token | Word labels only; of 19 prior LRW / LRW-1000 decoders (19) | [[6]](#ref-6) 93.2% LRW, word labels plus audio-token targets (2024) | standard |
| M03 Training and adaptation | One model trained on the union of LRW and LRW-1000 | No joint training on real video of two languages; 1 prior multilingual lip reader (0) | – | ahead |
| M04 Use-time action | Voiced speech, video only | Voiced speech video | – | standard |
| M05 Sensors | Grayscale mouth crops, 88x88 random crops | Mouth crops from broadcast video | – | standard |
| M06 Processing and decoding | ResNet-18 front end, Transformer encoder, two-direction phoneme decoder | Word classification; of 19 prior LRW / LRW-1000 decoders (17) | [[6]](#ref-6) 93.2% LRW, no word boundaries (2024) | standard |
| M07 Lexicon and LM | No lexicon or language model; free phoneme strings | Closed-set word classification | – | standard |
| M08 Output | One phoneme string per word clip | Word class | – | standard |
| M09 Confirmation | None | None in offline studies | – | not applicable |
| M10 Correction | None | None in offline studies | – | not applicable |
| M11 Reference construction | Words converted to phoneme strings (Mandarin syllables without tones) | Corpus word labels | – | standard |
| M12 Evaluation | 1 - WER on phoneme strings, one value per row | Top-1 word classification accuracy, one value per system | – | standard |
| M13 Device and cost | Offline GPU; size not given | Offline GPU inference | – | standard |

## Where the claims outrun the evidence

- Table 5 ranks a model trained on LRW plus LRW-1000 against single-dataset classifiers (Sec. 4); the margins mix model gain with extra training data.
- Table 5 omits MS-TCN [[4]](#ref-4), public three and a half months earlier, which cuts the LRW lead from 2.30 to 2.02 points<!--calc-->.
- Beating a model pre-trained on LRS2-BBC and LRS3-TED is offered as support for multilingual training (Sec. 4.3), though encoder, decoder and scorer differ.
- Use for "three or more languages" (Sec. 5) is untested; the authors note only two datasets were available (Sec. 4).

## What the field needs next

- M03: an equal-data monolingual control on a front end at the 85% level.
- M06: the two-direction decoder on monolingual and sentence-level lip reading.
- M12: report how decoded strings outside the vocabulary are scored.

## Questions for the authors

- How are decoded phoneme strings outside the vocabulary scored, and do any two LRW words share a phoneme string?
- What are the parameter counts of the separate and synchronous decoders?
- How many runs stand behind each row, and which data chose the stopping point?

## Appendix: literature search

Target first public 2020-05 (arXiv v1, 8 May 2020; headline values identical in v4, BMVC 2020); prior means first public before 2019-11, [concurrent] 2019-11 to 2020-11, [later] after 2020-11.

- Population for M02 and M06: the word-level lip-reading decoders reporting top-1 accuracy on LRW or LRW-1000 in the topic table word-lipreading-phonetic-auxiliary-targets (241 records, each keeping its include or exclude decision, re-dated to this target), which also holds every LRW or LRW-1000 decoder the target cites; versions merged by real title, the target excluded. Included: 19 prior, 12 [concurrent], the rest [later]; the LRW and LRW-1000 records of the M06 topic table map onto this population. Known-item recall over the 11 LRW or LRW-1000 decoders the target cites: 1.0 (11 of 11).
- M02, word-lipreading-phonetic-auxiliary-targets. Inclusion rule: the population above, classified by training target: word labels only, dictionary phonetic units (phoneme or pinyin sequences, as main or auxiliary targets) or audio-derived targets; viseme recognition without word top-1 is outside. Topic-table counts: slot-filled 7 unique studies; keyword matches 241 unique studies. Design labels over the 19 prior decoders (confirmed): word labels only 19, dictionary phonetic units 0, audio-derived targets 0; [concurrent] 12: phonetic units 0. Outside the population, read: [[9]](#ref-9). State of the art: [[6]](#ref-6).
- M06, word-lipreading-temporal-backend. Inclusion rule: the population above, classified by output scheme: word classification, a sequence decoder generating left to right, or a sequence decoder generating in both directions; bidirectional recurrent encoders are not bidirectional decoders. Topic-table counts: slot-filled 7,345 unique studies; keyword matches 156 unique LRW or LRW-1000 studies; the topic table's known-item recall 1.0. Design labels over the 19 prior decoders (confirmed): word classification 17; left-to-right sequence decoder 2 ([[11]](#ref-11), [[12]](#ref-12), read at the decoder passage); both directions 0; [concurrent] 12: one left-to-right sequence decoder (the same group's policy-gradient model), none in both directions. Absence check over the whole collection with the terms right-to-left, R2L, backward decoder, bidirectional or bi-directional decoding, synchronous bidirectional and reverse-order decoding: 41 hits, all read at the matching passage: the target 1, [later] lip-reading papers 7, bidirectional recurrent networks, acoustic-feature or non-autoregressive decoders and a review 12, other uses 21; earlier works with the design 0. Outside the collection: [[7]](#ref-7). Standing anchors read: before 2019-11, 85.2% on LRW with LRS2 pre-training [[2]](#ref-2), 84.07% LRW-only [[17]](#ref-17) and 38.19% on LRW-1000 [[3]](#ref-3); [concurrent] [[4]](#ref-4); state of the art read: [[6]](#ref-6), [[13]](#ref-13).
- M03, single-shared-model-multilingual-lip-reading. Inclusion rule: lip-reading, VSR and AVSR text decoders whose own experiments train or test on two or more languages, labelled by how the languages are served (one shared visual-only model, one shared audio-visual model, a separate model per language, English output only), re-dated to this target; video-to-speech, perception studies and corpora without a decoder excluded. Topic-table counts: slot-filled 1,526 unique studies; keyword matches 79 unique studies; the topic table's known-item recall 0.86; this review's seed check 1 of 1. Re-dated: 1 prior multilingual text decoder, a phrase classifier with three GAN-generated Hindi phrases [[8]](#ref-8), read; 0 [concurrent]; 43 [later]. Keyword search over lip-reading papers first public before 2019-11 (multilingual, cross-lingual, bilingual, two languages, language-independent, language-agnostic, different languages, new language): 52 hits, all read at the matching passage; same design 0 (related: one language of a bilingual digit corpus, two English accents with switchable acoustic models, four video-to-speech systems).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Luo, M., Yang, S., Chen, X., Liu, Z., Shan, S. “Synchronous Bidirectional Learning for Multilingual Lip Reading.” *Proceedings of the British Machine Vision Conference (BMVC)*, 2020. doi:[10.5244/C.34.172](https://doi.org/10.5244/C.34.172). arXiv:[2005.03846](https://arxiv.org/abs/2005.03846). [wiki: arxiv-2005.03846](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.03846/article.md)
2. <a id="ref-2"></a>Courtney, L., Sreenivas, R. “Learning from Videos with Deep Convolutional LSTM Networks.” *arXiv preprint*, 2019. arXiv:[1904.04817](https://arxiv.org/abs/1904.04817). [wiki: arxiv-1904.04817](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.04817/article.md)
3. <a id="ref-3"></a>Yang, S., Zhang, Y., Feng, D., Yang, M., Wang, C., Xiao, J., et al. “LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild.” *2019 14th IEEE International Conference on Automatic Face & Gesture Recognition (FG 2019)*, 2019, 1-8. doi:[10.1109/FG.2019.8756582](https://doi.org/10.1109/FG.2019.8756582). arXiv:[1810.06990](https://arxiv.org/abs/1810.06990). [wiki: arxiv-1810.06990](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.06990/article.md)
4. <a id="ref-4"></a>Martinez, B., Ma, P., Petridis, S., Pantic, M. “Lipreading Using Temporal Convolutional Networks.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020. doi:[10.1109/ICASSP40776.2020.9053841](https://doi.org/10.1109/ICASSP40776.2020.9053841). arXiv:[2001.08702](https://arxiv.org/abs/2001.08702). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-temporal-convolutional-networks) [wiki: arxiv-2001.08702](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.08702/article.md)
5. <a id="ref-5"></a>Zhang, Y., Yang, S., Xiao, J., Shan, S., Chen, X. “Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition.” *IEEE International Conference on Automatic Face and Gesture Recognition (FG)*, 2020. doi:[10.1109/FG47880.2020.00134](https://doi.org/10.1109/FG47880.2020.00134). arXiv:[2003.03206](https://arxiv.org/abs/2003.03206). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition) [wiki: arxiv-2003.03206](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.03206/article.md)
6. <a id="ref-6"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Interspeech*, 2024. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: isca-ahn24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24_interspeech/article.md)
7. <a id="ref-7"></a>Zhou, L., Zhang, J., Zong, C. “Synchronous Bidirectional Neural Machine Translation.” *Transactions of the Association for Computational Linguistics*, 2019, 7, 91-105. doi:[10.1162/tacl_a_00256](https://doi.org/10.1162/tacl_a_00256). arXiv:[1905.04847](https://arxiv.org/abs/1905.04847).
8. <a id="ref-8"></a>Kumar, Y., Sahrawat, D., Maheshwari, S., Mahata, D., Stent, A., Yin, Y., et al. “Harnessing GANs for Zero-Shot Learning of New Classes in Visual Speech Recognition.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2020, 34(3). doi:[10.1609/aaai.v34i03.5649](https://doi.org/10.1609/aaai.v34i03.5649). arXiv:[1901.10139](https://arxiv.org/abs/1901.10139). [wiki: arxiv-1901.10139](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1901.10139/article.md)
9. <a id="ref-9"></a>Bear, H. L., Harvey, R. W., Lan, Y. “Finding Phonemes: Improving Machine Lip-Reading.” *International Conference on Auditory-Visual Speech Processing (AVSP)*, 2015. <https://www.isca-archive.org/avsp_2015/bear15_avsp.html> [wiki: isca-bear15_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bear15_avsp/article.md)
10. <a id="ref-10"></a>Stafylakis, T., Tzimiropoulos, G. “Combining Residual Networks with LSTMs for Lipreading.” *Interspeech*, 2017. doi:[10.21437/Interspeech.2017-85](https://doi.org/10.21437/Interspeech.2017-85). arXiv:[1703.04105](https://arxiv.org/abs/1703.04105). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/combining-residual-networks-with-lstms-for-lipreading) [wiki: arxiv-1703.04105](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1703.04105/article.md) [wiki: isca-stafylakis17-resnetlstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17-resnetlstm/article.md)
11. <a id="ref-11"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md)
12. <a id="ref-12"></a>Zhang, X., Cheng, F., Wang, S. “Spatio-Temporal Fusion Based Convolutional Sequence Learning for Lip Reading.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2019. doi:[10.1109/ICCV.2019.00080](https://doi.org/10.1109/ICCV.2019.00080). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/spatio-temporal-fusion-based-convolutional-sequence-learning-for-lip-reading) [wiki: cvf-zhang19-stfcsl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-zhang19-stfcsl/article.md)
13. <a id="ref-13"></a>Park, Y., Park, R., Park, H. “SwinLip: An Efficient Visual Speech Encoder for Lip Reading Using Swin Transformer.” *Neurocomputing*, 2025. doi:[10.1016/j.neucom.2025.130289](https://doi.org/10.1016/j.neucom.2025.130289). arXiv:[2505.04394](https://arxiv.org/abs/2505.04394). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/swinlip-an-efficient-visual-speech-encoder-for-lip-reading-using-swin-transformer) [wiki: arxiv-2505.04394](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.04394/article.md)
14. <a id="ref-14"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4(11), 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md)
15. <a id="ref-15"></a>Zinonos, A., Haliassos, A., Ma, P., Petridis, S., Pantic, M. “Learning cross-lingual visual speech representations.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10094585](https://doi.org/10.1109/ICASSP49357.2023.10094585). arXiv:[2303.09455](https://arxiv.org/abs/2303.09455). [later] [wiki: arxiv-2303.09455](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.09455/article.md)
16. <a id="ref-16"></a>Anwar, M., Shi, B., Goswami, V., Hsu, W., Pino, J., Wang, C. “MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation.” *Interspeech 2023*, 2023, 4064-4068. doi:[10.21437/Interspeech.2023-2279](https://doi.org/10.21437/Interspeech.2023-2279). arXiv:[2303.00628](https://arxiv.org/abs/2303.00628). [later] [wiki: arxiv-2303.00628](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.00628/article.md) [wiki: isca-anwar23-muavic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23-muavic/article.md) [wiki: isca-anwar23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23_interspeech/article.md)
17. <a id="ref-17"></a>Weng, X., Kitani, K. “Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading.” *British Machine Vision Conference (BMVC)*, 2019. arXiv:[1905.02540](https://arxiv.org/abs/1905.02540). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-spatio-temporal-features-with-two-stream-deep-3d-cnns-for-lipreading) [wiki: arxiv-1905.02540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1905.02540/article.md)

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
- [`components/M02/word-lipreading-phonetic-auxiliary-targets.csv`](../../components/M02/word-lipreading-phonetic-auxiliary-targets.csv): M02 topic "word-lipreading-phonetic-auxiliary-targets", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M03/single-shared-model-multilingual-lip-reading.csv`](../../components/M03/single-shared-model-multilingual-lip-reading.csv): M03 topic "single-shared-model-multilingual-lip-reading", every candidate paper with its decision (1526 slot-filled, 79 pattern match, usual design in 9, 5 read in full)
- [`components/M06/word-lipreading-temporal-backend.csv`](../../components/M06/word-lipreading-temporal-backend.csv): M06 topic "word-lipreading-temporal-backend", every candidate paper with its decision (7345 slot-filled, 156 pattern match, usual design in 115, 6 read in full)


## More reviews in Lip & face video

- [ASR is all you need: cross-modal distillation for lip reading](../asr-is-all-you-need-cross-modal-distillation-for-lip-reading/) (2020). ASR-teacher labels replaced transcribed-data alignment targets; standard: LRS2 parity holds, but effects differ across datasets, one WER each, and distillation is not isolated.
- [Audio-visual Multi-channel Recognition of Overlapped Speech](../audio-visual-multi-channel-recognition-of-overlapped-speech/) (2020). First to train a lip-steered microphone-array front end jointly with a lip-fed recognizer: 16.85% vs 39.07% WER on replayed two-talker speech; video in the recognizer alone gives most of that gain.
- [Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset](../audio-visual-recognition-of-overlapped-speech-for-the-lrs2-dataset/) (2020). Gated AV fusion for overlapped speech is standard: AV-driven fusion weights (2006) and mixture recognition with lips (2016) came first; 15.20% to 10.31% WER, no seeds; test interferers unstated.
- [Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition](../can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition/) (2020). Face Cutout is ahead but untested on mouth crops; the face RoI is standard, as face and mouth were compared before; the GRID 2.9% claim relies on an LM.
- [Deformation Flow Based Two-Stream Network for Lip Reading](../deformation-flow-based-two-stream-network-for-lip-reading/) (2020). Learned deformation-flow stream and two-way distillation: standard; flow ties PWC-Net in a like pipeline; 0.06-point LRW margin omits a prior 84.33%; LRW-1000 +3.74.
- [Disentangling Homophemes in Lip Reading using Perplexity Analysis](../disentangling-homophemes-in-lip-reading-using-perplexity-analysis/) (2020). First pre-trained language model as a lip-reading word stage, but tested only on perfect visemes from transcripts (18.0% LRS2 WER); no bigram baseline, and a later GRU halves the error.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
