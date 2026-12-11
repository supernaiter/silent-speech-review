# EEG2TEXT-CN: An Exploratory Study of Open-Vocabulary Chinese Text-EEG Alignment via Large Language Model and Contrastive Learning on ChineseEEG

Jacky Tai-Yu Lu, Jung Chiang, Chi-Sheng Chen, Anna Nai-Yun Tung, Hsiang Wei Hu, Yuan Chiao Cheng. arXiv preprint, 2025 (first public June 2025). arXiv: [2506.00854](https://arxiv.org/abs/2506.00854)

## Verdict

The paper's 6.38% BLEU-1 on one held-out reader was the first sentence-generation result on ChineseEEG, with no earlier value to beat [[1]](#ref-1); the only later one, 0.710 BLEU on the same book, follows per-subject calibration under a protocol where a Wang and Ji rerun scores 0.481 [[2]](#ref-2), so no like-for-like comparison exists. The changed component, a per-character encoder with an autoregressive decoder (M06), is standard: 7 of 8 earlier open-vocabulary EEG and MEG text generators use a pretrained decoder (Appendix), and the paper's encoder-only ablation, which repeats one character, scores higher BLEU-1 (0.0674 against 0.0638; Tables 1, 3, 4). Its evaluation (M12) is behind: the test reader saw the training sentences (Sec. 3.4) and no noise or chance control is reported, while 5 and 4 of 8 earlier generators meet these conditions (Appendix). The authors concede low BLEU and a strong lexical bias (Secs. 4, 6), but decoding "in a zero-shot setting" (Abstract) and predicting "full Chinese sentences from raw EEG data" (Sec. 6) are unsupported: no result in Tables 1-4 shows that the output depends on the EEG.

## Against the field, component by component

### M06 Processing and decoding: per-character encoder with an autoregressive decoder

**Usual approach:** 7 of 8 earlier open-vocabulary EEG or MEG text generators decode with a pretrained language or speech model (Appendix): BART in Wang and Ji [[3]](#ref-3) and EEG2TEXT [[4]](#ref-4), Whisper in MAD [[5]](#ref-5). The paper encodes one 350-ms segment per character, reduced to 8 principal components (Sec. 3.1), with the NICE-EEG backbone and decodes with a Transformer of unstated initialization (Sec. 3.2).

**State of the art:** CAGNNF (2026) [later] reaches 0.710 BLEU on Garnett Dream sentences after fine-tuning on 100 calibration sentences per held-out subject, BLEU order not stated [[2]](#ref-2); the Wang and Ji model scores 0.481 there, about 7.5 times the paper's BLEU-1, so protocol drives the gap as much as architecture<!--calc-->.

The paper's own ablation goes against this component: a linear head per segment raises BLEU-1 by 0.36 points (5% relative) and lowers BLEU-4 by 0.12 points, with no repeated runs<!--calc-->. That head repeats one character (Table 4), so the full model matches a constant guess at unigram level. Its outputs barely follow the input: two strings recur across the four ground truths of Table 2, and the authors note predictions "often defaulted to high-frequency tokens in the training corpus" (Sec. 4). Standard: the departure is real, the benefit unshown.

### M12 Evaluation: test sentences and input controls

**Usual approach:** 5 of 8 earlier open-vocabulary EEG or MEG text generators test on sentences absent from training and 4 of 8 report a noise, null or chance-output control (Appendix): Wang and Ji split "by unique sentences" [[3]](#ref-3); NeuSpeech feeds Gaussian noise [[6]](#ref-6); NeuGPT scores random test sentences [[7]](#ref-7).

**State of the art:** SemKey (2026) [later], on a sentence-disjoint ZuCo split without teacher forcing over several seeds, recovers 2.71% of reference content words from EEG against 0.04% from noise [[8]](#ref-8).

The paper trains on the first 100 sentence segments of 3 chapters from five readers and tests on "the same 3 chapters and 100 segments per chapter" read by sub-06 (Sec. 3.4). Yin et al. showed that such splits leak the test text, so the decoder "will predict next token regardless of encoded brain signals" [[9]](#ref-9); the split does not "avoid data leakage" (Sec. 3.4) of text. The best comparable prior, Jo et al., obtained 11.6% BLEU-1 from EEG against 11.8% from random input for the Wang and Ji model on a sentence-disjoint split without teacher forcing [[10]](#ref-10); 6.38%, below the paper's own constant-output ablation, cannot be separated from such a floor. The checkpoint is reported on the test set at epoch 49 (Table 1), and the data that chose it are not named (Sec. 3.4). Behind on the best comparable work: at least 4 earlier generators meet each missing condition, and Jo et al. meet both.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent reading, 350 ms per character | Reading or listening | – | standard |
| M02 Training-only supervision | Displayed character text | Stimulus text labels | – | standard |
| M03 Training and adaptation | Cross-entropy with teacher forcing; masking and contrastive loss named only | Supervised task training | – | not reported |
| M04 Use-time action | Silent reading | Reading or listening | – | standard |
| M05 Sensors | 128-channel EGI net, PCA to 8 components | Research EEG or MEG | – | standard |
| M06 Processing and decoding | Per-character NICE-EEG encoder, Transformer decoder | Pretrained language or speech decoder (7) | CAGNNF 0.710 BLEU, calibrated subjects, 2026 [[2]](#ref-2) | standard |
| M07 Lexicon and LM | No external language model | Pretrained decoder prior | – | standard |
| M08 Output | Chinese characters, sentence length given | Sub-word or word tokens | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Garnett Dream book sentences | Stimulus text | – | standard |
| M12 Evaluation | Test sentences shared with training; no control | Sentence-disjoint test (5) | SemKey recall 2.71% vs 0.04% noise, 2026 [[8]](#ref-8) | behind |
| M13 Device and cost | Offline, public data | Offline | – | standard |

## Where the claims outrun the evidence

- "Masked pretraining and contrastive learning" (Abstract) and "a contrastive objective" (Fig. 1) are absent from the method, which optimizes "cross-entropy loss over the target sequence" (Sec. 3.3).
- "The encoder-only model performs significantly worse" (Sec. 5) contradicts Table 3, and no test supports "significantly".
- The "positive correlation" of BLEU with quality is not computed (Sec. 4).
- Sec. 2.5 says "no large-scale public EEG dataset has focused on Chinese"; Sec. 3.1 uses ChineseEEG, over 13 hours from 10 participants.
- The priority claim (Sec. 2.7) holds for the language, as all 8 classified earlier generators decode English or Dutch (Appendix), not for the capability.

## What the field needs next

- M12: a chapter-disjoint ChineseEEG split with shuffled-EEG and noise inputs scored beside real EEG over seeds, as in [[10]](#ref-10) and [[8]](#ref-8).
- M06: most-frequent-character and language-model-only baselines on the same test set, so that an EEG-driven gain over Table 4's constant output is visible.
- M06 and M08: a pretrained Chinese decoder against the per-character Transformer, without the known sentence length assumed in Sec. 3.2.

## Questions for the authors

- What does a chapter-disjoint split give?
- Was the epoch-49 checkpoint chosen on validation or test data?
- At test, does the decoder feed back its own predictions?
- Where are the masked pretraining and contrastive loss applied?
- What do both models score on shuffled or noise EEG?

## Appendix: literature search

Window: prior = first public before 2024-12; [concurrent] 2024-12 to 2025-12 (target first public 2025-06, arXiv v1); [later] after 2025-12. Both topics use one population: scalp-EEG or MEG decoders that generate open-vocabulary multi-word text from language that is read or heard, versions merged. Excluded: other recording modalities, closed sentence or phrase sets (such as EEG speech recognition over a few dozen repeated sentences), isolated-unit classification, retrieval, acoustic output, datasets and reviews. Every record of both topic tables received a decision; the test-controls table (863 records, 688 unique studies keyword match): included 8, merged as versions 2, excluded 638, [concurrent] 79, [later] 135, target 1. Prior population: 12 unique studies; classified 8 (Wang and Ji 2021 [[3]](#ref-3), Wang et al. 2023 [[11]](#ref-11), Yin et al. 2023 [[9]](#ref-9), NeuSpeech 2024 [[6]](#ref-6), EEG2TEXT 2024 [[4]](#ref-4), Jo et al. 2024 [[10]](#ref-10), MAD 2024 [[5]](#ref-5), NeuGPT 2024 [[7]](#ref-7)); 4 cited by the target have no source text and are unclassified (DeWave, BELT, BELT-2, E2T-PTR). All 8 classified decode English or Dutch. The target's reference list was checked entry by entry; its other references are image decoders, datasets, acoustic or isolated-unit decoders, a review and methods. Same-group priors: none. Yin et al. and MAD are labelled at first public: their shuffled or noise inputs appear only in revisions after 2024-12 and are not counted. Read besides the target: [[3]](#ref-3), [[11]](#ref-11), [[9]](#ref-9), [[6]](#ref-6), [[10]](#ref-10), [[5]](#ref-5), [[7]](#ref-7), [[2]](#ref-2), [[8]](#ref-8).

- M06, pretrained-language-model-brain-text-decoder. Inclusion rule: the population above; design compared: a pretrained language or speech model as decoder or generator, against a decoder trained from scratch on brain data. Slot-filled: 7,345 unique studies; keyword match 688 unique studies (excluded 668, [concurrent] 96, [later] 147). Prior designs (of 8 classified): pretrained decoder 7, trained from scratch 1 (NeuSpeech). State of the art [[2]](#ref-2) (ChineseEEG, held-out subjects after calibration). Known-item recall 1.0 (8 of 8 classified priors in the table); the table's own seed set gives 0.89.
- M12, brain-text-generation-test-controls. Inclusion rule: the population above; design compared: test sentences absent from training, and a noise, shuffled, null or chance-output control. Slot-filled: 6,960 unique studies; keyword match 688 unique studies. Prior (of 8 classified): sentence-disjoint test 5, control at first public 4, both 2 (Jo et al., NeuGPT), neither stated 1 (EEG2TEXT). Behind: at least 4 earlier generators meet each condition; best comparable work [[10]](#ref-10). State of the art [[8]](#ref-8). Known-item recall 1.0; the table's own seed set gives 0.89.

## References

Numbered by first citation. BibTeX in the same order and keys: [eeg2text-cn-an-exploratory-study-of-open-vocabulary-chinese-text-eeg-alignment-via-large-language-mo.bib](eeg2text-cn-an-exploratory-study-of-open-vocabulary-chinese-text-eeg-alignment-via-large-language-mo.bib).

1. <a id="ref-1"></a>Lu, J. T., Chiang, J., Chen, C., Tung, A. N., Hu, H. W., Cheng, Y. C. “EEG2TEXT-CN: An Exploratory Study of Open-Vocabulary Chinese Text-EEG Alignment via Large Language Model and Contrastive Learning on ChineseEEG.” *arXiv preprint*, 2025. arXiv:[2506.00854](https://arxiv.org/abs/2506.00854). Target. [wiki: arxiv-2506.00854](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.00854/article.md)
2. <a id="ref-2"></a>Zhao, S., Min, Y., Dang, J., Zhou, C., Wang, L., Yan, N. “Reconstructing the brain's language network from non-invasive EEG enables interpretable speech decoding.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-10426644/v1](https://doi.org/10.21203/rs.3.rs-10426644/v1). Later; ChineseEEG sentence-level decoding after per-subject calibration. [later] [wiki: doi-10.21203-rs.3.rs-10426644-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-10426644-v1/article.md)
3. <a id="ref-3"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022, 36(5), 5350-5358. doi:[10.1609/aaai.v36i5.20472](https://doi.org/10.1609/aaai.v36i5.20472). arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). Prior; pretrained BART decoder, sentence-disjoint split. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification) [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
4. <a id="ref-4"></a>Liu, H., Hajialigol, D., Antony, B., Han, A., Wang, X. “EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer.” *2024 IEEE International Conference on Big Data (BigData)*, 2024, 1824-1833. doi:[10.1109/BigData62323.2024.10825980](https://doi.org/10.1109/BigData62323.2024.10825980). arXiv:[2405.02165](https://arxiv.org/abs/2405.02165). Prior; the target's model of masked pretraining. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg2text-open-vocabulary-eeg-to-text-decoding-with-eeg-pre-training-and-multi-view-transformer) [wiki: arxiv-2405.02165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.02165/article.md)
5. <a id="ref-5"></a>Yang, Y., Jo, H., Duan, Y., Zhang, Q., Zhou, J., Hu, X., et al. “MAD: Multi-Alignment MEG-to-Text Decoding.” *arXiv preprint*, 2024. arXiv:[2406.01512](https://arxiv.org/abs/2406.01512). Prior; pretrained Whisper decoder, story-level split. [wiki: arxiv-2406.01512](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.01512/article.md)
6. <a id="ref-6"></a>Yang, Y., Duan, Y., Zhang, Q., Jo, H., Zhou, J., Lee, W. H., et al. “NeuSpeech: Decode Neural signal as Speech.” *arXiv preprint*, 2024. arXiv:[2403.01748](https://arxiv.org/abs/2403.01748). Prior; Gaussian-noise input control. [wiki: arxiv-2403.01748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.01748/article.md)
7. <a id="ref-7"></a>Yang, Y., Duan, Y., Jo, H., Zhang, Q., Xu, R., Parker Jones, O., et al. “NeuGPT: Unified multi-modal Neural GPT.” *arXiv preprint*, 2024. arXiv:[2410.20916](https://arxiv.org/abs/2410.20916). Prior; no sentence overlap, random-selection baseline. [wiki: arxiv-2410.20916](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2410.20916/article.md)
8. <a id="ref-8"></a>Wang, Y., Wang, H., Guo, Y., Yang, H., Li, X. “Escaping the BLEU Trap: A Signal-Grounded Framework with Decoupled Semantic Guidance for EEG-to-Text Decoding.” *arXiv preprint*, 2026. arXiv:[2603.03312](https://arxiv.org/abs/2603.03312). Later; noise-input test without teacher forcing on a sentence-disjoint ZuCo split. [later] [wiki: arxiv-2603.03312](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.03312/article.md)
9. <a id="ref-9"></a>Yin, C., Yu, Q., Fang, Z., Peng, C., Li, P. “Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding.” *arXiv preprint*, 2023. arXiv:[2312.10987](https://arxiv.org/abs/2312.10987). Prior; text-stimulus leakage across subjects. [wiki: arxiv-2312.10987](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.10987/article.md)
10. <a id="ref-10"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2026, 16, 350. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Prior; noise-input and sentence-disjoint evaluation of EEG-to-text models. [wiki: doi-10.1038-s41598-025-29587-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-29587-x/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md) [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md)
11. <a id="ref-11"></a>Wang, B., Xu, X., Zhang, L., Xiao, B., Wu, X., Chen, J. “Semantic reconstruction of continuous language from MEG signals.” *arXiv preprint*, 2023. arXiv:[2309.07701](https://arxiv.org/abs/2309.07701). Prior; language-model-only null sequences as chance level. [wiki: arxiv-2309.07701](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.07701/article.md)
