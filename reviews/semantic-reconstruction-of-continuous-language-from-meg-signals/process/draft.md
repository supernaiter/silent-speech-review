# Semantic reconstruction of continuous language from MEG signals

Wang B, Xu X, Zhang L, Xiao B, Wu X, Chen J. ICASSP 2024, 2024. [doi:10.1109/ICASSP48485.2024.10448281](https://doi.org/10.1109/ICASSP48485.2024.10448281) [arXiv:2309.07701](https://arxiv.org/abs/2309.07701)

## Verdict

In September 2023 this paper [[1]](#ref-1) gave the first open-vocabulary text for held-out speech from listened MEG or EEG, where the 2 earlier listened-EEG text decoders recognise 9 sentences seen in training [[2]](#ref-2), [[3]](#ref-3) (Appendix), but it leads brain-free text by 0.004 BERTScore (0.816 against 0.812, Table 2), against 0.018 to 0.022 for the fMRI decoder it adapts [[4]](#ref-4); today a [later] MEG decoder reports 0.81 against 0.77 for random words, on another corpus, also with word onsets given [[5]](#ref-5)<!--calc-->. The language-model search is ahead as that first demonstration, though it is Tang et al.'s fMRI route with true word times; the embedding decoder is standard, built on Défossez et al. [[6]](#ref-6). The comparison with fMRI in the abstract fails, because the paper's own null (0.812) exceeds the 0.810 it quotes for fMRI (Sec. 4.2). The subject-layer claim rests on early stopping on the test session and no repeated runs (Sec. 3.3), and decoding without known word timings, which the authors flag (Sec. 4.2), is not shown.

## Against the field, component by component

### M07 Lexicon and language model: language-model search scored against MEG

**Usual approach:** Both earlier listened-speech text decoders from scalp EEG or MEG recognise a fixed 9-sentence set, by CTC without [[2]](#ref-2) or with an external language model [[3]](#ref-3) (Appendix); language models in heard-speech decoding date to ECoG [[7]](#ref-7). Here GPT proposes continuations over 3,660 words, ranked against embeddings reconstructed from MEG (Sec. 2.2, 3.3).

**State of the art:** Jayalath et al. (2025, [later]) reach BERTScore 0.81 against 0.79 for noise inputs and 0.77 for random selection (one listener, 250-word set, word onsets given) [[5]](#ref-5).

The route is Tang et al.'s, where "a language model (LM) proposes continuations for each sequence and the encoding model scores the likelihood" [[4]](#ref-4), with the GPT from their weights (Sec. 3.2); the change is that true word onsets and offsets are given (Sec. 2.2) where Tang et al. predict word times. None of the 2 earlier EEG or MEG text decoders produced words outside its training sentences (Appendix), and every test trial of the 3 listeners beats the null (Table 2). Verdict: ahead, as a narrow first demonstration: 20.8% of windows beat the null, against 72–82% of time-points in fMRI [[4]](#ref-4). Of 12 such decoders by November 2025, one other scores language-model candidates against brain features [[5]](#ref-5); [later] ones use CTC beam search [[8]](#ref-8) or reference-prefix phoneme prediction [[9]](#ref-9) (Appendix), and intracortical work an n-gram model over phonemes [[10]](#ref-10) ([concurrent]).

### M06 Processing and decoding: contrastive reconstruction of word embeddings

**Usual approach:** The 2 earlier listened-speech text decoders train a recogniser on text labels (Appendix); this paper regresses GPT embeddings from MEG contrastively, on the module of Défossez et al. [[6]](#ref-6) (Sec. 2.1).

**State of the art:** No later work retrieves language-model embeddings from these recordings; the best listened-MEG text decoder (2025, [later]) aligns brain segments to word onsets instead [[5]](#ref-5).

Défossez et al. train "five blocks of three convolutional layers" on a subject layer contrastively for listened MEG [[6]](#ref-6); only the GPT target is new. Verdict: standard. The gain over linear decoding, 30.0 against 17.2 top-10 at 3 s (Table 1), is unmatched: the network stops on test loss, the ridge model is cross-validated (Sec. 3.3). Each word's embedding fills its time slot (Sec. 3.2), so segment correlations can carry word timing as well as meaning, and no control keeps the timing with other words; a [later] analysis found timing cues alone reproduce most word-decoding gains in another design [[11]](#ref-11).

### M12 Evaluation: test-session stopping and the subject-layer claim

**Usual approach:** Both earlier listened-speech text decoders test on training sentences with no brain-free control (Appendix); this paper holds out a session with 500 language-model-only nulls per trial (Sec. 3.4.2), as Tang et al. did [[4]](#ref-4).

**State of the art:** Jayalath et al. (2025, [later]) give standard errors, noise-input and random baselines, and a validation session [[5]](#ref-5).

Training stops when loss stalls "in the testing set" (Sec. 3.3), and no table gives repeated runs, whereas the module's source reports spread over three initialisations [[6]](#ref-6). The abstract's claim that it leverages "both subject-specific and subject-shared information" rests on 0.816 against 0.815 BERTScore without the subject layer (Table 2) and top-10 gains of 3.7 and 5.6 points at 3 s, while rank accuracy at 3 s favours the subject-specific network, 90.7 against 90.3 (Table 1)<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to audiobooks | Listening | – | standard |
| M02 Training-only supervision | GPT embeddings in word time slots | Text labels | – | standard |
| M03 Training and adaptation | 3 listeners pooled, subject layer | Per-subject or pooled | – | standard |
| M04 Use-time action | Perception only | Perception | – | not applicable |
| M05 Sensors | 275-channel MEG, 4 Hz low-pass | Laboratory MEG or EEG | – | standard |
| M06 Processing and decoding | Conv module, subject layer, contrastive | Text labels, of 2 prior (2) | – | standard |
| M07 Lexicon and LM | GPT continuations ranked against MEG embeddings; true word times | Fixed sentence set, of 2 prior (2) | – | ahead |
| M08 Output | Open-vocabulary word sequences | Fixed-set text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Transcript with word onsets and offsets | Stimulus transcripts | – | standard |
| M12 Evaluation | Held-out session and nulls; test-loss stopping; no repeats | Seen test text, no null, of 2 prior (2) | – | standard |
| M13 Device and cost | Laboratory MEG, offline | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- "Higher than" the fMRI work's 0.810 (Sec. 4.2): Tang et al.'s null is 0.7899 and their listeners score 0.8077 to 0.8116 [[4]](#ref-4), so the margin here is about a fifth of theirs<!--calc-->.
- The lower window accuracy is put down to spatial resolution (Sec. 4.2), untested, while hours per listener (about 10 against 16 [[4]](#ref-4)), corpus and word timing also differ.
- The 4-Hz band comes from a pilot study on unnamed data (Sec. 3.2).

## What the field needs next

- M07: generation with word times predicted from MEG, against nulls on the same times.
- M12: a validation session for stopping, several seeds, per-listener BERTScore.
- M06: other words' embeddings in the true word slots, to bound what timing explains.

## Questions for the authors

- Which data chose the 4-Hz band and the 0.25-s shift?
- How many runs stand behind each row of Tables 1 and 2?

## Appendix: literature search

Window: prior = first public before 2023-03; [concurrent] 2023-03 to 2024-03; [later] after 2024-03 (target arXiv:2309.07701v1, 14 Sep 2023).

- M07 listened-speech-noninvasive-text-decoding-language-model. Inclusion rule: decoders of listened speech from scalp EEG or MEG whose output is generated language or acoustic speech; closed-set classification or retrieval, envelope reconstruction, attention and match-mismatch tasks, reading, production, silent or imagined speech, intracranial and fMRI recordings, datasets, reviews and neurophysiology excluded; versions merged by title; every work the target cites screened by the same rule. Slot-filled 7,345 unique studies scanned; keyword matches 95 unique studies (main text); 352 records, all decided. Krishna et al. (arXiv 2001.00501) excluded here as production (spoken sentences, Sec. 3). Prior: 3 unique studies, 2 with text output [[2]](#ref-2), [[3]](#ref-3), both on 9 sentences seen in training. Designs among the 2: no external language model 1, external language model in the beam 1, language-model continuations scored against brain-derived word features 0 (confirmed). Cross-signal priors of the same route: Tang et al. (fMRI, bioRxiv 2022-09) [[4]](#ref-4); language model in heard-speech decoding: [[7]](#ref-7). [concurrent]: 2 studies (one text decoder, March 2024). Topic-table labels at November 2025: language-model candidates scored against brain features 2 of 12 text decoders (this paper and [[5]](#ref-5)); CTC [[8]](#ref-8); reference-prefix phoneme prediction [[9]](#ref-9). Whole-collection keyword check (main text; beam search, language model, EEG or MEG, listening terms): 64 records; the 9 unique studies first public before the target, read at the matching passage, include none from scalp EEG or MEG that scores language-model continuations against brain features, and one from fMRI [[4]](#ref-4). Read at the deciding passages: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[7]](#ref-7), [[10]](#ref-10), [[8]](#ref-8), [[9]](#ref-9), [[5]](#ref-5). Known-item recall 1.0 (4 of 4).
- M06 listened-speech-noninvasive-text-decoding-route. Inclusion rule: the same population and window as M07. Slot-filled 7,345 unique studies scanned; keyword matches 95 unique studies (main text). Designs among the 2 prior text decoders: recogniser trained on text labels 2, contrastive reconstruction of language-model embeddings 0; outside the population, the brain module and subject layer: [[6]](#ref-6) (listened MEG and EEG, segment retrieval, prior). Read at the deciding passages: [[6]](#ref-6), [[2]](#ref-2), [[3]](#ref-3). Known-item recall 1.0 (4 of 4).
- M12 listened-speech-text-generation-test-controls. Inclusion rule: the same population and window as M07. Slot-filled 7,345 unique studies scanned; keyword matches 95 unique studies (main text); 356 records, all decided. Designs among the 2 prior text decoders: test text present in training without a brain-free control 2, held-out text with a language-model-only null 0, repeated runs 0; cross-signal prior of the null: [[4]](#ref-4). Read at the deciding passages: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[6]](#ref-6), [[11]](#ref-11), [[5]](#ref-5). Known-item recall 1.0 (4 of 4).

## References

Numbered by first citation. BibTeX in the same order and keys: [semantic-reconstruction-of-continuous-language-from-meg-signals.bib](semantic-reconstruction-of-continuous-language-from-meg-signals.bib).

1. <a id="ref-1"></a>Wang, B., Xu, X., Zhang, L., Xiao, B., Wu, X., Chen, J. “Semantic reconstruction of continuous language from MEG signals.” *ICASSP 2024 - 2024 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 2190-2194. doi:[10.1109/ICASSP48485.2024.10448281](https://doi.org/10.1109/ICASSP48485.2024.10448281). arXiv:[2309.07701](https://arxiv.org/abs/2309.07701). Target. First public as arXiv:2309.07701v1 (14 Sep 2023). [wiki: arxiv-2309.07701](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.07701/article.md)
2. <a id="ref-2"></a>Krishna, G., Han, Y., Tran, C., Carnahan, M., Tewfik, A. H. “State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG.” *arXiv preprint*, 2019. arXiv:[1908.05743](https://arxiv.org/abs/1908.05743). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/state-of-the-art-speech-recognition-using-eeg-and-towards-decoding-of-speech-spectrum-from-eeg) [wiki: arxiv-1908.05743-eegasr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.05743-eegasr/article.md)
3. <a id="ref-3"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “Understanding effect of speech perception in EEG based speech recognition systems.” *arXiv preprint*, 2020. arXiv:[2006.01261](https://arxiv.org/abs/2006.01261). [wiki: arxiv-2006.01261-eegsep](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2006.01261-eegsep/article.md)
4. <a id="ref-4"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26(5), 858-866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). First public on bioRxiv (doi:10.1101/2022.09.29.509744); cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md)
5. <a id="ref-5"></a>Jayalath, D., Landau, G., Parker Jones, O. “Unlocking Non-Invasive Brain-to-Text.” *arXiv preprint*, 2025. arXiv:[2505.13446](https://arxiv.org/abs/2505.13446). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unlocking-non-invasive-brain-to-text) [wiki: arxiv-2505.13446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13446/article.md)
6. <a id="ref-6"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5(10), 1097-1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Cited by the target as [22] (arXiv version). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
7. <a id="ref-7"></a>Moses, D. A., Mesgarani, N., Leonard, M. K., Chang, E. F. “Neural speech recognition: continuous phoneme decoding using spatiotemporal representations of human cortical activity.” *Journal of Neural Engineering*, 2016, 13(5), 056004. doi:[10.1088/1741-2560/13/5/056004](https://doi.org/10.1088/1741-2560/13/5/056004). Cited by the target as [2]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neural-speech-recognition-continuous-phoneme-decoding-using-spatiotemporal-representations-of-human) [wiki: pmc-5031534-nsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5031534-nsr/article.md)
8. <a id="ref-8"></a>Chen, T. Y., Chen, Y., Soederhaell, P., Agrawal, S., Shapovalenko, K. “Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation.” *arXiv preprint*, 2025. arXiv:[2501.04359](https://arxiv.org/abs/2501.04359). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-eeg-speech-perception-with-transformers-and-vae-based-data-augmentation) [wiki: arxiv-2501.04359](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04359/article.md) [wiki: arxiv-2501-04359-augvae](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501-04359-augvae/article.md)
9. <a id="ref-9"></a>Lee, J., Feng, T., Kommineni, A., Kadiri, S. R., Narayanan, S. “Enhancing Listened Speech Decoding from EEG via Parallel Phoneme Sequence Prediction.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10887915](https://doi.org/10.1109/ICASSP49660.2025.10887915). arXiv:[2501.04844](https://arxiv.org/abs/2501.04844). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/enhancing-listened-speech-decoding-from-eeg-via-parallel-phoneme-sequence-prediction) [wiki: arxiv-2501.04844](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04844/article.md)
10. <a id="ref-10"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620(7976), 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). Cited by the target as [3]. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md)
11. <a id="ref-11"></a>Jayalath, D., Parker Jones, O. “Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text.” *arXiv preprint*, 2026. arXiv:[2609.40359](https://arxiv.org/abs/2609.40359). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/removing-timing-shortcuts-improves-non-invasive-brain-to-text) [wiki: arxiv-2609.40359-b2t-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359-b2t-shortcuts/article.md)
