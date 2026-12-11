# Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations

Jeong Hun Yeo, Minsu Kim, Chae Won Kim, Stavros Petridis, Yong Man Ro. ICCV 2025. [doi:10.1109/ICCV51701.2025.00630](https://doi.org/10.1109/ICCV51701.2025.00630) [arXiv:2503.06273](https://arxiv.org/abs/2503.06273)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech (TED, LRS3, VoxCeleb2, AVSpeech) | Voiced speech |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Automatic labels romanized by GPT-4o-mini | Native-script transcripts, 23 of 24 prior | 23 of 24 | ● Standard (Automatic labels as in [@yeo2024autolabels] and [@burchi2024multilingual]; Roman targets tested only as text round trips.) |
| M03 Train / calibrate | Frozen AV-Romanizer; QLoRA on the LLM | Frozen encoder with LoRA LLM |  | ● Standard (As in [@yeo2024vspllm].) |
| M04 Use-time act | Voiced speech; MUSAN noise in training | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Mouth video plus audio | Camera plus microphone |  | ● Standard (Video adds little in clean zero-shot tests (v2 Sec. 5.4, two languages).) |
| M06 Decoding | AV encoder to Roman text; held-out languages | Transcribed speech per language, 23 of 24 prior | 23 of 24 | ● Standard (Held-out open-vocabulary recognition 0 of 24 prior; recipe from [@zhao2025mmszeroshot]; video gain shown only in figures.) |
| M07 Runtime aids | LLM de-romanizes; language named in prompt | No LLM; one language per model, 15 of 24 prior | 15 of 24 | ● Standard (Language given as in [@kim2024efficient] and [@burchi2024multilingual]; VSP-LLM [@yeo2024vspllm] names the language in an LLM prompt; no lexicon comparison.) |
| M08 Output | Text in the original script | Text |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | Mostly absent |  | – Not applicable (Offline recognition.) |
| M10 Correction | None | Mostly absent |  | – Not applicable (Offline recognition.) |
| M11 Eval reference | MuAViC test; LRS3 for English | Public split |  | ● Standard (Unchanged.) |
| M12 Evaluation | No spread reported | No spread, 18 of 24 prior | 18 of 24 | ● Standard (No spread reported; Fast Conformer left out of Table 2.) |
| M13 Hardware & limits | No cost or latency reported | Rarely reported |  | ✕ Not reported (Not reported.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes three components: Roman-text targets made by GPT-4o-mini (M02), an audio-visual encoder that outputs Roman characters so a language with no training speech can be recognized (M06), and an LLM that turns Roman text into the script of a language named in the prompt (M07). The recipe is MMS Zero-shot [[2]](#ref-2) moved from audio to audio-visual input, which the authors credit (Sec. 2.2). No prior multilingual VSR or AVSR study recognizes a held-out language with an open vocabulary (0 of 24, Appendix), yet M06 is standard: the one change, lip video, is shown only in v2 figures for two languages, comparable to audio in clean speech (v2 Sec. 5.4). Language-given decoding (M07) and language-identified automatic labels (M02) come from the same group's priors [[3]](#ref-3) [[4]](#ref-4). Its German "state-of-the-art" 27.8% WER loses to the cited Fast Conformer [[5]](#ref-5), left out of Table 2, at 23.6% (clean; Zero-AVSR's test noise unstated).

## Against the field, component by component

### M06 Processing: Roman-character encoder for languages with no training speech

**Usual approach:** 23 of 24 prior multilingual VSR and AVSR studies train on transcribed speech of every language they recognize; 2 share phonemes or units across languages [[6]](#ref-6) [[7]](#ref-7) (Appendix).

**State of the art:** MMS Zero-shot (2024), audio only, has error (CER, 100 unseen languages, lexicon decoding) "only 2.5x higher compared to in-domain supervised baselines" (Abstract).

Zero-AVSR adds lip video; held-out tests cover 8 languages (Sec. 5.2) and 12 Table 4 runs. The GPT-4o-mini cascade averages 40.6% CER against 19.5% when the language is seen; per-language ratios run 1.3–3.8<!--calc-->. The authors report that "both models exhibit comparable performance under clean environment" and that the gain grows as SNR falls (v2 Sec. 5.4, Spanish and Russian, figures only). The unified, "improved" model (Sec. 1) averages 47.5%<!--calc-->; it beats only the same-LLM cascade, at 65.7% (<!--calc-->v2 Table 7). The authors call the two "not directly comparable due to their different LLMs" (Sec. 5.2) and find "the vast majority of errors stem from mis-romanization stage" (v2 Sec. 5.6). Verdict: standard.

### M07 Lexicon and LM: LLM de-romanization with the language named in the prompt

**Usual approach:** Of 24 prior studies, none uses an LLM at use time; 15 output one language per model, 6 use one joint model, 2 are given the language [[3]](#ref-3) [[5]](#ref-5) and 1 infers it [[8]](#ref-8) (Appendix).

**State of the art:** Afouras et al. [[9]](#ref-9) (2020) identify the language from lip video alone, up to 84% over 14 languages with 30 s of input (chance 7%, Sec. 5).

The prompt names the target language (Figs. 1b and 2), by an unstated source at test time. MMS Zero-shot decodes with a lexicon (Fig. 1 caption); Tables 2–3 hold no lexicon run on the same encoder output. The same group's VSP-LLM [[10]](#ref-10) already names the output language in an LLM instruction (Sec. 3.3). The authors note "Language coverage depends on LLM support" (v2 Limitation). VALLR [[11]](#ref-11) [concurrent] also converts phonemes with an LLM. Verdict: standard.

### M02 Training-only supervision: GPT-4o-mini romanization of automatic labels

**Usual approach:** 23 of 24 prior studies train on native-script transcripts; 3 add automatic transcripts of language-identified VoxCeleb2 and AVSpeech video, including the same group's [[4]](#ref-4) (Sec. 1) (Appendix). None uses Roman targets.

**State of the art:** Fast Conformer (2024): generated transcripts cut multilingual AV German WER from 46.8% to 23.6% (clean MuAViC, Table 4).

The authors credit two of these priors [[4]](#ref-4) [[5]](#ref-5) (Sec. 3.1). Roman targets are tested only as text round trips, 13.1% CER on Arabic (Table 1). Verdict: standard.

### M12 Evaluation: no spread and a German claim beaten by a cited prior

**Usual approach:** 18 of 24 prior studies report no run spread or interval (Appendix).

**State of the art:** mWhisper-Flamingo [[12]](#ref-12) [concurrent] (2025), one model on all MuAViC languages, reports 0.88% English and 20.4% non-English average WER on clean audio (Table I).

Zero-AVSR trained on all languages averages 29.9% over the same eight<!--calc-->, test noise unstated; Fast Conformer, clean, beats it on all 5 shared languages<!--calc-->. No table reports spread. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech (TED, LRS3, VoxCeleb2, AVSpeech) | Voiced speech | – | standard |
| M02 Training-only supervision | Automatic labels romanized by GPT-4o-mini | Native-script transcripts, 23 of 24 prior (confirmed 23) | [[5]](#ref-5) German 46.8% to 23.6% WER | standard |
| M03 Training and adaptation | Frozen AV-Romanizer; QLoRA on the LLM | Frozen encoder with LoRA LLM | – | standard |
| M04 Use-time action | Voiced speech; MUSAN noise in training | Voiced speech | – | standard |
| M05 Sensors | Mouth video plus audio | Camera plus microphone | – | standard |
| M06 Processing and decoding | AV encoder to Roman text; held-out languages | Transcribed speech per language, 23 of 24 prior (confirmed 23) | [[2]](#ref-2) audio only, CER 2.5x supervised | standard |
| M07 Lexicon and LM | LLM de-romanizes; language named in prompt | No LLM; one language per model, 15 of 24 prior (confirmed 15) | [[9]](#ref-9) visual language ID, 84% | standard |
| M08 Output | Text in the original script | Text | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | MuAViC test; LRS3 for English | Public split | – | standard |
| M12 Evaluation | No spread reported | No spread, 18 of 24 prior (confirmed 18) | [[12]](#ref-12) non-English 20.4% [concurrent] | standard |
| M13 Device and cost | No cost or latency reported | Rarely reported | – | not reported |

## Where the claims outrun the evidence

- "First zero-shot AVSR framework" (Sec. 1) holds (Appendix), within the authors' footnote: zero-shot covers "the speech modeling component" only (Sec. 1).
- Table 2 heads trained models "Zero-Shot", though Sec. 5.1 groups them by Roman output; Table 3 lacks an external zero-shot baseline.
- English 1.5% trails Fast Conformer's English-only model at 0.8% on LRS3 (Sec. 3.3).
- Table 4 isolates hours only at 8 languages (Russian 62.3% to 61.0%); from 8 to 81 languages hours rise too (61.0% to 40.0%).
- Table 6 repeats the related-language result of the cited [[13]](#ref-13); adding Turkish raises French CER from 55.8% to 61.0%.

## What the field needs next

- M06: held-out languages with and without video, in noise, as numbers; tonal languages (v2 Limitation).
- M07: LLM against lexicon on identical Roman output, language inferred.
- M12: seeds.

## Questions for the authors

- How is the language chosen at test time, and where does Task 2's held-out Roman text come from?
- Which lexicon and language model produce the MMS Zero-shot row?
- What noise level do Tables 2–7 use?

## Appendix: literature search

- Setting, the same for every topic: VSR and AVSR decoders with text output that share or transfer a model across two or more languages; separate per-benchmark models (e.g., SyncVSR, prior) are excluded, as they test no cross-language step. Dated against 2025-03: prior before 2024-09, [concurrent] 2024-09 to 2025-09, [later] after 2025-09. Sources: 95 unique studies matching the multilingual lip-reading search terms, the published lip-reading and output-language tables, and term searches over the whole collection. 172 studies: 24 prior, 5 [concurrent], 1 [later] included; 142 excluded (translation, speech or language-label output: VSP-LLM, Whisper-Flamingo, AV2AV, Afouras 2020); 0 unclassified.
- M06, language-agnostic-intermediate-zero-shot-language-avsr. Inclusion rule: the setting above, by what each study needs from the language it recognizes. Of 24 prior: open-vocabulary held-out language 0; synthetic target-language video 1 [[14]](#ref-14); shared phonetic or unit intermediate 2; romanized intermediate 0. [Concurrent] 0 of 5, [later] 0 of 1. Term search (unseen or held-out language, zero-shot language, romanization, uroman, transliteration, pinyin): 52 studies, 38 outside the 95; sample of 30: none in the population. Single-language precedent: Pinyin then characters for Mandarin [[15]](#ref-15). Audio-only zero-shot-language ASR (ASR2K and an allophone recognizer, target Sec. 2.2; MMS Zero-shot) is excluded for lacking video; MMS Zero-shot is the design origin. XLAVS-R [[16]](#ref-16) means zero-shot across modalities (Sec. 1). Same-group priors 7 (6 in the population, plus VSP-LLM); the target cites all but [[8]](#ref-8).
- M07, multilingual-output-language-selection (published table, appended; 119 slot-filled, its own 24-study setting unchanged). Inclusion rule: the setting above, by how the output language is set. Of 24 prior: one language per model 15; joint model 6; language given 2; inferred 1; LLM at use time 0. Term search (LLM, LLaMA or GPT with multilingual terms): 56 studies, 35 outside the 95; sample of 30: none in the population; before 2024-09 SynesLM and VSP-LLM use an LLM only for translation.
- M02, romanized-and-automatic-label-supervision-multilingual-avsr. Inclusion rule: the setting above, by transcript source. Of 24 prior: native-script 23; automatic 3; Roman 0 (term search as for M06).
- M12, multilingual-avsr-run-spread-and-zero-shot-baselines. Inclusion rule: the setting above. Run spread 2 [[17]](#ref-17) [[18]](#ref-18); bootstrap intervals 3 [[19]](#ref-19); spread over participants 1; none 18.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Yeo, J. H., Kim, M., Kim, C. W., Petridis, S., Ro, Y. M. “Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2025, 6693-6703. doi:[10.1109/ICCV51701.2025.00630](https://doi.org/10.1109/ICCV51701.2025.00630). arXiv:[2503.06273](https://arxiv.org/abs/2503.06273). First public as arXiv:2503.06273 (2025-03); ICCV 2025 version, with arXiv v2 for the supplementary material. [wiki: cvf-yeo25-zeroavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-yeo25-zeroavsr/article.md) [wiki: iccv25-yeo_zeroavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iccv25-yeo_zeroavsr/article.md) [wiki: arxiv-2503.06273](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.06273/article.md)
2. <a id="ref-2"></a>Zhao, J., Pratap, V., Auli, M. “Scaling A Simple Approach to Zero-Shot Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10888774](https://doi.org/10.1109/ICASSP49660.2025.10888774). arXiv:[2407.17852](https://arxiv.org/abs/2407.17852). Prior; audio-only; design origin of the romanized zero-shot recipe.
3. <a id="ref-3"></a>Kim, M., Yeo, J. H., Park, S. J., Rha, H., Ro, Y. M. “Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation.” *Proceedings of the 32nd ACM International Conference on Multimedia*, 2024, 1311-1320. doi:[10.1145/3664647.3681221](https://doi.org/10.1145/3664647.3681221). arXiv:[2401.09802](https://arxiv.org/abs/2401.09802). Prior; same group. [wiki: arxiv-2401.09802](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.09802/article.md)
4. <a id="ref-4"></a>Yeo, J. H., Kim, M., Watanabe, S., Ro, Y. M. “Visual Speech Recognition for Languages with Limited Labeled Data Using Automatic Labels from Whisper.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10471-10475. doi:[10.1109/ICASSP48485.2024.10446720](https://doi.org/10.1109/ICASSP48485.2024.10446720). arXiv:[2309.08535](https://arxiv.org/abs/2309.08535). Prior; same group. [wiki: arxiv-2309.08535](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.08535/article.md)
5. <a id="ref-5"></a>Burchi, M., Puvvada, K. C., Balam, J., Ginsburg, B., Timofte, R. “Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10211-10215. doi:[10.1109/ICASSP48485.2024.10445891](https://doi.org/10.1109/ICASSP48485.2024.10445891). arXiv:[2405.12983](https://arxiv.org/abs/2405.12983). Prior. [wiki: arxiv-2405.12983](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.12983/article.md)
6. <a id="ref-6"></a>Luo, M., Yang, S., Chen, X., Liu, Z., Shan, S. “Synchronous Bidirectional Learning for Multilingual Lip Reading.” *British Machine Vision Conference (BMVC)*, 2020. doi:[10.5244/C.34.172](https://doi.org/10.5244/C.34.172). arXiv:[2005.03846](https://arxiv.org/abs/2005.03846). Prior. [wiki: arxiv-2005.03846](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.03846/article.md)
7. <a id="ref-7"></a>Kim, M., Yeo, J. H., Choi, J., Ro, Y. M. “Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023, 15313-15325. doi:[10.1109/ICCV51070.2023.01409](https://doi.org/10.1109/ICCV51070.2023.01409). arXiv:[2308.09311](https://arxiv.org/abs/2308.09311). Prior; same group. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-for-low-resource-languages-by-learning-and-combining-general-speech-knowledge-and-langua) [wiki: arxiv-2308.09311](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.09311/article.md) [wiki: cvf-kim23-lowresource-lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-kim23-lowresource-lipread/article.md) [wiki: cvf23-kim_lowres](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-kim_lowres/article.md)
8. <a id="ref-8"></a>Hong, J., Park, S. J., Ro, Y. M. “Intuitive Multilingual Audio-Visual Speech Recognition with a Single-Trained Model.” *Findings of the Association for Computational Linguistics: EMNLP 2023*, 2023, 4886-4890. doi:[10.18653/v1/2023.findings-emnlp.324](https://doi.org/10.18653/v1/2023.findings-emnlp.324). arXiv:[2310.14946](https://arxiv.org/abs/2310.14946). Prior; same group. [wiki: arxiv-2310.14946](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.14946/article.md)
9. <a id="ref-9"></a>Afouras, T., Chung, J. S., Zisserman, A. “Now You’re Speaking My Language: Visual Language Identification.” *Interspeech 2020*, 2020, 2402-2406. doi:[10.21437/Interspeech.2020-2921](https://doi.org/10.21437/Interspeech.2020-2921). Prior; language-label output. [wiki: isca-afouras20-vislang](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras20-vislang/article.md)
10. <a id="ref-10"></a>Yeo, J. H., Han, S., Kim, M., Ro, Y. M. “Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing.” *Findings of the Association for Computational Linguistics: EMNLP 2024*, 2024, 11391-11406. doi:[10.18653/v1/2024.findings-emnlp.666](https://doi.org/10.18653/v1/2024.findings-emnlp.666). arXiv:[2402.15151](https://arxiv.org/abs/2402.15151). Prior; same group; translation output. [wiki: arxiv-2402.15151](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.15151/article.md) [wiki: acl-emnlp24-vspll](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-emnlp24-vspll/article.md)
11. <a id="ref-11"></a>Thomas, M., Fish, E., Bowden, R. “VALLR: Visual ASR Language Model for Lip Reading.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2025, 2846-2856. doi:[10.1109/ICCV51701.2025.00273](https://doi.org/10.1109/ICCV51701.2025.00273). arXiv:[2503.21408](https://arxiv.org/abs/2503.21408). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vallr-visual-asr-language-model-for-lip-reading) [wiki: arxiv-2503.21408](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.21408/article.md) [wiki: iccv25-thomas_vallr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iccv25-thomas_vallr/article.md)
12. <a id="ref-12"></a>Rouditchenko, A., Thomas, S., Kuehne, H., Feris, R., Glass, J. “mWhisper-Flamingo for Multilingual Audio-Visual Noise-Robust Speech Recognition.” *IEEE Signal Processing Letters*, 2025, 32, 2144-2148. doi:[10.1109/LSP.2025.3569210](https://doi.org/10.1109/LSP.2025.3569210). arXiv:[2502.01547](https://arxiv.org/abs/2502.01547). [concurrent] [wiki: arxiv-2502.01547](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.01547/article.md)
13. <a id="ref-13"></a>Zinonos, A., Haliassos, A., Ma, P., Petridis, S., Pantic, M. “Learning Cross-Lingual Visual Speech Representations.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10094585](https://doi.org/10.1109/ICASSP49357.2023.10094585). arXiv:[2303.09455](https://arxiv.org/abs/2303.09455). Prior; same group. [wiki: arxiv-2303.09455](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.09455/article.md)
14. <a id="ref-14"></a>Kumar, Y., Sahrawat, D., Maheshwari, S., Mahata, D., Stent, A., Yin, Y., et al. “Harnessing GANs for Zero-Shot Learning of New Classes in Visual Speech Recognition.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2020, 34, 2645-2652. doi:[10.1609/aaai.v34i03.5649](https://doi.org/10.1609/aaai.v34i03.5649). arXiv:[1901.10139](https://arxiv.org/abs/1901.10139). Prior. [wiki: arxiv-1901.10139](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1901.10139/article.md)
15. <a id="ref-15"></a>Zhang, X., Gong, H., Dai, X., Yang, F., Liu, N., Liu, M. “Understanding Pictograph with Facial Features: End-to-End Sentence-Level Lip Reading of Chinese.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2019, 33(01), 9211-9218. doi:[10.1609/aaai.v33i01.33019211](https://doi.org/10.1609/aaai.v33i01.33019211). Prior. [wiki: doi-10.1609-aaai.v33i01.33019211](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v33i01.33019211/article.md)
16. <a id="ref-16"></a>Han, H., Anwar, M., Pino, J., Hsu, W., Carpuat, M., Shi, B., et al. “XLAVS-R: Cross-Lingual Audio-Visual Speech Representation Learning for Noise-Robust Speech Perception.” *Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2024, 12896-12911. doi:[10.18653/v1/2024.acl-long.697](https://doi.org/10.18653/v1/2024.acl-long.697). arXiv:[2403.14402](https://arxiv.org/abs/2403.14402). Prior. [wiki: arxiv-2403.14402](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.14402/article.md)
17. <a id="ref-17"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Prior; same group. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)
18. <a id="ref-18"></a>Mănescu, E., Smădu, R., Avram, A., Cercel, D., Pop, F. “End-to-End Lip Reading in Romanian with Cross-Lingual Domain Adaptation and Lateral Inhibition.” *IEEE International Conference on Web Intelligence and Intelligent Agent Technology (WI-IAT)*, 2023, 287-293. doi:[10.1109/WI-IAT59888.2023.00046](https://doi.org/10.1109/WI-IAT59888.2023.00046). arXiv:[2310.04858](https://arxiv.org/abs/2310.04858). Prior. [wiki: arxiv-2310.04858](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.04858/article.md)
19. <a id="ref-19"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “Tailored Design of Audio-Visual Speech Recognition Models using Branchformers.” *Computer Speech & Language*, 2025, 94, 101811. doi:[10.1016/j.csl.2025.101811](https://doi.org/10.1016/j.csl.2025.101811). arXiv:[2407.06606](https://arxiv.org/abs/2407.06606). Prior. [wiki: arxiv-2407.06606](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.06606/article.md)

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
- [`components/M02/romanized-and-automatic-label-supervision-multilingual-avsr.csv`](../../components/M02/romanized-and-automatic-label-supervision-multilingual-avsr.csv): M02 topic "romanized-and-automatic-label-supervision-multilingual-avsr", every candidate paper with its decision (31 slot-filled, 95 pattern match, usual design in 23, 2 read in full)
- [`components/M06/language-agnostic-intermediate-zero-shot-language-avsr.csv`](../../components/M06/language-agnostic-intermediate-zero-shot-language-avsr.csv): M06 topic "language-agnostic-intermediate-zero-shot-language-avsr", every candidate paper with its decision (7345 slot-filled, 95 pattern match, usual design in 23, 6 read in full)
- [`components/M07/multilingual-output-language-selection.csv`](../../components/M07/multilingual-output-language-selection.csv): M07 topic "multilingual-output-language-selection", every candidate paper with its decision (119 slot-filled, 0 pattern match, usual design in 16, 4 read in full)
- [`components/M12/multilingual-avsr-run-spread-and-zero-shot-baselines.csv`](../../components/M12/multilingual-avsr-run-spread-and-zero-shot-baselines.csv): M12 topic "multilingual-avsr-run-spread-and-zero-shot-baselines", every candidate paper with its decision (7345 slot-filled, 95 pattern match, usual design in 18, 6 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Cocktail-Party Audio-Visual Speech Recognition](../cocktail-party-audio-visual-speech-recognition/) (2025). Silent-face <unk> training, interferer and dialog augmentation and a recorded test are standard; the 67% gain is the fixed-chunk column, set by silent-face time.
- [CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization](../cogenav-versatile-audio-visual-representation-learning-via-contrastive-generative-synchronization/) (2025). Clean LRS2 audio-visual WER 1.27% was level with the best earlier result (1.4%); lip reading (22.0%, revised 20.5%) trailed RAVEn, and the noisy result is not compared with earlier systems.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
