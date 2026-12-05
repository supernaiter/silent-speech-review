# Feasibility of decoding covert speech in ECoG with a Transformer trained on overt speech

Shuji Komeiji, Takumi Mitsuhashi, Yasushi Iimura, Hiroharu Suzuki, Hidenori Sugano, Koichi Shinoda, Toshihisa Tanaka. Scientific Reports, 2024. [doi:10.1038/s41598-024-62230-9](https://doi.org/10.1038/s41598-024-62230-9)

## Verdict

The paper [[1]](#ref-1) applies an overt-trained ECoG decoder to covert trials (M03) and frames a closed covert task as sentence decoding (M04). Both are standard: overt-to-covert transfer was run before in ECoG and sEEG [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), and eight sentences from three binary phrase slots are a closed set. The main claim rests on token error rates (TER) of 46.3% and 46.6%, a few points under the 50% of guessing (inference), equated through a test printed as p = 2.9. Overt and covert trials show the same highlighted text, so reading responses are an uncontrolled route for the transfer. Sixteen participants are a strength; the protocol (M12) lacks analytic chance, fold construction and a session split.

## Against the field, component by component

### M03 Training: overt-trained model on covert trials

**Usual approach:** Of 27 imagined-speech decoders with an overt condition before 2023-08, 16 decode imagined trials only; 5 apply an overt-trained model and 5 add overt data to training (pattern match, Appendix). The paper takes the minority transfer design with 16 participants, against 7 [[2]](#ref-2), [[4]](#ref-4) and 1 [[3]](#ref-3).

**State of the art:** In 2025, a decoder trained only on attempted speech decoded inner speech above chance in every participant [[5]](#ref-5) [later] (intracortical, paralysed participants, n-gram language model). The target decodes six phrase tokens 3.6 TER points under its shuffled control (inference): the gap is in vocabulary and task, with signal and population also differing.

Martin et al. beat a resting control with overt-trained reconstruction of covert reading (p < 0.005) [[2]](#ref-2); Angrick et al.'s imagined synthesis was unintelligible [[3]](#ref-3). The paper does not cite Soroush et al., whose overt-trained sEEG models did not exceed chance on imagined trials [[4]](#ref-4), and Lee et al. [[6]](#ref-6) also read "comparable" transfer from a non-significant test (26.8% against 30.5%, p = 0.0983). Transfer keeps 3.6 of the 19.8 points that overt testing gains over shuffle, 18% (inference). Verdict: standard.

### M04 Use-time action: covert reading of eight cued sentences

**Usual approach:** Of 105 inner-speech decoders before 2023-08, 30 name closed-set classification and 21 synthesis or reconstruction; none names imagined-sentence-to-text decoding (pattern match, Appendix), the nearest being covert-reading reconstruction [[2]](#ref-2) and imagined-sentence activity detection [[4]](#ref-4). The target's 2 × 2 × 2 phrase choices (Fig. 1b) make an eight-class closed set: the framing is new, the task is not.

**State of the art:** Online inner-speech decoding reached 14% to 33% WER on 50 words and 26% to 54% on 125,000 in 2025 [[5]](#ref-5) [later].

Covert production is not observed: labels are the prompt, segments are cut by the display trigger (Methods, Fig. 1a), correctness is self-judged by keyboard, and each covert trial follows hearing and saying the same sentence. Verdict: standard.

### M12 Evaluation: test partition and chance

**Usual approach:** Of 10 intracranial covert-speech decoders before 2023-08, 6 use within-participant cross-validation and 4 test online; none holds out a session offline (pattern match, Appendix). Fivefold CV over 80 trials is the majority design.

**State of the art:** Wandelt et al. tested internal speech online against a stated 12.5% chance, 79% and 23% in two participants (2024 journal version) [[7]](#ref-7); Martin et al. reported 57.7% against 50% for imagined word pairs [[8]](#ref-8).

The only floor here is a shuffled-ECoG model (Results); two candidates per phrase put guessing near 50% TER (inference). Margins of 3.6 points overt-to-covert and 4.1 covert-to-covert (inference) are below Martin et al.'s 7.7, both being binary decisions at 50% chance. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt and covert reading, 80 tracks | Cued production | – | standard |
| M02 Training-only supervision | MFCC target; covert from perception audio | Paired-audio target | – | standard |
| M03 Training and adaptation | Overt-trained model on covert trials | Imagined-only, of 27 (pattern match 16) | [[5]](#ref-5) (2025): above chance from attempted speech | standard |
| M04 Use-time action | 8 cued sentences, silent reading | Closed-set, of 105 (pattern match 30) | [[5]](#ref-5) (2025): 14-33% WER, 50 words | standard |
| M05 Sensors | ECoG, 24-72 electrodes | Clinical ECoG | – | standard |
| M06 Processing and decoding | Transformer seq2seq [[9]](#ref-9) | Seq2seq lineage | – | standard |
| M07 Lexicon and LM | None, greedy | None | – | standard |
| M08 Output | 3 phrase tokens | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Prompt text, trigger timing | Prompt labels | – | standard |
| M12 Evaluation | 5-fold CV, shuffle control | Within-participant CV, of 10 (pattern match 6) | [[5]](#ref-5) (2025): online, unseen sentences | standard |
| M13 Device and cost | Offline, epilepsy monitoring | Offline | – | standard |

## Where the claims outrun the evidence

- "Overt models can decode text from covert speech" (Discussion) rests on 46.3% against 49.9% for shuffle (p = 0.0014, d = 1.34, Fig. 2b), 7% relative (inference).
- Equality of 46.3% and 46.6% (d = 0.07) is inferred from non-significance; Results and Table S1 print p = 2.9 (uncorrected 0.49), with no equivalence test. The correction family is six (Methods) or ten (Fig. 2 caption).
- The same text at 5 characters/s, cut by the same trigger, lets an overt-trained model transfer through reading responses (inference); js14's saliency is occipital (Results). Unlike Martin et al. [[2]](#ref-2), there is no rest or viewing-only control.
- Folds are unspecified (§Evaluation method); if a track's overt segment trains while its covert partner, recorded seconds later, tests, slow drift scores as transfer (inference).
- "The Transformer model outperformed the BLSTM in all cases" (Discussion) is significant only overt-to-overt (covert test p = 0.068 and 0.11; Fig. 2); the Abstract's gain from more overt speech is untested.

## What the field needs next

- M12: folds grouped by track, a held-out session, the analytic floor and eight-class confusion matrices.
- M04: a viewing-only control and auditory-cued covert trials, to separate reading from covert speech.
- M03: an equivalence test, and joint overt and covert training as in [[5]](#ref-5).
- M04: hold out phrase combinations to test compositional decoding.

## Questions for the authors

- Were a track's three segments kept in one fold?
- What is the corrected p for overt-to-covert against covert-to-covert?
- What is the TER spread across the ten networks per fold?
- Were covert trials checked for vocalisation?
- Was z-scoring per segment or from training folds?
- Do results hold without js1 to js3, whose MFCC targets came from js4's audio?

## Appendix: literature search

Setting for all topics: decoders of imagined, covert or inner speech from human neural recordings; target first public 2024-02 (bioRxiv), so prior = first public before 2023-08 and [concurrent] = 2023-08 to 2024-08. M12 narrows the same setting to intracranial recordings, the access the target is tested against.

**M03 overt-to-imagined-neural-transfer.** Inclusion rule: imagined-speech decoders (scalp EEG, MEG, ECoG, sEEG, intracortical) in studies that also record an overt condition; design compared: how overt data enter the imagined decoder; reviews, theses, datasets without a decoder, perception-only and speaker-identification studies excluded; attempted speech by paralysed users is not overt speech; versions once. Ledger counts: slot-filled 1526, pattern match 328 (unique studies). Population: the published prior screen (20 unique, before 2022-07) plus 7 added from a full-text screen of 83 prior candidates naming an overt condition; 27 unique, 6 date unresolved. Designs (pattern match): imagined trials only 16, overt-trained model applied to imagined trials 5, overt data in imagined training 5, other cross-decoding 1. Read in full: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[6]](#ref-6), [[10]](#ref-10), [[5]](#ref-5) [later]. Known-item recall 1.0.

**M04 inner-speech-sentence-decoding.** Inclusion rule: decoders of imagined, covert or inner speech from neural recordings; design compared: the use-time output (closed-set classification, synthesis or reconstruction, imagined-sentence-to-text decoding, word or token error rate); full-text pattern counts with the reference list removed (upper bounds); reviews, theses, datasets and untitled records removed; versions once. Ledger counts: slot-filled 5595, pattern match 1053 (unique studies). Population: 105 unique prior studies; 47 records date unresolved. Designs (pattern match): closed-set classification 30, synthesis or reconstruction 21, imagined sentence to text 0, word or token error rate 0. Read in full: [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5) [later]. Known-item recall 1.0.

**M12 intracranial-imagined-speech-test-partition.** Inclusion rule: human ECoG, sEEG or intracortical decoders of imagined, covert or inner speech; design compared: test partition (within-participant cross-validation, held-out session or day, held-out participant, online closed loop) and chance reference; attempted speech, overt-only decoders, reviews and theses excluded; versions once. Ledger counts: slot-filled 6960, pattern match 89 (unique studies). Population: 75 prior candidates with an intracranial term screened, 8 included, 2 added from published topic tables (an ECoG covert-phoneme BCI, 2011, and Wandelt et al., medRxiv 2022-11); 10 unique. Designs (pattern match): within-participant cross-validation 6, online closed loop 4, offline held-out session 0, held-out participant 0. Read in full: [[8]](#ref-8), [[10]](#ref-10), [[7]](#ref-7), [[3]](#ref-3). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [feasibility-of-decoding-covert-speech-in-ecog-with-a-transformer-trained-on-overt-speech.bib](feasibility-of-decoding-covert-speech-in-ecog-with-a-transformer-trained-on-overt-speech.bib).

1. <a id="ref-1"></a>Komeiji, S., Mitsuhashi, T., Iimura, Y., Suzuki, H., Sugano, H., Shinoda, K., et al. “Feasibility of decoding covert speech in ECoG with a Transformer trained on overt speech.” *Scientific Reports*, 2024, 14(1), 11491. doi:[10.1038/s41598-024-62230-9](https://doi.org/10.1038/s41598-024-62230-9). Target. Version of record read; first public as bioRxiv preprint 10.1101/2024.02.05.578911 (2024-02-06). [wiki: pmc-11106343-coverttransf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11106343-coverttransf/article.md) [wiki: doi-10.1038-s41598-024-62230-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-024-62230-9/article.md) [wiki: doi-10.1101-2024.02.05.578911](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.02.05.578911/article.md) [wiki: doi-10.21203-rs.3.rs-3927907-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-3927907-v1/article.md) [wiki: pmc-11106343-covert](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11106343-covert/article.md) [wiki: pmc-11106343-ecogtransformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11106343-ecogtransformer/article.md)
2. <a id="ref-2"></a>Martin, S., Brunner, P., Holdgraf, C., Heinze, H., Crone, N. E., Rieger, J., et al. “Decoding spectrotemporal features of overt and covert speech from the human cortex.” *Frontiers in Neuroengineering*, 2014, 7, 14. doi:[10.3389/fneng.2014.00014](https://doi.org/10.3389/fneng.2014.00014). Prior; deciding prior for M03 and M04. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spectrotemporal-features-of-overt-and-covert-speech-from-the-human-cortex) [wiki: doi-10.3389-fneng.2014.00014](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fneng.2014.00014/article.md) [wiki: pmc-4034498-overtcovert](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4034498-overtcovert/article.md) [wiki: pmc-4034498-spectemp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4034498-spectemp/article.md)
3. <a id="ref-3"></a>Angrick, M., Ottenhoff, M. C., Diener, L., Ivucic, D., Ivucic, G., Goulis, S., et al. “Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity.” *Communications Biology*, 2021, 4(1), 1055. doi:[10.1038/s42003-021-02578-0](https://doi.org/10.1038/s42003-021-02578-0). Prior; deciding prior for M03. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi) [wiki: doi-10.1038-s42003-021-02578-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-021-02578-0/article.md) [wiki: pmc-8460739-realtimesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8460739-realtimesynth/article.md)
4. <a id="ref-4"></a>Soroush, P. Z., Herff, C., Ries, S. K., Shih, J. J., Schultz, T., Krusienski, D. J. “The Nested Hierarchy of Overt, Mouthed, and Imagined Speech Activity Evident in Intracranial Recordings.” *bioRxiv*, 2022. doi:[10.1101/2022.08.04.502829](https://doi.org/10.1101/2022.08.04.502829). Prior; deciding prior for M03 (bioRxiv v1, 2022-08-06). [wiki: doi-10.1101-2022.08.04.502829](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.08.04.502829/article.md)
5. <a id="ref-5"></a>Kunz, E. M., Abramovich Krasa, B., Kamdar, F., Avansino, D. T., Hahn, N., Yoon, S., et al. “Inner speech in motor cortex and implications for speech neuroprostheses.” *Cell*, 2025, 188(17), 4658-4673.e17. doi:[10.1016/j.cell.2025.06.015](https://doi.org/10.1016/j.cell.2025.06.015). Later; first public as bioRxiv 10.1101/2024.10.04.616375 (2024-10). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inner-speech-in-motor-cortex-and-implications-for-speech-neuroprostheses) [wiki: doi-10.1016-j.cell.2025.06.015](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.cell.2025.06.015/article.md) [wiki: cell-40816265-innersp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cell-40816265-innersp/article.md) [wiki: pmc-12360486-inner-motor](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-inner-motor/article.md) [wiki: pmc-12360486-innercell](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-innercell/article.md) [wiki: pmc-12360486-innermtrcx](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-innermtrcx/article.md)
6. <a id="ref-6"></a>Lee, S., Lee, Y., Kim, S., Ko, B., Lee, S. “Towards Neural Decoding of Imagined Speech based on Spoken Speech.” *arXiv preprint*, 2022. arXiv:[2212.02047](https://arxiv.org/abs/2212.02047). Prior; EEG spoken-to-imagined transfer. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-neural-decoding-of-imagined-speech-based-on-spoken-speech) [wiki: arxiv-2212.02047](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.02047/article.md)
7. <a id="ref-7"></a>Wandelt, S. K., Bjånes, D. A., Pejsa, K., Lee, B., Liu, C., Andersen, R. A. “Representation of internal speech by single neurons in human supramarginal gyrus.” *Nature Human Behaviour*, 2024, 8(6), 1136-1149. doi:[10.1038/s41562-024-01867-y](https://doi.org/10.1038/s41562-024-01867-y). Prior by its medRxiv preprint 10.1101/2022.11.02.22281775 (2022-11, one participant); the two-participant journal version is 2024-05. [wiki: doi-10.1038-s41562-024-01867-y](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41562-024-01867-y/article.md) [wiki: pmc-11199147-internalsmg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11199147-internalsmg/article.md)
8. <a id="ref-8"></a>Martin, S., Brunner, P., Iturrate, I., Millán, J. d. R., Schalk, G., Knight, R. T., et al. “Word pair classification during imagined speech using direct brain recordings.” *Scientific Reports*, 2016, 6(1), 25803. doi:[10.1038/srep25803](https://doi.org/10.1038/srep25803). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/word-pair-classification-during-imagined-speech-using-direct-brain-recordings) [wiki: doi-10.1038-srep25803](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-srep25803/article.md) [wiki: pmc-4863149-ecog-word-pairs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4863149-ecog-word-pairs/article.md) [wiki: pmc-4863149-wordpair](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4863149-wordpair/article.md) [wiki: pmc-pmc4863149](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc4863149/article.md)
9. <a id="ref-9"></a>Komeiji, S., Shigemi, K., Mitsuhashi, T., Iimura, Y., Suzuki, H., Sugano, H., et al. “Transformer-Based Estimation of Spoken Sentences Using Electrocorticography.” *ICASSP 2022 - 2022 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 1311-1315. doi:[10.1109/ICASSP43922.2022.9747443](https://doi.org/10.1109/ICASSP43922.2022.9747443). Prior; same group, overt-speech Transformer ECoG decoder (named by citation, ref. 20 of the target).
10. <a id="ref-10"></a>Proix, T., Delgado Saa, J., Christen, A., Martin, S., Pasley, B. N., Knight, R. T., et al. “Imagined speech can be decoded from low- and cross-frequency intracranial EEG features.” *Nature Communications*, 2022, 13(1), 48. doi:[10.1038/s41467-021-27725-3](https://doi.org/10.1038/s41467-021-27725-3). Prior; first public as bioRxiv 10.1101/2021.01.26.428315. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/imagined-speech-can-be-decoded-from-low-and-cross-frequency-intracranial-eeg-features) [wiki: doi-10.1038-s41467-021-27725-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-021-27725-3/article.md) [wiki: pmc-8748882-cfc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8748882-cfc/article.md) [wiki: pmc-8748882-imaginedecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8748882-imaginedecog/article.md) [wiki: pmc-8748882-lcf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8748882-lcf/article.md) [wiki: doi-10.1101-2021.01.26.428315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2021.01.26.428315/article.md)
