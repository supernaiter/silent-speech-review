# Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing

Jeong Hun Yeo, Seunghee Han, Minsu Kim, Yong Man Ro. Findings of EMNLP 2024. [doi:10.18653/v1/2024.findings-emnlp.666](https://doi.org/10.18653/v1/2024.findings-emnlp.666) [arXiv:2402.15151](https://arxiv.org/abs/2402.15151)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech (TED and TEDx talks) | Voiced speech |  | ● Standard (Unchanged.) |
| M02 Teacher signal | AV-HuBERT pre-training (1,759 h unlabelled); text labels | Self-supervised pre-training, then transcripts |  | ● Standard (Same pre-training as AV-HuBERT and RAVEn [@haliassos2023raven].) |
| M03 Train / calibrate | Frozen encoder, QLoRA on LLaMA2-7B; FT unfreezes the encoder | Fine-tune the whole recognizer |  | ● Standard (Unfreezing the encoder lowers WER from 26.7% to 25.4% (Table 1).) |
| M04 Use-time act | Voiced speech | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Mouth crops, 25 fps video | Camera |  | ● Standard (Unchanged.) |
| M06 Decoding | LLM decoder over unit-merged visual features | CTC or attention over every frame; LLM decoder 0 of 401 prior |  | ● Standard (Decoder from [@fathullah2024prompting], merging from [@lee2022direct]; [@choi2024av2av] [concurrent] drops repeated units; self-trained RAVEn beats it with the same labels plus pseudo-labels; no-drop tested at 10 h only.) |
| M07 Runtime aids | The LLM is the only language model; beam 20 | Separate or no external LM |  | ● Standard (LRS3 exposure in LLM pre-training not excluded (App. D).) |
| M08 Output | One model: transcript or En-X translation by instruction | Transcription only, 387 of 401 prior (lower bound) |  | ● Standard (One-model recognition and translation from lip video 0 of 401 prior; [@lu2024syneslm] and [@rouditchenko2024whisperflamingo] [concurrent]; no task-specific ablation.) |
| M09 Confirmation | None | Mostly absent |  | – Not applicable (Unchanged.) |
| M10 Correction | None | Mostly absent |  | – Not applicable (Unchanged.) |
| M11 Eval reference | LRS3 and MuAViC En-X test sets | Public split |  | ● Standard (Test sentences also occur in training, spoken by others (App. D).) |
| M12 Evaluation | WER and BLEU; no spread reported; one z-test on En-Fr | No spread reported |  | ● Standard (Two Table 4 averages misprinted; 15 h result compared with a model without pre-training.) |
| M13 Hardware & limits | FLOPs; seconds per sample | Rarely reported |  | ● Standard (1.51 s per sample against 0.15 s for AV-HuBERT (Table 9); device unstated.) |

</details>

## Verdict

VSP-LLM [[1]](#ref-1) changes two components: an LLM decodes AV-HuBERT features after frames sharing a visual speech unit are merged (M06), and one instruction-driven model outputs a transcript or an En-X translation (M08). No prior VSR or AVSR study decodes with an LLM, merges frames by unit, or transcribes and translates lip video with one model (0 of 401 each, Appendix). Both M06 ideas come from audio work the authors credit [[2]](#ref-2) [[3]](#ref-3), two [concurrent] models serve both tasks, and neither change is tested against a single-task VSP-LLM or with spread, so both are standard. The "state-of-the-art" LRS3 claim (Sec. 1) leaves out self-trained RAVEn [[4]](#ref-4): the same 433 h of labels plus pseudo-labels on its 1,759 h pre-training set give 24.4% WER (no LM) against 25.4% for VSP-LLM(FT). Deduplication saves 26.9% of training FLOPs; its "no drop" (Sec. 3.2) rests on four BLEU pairs in one setting and one z-test.

## Against the field, component by component

### M06 Processing and decoding: LLM decoder over unit-deduplicated visual features

**Usual approach:** Prior decoders run an HMM, CTC, attention or a transducer over every video-rate frame (attention named in 122 of 401 prior studies, a mention count); 0 of 401 decode with an LLM or merge frames by unit (Appendix).

**State of the art:** DLLM-VSR [[5]](#ref-5) [later] (2026, same group), same frozen encoder and hours, 7B diffusion LLM, reaches 21.9% LRS3 WER, and 19.4% with a 3,305 h-pretrained encoder (Table 1). At the target's time, self-trained RAVEn (2022; 328M parameters, CTC/attention) reached 24.4% without an LM and 24.8% with 30 h of labels (Tables 1-2).

The authors credit the decoder to Fathullah et al., who "employed LLaMA as a speech recognition decoder" (Sec. 2.2); a pretrained LM had decoded EEG features before [[6]](#ref-6). The new step is averaging AV-HuBERT features within runs of one of 200 k-means units (Sec. 4.2); the same group's AV2AV [[7]](#ref-7) [concurrent] drops repeated units instead. Self-trained RAVEn, needing no "extra data for the self-training phase" (Sec. 4.3), beats VSP-LLM (26.7% at 433 h, 29.8% at 30 h; Table 1) with the same human labels plus pseudo-labels.

Deduplication keeps average BLEU at 14.5 against 14.6 and cuts training FLOPs per epoch from 62.4 P to 45.6 P (Table 3). Sec. 1 claims "minimal performance degradation", but App. C concludes "without degrading performance" from z = -0.001, p = 0.9992 on En-Fr alone; a non-significant difference does not show equivalence<!--calc-->. Jain and Harte [[8]](#ref-8) [later], without deduplication, get 25.7% (13B) against 28.7% for AV-HuBERT (433 h, Table 2) and conclude that LLM decoders "primarily enhance contextual reasoning rather than visual representations" (Sec. 4.1). Verdict: standard.

### M08 Output: one instruction-driven model for transcription and En-X translation

**Usual approach:** 387 of 401 prior studies carry no translation term (transcription only, a lower bound); 3 translate, each with a translation-trained model, among them MuAViC [[9]](#ref-9) and MixSpeech [[10]](#ref-10) (Appendix).

**State of the art:** MTC-AVSR [[11]](#ref-11) [later] (2026), one audio-visual model for transcription and En-X translation, reaches 28.1 BLEU En-Es on clean MuAViC, 0.1 above Whisper-Flamingo (Table 2); no later study reports video-only En-X BLEU (Appendix).

Section 1 claims "the first to work to develop a unified visual speech processing model that can perform both VSR and VST with a single trained model". For lip video before 2023-08 this holds (0 of 401, Appendix), but MuAViC already evaluates Whisper as one audio model "For speech recognition and X-En speech translation" (Sec. 4.1), and SynesLM [[12]](#ref-12) [concurrent] and Whisper-Flamingo [[13]](#ref-13) [concurrent] train one audio-visual model on both. With no single-task VSP-LLM, the sharing gain is unmeasured. The abstract's 30 h claim beats only Anwar et al.'s bilingual models at 16.6; the 30 h model's 18.2 is below the authors' 433 h AV-HuBERT at 18.8 (Table 2). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech (TED and TEDx talks) | Voiced speech | – | standard |
| M02 Training-only supervision | AV-HuBERT pre-training (1,759 h unlabelled); text labels | Self-supervised pre-training, then transcripts | – | standard |
| M03 Training and adaptation | Frozen encoder, QLoRA on LLaMA2-7B; FT unfreezes the encoder | Fine-tune the whole recognizer | – | standard |
| M04 Use-time action | Voiced speech | Voiced speech | – | standard |
| M05 Sensors | Mouth crops, 25 fps video | Camera | – | standard |
| M06 Processing and decoding | LLM decoder over unit-merged visual features | CTC or attention over every frame; LLM decoder 0 of 401 prior | [[5]](#ref-5) 21.9% LRS3 WER, same encoder and hours [later] | standard |
| M07 Lexicon and LM | The LLM is the only language model; beam 20 | Separate or no external LM | – | standard |
| M08 Output | One model: transcript or En-X translation by instruction | Transcription only, 387 of 401 prior (lower bound) | [[11]](#ref-11) En-Es 28.1 BLEU, audio-visual [later]; Whisper-Flamingo 28.0 | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | LRS3 and MuAViC En-X test sets | Public split | – | standard |
| M12 Evaluation | WER and BLEU; no spread reported; one z-test on En-Fr | No spread reported | – | standard |
| M13 Device and cost | FLOPs; seconds per sample | Rarely reported | – | standard |

## Where the claims outrun the evidence

- "State-of-the-art performances in both VSR and VST when using the LRS3" (Sec. 1): at 30 h, Table 1's own AKVSR [[14]](#ref-14) [concurrent] at 29.1% beats VSP-LLM at 29.8%, as do MixSpeech at 28.6% and self-trained RAVEn at 24.8%, both left out of Table 1 (Sec. 4.3.1 claims only parity at 30 h).
- The 15 h model's 32.8% WER is set against Makino et al. [[15]](#ref-15) "achieving a WER of 33.6%, by using 31k hours of labeled data" (Sec. 4.3.4), ignoring VSP-LLM's 1,759 h of pre-training.
- Sec. 4.3.3 says 200 units cut the length "by 53%"; Table 3's relative length of 0.53 matches "about 46.62%" (Sec. 3.2) instead.
- Table 3's 200-unit row repeats Table 4's 10 h row, so deduplication is tested only at 10 h on BLEU<!--calc-->; Table 4 prints that row's mean, 14.5, as 12.8, and AV-HuBERT's 1 h mean, 0.05, as 0.5.
- The authors concede "longer inference times" (App. G): 1.51 s per sample against 0.15 s for AV-HuBERT (Table 9).

## What the field needs next

- M06: unit merging against a fixed lower frame rate and no merging, at 433 h and on WER, with an equivalence margin.
- M08: the joint model against single-task models with the same encoder and LLM.
- M12: self-trained baselines at matched hours, with seeds.

## Questions for the authors

- Which 30 h of labels train the 30 h translation model?
- Is Table 3 the 10 h model, and which test set gives Table 4's WER?

## Appendix: literature search

- Setting, the same for every topic: VSR and AVSR systems reporting WER, CER or accuracy; 740 unique studies (988 folders), versions merged by real title. Dated against 2024-02: prior before 2023-08, [concurrent] 2023-08 to 2024-08, [later] after 2024-08; 401 prior, 52 [concurrent], 218 [later], 68 date unresolved (year-only 2023 or 2024, not counted as prior), plus the target.
- M06, llm-avsr-token-rate-elasticity (published table, appended; 740 unique studies, 7,345 slot-filled). Inclusion rule: the setting above, by whether an LLM decodes visual speech features and whether the visual sequence is shortened before the decoder; N-best rescoring, LLM correction of audio-only hypotheses and units used only as targets are excluded. 73 candidates decided, 0 unclassified. Of 401 prior: LLM term hits 6, LLM decoder 0; unit term hits 24, unit-keyed merging 0; length term hits 19, fixed lower frame rate 1 [[16]](#ref-16); LLM rescoring of N-best lists 2. Decoder mentions over 401 prior, related work included: HMM 186, attention 122, CTC 120, transducer 73, hybrid CTC/attention 40. [Concurrent]: LLM decoder 1 (SynesLM); unit input 2, both same group: [[17]](#ref-17) [concurrent] (no merging) and AV2AV (repeated units removed, speech-to-speech output); LLM correction with lip features 1 (LipGER, excluded design). Deduplication term search over the whole collection: 30 unique studies, 25 outside the population, all examined, 0 prior with unit-keyed merging; a search for removed repeated units adds AV2AV. LLM terms before 2023-08 outside the population: 16 studies, 1 pretrained-LM decoder of a non-acoustic signal (EEG-to-text). Audio priors the target cites (Secs. 1, 2.2): Fathullah et al., Wu et al. 2023, Lee et al. 2021 and 2022, Popuri et al. 2022. Same group: 9 prior, none with an LLM decoder or unit merging; 7 [concurrent], one removing repeated units (AV2AV).
- M08, audio-visual-speech-translation-output (published table, appended; 1,049 unique studies, 3,268 slot-filled; its usual approach, 552 of 570, unchanged). Inclusion rule: the setting above, by whether the system outputs a translation, from which input, and whether one model serves recognition and translation; BLEU as a transcription metric, speech-to-speech and sign-language translation are excluded. 27 candidates decided, 0 unclassified. Of 401 prior: translation term hits 14, translation systems 3 (MuAViC, MixSpeech, Whisper prompted to translate audio), one model for both from lip video 0. [Concurrent]: translation systems 3, one model for both with visual input 2. [Later]: video-only En-X BLEU 0. Visual speech translation term search over the whole collection: 46 unique studies, 23 outside the population, all examined, 0 prior lip-to-text translation.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Yeo, J. H., Han, S., Kim, M., Ro, Y. M. “Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing.” *Findings of the Association for Computational Linguistics: EMNLP 2024*, 2024, 11391-11406. doi:[10.18653/v1/2024.findings-emnlp.666](https://doi.org/10.18653/v1/2024.findings-emnlp.666). arXiv:[2402.15151](https://arxiv.org/abs/2402.15151). First public as arXiv:2402.15151 (2024-02); Findings of EMNLP 2024 version, with its Appendices C-I. [wiki: arxiv-2402.15151](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.15151/article.md) [wiki: acl-emnlp24-vspll](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-emnlp24-vspll/article.md)
2. <a id="ref-2"></a>Fathullah, Y., Wu, C., Lakomkin, E., Jia, J., Shangguan, Y., Li, K., et al. “Prompting Large Language Models with Speech Recognition Abilities.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 13351-13355. doi:[10.1109/ICASSP48485.2024.10447605](https://doi.org/10.1109/ICASSP48485.2024.10447605). arXiv:[2307.11795](https://arxiv.org/abs/2307.11795). Prior; audio only; cited by the target (Sec. 2.2) as the origin of the LLM decoder.
3. <a id="ref-3"></a>Lee, A., Chen, P., Wang, C., Gu, J., Popuri, S., Ma, X., et al. “Direct Speech-to-Speech Translation With Discrete Units.” *Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2022, 3327-3339. doi:[10.18653/v1/2022.acl-long.235](https://doi.org/10.18653/v1/2022.acl-long.235). arXiv:[2107.05604](https://arxiv.org/abs/2107.05604). Prior; audio only; cited by the target (Sec. 1) as the origin of unit deduplication.
4. <a id="ref-4"></a>Haliassos, A., Ma, P., Mira, R., Petridis, S., Pantic, M. “Jointly Learning Visual and Auditory Speech Representations from Raw Data.” *International Conference on Learning Representations (ICLR)*, 2023. arXiv:[2212.06246](https://arxiv.org/abs/2212.06246). Prior; same 1,759 h unlabelled data; self-training rows in Tables 1-2. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/jointly-learning-visual-and-auditory-speech-representations-from-raw-data) [wiki: arxiv-2212.06246](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.06246/article.md)
5. <a id="ref-5"></a>Yeo, J. H., Kim, C. W., Rha, H., Ro, Y. M. “Diffusion Large Language Models for Visual Speech Recognition.” *arXiv preprint*, 2026. arXiv:[2605.28456](https://arxiv.org/abs/2605.28456). [later]; same group; same frozen encoder and hours as the target. [later] [wiki: arxiv-2605.28456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.28456/article.md)
6. <a id="ref-6"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022, 5350-5358. doi:[10.1609/aaai.v36i5.20472](https://doi.org/10.1609/aaai.v36i5.20472). arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). Prior; EEG input; pretrained BART as decoder. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification) [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
7. <a id="ref-7"></a>Choi, J., Park, S. J., Kim, M., Ro, Y. M. “AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2024, 27315-27327. doi:[10.1109/CVPR52733.2024.02580](https://doi.org/10.1109/CVPR52733.2024.02580). arXiv:[2312.02512](https://arxiv.org/abs/2312.02512). [concurrent]; same group; removes repeated AV speech units; speech-to-speech output. [concurrent] [wiki: arxiv-2312.02512](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.02512/article.md)
8. <a id="ref-8"></a>Jain, R., Harte, N. “From Hype to Insight: Rethinking Large Language Model Integration in Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2026, 18717-18721. doi:[10.1109/ICASSP55912.2026.11464703](https://doi.org/10.1109/ICASSP55912.2026.11464703). arXiv:[2509.14880](https://arxiv.org/abs/2509.14880). [later]; VSP-LLM-style decoders without deduplication. [later] [wiki: arxiv-2509.14880](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.14880/article.md)
9. <a id="ref-9"></a>Anwar, M., Shi, B., Goswami, V., Hsu, W., Pino, J., Wang, C. “MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation.” *Interspeech 2023*, 2023, 4064-4068. doi:[10.21437/Interspeech.2023-2279](https://doi.org/10.21437/Interspeech.2023-2279). arXiv:[2303.00628](https://arxiv.org/abs/2303.00628). Prior; benchmark and bilingual translation baselines used in the target's Table 2. [wiki: arxiv-2303.00628](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.00628/article.md)
10. <a id="ref-10"></a>Cheng, X., Jin, T., Huang, R., Li, L., Lin, W., Wang, Z., et al. “MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023, 15689-15699. doi:[10.1109/ICCV51070.2023.01442](https://doi.org/10.1109/ICCV51070.2023.01442). arXiv:[2303.05309](https://arxiv.org/abs/2303.05309). Prior; visual speech translation and lip reading as separate tasks. [wiki: arxiv-2303.05309](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.05309/article.md)
11. <a id="ref-11"></a>A, L., Duan, Z., Li, J., Bao, F. “MTC-AVSR: Compressed-Token-based Audio-Visual Speech Recognition and Translation with Contrastive Language Alignment.” *Interspeech 2026*, 2026, 7511-7515. doi:[10.21437/Interspeech.2026-266](https://doi.org/10.21437/Interspeech.2026-266). [later]; one audio-visual model for transcription and En-X translation. [later] [wiki: doi-10.21437-interspeech.2026-266](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2026-266/article.md)
12. <a id="ref-12"></a>Lu, Y., Song, J., Chang, X., Bian, H., Maiti, S., Watanabe, S. “SynesLM: A Unified Approach for Audio-visual Speech Recognition and Translation via Language Model and Synthetic Data.” *SynData4GenAI 2024*, 2024, 31-35. doi:[10.21437/SynData4GenAI.2024-7](https://doi.org/10.21437/SynData4GenAI.2024-7). arXiv:[2408.00624](https://arxiv.org/abs/2408.00624). [concurrent]; one language-model-based model for recognition and translation. [concurrent] [wiki: arxiv-2408.00624](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2408.00624/article.md)
13. <a id="ref-13"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech 2024*, 2024, 2420-2424. doi:[10.21437/Interspeech.2024-322](https://doi.org/10.21437/Interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). [concurrent]; one audio-visual model for transcription and En-X translation. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md)
14. <a id="ref-14"></a>Yeo, J. H., Kim, M., Choi, J., Kim, D. H., Ro, Y. M. “AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model.” *IEEE Transactions on Multimedia*, 2024, 6462-6474. doi:[10.1109/TMM.2024.3352388](https://doi.org/10.1109/TMM.2024.3352388). arXiv:[2308.07593](https://arxiv.org/abs/2308.07593). [concurrent]; same group; listed in the target's Table 1. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/akvsr-audio-knowledge-empowered-visual-speech-recognition-by-compressing-audio-knowledge-of-a-pretrained-model) [wiki: arxiv-2308.07593](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.07593/article.md)
15. <a id="ref-15"></a>Makino, T., Liao, H., Assael, Y., Shillingford, B., Garcia, B., Braga, O., et al. “Recurrent Neural Network Transducer for Audio-Visual Speech Recognition.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2019, 905-912. doi:[10.1109/ASRU46091.2019.9004036](https://doi.org/10.1109/ASRU46091.2019.9004036). arXiv:[1911.04890](https://arxiv.org/abs/1911.04890). Prior; 31k h of labelled video, no unlabelled pre-training. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/recurrent-neural-network-transducer-for-audio-visual-speech-recognition) [wiki: arxiv-1911.04890](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.04890/article.md)
16. <a id="ref-16"></a>Koumparoulis, A., Potamianos, G., Thomas, S., Morais, E. d. S. “Resource-adaptive Deep Learning for Visual Speech Recognition.” *Interspeech 2020*, 2020, 3510-3514. doi:[10.21437/Interspeech.2020-3003](https://doi.org/10.21437/Interspeech.2020-3003). Prior; lip reader run at a lower frame rate. [wiki: isca-koumparoulis20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-koumparoulis20_interspeech/article.md)
17. <a id="ref-17"></a>Kim, M., Yeo, J. H., Park, S. J., Rha, H., Ro, Y. M. “Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation.” *Proceedings of the 32nd ACM International Conference on Multimedia*, 2024, 1311-1320. doi:[10.1145/3664647.3681221](https://doi.org/10.1145/3664647.3681221). arXiv:[2401.09802](https://arxiv.org/abs/2401.09802). [concurrent]; same group; visual speech units as input. [concurrent] [wiki: arxiv-2401.09802](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.09802/article.md)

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
- [`components/M06/llm-avsr-token-rate-elasticity.csv`](../../components/M06/llm-avsr-token-rate-elasticity.csv): M06 topic "llm-avsr-token-rate-elasticity", every candidate paper with its decision (7345 slot-filled, 740 pattern match, usual design in 2, 6 read in full)
- [`components/M08/audio-visual-speech-translation-output.csv`](../../components/M08/audio-visual-speech-translation-output.csv): M08 topic "audio-visual-speech-translation-output", every candidate paper with its decision (3268 slot-filled, 1049 pattern match, usual design in 552, 3 read in full)


## More reviews in Lip & face video

- [A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction](../a-data-efficient-and-easy-to-use-lip-language-interface-based-on-wearable-motion-capture-and-speech/) (2024). First wearable sentence decoder trained only on sentences spliced from word recordings: 92.0% on 93 spoken sentences; but trials were voiced and it can only pick among those 93 sentences.
- [A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition](../a-study-of-dropout-induced-modality-bias-on-robustness-to-missing-video-frames-for-audio-visual-spee/) (2024). Best MISP2021 audio-visual result without external data at publication (21.53% vs 24.58% CER), likely carried by a retrained baseline; its missing-video distillation repeats an earlier teacher idea.
- [AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model](../akvsr-audio-knowledge-empowered-visual-speech-recognition-by-compressing-audio-knowledge-of-a-pretrained-model/) (2024). The quantized audio memory is a standard memory-recall design; its gains repeat over a no-memory baseline, but the LRS3 state-of-the-art claim and the edge over distillation do not hold.
- [AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation](../av2av-direct-audio-visual-speech-to-audio-visual-speech-translation-with-unified-audio-visual-speech/) (2024). New best on LRS3-T audio-visual speech translation (50.9 vs 45.2 BLEU) and the first direct system to output translated speech with a face; the lead rests on far more training speech.
- [Conformers are All You Need for Visual Speech Recognition](../conformers-are-all-you-need-for-visual-speech-recognition/) (2024). New best LRS3 lip-reading WER at release (12.8% vs 17.0%), still the lowest in recent comparison tables; the gain comes from training throughput and private data, not better visual features.
- [Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation](../efficient-training-for-multilingual-visual-speech-recognition-pre-training-with-discretized-visual-s/) (2024). New best mTEDx lip-reading WER in four languages with one model (42.7% vs 56.3% Spanish); gains come mostly from more labels and a multilingual encoder; the time saving is unproven.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
