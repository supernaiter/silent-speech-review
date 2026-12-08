# Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge

Minsu Kim, Jeong Hun Yeo, Jeongsoo Choi, Yong Man Ro. ICCV 2023. [doi:10.1109/ICCV51070.2023.01409](https://doi.org/10.1109/ICCV51070.2023.01409) · [arXiv:2308.09311](https://arxiv.org/abs/2308.09311)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Public corpora; no participant action | Speech corpora |  | – Not applicable (None.) |
| M02 Teacher signal | Target-language audio-text pairs; English audio speech units (training only) | Distillation from an audio or ASR model; of 12 prior | 7 of 12 | ● Standard (Memory recall: same-group priors [@kim2021mabm; @kim2022mvm].) |
| M03 Train / calibrate | English speech-unit encoder; decoder pre-trained on target-language audio-text | Transfer from another or several languages; of 7 prior | 4 of 7 | ● Standard (Appendix B: 59.74% mTEDx-IT with a 3,448 h English encoder.) |
| M04 Use-time act | Voiced speech; video only at test | Voiced speech video |  | ● Standard (No audio at test.) |
| M05 Sensing | 96x96 grayscale lip crops | Mouth crops |  | ● Standard (AV-HuBERT front end.) |
| M06 Decoding | AV-HuBERT encoder; memory-augmented decoder | Transformer encoder-decoder |  | ● Standard (Memory designs: M02 topic.) |
| M07 Runtime aids | No external language model; decoder output only | Text LM at decoding (Ma et al.) or none |  | ● Standard (Judged in M03 [@ma2022multilingual].) |
| M08 Output | SentencePiece subwords, 1,000 entries | Subword or character text |  | ● Standard (All languages.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline.) |
| M11 Eval reference | mTEDx, LRS2, MLS transcripts | Corpus transcripts |  | ● Standard (Test utterance lists not given.) |
| M12 Evaluation | mTEDx and LRS2 WER; no spread | Neither run spread nor interval; of 7 prior | 5 of 7 | ● Standard (Ma et al. report ten runs.) |
| M13 Hardware & limits | Not addressed | Not addressed |  | – Not applicable (Benchmark only.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes what trains the decoder (M02, M06: target-language audio-text pairs stored as audio features in a memory read with speech units) and the transfer recipe (M03); both are standard. The memory continues the group's lineage, as Sec. 3.2 states [[2]](#ref-2), [[3]](#ref-3); new is its filling from audio-text without video. Over the 3,448 h English model of Appendix B the decoder adds 0.33 to 2.94 WER points, while moving that encoder from 814 h to 3,448 h of English video changes Italian by 17.91 points, Tables 14 to 17 (inference). In that configuration, without a language model, the method is 1.04 points behind Ma et al. in Italian on the same training video and ahead in Portuguese and French, where Ma et al. add other video [[4]](#ref-4); the main-text configuration trails by 6.93 to 13.26 points (inference). No margin carries a spread, as in 5 of 7 prior multilingual lip-reading studies (Appendix).

## Against the field, component by component

### M02 and M06 Training-only supervision: audio-text memory decoder

**Usual approach:** Of 12 prior lip-reading and video-to-speech studies that transfer audio into a video-only model, 7 distil from an audio or ASR model, 3 regress audio features and 2 recall audio from a memory (pattern match, one design each, Appendix); the 2 are this group's MABM and MVM, and the target cites two more of its memory designs (refs. 19, 35).

**State of the art:** Yeo et al. reach 51.79% Italian WER without a language model from 152 h of video, 46 h human-labelled and the rest Whisper-labelled, on a 3,448 h model (2024) [[5]](#ref-5) [concurrent]; with the 46 h only, 60.40%, against 59.74% here (Table 14).

LipSound2 already reused a recogniser trained on Mandarin audio-text for lip reading [[6]](#ref-6). The memory is isolated only in Italian (Table 8: 71.01% to 68.04%). ASR Pre-train lacks both the memory and the speech-unit input (Sec. 4.4); the full method beats it by 0.93, 0.64 and 1.06 points in French, Spanish and Portuguese, Tables 4 to 6 (inference). Verdict: standard; the memory is shown in one language.

### M03 Training and adaptation: English encoder, target-language decoder

**Usual approach:** Of 7 prior video lip-reading decoders using two or more languages, 4 pre-train in another language or on multilingual data and then transfer (confirmed, Appendix); Ma et al. initialise from English models and decode with a per-language text language model [[4]](#ref-4).

**State of the art:** One model for five languages, pretrained on 5,512 h and fine-tuned on 4,545 h of video-text (152 h Italian, mostly automatic labels), reaches 49.7% Italian WER (2024) [[7]](#ref-7) [concurrent]; the only prior mTEDx values (Appendix) are Ma et al.'s ten-run means, 58.7% Italian (864 h row).

The authors' best configuration (Appendix B: a [concurrent] 3,448 h automatically labelled English encoder plus a residual connection) gives 59.74%, 56.96%, 58.57% and 64.92% in Italian, Spanish, Portuguese and French. Italian is the like-for-like pair: both fine-tune on mTEDx-IT video only. In Portuguese the paper is 3.83 points ahead (inference), but Ma et al. train on CMU-MOSEAS video too. Verdict: standard; most of the Appendix B gain comes from the larger English encoder.

### M12 Evaluation: uncertainty of the margins

**Usual approach:** 5 of 7 prior multilingual lip-reading studies report neither run spread nor a confidence interval (confirmed, Appendix); so does the target.

**State of the art:** Ma et al. report ten-run means and standard deviations (2022) [[4]](#ref-4); Gimeno-Gómez and Martínez-Hinarejos give bootstrap 95% intervals [[8]](#ref-8).

Ma et al.'s standard deviations of 0.3 to 0.5 points put the 0.64-point Spanish and 0.33-point French margins within about two standard deviations (inference). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Public corpora; no participant action | Speech corpora | – | not applicable |
| M02 Training-only supervision | Target-language audio-text pairs; English audio speech units (training only) | Distillation from an audio or ASR model; of 12 prior (pattern match 7) | [[5]](#ref-5) [concurrent] 51.79% mTEDx-IT WER | standard |
| M03 Training and adaptation | English speech-unit encoder; decoder pre-trained on target-language audio-text | Transfer from another or several languages; of 7 prior (confirmed 4) | [[7]](#ref-7) [concurrent] 49.7% mTEDx-IT WER | standard |
| M04 Use-time action | Voiced speech; video only at test | Voiced speech video | – | standard |
| M05 Sensors | 96x96 grayscale lip crops | Mouth crops | – | standard |
| M06 Processing and decoding | AV-HuBERT encoder; memory-augmented decoder | Transformer encoder-decoder | – | standard |
| M07 Lexicon and LM | No external language model; decoder output only | Text LM at decoding (Ma et al.) or none | – | standard |
| M08 Output | SentencePiece subwords, 1,000 entries | Subword or character text | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | mTEDx, LRS2, MLS transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | mTEDx and LRS2 WER; no spread | Neither run spread nor interval; of 7 prior (confirmed 5) | [[4]](#ref-4) 58.7±0.3% mTEDx-IT WER | standard |
| M13 Device and cost | Not addressed | Not addressed | – | not applicable |

## Where the claims outrun the evidence

- The baselines are re-implementations without a language model, as Sec. 4.4 and Sec. 4.2 state: CM-seq2seq with 814 h of English pretraining gives 78.31% Italian WER (Table 3), against 71.5% for Ma et al.'s pretrained on LRW alone (Table S13); Tables 3 to 6 omit Ma et al.'s values.
- The LRS2 claim (23.8%, Table 2) rests on 1.7 points over AV-HuBERT and 0.5 over VATLM, with no spread; the decoder is pretrained on 656 h of LRS2 and LRS3 transcribed audio (App. A.1.1), while Sec. 5.1 frames the table as LRS2 video-text only.
- Italian audio-text hours are 294 h (Tables 3, 7), 293 h (Table 8) and 297 h (Table 10).
- The authors concede that 12 h of audio-text gives 86.7% WER, worse than the scratch decoder's 73.24% (Sec. 5.3).

## What the field needs next

1. M03, M07: audio-text decoder pretraining against a text language model on the same transcripts, both on the 3,448 h encoder.
2. M12: ten-run means and standard deviations for every margin under three points.
3. M02: the memory ablation in all four languages, without the Appendix B residual connection, and with automatically labelled video [[5]](#ref-5).
4. M03: a non-Romance target, testing the shared-phoneme rationale that bilingual lip reading already used [[9]](#ref-9).

## Questions for the authors

- Do the filtered mTEDx tests (0.4 h Italian) match Ma et al.'s?
- How many runs stand behind each WER, and what selected the checkpoints?
- Which Italian audio-text amount (293 h, 294 h or 297 h) is correct?

## Appendix: literature search

Target first public 2023-08 (arXiv); prior means first public before 2023-02, [concurrent] 2023-02 to 2024-02; month from the arXiv id or venue, else year.

- M02, audio-knowledge-transfer-to-video (published table, appended). Inclusion rule: lip-reading and video-to-speech studies that take only lip or face video at test and use paired audio or a speech model in training; the table's earlier in-scope list extended to 2023-02, plus Ma et al. 2022 and LiRA; SimulLR (distillation only in related work) and AV-HuBERT (self-supervised cluster targets, counted under M03) excluded; target versions excluded. Ledger counts: slot-filled 31; pattern match 54 unique studies. Prior: 12 unique; one design each: distillation 7, audio-feature regression or latent prediction 3, memory recall 2 (MABM, MVM; same group). [concurrent] pattern matches: 8, memory recall 3 (incl. AKVSR, same group). Read in full: [[2]](#ref-2), [[3]](#ref-3), [[6]](#ref-6), [[5]](#ref-5). Known-item recall 1.0 on the table's current seed set (0.67 in its earlier tally).
- M03, cross-language-decoder-training (published table, appended). Inclusion rule: decoders whose own experiments use two or more languages or transfer across languages, narrowed to video-input lip reading with text output; synthesis, language identification, cued speech, lip passwords, recognition needing audio at test, non-video decoders and a project description excluded; a Spanish transfer study [[8]](#ref-8), excluded as a mention in the published table, is added. Ledger counts: slot-filled 1,526; the published table holds 24 prior decoders (pretrain then transfer 12, confirmed); here 7 prior, 8 [concurrent]. Designs among the 7 (confirmed): transfer from another language or multilingual data 4, joint bilingual training 2, multilingual self-supervised pretraining with an English test 1 [[10]](#ref-10); a target-language audio-text recogniser 1 (LipSound2); a target-language text language model 1 and mTEDx results 1 (Ma et al.). Read in full: [[4]](#ref-4), [[6]](#ref-6), [[9]](#ref-9), [[7]](#ref-7). Known-item recall 1.0 (seed set of the published table).
- M12, multilingual-lipreading-run-spread-and-baselines (new). Inclusion rule: the 7 prior studies of the M03 population and the two [concurrent] mTEDx studies read, each classified from the full text by run spread or confidence interval; a spread over test subsets is not counted. Ledger counts: slot-filled 6,960; pattern match 9 unique studies by title; 9 classified (confirmed), target excluded. Usual design: neither reported, 5 of 7 prior; ten-run spread 1 (Ma et al.), bootstrap intervals 1; [concurrent] 0 of 2. Read in full: [[4]](#ref-4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Kim, M., Yeo, J. H., Choi, J., Ro, Y. M. “Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge.” *Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023. doi:[10.1109/ICCV51070.2023.01409](https://doi.org/10.1109/ICCV51070.2023.01409). arXiv:[2308.09311](https://arxiv.org/abs/2308.09311). [wiki: cvf-kim23-lowresource-lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-kim23-lowresource-lipread/article.md) [wiki: cvf23-kim_lowres](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-kim_lowres/article.md) [wiki: doi-10.1109-iccv51070.2023.01409](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-iccv51070.2023.01409/article.md) [wiki: arxiv-2308.09311](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.09311/article.md)
2. <a id="ref-2"></a>Kim, M., Hong, J., Park, S. J., Ro, Y. M. “Multi-modality Associative Bridging through Memory: Speech Sound Recollected from Face Video.” *Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV)*, 2021. doi:[10.1109/ICCV48922.2021.00036](https://doi.org/10.1109/ICCV48922.2021.00036). arXiv:[2204.01265](https://arxiv.org/abs/2204.01265). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multi-modality-associative-bridging-through-memory-speech-sound-recollected-from-face-video) [wiki: cvf-kim21-mabm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-kim21-mabm/article.md) [wiki: arxiv-2204.01265](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.01265/article.md)
3. <a id="ref-3"></a>Kim, M., Yeo, J. H., Ro, Y. M. “Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022. doi:[10.1609/aaai.v36i1.20003](https://doi.org/10.1609/aaai.v36i1.20003). arXiv:[2204.01725](https://arxiv.org/abs/2204.01725). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/distinguishing-homophenes-using-multi-head-visual-audio-memory-for-lip-reading) [wiki: arxiv-2204.01725](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.01725/article.md)
4. <a id="ref-4"></a>Ma, P., Petridis, S., Pantic, M. “Visual Speech Recognition for Multiple Languages in the Wild.” *Nature Machine Intelligence*, 2022. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)
5. <a id="ref-5"></a>Yeo, J. H., Kim, M., Watanabe, S., Ro, Y. M. “Visual Speech Recognition for Languages with Limited Labeled Data Using Automatic Labels from Whisper.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024. doi:[10.1109/ICASSP48485.2024.10446720](https://doi.org/10.1109/ICASSP48485.2024.10446720). arXiv:[2309.08535](https://arxiv.org/abs/2309.08535). [concurrent] [wiki: arxiv-2309.08535](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.08535/article.md)
6. <a id="ref-6"></a>Qu, L., Weber, C., Wermter, S. “LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading.” *IEEE Transactions on Neural Networks and Learning Systems*, 2022. doi:[10.1109/TNNLS.2022.3191677](https://doi.org/10.1109/TNNLS.2022.3191677). arXiv:[2112.04748](https://arxiv.org/abs/2112.04748). [wiki: arxiv-2112.04748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.04748/article.md) [wiki: doi-10.1109-tnnls.2022.3191677](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnnls.2022.3191677/article.md)
7. <a id="ref-7"></a>Kim, M., Yeo, J. H., Park, S. J., Rha, H., Ro, Y. M. “Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation.” *Proceedings of the 32nd ACM International Conference on Multimedia*, 2024. doi:[10.1145/3664647.3681221](https://doi.org/10.1145/3664647.3681221). arXiv:[2401.09802](https://arxiv.org/abs/2401.09802). [concurrent] [wiki: arxiv-2401.09802](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.09802/article.md)
8. <a id="ref-8"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “Speaker-Adapted End-to-End Visual Speech Recognition for Continuous Spanish.” *IberSPEECH 2022*, 2022. doi:[10.21437/IberSPEECH.2022-9](https://doi.org/10.21437/IberSPEECH.2022-9). arXiv:[2311.12480](https://arxiv.org/abs/2311.12480). [wiki: ib22-vsr-sat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ib22-vsr-sat/article.md) [wiki: arxiv-2311.12480](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.12480/article.md)
9. <a id="ref-9"></a>Luo, M., Yang, S., Chen, X., Liu, Z., Shan, S. “Synchronous Bidirectional Learning for Multilingual Lip Reading.” *British Machine Vision Conference (BMVC)*, 2020. arXiv:[2005.03846](https://arxiv.org/abs/2005.03846). [wiki: arxiv-2005.03846](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.03846/article.md)
10. <a id="ref-10"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)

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
- [`components/M03/cross-language-decoder-training.csv`](../../components/M03/cross-language-decoder-training.csv): M03 topic "cross-language-decoder-training", every candidate paper with its decision (1526 slot-filled, 0 pattern match, usual design in 12, 4 read in full)
- [`components/M12/multilingual-lipreading-run-spread-and-baselines.csv`](../../components/M12/multilingual-lipreading-run-spread-and-baselines.csv): M12 topic "multilingual-lipreading-run-spread-and-baselines", every candidate paper with its decision (6960 slot-filled, 9 pattern match, usual design in 5, 1 read in full)


## More reviews in Lip & face video

- [Audio-Visual Efficient Conformer for Robust Speech Recognition](../audio-visual-efficient-conformer-for-robust-speech-recognition/) (2023). Intermediate CTC (M02) and Efficient Conformer back-ends (M06): standard, each shown once; LRS3 1.8% is not state of the art on public data against prior AV-HuBERT 1.4%.
- [Audio-visual video-to-speech synthesis with synthesized input audio](../audio-visual-video-to-speech-synthesis-with-synthesized-input-audio/) (2023). A second synthesis pass on first-pass speech (M06) and modality dropout (M03) are standard; gains are small and inconsistent, earlier systems keep lower WER, and no equal-training control exists.
- [Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels](../auto-avsr-audio-visual-speech-recognition-with-automatic-labels/) (2023). ASR transcripts as training labels (M02) are standard (Afouras 2020, Ma 2022); scale cuts LRS3 VSR WER to 19.1%, but no run spread is reported and USR 2.0 reaches 17.6%.
- [AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations](../av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ/) (2023). AV-data2vec moves data2vec's EMA-teacher objective into one AV encoder (M03): standard, as concurrent AV2vec matched it; targets are audio-only and an ASR tie undercuts 'all settings'.
- [High-Quality Automatic Voice Over with Accurate Alignment: Supervision through Self-Supervised Discrete Speech Units](../high-quality-automatic-voice-over-with-accurate-alignment-supervision-through-self-supervised-discrete-speech-units/) (2023). An automatic voice-over system that supervises alignment by predicting self-supervised discrete speech units from text and lip video, improving lip-sync and speech quality on a single-speaker dataset. Not an SSI paper.
- [Improving the Gap in Visual Speech Recognition Between Normal and Silent Speech Based on Metric Learning](../improving-the-gap-in-visual-speech-recognition-between-normal-and-silent-speech-based-on-metric-learning/) (2023). Joint normal-silent training does most of the gap closing; the viseme KL terms add 0.93 WER points with no run count reported, so the metric-learning gain is not established.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
