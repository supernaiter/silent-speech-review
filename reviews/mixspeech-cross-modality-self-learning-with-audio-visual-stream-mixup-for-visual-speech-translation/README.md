# MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition

Xize Cheng, Linjun Li, Tao Jin, Rongjie Huang, Wang Lin, Zehan Wang, Huadai Liu, Ye Wang, Aoxiong Yin, Zhou Zhao. ICCV 2023 (arXiv, March 2023). [doi:10.1109/ICCV51070.2023.01442](https://doi.org/10.1109/ICCV51070.2023.01442) · [arXiv:2303.05309](https://arxiv.org/abs/2303.05309)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | TED talks, broadcast TV | Overt-speech corpora |  | ● Standard (AVMuST-TED: 706 h from TED and TEDx talks.) |
| M02 Teacher signal | Audio frames swapped into the video stream, Jensen-Shannon consistency | Audio-teacher distillation | 5 of 11 | ● Standard (STEMM's speech-text recipe moved to audio and video; mixing adds 0.3-0.8 BLEU over audio-only regularisation, one run.) |
| M03 Train / calibrate | AV-HuBERT LARGE; audio stage, then video | Pretrain, then fine-tune |  | ● Standard (Size of the labelled audio corpus for the low-resource rows not stated.) |
| M04 Use-time act | Video only at test | Video only |  | ● Standard (Audio used only in training.) |
| M05 Sensing | Lip-crop RGB video | Mouth-crop video |  | ● Standard (AV-HuBERT preprocessing.) |
| M06 Decoding | AV-HuBERT encoder-decoder | Transformer encoder-decoder |  | ● Standard (Taken from AV-HuBERT.) |
| M07 Runtime aids | Beam and LM not stated | LM stated per row |  | ✕ Not reported (Comparison rows mix decoding conditions.) |
| M08 Output | Es, Fr, It, Pt text from English lip video | No translation output | 0 of 460 | ▲ Ahead (First demonstration of video-only speech-to-text translation; MuAViC [concurrent] translates from audio-visual input.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | TED subtitles and translations | Corpus transcripts |  | ● Standard (Test sentences sampled at random per language.) |
| M12 Evaluation | One value per system; strong priors omitted | Matched-hours comparison |  | ▼ Behind (Below the matched-hours comparison of AV-HuBERT, Ma et al. and Prajwal et al.; lip-reading claim fails.) |
| M13 Hardware & limits | One RTX 3090 | Cost stated |  | ● Standard (Training steps stated.) |

</details>

## Verdict

MixSpeech was the first system to translate lip video into another language's text, 18.5 BLEU English-to-Spanish on its own AVMuST-TED [[1]](#ref-1); no later system reports on that set, and VSP-LLM reaches 22.7 on MuAViC's [[2]](#ref-2). Its lip reading sat below earlier results: 28.0% WER on LRS3 against 26.9% for its own backbone with self-training and 17.0% with non-public video [[3]](#ref-3), [[4]](#ref-4), 25.5 on LRS2 against 22.6 [[5]](#ref-5), and 11.1 on CMLR against 8.0 with public pretraining [[6]](#ref-6). LRS3 now stands at 12.8% (non-public data), 17.6% (public data, no language model) and 16.9% with one and synthetic video [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9). The output is ahead as a first demonstration: none of 460 earlier lip-reading studies outputs a translation (Appendix). The training scheme is standard: STEMM's speech-text mixing [[10]](#ref-10) moved to audio and video, adding 0.3 to 0.8 BLEU English-to-Spanish over plain audio regularisation (Sec. 4.5, Fig. 3). The gain over the AV-HuBERT translation baseline, +1.4 to +4.3 BLEU (Table 2), holds; the lip-reading claim fails on all three benchmarks.

## Against the field, component by component

### M08 Output: target-language text from lip video

**Usual approach:** none of the 460 earlier lip-reading and audio-visual recognition studies outputs a translation (Appendix).

**State of the art:** no later system reports on AVMuST-TED; on MuAViC, VSP-LLM (2024) [later] reaches 22.7 BLEU English-to-Spanish from video [[2]](#ref-2), a different test set.

The [concurrent] MuAViC translates from audio or audio-visual input only [[11]](#ref-11); the paper's references 54 and 57 generate talking faces or dubbing, with no lip input. The abstract's "+4.2" disagrees with Table 2 (18.5 against 14.2 gives 4.3<!--calc-->). Verdict: ahead, as a first demonstration; the closest earlier route, a lip reader plus text translation, is beaten in Table 2.

### M02 Training-only supervision: audio frames mixed into the visual stream

**Usual approach:** 5 of 11 earlier studies that use audio only in training distil from an audio or ASR teacher [[12]](#ref-12); the rest regress audio features, recall an audio memory, or drop whole streams [[3]](#ref-3); none mixes frames inside one sequence (Appendix).

**State of the art:** 21.5% on LRS3 with the same 433 labelled and 1,759 total hours (2026) [[8]](#ref-8); earlier, AV-HuBERT's self-training reached 26.9% on that data (2022) [[3]](#ref-3), against MixSpeech's 28.0% (Table 3).

STEMM [[10]](#ref-10), the paper's reference 18, already mixed two modalities segment by segment under a Jensen-Shannon term with an entropy-set ratio, MixSpeech's Eq. 4; Sec. 2.3's claim that earlier works used fixed ratios misdescribes it. New are the modality pair and frame-level swapping. Jensen-Shannon regularisation adds 0.6 BLEU (Table 4), with no repeated runs reported. Verdict: standard.

### M12 Evaluation: the comparison behind the lip-reading claim

**Usual approach:** LRS3 results are compared at matched labelled and unlabelled hours [[3]](#ref-3); Ma et al. report mean and spread over ten runs [[6]](#ref-6).

**State of the art:** 12.8% on LRS3 (2023) with non-public video [[7]](#ref-7) ([concurrent]); 17.6% public, no language model (2026) [[8]](#ref-8).

Table 3 omits AV-HuBERT's self-training rows, 26.9 and 28.6 [[3]](#ref-3), which MixSpeech's 28.0 and 28.6 do not beat. Its LRS2 25.5 matches Ma et al.'s public-data mean (25.8 ± 0.4) but trails Prajwal et al.'s 22.6 [[5]](#ref-5); on CMLR Ma et al. report 8.0 with public pretraining, 9.1 from CMLR alone [[6]](#ref-6), and the column headed WER holds character error rates. [Concurrent] RAVEn reaches 24.4% at 433 h and 24.8% at 30 h on the same data [[13]](#ref-13). The low-resource rows are not label-matched: the first stage trains on a "labeled audio corpus" of unstated size (App. B). Verdict: behind; AV-HuBERT, Ma et al. and Prajwal et al. compare at stated hours, AV-HuBERT the best, read.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | TED talks, broadcast TV | Overt-speech corpora | – | standard |
| M02 Training-only supervision | Audio frames swapped into the video stream, Jensen-Shannon consistency | Audio-teacher distillation (5) | 21.5% LRS3 at the same data (2026) [[8]](#ref-8) | standard |
| M03 Training and adaptation | AV-HuBERT LARGE; audio stage, then video | Pretrain, then fine-tune | – | standard |
| M04 Use-time action | Video only at test | Video only | – | standard |
| M05 Sensors | Lip-crop RGB video | Mouth-crop video | – | standard |
| M06 Processing and decoding | AV-HuBERT encoder-decoder | Transformer encoder-decoder | – | standard |
| M07 Lexicon and LM | Beam and LM not stated | LM stated per row | – | not reported |
| M08 Output | Es, Fr, It, Pt text from English lip video | No translation output (0) | – | ahead |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | TED subtitles and translations | Corpus transcripts | – | standard |
| M12 Evaluation | One value per system; strong priors omitted | Matched-hours comparison | 12.8% LRS3 [[7]](#ref-7); 17.6% public, no LM [[8]](#ref-8) | behind |
| M13 Device and cost | One RTX 3090 | Cost stated | – | standard |

## Where the claims outrun the evidence

- "Enhances speech translation in noisy environments" (Abstract) rests on means over SNRs from -20 to 20 dB; at 0 dB the AV-HuBERT audio model reaches 22.3 BLEU (Table 8), above MixSpeech's 18.5.
- Eq. 3 takes a video frame when p < φ, yet Sec. 3.4 says raising φ raises the audio share.
- Sec. 4.6 gives the En-Es step between Table 4's rows 2 and 3 as +0.6 for the Jensen-Shannon term and as -0.4 without mixed cross-entropy.
- Overlap of test talks or speakers with training or the TED-based LRS3 pretraining is not stated (Sec. 4.1).

## What the field needs next

- M08: video-only translation on a shared, speaker-disjoint test set such as MuAViC's.
- M02: frame mixing against AV-HuBERT self-training at equal labels, with repeated runs.
- M12: low-resource rows with the audio-stage label budget stated.

## Questions for the authors

- Which labelled audio corpus, and how many hours, train the first stage?
- Is φ in Eq. 3 the video share or the audio share?
- Is the CMLR column a character error rate?
- How many training runs lie behind Tables 2 to 4?

## Appendix: literature search

**M08, topic audio-visual-speech-translation-output.** Topic table population: 3,268 slot-filled, 1,049 pattern match (unique studies). Inclusion rule: the topic table's VSR/AVSR studies, dated against 2023-03 (prior before 2022-09, [concurrent] 2022-09 to 2023-09); main text searched for speech-to-text translation, speech translation, BLEU, AVST or VST; every prior, [concurrent] and date-unresolved hit decided at the matching passage on whether the system outputs a translation and from which input; BLEU as a transcription or captioning metric, related work, reviews, sign-language and speech-to-speech translation excluded. Prior 460 (9 keyword matches decided at the matching passage, 0 translation systems; 451 with no translation term in the main text); [concurrent] 57 (6 matches; 2 translation systems, MuAViC from audio and audio-visual input and Whisper prompting from audio); date unresolved 161 (3 matches, 0); [later] 370. Usual design: no translation output, 460 of 460 prior studies (full-text keyword matches, all decided); the target's references 54 and 57 are talking-face generation and dubbing. Recall step over the whole collection outside the population: 6 records, none a lip-to-text translation system. Read: [[11]](#ref-11) ([concurrent]), [[2]](#ref-2) ([later]). Known-item recall of this run 1.0 (5 of 5 known lip or audio-visual translation systems); earlier run of the topic table 1.0.

**M02, topic audio-knowledge-transfer-to-video.** Topic table population: 31 slot-filled, 54 pattern match (unique studies), plus AV-HuBERT, cited by the target. Inclusion rule: video-only recognizers or video-to-speech systems that use paired audio or a speech model only in training, labelled by how audio enters training; models needing audio at test, visual teachers, audio as output, voice activity detection, perception and animation studies excluded. Dated against 2023-03: prior 22 decided, 11 included (distillation from an audio or ASR teacher 5, audio feature or unit regression 3, audio memory 2, per-sequence stream dropout 1, frame mixing 0), 11 excluded. Keyword step over the whole collection for mixing, interpolating or swapping audio with visual streams, cross-modal mixup and frame-level modality dropout: 110 prior records, none mixing audio and visual frames in one recognition training sequence. Outside the collection: STEMM [[10]](#ref-10). Read: [[12]](#ref-12), [[3]](#ref-3), [[10]](#ref-10), [[8]](#ref-8) ([later]). Known-item recall of this run 0.6 (3 of 5 cited audio-to-video works; LiRA and AV-HuBERT lie outside the topic population and were added); earlier run of the topic table 1.0.

**M12, topic lrs3-visual-only-wer.** Topic table population: 6,960 slot-filled, 258 pattern match (unique studies). Inclusion rule: published rule (visual-only LRS3 WER); for this review, the matched-condition reference points for the target's LRS3, LRS2 and CMLR claims at 2023-03 (same backbone and data, any data, the LRS2 and CMLR results its table leaves out, and today's best), each read at its table; CMLR values are character error rates. Design check: AV-HuBERT, Ma et al. and Prajwal et al. compare at stated training hours (3 prior). Read: [[3]](#ref-3), [[6]](#ref-6), [[5]](#ref-5), [[4]](#ref-4), [[13]](#ref-13) ([concurrent]), [[7]](#ref-7) ([concurrent]), [[9]](#ref-9) ([concurrent]), [[8]](#ref-8) ([later]). Known-item recall of this run 0.83 (5 of 6 LRS2/LRS3 comparators of the target's Table 3; Conv-seq2seq lies outside the population); earlier run of the topic table 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Cheng, X., Li, L., Jin, T., Huang, R., Lin, W., Wang, Z., et al. “MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023, 15689-15699. doi:[10.1109/ICCV51070.2023.01442](https://doi.org/10.1109/ICCV51070.2023.01442). arXiv:[2303.05309](https://arxiv.org/abs/2303.05309). Target. [wiki: arxiv-2303.05309](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.05309/article.md) [wiki: cvf23-cheng_mixspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-cheng_mixspeech/article.md)
2. <a id="ref-2"></a>Yeo, J. H., Han, S., Kim, M., Ro, Y. M. “Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing.” *Findings of the Association for Computational Linguistics: EMNLP 2024*, 2024, 11391-11406. doi:[10.18653/v1/2024.findings-emnlp.666](https://doi.org/10.18653/v1/2024.findings-emnlp.666). arXiv:[2402.15151](https://arxiv.org/abs/2402.15151). Later; video-only En-X translation on MuAViC. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/where-visual-speech-meets-language-vsp-llm-framework-for-efficient-and-context-aware-visual-speech-p) [wiki: arxiv-2402.15151](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.15151/article.md) [wiki: acl-emnlp24-vspll](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-emnlp24-vspll/article.md)
3. <a id="ref-3"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). Prior; the target's backbone; 26.9% LRS3 WER with self-training at 433 h, 28.6% at 30 h. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
4. <a id="ref-4"></a>Serdyuk, D., Braga, O., Siohan, O. “Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video.” *Interspeech 2022*, 2022, 2833-2837. doi:[10.21437/Interspeech.2022-10920](https://doi.org/10.21437/Interspeech.2022-10920). arXiv:[2201.10439](https://arxiv.org/abs/2201.10439). Prior; 17.0% LRS3 WER with non-public video. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/transformer-based-video-front-ends-for-audio-visual-speech-recognition-for-single-and-multi-person-video) [wiki: arxiv-2201.10439](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.10439/article.md) [wiki: isca-serdyuk22-videofrontend](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-serdyuk22-videofrontend/article.md) [wiki: isca-serdyuk22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-serdyuk22_interspeech/article.md)
5. <a id="ref-5"></a>Prajwal, K. R., Afouras, T., Zisserman, A. “Sub-word Level Lip Reading With Visual Attention.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2022, 5152-5162. doi:[10.1109/CVPR52688.2022.00510](https://doi.org/10.1109/CVPR52688.2022.00510). arXiv:[2110.07603](https://arxiv.org/abs/2110.07603). Prior; LRS2 22.6% WER with 2,676 h including non-public video. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sub-word-level-lip-reading-with-visual-attention) [wiki: arxiv-2110.07603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2110.07603/article.md) [wiki: cvf-prajwal22-subword-vtp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-prajwal22-subword-vtp/article.md) [wiki: cvpr22-prajwal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvpr22-prajwal/article.md)
6. <a id="ref-6"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Prior; CMLR 9.1% CER and LRS2 25.5% WER, ten runs each. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)
7. <a id="ref-7"></a>Chang, O., Liao, H., Serdyuk, D., Shah, A., Siohan, O. “Conformer is All You Need for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10136-10140. doi:[10.1109/ICASSP48485.2024.10446532](https://doi.org/10.1109/ICASSP48485.2024.10446532). arXiv:[2302.10915](https://arxiv.org/abs/2302.10915). Concurrent; 12.8% LRS3 WER with about 100,000 h of non-public video. [concurrent] [wiki: arxiv-2302.10915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.10915/article.md)
8. <a id="ref-8"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Later; 17.6% LRS3 WER with public data. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/pay-attention-to-ctc-fast-and-robust-pseudo-labelling-for-unified-speech-recognition) [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
9. <a id="ref-9"></a>Liu, X., Lakomkin, E., Vougioukas, K., Ma, P., Chen, H., Xie, R., et al. “SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18806-18815. doi:[10.1109/CVPR52729.2023.01803](https://doi.org/10.1109/CVPR52729.2023.01803). arXiv:[2303.17200](https://arxiv.org/abs/2303.17200). Concurrent; 16.9% LRS3 WER with public data, external LM and synthetic video. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/synthvsr-scaling-up-visual-speech-recognition-with-synthetic-supervision) [wiki: arxiv-2303.17200](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.17200/article.md) [wiki: cvf23-liu_synthvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-liu_synthvsr/article.md)
10. <a id="ref-10"></a>Fang, Q., Ye, R., Li, L., Feng, Y., Wang, M. “STEMM: Self-learning with Speech-text Manifold Mixup for Speech Translation.” *Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics (ACL)*, 2022, 7050-7062. doi:[10.18653/v1/2022.acl-long.486](https://doi.org/10.18653/v1/2022.acl-long.486). arXiv:[2203.10426](https://arxiv.org/abs/2203.10426). Prior; cited by the target as [18]; speech-text mixup with Jensen-Shannon self-learning and an uncertainty-aware mixup ratio.
11. <a id="ref-11"></a>Anwar, M., Shi, B., Goswami, V., Hsu, W., Pino, J., Wang, C. “MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation.” *Interspeech 2023*, 2023, 4064-4068. doi:[10.21437/Interspeech.2023-2279](https://doi.org/10.21437/Interspeech.2023-2279). arXiv:[2303.00628](https://arxiv.org/abs/2303.00628). Concurrent; speech-to-text translation from audio and audio-visual input. [concurrent] [wiki: arxiv-2303.00628](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.00628/article.md) [wiki: isca-anwar23-muavic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23-muavic/article.md) [wiki: isca-anwar23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23_interspeech/article.md)
12. <a id="ref-12"></a>Mabrouk, H., Abugabal, O., Sakr, N., Eraqi, H. M. “Lip-Listening: Mixing Senses to Understand Lips using Cross Modality Knowledge Distillation for Word-Based Models.” *arXiv preprint*, 2022. arXiv:[2207.05692](https://arxiv.org/abs/2207.05692). Prior; audio-teacher distillation for word-level lip reading; mixup between video samples. [wiki: arxiv-2207.05692](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.05692/article.md)
13. <a id="ref-13"></a>Haliassos, A., Ma, P., Mira, R., Petridis, S., Pantic, M. “Jointly Learning Visual and Auditory Speech Representations from Raw Data.” *International Conference on Learning Representations (ICLR)*, 2023. arXiv:[2212.06246](https://arxiv.org/abs/2212.06246). Concurrent; 24.4% / 24.8% LRS3 WER at 433 / 30 labelled hours with self-training. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/jointly-learning-visual-and-auditory-speech-representations-from-raw-data) [wiki: arxiv-2212.06246](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.06246/article.md)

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
- [`components/M02/audio-knowledge-transfer-to-video.csv`](../../components/M02/audio-knowledge-transfer-to-video.csv): M02 topic "audio-knowledge-transfer-to-video", every candidate paper with its decision (31 slot-filled, 54 pattern match, usual design in 40, 8 read in full)
- [`components/M08/audio-visual-speech-translation-output.csv`](../../components/M08/audio-visual-speech-translation-output.csv): M08 topic "audio-visual-speech-translation-output", every candidate paper with its decision (3268 slot-filled, 1049 pattern match, usual design in 552, 3 read in full)
- [`components/M12/lrs3-visual-only-wer.csv`](../../components/M12/lrs3-visual-only-wer.csv): M12 topic "lrs3-visual-only-wer", every candidate paper with its decision (6960 slot-filled, 258 pattern match, usual design in 18, 1 read in full)


## More reviews in Lip & face video

- [Audio-Visual Efficient Conformer for Robust Speech Recognition](../audio-visual-efficient-conformer-for-robust-speech-recognition/) (2023). Intermediate CTC and Efficient Conformer back-ends: standard, each shown once; LRS3 1.8% is not state of the art on public data against prior AV-HuBERT 1.4%.
- [Audio-visual video-to-speech synthesis with synthesized input audio](../audio-visual-video-to-speech-synthesis-with-synthesized-input-audio/) (2023). A second synthesis pass on first-pass speech and modality dropout are standard; gains are small and inconsistent, earlier systems keep lower WER, and no equal-training control exists.
- [Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels](../auto-avsr-audio-visual-speech-recognition-with-automatic-labels/) (2023). ASR transcripts as training labels are standard (Afouras 2020, Ma 2022); scale cuts LRS3 VSR WER to 19.1%, but no run spread is reported and USR 2.0 reaches 17.6%.
- [AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations](../av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ/) (2023). AV-data2vec moves data2vec's EMA-teacher objective into one AV encoder: standard, as concurrent AV2vec matched it; targets are audio-only and an ASR tie undercuts 'all settings'.
- [AVFormer: Injecting Vision into Frozen Speech Models for Zero-Shot AV-ASR](../avformer-injecting-vision-into-frozen-speech-models-for-zero-shot-av-asr/) (2023). First AV-ASR results from web pseudo-labels alone on three benchmarks, since passed (VisSpeech 16.6% vs 7.6% word error); the frozen-recogniser recipe carries the gain, video adds little.
- [Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition](../cross-modal-global-interaction-and-local-alignment-for-audio-visual-speech-recognition/) (2023). Cross-attention with a bottleneck and AV contrastive alignment are standard; the Transformer baseline trails the published from-scratch row, cutting its noisy gain to 9.8%.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
