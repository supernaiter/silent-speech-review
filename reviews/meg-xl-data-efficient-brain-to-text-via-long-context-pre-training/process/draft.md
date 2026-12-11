# MEG-XL: Data-Efficient Brain-to-Text via Long-Context Pre-Training

Jayalath D, Parker Jones O. ICML 2026 (arXiv preprint, first public 2026). [arXiv:2602.02494](https://arxiv.org/abs/2602.02494) · [doi:10.48550/arXiv.2602.02494](https://doi.org/10.48550/arXiv.2602.02494)

## Verdict

At first public, MEG-XL [[1]](#ref-1) set the best low-data result on its listening-MEG word-retrieval benchmark: with 13% of the training data it reaches 57.3% top-10 balanced accuracy over the 50 most frequent LibriBrain words against 40.3% for the best re-trained earlier model, LaBraM [[2]](#ref-2) (47.0% and 54.9% against 33.2% and 26.3% on MEG-MASC and Armeni, Table 1); today a [concurrent] benchmark from the same lab keeps it ahead of supervised training on 32 shallow subjects (0.478 vs 0.328) but behind on the deep subject (0.585 vs 0.739) [[3]](#ref-3). The changed component, pre-training (M03), is ahead by result; 33 of 35 earlier perception decoders train the brain encoder on the task alone (Appendix), and the rest follows d'Ascoli et al. [[4]](#ref-4). The evaluation (M12) is behind: the decoder reads overlapping 3-second windows jointly, a design that scores 22.0% with no brain signal against 22.3% on real MEG in a [later] test by the same authors [[5]](#ref-5), yet no no-brain control is run, although 6 of 35 earlier decoders ran one [[6]](#ref-6). The gain over foundation models fed the same input format holds; the absolute "47–57% against a 20% random baseline" (Sec. 3.1) and the "1hr vs 50hrs" match with supervised training (Abstract) are not shown to come from the brain.

## Against the field, component by component

### M03 Training: long-context self-supervised pre-training

**Usual approach:** 33 of 35 earlier perception word or text decoders from EEG or MEG train the brain encoder only on the supervised task; EEG2TEXT [[7]](#ref-7) and DeWave [[8]](#ref-8) pre-train on the task EEG itself, and none on recordings from other datasets or people (Appendix). Self-supervised brain models such as Brain's Bitter Lesson [[9]](#ref-9) and BrainOmni [[10]](#ref-10) existed outside word decoding, with contexts the paper puts 5–300× shorter than its 150 seconds (Sec. 1).

**State of the art:** MEG-XL itself at low data (2026); on LibriBrain100 it leads supervised training on shallow subjects and trails on the deep one, chance 0.2 (2026, Fig. 14) [[3]](#ref-3), as the authors concede for deep data (Sec. 4).

At 13% of the data the margins over the best baseline are 13.8, 28.6 and 17.0 points on MEG-MASC, Armeni and LibriBrain<!--calc-->, against standard errors of 2.4 or less over three seeds (Table 1). At full data it trails BrainOmni on Armeni by 1.1 points and ties it on LibriBrain at 63.0%. The randomly initialised MEG-XL stays below the pre-trained one (Fig. 3), and the 100-Hz rerun keeps 41.9%, 51.7% and 52.2% at 13%, still 8.7 to 25.4 points above every baseline (Table 5)<!--calc-->. Verdict: ahead by result on matched task, split and metric. Context length is not isolated: baselines differ in corpus and size (1.0M to 15M parameters against 20M), and BIOT and LaBraM see 24 and 15 seconds (Appendix A.3).

### M12 Evaluation: no no-brain control on overlapping windows

**Usual approach:** 29 of 35 earlier perception decoders report accuracy against chance only; 6 run a no-brain input control [[11]](#ref-11), [[12]](#ref-12), [[13]](#ref-13), among them the authors' own LibriBrain decoder, which feeds noise of matched mean and standard deviation to the trained model (Table 3) [[6]](#ref-6) (Appendix).

**State of the art:** the [later] timing-shortcut study (2026): for the d'Ascoli joint-window decoder, real MEG reaches 22.3% balanced top-1 accuracy over 50 words, a synthetic signal with the same window overlap 22.0%, and 5.8% once the overlap is removed; 3-second windows overlap for 99.9996% of adjacent word pairs [[5]](#ref-5).

MEG-XL fine-tunes on this input, 50 three-second windows from 0.5 seconds before each word onset attended jointly (Sec. 3). The "47–57% against a 20% random baseline" (Sec. 3.1) shows word information in the MEG only once an overlap-preserving no-brain input is scored, and the comparison with the supervised decoder (Fig. 3) pits two models that can both read the timing cue. Verdict: behind the best comparable work, the authors' own 2025 decoder with a no-brain control.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Rest, motor and listening MEG | Listening or reading | – | standard |
| M02 Training-only supervision | Masked BioCodec-code prediction; T5 word targets | LaBraM and d'Ascoli lines | – | standard |
| M03 Training and adaptation | Self-supervised, 150-s context, about 300 h | Task objective only (of 35) (33) | 0.478 vs 0.328 supervised, shallow subjects, 2026 [[3]](#ref-3) | ahead |
| M04 Use-time action | Perceived speech | Perception | – | standard |
| M05 Sensors | MEG, 50 Hz | MEG or EEG | – | standard |
| M06 Processing and decoding | Joint transformer over 50 word windows | d'Ascoli line | – | standard |
| M07 Lexicon and LM | None; fixed 50 words | None | – | standard |
| M08 Output | One of 50 words | Closed-set retrieval | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Dataset word labels | Dataset labels | – | standard |
| M12 Evaluation | Chance baseline only, three seeds | No no-brain control (of 35) (29) | 22.0% no-brain vs 22.3% real MEG, 2026 [[5]](#ref-5) | behind |
| M13 Device and cost | Offline GPU | Offline | – | standard |

## Where the claims outrun the evidence

- Context length is credited for the data efficiency (Abstract), but the evidence for it comes from linear probes at 7% of the data and masked-token prediction (Fig. 4, Fig. 5), not from fine-tuning with context varied.
- The public pre-training configuration holds out Armeni session 010 and MEG-MASC subjects 03 and 11 for validation (configs/train_criss_cross_multi_50hz_med.yaml), so evaluation corpora informed checkpoint selection; the paper states no subject-overlap audit (Sec. 3).
- Top-250 retrieval gives 25.4% at full data on LibriBrain with no chance level (Table 4), against 0.3621 for the dataset paper's supervised decoder on a held-out session [[14]](#ref-14); the splits differ, so this is no measured gap.

## What the field needs next

- M12: score every data fraction with an overlap-preserving synthetic input and with independently decoded windows.
- M03: vary pre-training context in fine-tuning with corpus, steps and model fixed, extending the token-matched protocol of Appendix D to Table 1.
- M11: keep evaluation corpora out of pre-training validation; test on held-out sessions.

## Questions for the authors

- What do MEG-XL and the supervised baseline score when the MEG is replaced by a synthetic signal with the same window overlap?
- Were Armeni session 010 and MEG-MASC subjects 03 and 11 used to select the reported checkpoint?
- Is the top-50 vocabulary ranked on training data only, and what is chance for top-250 retrieval?
- Which seeds underlie Table 1, how many runs underlie Fig. 4 and Table 5, and do the Welch tests correct for multiple comparisons?

## Appendix: literature search

- Shared population. Decoders of words, speech segments or sentences from scalp EEG or MEG recorded while participants perceive language (listening or reading); production-only tasks, reviews, datasets without a decoder, neurophysiology, acoustic reconstruction, sub-word units, spellers and other signals excluded; versions merged. Prior = first public before 2025-08; [concurrent] 2025-08 to 2026-08; [later] after 2026-08. Built from the 39 prior decoders of the 2026-05 screen of the topic table and the 2025-05 screen, re-dated: 35 prior, 6 [concurrent], target excluded; the LibriBrain dataset paper is included for its word classifier.
- M03 perceived-word-decoder-brain-encoder-pretraining. Inclusion rule: the shared population; design compared is self-supervised pre-training of the brain encoder before supervised word or text decoding, on the task recordings or on other recordings (a pretrained speech or language model on the stimulus or output side does not count). Slot-filled 1,526 unique studies; keyword matches 688 unique studies. Among the 35 prior: supervised task objective only 33; self-supervised pre-training on the task recordings 2 (EEG2TEXT, DeWave); on other recordings 0. Self-supervised brain models without a word decoder (Brain's Bitter Lesson, LaBraM, BIOT, EEGPT, BrainOmni) enter as the target's re-trained baselines. Read in full: [[7]](#ref-7), [[14]](#ref-14), [[3]](#ref-3). Known-item recall 1.0 (5 of 5 word decoders the target cites).
- M12 noninvasive-perceived-word-evaluation. Inclusion rule: the shared population; design compared is a no-brain input control (noise, synthetic or shuffled brain input). Slot-filled 6,960 unique studies; keyword matches 503 unique studies. Among the 35 prior: no-brain input control 6 (Jo 2024, NeuSpeech, MAD, a 2023 cross-subject splitting study, a 2024 EEG passage-retrieval study, Jayalath 2025), none 29 (one with language-model-only null sequences). Read in full: [[11]](#ref-11), [[12]](#ref-12), [[13]](#ref-13), [[6]](#ref-6), [[5]](#ref-5). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [meg-xl-data-efficient-brain-to-text-via-long-context-pre-training.bib](meg-xl-data-efficient-brain-to-text-via-long-context-pre-training.bib).

1. <a id="ref-1"></a>Jayalath, D., Parker Jones, O. “MEG-XL: Data-Efficient Brain-to-Text via Long-Context Pre-Training.” *International Conference on Machine Learning (ICML)*, 2026. doi:[10.48550/arXiv.2602.02494](https://doi.org/10.48550/arXiv.2602.02494). arXiv:[2602.02494](https://arxiv.org/abs/2602.02494). Target; v2 (2026-05-09) read, v1 (2026-02-02) Table 1 identical. [wiki: arxiv-2602.02494](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.02494/article.md)
2. <a id="ref-2"></a>Jiang, W., Zhao, L., Lu, B. “Large Brain Model for Learning Generic Representations with Tremendous EEG Data in BCI.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2405.18765](https://arxiv.org/abs/2405.18765).
3. <a id="ref-3"></a>Mantegna, F., Jayalath, D., Elvers, G., Kim, T., Ballyk, B., Fung, A., et al. “LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale.” *arXiv preprint*, 2026. arXiv:[2608.25204](https://arxiv.org/abs/2608.25204). [concurrent] [wiki: arxiv-2608-25204-libribrain100](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608-25204-libribrain100/article.md) [wiki: arxiv-2608.25204](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.25204/article.md) [wiki: arxiv-2608.25204-libribrain100](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.25204-libribrain100/article.md)
4. <a id="ref-4"></a>d'Ascoli, S., Bel, C., Rapin, J., Banville, H., Benchetrit, Y., Pallier, C., et al. “Towards decoding individual words from non-invasive brain recordings.” *Nature Communications*, 2025, 16, 10521. doi:[10.1038/s41467-025-65499-0](https://doi.org/10.1038/s41467-025-65499-0). arXiv:[2412.17829](https://arxiv.org/abs/2412.17829). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings) [wiki: pmc-12658044-word-meg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-word-meg/article.md) [wiki: pmc-12658044-worddec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-worddec/article.md) [wiki: doi-10.1038-s41467-025-65499-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-65499-0/article.md)
5. <a id="ref-5"></a>Jayalath, D., Parker Jones, O. “Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text.” *arXiv preprint*, 2026. arXiv:[2609.40359](https://arxiv.org/abs/2609.40359). [later] [wiki: arxiv-2609-40359-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-shortcuts/article.md) [wiki: arxiv-2609.40359](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359/article.md) [wiki: arxiv-2609-40359-timingshort](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-timingshort/article.md) [wiki: arxiv-2609.40359-b2t-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359-b2t-shortcuts/article.md)
6. <a id="ref-6"></a>Jayalath, D., Landau, G., Parker Jones, O. “Unlocking Non-Invasive Brain-to-Text.” *arXiv preprint*, 2025. arXiv:[2505.13446](https://arxiv.org/abs/2505.13446). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unlocking-non-invasive-brain-to-text) [wiki: arxiv-2505.13446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13446/article.md)
7. <a id="ref-7"></a>Liu, H., Hajialigol, D., Antony, B., Han, A., Wang, X. “EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer.” *arXiv preprint*, 2024. arXiv:[2405.02165](https://arxiv.org/abs/2405.02165). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg2text-open-vocabulary-eeg-to-text-decoding-with-eeg-pre-training-and-multi-view-transformer) [wiki: arxiv-2405.02165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.02165/article.md)
8. <a id="ref-8"></a>Duan, Y., Zhou, J., Wang, Z., Wang, Y., Lin, C. “DeWave: Discrete EEG Waves Encoding for Brain Dynamics to Text Translation.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2023. arXiv:[2309.14030](https://arxiv.org/abs/2309.14030).
9. <a id="ref-9"></a>Jayalath, D., Landau, G., Shillingford, B., Woolrich, M., Parker Jones, O. “The Brain's Bitter Lesson: Scaling Speech Decoding With Self-Supervised Learning.” *International Conference on Machine Learning (ICML)*, 2025. arXiv:[2406.04328](https://arxiv.org/abs/2406.04328).
10. <a id="ref-10"></a>Xiao, Q., Cui, Z., Zhang, C., Chen, S., Wu, W., Thwaites, A., et al. “BrainOmni: A Brain Foundation Model for Unified EEG and MEG Signals.” *arXiv preprint*, 2025. arXiv:[2505.18185](https://arxiv.org/abs/2505.18185).
11. <a id="ref-11"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2025, 16, 350. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md)
12. <a id="ref-12"></a>Yang, Y., Duan, Y., Zhang, Q., Jo, H., Zhou, J., Lee, W. H., et al. “NeuSpeech: Decode Neural signal as Speech.” *arXiv preprint*, 2024. arXiv:[2403.01748](https://arxiv.org/abs/2403.01748). [wiki: arxiv-2403.01748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.01748/article.md)
13. <a id="ref-13"></a>Yang, Y., Jo, H., Duan, Y., Zhang, Q., Zhou, J., Hu, X., et al. “MAD: Multi-Alignment MEG-to-Text Decoding.” *arXiv preprint*, 2024. arXiv:[2406.01512](https://arxiv.org/abs/2406.01512). [wiki: arxiv-2406.01512](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.01512/article.md)
14. <a id="ref-14"></a>Özdogan, M., Landau, G., Elvers, G., Jayalath, D., Somaiya, P., Mantegna, F., et al. “LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale.” *arXiv preprint*, 2025. arXiv:[2506.02098](https://arxiv.org/abs/2506.02098). [wiki: arxiv-2506.02098](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02098/article.md)
