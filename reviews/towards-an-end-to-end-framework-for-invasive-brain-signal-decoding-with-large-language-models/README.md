# Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models

Feng, S., Liu, H., Wang, Y., Wang, Y. Interspeech 2024, 2024. doi:[10.21437/Interspeech.2024-382](https://doi.org/10.21437/Interspeech.2024-382). arXiv:[2406.11568](https://arxiv.org/abs/2406.11568)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Attempted sentences (released T12 data) | Attempted or overt prompted sentences |  | ● Standard |
| M02 Teacher signal | CTC pretraining to phonemes or BPE, then text likelihood | Phoneme or character CTC targets |  | ● Standard |
| M03 Train / calibrate | One participant, day-specific input layers | One model per participant, day-specific input layers |  | ● Standard |
| M04 Use-time act | Attempted vocalized and mouthed speech | Attempted speech, vocalized or mouthed |  | ● Standard (Mouthing, not inner speech.) |
| M05 Sensing | Intracortical arrays, 256 of 512 feature channels | Intracortical arrays or ECoG, speech motor cortex |  | ● Standard |
| M06 Decoding | GRU features projected into a pretrained LLM decoder (Llama2-7B best) | Unit decoder with external language-model search, of 11 earlier | 8 of 8,995 | ▲ Ahead (Closest: Brain2Char without LM; BrainLLM (fMRI).) |
| M07 Runtime aids | No external language model | n-gram or Viterbi search, of 11 earlier | 8 of 8,995 | ● Standard (Not isolated: no same-extractor n-gram run.) |
| M08 Output | Text | Text |  | ● Standard |
| M09 Confirmation | Offline; no confirmation step | Offline or closed-loop display |  | – Not applicable |
| M10 Correction | No online adaptation (offline study) | Per-day retraining or recalibration |  | – Not applicable |
| M11 Eval reference | Released sentence labels of the cascade study | Prompted sentence labels |  | ● Standard |
| M12 Evaluation | Released 880-sentence test partition; best of 15 configurations, no seeds | Held-out sentences, online or on a shared holdout |  | ✕ Not reported (No baseline scored on the same sentences.) |
| M13 Hardware & limits | One participant; cost of a 7B decoder absent | One or few participants; real-time hardware stated |  | ✕ Not reported |

</details>

## Verdict

The decoder [[1]](#ref-1) stood below the best: on the shared Brain-to-Text '24 holdout the authors' entry scored 24.69% against a 9.76% cascade baseline [[2]](#ref-2); its 26.3% is on the released 880-sentence test partition, with no earlier result there, and today the holdout best is 5.01% [[3]](#ref-3), 6.929% end to end [[4]](#ref-4), with 21.6% end to end on the same 880 sentences [[5]](#ref-5). The decoder (M06) is ahead as a first demonstration: none of the 11 earlier intracranial sentence decoders uses a pretrained language model as the decoder (Appendix), and those without an external language model work on closed or repeated sentence sets [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), though the design had been run on fMRI and scalp EEG [[9]](#ref-9), [[10]](#ref-10). Dropping the external language model (M07) is standard, its cost not isolated (Sec. 5). The claim of "results comparable to the state-of-the-art cascade models" (Abstract) does not hold: it sets the test partition against online figures on other sentences [[11]](#ref-11), with no cascade scored on the same sentences.

## Against the field, component by component

### M06 Decoding: pretrained language model as the decoder

**Usual approach:** 8 of the 11 earlier intracranial decoders of produced sentences (Appendix) pass a phone, character, syllable or word decoder through an external language-model search [[12]](#ref-12), [[8]](#ref-8), [[13]](#ref-13), [[11]](#ref-11), [[14]](#ref-14); one classifies whole utterances from a closed set [[15]](#ref-15), two decode end to end from scratch [[6]](#ref-6), [[7]](#ref-7). The paper feeds projected GRU features into a pretrained 7B language model.

**State of the art:** 5.01% on the '24 holdout (2026), a cascade with language-model merging of seed candidates [[3]](#ref-3); 6.929% end to end (2026) [[4]](#ref-4). The authors' own entry, 24.69%, is 2.5 times the benchmark baseline [[2]](#ref-2)<!--calc-->.

The closest intracranial priors (uncited) decode without an external model only on closed or repeated sets: Makin et al.'s encoder-decoder [[6]](#ref-6) and Brain2Char's no-language-model condition on a 1,900-word task [[8]](#ref-8). The closest decoder design is BrainLLM, which feeds fMRI-decoded representations into a language model [[9]](#ref-9); it decodes perceived language. The result repeats across 15 configurations and both speaking modes (26.3% to 36.9%, Table 2), in one participant. With every model frozen after alignment (Sec. 3.4), size helps except OPT-2.7B against OPT-6.7B for GRU-BPE (34.4% against 34.7%, Fig. 3); after fine-tuning, GPT-2's full tuning against LoRA (Sec. 4.3) and model family confound it. Verdict: ahead, as the first open-vocabulary decoding of unseen attempted sentences from intracortical arrays without an external language model (Appendix), at an accuracy below the cascade of its time.

### M07 Language model: no external language model

**Usual approach:** an n-gram or Viterbi search in 8 of 11 earlier decoders (Appendix), with DistilGPT-2 rescoring in one [[16]](#ref-16). The paper removes the external model.

**State of the art:** language-model merging of several decoders' hypotheses: 8.9% on the '24 holdout in [concurrent] work (2024) [[17]](#ref-17), 5.01% today (2026) [[3]](#ref-3).

The paper never runs its extractor with an n-gram search, so the cost of removal is not isolated; the holdout gap to the baseline (24.69% against 9.76%) [[2]](#ref-2) mixes it with training differences. On other sentences, the cascade reaches 17.4% offline on vocal speech [[11]](#ref-11), 8.8 points (34% relative) below this paper's 26.2% vocal<!--calc-->. Verdict: standard.

### M12 Evaluation: test partition and the cascade comparison

**Usual approach:** the cited cascade was scored online on held-out sentences never duplicated in training [[11]](#ref-11). This paper scores on the released test partition without naming it (Table 1; same 8,780 / 880 / 1,200 split in [[5]](#ref-5)), reports the best of 15 configurations with no validation set, and runs no baseline on those sentences.

**State of the art:** 21.6% end to end on the same 880 sentences, mean of 5 seeds (2026) [[5]](#ref-5).

This undoes the "comparable" conclusion: the reference values of Table 2 are online results on other sentences [[5]](#ref-5). No seeds are given, yet the 2.4-point vocal gap (26.2% against 23.8%) is the whole case for parity<!--calc-->. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Attempted sentences (released T12 data) | Attempted or overt prompted sentences | – | standard |
| M02 Training-only supervision | CTC pretraining to phonemes or BPE, then text likelihood | Phoneme or character CTC targets | – | standard |
| M03 Training and adaptation | One participant, day-specific input layers | One model per participant, day-specific input layers | – | standard |
| M04 Use-time action | Attempted vocalized and mouthed speech | Attempted speech, vocalized or mouthed | – | standard |
| M05 Sensors | Intracortical arrays, 256 of 512 feature channels | Intracortical arrays or ECoG, speech motor cortex | – | standard |
| M06 Processing and decoding | GRU features projected into a pretrained LLM decoder (Llama2-7B best) | Unit decoder with external language-model search, of 11 earlier (8) | 5.01% '24 holdout, any decoder; 6.929% end to end [[3]](#ref-3), [[4]](#ref-4) | ahead |
| M07 Lexicon and LM | No external language model | n-gram or Viterbi search, of 11 earlier (8) | LLM merging of decoder hypotheses, 5.01% '24 holdout [[3]](#ref-3) | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | Offline; no confirmation step | Offline or closed-loop display | – | not applicable |
| M10 Correction | No online adaptation (offline study) | Per-day retraining or recalibration | – | not applicable |
| M11 Reference construction | Released sentence labels of the cascade study | Prompted sentence labels | – | standard |
| M12 Evaluation | Released 880-sentence test partition; best of 15 configurations, no seeds | Held-out sentences, online or on a shared holdout | 21.6% end to end, same 880 sentences, 5 seeds [[5]](#ref-5) | not reported |
| M13 Device and cost | One participant; cost of a 7B decoder absent | One or few participants; real-time hardware stated | – | not reported |

## Where the claims outrun the evidence

- The contribution list claims end-to-end decoding of "inner speech" (Sec. 1) and Sec. 4.1 calls the silent part speech "in her mind", but the recordings' authors describe mouthing [[11]](#ref-11).
- The "critical" language-model prior (Sec. 5) is shown against a CTC output with no language model, reported only as "over 40%" for GRU-BPE and not at all for the phoneme extractors.
- Fig. 3 and Table 2 disagree for GRU-BPE with GPT-2 (36.7%, 36.9%).

## What the field needs next

1. M06: the language-model decoder against an n-gram cascade on the same extractor and holdout.
2. M12: seeds, and model selection on the validation blocks rather than the test partition.

## Questions for the authors

- Is the test set the released benchmark test partition, and were the 15 configurations compared on it?
- Which 256 of the 512 channels were used (Sec. 4.1)?
- What do the phoneme extractors reach with an n-gram model?

## Appendix: literature search

**M06 and M07, brain-to-text-benchmark-decoder.** Topic table: 7,345 slot-filled unique studies; 19 pattern match (unique studies); its usual design for the benchmark recordings, 15 of 17 pattern match (phoneme CTC encoder with n-gram or WFST decoding). Inclusion rule for this review: decoders that turn intracranial recordings (ECoG, sEEG or intracortical arrays) taken during produced speech (overt, attempted or mouthed) into word sequences, closed or open set; excluded are perception studies, isolated-unit classifiers, acoustic synthesis or reconstruction, handwriting, typing and cursor BCIs, reviews and neural analyses; versions of one study count once. Keyword run over the collection: 437 matches, each decided (keyword matches in 2025 or later excluded as [later]). Dated by first-public month against 2024-06: prior before 2023-12, [concurrent] 2023-12 to 2024-12. Population: 11 prior studies ([[12]](#ref-12), [[18]](#ref-18), [[15]](#ref-15), [[6]](#ref-6), [[8]](#ref-8), [[13]](#ref-13), [[7]](#ref-7), [[16]](#ref-16), [[11]](#ref-11), [[14]](#ref-14), [[19]](#ref-19); [[7]](#ref-7) has no source text in the collection) and 8 [concurrent], among them [[17]](#ref-17), [[20]](#ref-20) and [[21]](#ref-21). Design counts among the 11 prior (confirmed, one label per study at its decoder passage): unit decoder with an external language-model search 8 ([[8]](#ref-8) also reports a no-language-model condition); closed-set utterance classification 1; end-to-end decoder without an external language model 2; pretrained language model as the decoder 0. Boundary: fMRI and EEG perception or reading decoders share the decoder design but not the task. Any-signal precedents of the design: [[9]](#ref-9), [[10]](#ref-10). Read in full: [[11]](#ref-11), [[6]](#ref-6), [[16]](#ref-16), [[8]](#ref-8), [[10]](#ref-10), [[9]](#ref-9) (prior); [[2]](#ref-2), [[5]](#ref-5) ([later]); [[3]](#ref-3) (state of the art); earlier topic-table entries: [[22]](#ref-22), [[23]](#ref-23), [[24]](#ref-24), [[4]](#ref-4). Known-item recall of this review's keyword run: 1.0 (4 of 4 cited intracranial sentence decoders); of the topic table's pattern: 0.88.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Feng, S., Liu, H., Wang, Y., Wang, Y. “Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models.” *Interspeech 2024*, 2024, 1495-1499. doi:[10.21437/Interspeech.2024-382](https://doi.org/10.21437/Interspeech.2024-382). arXiv:[2406.11568](https://arxiv.org/abs/2406.11568). Target. arXiv v1 posted 2024-06-17. [wiki: arxiv-2406.11568](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.11568/article.md) [wiki: isca-feng24-invasive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-invasive/article.md) [wiki: isca-feng24-ibrainllm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-ibrainllm/article.md)
2. <a id="ref-2"></a>Zhang, Y., He, L., Fan, C., Liu, T., Yu, H., Le, T., et al. “A cross-species neural foundation model for end-to-end speech decoding.” *International Conference on Learning Representations (ICLR 2026)*, 2026. arXiv:[2511.21740](https://arxiv.org/abs/2511.21740). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding) [wiki: arxiv-2511.21740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.21740/article.md)
3. <a id="ref-3"></a>Feghhi, E., Hu, J., Hadidi, N., Kao, J. C. “LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses.” *arXiv preprint*, 2026. arXiv:[2603.14002](https://arxiv.org/abs/2603.14002). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lightbeam-an-accurate-and-memory-efficient-ctc-decoder-for-speech-neuroprostheses) [wiki: arxiv-2603.14002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002/article.md)
4. <a id="ref-4"></a>Zhang, X., He, L., Zhang, Y., Ma, Y., Mesgarani, N. “MAS-BIT: A Multi-Agent System for End-to-End BraIn-to-Text Decoding.” *arXiv preprint*, 2026. arXiv:[2611.29457](https://arxiv.org/abs/2611.29457). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mas-bit-a-multi-agent-system-for-end-to-end-brain-to-text-decoding)
5. <a id="ref-5"></a>Chen, Y., Chin, P. “MoDAl: Self-Supervised Neural Modality Discovery via Decorrelation for Speech Neuroprosthesis.” *arXiv preprint*, 2026. arXiv:[2605.00025](https://arxiv.org/abs/2605.00025). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/modal-self-supervised-neural-modality-discovery-via-decorrelation-for-speech-neuroprosthesis) [wiki: arxiv-2605.00025](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.00025/article.md)
6. <a id="ref-6"></a>Makin, J. G., Moses, D. A., Chang, E. F. “Machine translation of cortical activity to text with an encoder-decoder framework.” *Nature Neuroscience*, 2020, 23, 575-582. doi:[10.1038/s41593-020-0608-8](https://doi.org/10.1038/s41593-020-0608-8). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/machine-translation-of-cortical-activity-to-text-with-an-encoder-decoder-framework) [wiki: doi-10.1038-s41593-020-0608-8](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-020-0608-8/article.md) [wiki: pmc-10560395-makin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10560395-makin/article.md)
7. <a id="ref-7"></a>Komeiji, S., Shigemi, K., Mitsuhashi, T., Iimura, Y., Suzuki, H., Sugano, H., et al. “Transformer-Based Estimation of Spoken Sentences Using Electrocorticography.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2022)*, 2022, 1311-1315. doi:[10.1109/ICASSP43922.2022.9747443](https://doi.org/10.1109/ICASSP43922.2022.9747443).
8. <a id="ref-8"></a>Sun, P., Anumanchipalli, G. K., Chang, E. F. “Brain2Char: a deep architecture for decoding text from brain recordings.” *Journal of Neural Engineering*, 2020, 17, 066015. doi:[10.1088/1741-2552/abc742](https://doi.org/10.1088/1741-2552/abc742). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain2char-a-deep-architecture-for-decoding-text-from-brain-recordings) [wiki: doi-10.1088-1741-2552-abc742](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-abc742/article.md) [wiki: pmc-9591243-brain2char](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9591243-brain2char/article.md)
9. <a id="ref-9"></a>Ye, Z., Ai, Q., Liu, Y., de Rijke, M., Zhang, M., Lioma, C., et al. “BrainLLM: Generative Language Decoding from Brain Recordings.” *arXiv preprint*, 2023. arXiv:[2311.09889](https://arxiv.org/abs/2311.09889). [wiki: arxiv-2311.09889](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.09889/article.md)
10. <a id="ref-10"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification.” *AAAI Conference on Artificial Intelligence (AAAI 2022)*, 2022. arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification) [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
11. <a id="ref-11"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620, 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). bioRxiv preprint January 2023. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md) [wiki: pmc-10468393-neuroprosthesis](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10468393-neuroprosthesis/article.md)
12. <a id="ref-12"></a>Herff, C., Heger, D., de Pesters, A., Telaar, D., Brunner, P., Schalk, G., et al. “Brain-to-text: decoding spoken phrases from phone representations in the brain.” *Frontiers in Neuroscience*, 2015, 9, 217. doi:[10.3389/fnins.2015.00217](https://doi.org/10.3389/fnins.2015.00217). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain-to-text-decoding-spoken-phrases-from-phone-representations-in-the-brain) [wiki: doi-10.3389-fnins.2015.00217](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2015.00217/article.md) [wiki: pmc-4464168-brain2text15](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4464168-brain2text15/article.md)
13. <a id="ref-13"></a>Moses, D. A., Metzger, S. L., Liu, J. R., Anumanchipalli, G. K., Makin, J. G., Sun, P. F., et al. “Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria.” *New England Journal of Medicine*, 2021, 385, 217-227. doi:[10.1056/NEJMoa2027540](https://doi.org/10.1056/NEJMoa2027540). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria) [wiki: doi-10.1056-nejmoa2027540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2027540/article.md) [wiki: pmc-8972947-nejmspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8972947-nejmspeech/article.md)
14. <a id="ref-14"></a>Metzger, S. L., Littlejohn, K. T., Silva, A. B., Moses, D. A., Seaton, M. P., Wang, R., et al. “A high-performance neuroprosthesis for speech decoding and avatar control.” *Nature*, 2023, 620, 1037-1046. doi:[10.1038/s41586-023-06443-4](https://doi.org/10.1038/s41586-023-06443-4). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control) [wiki: doi-10.1038-s41586-023-06443-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06443-4/article.md) [wiki: pmc-10826467-avatarnp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10826467-avatarnp/article.md)
15. <a id="ref-15"></a>Moses, D. A., Leonard, M. K., Makin, J. G., Chang, E. F. “Real-time decoding of question-and-answer speech dialogue using human cortical activity.” *Nature Communications*, 2019, 10, 3096. doi:[10.1038/s41467-019-10994-4](https://doi.org/10.1038/s41467-019-10994-4). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-decoding-of-question-and-answer-speech-dialogue-using-human-cortical-activity) [wiki: doi-10.1038-s41467-019-10994-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-019-10994-4/article.md) [wiki: pmc-6667454-qa](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qa/article.md) [wiki: pmc-6667454-qadecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qadecode/article.md)
16. <a id="ref-16"></a>Metzger, S. L., Liu, J. R., Moses, D. A., Dougherty, M. E., Seaton, M. P., Littlejohn, K. T., et al. “Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis.” *Nature Communications*, 2022, 13, 6510. doi:[10.1038/s41467-022-33611-3](https://doi.org/10.1038/s41467-022-33611-3). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa) [wiki: doi-10.1038-s41467-022-33611-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-022-33611-3/article.md) [wiki: pmc-9643551-bravospell](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9643551-bravospell/article.md)
17. <a id="ref-17"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
18. <a id="ref-18"></a>Heger, D., Herff, C., de Pesters, A., Telaar, D., Brunner, P., Schalk, G., et al. “Continuous Speech Recognition from ECoG.” *Interspeech 2015*, 2015, 1131-1135. doi:[10.21437/Interspeech.2015-296](https://doi.org/10.21437/Interspeech.2015-296). [wiki: isca-heger15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heger15_interspeech/article.md)
19. <a id="ref-19"></a>Feng, C., Cao, L., Wu, D., Zhang, E., et al. “Acoustic inspired brain-to-sentence decoder for logosyllabic language.” *bioRxiv*, 2023. doi:[10.1101/2023.11.05.562313](https://doi.org/10.1101/2023.11.05.562313). [wiki: doi-10.1101-2023.11.05.562313](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2023.11.05.562313/article.md)
20. <a id="ref-20"></a>Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E. “Brain-to-Text Decoding with Context-Aware Neural Representations and Large Language Models.” *arXiv preprint*, 2024. arXiv:[2411.10657](https://arxiv.org/abs/2411.10657). [concurrent] [wiki: arxiv-2411.10657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.10657/article.md)
21. <a id="ref-21"></a>Willett, F. R., Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E., et al. “Brain-to-Text Benchmark '24: Lessons Learned.” *arXiv preprint*, 2024. arXiv:[2412.17227](https://arxiv.org/abs/2412.17227). [concurrent] [wiki: arxiv-2412.17227](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17227/article.md)
22. <a id="ref-22"></a>Chen, C., Li, R., Hu, Y., Siniscalchi, S. M., Chen, P., Chng, E., et al. “It's Never Too Late: Fusing Acoustic Information into Large Language Models for Automatic Speech Recognition.” *International Conference on Learning Representations (ICLR 2024)*, 2024. arXiv:[2402.05457](https://arxiv.org/abs/2402.05457). [concurrent] [wiki: arxiv-2402.05457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.05457/article.md)
23. <a id="ref-23"></a>Simic, C., Riedhammer, K., Bocklet, T. “Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models.” *arXiv preprint*, 2025. arXiv:[2502.01709](https://arxiv.org/abs/2502.01709). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models) [wiki: arxiv-2502.01709](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.01709/article.md)
24. <a id="ref-24"></a>Huang, G., Tsang, D. H. K., Yang, S., Lei, G., Liu, L. “Cued-Agent: A Collaborative Multi-Agent System for Automatic Cued Speech Recognition.” *arXiv preprint*, 2025. arXiv:[2508.00391](https://arxiv.org/abs/2508.00391). [later] [wiki: arxiv-2508.00391](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.00391/article.md)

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
- [`components/M06/brain-to-text-benchmark-decoder.csv`](../../components/M06/brain-to-text-benchmark-decoder.csv): M06 topic "brain-to-text-benchmark-decoder", every candidate paper with its decision (7345 slot-filled, 19 pattern match, usual design in 15, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores and cross-language pretraining are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A brain-to-text framework of decoding natural tonal sentences](../a-brain-to-text-framework-of-decoding-natural-tonal-sentences/) (2024). With a concurrent sEEG preprint, first character-level decoding of Mandarin sentences from brain implants (14-25% word error), but the language model includes the test sentences.
- [A hybrid neural network based on the small-world network for inner speech recognition](../a-hybrid-neural-network-based-on-the-small-world-network-for-inner-speech-recognition/) (2024). Below the best of its time: 27.66% on four inner-speech words vs 36.1% before; its spiking small-world front end is never shown to add anything, and its comparison table mixes recordings.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding and autoencoder guidance are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables](../adaptive-lda-classifier-enhances-real-time-control-of-an-eeg-brain-computer-interface-for-decoding-i/) (2024). Online EEG control of two imagined syllables: 55.7% adaptive vs 52.3% static per 500-ms window, no prior on the same measure; first controlled online test, but per-person tuning is scored in-sample.
- [ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals](../adt-network-a-novel-nonlinear-method-for-decoding-speech-envelopes-from-eeg-signals/) (2024). Below the best earlier envelope decoder: r 0.168 beats HappyQuokka only after its subject conditioner is removed (0.159; 0.185 as designed); the anticausal mask helps but the code does not enforce it.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
