# Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation

Minsu Kim, Jeong Hun Yeo, Se Jin Park, Hyeongseop Rha, Yong Man Ro. ACM Multimedia (MM '24), 2024. [doi:10.1145/3664647.3681221](https://doi.org/10.1145/3664647.3681221) · [arXiv:2401.09802](https://arxiv.org/abs/2401.09802)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech in TED and YouTube video | Voiced speech video |  | ● Standard (Public corpora.) |
| M02 Teacher signal | Human and automatic transcripts; audio units in pre-training | Human transcripts, often with automatic labels |  | ● Standard (Labels from Auto-AVSR and Yeo et al.) |
| M03 Train / calibrate | One model, five languages; multilingual encoder; unit pre-training | A separate model per language, of 16 prior multilingual studies | 9 of 16 | ▲ Ahead (Gain carried mainly by the multilingual encoder.) |
| M04 Use-time act | Voiced speech, video only at test | Same |  | ● Standard (Language identity given.) |
| M05 Sensing | Grayscale 88x88 lip crops, 25 fps | Lip crops from one camera |  | ● Standard (Usual preprocessing.) |
| M06 Decoding | 1,000 visual units as pre-training input; continuous features at test | Continuous visual features into the decoder |  | ● Standard (Precedent in speech [@chang2023discretized]; 0.5 to 2.4 points on four languages.) |
| M07 Runtime aids | Beam width 20-35, no language model | Beam search, often with a language model |  | ● Standard (Ma et al. and Auto-AVSR rows use a language model.) |
| M08 Output | Text from 1,000 shared subwords | Subword text |  | ● Standard (One vocabulary.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | LRS3 and mTEDx test sets | Same public tests |  | ● Standard (mTEDx filtered as Ma et al.) |
| M12 Evaluation | WER per language, one run each | WER, no run spread |  | ● Standard (Beam selection set not stated.) |
| M13 Hardware & limits | RTX 3090 GPU-hours; 64-GPU encoder pre-training | Training cost rarely reported |  | ● Standard (Saving depends on fine-tuning length.) |

</details>

## Verdict

On the mTEDx visual-only tests the paper's [[1]](#ref-1) one model set new best word error rates (WER) against earlier work, 42.7% Spanish, 49.7% Italian, 55.2% French and 50.6% Portuguese against Ma et al.'s best-of-ten 56.3%, 57.4%, 66.2% and 61.5% [[2]](#ref-2), and no later visual-only mTEDx result is lower (Appendix); on LRS3 English its 24.4% trailed the best public-data result, Auto-AVSR's 19.1% with an external language model [[3]](#ref-3). The training regime (M03) is ahead by design: none of the 16 earlier multilingual lip-reading studies served several languages at sentence level with one video-only model (Appendix). The unit input (M06) is standard: discretized self-supervised tokens already fed speech recognizers for the same efficiency reason [[4]](#ref-4), and on matched labels the units move WER by 0.5 to 2.4 points on four languages and not at all on English (Table 5). The [concurrent] per-language models of Yeo et al. [[5]](#ref-5), on the same labels, differ from the paper's no-unit ablation by -0.6, +0.3, -2.1 and +3.2 points (Es, It, Fr, Pt; Tables 5 and 7)<!--calc-->, which points to labelled hours and the multilingual encoder as the main source of the lead. The weakest claim is efficiency (Sec. 4.2, Table 3).

## Against the field, component by component

### M03 Training: one shared model across five languages

**Usual approach:** a separate model per language, or an encoder transferred and fine-tuned per language, in 9 of 16 prior multilingual studies (Appendix), including [[2]](#ref-2) and [[6]](#ref-6). The paper trains one model on 4,545 hours in five languages.

**State of the art:** the [concurrent] per-language models of Yeo et al. (2023; 45.7% Spanish, 51.8% Italian, 58.3% French, 47.9% Portuguese) [[5]](#ref-5); the paper is 3.0, 2.1 and 3.1 points lower in Spanish, Italian and French and 2.7 points higher in Portuguese (Table 7)<!--calc-->. [Concurrent] Kim et al. score 56.9% to 64.9% [[7]](#ref-7).

The authors claim the first sentence-level multilingual VSR with one model (Sec. 1), and the count confirms it: no earlier study of the 16 did so (Appendix). Luo et al. [[8]](#ref-8) had shared one model across English and Mandarin isolated words (87.32% and 56.85% accuracy, Table 4); MuAViC [[9]](#ref-9) shared one model across eight languages, without a video-only mode (Sec. 4.2.1). Luo et al. contradict the unqualified "no prior work that can perform multilingual VSR with a single model" (Table 6 caption, Sec. 4.3.5).

With the same 4,545 labelled hours, replacing English AV-HuBERT by the multilingual one moves Spanish from 51.2% to 45.1% and French from 61.0% to 56.2%, while English worsens from 23.3% to 24.3% (Tables 5 and 6)<!--calc-->. The same trade-off was known (Table 1 of [[6]](#ref-6); [[10]](#ref-10)), and the authors concede the English loss (Sec. 4.3.1).

### M06 Representation: discretized visual units as pre-training input

**Usual approach:** continuous visual features into the decoder; none of the 545 earlier keyword-matched lip-reading studies feeds discretized self-supervised visual units to a recognizer (Appendix).

**State of the art:** no matched baseline exists elsewhere (Appendix); the [concurrent] VSP-LLM (2024) [[11]](#ref-11) uses units to shorten the input of a language-model decoder (25.4%, English LRS3, 433 hours).

The design is a transfer across signals: Chang et al. [[4]](#ref-4) fed clustered self-supervised speech tokens to an end-to-end recognizer to cut compute and storage (Sec. 2.1), the line the paper cites as motivation (Sec. 2.2); fused HMMs had used a vector-quantised visual stream [[12]](#ref-12). On matched labels the units add 2.4 points in Spanish and Italian, 1.0 in French, 0.5 in Portuguese and -0.1 in English (Table 5)<!--calc-->, one run each; Ma et al.'s standard deviation over ten runs on these tests is 0.3 to 0.7 points [[2]](#ref-2), so the Portuguese and English differences are noise.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech in TED and YouTube video | Voiced speech video | – | standard |
| M02 Training-only supervision | Human and automatic transcripts; audio units in pre-training | Human transcripts, often with automatic labels | – | standard |
| M03 Training and adaptation | One model, five languages; multilingual encoder; unit pre-training | A separate model per language, of 16 prior multilingual studies (9) | [[5]](#ref-5) [concurrent] 45.7% Es, 51.8% It, 58.3% Fr, 47.9% Pt | ahead |
| M04 Use-time action | Voiced speech, video only at test | Same | – | standard |
| M05 Sensors | Grayscale 88x88 lip crops, 25 fps | Lip crops from one camera | – | standard |
| M06 Processing and decoding | 1,000 visual units as pre-training input; continuous features at test | Continuous visual features into the decoder | – | standard |
| M07 Lexicon and LM | Beam width 20-35, no language model | Beam search, often with a language model | – | standard |
| M08 Output | Text from 1,000 shared subwords | Subword text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | LRS3 and mTEDx test sets | Same public tests | – | standard |
| M12 Evaluation | WER per language, one run each | WER, no run spread | – | standard |
| M13 Device and cost | RTX 3090 GPU-hours; 64-GPU encoder pre-training | Training cost rarely reported | – | standard |

## Where the claims outrun the evidence

- **Training time.** The contribution list limits the speed-up to pre-training (Sec. 1), but the paper also says training is "more than 10 times faster" (Sec. 1), "a factor of about 12" faster, and faster "even if considering both the pre-training and finetuning stages" (Sec. 4.3.2). End to end, 6.6 plus 34.9 hours is 41.5 against 52.5 hours, about 21% less (Table 3)<!--calc-->. That fine-tuning time is for 5 epochs (Sec. 4.3.2), but Sec. 4.2 fine-tunes for 8; at the same rate that is about 55.8 hours and the total exceeds the baseline<!--calc-->.
- **Curriculum.** The authors write that without it "the performance dramatically decreases" and is worse than no pre-training "in some languages" (Sec. 4.3.4); the measured drops are 0.0 to 3.6 points (Table 5)<!--calc-->, which is not dramatic.
- **Comparison table.** Table 7 lists Auto-AVSR at 20.5%, a value absent from that paper, which reports 19.1% with a language model [[3]](#ref-3).
- **"Single model".** The language identity is given as an input embedding (Sec. 3.2); the lead over Ma et al. comes with 384 instead of 87 Spanish hours (Table 7), mostly automatic labels from [[5]](#ref-5).

## What the field needs next

- M03: train per-language and shared models from the same encoder and labels, isolating sharing.
- M06: compare unit and plain pre-training at equal total GPU-hours.
- M12: report repeated runs on mTEDx.

## Questions for the authors

- Was the beam width chosen from 20 to 35 on validation or test data, and per language?
- Were the Table 5 and 7 results fine-tuned for 5 or 8 epochs?
- What is the source of the 20.5% Auto-AVSR value?

## Appendix: literature search

- **M03, topic single-shared-model-multilingual-lip-reading.** Inclusion rule: lip-reading, VSR and AVSR decoders with text output whose own experiments train or test on two or more languages (the population of the multilingual topic table romanized-and-automatic-label-supervision-multilingual-avsr plus MixSpeech), versions merged by real title, dated against 2024-01 (prior before 2023-07-18, [concurrent] 2023-07-18 to 2024-07-18); translation, perception studies, surveys and single-language decoders excluded. Counts: 1,526 studies with the training slot filled (slot-filled, unique studies); 79 keyword matches on multilingual lip-reading wording (pattern match, unique studies), each given an include or exclude decision; 16 prior studies classified (confirmed). Usual design: a separate model per language, 9 of 16 prior; one shared video-only model at word, phrase or command level 4 (Luo et al. 2020, the bilingual Perception Point study 2021, a GAN phrase classifier 2019, LipLearner 2023); one shared audio-visual model 2 (MuAViC, Cantonese in-car commands); English output only 1 (AV-HuBERT); shared video-only sentence model 0. [Concurrent]: 8 (per language 4, shared audio-visual 4, shared video-only sentence model 0). Read in full: [[8]](#ref-8), [[9]](#ref-9), [[2]](#ref-2) (supplementary tables), [[6]](#ref-6) (Table 1), [[5]](#ref-5) (Table 4). Later results: of the 8 [concurrent] and 7 [later] multilingual studies, those reporting on mTEDx or MuAViC (XLAVS-R, Burchi et al. 2024, ViSpeR, mWhisper-Flamingo, MoHAVE, Zero-AVSR) give audio-visual results or other test sets; none reports a lower visual-only mTEDx WER. Known-item recall: 0.86 (6 of 7; the missed bilingual study was added from the multilingual topic table).
- **M06, topic discrete-visual-speech-unit-input-recognition.** Inclusion rule: lip-reading, VSR and AVSR studies dated against 2024-01; a study has the design when its own recognizer or translator takes discretized visual or audio-visual units as input; units used only as training or synthesis targets, viseme vocabulary and related-work accounts do not count. Counts: 7,345 studies with the processing slot filled (slot-filled, unique studies); 1,049 keyword matches on lip-reading wording (pattern match, unique studies): 545 prior, 53 [concurrent], 329 [later], 122 date unresolved. Keyword search for unit, quantisation and codebook wording, read at the matching passage: design present in 0 prior, 2 [concurrent] (AV2AV, VSP-LLM, both from the target's group) and 1 [later] study; 7 prior studies mention vector-quantised visual streams or codebooks only for earlier or unused HMM systems. Novelty is judged across signals; deciding prior from speech recognition: [[4]](#ref-4) (Abstract, Sec. 2.1). Read: [[4]](#ref-4), [[12]](#ref-12) (Sec. 2), [[11]](#ref-11) (Sec. 1, Table 1).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Kim, M., Yeo, J. H., Park, S. J., Rha, H., Ro, Y. M. “Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation.” *Proceedings of the 32nd ACM International Conference on Multimedia (MM '24)*, 2024, 1311-1320. doi:[10.1145/3664647.3681221](https://doi.org/10.1145/3664647.3681221). arXiv:[2401.09802](https://arxiv.org/abs/2401.09802). Target. [wiki: arxiv-2401.09802](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.09802/article.md)
2. <a id="ref-2"></a>Ma, P., Petridis, S., Pantic, M. “Visual Speech Recognition for Multiple Languages in the Wild.” *Nature Machine Intelligence*, 2022, 4(11), 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Prior; best earlier mTEDx visual-only results, one model per language. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)
3. <a id="ref-3"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). Prior; best earlier public-data LRS3 visual-only result. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
4. <a id="ref-4"></a>Chang, X., Yan, B., Fujita, Y., Maekaku, T., Watanabe, S. “Exploration of Efficient End-to-End ASR using Discretized Input from Self-Supervised Learning.” *Interspeech 2023*, 2023, 1399-1403. doi:[10.21437/Interspeech.2023-2051](https://doi.org/10.21437/Interspeech.2023-2051). arXiv:[2305.18108](https://arxiv.org/abs/2305.18108). Prior; discretized self-supervised tokens as speech-recognition input for efficiency.
5. <a id="ref-5"></a>Yeo, J. H., Kim, M., Watanabe, S., Ro, Y. M. “Visual Speech Recognition for Languages with Limited Labeled Data Using Automatic Labels from Whisper.” *ICASSP 2024 - 2024 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10471-10475. doi:[10.1109/ICASSP48485.2024.10446720](https://doi.org/10.1109/ICASSP48485.2024.10446720). arXiv:[2309.08535](https://arxiv.org/abs/2309.08535). Concurrent; same group; one model per language on the same automatic labels. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-languages-with-limited-labeled-data-using-automatic-labels-from-whisper) [wiki: arxiv-2309.08535](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.08535/article.md)
6. <a id="ref-6"></a>Zinonos, A., Haliassos, A., Ma, P., Petridis, S., Pantic, M. “Learning Cross-Lingual Visual Speech Representations.” *ICASSP 2023 - 2023 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10094585](https://doi.org/10.1109/ICASSP49357.2023.10094585). arXiv:[2303.09455](https://arxiv.org/abs/2303.09455). Prior; multilingual self-supervised pre-training, per-language fine-tuning. [wiki: arxiv-2303.09455](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.09455/article.md)
7. <a id="ref-7"></a>Kim, M., Yeo, J. H., Choi, J., Ro, Y. M. “Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023, 15313-15325. doi:[10.1109/ICCV51070.2023.01409](https://doi.org/10.1109/ICCV51070.2023.01409). arXiv:[2308.09311](https://arxiv.org/abs/2308.09311). Concurrent; same group; one model per language. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-for-low-resource-languages-by-learning-and-combining-general-speech-knowledge-and-langua) [wiki: arxiv-2308.09311](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.09311/article.md) [wiki: cvf-kim23-lowresource-lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-kim23-lowresource-lipread/article.md) [wiki: cvf23-kim_lowres](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-kim_lowres/article.md) [wiki: doi-10.1109-iccv51070.2023.01409](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-iccv51070.2023.01409/article.md)
8. <a id="ref-8"></a>Luo, M., Yang, S., Chen, X., Liu, Z., Shan, S. “Synchronous Bidirectional Learning for Multilingual Lip Reading.” *British Machine Vision Conference (BMVC)*, 2020. arXiv:[2005.03846](https://arxiv.org/abs/2005.03846). Prior; one word-level model for English and Mandarin. [wiki: arxiv-2005.03846](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.03846/article.md)
9. <a id="ref-9"></a>Anwar, M., Shi, B., Goswami, V., Hsu, W., Pino, J., Wang, C. “MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation.” *Interspeech 2023*, 2023, 4064-4068. doi:[10.21437/Interspeech.2023-2279](https://doi.org/10.21437/Interspeech.2023-2279). arXiv:[2303.00628](https://arxiv.org/abs/2303.00628). Prior; one multilingual audio-visual model, no video-only result. [wiki: arxiv-2303.00628](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.00628/article.md) [wiki: isca-anwar23-muavic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23-muavic/article.md) [wiki: isca-anwar23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23_interspeech/article.md)
10. <a id="ref-10"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). Prior; English-only versus multilingual pre-training. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
11. <a id="ref-11"></a>Yeo, J. H., Han, S., Kim, M., Ro, Y. M. “Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing.” *Findings of the Association for Computational Linguistics: EMNLP 2024*, 2024, 11391-11406. doi:[10.18653/v1/2024.findings-emnlp.666](https://doi.org/10.18653/v1/2024.findings-emnlp.666). arXiv:[2402.15151](https://arxiv.org/abs/2402.15151). Concurrent; same group; visual speech units before an LLM decoder. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/where-visual-speech-meets-language-vsp-llm-framework-for-efficient-and-context-aware-visual-speech-p) [wiki: arxiv-2402.15151](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.15151/article.md) [wiki: acl-emnlp24-vspll](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-emnlp24-vspll/article.md)
12. <a id="ref-12"></a>Kalantari, S., Dean, D., Ghaemmaghami, H., Sridharan, S., Fookes, C. “Cross Database Training of Audio-Visual Hidden Markov Models for Phone Recognition.” *Interspeech 2015*, 2015, 553-557. doi:[10.21437/Interspeech.2015-202](https://doi.org/10.21437/Interspeech.2015-202). Prior; account of fused HMMs with a vector-quantised visual stream. [wiki: isca-kalantari15-xdb](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kalantari15-xdb/article.md)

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
- [`components/M03/single-shared-model-multilingual-lip-reading.csv`](../../components/M03/single-shared-model-multilingual-lip-reading.csv): M03 topic "single-shared-model-multilingual-lip-reading", every candidate paper with its decision (1526 slot-filled, 79 pattern match, usual design in 9, 5 read in full)
- [`components/M06/discrete-visual-speech-unit-input-recognition.csv`](../../components/M06/discrete-visual-speech-unit-input-recognition.csv): M06 topic "discrete-visual-speech-unit-input-recognition", every candidate paper with its decision (7345 slot-filled, 1049 pattern match, usual design in 545, 4 read in full)


## More reviews in Lip & face video

- [A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction](../a-data-efficient-and-easy-to-use-lip-language-interface-based-on-wearable-motion-capture-and-speech/) (2024). First wearable sentence decoder trained only on sentences spliced from word recordings: 92.0% on 93 spoken sentences; but trials were voiced and it can only pick among those 93 sentences.
- [A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition](../a-study-of-dropout-induced-modality-bias-on-robustness-to-missing-video-frames-for-audio-visual-spee/) (2024). Best MISP2021 audio-visual result without external data at publication (21.53% vs 24.58% CER), likely carried by a retrained baseline; its missing-video distillation repeats an earlier teacher idea.
- [AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model](../akvsr-audio-knowledge-empowered-visual-speech-recognition-by-compressing-audio-knowledge-of-a-pretrained-model/) (2024). The quantized audio memory is a standard memory-recall design; its gains repeat over a no-memory baseline, but the LRS3 state-of-the-art claim and the edge over distillation do not hold.
- [AudioVSR: Enhancing Video Speech Recognition with Audio Data](../audiovsr-enhancing-video-speech-recognition-with-audio-data/) (2024). Below the best LRS3 lip reading at 433 labelled hours without a language model (26.0% vs 24.4%, BRAVEn 20.9% with more unlabelled data); zero-shot it trails OpenSR, and the generator saw LRS2 video.
- [AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation](../av2av-direct-audio-visual-speech-to-audio-visual-speech-translation-with-unified-audio-visual-speech/) (2024). New best on LRS3-T audio-visual speech translation (50.9 vs 45.2 BLEU) and the first direct system to output translated speech with a face; the lead rests on far more training speech.
- [Comparison of Conventional Hybrid and CTC/Attention Decoders for Continuous Visual Speech Recognition](../comparison-of-conventional-hybrid-and-ctc-attention-decoders-for-continuous-visual-speech-recognition/) (2024). The hybrid decoder leads with little training data. With the full English sets the order reverses, and the crossover differs between corpora.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
