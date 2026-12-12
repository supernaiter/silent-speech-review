# Understanding Pictograph with Facial Features: End-to-End Sentence-Level Lip Reading of Chinese

Zhang, X., Gong, H., Dai, X., Yang, F., Liu, N., Liu, M. · Proceedings of the AAAI Conference on Artificial Intelligence 33 (AAAI-19) · 2019 · [doi:10.1609/aaai.v33i01.33019211](https://doi.org/10.1609/aaai.v33i01.33019211)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | CCTV news anchors reading on air | Broadcast or read speech video |  | ● Standard (No new recording; broadcast footage.) |
| M02 Teacher signal | Pinyin letters converted from manuscripts | Derived phonetic or character labels |  | ● Standard (Toneless pinyin, no spaces.) |
| M03 Train / calibrate | Translator pretrained on 1,215,697 text sentences with injected pinyin errors; curriculum; scheduled sampling | Training on the target corpus |  | ● Standard (Extra text not given to baselines.) |
| M04 Use-time act | Overt Mandarin speech, audio unused | Overt speech video |  | ● Standard (As in the field.) |
| M05 Sensing | 120x120 gray lip crops, 25 fps | Lip crops from face video |  | ● Standard (As in the field.) |
| M06 Decoding | Pinyin-supervised CTC and translator pre-training, then joint visual-to-Hanzi training with CTC removed | Closed-set word or phrase HMMs; 2 prior Chinese lip-reading decoders | 2 of 2 | ▲ Ahead (First open-vocabulary Chinese sentence lip reading; pinyin stage's own gain not isolated.) |
| M07 Runtime aids | Learned translator as language model; beam width 6 | No external language model |  | ● Standard (Test sentences may occur in the pretraining text.) |
| M08 Output | Hanzi sentences | Characters or word classes |  | ● Standard (As in the field.) |
| M09 Confirmation | None | None in offline studies |  | – Not applicable (Offline study.) |
| M10 Correction | None | None in offline studies |  | – Not applicable (Offline study.) |
| M11 Eval reference | Broadcast manuscripts aligned automatically, checked by two persons | Subtitles or manuscripts |  | ● Standard (Corpus not released.) |
| M12 Evaluation | Random 7:1:2 split, speakers shared, no repeats, retrained baselines | Own split, one run each |  | ● Standard (Baselines decoded through the target's translator.) |
| M13 Hardware & limits | 4 GPUs, about 4 days of training; no inference cost | Not reported |  | – Not applicable (Offline study.) |

</details>

## Verdict

At publication LipCH-Net was, as the authors state [[1]](#ref-1) and CSSMCM confirms [[2]](#ref-2), the first open-vocabulary sentence-level Chinese lip reader: 50.2% Hanzi accuracy (49.8% character error<!--calc-->) on its own CCTV news split, against 36.7% for the authors' audio-free retraining of WLAS (Table 5); today, on the public CMLR corpus, a reimplementation with CTC replaced scores 34.07% CER [[2]](#ref-2), against 9.1% for Ma et al. trained on CMLR alone (8.1% with 1,520 hours of extra pre-training) [[3]](#ref-3). Processing and decoding (M06) is ahead as a first demonstration bounded to Chinese: the 2 earlier Chinese lip readers recognized closed sets of words or phrases [[4]](#ref-4), [[5]](#ref-5) (Appendix); a phonetic intermediate before words was already standard in English lip reading [[6]](#ref-6). The paper does not show that its pinyin stage carries the gain: the final model removes the CTC loss and feeds visual features, not pinyin, to the translator (§LipCH-Net Architecture), and no direct-character model with the same text is reported. The auxiliary text spans January 2015 to June 2017 and the test broadcasts April to October 2016, and no exclusion of test sentences is stated. Every speaker appears in every partition.

## Against the field, component by component

### M06 Processing and decoding: pinyin-supervised pre-training, then joint visual-to-Hanzi training

**Usual approach:** both earlier Chinese lip readers (Appendix) were HMM recognizers of closed sets: ten two-word phrases from one male speaker at 90% speaker-dependent [[4]](#ref-4), and words from the HIT Bi-CAV database at up to 65.9% speaker-dependent [[5]](#ref-5). Sentence-level English lip reading either predicted characters directly, LipNet with CTC [[7]](#ref-7) and WLAS with attention [[8]](#ref-8), or decoded phoneme or viseme units with a lexicon and language model [[6]](#ref-6); [concurrent] V2P maps video to phoneme distributions before a speech decoder [[9]](#ref-9). LipCH-Net pre-trains a CTC stage on pinyin letters (26 outputs; the example "jintiantianqihenhao" implies tones are absent, though the text does not say so) and a GRU translator on 1,215,697 auxiliary sentences with injected pinyin errors, then joins them with CTC removed.

**State of the art:** Ma et al. (2022) reach 9.1% CER on CMLR alone and 8.1±0.05% over ten runs with extra pre-training, with no phonetic intermediate [[3]](#ref-3); VALLR-Pin (2025), a preprint, reports 7.89% by adding a pinyin decoder and LLM refinement to that 9.10 model [[10]](#ref-10). Ma et al. list LipCH-Net at 34.0 [[3]](#ref-3), a fourfold gap<!--calc-->.

The three [concurrent] Mandarin decoders do not take the first demonstration away: LRW-1000 classifies words [[11]](#ref-11) and Zhou et al. output characters from audio and video [[12]](#ref-12). Of 56 [later] Mandarin decoders, 3 keep a pinyin cascade (CSSMCM, LipFormer [[13]](#ref-13), LinProVSR), 1 uses syllable pre-training [[14]](#ref-14), and 50 of the remaining 53 output characters directly (Appendix), LIBS at 31.27% CER [[15]](#ref-15). The only matched later test of the pinyin pipeline favours it: on CMLR one group's reimplementations give 34.07% against 38.93% for attention-to-characters WAS [[2]](#ref-2), a 4.86-point lead<!--calc--> without auxiliary text, and a tone stage lowers it to 32.48%, with video needed for tone [[2]](#ref-2). A [later] ablation removing phoneme and viseme supervision raises CMLR CER to 35.25% [[16]](#ref-16), so phonetic supervision helps, which is how the final LipCH-Net uses pinyin. Verdict: ahead under the first-demonstration rule for Chinese sentences; the evidence is one unreleased corpus with shared speakers and no repeated runs.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | CCTV news anchors reading on air | Broadcast or read speech video | – | standard |
| M02 Training-only supervision | Pinyin letters converted from manuscripts | Derived phonetic or character labels | – | standard |
| M03 Training and adaptation | Translator pretrained on 1,215,697 text sentences with injected pinyin errors; curriculum; scheduled sampling | Training on the target corpus | – | standard |
| M04 Use-time action | Overt Mandarin speech, audio unused | Overt speech video | – | standard |
| M05 Sensors | 120x120 gray lip crops, 25 fps | Lip crops from face video | – | standard |
| M06 Processing and decoding | Pinyin-supervised CTC and translator pre-training, then joint visual-to-Hanzi training with CTC removed | Closed-set word or phrase HMMs; 2 prior Chinese lip-reading decoders (2) | [[3]](#ref-3) (2022): CMLR CER 9.1% CMLR only, 8.1% with extra pre-training | ahead |
| M07 Lexicon and LM | Learned translator as language model; beam width 6 | No external language model | – | standard |
| M08 Output | Hanzi sentences | Characters or word classes | – | standard |
| M09 Confirmation | None | None in offline studies | – | not applicable |
| M10 Correction | None | None in offline studies | – | not applicable |
| M11 Reference construction | Broadcast manuscripts aligned automatically, checked by two persons | Subtitles or manuscripts | – | standard |
| M12 Evaluation | Random 7:1:2 split, speakers shared, no repeats, retrained baselines | Own split, one run each | – | standard |
| M13 Device and cost | 4 GPUs, about 4 days of training; no inference cost | Not reported | – | not applicable |

## Where the claims outrun the evidence

- "Outperforms the performance of all state-of-the-art lip reading frameworks" (Abstract) rests on Table 5, where retrained models emit pinyin that is turned into sentences "via our Pinyin-to-Hanzi model" (§Comparison), so their sentence accuracies share the target's translator; WLAS's 51.0% pinyin accuracy suggests it went the same way, and the paper does not say. The authors blame the missing audio (§Comparison).
- Table 4 and Table 5 give the final model 58.7% pinyin accuracy although its CTC output was removed (§LipCH-Net Architecture).
- Encoder attention over visual features adds 7.1 points, 43.1% to 50.2% (Table 4)<!--calc-->; auxiliary text lifts the translator alone from 35.4% to 39.8% (Table 4).
- Test sentences can occur in the pretraining text: the manuscripts cover the 2016 broadcast months (§Dataset, §Experiments of Pinyin-to-Hanzi).
- "Speaker agnostic" (§Dataset): every partition contains every speaker, while the [concurrent] LRW-1000 keeps "no or few overlapped speakers" [[11]](#ref-11).

## What the field needs next

- M06: pinyin-supervised and direct-character decoders trained on the same video and text, on a public Mandarin corpus.
- M07: language-stage text with test sentences removed.
- M12: speaker-disjoint partitions with run-to-run spread; the CCTV corpus released as promised (§Introduction).

## Questions for the authors

- Were test sentences removed from the 1.2 million auxiliary sentences<!--calc-->?
- How is the 58.7% pinyin accuracy computed once CTC is removed, and how does the CTC blank fit in 26 outputs?
- Did WLAS's Hanzi output pass through the auxiliary-pretrained translator?
- How many anchors are in each partition, and how many runs stand behind Table 4?

## Appendix: literature search

Target first public 2019-01 (AAAI-19, presented 27 January to 1 February 2019; online proceedings 2019-07-17); prior means first public before 2018-07, [concurrent] 2018-07 to 2019-07.

- M06, mandarin-lipreading-phonetic-intermediate (topic table extended for this review). Inclusion rule: the topic table's Mandarin lip-reading decoders (text-output lip-reading, VSR or AVSR systems that take lip or face video at test and report a Mandarin or Chinese result), extended to Chinese lip-reading decoders of any year and Mandarin audio-visual recognizers before 2019-08; versions merged by title; each study labelled by its intermediate design (whole phrases or word classes, direct characters, pinyin cascade, syllable auxiliary pre-training). Topic-table counts: slot-filled 7,345 unique studies; keyword matches 62 unique studies; known-item recall of the topic table 1.0. Population besides the target: 61 studies, 2 prior, 3 [concurrent], 56 [later]. Prior designs: closed-set word or phrase HMMs 2 of 2 (confirmed): Gao et al. [[4]](#ref-4) and Jun and Hua 2009, known through its description in [[5]](#ref-5). [Concurrent]: direct characters or word classes 3 (LRW-1000, Zhou et al., Su et al. 2018). [Later]: direct 50, pinyin cascade 3 (CSSMCM, LipFormer, LinProVSR), syllable auxiliary pre-training 1, no source text 2. Excluded: a face-model feature study on 78 isolated characters with no recognition result, and the continuous HIT-AVDB-II corpus, which reports only a speaker-identification baseline. Keyword scan of all collection texts dated before 2019 that name lip reading or audio-visual recognition together with Chinese or Mandarin (about 50 records): decoders found are Gao et al., LRW-1000 and Su et al.; the rest are perception, tone-perception, pronunciation-training, articulatory, enhancement and separation studies. Known-item recall of this scan 0.5 (Zhou et al., record dated 2019, and Jun and Hua, described only inside a thesis, missed; both added). English phonetic-intermediate context read: [[6]](#ref-6), [[9]](#ref-9). Read in full or at the matching passage: [[4]](#ref-4), [[8]](#ref-8), [[7]](#ref-7), [[11]](#ref-11), [[12]](#ref-12), [[17]](#ref-17), [[2]](#ref-2), [[15]](#ref-15), [[13]](#ref-13), [[14]](#ref-14), [[5]](#ref-5); state of the art: [[10]](#ref-10), [[3]](#ref-3), [[16]](#ref-16).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhang, X., Gong, H., Dai, X., Yang, F., Liu, N., Liu, M. “Understanding Pictograph with Facial Features: End-to-End Sentence-Level Lip Reading of Chinese.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2019, 33(01), 9211-9218. doi:[10.1609/aaai.v33i01.33019211](https://doi.org/10.1609/aaai.v33i01.33019211). Presented at AAAI-19 (27 January to 1 February 2019); online proceedings dated 2019-07-17. [wiki: doi-10.1609-aaai.v33i01.33019211](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v33i01.33019211/article.md)
2. <a id="ref-2"></a>Zhao, Y., Xu, R., Song, M. “A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading.” *Proceedings of the ACM Multimedia Asia (MMAsia '19)*, 2019, 1-6. doi:[10.1145/3338533.3366579](https://doi.org/10.1145/3338533.3366579). arXiv:[1908.04917](https://arxiv.org/abs/1908.04917). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cascade-sequence-to-sequence-model-for-chinese-mandarin-lip-reading) [wiki: arxiv-1908.04917](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.04917/article.md) [wiki: doi-10.1145-3338533.3366579](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3338533.3366579/article.md)
3. <a id="ref-3"></a>Ma, P., Petridis, S., Pantic, M. “Visual Speech Recognition for Multiple Languages in the Wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)
4. <a id="ref-4"></a>Gao, W., Ma, J., Wang, R., Yao, H. “Towards Robust Lipreading.” *Proc. 6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000. doi:[10.21437/ICSLP.2000-467](https://doi.org/10.21437/ICSLP.2000-467). [wiki: isca-gao00c_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gao00c_icslp/article.md)
5. <a id="ref-5"></a>Hassanat, A. B. “Visual Words for Automatic Lip-Reading.” *PhD thesis, University of Buckingham*, 2009. arXiv:[1409.6689](https://arxiv.org/abs/1409.6689). Describes Jun and Hua (2009), a Chinese word lip reader on the HIT Bi-CAV database. [wiki: arxiv-1409.6689](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1409.6689/article.md)
6. <a id="ref-6"></a>Thangthai, K., Harvey, R. “Improving Computer Lipreading via DNN Sequence Discriminative Training Techniques.” *Proc. Interspeech 2017*, 2017. doi:[10.21437/Interspeech.2017-106](https://doi.org/10.21437/Interspeech.2017-106). [wiki: isca-thangthai17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_interspeech/article.md) [wiki: isca-thangthai17-dnnsdt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17-dnnsdt/article.md) [wiki: isca-thangthai17_lipdnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_lipdnn/article.md) [wiki: isca-thangthai17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_lipread/article.md)
7. <a id="ref-7"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
8. <a id="ref-8"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017, 3444-3453. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md) [wiki: cvf-chung17-lipreadwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-chung17-lipreadwild/article.md)
9. <a id="ref-9"></a>Shillingford, B., Assael, Y., Hoffman, M. W., Paine, T., Hughes, C., Prabhu, U., et al. “Large-Scale Visual Speech Recognition.” *Proc. Interspeech 2019*, 2019. doi:[10.21437/Interspeech.2019-1669](https://doi.org/10.21437/Interspeech.2019-1669). arXiv:[1807.05162](https://arxiv.org/abs/1807.05162). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-visual-speech-recognition) [wiki: arxiv-1807.05162](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1807.05162/article.md)
10. <a id="ref-10"></a>Sun, C., Xie, D., Xie, W., Qin, B., Yang, H. “VALLR-Pin: Uncertainty-Factorized Visual Speech Recognition for Mandarin with Pinyin Guidance.” *arXiv preprint*, 2025. arXiv:[2512.20032](https://arxiv.org/abs/2512.20032). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vallr-pin-uncertainty-factorized-visual-speech-recognition-for-mandarin-with-pinyin-guidance) [wiki: arxiv-2512.20032](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.20032/article.md) [wiki: arxiv-2512-20032-vallrpin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512-20032-vallrpin/article.md)
11. <a id="ref-11"></a>Yang, S., Zhang, Y., Feng, D., Yang, M., Wang, C., Xiao, J., et al. “LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild.” *14th IEEE International Conference on Automatic Face & Gesture Recognition (FG 2019)*, 2019, 1-8. doi:[10.1109/FG.2019.8756582](https://doi.org/10.1109/FG.2019.8756582). arXiv:[1810.06990](https://arxiv.org/abs/1810.06990). [concurrent] [wiki: arxiv-1810.06990](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.06990/article.md)
12. <a id="ref-12"></a>Zhou, P., Yang, W., Chen, W., Wang, Y., Jia, J. “Modality Attention for End-to-End Audio-visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2019. doi:[10.1109/ICASSP.2019.8683733](https://doi.org/10.1109/ICASSP.2019.8683733). arXiv:[1811.05250](https://arxiv.org/abs/1811.05250). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/modality-attention-for-end-to-end-audio-visual-speech-recognition) [wiki: arxiv-1811.05250](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1811.05250/article.md)
13. <a id="ref-13"></a>Xue, F., Li, Y., Liu, D., Xie, Y., Wu, L., Hong, R. “LipFormer: Learning to Lipread Unseen Speakers Based on Visual-Landmark Transformers.” *IEEE Transactions on Circuits and Systems for Video Technology*, 2023, 33(9), 4507-4517. doi:[10.1109/TCSVT.2023.3282224](https://doi.org/10.1109/TCSVT.2023.3282224). arXiv:[2302.02141](https://arxiv.org/abs/2302.02141). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipformer-learning-to-lipread-unseen-speakers-based-on-visual-landmark-transformers) [wiki: arxiv-2302.02141](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.02141/article.md) [wiki: doi-10.1109-tcsvt.2023.3282224](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tcsvt.2023.3282224/article.md)
14. <a id="ref-14"></a>Dai, Y., Chen, H., Du, J., Ding, X., Ding, N., Jiang, F., et al. “Improving Audio-Visual Speech Recognition by Lip-Subword Correlation Based Visual Pre-training and Cross-Modal Fusion Encoder.” *IEEE International Conference on Multimedia and Expo (ICME)*, 2023, 2627-2632. doi:[10.1109/ICME55011.2023.00447](https://doi.org/10.1109/ICME55011.2023.00447). arXiv:[2308.08488](https://arxiv.org/abs/2308.08488). [later] [wiki: arxiv-2308.08488](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.08488/article.md)
15. <a id="ref-15"></a>Zhao, Y., Xu, R., Wang, X., Hou, P., Tang, H., Song, M. “Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2020, 34(04), 6917-6924. doi:[10.1609/aaai.v34i04.6174](https://doi.org/10.1609/aaai.v34i04.6174). arXiv:[1911.11502](https://arxiv.org/abs/1911.11502). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/hearing-lips-improving-lip-reading-by-distilling-speech-recognizers) [wiki: arxiv-1911.11502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.11502/article.md) [wiki: doi-10.1609-aaai.v34i04.6174](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v34i04.6174/article.md)
16. <a id="ref-16"></a>Yang, L., He, Y., Wu, F., Wang, S. “Cascade-Free Mandarin Visual Speech Recognition via Semantic-Guided Cross-Representation Alignment.” *arXiv preprint*, 2026. arXiv:[2603.21808](https://arxiv.org/abs/2603.21808). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/cascade-free-mandarin-visual-speech-recognition-via-semantic-guided-cross-representation-alignment) [wiki: arxiv-2603.21808](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.21808/article.md) [wiki: arxiv-2603-21808-mandarin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-21808-mandarin/article.md)
17. <a id="ref-17"></a>Hirose, K., Hu, X., Wang, X., Minematsu, N. “Tone Recognition of Continuous Speech of Standard Chinese Using Neural Network and Tone Nucleus Model.” *Proc. Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-600](https://doi.org/10.21437/Interspeech.2006-600). [wiki: isca-hirose06b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hirose06b_interspeech/article.md)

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
- [`components/M06/mandarin-lipreading-phonetic-intermediate.csv`](../../components/M06/mandarin-lipreading-phonetic-intermediate.csv): M06 topic "mandarin-lipreading-phonetic-intermediate", every candidate paper with its decision (7345 slot-filled, 62 pattern match, usual design in 1, 7 read in full)


## More reviews in Lip & face video

- [A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading](../a-cascade-sequence-to-sequence-model-for-chinese-mandarin-lip-reading/) (2019). Explicit tone stage is new in Mandarin lip reading but standard: no repeated runs, and its 1.59-point CER margin bundles tone with video attention; tone without video is worse (42.23%).
- [Automatic Detection of the Temporal Segmentation of Hand Movements in British English Cued Speech](../automatic-detection-of-the-temporal-segmentation-of-hand-movements-in-british-english-cued-speech/) (2019). First British English cued speech hand-position result (65.38%, four positions, one cuer); the diphthong timing adds about 2 points, with constants apparently fitted on the full dataset.
- [Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory](../automatic-lip-reading-system-based-on-deep-convolutional-neural-network-and-attention-based-long-sho/) (2019). No shared measure: 88.2% on a private six-speaker digit set split at random by clip. Attention over frames had a 2016 precedent, and its 3.3-point lead rests on one run.
- [Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition](../investigating-the-lombard-effect-influence-on-end-to-end-audio-visual-speech-recognition/) (2019). First speaker-independent lip-reading results on Lombard speech (25.0% vs 27.8% word error with Lombard training); it misstates the sign of the plain-trained Lombard result.
- [Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading](../learning-spatio-temporal-features-with-two-stream-deep-3d-cnns-for-lipreading/) (2019). Deep 3D and flow each had priors, only their pairing was new; Kinetics pre-training is new and carries the gain, unrepeated; the margin over the published 83.0% is 1.07.
- [Lip Reading Using Convolutional Neural Networks with and without Pre-Trained Models](../lip-reading-using-convolutional-neural-networks-with-and-without-data-augmentation/) (2019). 54.62% on AVLetters letters, about ten points below the best earlier same-split result without audio (65.13%); its model ranking is a test-set pick, its augmentation gain unsized.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
