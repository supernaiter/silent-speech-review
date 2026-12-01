# Session-Independent EMG-Based Speech Recognition

Wand, M., Schultz, T. · Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2011) · 2011 · [doi:10.5220/0003169702950300](https://doi.org/10.5220/0003169702950300)

## Verdict

The paper [[1]](#ref-1) changes session handling (M03), cross-modal use (M04) and vocabulary size (M07); all three are standard for its time. M03 carries the held-out re-attached-session test, session pooling and supervised adaptation that the same group had shown on ten digits [[2]](#ref-2) over to sentences and MLLR, yet cites it as speaker adaptation (Sec. 2), though the group's 2009 paper credits it with the first across-session results [[3]](#ref-3). The headline 21.93% WER rests on two speakers, one supplying 24 of 32 sessions (Table 1), without spread; on larger session sets, the group's later 7-session GMM systems give 34.9% [[4]](#ref-4) and 41.4% [[5]](#ref-5) on the same 108-word task. The silent-speech gain (M04) tracks training size (Fig. 5). The 2102-word list exceeds every earlier sEMG vocabulary (Appendix) but is closed and contains every test word (Sec. 4).

## Against the field, component by component

### M03 Training and adaptation: unseen electrode sessions

**Usual approach:** Of 18 earlier sEMG speech decoders (Appendix), 10 trained and tested within one recording, including all six WER-scored recognizers, all from the same group [[6]](#ref-6), [[3]](#ref-3), [[7]](#ref-7), [[8]](#ref-8); one held out re-attached sessions [[2]](#ref-2). It trains on 1, 3 or 7 other sessions and adapts by MLLR.

**State of the art:** Under the same protocol (EMG-UKA, two speakers, blocks of eight sessions, 108-word list, no transcribed target data), domain-adversarial training reaches 15.6% WER on development and 28.5% on held-out evaluation sessions [[5]](#ref-5) [later] (2018); with 40 transcribed sentences, MLLR gives 17.5% from 15 sessions against 20.5% session-dependent [[4]](#ref-4) [later] (2014).

Against 2005: five channels at the 2005 positions, not an array (Sec. 3), without the 2005 gypsum mask; digits by accuracy become sentences by WER; three speakers become two; pooled sessions rise from three to seven. Pooling at equal data gave 76.2% to 84.1% accuracy in 2005 [[2]](#ref-2); here 51.04% to 21.93% WER at 280 sentences (Fig. 3), but the single-session arm is one large session per speaker (Sec. 5.1), so session count is confounded with what sets those two sessions apart. MLLR, already used on EMG for speakers [[3]](#ref-3), gives 15.66% against 19.96% with 40 sentences; 10 sentences hurt (Sec. 5.2). In [concurrent] work on 65 words, speaker 1 fell from 87.69% (session-dependent) to 43.85% (session-independent) [[9]](#ref-9). Verdict: standard; the design matches the one held-out-session prior (Appendix), the 2005 review's yardstick.

### M04 Use-time action: audible-trained models on silent EMG

**Usual approach:** 3 of the 18 earlier sEMG decoders tested audible-trained models on silent EMG, all from the same group [[2]](#ref-2), [[10]](#ref-10), [[8]](#ref-8); Janke et al. report 62.13% WER, 54.58% with spectral mapping. The paper varies only the training sessions.

**State of the art:** Vocalized-only training gives 88.8% WER on silent EMG against 3.6% when audio targets are transferred (one speaker, closed set, transcribed synthesized speech) [[11]](#ref-11) [later] (2020).

Against a 40-sentence baseline at 36.21%, SI-280 gives 28.45% and MS-280 19.04% (Sec. 5.3); MS training includes the test session's audible data (Sec. 5.1), and SI-40 sits near 78% (Fig. 5), so training size explains the gain as well as session diversity (inference). No silent-trained system is reported; 11 of 13 silent sessions are speaker 1's (Table 1). Verdict: standard.

### M07 Lexicon: decoding vocabulary size

**Usual approach:** All 6 earlier WER-scored sEMG decoders (Appendix), all from the same group, decode with the test-sentence words (101 or 108) and an n-gram LM [[6]](#ref-6), [[7]](#ref-7); the paper keeps this (108 words, perplexity 24.24, Sec. 4) and adds a 2102-word list.

**State of the art:** On the same 2102-word list, 15-session SI systems reach 62.3% WER and 56.3% after unsupervised MLLR [[4]](#ref-4) [later] (2014); with an open vocabulary, LLM rescoring reaches 12.2% on one speaker's silent EMG [[12]](#ref-12) [later] (2024).

The authors' size claim (Sec. 1) holds: none of the 18 earlier sEMG decoders exceeds 108 words (Appendix). The larger list keeps every test word and the same LM (Sec. 4): a closed-list test. From 21.93% and 11.28%, SI rises 28.55 points and SD 21.72 (inference), not the similar decay of Sec. 5.4. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Audible read sentences | Audible training (group lineage) | – | standard |
| M02 Training-only supervision | Sentence transcripts | Transcript labels | – | standard |
| M03 Training and adaptation | Pooled sessions, MLLR | Within one recording (confirmed 10) | [[5]](#ref-5) (2018): 28.5% WER, held-out sessions | standard |
| M04 Use-time action | Cross-modal testing | Audible-trained on silent (confirmed 3) | [[11]](#ref-11) (2020): 88.8 vs 3.6% WER | standard |
| M05 Sensors | 5 channels, 600 Hz | 2005 electrode positions | – | standard |
| M06 Processing and decoding | TD15, LDA, BDPF HMM | Group recognizer | – | standard |
| M07 Lexicon and LM | 108 and 2102 words | Test-word list, n-gram LM (confirmed 6) | [[4]](#ref-4) (2014): 56.3% WER, 2102 words | standard |
| M08 Output | Word sequence | Word sequence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Read prompts | Read prompts | – | standard |
| M12 Evaluation | Session-averaged WER | Offline WER on BASE | [[5]](#ref-5) (2018): 28.5% WER, held-out sessions | standard |
| M13 Device and cost | Wired, offline | Wired, offline | – | standard |

## Where the claims outrun the evidence

- "Our first session-independent and session-adaptive systems" (Sec. 1), with Maier-Hein et al. cited as speaker adaptation (Sec. 2), hides the group's precedent credited in [[3]](#ref-3).
- "Significantly better" (Secs. 5.2, 5.3, 6) has no named test or spread; averages weight speaker 1 three times (Table 1); the Fig. 2 session-dependent reference is two sessions (Sec. 5.1).
- "We additionally prove" robustness to speaking mode (Sec. 1) is confounded with training size (Fig. 5).
- Fig. 5 baseline sits near 31% against 36.21%, and the Fig. 6 SI bar near 55% against 50.48% (read from figure); SI-280 is 21.94% and 21.93% (Sec. 5.1).
- "Spontaneous conversation possible" (Sec. 6) rests on 10 read sentences (Sec. 3) at 50.48% WER.

## What the field needs next

- M03: per-speaker WER with intervals, chronological blocks, equal-size single- versus multi-session arms.
- M04: cross-modal tests at equal training size, plus a silent-trained reference.
- M07: a test with out-of-vocabulary words and an LM not fit to the test sentences.
- M05: a stated re-placement procedure and tolerance.

## Questions for the authors

- How were electrodes re-placed between sessions?
- Were session blocks chronological?
- Which test supports "significantly", and what are the per-speaker WERs?
- Which values do Figs. 5 and 6 plot?
- Was any BASE sentence in the language-model training text?

## Appendix: literature search

**M03 emg-cross-session-recalibration** (published table, extended). Inclusion rule: surface-EMG speech decoders tested on a recording session or day not used for training (electrodes re-attached), classified by how the session shift is handled; same-session splits, cross-speaker transfer without a session test, non-EMG sensors and reviews excluded; versions once. Ledger counts (all years): slot-filled 1,526 unique studies; pattern match 41 unique studies. Filtered population at the target's time (prior = before 2010-07): 18 sEMG speech decoders after merging versions and checking the target's reference list (14 in the ledger, 4 known through citations; reviews, models and non-decoders excluded): within one recording 10, pooled multi-session random split 2, token split without named sessions 3, held-out re-attached session 1 (Maier-Hein et al. 2005, same group), unresolved 2 (Manabe and Zhang 2004, Jorgensen and Binsted 2005). Same-group priors: [[2]](#ref-2), [[3]](#ref-3), Jou et al. 2004 (throat-microphone MLLR). [concurrent]: 3 (Raugas et al. 2010, Sridhar et al. 2010, Janke et al. 2010b). Read: [[2]](#ref-2), [[3]](#ref-3), [[7]](#ref-7), [[6]](#ref-6), [[8]](#ref-8), [[9]](#ref-9); state of the art [[5]](#ref-5), [[4]](#ref-4). Known-item recall 1.0 (published).

**M04 overt-to-silent-transfer** (published table, extended). Inclusion rule: decoders trained only on overt speech and applied to silent speech without retraining, any signal; alignment-only use and reviews excluded; versions once. Ledger counts (all years): slot-filled 5,595 unique studies; pattern match 33 unique studies; confirmed 28. Before 2010-07: 3 confirmed, all sEMG and same group [[2]](#ref-2), [[10]](#ref-10), [[8]](#ref-8); 3 of 18 sEMG decoders. [concurrent]: Florescu et al. 2010 (ultrasound and video). Known-item recall 1.0. State of the art [[11]](#ref-11).

**M07 emg-recognition-grammar-and-language-model** (published table, extended). Inclusion rule: surface-EMG decoders scored with WER or CER, classified by the use-time linguistic constraint their full text names; versions once. Ledger counts (all years): slot-filled 119 unique studies; pattern match 64 unique studies; usual design n-gram LM, 21 (pattern match). At the target's time: 6 of the 18 prior sEMG decoders are WER-scored, all with a test-word list of 101 or 108 words (trigram Broadcast News LM named in 5); the 12 others use 5 to 65 classes or none; none exceeds 108 words. Read: [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8); state of the art [[4]](#ref-4), [[12]](#ref-12). Known-item recall 0.67 (published).

## References

Numbered by first citation. BibTeX in the same order and keys: [session-independent-emg-based-speech-recognition.bib](session-independent-emg-based-speech-recognition.bib).

1. <a id="ref-1"></a>Wand, M., Schultz, T. “Session-Independent EMG-Based Speech Recognition.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2011)*, 2011, 295-300. doi:[10.5220/0003169702950300](https://doi.org/10.5220/0003169702950300). [wiki: doi-10.5220-0003169702950300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003169702950300/article.md)
2. <a id="ref-2"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
3. <a id="ref-3"></a>Wand, M., Schultz, T. “Towards Speaker-Adaptive Speech Recognition Based on Surface Electromyography.” *Proc. BIOSIGNALS 2009, Porto*, 2009, 155-162. doi:[10.5220/0001549601550162](https://doi.org/10.5220/0001549601550162). [wiki: doi-10.5220-0001549601550162](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0001549601550162/article.md)
4. <a id="ref-4"></a>Wand, M., Schultz, T. “Towards Real-life Application of EMG-based Speech Recognition by using Unsupervised Adaptation.” *Proc. Interspeech 2014*, 2014, 1189-1193. doi:[10.21437/Interspeech.2014-301](https://doi.org/10.21437/Interspeech.2014-301). [later] [wiki: isca-wand14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand14_interspeech/article.md)
5. <a id="ref-5"></a>Wand, M., Schultz, T., Schmidhuber, J. “Domain-Adversarial Training for Session Independent EMG-based Speech Recognition.” *Proc. Interspeech 2018*, 2018. doi:[10.21437/Interspeech.2018-2318](https://doi.org/10.21437/Interspeech.2018-2318). [later] [wiki: isca-wand18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand18_interspeech/article.md)
6. <a id="ref-6"></a>Jou, S., Schultz, T., Walliczek, M., Kraft, F., Waibel, A. “Towards Continuous Speech Recognition Using Surface Electromyography.” *Proc. Interspeech 2006*, 2006, 573-576. doi:[10.21437/Interspeech.2006-212](https://doi.org/10.21437/Interspeech.2006-212). [wiki: isca-jou06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou06_interspeech/article.md)
7. <a id="ref-7"></a>Schultz, T., Wand, M. “Modeling Coarticulation in EMG-based Continuous Speech Recognition.” *Speech Communication*, 2010, 52(4), 341-353. doi:[10.1016/j.specom.2009.12.002](https://doi.org/10.1016/j.specom.2009.12.002). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/modeling-coarticulation-in-emg-based-continuous-speech-recognition) [wiki: doi-10.1016-j.specom.2009.12.002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.12.002/article.md)
8. <a id="ref-8"></a>Janke, M., Wand, M., Schultz, T. “A Spectral Mapping Method for EMG-based Recognition of Silent Speech.” *Proc. 1st International Workshop on Bio-inspired Human-Machine Interfaces and Healthcare Applications (B-INTERFACE 2010)*, 2010, 22-31. doi:[10.5220/0002814100220031](https://doi.org/10.5220/0002814100220031). [wiki: doi-10.5220-0002814100220031](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0002814100220031/article.md)
9. <a id="ref-9"></a>Raugas, M., Rangarajan Sridhar, V. K., Prasad, R., Natarajan, P. “Multi Resolution Discriminative Models for Subvocalic Speech Recognition.” *Proc. Interspeech 2010*, 2010, 2626-2629. doi:[10.21437/Interspeech.2010-382](https://doi.org/10.21437/Interspeech.2010-382). [concurrent] [wiki: isca-raugas10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10_interspeech/article.md)
10. <a id="ref-10"></a>Toth, A. R., Wand, M., Schultz, T. “Synthesizing Speech from Electromyography using Voice Transformation Techniques.” *Proc. Interspeech 2009*, 2009. doi:[10.21437/Interspeech.2009-229](https://doi.org/10.21437/Interspeech.2009-229). [wiki: isca-toth09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth09_interspeech/article.md)
11. <a id="ref-11"></a>Gaddy, D., Klein, D. “Digital Voicing of Silent Speech.” *Proc. 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP)*, 2020, 5521-5530. doi:[10.18653/v1/2020.emnlp-main.445](https://doi.org/10.18653/v1/2020.emnlp-main.445). arXiv:[2010.02960](https://arxiv.org/abs/2010.02960). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/digital-voicing-of-silent-speech) [wiki: arxiv-2010.02960](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.02960/article.md) [wiki: doi-10.18653-v1-2020.emnlp-main.445](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2020.emnlp-main.445/article.md)
12. <a id="ref-12"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2403.05583](https://doi.org/10.48550/arXiv.2403.05583). arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [later] [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
