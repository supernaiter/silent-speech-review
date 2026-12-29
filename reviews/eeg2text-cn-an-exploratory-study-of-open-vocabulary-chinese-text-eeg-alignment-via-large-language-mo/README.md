# EEG2TEXT-CN: An Exploratory Study of Open-Vocabulary Chinese Text-EEG Alignment via Large Language Model and Contrastive Learning on ChineseEEG

Jacky Tai-Yu Lu, Jung Chiang, Chi-Sheng Chen, Anna Nai-Yun Tung, Hsiang Wei Hu, Yuan Chiao Cheng. arXiv preprint, 2025 (first public June 2025). arXiv: [2506.00854](https://arxiv.org/abs/2506.00854)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Silent reading, 350 ms per character | Reading or listening |  | ● Standard (ChineseEEG paradigm.) |
| M02 Teacher signal | Displayed character text | Stimulus text labels |  | ● Standard (As ZuCo decoders.) |
| M03 Train / calibrate | Cross-entropy with teacher forcing; masking and contrastive loss named only | Supervised task training |  | ✕ Not reported (Masked and contrastive stages of Abstract and Fig. 1 not described; optimizer, learning rate and decoder initialization not given.) |
| M04 Use-time act | Silent reading | Reading or listening |  | ● Standard (Perception only.) |
| M05 Sensing | 128-channel EGI net, PCA to 8 components | Research EEG or MEG |  | ● Standard (89 vs 90 samples per segment.) |
| M06 Decoding | Per-character NICE-EEG encoder, Transformer decoder | Pretrained language or speech decoder | 8 of 8 | ● Standard (Encoder-only ablation higher at BLEU-1; decoder initialization unstated.) |
| M07 Runtime aids | No external language model | Pretrained decoder prior |  | ● Standard (Frozen sentence encoder as anchor.) |
| M08 Output | Chinese characters, sentence length given | Sub-word or word tokens |  | ● Standard (English or Dutch in all 8 priors.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Garnett Dream book sentences | Stimulus text |  | ● Standard (Same sentences for every reader.) |
| M12 Evaluation | Test sentences shared with training; no control | Sentence-disjoint test | 6 of 6 | ▼ Behind (5 of 8 priors add a control.) |
| M13 Hardware & limits | Offline, public data | Offline |  | ● Standard (–) |

</details>

## Verdict

The paper reports the first sentence-generation score on ChineseEEG, 6.38% BLEU-1 on one held-out reader, but not a working result: its encoder-only ablation, whose shown outputs repeat one character, scores 6.74%, and the test sentences were in training [[1]](#ref-1); the best later result, 0.710 BLEU of unstated order after per-reader calibration [[2]](#ref-2), shares no measure with it<!--calc-->. The changed component, a per-character encoder with an autoregressive decoder (M06), is standard: all 8 classified earlier generators use a pretrained decoder (Appendix), and removing it raises BLEU-1 (0.0674 against 0.0638; Tables 1, 3). Its evaluation (M12) is behind: the test sentences are the training sentences, read by another person (Sec. 3.4), and no noise or chance control is reported, while 6 and 5 of 8 earlier generators meet these conditions (Appendix). The authors concede low BLEU and a strong lexical bias (Secs. 4, 6), but a held-out reader does not make decoding of trained sentences "zero-shot" (Abstract), and no result in Tables 1-4 shows that the output depends on the EEG.

## Against the field, component by component

### M06 Processing and decoding: per-character encoder with an autoregressive decoder

**Usual approach:** All 8 classified earlier open-vocabulary EEG or MEG text generators decode with a pretrained language or speech model (Appendix): BART in Wang and Ji [[3]](#ref-3) and EEG2TEXT [[4]](#ref-4), a frozen Whisper decoder in NeuSpeech [[5]](#ref-5). The paper encodes one 350-ms segment per character, reduced to 8 principal components (Sec. 3.1), with the NICE-EEG backbone and decodes with a Transformer of unstated initialization (Sec. 3.2).

**State of the art:** CAGNNF (2026) [later] reports 0.710 BLEU (order not stated) on Garnett Dream sentences after masked pretraining on ChineseEEG and calibration on 100 sentences per held-out reader, testing on that reader's remaining sentences of the same book; its rerun of the Wang and Ji model scores 0.481 [[2]](#ref-2). Neither figure is comparable with the paper's BLEU-1.

The paper's own ablation goes against this component: a linear head per segment raises BLEU-1 by 0.36 points (about 6% relative) and lowers BLEU-4 by 0.12 points, with no repeated runs<!--calc-->. All seven outputs shown for that head repeat one character (Table 4), so the full model does no better at unigram level. Its own outputs barely follow the input: at epoch 49 one string is output for three of the four ground truths of Table 2, and the authors note predictions "often defaulted to high-frequency tokens in the training corpus" (Sec. 4). Standard: a departure from pretrained decoders is not established (its 250,002-token vocabulary, Sec. 3.3, suggests a pretrained multilingual tokenizer), and no benefit is shown<!--calc-->.

### M12 Evaluation: test sentences and input controls

**Usual approach:** 6 of 8 earlier open-vocabulary EEG or MEG text generators test on text absent from training and 5 of 8 report a noise, null or chance-output control (Appendix): Wang and Ji split "by unique sentences" [[3]](#ref-3); MAD splits by story and scores Gaussian-noise input [[6]](#ref-6); NeuGPT scores random test sentences [[7]](#ref-7).

**State of the art:** SemKey (2026) [later], on a sentence-disjoint ZuCo split without teacher forcing over several seeds, recovers 2.71% of reference content words from EEG against 0.04% from noise [[8]](#ref-8).

The paper trains on the first 100 sentence segments of 3 chapters from five readers and tests on "the same 3 chapters and 100 segments per chapter" read by sub-06 (Sec. 3.4). Yin et al. showed that such splits leak the test text, so the decoder "will predict next token regardless of encoded brain signals" [[9]](#ref-9); the split "avoids data leakage" (Sec. 3.4) of readers, not of text. The best comparable prior, Jo et al., obtained 11.6% BLEU-1 from EEG against 11.8% from random input for the Wang and Ji model on a sentence-disjoint split without teacher forcing [[10]](#ref-10); 6.38%, below the paper's own encoder-only ablation, cannot be separated from such a floor. The data that chose the epoch-49 checkpoint are not named (Sec. 3.4, Table 1). Behind on the best comparable work: at least 5 earlier generators meet each missing condition, and Jo et al. and MAD meet both.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent reading, 350 ms per character | Reading or listening | – | standard |
| M02 Training-only supervision | Displayed character text | Stimulus text labels | – | standard |
| M03 Training and adaptation | Cross-entropy with teacher forcing; masking and contrastive loss named only | Supervised task training | – | not reported |
| M04 Use-time action | Silent reading | Reading or listening | – | standard |
| M05 Sensors | 128-channel EGI net, PCA to 8 components | Research EEG or MEG | – | standard |
| M06 Processing and decoding | Per-character NICE-EEG encoder, Transformer decoder | Pretrained language or speech decoder (8) | – | standard |
| M07 Lexicon and LM | No external language model | Pretrained decoder prior | – | standard |
| M08 Output | Chinese characters, sentence length given | Sub-word or word tokens | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Garnett Dream book sentences | Stimulus text | – | standard |
| M12 Evaluation | Test sentences shared with training; no control | Sentence-disjoint test (6) | – | behind |
| M13 Device and cost | Offline, public data | Offline | – | standard |

## Where the claims outrun the evidence

- "Masked pretraining and contrastive learning" (Abstract) and "a contrastive objective" (Fig. 1) are absent from the method, which optimizes "cross-entropy loss over the target sequence" (Sec. 3.3); hence M03 is not reported.
- "The encoder-only model performs significantly worse" (Sec. 5), yet it is higher at BLEU-1 and at most 0.13 points lower at BLEU-2 to 4 (Table 3), with no test<!--calc-->.
- The "positive correlation" of BLEU with quality is not computed (Sec. 4).
- The priority claim (Sec. 2.7) holds only as the first attempt for the language, as all 8 classified earlier generators decode English or Dutch (Appendix).

## What the field needs next

- M12: a chapter-disjoint ChineseEEG split with shuffled-EEG and noise inputs scored beside real EEG over seeds, as in [[10]](#ref-10) and [[8]](#ref-8).
- M06: most-frequent-character and language-model-only baselines on the same test set, so that an EEG-driven gain over Table 4's repeated-character output is visible.

## Questions for the authors

- Was the epoch-49 checkpoint chosen on validation or test data?
- At test, does the decoder feed back its own predictions?
- Where are the masked pretraining and contrastive loss applied?
- What do both models score on shuffled or noise EEG?

## Appendix: literature search

Window: prior = first public before 2024-12; [concurrent] 2024-12 to 2025-12 (target first public 2025-06, arXiv v1); [later] after 2025-12. Both topics use one population: scalp-EEG or MEG decoders that generate open-vocabulary multi-word text from language that is read or heard, versions merged. Excluded: other recording modalities, closed sentence or phrase sets (such as EEG speech recognition over a few dozen repeated sentences), isolated-unit classification, retrieval, acoustic output, datasets and reviews. Every record of both topic tables received a decision; the test-controls table (863 records, 688 unique studies keyword match): included 8, merged as versions 2, excluded 638, [concurrent] 79, [later] 135, target 1. Prior population: 12 unique studies; classified 8 (Wang and Ji 2021 [[3]](#ref-3), Wang et al. 2023 [[11]](#ref-11), Yin et al. 2023 [[9]](#ref-9), NeuSpeech 2024 [[5]](#ref-5), EEG2TEXT 2024 [[4]](#ref-4), Jo et al. 2024 [[10]](#ref-10), MAD 2024 [[6]](#ref-6), NeuGPT 2024 [[7]](#ref-7)); 4 cited by the target have no source text and are unclassified (DeWave, BELT, BELT-2, E2T-PTR). All 8 classified decode English or Dutch. The target's reference list was checked entry by entry; its other references are image decoders, datasets, acoustic or isolated-unit decoders, a review and methods. Same-group priors: none. Yin et al. is labelled at first public: its shuffled input appears only in a revision after 2024-12 and is not counted. Wang et al. 2023 test on a held-out session of an audiobook, so its test text is absent from training. Read besides the target: [[3]](#ref-3), [[11]](#ref-11), [[9]](#ref-9), [[5]](#ref-5), [[10]](#ref-10), [[6]](#ref-6), [[7]](#ref-7), [[2]](#ref-2), [[8]](#ref-8).

- M06, pretrained-language-model-brain-text-decoder. Inclusion rule: the population above; design compared: a pretrained language or speech model as decoder or generator, against a decoder trained from scratch on brain data. Slot-filled: 7,345 unique studies; keyword match 688 unique studies (excluded 668, [concurrent] 96, [later] 147). Prior designs (of 8 classified): pretrained decoder 8 (NeuSpeech's Whisper decoder is frozen). State of the art [[2]](#ref-2) (ChineseEEG, held-out subjects after calibration). Known-item recall 1.0 (8 of 8 classified priors in the table); the table's own seed set gives 0.89.
- M12, brain-text-generation-test-controls. Inclusion rule: the population above; design compared: test sentences absent from training, and a noise, shuffled, null or chance-output control. Slot-filled: 6,960 unique studies; keyword match 688 unique studies. Prior (of 8 classified): test text absent from training 6, control at first public 5, both 4 (Wang et al. 2023, Jo et al., MAD, NeuGPT), neither stated 1 (EEG2TEXT). Behind: at least 5 earlier generators meet each condition; best comparable work [[10]](#ref-10). State of the art [[8]](#ref-8). Known-item recall 1.0; the table's own seed set gives 0.89.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Lu, J. T., Chiang, J., Chen, C., Tung, A. N., Hu, H. W., Cheng, Y. C. “EEG2TEXT-CN: An Exploratory Study of Open-Vocabulary Chinese Text-EEG Alignment via Large Language Model and Contrastive Learning on ChineseEEG.” *arXiv preprint*, 2025. arXiv:[2506.00854](https://arxiv.org/abs/2506.00854). Target. [wiki: arxiv-2506.00854](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.00854/article.md)
2. <a id="ref-2"></a>Zhao, S., Min, Y., Dang, J., Zhou, C., Wang, L., Yan, N. “Reconstructing the brain's language network from non-invasive EEG enables interpretable speech decoding.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-10426644/v1](https://doi.org/10.21203/rs.3.rs-10426644/v1). Later; ChineseEEG sentence-level decoding after per-subject calibration. [later] [wiki: doi-10.21203-rs.3.rs-10426644-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-10426644-v1/article.md)
3. <a id="ref-3"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022, 36(5), 5350-5358. doi:[10.1609/aaai.v36i5.20472](https://doi.org/10.1609/aaai.v36i5.20472). arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). Prior; pretrained BART decoder, sentence-disjoint split. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification) [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
4. <a id="ref-4"></a>Liu, H., Hajialigol, D., Antony, B., Han, A., Wang, X. “EEG2Text: Open Vocabulary EEG-to-Text Translation with Multi-View Transformer.” *2024 IEEE International Conference on Big Data (BigData)*, 2024, 1824-1833. doi:[10.1109/BigData62323.2024.10825980](https://doi.org/10.1109/BigData62323.2024.10825980). arXiv:[2405.02165](https://arxiv.org/abs/2405.02165). Prior; the target's model of masked pretraining. arXiv title: "EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer". [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg2text-open-vocabulary-eeg-to-text-decoding-with-eeg-pre-training-and-multi-view-transformer) [wiki: arxiv-2405.02165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.02165/article.md)
5. <a id="ref-5"></a>Yang, Y., Duan, Y., Zhang, Q., Jo, H., Zhou, J., Lee, W. H., et al. “NeuSpeech: Decode Neural signal as Speech.” *arXiv preprint*, 2024. arXiv:[2403.01748](https://arxiv.org/abs/2403.01748). Prior; Gaussian-noise input control. [wiki: arxiv-2403.01748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.01748/article.md)
6. <a id="ref-6"></a>Yang, Y., Jo, H., Duan, Y., Zhang, Q., Zhou, J., Hu, X., et al. “MAD: Multi-Alignment MEG-to-Text Decoding.” *arXiv preprint*, 2024. arXiv:[2406.01512](https://arxiv.org/abs/2406.01512). Prior; pretrained Whisper decoder, story-level split. [wiki: arxiv-2406.01512](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.01512/article.md)
7. <a id="ref-7"></a>Yang, Y., Duan, Y., Jo, H., Zhang, Q., Xu, R., Parker Jones, O., et al. “NeuGPT: Unified multi-modal Neural GPT.” *arXiv preprint*, 2024. arXiv:[2410.20916](https://arxiv.org/abs/2410.20916). Prior; no sentence overlap, random-selection baseline. [wiki: arxiv-2410.20916](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2410.20916/article.md)
8. <a id="ref-8"></a>Wang, Y., Wang, H., Guo, Y., Yang, H., Li, X. “Escaping the BLEU Trap: A Signal-Grounded Framework with Decoupled Semantic Guidance for EEG-to-Text Decoding.” *arXiv preprint*, 2026. arXiv:[2603.03312](https://arxiv.org/abs/2603.03312). Later; noise-input test without teacher forcing on a sentence-disjoint ZuCo split. [later] [wiki: arxiv-2603.03312](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.03312/article.md)
9. <a id="ref-9"></a>Yin, C., Yu, Q., Fang, Z., Peng, C., Li, P. “Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding.” *arXiv preprint*, 2023. arXiv:[2312.10987](https://arxiv.org/abs/2312.10987). Prior; text-stimulus leakage across subjects. [wiki: arxiv-2312.10987](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.10987/article.md)
10. <a id="ref-10"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2026, 16, 350. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Prior; first public as arXiv "Are EEG-to-Text Models Working?" (2024-05); noise-input and sentence-disjoint evaluation of EEG-to-text models. [wiki: doi-10.1038-s41598-025-29587-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-29587-x/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md) [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md)
11. <a id="ref-11"></a>Wang, B., Xu, X., Zhang, L., Xiao, B., Wu, X., Chen, J. “Semantic reconstruction of continuous language from MEG signals.” *arXiv preprint*, 2023. arXiv:[2309.07701](https://arxiv.org/abs/2309.07701). Prior; language-model-only null sequences as chance level. [wiki: arxiv-2309.07701](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.07701/article.md)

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
- [`components/M06/pretrained-language-model-brain-text-decoder.csv`](../../components/M06/pretrained-language-model-brain-text-decoder.csv): M06 topic "pretrained-language-model-brain-text-decoder", every candidate paper with its decision (7345 slot-filled, 688 pattern match, usual design in 16, 8 read in full)
- [`components/M12/brain-text-generation-test-controls.csv`](../../components/M12/brain-text-generation-test-controls.csv): M12 topic "brain-text-generation-test-controls", every candidate paper with its decision (6960 slot-filled, 688 pattern match, usual design in 23, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
