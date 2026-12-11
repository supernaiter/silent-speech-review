# Non-Invasive Brain-to-Text BCIs: Phoneme-Level Sentence Reconstruction from MEG

Vélez A, Ru L, Ahmadi B, Príncipe JC, Babajani-Feremi A. Research Square preprint, 2026. [DOI: 10.21203/rs.3.rs-9916752/v1](https://doi.org/10.21203/rs.3.rs-9916752/v1)

## Verdict

No earlier or later result shares this task: on unseen sentences of the Armeni audiobook MEG the paper reports 62.2% PER, 65.8% CER and 77.1% WER for its better participant on short sentences, 67.4% PER and 81.3% WER on all sentences [[1]](#ref-1), while the nearest earlier listened-speech figures, 77.17% WER on nine repeated EEG sentences [[2]](#ref-2) and 0.71 CER with word onsets given [[3]](#ref-3), use other data and protocols. The decoder (M06) is standard: it carries the intracortical phoneme pipeline [[4]](#ref-4) to MEG, and 3 of 12 earlier listened-speech EEG or MEG text decoders already decode framewise with CTC (Appendix). The 5-gram plus GPT-2 stage (M07) is standard and buys 2.4 to 4.2 WER points<!--calc-->. The main overreach is "well above chance" against a uniform random-phoneme null near 98% PER (Fig. 3), with no brain-free control at either level.

## Against the field, component by component

### M06 Decoding: framewise phoneme CTC through a pronunciation lexicon

**Usual approach:** Of 12 earlier decoders producing language from listening EEG or MEG, 3 use framewise CTC over characters or tokens [[5]](#ref-5) [[2]](#ref-2) [[6]](#ref-6), 3 a speech model's decoder, 3 a sequence-to-sequence or language-model generator, 2 language-model scoring of word evidence, and 1 predicts phonemes from reference prefixes [[7]](#ref-7); none routes phonemes through a lexicon (Appendix).

**State of the art:** None on this dataset and split (Appendix). The closest listened-MEG text result (2025), 0.71 CER against 0.91 for its random baseline, needs brain segments aligned to word onsets [[3]](#ref-3); the paper's 65.8% CER needs only sentence boundaries, on other recordings.

The route is old: phoneme probabilities plus a large-vocabulary language model for attempted speech [[4]](#ref-4), and phoneme decoding of listened sentences with an n-gram phonemic model from ECoG [[8]](#ref-8). On EEG, listening CTC reached 66% CER on nine sentences repeated across training and test [[5]](#ref-5), and CTC on audiobook sentences ended at 93.23% validation WER [[6]](#ref-6). The paper adds scale (about 10 hours per participant, 3045 to 6412 sentences), unseen test sentences and phoneme units. Verdict: standard, because the benefit of phonemes over characters or words is not measured on the same data (Secs. 2-3). The novelty claim of Sec. 1 holds only for the phoneme unit (Appendix), and none of the three EEG CTC priors is cited.

### M07 Language model: 5-gram WFST search, then GPT-2 rescoring

**Usual approach:** Of the same 12, 4 use no external language model, 4 a pretrained decoder that generates text, 2 an n-gram or external model in the beam [[2]](#ref-2), and 2 a language model that proposes or rescores word candidates [[3]](#ref-3); none rescores an n-best list after n-gram search (Appendix), the invasive practice the paper cites (Sec. 2).

**State of the art:** [concurrent] In 2026, with word positions given, a rescored decoder reaches 65.6% WER on clinical sentences from 92 words, against 73.8% for the language model alone [[9]](#ref-9).

Rescoring lowers WER from 80.4 to 77.1 and 85.3 to 81.1 on short sentences, 84.6 to 81.3 and 90.1 to 87.7 on all (Table 2): 2.7% to 4.9% relative<!--calc-->. BERTScore rises 7.9 to 9.7 points while WER stays at 77.1% to 87.7%, so rescoring mostly adds fluency<!--calc-->. The authors concede this limit (Sec. 4), yet no language-model-only run sizes the stage. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to audiobooks | Listening | – | standard |
| M02 Training-only supervision | Forced-aligned phoneme labels | None | – | standard |
| M03 Training and adaptation | Within-participant GRU, two listeners | Within-participant | – | standard |
| M04 Use-time action | Passive listening | Passive listening | – | standard |
| M05 Sensors | Whole-head MEG, 269 sensors, band power | MEG or scalp EEG | – | standard |
| M06 Processing and decoding | Bidirectional GRU, phoneme CTC, lexicon | Framewise CTC of 12 earlier, tied with speech-model decoders and generators (3) | – | standard |
| M07 Lexicon and LM | 5-gram WFST, GPT-2 rescoring | No external model of 12 earlier, tied with pretrained generators (4) | – | standard |
| M08 Output | Phonemes, then sentence text | Text | – | standard |
| M09 Confirmation | None (offline) | None offline | – | not applicable |
| M10 Correction | None (offline) | None offline | – | not applicable |
| M11 Reference construction | Forced-aligned transcripts | Transcripts | – | standard |
| M12 Evaluation | One 80/20 split, random-phoneme null | No brain-free control | – | standard |
| M13 Device and cost | Offline laboratory MEG | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- "Well above chance level" (Sec. 3) is tested against uniformly random phonemes, near 98% PER (Fig. 3), which ignores phoneme frequencies and the sentence length the input reveals; the high-beta cells at 79.3% and 80.9% PER (Table 1) are what a frequency-matched or time-shuffled null would decide. Earlier MEG text decoders fed noise through the trained model [[10]](#ref-10), and [concurrent] work finds word-aligned MEG gains "largely reproducible without brain information" [[9]](#ref-9).
- Low beta "may carry information relevant to phonological processing" (Sec. 4) on leads of 1.6 and 1.9 PER points over alpha (Table 1)<!--calc-->, from one test split with no repeated runs; the best cell then seeds the simulation templates (Sec. 2).
- Noise sensitivity that "generalizes across modalities" (Sec. 4) follows from adding white noise to any decoder's input; the authors note that the MEG and MEA tasks differ (Sec. 4).
- Tolerance to sensor delays of up to 1200 ms (Sec. 4) was shown on noise-free simulations (Sec. 2), not near the empirical PER of 0.674 (Fig. 4), which matches the simulated 67% at −12 dB (Sec. 3)<!--calc-->.
- The abstract's variational-autoencoder augmentation is neither described nor ablated in the main text; an earlier listening-EEG CTC study found such augmentation gave "negligible gains" [[6]](#ref-6).

## What the field needs next

- M12: brain-free floors (time-shuffled MEG, a frequency-matched phoneme null, the language stage without brain input).
- M06: one encoder on the same split decoding characters, words and phonemes.
- M07: a language stage whose training text excludes the Sherlock Holmes stories, or an overlap report.
- M03: repeated runs per band, with bands chosen on validation folds.

## Questions for the authors

- What corpus trained the 5-gram model?
- Where is the augmentation applied, and what changes without it?
- What PER do the most frequent phonemes at the given input length reach?
- How many runs underlie each Table 1 cell?
- Do test sentences come from stories that also supply training sentences?

## Appendix: literature search

**M06 listened-speech-noninvasive-text-decoding-route.** Inclusion rule: decoders of listened speech from scalp EEG or MEG whose output is generated language (word, character or phoneme sequence) or acoustic speech; closed-set identification, envelope-only reconstruction, attention and match-mismatch tasks, reading, production, silent or imagined speech, intracranial and fMRI recordings, datasets without a decoder, reviews and neurophysiology excluded; versions merged; works the target cites screened by the same rule. Design compared: the route by which text is produced. Window: prior before 2025-12, [concurrent] 2025-12 to 2026-12. Counts: 7,345 unique studies with this component recorded (slot filled); 95 unique studies matching the topic keywords in the main text (pattern match), plus 115 further records matching phoneme-CTC terms; 352 records screened, 311 excluded, 29 unique studies included (target, 18 prior, 9 [concurrent], 1 date unresolved). Of the 18 prior studies, 12 output language and 6 acoustic speech only. Designs among the 12 (confirmed, screened per study): framewise CTC over characters or tokens 3, speech-model decoder 3, sequence-to-sequence or language-model generator 3, language-model scoring of word evidence 2, phonemes from reference prefixes 1; phonemes through a pronunciation lexicon 0. No study reports on the target's dataset and split. Cross-signal design priors: intracortical [[4]](#ref-4), ECoG listening [[8]](#ref-8). Recall sample: 30 records matching phoneme-CTC terms outside the population, all excluded (lip reading, intracranial, EMG, production EEG)<!--calc-->. Read at the deciding passage: [[5]](#ref-5), [[2]](#ref-2), [[6]](#ref-6), [[7]](#ref-7), [[3]](#ref-3), [[4]](#ref-4), [[8]](#ref-8). Known-item recall: 8 of 8 (1.0).

**M07 listened-speech-noninvasive-text-decoding-language-model.** Inclusion rule: the same population, boundary and window as the M06 topic. Design compared: the use-time language model. Among the 12 prior language-output studies (confirmed, screened per study): no external language model 4, pretrained decoder generating text 4, n-gram or external model in beam search 2, language model proposing or rescoring word candidates 2; n-gram search followed by neural rescoring 0. Also read: [[9]](#ref-9) [concurrent], [[10]](#ref-10). Known-item recall: 8 of 8 (1.0).

## References

Numbered by first citation. BibTeX in the same order and keys: [non-invasive-brain-to-text-bcis-phoneme-level-sentence-reconstruction-from-meg.bib](non-invasive-brain-to-text-bcis-phoneme-level-sentence-reconstruction-from-meg.bib).

1. <a id="ref-1"></a>Vélez, A., Ru, L., Ahmadi, B., Príncipe, J. C., Babajani-Feremi, A. “Non-Invasive Brain-to-Text BCIs: Phoneme-Level Sentence Reconstruction from MEG.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9916752/v1](https://doi.org/10.21203/rs.3.rs-9916752/v1). Target; v1 posted 11 June 2026. [wiki: doi-10.21203-rs.3.rs-9916752.v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9916752.v1/article.md)
2. <a id="ref-2"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “Understanding effect of speech perception in EEG based speech recognition systems.” *arXiv preprint*, 2020. arXiv:[2006.01261](https://arxiv.org/abs/2006.01261). Prior; CTC recognition from listening EEG with an external language model. [wiki: arxiv-2006.01261-eegsep](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2006.01261-eegsep/article.md)
3. <a id="ref-3"></a>Jayalath, D., Landau, G., Parker Jones, O. “Unlocking Non-Invasive Brain-to-Text.” *arXiv preprint*, 2025. arXiv:[2505.13446](https://arxiv.org/abs/2505.13446). Prior; word-onset-aligned MEG decoding with LLM rescoring. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unlocking-non-invasive-brain-to-text) [wiki: arxiv-2505.13446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13446/article.md)
4. <a id="ref-4"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620, 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). Prior; intracortical phoneme CTC with a large-vocabulary language model; first public as a bioRxiv preprint, January 2023. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md)
5. <a id="ref-5"></a>Krishna, G., Han, Y., Tran, C., Carnahan, M., Tewfik, A. H. “State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG.” *arXiv preprint*, 2019. arXiv:[1908.05743](https://arxiv.org/abs/1908.05743). Prior; character CTC on listening EEG, nine repeated sentences. [wiki: arxiv-1908.05743-eegasr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.05743-eegasr/article.md)
6. <a id="ref-6"></a>Chen, T. Y., Chen, Y., Soederhaell, P., Agrawal, S., Shapovalenko, K. “Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation.” *arXiv preprint*, 2025. arXiv:[2501.04359](https://arxiv.org/abs/2501.04359). Prior; CTC on listening EEG with VAE augmentation. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-eeg-speech-perception-with-transformers-and-vae-based-data-augmentation) [wiki: arxiv-2501.04359](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04359/article.md) [wiki: arxiv-2501-04359-augvae](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501-04359-augvae/article.md)
7. <a id="ref-7"></a>Lee, J., Feng, T., Kommineni, A., Kadiri, S. R., Narayanan, S. “Enhancing Listened Speech Decoding from EEG via Parallel Phoneme Sequence Prediction.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10887915](https://doi.org/10.1109/ICASSP49660.2025.10887915). arXiv:[2501.04844](https://arxiv.org/abs/2501.04844). Prior; phoneme head scored with reference prefixes. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/enhancing-listened-speech-decoding-from-eeg-via-parallel-phoneme-sequence-prediction) [wiki: arxiv-2501.04844](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04844/article.md)
8. <a id="ref-8"></a>Moses, D. A., Mesgarani, N., Leonard, M. K., Chang, E. F. “Neural speech recognition: continuous phoneme decoding using spatiotemporal representations of human cortical activity.” *Journal of Neural Engineering*, 2016, 13(5), 056004. doi:[10.1088/1741-2560/13/5/056004](https://doi.org/10.1088/1741-2560/13/5/056004). Prior; ECoG, listened speech, phoneme decoding with an n-gram phonemic model. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neural-speech-recognition-continuous-phoneme-decoding-using-spatiotemporal-representations-of-human) [wiki: pmc-5031534-nsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5031534-nsr/article.md)
9. <a id="ref-9"></a>Jayalath, D., Parker Jones, O. “Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text.” *arXiv preprint*, 2026. arXiv:[2609.40359](https://arxiv.org/abs/2609.40359). Concurrent; timing-only and language-model-only controls. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/removing-timing-shortcuts-improves-non-invasive-brain-to-text) [wiki: arxiv-2609-40359-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-shortcuts/article.md) [wiki: arxiv-2609.40359](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359/article.md) [wiki: arxiv-2609-40359-timingshort](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-timingshort/article.md) [wiki: arxiv-2609.40359-b2t-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359-b2t-shortcuts/article.md)
10. <a id="ref-10"></a>Yang, Y., Jo, H., Duan, Y., Zhang, Q., Zhou, J., Hu, X., et al. “MAD: Multi-Alignment MEG-to-Text Decoding.” *arXiv preprint*, 2024. arXiv:[2406.01512](https://arxiv.org/abs/2406.01512). Prior; Gaussian-noise input control. [wiki: arxiv-2406.01512](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.01512/article.md)
