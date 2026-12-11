# A Robust and Integrated Speech Recognition Tool for Dysarthria Patients Using Lip Movement Recognition

May Altulyan. Engineering, Technology & Applied Science Research 16(3), 35660-35669, 2026. [doi:10.48084/etasr.17799](https://doi.org/10.48084/etasr.17799)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read GRID command sentences (34 speakers) | Read or broadcast sentences |  | ● Standard |
| M02 Teacher signal | GRID alignment transcripts | Human transcripts |  | ● Standard |
| M03 Train / calibrate | Supervised training on GRID; T5 fine-tuned on text | Supervised training on the benchmark's training set |  | ● Standard |
| M04 Use-time act | Voiced video of GRID speakers; no dysarthric speaker tested (§II says patients were) | Voiced speech video |  | ✕ Not reported (The dysarthric test claimed in Sec. II has no reported result.) |
| M05 Sensing | Fixed-window grayscale mouth crop | Mouth-region crop video |  | ● Standard |
| M06 Decoding | Conv3D blocks, two BiLSTM layers, CTC | LipNet's design [@assael2016lipnet] |  | ● Standard (Conv3D count stated as both four and three.) |
| M07 Runtime aids | T5 correction after recognition; tested only on 100 custom sentences | Correction stage evaluated on the recognizer's own output | 10 of 10 | ▼ Behind (Never applied to the lip reader's output in any reported result.) |
| M08 Output | Characters, then corrected text | Text |  | ● Standard |
| M09 Confirmation | None (offline) | None |  | – Not applicable |
| M10 Correction | None (offline) | None |  | – Not applicable |
| M11 Eval reference | GRID transcripts | Corpus transcripts |  | ● Standard |
| M12 Evaluation | Confusion-matrix accuracy; 45 videos; no split, WER or CER | Test partition or speaker condition stated | 33 of 37 | ▼ Behind (Table III sets confusion-matrix accuracy beside word accuracies.) |
| M13 Hardware & limits | Laptop and Colab; no device | Offline evaluation |  | ● Standard |

</details>

## Verdict

The lip-reading result has no shared measure with earlier GRID work: the paper reports 98.29% accuracy from a confusion matrix, with no word error rate and no test split [[1]](#ref-1), while the best earlier visual-only GRID results on LipNet's speaker splits, 0.79 on seen speakers [[2]](#ref-2) (WER by its text, header CER) and 5.059% WER on unseen speakers [[3]](#ref-3), still stand today. The changed component, T5 correction after recognition (M07), is behind: all 10 earlier lip- or face-video recognizers with a separate correction stage measure it on their own recognition output (Appendix), from LipType in 2021 [[4]](#ref-4) to 2025, whereas this paper never runs T5 on its lip reader's output. The claim to be "the first of its kind to integrate speech recognition with grammar correction to be effectively used by dysarthria patients in a professional environment" (§VI) does not hold: La Quatra and colleagues paired recognizers with LLM error correction for dysarthric speech in 2025 [[5]](#ref-5), and the 96.4% the paper credits to its reference 26, a lip reader for impaired patients, is accuracy after that paper's vocabulary matching [[6]](#ref-6). Evaluation (M12) is behind: 33 of 37 earlier GRID decoders state their test split (Appendix); this one does not. The recognizer (M06) is LipNet's design [[7]](#ref-7), and no dysarthric speaker is tested.

## Against the field, component by component

### M07 Correction after recognition: T5 never run on the recognizer's output

**Usual approach:** 10 of 10 earlier lip- or face-video recognizers with a separate stage that rewrites or corrects the recognized text report the error rate on one test set with and without that stage, or with alternative stages (Appendix). LipType post-processes GRID-trained lip readers with a spell checker, language model and edit distance [[4]](#ref-4); VALLR's fine-tuned LLM turns the lip reader's phoneme output into words [[8]](#ref-8); Innocente's group matches words to a 25-word vocabulary [[6]](#ref-6). This paper tests T5 on text alone: 100 custom sentences scored as change / no-change (§V, Table IV).

**State of the art:** LipType's post-processing lowers seen-data WER from 40.9% to 20.5% in its lighting sessions (2021) [[4]](#ref-4); VALLR reaches 18.7% WER on LRS3 with fine-tuned Llama 3.2-3B against 33.9% with untuned GPT-2 in its Table 5 (23.9% in its text) (2025) [[8]](#ref-8). On silent EMG, an LLM over ten recognizers reaches 7.3% validation WER against 20.6% for the best single model (12.2% on test) [[9]](#ref-9).

Its T5 figures are a BLEU of 0.57 on "a selected validation set" and 78% average accuracy on the two-class task (§V). More training, which the author blames for the 78% (Abstract), would not supply the missing measurement: whether correction raises or lowers the lip reader's accuracy. Table IV gives 74% recall for sentences needing no change, so about a quarter of correct sentences are altered<!--calc-->, on input the paper counts as 98% accurate. Verdict: behind against the best comparable work, LipType [[4]](#ref-4), GRID-trained and measured on its own output.

### M12 Evaluation: no test split, and a confusion matrix in place of an error rate

**Usual approach:** 33 of 37 earlier GRID text decoders state how the test set was formed (Appendix); LipNet defines both speaker splits [[7]](#ref-7). This paper states only that "the train and test data include 45 videos" (§III-A1).

**State of the art:** on LipNet's splits, 0.79 on seen speakers, WER by its Sec. 4.1.1 under a column header reading CER (2025) [[2]](#ref-2), and from Jeon et al. 1.011% WER on seen and 5.059% on unseen speakers (2021) [[3]](#ref-3).

The 98.29% is reported with 6152 TP, 81 FN, 26 FP and 64 TN (§V, Fig. 7), which give 98.31%, and no positive class is defined<!--calc-->. These counts sum to 6,323 test samples, more than the at most 270 words in 45 six-word sentences<!--calc-->. Table III sets 98.2% beside word accuracies such as LipNet's 95.2% [[7]](#ref-7) and LCANet's 97.2% [[10]](#ref-10) to conclude that the model "outperformed other models built on 3DCNN and Bi-GRU" (§V); its own reference 43 sits above it at 98.8%. Verdict: behind against the best comparable work, Jeon et al. [[3]](#ref-3), which states the split this paper omits.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read GRID command sentences (34 speakers) | Read or broadcast sentences | – | standard |
| M02 Training-only supervision | GRID alignment transcripts | Human transcripts | – | standard |
| M03 Training and adaptation | Supervised training on GRID; T5 fine-tuned on text | Supervised training on the benchmark's training set | – | standard |
| M04 Use-time action | Voiced video of GRID speakers; no dysarthric speaker tested (§II says patients were) | Voiced speech video | – | not reported |
| M05 Sensors | Fixed-window grayscale mouth crop | Mouth-region crop video | – | standard |
| M06 Processing and decoding | Conv3D blocks, two BiLSTM layers, CTC | LipNet's design [[7]](#ref-7) | – | standard |
| M07 Lexicon and LM | T5 correction after recognition; tested only on 100 custom sentences | Correction measured on own output: 10 of 10 earlier lip-video recognizers (10) | LipType, own lighting-session data, seen: 40.9% to 20.5% WER (2021) [[4]](#ref-4); VALLR, LRS3: 33.9% to 18.7% WER (2025) [[8]](#ref-8) | behind |
| M08 Output | Characters, then corrected text | Text | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | GRID transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | Confusion-matrix accuracy; 45 videos; no split, WER or CER | Test split stated: 33 of 37 earlier GRID decoders (33) | LipNet splits: seen 0.79 (WER by text, header CER) [[2]](#ref-2), 1.011% WER [[3]](#ref-3); unseen 5.059% WER [[3]](#ref-3) | behind |
| M13 Device and cost | Laptop and Colab; no device | Offline evaluation | – | standard |

## Where the claims outrun the evidence

- **Dysarthria.** §II says the model is "tested on videos of specific dysarthria patients"; §VI says only that it "can be pretrained and tested" on them, and §III to §V test no dysarthric speaker. "There is no public dataset available for the lip movement of patients with dysarthria" (§III-B), yet Liu et al. tested audio-visual recognition on video of 8 dysarthric UASpeech speakers in 2019 [[11]](#ref-11).
- **Unsupported premise.** "Lip movements are affected by the disease condition only in a few patients" (§VI) has no citation.
- **Architecture.** §IV gives both "four conv3D units" and "three Conv3D units".

## What the field needs next

- M04: lip video of dysarthric speakers, such as UASpeech's [[11]](#ref-11), as the test set, with WER by severity.
- M07: the lip reader's WER before and after T5 on one GRID test split, with the rate at which correct sentences are changed.
- M12: WER and CER on LipNet's two splits.

## Questions for the authors

- Which videos and speakers form the train and test sets, and how do 45 videos yield 6,323 test samples<!--calc-->?
- Which dysarthric patients were tested (§II), with what result?

## Appendix: literature search

- **M07 lip-reading-post-recognition-text-correction.** Inclusion rule: text recognizers taking lip or face video (visual-only, audio-visual or cued speech), first public before 2025-12, with a separate stage after recognition that rewrites, corrects or reconstructs the recognized text or phoneme sequence (vocabulary matching, a learned repair or spelling model, or a pretrained sequence-to-sequence or large language model), each labelled by whether its results give the error rate on one test set with and without the stage or with alternative stages; language models inside beam search, N-best reranking without rewriting, language models decoding directly from visual features, visual text used only as a prompt, acoustic-only recognizers and related-work or future-work mentions are excluded; versions merged by title. Candidates: keyword matches in the collection's records, 126 unique studies (slot-filled 119), plus a main-text scan of every lip- and face-video paper for correction or rewriting terms near a language-model term. Population: 10 prior recognizers (5 audio-visual, 3 of which correct an audio recognizer's hypotheses; 1 cued speech); error rate reported with and without the stage 10 of 10; 14 [concurrent] or [later] studies listed, not counted. Tier: confirmed (design labels per study). Read: [[4]](#ref-4), [[8]](#ref-8), [[6]](#ref-6); cross-signal priors [[9]](#ref-9), [[5]](#ref-5) (dysarthric speech, audio input). Known-item recall: 1.0 (2 of 2: the target's references 24 and 26).
- **M12 grid-sentence-lipreading-protocol.** Inclusion rule: GRID text-output decoders taking lip or face video, first public 2016-01 to 2025-11, with source text, labelled by the passage describing the evaluation data; synthesis-only systems, studies that only mention GRID, the Lombard GRID corpus and pre-2016 HMM systems are excluded; the topic's 33 earlier labels are kept and four decoders first public 2024-08 to 2025-11 are added; concurrent work is listed but not counted. Keyword matches: 93 unique studies. Population: 37 prior decoders with source text; test partition or speaker condition stated 33 of 37, not stated 4; 2 further GRID decoders cited by the target (its references 40 and 43) have no source text in the collection. Tier: confirmed (design labels per study). Read: [[7]](#ref-7), [[3]](#ref-3), [[2]](#ref-2), [[10]](#ref-10). Known-item recall: 1.0 (3 of 3: the target's references 39, 41 and 42).
- **M04 dysarthric speakers.** No topic tally; deciding prior read: [[11]](#ref-11).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Altulyan, M. “A Robust and Integrated Speech Recognition Tool for Dysarthria Patients Using Lip Movement Recognition.” *Engineering, Technology & Applied Science Research*, 2026, 16(3), 35660-35669. doi:[10.48084/etasr.17799](https://doi.org/10.48084/etasr.17799). Target. Vol. 16, No. 3; online 2026-06-06. [wiki: etasr-17799-dyslip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/etasr-17799-dyslip/article.md)
2. <a id="ref-2"></a>Li, Y., Xue, F., Li, S., Zhang, J., Yang, S., Guo, D., et al. “Learning Speaker-Invariant Visual Features for Lipreading.” *arXiv preprint*, 2025. arXiv:[2506.07572](https://arxiv.org/abs/2506.07572). Prior; GRID seen 0.79, unseen 6.23 on LipNet's division (columns labelled CER, text names WER). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-speaker-invariant-visual-features-for-lipreading) [wiki: arxiv-2506.07572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.07572/article.md)
3. <a id="ref-3"></a>Jeon, S., Elsharkawy, A., Kim, M. S. “Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition.” *Sensors*, 2022, 22(1), 72. doi:[10.3390/s22010072](https://doi.org/10.3390/s22010072). Prior; online 2021-12-23. GRID WER 5.059% unseen and 1.011% overlapped on LipNet's splits. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-architecture-based-on-multiple-convolutional-neural-networks) [wiki: pmc-8747278-multicnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-multicnn/article.md) [wiki: pmc-8747278-mcnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-mcnnlip/article.md) [wiki: doi-10.3390-s22010072](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22010072/article.md)
4. <a id="ref-4"></a>Pandey, L., Arif, A. S. “LipType: A Silent Speech Recognizer Augmented with an Independent Repair Model.” *Proceedings of the 2021 CHI Conference on Human Factors in Computing Systems*, 2021, 1-19. doi:[10.1145/3411764.3445565](https://doi.org/10.1145/3411764.3445565). Prior; GRID-trained lip readers with a post-processing repair module (denoising autoencoder, spell checker, language model, edit distance); not cited by the target. [wiki: doi-10.1145-3411764.3445565](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3411764.3445565/article.md)
5. <a id="ref-5"></a>La Quatra, M., Koudounas, A., Salerno, V. M., Siniscalchi, S. M. “Exploring Generative Error Correction for Dysarthric Speech Recognition.” *arXiv preprint*, 2025. arXiv:[2505.20163](https://arxiv.org/abs/2505.20163). Prior; speech recognizers with LLM-based generative error correction on dysarthric speech (Speech Accessibility Project Challenge, Interspeech 2025).
6. <a id="ref-6"></a>Innocente, C., Boemio, M., Lorenzetti, G., Pulito, I., Romagnoli, D., Saponaro, V., et al. “Deep Learning-Based Lip-Reading for Vocal Impaired Patient Rehabilitation.” *Computer Modeling in Engineering & Sciences*, 2025, 143(2), 1355-1379. doi:[10.32604/cmes.2025.063186](https://doi.org/10.32604/cmes.2025.063186). Prior; the target's reference 26. Word accuracy 92.92% before and 96.4% after a vocabulary correction. [wiki: cmes-63186-rehab](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cmes-63186-rehab/article.md) [wiki: cmes-2025-063186](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cmes-2025-063186/article.md) [wiki: doi-10.32604-cmes.2025.063186](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.32604-cmes.2025.063186/article.md)
7. <a id="ref-7"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior; the target's reference 39. 3D-CNN, bidirectional GRU and CTC on GRID with both splits defined. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
8. <a id="ref-8"></a>Thomas, M., Fish, E., Bowden, R. “VALLR: Visual ASR Language Model for Lip Reading.” *arXiv preprint*, 2025. arXiv:[2503.21408](https://arxiv.org/abs/2503.21408). Prior; the target's reference 24. Visual phoneme recognizer followed by a fine-tuned LLM; ICCV 2025 version. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vallr-visual-asr-language-model-for-lip-reading) [wiki: arxiv-2503.21408](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.21408/article.md) [wiki: iccv25-thomas_vallr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iccv25-thomas_vallr/article.md)
9. <a id="ref-9"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). Prior; silent EMG; an LLM merges an ensemble of recognizer outputs. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
10. <a id="ref-10"></a>Xu, K., Li, D., Cassimatis, N., Wang, X. “LCANet: End-to-End Lipreading with Cascaded Attention-CTC.” *2018 13th IEEE International Conference on Automatic Face & Gesture Recognition (FG 2018)*, 2018, 548-555. doi:[10.1109/FG.2018.00088](https://doi.org/10.1109/FG.2018.00088). arXiv:[1803.04988](https://arxiv.org/abs/1803.04988). Prior; the target's reference 42. GRID 1.3% CER and 3.0% WER. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lcanet-end-to-end-lipreading-with-cascaded-attention-ctc) [wiki: arxiv-1803.04988](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1803.04988/article.md)
11. <a id="ref-11"></a>Liu, S., Hu, S., Wang, Y., Yu, J., Su, R., Liu, X., et al. “Exploiting Visual Features Using Bayesian Gated Neural Networks for Disordered Speech Recognition.” *Interspeech 2019*, 2019, 4120-4124. doi:[10.21437/Interspeech.2019-1536](https://doi.org/10.21437/Interspeech.2019-1536). Prior; audio-visual recognition on video of 8 dysarthric UASpeech speakers. [wiki: isca-liu19j_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu19j_interspeech/article.md)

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
- [`components/M07/lip-reading-post-recognition-text-correction.csv`](../../components/M07/lip-reading-post-recognition-text-correction.csv): M07 topic "lip-reading-post-recognition-text-correction", every candidate paper with its decision (119 slot-filled, 126 pattern match, usual design in 10, 5 read in full)
- [`components/M12/grid-sentence-lipreading-protocol.csv`](../../components/M12/grid-sentence-lipreading-protocol.csv): M12 topic "grid-sentence-lipreading-protocol", every candidate paper with its decision (6960 slot-filled, 93 pattern match, usual design in 54, 5 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Audio-Visual Fusion Model for Noise-Robust Speech Recognition](../attention-guided-audio-visual-fusion-model-for-noise-robust-speech-recognition/) (2026). Cannot be placed on any benchmark: the test corpus is unnamed. Read as LRS2, its 6.2% clean WER trails 4.2% (2021) and 1.4% (2024). Its two-way cross-attention fusion has earlier uses.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
