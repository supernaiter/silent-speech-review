# Intuitive Multilingual Audio-Visual Speech Recognition with a Single-Trained Model

Joanna Hong, Se Jin Park, Yong Man Ro. Findings of the Association for Computational Linguistics: EMNLP 2023, 2023. [doi:10.18653/v1/2023.findings-emnlp.324](https://doi.org/10.18653/v1/2023.findings-emnlp.324) · [arXiv:2310.14946](https://arxiv.org/abs/2310.14946)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech in TED and TEDx talks | Voiced speech video |  | ● Standard (MuAViC corpus [@anwar2023muavic].) |
| M02 Teacher signal | Human transcripts; language labels for the classifier | Human transcripts |  | ● Standard (Language labels come with the corpus.) |
| M03 Train / calibrate | Prompts in every layer of English-pretrained AV-HuBERT; joint CTC/attention plus language-class loss; inverse-square-root language weight | Separate fine-tuning or transfer per language, 8 of 14 earlier multilingual lip-video decoders | 8 of 14 | ● Standard (No ablation of prompts or weighting; with the baseline's attention-only objective the model is worse than the baseline (Table 1).) |
| M04 Use-time act | Voiced speech; audio and video at test, clean and MuAViC noise | Voiced speech |  | ● Standard (Noise type and SNR left to the MuAViC protocol.) |
| M05 Sensing | Face video plus audio | Camera plus microphone |  | ● Standard (Unchanged from MuAViC.) |
| M06 Decoding | AV-HuBERT front ends and encoder, transformer decoder | AV-HuBERT encoder with a transformer decoder |  | ● Standard (As in [@shi2022learning] and [@anwar2023muavic].) |
| M07 Runtime aids | Language predicted from the audio-visual input by a classifier; class passed to the decoder | Separate model per language, 8 of 14 earlier multilingual lip-video decoders | 8 of 14 | ● Standard (Language prediction in a joint lip-reading model already in [@luo2020synchronous], with an ablation; no identification accuracy or ablation here.) |
| M08 Output | Text in nine languages | Text |  | ● Standard (Output vocabulary not stated.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | MuAViC human-labelled test sets | Corpus test sets |  | ● Standard (1.2 to 2.0 h per non-English language [@anwar2023muavic].) |
| M12 Evaluation | WER per language; one result per configuration; baselines re-tested by the authors | WER per language, no run spread |  | ● Standard (The table's average includes English for the proposed model only; the text's noisy average (47.18) disagrees with the table.) |
| M13 Hardware & limits | Not stated | Parameter count or compute often stated |  | ✕ Not reported (No parameter count, training time or hardware.) |

</details>

## Verdict

On the clean MuAViC test the paper's [[1]](#ref-1) single model averages 39.45% word error rate (WER) over the eight non-English languages, behind the 33.8% MuAViC published for its earlier multilingual model [[2]](#ref-2) and level only with the authors' own re-test of that model (39.51%), while an independent re-test lists it at 39.1%; the [later] mWhisper-Flamingo now reaches 20.4% [[3]](#ref-3)<!--calc-->. Neither changed component is new: predicting the language and passing it to the decoder (M07) repeats the language-identity task of an earlier joint English-Mandarin lip reader [[4]](#ref-4), and prompt fine-tuning with a language-balanced loss (M03) combines the same group's speaker prompts [[5]](#ref-5) with language-balanced batches [[6]](#ref-6); both are standard. The main overreach is attribution: with the attention-only loss the prompted model is worse than the baseline, 42.04% against 39.51% clean and 61.38% against 59.75% noisy, so Table 1 shows no gain from the prompts on their own; a gain appears only once the CTC loss is added, while Sec. 4 credits the prompts<!--calc-->. The low-resource claim holds for German only (Table 1).

## Against the field, component by component

### M07 Use-time lexicon and auxiliary information: the output language

**Usual approach:** 8 of 14 earlier multilingual lip-video decoders train a separate model per language, like MuAViC's monolingual baselines; 5 train one joint model with the language implicit, MuAViC's multilingual model among them [[2]](#ref-2); 1 predicts the language identity [[4]](#ref-4) (Appendix). The paper predicts the language class from the prompted encoder and gives it to the decoder (Sec. 2, Fig. 1).

**State of the art:** no shared measure, as the paper reports no identification accuracy; on recognition mWhisper-Flamingo (2025) leads by about 19 points [[3]](#ref-3)<!--calc-->.

Luo et al. used the predicted language at inference to arbitrate between decoder branches, and the language task raised word accuracy from 86.78% to 87.32% on LRW and from 56.12% to 56.85% on LRW-1000 (Table 4) [[4]](#ref-4). The target cites neither this nor visual language identification [[6]](#ref-6), and no table isolates prompt or classifier. Verdict: standard.

### M03 Training and adaptation: prompts and language-balanced loss

**Usual approach:** 8 of the 14 earlier decoders fine-tune or transfer per language; 6 train jointly without reweighting languages, including the MuAViC baseline fine-tuned from English AV-HuBERT [[7]](#ref-7) on about 0.7K hours [[2]](#ref-2); none balances languages or tunes prompts (Appendix). The paper keeps that backbone and adds prompts, an inverse-square-root language weight (Eq. 11), CTC and language-class losses, and English training data.

**State of the art:** mWhisper-Flamingo (2025), a 1.39B model initialised from Whisper's 680k-hour audio pre-training and fine-tuned on the same 1,141 h of MuAViC video, reaches 20.4%, and audio-only fine-tuned Whisper Medium 20.1% [[3]](#ref-3); the [concurrent] XLAVS-R 2B (2024) reaches 26.4% [[8]](#ref-8) [[3]](#ref-3).

The same group tuned prompts of a lip-reading network per speaker, in every CNN layer and at the Transformer input [[5]](#ref-5); batches were balanced per language for lip-video language identification [[6]](#ref-6), and the inverse-square-root weight is the loss form of the square-root language sampling common in multilingual audio recognition, outside this population. The comparison is not label-matched: only the proposed model also trains on the 436 h English set, which adds 62% to the 708 h of the eight scored languages<!--calc-->. The weight targets small languages (Sec. 2.2.1), yet against the baseline German (10 h) gains 7.91 points while Arabic (16 h), Greek (25 h) and Russian (49 h) lose 0.45, 4.45 and 8.62<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech in TED and TEDx talks | Voiced speech video | – | standard |
| M02 Training-only supervision | Human transcripts; language labels for the classifier | Human transcripts | – | standard |
| M03 Training and adaptation | Prompts in every layer of English-pretrained AV-HuBERT; joint CTC/attention plus language-class loss; inverse-square-root language weight | Separate fine-tuning or transfer per language, 8 of 14 earlier multilingual lip-video decoders (8) | [[3]](#ref-3) 20.4% clean non-English average WER (Whisper-initialised, 1.39B) | standard |
| M04 Use-time action | Voiced speech; audio and video at test, clean and MuAViC noise | Voiced speech | – | standard |
| M05 Sensors | Face video plus audio | Camera plus microphone | – | standard |
| M06 Processing and decoding | AV-HuBERT front ends and encoder, transformer decoder | AV-HuBERT encoder with a transformer decoder | – | standard |
| M07 Lexicon and LM | Language predicted from the audio-visual input by a classifier; class passed to the decoder | Separate model per language, 8 of 14 earlier multilingual lip-video decoders (8) | – | standard |
| M08 Output | Text in nine languages | Text | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | MuAViC human-labelled test sets | Corpus test sets | – | standard |
| M12 Evaluation | WER per language; one result per configuration; baselines re-tested by the authors | WER per language, no run spread | – | standard |
| M13 Device and cost | Not stated | Parameter count or compute often stated | – | not reported |

## Where the claims outrun the evidence

- Table 1's Avg includes English for the proposed models (35.34%) but not for the baseline (39.51%); on matched languages the gap is 0.06 points, on test sets of 7 to 13 speakers per language and no repeated runs<!--calc-->.
- Sec. 4 gives the noisy average as 47.18%; the table entries average 57.18%, the value that fits the stated 4.31% relative gain<!--calc-->. The authors concede a 2.4% relative gap to monolingual models in noise.
- The baselines are re-tests of the released models ("we test the provided trained model", Sec. 4): 39.51% clean and 59.75% noisy against MuAViC's published 33.8% and 52.7% (Tables 3 and 4); the paper loses against both published values and does not mention them<!--calc-->. An independent re-test gives 39.1% clean [[3]](#ref-3), so neither group reproduces the published value.

## What the field needs next

- M07: report identification accuracy and WER with predicted, oracle and no language class, as Luo et al. did at word level [[4]](#ref-4).
- M03: at a fixed loss, remove prompts, language weight and English data one at a time.
- M12: average over matched languages with repeated runs.

## Questions for the authors

- Did training use MuAViC's noise mix on a share of samples, as MuAViC did, or babble only?
- How many prompts, which vocabulary, beam and training length?
- How does the predicted class enter the decoder, and is the true language used in training?
- Which scorer, text normalization and checkpoint gave 39.51% and 59.75% for the released MuAViC model, against the published 33.8% and 52.7%?

## Appendix: literature search

- Setting, the same for both topics: lip-video decoders (VSR and AVSR) with text or word-class output whose own experiments decode two or more languages, versions merged by real title, dated against 2023-10 (prior before 2023-04-23; [concurrent] 2023-04-23 to 2024-04-23; [later] after). Candidates: 107 records from the multilingual lip-reading search plus 3 studies named here; 110 records, each with an include or exclude decision: 14 prior, 7 [concurrent] and 9 [later] unique studies included, the target, 65 records excluded (English-only output such as AV-HuBERT, language-label output such as Afouras 2020, translation or speech output, perception studies, surveys, single-language decoders), 0 unclassified.
- M07, multilingual-output-language-selection (topic table, appended). Inclusion rule: the setting above, labelled by how the output language is set. Of 14 prior: separate model per language 8; joint model, language implicit 5; joint model predicting the language and using it at decoding 1 [[4]](#ref-4); shared decoder given the language 0. [Concurrent], 7: per language 4, implicit 1, given to a shared decoder 2, predicted 0. The topic table's broader production setting (119 studies with this component recorded, slot-filled, unique studies; 24 earlier decoders, 16 with the language given) is unchanged. Check over the 14 prior source texts for language identity, identification, token, tag, embedding, label or classifier wording: 1 study. Read: [[4]](#ref-4) (Sec. 3, Table 4), [[6]](#ref-6) (Sec. 1), [[2]](#ref-2) (Tables 1, 3 and 4), [[3]](#ref-3) (Table I). Known-item recall 1.0 (3 of 3 multilingual decoders the target cites).
- M03, cross-language-decoder-training (topic table, appended). Inclusion rule: the same population, labelled by how training treats the languages, with prompt tuning as a second label. Of 14 prior: per-language fine-tuning or transfer 8; joint training without language reweighting 6; joint training with language-balanced batches or loss weights 0; prompt tuning 0. The topic table's broader setting (1,526 studies with this component recorded, slot-filled, unique studies; pretraining then transfer 12 of 24 earlier decoders) is unchanged. Keyword matches over the whole collection for language-imbalance and language-balancing wording in lip-video studies: 16 records, 8 unique studies, of which only [[6]](#ref-6) precedes the target (a language classifier, no recognizer). Read: [[6]](#ref-6) (Sec. 3), [[5]](#ref-5) (Secs. 1 and 3), [[2]](#ref-2) (Sec. 4.1). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Hong, J., Park, S. J., Ro, Y. M. “Intuitive Multilingual Audio-Visual Speech Recognition with a Single-Trained Model.” *Findings of the Association for Computational Linguistics: EMNLP 2023*, 2023, 4886-4890. doi:[10.18653/v1/2023.findings-emnlp.324](https://doi.org/10.18653/v1/2023.findings-emnlp.324). arXiv:[2310.14946](https://arxiv.org/abs/2310.14946). Target. [wiki: arxiv-2310.14946](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.14946/article.md)
2. <a id="ref-2"></a>Anwar, M., Shi, B., Goswami, V., Hsu, W., Pino, J., Wang, C. “MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation.” *Interspeech 2023*, 2023, 4064-4068. doi:[10.21437/Interspeech.2023-2279](https://doi.org/10.21437/Interspeech.2023-2279). arXiv:[2303.00628](https://arxiv.org/abs/2303.00628). Prior; corpus and multilingual AV-HuBERT baseline. [wiki: arxiv-2303.00628](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.00628/article.md) [wiki: isca-anwar23-muavic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23-muavic/article.md) [wiki: isca-anwar23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23_interspeech/article.md)
3. <a id="ref-3"></a>Rouditchenko, A., Thomas, S., Kuehne, H., Feris, R., Glass, J. “mWhisper-Flamingo for Multilingual Audio-Visual Noise-Robust Speech Recognition.” *IEEE Signal Processing Letters*, 2025, 32, 2144-2148. doi:[10.1109/LSP.2025.3569210](https://doi.org/10.1109/LSP.2025.3569210). arXiv:[2502.01547](https://arxiv.org/abs/2502.01547). Later; best clean MuAViC non-English average. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mwhisper-flamingo-for-multilingual-audio-visual-noise-robust-speech-recognition) [wiki: arxiv-2502.01547](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.01547/article.md)
4. <a id="ref-4"></a>Luo, M., Yang, S., Chen, X., Liu, Z., Shan, S. “Synchronous Bidirectional Learning for Multilingual Lip Reading.” *British Machine Vision Conference (BMVC)*, 2020. arXiv:[2005.03846](https://arxiv.org/abs/2005.03846). Prior; joint English-Mandarin lip reading with a language-identity prediction task and its ablation. [wiki: arxiv-2005.03846](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.03846/article.md)
5. <a id="ref-5"></a>Kim, M., Kim, H., Ro, Y. M. “Prompt Tuning of Deep Neural Networks for Speaker-adaptive Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2025, 47(2), 1042-1055. doi:[10.1109/TPAMI.2024.3484658](https://doi.org/10.1109/TPAMI.2024.3484658). arXiv:[2302.08102](https://arxiv.org/abs/2302.08102). Prior, same group; prompt tuning of a VSR network per speaker. [wiki: arxiv-2302.08102](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.08102/article.md)
6. <a id="ref-6"></a>Afouras, T., Chung, J. S., Zisserman, A. “Now you're speaking my language: Visual language identification.” *Proc. Interspeech 2020*, 2020, 2402-2406. doi:[10.21437/Interspeech.2020-2921](https://doi.org/10.21437/Interspeech.2020-2921). Prior; language identification from lip video with language-balanced batches. [wiki: isca-afouras20-vislang](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras20-vislang/article.md)
7. <a id="ref-7"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). Prior; AV-HuBERT, the backbone. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
8. <a id="ref-8"></a>Han, H., Anwar, M., Pino, J., Hsu, W., Carpuat, M., Shi, B., et al. “XLAVS-R: Cross-Lingual Audio-Visual Speech Representation Learning for Noise-Robust Speech Perception.” *Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2024, 12896-12911. doi:[10.18653/v1/2024.acl-long.697](https://doi.org/10.18653/v1/2024.acl-long.697). arXiv:[2403.14402](https://arxiv.org/abs/2403.14402). Concurrent; multilingual audio-visual pre-training on MuAViC. [concurrent] [wiki: arxiv-2403.14402](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.14402/article.md)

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
- [`components/M03/cross-language-decoder-training.csv`](../../components/M03/cross-language-decoder-training.csv): M03 topic "cross-language-decoder-training", every candidate paper with its decision (1526 slot-filled, 0 pattern match, usual design in 12, 4 read in full)
- [`components/M07/multilingual-output-language-selection.csv`](../../components/M07/multilingual-output-language-selection.csv): M07 topic "multilingual-output-language-selection", every candidate paper with its decision (119 slot-filled, 0 pattern match, usual design in 16, 4 read in full)


## More reviews in Lip & face video

- [Audio-Visual Efficient Conformer for Robust Speech Recognition](../audio-visual-efficient-conformer-for-robust-speech-recognition/) (2023). Intermediate CTC and Efficient Conformer back-ends: standard, each shown once; LRS3 1.8% is not state of the art on public data against prior AV-HuBERT 1.4%.
- [Audio-visual video-to-speech synthesis with synthesized input audio](../audio-visual-video-to-speech-synthesis-with-synthesized-input-audio/) (2023). A second synthesis pass on first-pass speech and modality dropout are standard; gains are small and inconsistent, earlier systems keep lower WER, and no equal-training control exists.
- [Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels](../auto-avsr-audio-visual-speech-recognition-with-automatic-labels/) (2023). ASR transcripts as training labels are standard (Afouras 2020, Ma 2022); scale cuts LRS3 VSR WER to 19.1%, but no run spread is reported and USR 2.0 reaches 17.6%.
- [AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations](../av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ/) (2023). AV-data2vec moves data2vec's EMA-teacher objective into one AV encoder: standard, as concurrent AV2vec matched it; targets are audio-only and an ASR tie undercuts 'all settings'.
- [AVFormer: Injecting Vision into Frozen Speech Models for Zero-Shot AV-ASR](../avformer-injecting-vision-into-frozen-speech-models-for-zero-shot-av-asr/) (2023). First AV-ASR results from web pseudo-labels alone on three benchmarks, since passed (VisSpeech 16.6% vs 7.6% word error); the frozen-recogniser recipe carries the gain, video adds little.
- [Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition](../cross-modal-global-interaction-and-local-alignment-for-audio-visual-speech-recognition/) (2023). Cross-attention with a bottleneck and AV contrastive alignment are standard; the Transformer baseline trails the published from-scratch row, cutting its noisy gain to 9.8%.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
