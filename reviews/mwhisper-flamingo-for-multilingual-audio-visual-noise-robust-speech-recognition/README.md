# mWhisper-Flamingo for Multilingual Audio-Visual Noise-Robust Speech Recognition

Andrew Rouditchenko, Samuel Thomas, Hilde Kuehne, Rogerio Feris, James Glass. IEEE Signal Processing Letters, 2025. [doi:10.1109/LSP.2025.3569210](https://doi.org/10.1109/LSP.2025.3569210) [arXiv:2502.01547](https://arxiv.org/abs/2502.01547)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced TED speech, 9 languages | Voiced speech |  | ● Standard (MuAViC, 1,141 h.) |
| M02 Teacher signal | Native-script transcripts | Text labels |  | ● Standard (As MuAViC.) |
| M03 Train / calibrate | Whisper initialised (ahead); decoder modality dropout (standard alone) | Audio-visual or visual encoder, or scratch; of 20 prior | 15 of 20 | ▲ Ahead (Clean gain from Whisper, not video; dropout on small model only.) |
| M04 Use-time act | Voiced speech, added noise | Voiced speech |  | ● Standard (0 dB training noise.) |
| M05 Sensing | Lip crops; log-Mel audio | Camera plus microphone |  | ● Standard (As Whisper-Flamingo.) |
| M06 Decoding | Gated decoder cross-attention; multilingual AV-HuBERT | Early fusion into one encoder |  | ● Standard (Fusion from [@rouditchenko2024whisper]; encoder swap 36.6 vs 37.4%.) |
| M07 Runtime aids | No external language model | Neural LM or none |  | ● Standard (Beam search only.) |
| M08 Output | One model, 9 languages | One multilingual model |  | ● Standard (As [@han2024xlavsr].) |
| M09 Confirmation | None | Mostly absent |  | – Not applicable (Offline.) |
| M10 Correction | None | Mostly absent |  | – Not applicable (Offline.) |
| M11 Eval reference | MuAViC test splits | Public split |  | ● Standard (As MuAViC.) |
| M12 Evaluation | One run each; ablation on 5 languages | One run |  | ● Standard (Noisy tests against Whisper only.) |
| M13 Hardware & limits | 651M / 1.39B parameters; 4 GPUs | Cost often reported |  | ● Standard (Large model not fine-tuned.) |

</details>

## Verdict

On clean MuAViC, the paper's [[1]](#ref-1) 20.4% average word error rate (WER) over the eight non-English languages was a new best for audio-visual models fine-tuned on the corpus's 1,141 hours, against 26.4% for XLAVS-R 2B [[2]](#ref-2), and no later study reports lower (Appendix; the [concurrent] MoHAVE reports 29.2% [[3]](#ref-3)); off-the-shelf audio-only Whisper large-v2 already scores 21.3% zero-shot on the same test, 0.9 points behind (Table I) <!--calc-->, and in MuAViC babble (0 dB as MoHAVE reports it for XLAVS-R) the paper trails XLAVS-R 2B, 34.6% against 24.5% over Spanish, French, Italian and Portuguese (Table A2) <!--calc-->. The one changed component, training (M03), is ahead for its Whisper initialisation only: none of 20 earlier multilingual lip-reading and audio-visual recognizers initialises from Whisper (Appendix), and that initialisation carries the clean result, since audio-only fine-tuned Whisper reaches 20.1% (Table I, §III-B), as the authors say. Their own decoder modality dropout cuts noisy WER from 44.6% to 36.6% (Table III), shown only for the small model on five languages. The strongest overreach is "noise-robust": every noisy comparison is with audio-only Whisper (Table II, Fig. 2), none with XLAVS-R. Gains "on all languages" in noise fail for Arabic with the small model (Table II) and for French at 5 to 10 dB in four noise conditions (Table A2).

## Against the field, component by component

### M03 Training: Whisper initialisation and decoder modality dropout

**Usual approach:** Of 20 earlier multilingual lip-reading and audio-visual recognition studies, 15 start from an audio-visual or visual self-supervised encoder or from scratch, one from a self-supervised audio model (XLAVS-R [[2]](#ref-2)), and four use Whisper only to label data or identify the language, such as Yeo et al. [[4]](#ref-4) and Fast Conformer [[5]](#ref-5); none initialises from Whisper (Appendix); the [concurrent] Prajwal et al. map lips into a frozen Whisper [[6]](#ref-6). Three of the 20 use modality dropout, all before fusion into one encoder: AV-HuBERT [[7]](#ref-7), XLAVS-R and Fast Conformer (Appendix). mWhisper-Flamingo fine-tunes Whisper and zeroes the audio or video stream at the decoder's separate cross-attention layers (§II).

**State of the art:** This paper (2025), 20.4% clean (Table I); the [concurrent] MoHAVE-Large (2025) reports 29.2% [[3]](#ref-3). In MuAViC babble on Spanish, French, Italian and Portuguese, XLAVS-R 2B (2024) averages 24.5% [[2]](#ref-2) and MoHAVE about 21% [[3]](#ref-3), against 34.6% here (Table A2) <!--calc-->.

The 6.0-point clean lead over XLAVS-R 2B, 23% relative <!--calc-->, comes from initialisation, not vision. Whisper medium zero-shot already beats XLAVS-R 2B, 22.9% against 26.4% (§III-B), and adding video moves clean WER from 20.1% to 20.4% (Table I). The sides are not label-matched: Whisper brings 680k hours of transcribed audio (§I), XLAVS-R 436K hours of unlabelled audio [[2]](#ref-2). It is ahead as the first multilingual audio-visual recognizer initialised from Whisper, and by result over earlier audio-visual systems on the same fine-tuning videos and test. The closest prior is the group's English-input Whisper-Flamingo [[8]](#ref-8).

Without decoder modality dropout, the fine-tunable model scores 44.6%, the same as audio-only Whisper at 44.4%, so the decoder ignores the video; training half the time on video-only inputs gives 36.6% (Table III), 18% relative <!--calc-->. Audio-only dropout, the fine-tuning recipe of XLAVS-R (50% audio-visual, 50% audio-only [[2]](#ref-2)), gives no gain here (44.6%, Table III), as the authors explain (§III-D). Alone it is standard: a new placement of a common device, shown on one model size and five languages, with minor clean differences (§III-D).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced TED speech, 9 languages | Voiced speech | – | standard |
| M02 Training-only supervision | Native-script transcripts | Text labels | – | standard |
| M03 Training and adaptation | Whisper initialised (ahead); decoder modality dropout (standard alone) | Audio-visual or visual encoder, or scratch; of 20 prior (15) | This paper, 20.4% clean; [[2]](#ref-2) 26.4% before | ahead |
| M04 Use-time action | Voiced speech, added noise | Voiced speech | – | standard |
| M05 Sensors | Lip crops; log-Mel audio | Camera plus microphone | – | standard |
| M06 Processing and decoding | Gated decoder cross-attention; multilingual AV-HuBERT | Early fusion into one encoder | – | standard |
| M07 Lexicon and LM | No external language model | Neural LM or none | – | standard |
| M08 Output | One model, 9 languages | One multilingual model | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | MuAViC test splits | Public split | – | standard |
| M12 Evaluation | One run each; ablation on 5 languages | One run | – | standard |
| M13 Device and cost | 651M / 1.39B parameters; 4 GPUs | Cost often reported | – | standard |

## Where the claims outrun the evidence

- **Noise robustness against the field.** Even XLAVS-R 300M averages 28.8% in noise on the same four languages [[2]](#ref-2) <!--calc-->. XLAVS-R trains on MuAViC babble, mWhisper-Flamingo on MUSAN babble and English LRS3 speech (§III-A), a plausible cause; the mixtures are not shown to be identical, and XLAVS-R states 0 dB only for training.
- **"All languages."** Arabic is -0.8% relative for the small models and near 100% WER for all (Table II, §III-C); French reverses at 5 to 10 dB (Table A2).
- **Hours in Table I.** Whisper rows list no training hours, hiding 680k transcribed hours (§I); Fast Conformer, listed at 1,141 hours, trains on 3,735 [[5]](#ref-5).
- **Copied numbers, different scorers.** XLAVS-R scores after the Whisper normaliser [[2]](#ref-2); this paper strips punctuation itself (§III-A). The same Whisper Large scores 9.4% on French in Fast Conformer's run [[5]](#ref-5) and 14.5% here (Table I), so cross-paper margins carry scorer differences.
- **Dropout settings chosen on the reported table.** The probabilities are the best Table III result (§II), and the table does not say whether it reports validation or test data. This leaves the 44.6% to 36.6% gap intact, not the choice of 36.6% over 36.9% (§III-D).

## What the field needs next

- M03: the dropout ablation on the medium model and all eight languages, plus video-only dropout in an early-fusion model such as XLAVS-R.
- M12: a shared noisy MuAViC protocol with released mixtures and one scorer, with equal training noise.
- M03: Whisper-initialised against self-supervised-audio-initialised audio-visual models, same fine-tuning data and noise.

## Questions for the authors

- Is Table III computed on the validation or the test split?
- Which text normaliser is used, and is the language token forced at inference?
- How was the "Babble (MuAViC)" noise of Tables A1 and A2 built, and is it the mixture XLAVS-R used?
- How does the model score when trained with MuAViC babble?

## Appendix: literature search

- Setting: multilingual lip-reading and audio-visual recognizers with text output that share or transfer a model across two or more languages, the population of the multilingual run-spread topic table (172 studies merged by real title, one decision each), re-dated against 2025-02 (prior before 2024-08, [concurrent] 2024-08 to 2025-08, [later] after 2025-08; no study changes bin), plus Li et al. (ASRU 2023), reference 48 of the target, which the collection lacks. Prior 25 (20 with source text), [concurrent] 6 including the target, [later] 1, excluded 142. English-only systems the target cites are excluded by the setting rule, except AV-HuBERT, included for its multilingual pre-training experiment; Whisper-Flamingo [[8]](#ref-8) is named separately as the same group's English-input prior.
- M03, pretrained-asr-initialisation-multilingual-avsr (new topic). Inclusion rule: each prior study with source text labelled, from keyword matches read at the matching passage, by how its recognizer is initialised and by whether and where training withholds a whole modality. 1,526 unique studies slot-filled in M03 across the collection; 95 unique studies matched the population keywords. Prior 20 with source text: Whisper initialisation 0; self-supervised audio initialisation 1 (XLAVS-R); Whisper for labels or language identification only 4; other designs 15 (confirmed). Modality dropout: before fusion into one encoder 3; at the decoder's cross-attention 0; not stated 17 (confirmed). Earlier clean eight-language MuAViC audio-visual results: 3 studies (MuAViC, Intuitive Multilingual [[9]](#ref-9), XLAVS-R); best XLAVS-R 2B 26.4%. Whole-collection keyword search (Whisper with multilingual and lip or audio-visual terms): 154 studies, 0 of them first public before 2024-08 with a Whisper-initialised multilingual lip-based recognizer. Read: [[2]](#ref-2), [[5]](#ref-5), [[4]](#ref-4), [[8]](#ref-8), [[7]](#ref-7) (prior); [[3]](#ref-3), [[6]](#ref-6) ([concurrent]). Known-item recall 1.0 (9 of 9 decoders the target cites that the collection holds).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Rouditchenko, A., Thomas, S., Kuehne, H., Feris, R., Glass, J. “mWhisper-Flamingo for Multilingual Audio-Visual Noise-Robust Speech Recognition.” *IEEE Signal Processing Letters*, 2025, 32, 2144-2148. doi:[10.1109/LSP.2025.3569210](https://doi.org/10.1109/LSP.2025.3569210). arXiv:[2502.01547](https://arxiv.org/abs/2502.01547). Target. [wiki: arxiv-2502.01547](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.01547/article.md)
2. <a id="ref-2"></a>Han, H., Anwar, M., Pino, J., Hsu, W., Carpuat, M., Shi, B., et al. “XLAVS-R: Cross-Lingual Audio-Visual Speech Representation Learning for Noise-Robust Speech Perception.” *Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2024, 12896-12911. doi:[10.18653/v1/2024.acl-long.697](https://doi.org/10.18653/v1/2024.acl-long.697). arXiv:[2403.14402](https://arxiv.org/abs/2403.14402). Prior; best earlier clean MuAViC result; published noisy MuAViC results. [wiki: arxiv-2403.14402](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.14402/article.md)
3. <a id="ref-3"></a>Kim, S., Jang, K., Bae, S., Cho, S., Yun, S. “MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition.” *Proceedings of the 42nd International Conference on Machine Learning (ICML)*, 2025. arXiv:[2502.10447](https://arxiv.org/abs/2502.10447). Concurrent; clean and noisy MuAViC results. [concurrent] [wiki: arxiv-2502.10447](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.10447/article.md)
4. <a id="ref-4"></a>Yeo, J. H., Kim, M., Watanabe, S., Ro, Y. M. “Visual Speech Recognition for Languages with Limited Labeled Data Using Automatic Labels from Whisper.” *ICASSP 2024 - 2024 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10471-10475. doi:[10.1109/ICASSP48485.2024.10446720](https://doi.org/10.1109/ICASSP48485.2024.10446720). arXiv:[2309.08535](https://arxiv.org/abs/2309.08535). Prior; Whisper as labeller only. [wiki: arxiv-2309.08535](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.08535/article.md)
5. <a id="ref-5"></a>Burchi, M., Puvvada, K. C., Balam, J., Ginsburg, B., Timofte, R. “Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer.” *ICASSP 2024 - 2024 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10211-10215. doi:[10.1109/ICASSP48485.2024.10445891](https://doi.org/10.1109/ICASSP48485.2024.10445891). arXiv:[2405.12983](https://arxiv.org/abs/2405.12983). Prior; early fusion with modality dropout; Whisper as labeller and baseline. [wiki: arxiv-2405.12983](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.12983/article.md)
6. <a id="ref-6"></a>Prajwal, K. R., Afouras, T., Zisserman, A. “Speech Recognition Models are Strong Lip-readers.” *Interspeech 2024*, 2024, 2425-2429. doi:[10.21437/Interspeech.2024-2290](https://doi.org/10.21437/Interspeech.2024-2290). Concurrent; lip input mapped into a frozen pretrained ASR model; visual spoken-language identification. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-recognition-models-are-strong-lip-readers) [wiki: isca-prajwal24-lipreaders](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-prajwal24-lipreaders/article.md) [wiki: isca-prajwal24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-prajwal24_interspeech/article.md)
7. <a id="ref-7"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). Prior; modality dropout before fusion. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
8. <a id="ref-8"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech 2024*, 2024, 2420-2424. doi:[10.21437/Interspeech.2024-322](https://doi.org/10.21437/Interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Prior; same group; English audio-visual input. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md) [wiki: isca-rouditchenko24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24-whisperflamingo/article.md) [wiki: in24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-whisperflamingo/article.md)
9. <a id="ref-9"></a>Hong, J., Park, S. J., Ro, Y. M. “Intuitive Multilingual Audio-Visual Speech Recognition with a Single-Trained Model.” *Findings of the Association for Computational Linguistics: EMNLP 2023*, 2023, 4886-4890. doi:[10.18653/v1/2023.findings-emnlp.324](https://doi.org/10.18653/v1/2023.findings-emnlp.324). arXiv:[2310.14946](https://arxiv.org/abs/2310.14946). Prior; clean eight-language MuAViC result. [wiki: arxiv-2310.14946](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.14946/article.md)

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
- [`components/M03/pretrained-asr-initialisation-multilingual-avsr.csv`](../../components/M03/pretrained-asr-initialisation-multilingual-avsr.csv): M03 topic "pretrained-asr-initialisation-multilingual-avsr", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Cocktail-Party Audio-Visual Speech Recognition](../cocktail-party-audio-visual-speech-recognition/) (2025). Silent-face <unk> training, interferer and dialog augmentation and a recorded test are standard; the 67% gain is the fixed-chunk column, set by silent-face time.
- [CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization](../cogenav-versatile-audio-visual-representation-learning-via-contrastive-generative-synchronization/) (2025). Clean LRS2 audio-visual WER 1.27% was level with the best earlier result (1.4%); lip reading (22.0%, revised 20.5%) trailed RAVEn, and the noisy result is not compared with earlier systems.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
