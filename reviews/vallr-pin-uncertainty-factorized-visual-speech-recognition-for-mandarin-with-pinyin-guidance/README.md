# VALLR-Pin: Uncertainty-Factorized Visual Speech Recognition for Mandarin with Pinyin Guidance

Chang Sun, Dongliang Xie, Wanpeng Xie, Bo Qin, Hong Yang. arXiv preprint, 2025. [arXiv:2512.20032](https://arxiv.org/abs/2512.20032)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech video (CN-CVS, CNVSRC) | Voiced speech corpora |  | ● Standard (No participant action at training time.) |
| M02 Teacher signal | Character transcripts; toneless pinyin from text | Text labels |  | ● Standard (Pinyin labels derived from transcripts.) |
| M03 Train / calibrate | Supervised training; LLM LoRA on own errors | Supervised training |  | ● Standard (LLM tuning judged under M07.) |
| M04 Use-time act | Voiced speech; video only at test | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | RGB lip crops | Mouth crops |  | ● Standard (Unchanged.) |
| M06 Decoding | Parallel toneless-pinyin decoder, 397 units | Direct characters or words; of 46 prior | 40 of 46 | ● Standard (Joint pinyin and character loss in [@xue2023lipformer].) |
| M07 Runtime aids | Qwen3-4B with LoRA on N-best plus pinyin | No LLM stage; of 46 prior | 43 of 46 | ▲ Ahead (LLM decoder in [@liu2025leveraging]; no prior N-best rewriting.) |
| M08 Output | Mandarin characters | Characters |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | Mostly absent |  | – Not applicable (Offline study.) |
| M10 Correction | None | Mostly absent |  | – Not applicable (Offline study.) |
| M11 Eval reference | Appears to be the validation part of CNVSRC-Multi.Dev | Official test partitions |  | ✕ Not reported (v1 header says Eval, v2 says Dev.) |
| M12 Evaluation | One CER per system; no spread | One number per system |  | ● Standard (Self-collected set undescribed.) |
| M13 Hardware & limits | No latency or cost of the 4B stage | Mostly not reported |  | ✕ Not reported (LLM stage adds inference cost.) |

</details>

## Verdict

At first public in December 2025, VALLR-Pin's 28.39% CER on the multi-speaker CNVSRC development split with CNVSRC 2025 fixed-track data was the best published figure there, 3.52 points below the 31.91% challenge baseline [[1]](#ref-1)<!--calc-->; the best earlier challenge system had 43.23% there with less data [[2]](#ref-2). The 7.89% CMLR result added in the second version is 1.21 points below the 9.1% of Ma et al.'s CMLR-only model, which its 9.10% baseline matches, and 0.11 points below their best of ten runs, 8.0%, which used 1,520 h of extra audio-visual pre-training [[3]](#ref-3)<!--calc-->. The language stage (M07, ahead) is new by design: no earlier Mandarin lip reader in the Appendix rewrites an N-best list with predicted pinyin through an LLM fine-tuned on its own errors, and on the self-collected set it gives most of the measured gain (1.74 of 3.11 points), while on CNVSRC and CMLR the two stages are not separated<!--calc-->. The parallel pinyin decoder (M06) is standard, since LipFormer already trained pinyin and characters jointly [[4]](#ref-4). The weakest point is the test partition, which appears to be a development subset under a column the first version labels "Eval", and no run tests whether pinyin helps the LLM beyond the N-best list.

## Against the field, component by component

### M06 Processing: a parallel toneless-pinyin decoder

**Usual approach:** 40 of 46 earlier Mandarin lip-reading decoders decode characters or word classes with no pinyin target (Appendix). Three cascade pinyin into characters, LipCH-Net [[5]](#ref-5), CSSMCM [[6]](#ref-6) and LipFormer [[4]](#ref-4), and one pre-trains its front end on frame-level syllable labels [[7]](#ref-7). VALLR-Pin adds pinyin as a second decoder whose output does not feed the character decoder (Sec. II-B).

**State of the art:** On CMLR the best earlier value is Ma et al.'s 8.0% (2022; best of ten runs, mean 8.1±0.05, extra pre-training and an external-text language model) [[3]](#ref-3). The target adds both stages to the 9.10% model (Table II), so the decoder's share of the 1.21-point gain is unknown<!--calc-->.

LipFormer states: "We jointly optimize the loss function of these two processes" (Sec. III-G). The only evidence for the parallel layout is Table III: 38.60% to 37.23% on the self-collected set, 1.37 points or 3.5% relative<!--calc-->, with no CNVSRC, CMLR or cascade comparison. Verdict: standard.

### M07 Language: a LoRA-tuned LLM rewrites the N-best list with pinyin

**Usual approach:** 43 of 46 earlier Mandarin lip-reading decoders have no large language model stage and two have no source text (Appendix); the one with an LLM, Liu et al. [[8]](#ref-8), makes Qwen2.5 the decoder and trains it to polish its own first pass on a single speaker (Sec. 2.3). Language-model rescoring is older (GPT-2 in lip reading [[9]](#ref-9) and cued speech [[10]](#ref-10); LLM stages in brain-to-text decoding [[11]](#ref-11), [[12]](#ref-12)), and ROVER system combination appears in Mandarin audio-visual recognition [[13]](#ref-13). MONA LISA fine-tuned an LLM over recognizer outputs for silent EMG [[14]](#ref-14); VALLR [[15]](#ref-15) tunes on text-derived phonemes. Pinyin-conditioned LLM correction comes from Mandarin acoustic recognition, Li et al. 2025, the target's reference 16. VALLR-Pin trains on errors its own checkpoints make on the training set (Sec. II-C2).

**State of the art:** No other LLM result exists on the multi-speaker split (Appendix); Liu et al. reach 38.18% test CER (2025) on single-speaker CNVSRC.Single (Table 4) [[8]](#ref-8), a different task.

On the multi-speaker split, both stages together take the Paraformer baseline from 30.87% to 28.39%, 2.48 points or 8.0% relative (Table I)<!--calc-->. On the self-collected set the fine-tuned LLM gives 1.74 of the 3.11 points, and the zero-shot LLM adds 0.63 points of error (Table IV)<!--calc-->, as the authors warn erroneous pinyin "may amplify recognition errors" (Sec. I). Verdict: ahead by design, since no earlier Mandarin lip reader in the Appendix rewrites an N-best list with an LLM, and the closest, Liu et al., uses the LLM as the decoder.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech video (CN-CVS, CNVSRC) | Voiced speech corpora | – | standard |
| M02 Training-only supervision | Character transcripts; toneless pinyin from text | Text labels | – | standard |
| M03 Training and adaptation | Supervised training; LLM LoRA on own errors | Supervised training | – | standard |
| M04 Use-time action | Voiced speech; video only at test | Voiced speech | – | standard |
| M05 Sensors | RGB lip crops | Mouth crops | – | standard |
| M06 Processing and decoding | Parallel toneless-pinyin decoder, 397 units | Direct characters or words; of 46 prior (40) | [[3]](#ref-3) 8.0% CMLR CER, best of ten runs, 1,520 h pre-training, external-text LM | standard |
| M07 Lexicon and LM | Qwen3-4B with LoRA on N-best plus pinyin | No LLM stage; of 46 prior (43) | [[8]](#ref-8) 38.18% CER, single-speaker set | ahead |
| M08 Output | Mandarin characters | Characters | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | Appears to be the validation part of CNVSRC-Multi.Dev | Official test partitions | – | not reported |
| M12 Evaluation | One CER per system; no spread | One number per system | – | standard |
| M13 Device and cost | No latency or cost of the 4B stage | Mostly not reported | – | not reported |

## Where the claims outrun the evidence

- Test partition (Table I, p. 4): the 58.77% and 52.42% baseline rows equal the CNVSRC 2024 "Valid" values, not the Eval ones, 58.37% and 52.20% (Table 4) [[16]](#ref-16), so Table I appears to report the validation part of CNVSRC-Multi.Dev<!--calc-->. Sec. III-A (p. 3) calls that set "the official multi-speaker evaluation set" and lists CNVSRC.Dev for training without saying the held-out part was withheld.
- "Consistent improvements under multi-speaker conditions" (Sec. IV, p. 4) rests on one number per system on one split, with no spread; the three examples of Table V are the only support for pinyin guidance.
- "Stronger robustness" (p. 4) rests on a set of unreported size, whose split is called both "speaker-dependent" and "unseen-speaker" (p. 3).
- No challenge system is compared; the CNVSRC 2024 winner reported 34.29% on Eval with less data (Table 1) [[2]](#ref-2).

## What the field needs next

- M12: Eval or leaderboard results with the 2025 fixed-track data and seeds, to set the 2.48-point gain against run spread<!--calc-->.
- M07: on CNVSRC, an LLM without pinyin and one with oracle pinyin.
- M06: the pinyin decoder ablated on CNVSRC and CMLR, against a LipFormer-style cascade [[4]](#ref-4).

## Questions for the authors

- Which part of CNVSRC.Dev produced Table I, and was it excluded from training and the LLM's instruction data?
- What N-best size, beam width and prompt were used, and how many instruction pairs?
- How many seeds lie behind each number?
- What data does the "open" row (24.10%, Table I) add, and what does each stage contribute on CMLR?

## Appendix: literature search

Target first public 2025-12 (v1, 23 December 2025); prior means first public before 2025-06 by the month of the first arXiv version, [concurrent] 2025-06 to 2026-06.

- M06, mandarin-lipreading-phonetic-intermediate (topic table, appended). Inclusion rule: Mandarin lip-reading decoders (text-output lip-reading, VSR or AVSR systems that take lip or face video at test and report a result on a Mandarin corpus, including dataset and challenge papers with baseline decoders; surveys, analyses, citation-only mentions, synthesis and non-Mandarin decoders excluded), classified by how pinyin or syllables enter training. Counts: slot-filled 7,345; pattern match 62 unique studies. This review's population: 58 unique studies merged by title (46 prior, 9 [concurrent], 1 [later], 2 date unresolved); 34 candidate records excluded with reasons<!--calc-->. Prior designs: direct characters or word classes 40, pinyin cascade 3, syllable auxiliary pre-training 1, no source text 2 (pattern match), one of them the same group's earlier decoder [[17]](#ref-17). Read in full: [[5]](#ref-5), [[6]](#ref-6), [[4]](#ref-4), [[7]](#ref-7), [[3]](#ref-3). Known-item recall 1.0 (7 of 7 Mandarin decoders cited by the target).
- M07, llm-transcript-correction (topic table, appended). Inclusion rule: the same Mandarin lip-reading population, classified by the use-time language stage its method names (a large language model that decodes or rewrites the transcript, a text-side pinyin-to-character stage, ROVER, or none beyond beam search). Counts: slot-filled 119; pattern match 382 unique studies (all signals). Prior designs: large language model as decoder 1, LLM rewriting an N-best list 0, no large language model stage 43 (3 with a text-side pinyin-to-character stage, 1 with ROVER), no source text 2 (pattern match). Read in full: [[8]](#ref-8), [[2]](#ref-2), [[14]](#ref-14), [[18]](#ref-18), [[15]](#ref-15); earlier entries of the topic table: [[9]](#ref-9), [[10]](#ref-10), [[13]](#ref-13), [[11]](#ref-11), [[12]](#ref-12). Known-item recall 1.0 (1 of 1) in this population; 0.5 in the topic table's own seed set.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Sun, C., Xie, D., Xie, W., Qin, B., Yang, H. “VALLR-Pin: Uncertainty-Factorized Visual Speech Recognition for Mandarin with Pinyin Guidance.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2512.20032](https://doi.org/10.48550/arXiv.2512.20032). arXiv:[2512.20032](https://arxiv.org/abs/2512.20032). [wiki: arxiv-2512-20032-vallrpin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512-20032-vallrpin/article.md) [wiki: arxiv-2512.20032](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.20032/article.md)
2. <a id="ref-2"></a>Wang, H., Xie, L. “The NPU-ASLP System Description for Visual Speech Recognition in CNVSRC 2024.” *arXiv preprint*, 2024. arXiv:[2408.02369](https://arxiv.org/abs/2408.02369). [wiki: arxiv-2408.02369](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2408.02369/article.md)
3. <a id="ref-3"></a>Ma, P., Petridis, S., Pantic, M. “Visual Speech Recognition for Multiple Languages in the Wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md)
4. <a id="ref-4"></a>Xue, F., Li, Y., Liu, D., Xie, Y., Wu, L., Hong, R. “LipFormer: Learning to Lipread Unseen Speakers Based on Visual-Landmark Transformers.” *IEEE Transactions on Circuits and Systems for Video Technology*, 2023, 33(9), 4507-4517. doi:[10.1109/TCSVT.2023.3282224](https://doi.org/10.1109/TCSVT.2023.3282224). arXiv:[2302.02141](https://arxiv.org/abs/2302.02141). [wiki: arxiv-2302.02141](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.02141/article.md) [wiki: doi-10.1109-tcsvt.2023.3282224](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tcsvt.2023.3282224/article.md)
5. <a id="ref-5"></a>Zhang, X., Gong, H., Dai, X., Yang, F., Liu, N., Liu, M. “Understanding Pictograph with Facial Features: End-to-End Sentence-Level Lip Reading of Chinese.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2019, 33(01), 9211-9218. doi:[10.1609/aaai.v33i01.33019211](https://doi.org/10.1609/aaai.v33i01.33019211). [wiki: doi-10.1609-aaai.v33i01.33019211](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v33i01.33019211/article.md)
6. <a id="ref-6"></a>Zhao, Y., Xu, R., Song, M. “A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading.” *Proceedings of the ACM Multimedia Asia*, 2019, 1-6. doi:[10.1145/3338533.3366579](https://doi.org/10.1145/3338533.3366579). arXiv:[1908.04917](https://arxiv.org/abs/1908.04917). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cascade-sequence-to-sequence-model-for-chinese-mandarin-lip-reading) [wiki: arxiv-1908.04917](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.04917/article.md) [wiki: doi-10.1145-3338533.3366579](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3338533.3366579/article.md)
7. <a id="ref-7"></a>Dai, Y., Chen, H., Du, J., Ding, X., Ding, N., Jiang, F., et al. “Improving Audio-Visual Speech Recognition by Lip-Subword Correlation Based Visual Pre-training and Cross-Modal Fusion Encoder.” *IEEE International Conference on Multimedia and Expo (ICME)*, 2023, 2627-2632. doi:[10.1109/ICME55011.2023.00447](https://doi.org/10.1109/ICME55011.2023.00447). arXiv:[2308.08488](https://arxiv.org/abs/2308.08488). [wiki: arxiv-2308.08488](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.08488/article.md)
8. <a id="ref-8"></a>Liu, Z., Li, X., Guo, L., Li, L., Wang, D. “Leveraging Large Language Models in Visual Speech Recognition: Model Scaling, Context-Aware Decoding, and Iterative Polishing.” *arXiv preprint*, 2025. arXiv:[2506.02012](https://arxiv.org/abs/2506.02012). [wiki: arxiv-2506.02012](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02012/article.md)
9. <a id="ref-9"></a>Prajwal, K. R., Afouras, T., Zisserman, A. “Sub-word Level Lip Reading With Visual Attention.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2022. doi:[10.1109/CVPR52688.2022.00510](https://doi.org/10.1109/CVPR52688.2022.00510). arXiv:[2110.07603](https://arxiv.org/abs/2110.07603). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sub-word-level-lip-reading-with-visual-attention) [wiki: arxiv-2110.07603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2110.07603/article.md)
10. <a id="ref-10"></a>Sankar, S., Beautemps, D., Elisei, F., Perrotin, O., Hueber, T. “Investigating the dynamics of hand and lips in French Cued Speech using attention mechanisms and CTC-based decoding.” *Interspeech*, 2023, 4978-4982. doi:[10.21437/Interspeech.2023-1669](https://doi.org/10.21437/Interspeech.2023-1669). arXiv:[2306.08290](https://arxiv.org/abs/2306.08290). [wiki: arxiv-2306.08290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.08290/article.md)
11. <a id="ref-11"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620(7976), 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md)
12. <a id="ref-12"></a>Willett, F. R., Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E., et al. “Brain-to-Text Benchmark '24: Lessons Learned.” *arXiv preprint*, 2024. arXiv:[2412.17227](https://arxiv.org/abs/2412.17227). [wiki: arxiv-2412.17227](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17227/article.md)
13. <a id="ref-13"></a>Guo, P., Wang, H., Mu, B., Zhang, A., Chen, P. “The NPU-ASLP System for Audio-Visual Speech Recognition in MISP 2022 Challenge.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10097011](https://doi.org/10.1109/ICASSP49357.2023.10097011). arXiv:[2303.06341](https://arxiv.org/abs/2303.06341). [wiki: arxiv-2303.06341](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.06341/article.md)
14. <a id="ref-14"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2403.05583](https://doi.org/10.48550/arXiv.2403.05583). arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
15. <a id="ref-15"></a>Thomas, M., Fish, E., Bowden, R. “VALLR: Visual ASR Language Model for Lip Reading.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2025. doi:[10.1109/ICCV51701.2025.00273](https://doi.org/10.1109/ICCV51701.2025.00273). arXiv:[2503.21408](https://arxiv.org/abs/2503.21408). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vallr-visual-asr-language-model-for-lip-reading) [wiki: arxiv-2503.21408](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.21408/article.md) [wiki: iccv25-thomas_vallr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iccv25-thomas_vallr/article.md)
16. <a id="ref-16"></a>Liu, Z., Li, X., Chen, C., Li, L., Wang, D. “CNVSRC 2024: The Second Chinese Continuous Visual Speech Recognition Challenge.” *Interspeech 2025*, 2025. doi:[10.21437/Interspeech.2025-812](https://doi.org/10.21437/Interspeech.2025-812). arXiv:[2506.02010](https://arxiv.org/abs/2506.02010). [wiki: arxiv-2506.02010](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02010/article.md) [wiki: isca-liu25g-cnvsrc2024](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu25g-cnvsrc2024/article.md)
17. <a id="ref-17"></a>Luo, D., Xie, D., Zhang, Y., Xie, W., Sun, B. “Hard sample semantic reconstruction for Mandarin visual speech recognition.” *Digital Signal Processing*, 2025, 160, 105066. doi:[10.1016/j.dsp.2025.105066](https://doi.org/10.1016/j.dsp.2025.105066).
18. <a id="ref-18"></a>Liu, R., Yuan, H., Li, H. “Listening and Seeing Again: Generative Error Correction for Audio-Visual Speech Recognition.” *Information Fusion*, 2025. doi:[10.1016/j.inffus.2025.103077](https://doi.org/10.1016/j.inffus.2025.103077). arXiv:[2501.04038](https://arxiv.org/abs/2501.04038). [wiki: arxiv-2501.04038](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04038/article.md)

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
- [`components/M07/llm-transcript-correction.csv`](../../components/M07/llm-transcript-correction.csv): M07 topic "llm-transcript-correction", every candidate paper with its decision (119 slot-filled, 382 pattern match, usual design in 78, 4 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Cocktail-Party Audio-Visual Speech Recognition](../cocktail-party-audio-visual-speech-recognition/) (2025). Silent-face <unk> training, interferer and dialog augmentation and a recorded test are standard; the 67% gain is the fixed-chunk column, set by silent-face time.
- [CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization](../cogenav-versatile-audio-visual-representation-learning-via-contrastive-generative-synchronization/) (2025). Clean LRS2 audio-visual WER 1.27% was level with the best earlier result (1.4%); lip reading (22.0%, revised 20.5%) trailed RAVEn, and the noisy result is not compared with earlier systems.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
