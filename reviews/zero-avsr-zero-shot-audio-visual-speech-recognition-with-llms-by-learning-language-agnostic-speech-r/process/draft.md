# Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations

Jeong Hun Yeo, Minsu Kim, Chae Won Kim, Stavros Petridis, Yong Man Ro. ICCV 2025. [doi:10.1109/ICCV51701.2025.00630](https://doi.org/10.1109/ICCV51701.2025.00630) [arXiv:2503.06273](https://arxiv.org/abs/2503.06273)

## Verdict

The paper [[1]](#ref-1) changes three components: Roman-text targets made by GPT-4o-mini (M02), an audio-visual encoder that outputs Roman characters so a language with no training speech can be recognized (M06), and an LLM that turns Roman text into the script of a language named in the prompt (M07). The recipe is MMS Zero-shot [[2]](#ref-2) moved from audio to audio-visual input, which the authors credit (Sec. 2.2). No prior multilingual VSR or AVSR study recognizes a held-out language with an open vocabulary (0 of 22, Appendix), yet M06 is standard: it is shown once on MuAViC, with no spread, and the unified model is worse than the GPT-4o-mini cascade in all 8 held-out languages (Table 3). Language-given decoding (M07) and language-identified automatic labels (M02) come from the same group's priors [[3]](#ref-3) [[4]](#ref-4). The German "state-of-the-art" 27.8% WER (Sec. 5.1) loses to the cited Fast Conformer [[5]](#ref-5) at 23.6%.

## Against the field, component by component

### M06 Processing: Roman-character encoder for languages with no training speech

**Usual approach:** Of 22 prior multilingual VSR and AVSR studies, 21 train on transcribed speech of every language they recognize (Appendix); 2 share phonemes or units across languages [[6]](#ref-6) [[7]](#ref-7); Kumar et al. [[8]](#ref-8) add Hindi phrases as TTS-driven synthetic video to a closed-set classifier (Sec. 5).

**State of the art:** MMS Zero-shot (2024), audio only, trained on 1,078 languages with romanized output, has error "only 2.5x higher compared to in-domain supervised baselines" (Abstract).

Zero-AVSR adds lip video. Over the 8 held-out languages the GPT-4o-mini cascade averages 40.6% CER against 19.5% when the language is seen, a mean ratio of 2.4 (inference), near the audio-only figure on other data. The authors report that "both models exhibit comparable performance under clean environment" and that the gain grows as SNR falls (v2 Sec. 5.4, figures only). The unified, "improved" model (Sec. 1) averages 47.5% against the cascade's 40.6% (inference); it beats only the cascade that uses the same Llama3.2-3B, at 65.7% (inference; v2 Table 7). The authors call the two "not directly comparable due to their different LLMs" (Sec. 5.2). Their error analysis finds "the vast majority of errors stem from mis-romanization stage" (v2 Sec. 5.6). Verdict: standard.

### M07 Lexicon and LM: LLM de-romanization with the language named in the prompt

**Usual approach:** All 22 prior studies decode native script with no LLM at use time; 13 train one model per language; shared models get the language as an embedding [[3]](#ref-3) (Sec. 3.2) or a token range [[5]](#ref-5) (Sec. 3.2) (Appendix).

**State of the art:** Fast Conformer (2024) decodes within the given language's tokens, 23.6% German AV WER on MuAViC; Hong et al. [[9]](#ref-9) (2023) infer the language from the input instead.

The prompt names the target language (Figs. 1b and 2); how it is known at test time is not stated. MMS Zero-shot decodes with a lexicon (Fig. 1 caption); Tables 2–3 hold no lexicon run on the same encoder output. The authors' limitation: "Language coverage depends on LLM support." LLM conversion of phonemes also appears in VALLR [[10]](#ref-10) [concurrent]. Verdict: standard.

### M02 Training-only supervision: GPT-4o-mini romanization of automatic labels

**Usual approach:** 21 of 22 prior studies train on native-script transcripts; 3 add automatic transcripts of language-identified VoxCeleb2 and AVSpeech video, including the same group's [[4]](#ref-4) (Sec. 1) (Appendix). None uses Roman targets.

**State of the art:** Fast Conformer (2024) adds 3,910 automatically labelled hours, 4,957 in total (Table 1).

The authors credit it, "similar to [9, 23, 29]" (Sec. 3.1). A GPT-4o-mini round trip alone costs 13.1% CER on Arabic text (Table 1). Verdict: standard.

### M12 Evaluation: no spread and a German claim beaten by a cited prior

**Usual approach:** 16 of 22 prior studies report no run spread or interval (Appendix); Ma et al. [[11]](#ref-11) report ten runs (Sec. 1.1).

**State of the art:** mWhisper-Flamingo [[12]](#ref-12) [concurrent] (2025), one model on all MuAViC languages, reports 0.88% English and 20.4% non-English average WER on clean audio (Table I).

Zero-AVSR trained on all languages averages 29.9% over the same eight (inference); Fast Conformer, clean, beats it on all 5 shared languages (inference). No table reports spread. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech (TED, LRS3, VoxCeleb2, AVSpeech) | Voiced speech | – | standard |
| M02 Training-only supervision | Automatic labels romanized by GPT-4o-mini | Native-script transcripts, 21 of 22 prior (confirmed 21) | [[5]](#ref-5) 3,910 of 4,957 h automatically labelled | standard |
| M03 Training and adaptation | Frozen AV-HuBERT encoder; QLoRA on the LLM | Frozen encoder with LoRA LLM | – | standard |
| M04 Use-time action | Voiced speech; MUSAN noise in training | Voiced speech | – | standard |
| M05 Sensors | Mouth video plus audio | Camera plus microphone | – | standard |
| M06 Processing and decoding | AV encoder to Roman text; held-out languages | Transcribed speech per language, 21 of 22 prior (confirmed 21) | [[2]](#ref-2) audio only, error 2.5x supervised | standard |
| M07 Lexicon and LM | LLM de-romanizes; language named in prompt | No LLM at use time, 22 of 22 prior (confirmed 22) | [[5]](#ref-5) language-range decoding | standard |
| M08 Output | Text in the original script | Text | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | MuAViC test; LRS3 for English | Public split | – | standard |
| M12 Evaluation | No spread reported | No spread, 16 of 22 prior (confirmed 16) | [[12]](#ref-12) non-English 20.4% [concurrent] | standard |
| M13 Device and cost | No cost or latency reported | Rarely reported | – | not reported |

## Where the claims outrun the evidence

- "First zero-shot AVSR framework" (Sec. 1) holds (Appendix), within the authors' footnote: zero-shot covers "the speech modeling component" only (Sec. 1).
- Table 2 lists the fully trained model as zero-shot; Table 3 lacks an external zero-shot baseline.
- English 1.5% (Sec. 5.1) trails Fast Conformer's English model at 0.8% (Sec. 3.3).
- Table 4 changes language count and hours together (Russian 62.3% to 40.0% CER).
- Table 6 repeats the related-language result of the cited [[13]](#ref-13) (Sec. 5.4); adding Turkish raises French CER from 55.8% to 61.0%.

## What the field needs next

- M06: held-out languages with and without video, in noise, as numbers.
- M07: LLM against lexicon on identical Roman output, language inferred.
- M12: seeds; cascade and unified model on one LLM.

## Questions for the authors

- How is the language chosen at test time, and where does Task 2's held-out Roman text come from?
- Which lexicon and language model produce the MMS Zero-shot row?
- What noise level do Tables 2–7 use?

## Appendix: literature search

- Setting, the same for every topic: VSR and AVSR decoders with text output whose own experiments use two or more languages or transfer across languages. Dated against 2025-03: prior before 2024-09, [concurrent] 2024-09 to 2025-09, [later] after 2025-09. 95 unique studies pattern match; with the 2 studies of the published multilingual lip-reading table this gives 22 prior, 5 [concurrent] and 2 [later] included, 65 excluded, 0 unclassified. Every count is a design count over the 22 prior studies.
- M06, language-agnostic-intermediate-zero-shot-language-avsr. Inclusion rule: the setting above, classified by what each study needs from the language it recognizes. Of 22 prior: open-vocabulary recognition of a language with no speech in training 0; synthetic target-language video 1; shared phonetic or unit intermediate 2; romanized intermediate 0. [Concurrent] 0 of 5, [later] 0 of 2. Zero-shot in XLAVS-R [[14]](#ref-14) means audio-visual use after audio-only fine-tuning (Sec. 1). MMS Zero-shot, audio only, is outside the population. Same-group priors 6, all but [[9]](#ref-9) cited by the target. Read: [[2]](#ref-2), [[8]](#ref-8), [[6]](#ref-6), [[13]](#ref-13), [[14]](#ref-14), [[15]](#ref-15).
- M07, llm-script-conversion-and-language-selection-multilingual-avsr. Inclusion rule: the setting above, by how the output language is chosen. Of 22 prior: per-language models 13; language given 2; language inferred 1; LLM at use time 0. Read: [[5]](#ref-5), [[3]](#ref-3), [[9]](#ref-9), [[10]](#ref-10).
- M02, romanized-and-automatic-label-supervision-multilingual-avsr. Inclusion rule: the setting above, by transcript source. Of 22 prior: native-script transcripts 21; automatic labels 3; Roman targets 0. Read: [[5]](#ref-5), [[4]](#ref-4).
- M12, multilingual-avsr-run-spread-and-zero-shot-baselines. Inclusion rule: the setting above, which contains all 9 studies of the published multilingual lip-reading run-spread table. Run spread 2 [[11]](#ref-11) [[16]](#ref-16); bootstrap intervals 3 [[17]](#ref-17); spread over participants 1; none 16. Read: [[12]](#ref-12), [[5]](#ref-5).
- Lineage: frozen encoder with QLoRA follows [[18]](#ref-18).

## References

Numbered by first citation. BibTeX in the same order and keys: [zero-avsr-zero-shot-audio-visual-speech-recognition-with-llms-by-learning-language-agnostic-speech-r.bib](zero-avsr-zero-shot-audio-visual-speech-recognition-with-llms-by-learning-language-agnostic-speech-r.bib).

1. <a id="ref-1"></a>Yeo, J. H., Kim, M., Kim, C. W., Petridis, S., Ro, Y. M. “Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2025, 6693-6703. doi:[10.1109/ICCV51701.2025.00630](https://doi.org/10.1109/ICCV51701.2025.00630). arXiv:[2503.06273](https://arxiv.org/abs/2503.06273). First public as arXiv:2503.06273 (2025-03); ICCV 2025 version, with arXiv v2 for the supplementary material. [wiki: cvf-yeo25-zeroavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-yeo25-zeroavsr/article.md) [wiki: iccv25-yeo_zeroavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iccv25-yeo_zeroavsr/article.md) [wiki: arxiv-2503.06273](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.06273/article.md)
2. <a id="ref-2"></a>Zhao, J., Pratap, V., Auli, M. “Scaling A Simple Approach to Zero-Shot Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10888774](https://doi.org/10.1109/ICASSP49660.2025.10888774). arXiv:[2407.17852](https://arxiv.org/abs/2407.17852). Prior; audio-only; design origin of the romanized zero-shot recipe.
3. <a id="ref-3"></a>Kim, M., Yeo, J. H., Park, S. J., Rha, H., Ro, Y. M. “Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation.” *Proceedings of the 32nd ACM International Conference on Multimedia*, 2024, 1311-1320. doi:[10.1145/3664647.3681221](https://doi.org/10.1145/3664647.3681221). arXiv:[2401.09802](https://arxiv.org/abs/2401.09802). Prior; same group. [wiki: arxiv-2401.09802](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.09802/article.md)
4. <a id="ref-4"></a>Yeo, J. H., Kim, M., Watanabe, S., Ro, Y. M. “Visual Speech Recognition for Languages with Limited Labeled Data Using Automatic Labels from Whisper.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10471-10475. doi:[10.1109/ICASSP48485.2024.10446720](https://doi.org/10.1109/ICASSP48485.2024.10446720). arXiv:[2309.08535](https://arxiv.org/abs/2309.08535). Prior; same group. [wiki: arxiv-2309.08535](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.08535/article.md)
5. <a id="ref-5"></a>Burchi, M., Puvvada, K. C., Balam, J., Ginsburg, B., Timofte, R. “Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10211-10215. doi:[10.1109/ICASSP48485.2024.10445891](https://doi.org/10.1109/ICASSP48485.2024.10445891). arXiv:[2405.12983](https://arxiv.org/abs/2405.12983). Prior. [wiki: arxiv-2405.12983](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.12983/article.md)
6. <a id="ref-6"></a>Luo, M., Yang, S., Chen, X., Liu, Z., Shan, S. “Synchronous Bidirectional Learning for Multilingual Lip Reading.” *British Machine Vision Conference (BMVC)*, 2020. doi:[10.5244/C.34.172](https://doi.org/10.5244/C.34.172). arXiv:[2005.03846](https://arxiv.org/abs/2005.03846). Prior. [wiki: arxiv-2005.03846](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.03846/article.md)
7. <a id="ref-7"></a>Kim, M., Yeo, J. H., Choi, J., Ro, Y. M. “Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023, 15313-15325. doi:[10.1109/ICCV51070.2023.01409](https://doi.org/10.1109/ICCV51070.2023.01409). arXiv:[2308.09311](https://arxiv.org/abs/2308.09311). Prior; same group. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-for-low-resource-languages-by-learning-and-combining-general-speech-knowledge-and-langua) [wiki: arxiv-2308.09311](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.09311/article.md) [wiki: cvf-kim23-lowresource-lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-kim23-lowresource-lipread/article.md) [wiki: cvf23-kim_lowres](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-kim_lowres/article.md)
8. <a id="ref-8"></a>Kumar, Y., Sahrawat, D., Maheshwari, S., Mahata, D., Stent, A., Yin, Y., et al. “Harnessing GANs for Zero-Shot Learning of New Classes in Visual Speech Recognition.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2020, 34, 2645-2652. doi:[10.1609/aaai.v34i03.5649](https://doi.org/10.1609/aaai.v34i03.5649). arXiv:[1901.10139](https://arxiv.org/abs/1901.10139). Prior. [wiki: arxiv-1901.10139](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1901.10139/article.md)
9. <a id="ref-9"></a>Hong, J., Park, S. J., Ro, Y. M. “Intuitive Multilingual Audio-Visual Speech Recognition with a Single-Trained Model.” *Findings of the Association for Computational Linguistics: EMNLP 2023*, 2023, 4886-4890. doi:[10.18653/v1/2023.findings-emnlp.324](https://doi.org/10.18653/v1/2023.findings-emnlp.324). arXiv:[2310.14946](https://arxiv.org/abs/2310.14946). Prior; same group. [wiki: arxiv-2310.14946](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.14946/article.md)
10. <a id="ref-10"></a>Thomas, M., Fish, E., Bowden, R. “VALLR: Visual ASR Language Model for Lip Reading.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2025, 2846-2856. doi:[10.1109/ICCV51701.2025.00273](https://doi.org/10.1109/ICCV51701.2025.00273). arXiv:[2503.21408](https://arxiv.org/abs/2503.21408). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vallr-visual-asr-language-model-for-lip-reading) [wiki: arxiv-2503.21408](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.21408/article.md) [wiki: iccv25-thomas_vallr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iccv25-thomas_vallr/article.md)
11. <a id="ref-11"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Prior; same group. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)
12. <a id="ref-12"></a>Rouditchenko, A., Thomas, S., Kuehne, H., Feris, R., Glass, J. “mWhisper-Flamingo for Multilingual Audio-Visual Noise-Robust Speech Recognition.” *IEEE Signal Processing Letters*, 2025, 32, 2144-2148. doi:[10.1109/LSP.2025.3569210](https://doi.org/10.1109/LSP.2025.3569210). arXiv:[2502.01547](https://arxiv.org/abs/2502.01547). [concurrent] [wiki: arxiv-2502.01547](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.01547/article.md)
13. <a id="ref-13"></a>Zinonos, A., Haliassos, A., Ma, P., Petridis, S., Pantic, M. “Learning Cross-Lingual Visual Speech Representations.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10094585](https://doi.org/10.1109/ICASSP49357.2023.10094585). arXiv:[2303.09455](https://arxiv.org/abs/2303.09455). Prior; same group. [wiki: arxiv-2303.09455](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.09455/article.md)
14. <a id="ref-14"></a>Han, H., Anwar, M., Pino, J., Hsu, W., Carpuat, M., Shi, B., et al. “XLAVS-R: Cross-Lingual Audio-Visual Speech Representation Learning for Noise-Robust Speech Perception.” *Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2024, 12896-12911. doi:[10.18653/v1/2024.acl-long.697](https://doi.org/10.18653/v1/2024.acl-long.697). arXiv:[2403.14402](https://arxiv.org/abs/2403.14402). Prior. [wiki: arxiv-2403.14402](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.14402/article.md)
15. <a id="ref-15"></a>Zhang, X., Gong, H., Dai, X., Yang, F., Liu, N., Liu, M. “Understanding Pictograph with Facial Features: End-to-End Sentence-Level Lip Reading of Chinese.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2019, 33(01), 9211-9218. doi:[10.1609/aaai.v33i01.33019211](https://doi.org/10.1609/aaai.v33i01.33019211). Prior. [wiki: doi-10.1609-aaai.v33i01.33019211](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v33i01.33019211/article.md)
16. <a id="ref-16"></a>Mănescu, E., Smădu, R., Avram, A., Cercel, D., Pop, F. “End-to-End Lip Reading in Romanian with Cross-Lingual Domain Adaptation and Lateral Inhibition.” *IEEE International Conference on Web Intelligence and Intelligent Agent Technology (WI-IAT)*, 2023, 287-293. doi:[10.1109/WI-IAT59888.2023.00046](https://doi.org/10.1109/WI-IAT59888.2023.00046). arXiv:[2310.04858](https://arxiv.org/abs/2310.04858). Prior. [wiki: arxiv-2310.04858](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.04858/article.md)
17. <a id="ref-17"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “Tailored Design of Audio-Visual Speech Recognition Models using Branchformers.” *Computer Speech & Language*, 2025, 94, 101811. doi:[10.1016/j.csl.2025.101811](https://doi.org/10.1016/j.csl.2025.101811). arXiv:[2407.06606](https://arxiv.org/abs/2407.06606). Prior. [wiki: arxiv-2407.06606](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.06606/article.md)
18. <a id="ref-18"></a>Yeo, J. H., Han, S., Kim, M., Ro, Y. M. “Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing.” *Findings of the Association for Computational Linguistics: EMNLP 2024*, 2024, 11391-11406. doi:[10.18653/v1/2024.findings-emnlp.666](https://doi.org/10.18653/v1/2024.findings-emnlp.666). arXiv:[2402.15151](https://arxiv.org/abs/2402.15151). Prior; same group. [wiki: arxiv-2402.15151](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.15151/article.md) [wiki: acl-emnlp24-vspll](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-emnlp24-vspll/article.md)
