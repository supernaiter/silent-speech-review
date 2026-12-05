# Feasibility of decoding covert speech in ECoG with a Transformer trained on overt speech

Shuji Komeiji, Takumi Mitsuhashi, Yasushi Iimura, Hiroharu Suzuki, Hidenori Sugano, Koichi Shinoda, Toshihisa Tanaka. Scientific Reports, 2024. [doi:10.1038/s41598-024-62230-9](https://doi.org/10.1038/s41598-024-62230-9)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt and covert reading, 80 tracks | Cued production |  | ● Standard (Unchanged.) |
| M02 Teacher signal | MFCC target; covert from perception audio | Paired-audio target |  | ● Standard (js1-js3 use js4 audio.) |
| M03 Train / calibrate | Overt-trained model on covert trials | Imagined-only, of 28 | 17 of 8,995 | ● Standard (Transfer has priors.) |
| M04 Use-time act | 8 cued sentences, silent reading | Classification, of 65 | 38 of 8,995 | ● Standard (Eight-class closed set.) |
| M05 Sensing | ECoG, 24-72 electrodes | Clinical ECoG |  | ● Standard (Unchanged.) |
| M06 Decoding | Transformer seq2seq [@komeiji2022transformer] | Seq2seq lineage |  | ● Standard (Unchanged.) |
| M07 Runtime aids | None, greedy | None |  | ● Standard (Unchanged.) |
| M08 Output | 3 phrase tokens | Class label |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Prompt text, trigger timing | Prompt labels |  | ● Standard (Covert production unobserved.) |
| M12 Evaluation | 5-fold CV, shuffle control | Within-participant CV, of 9 | 5 of 8,995 | ● Standard (No analytic chance.) |
| M13 Hardware & limits | Offline, epilepsy monitoring | Offline |  | ● Standard (Unchanged.) |

</details>

## Verdict

The paper [[1]](#ref-1) applies an overt-trained ECoG decoder to covert trials (M03) and frames a closed covert task as sentence decoding (M04). Both are standard: overt-to-covert transfer has ECoG and sEEG priors [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), and eight sentences are a closed set. The main claim rests on token error rates (TER) of 46.3% and 46.6%, a few points under the 50% of guessing (inference), equated through a test printed as p = 2.9. Overt and covert trials show the same highlighted text, so reading responses are an uncontrolled route for the transfer. Sixteen participants are a strength; the protocol (M12) lacks analytic chance, fold rules and a session split.

## Against the field, component by component

### M03 Training: overt-trained model on covert trials

**Usual approach:** Of 28 imagined-speech decoders with an overt condition before 2023-08, 17 decode imagined trials only, 5 apply an overt-trained model and 5 add overt data to training (pattern match, Appendix). It does so with 16 participants, against 7 [[2]](#ref-2), [[4]](#ref-4) and 1 [[3]](#ref-3).

**State of the art:** In 2025, a decoder trained only on attempted speech decoded inner speech above chance in every participant, offline on 50 words [[5]](#ref-5) [later] (intracortical, paralysed participants).

Proix et al. had argued that transfer to imagined speech "might prove difficult" [[6]](#ref-6). Martin et al.'s overt-trained reconstruction of covert reading beat rest (p < 0.005), but rest shows no text [[2]](#ref-2); Angrick et al. found even audible reconstructions not intelligible [[3]](#ref-3). The paper does not cite Soroush et al., whose overt-trained sEEG speech-activity detectors stayed at chance on imagined trials [[4]](#ref-4). Lee et al. [[7]](#ref-7) read "comparable" transfer from a non-significant test (scalp EEG, five-word accuracy 26.8% against 30.5%, p = 0.0983). Transfer keeps 3.6 of the 19.8 points that overt testing gains over shuffle, 18% (inference). Verdict: standard.

### M04 Use-time action: covert reading of eight cued sentences

**Usual approach:** Of 65 imagined-speech decoders before 2023-08, 38 report classification (17 name a closed item set) and 13 synthesis or reconstruction; none decodes imagined sentences to text and 16 match neither (pattern match, Appendix). The nearest prior classifies five imagined phrases from MEG [[8]](#ref-8). The target's 2 × 2 × 2 phrase choices (Fig. 1b) make an eight-class closed set: the framing is new, the task is not.

**State of the art:** In 2025, online inner-speech decoding reached 14% to 33% WER on 50 words (3 participants) and 26% to 54% on 125,000 (2) [[5]](#ref-5) [later] (intracortical, paralysed participants, n-gram language model, attempted-speech training plus up to 1 hour of inner speech).

Covert production is not observed: labels are the prompt, segments are cut by the display trigger (Methods, Fig. 1a), and each covert trial follows hearing and saying the same sentence. The authors concede the karaoke labelling (Discussion). Verdict: standard.

### M12 Evaluation: test partition and chance

**Usual approach:** Of 9 intracranial covert-speech decoders before 2023-08, 5 use within-participant cross-validation, 3 test online and 1 applies an overt-trained model to covert trials of the same session [[2]](#ref-2), the design of the target's Overt→Covert test; none holds out a session or participant (pattern match, Appendix).

**State of the art:** In 2025, inner speech was decoded online on sentences outside the same-session training blocks [[5]](#ref-5) [later] (intracortical, 50 words). The prior online design classified eight internal-speech items against 12.5% chance, one participant in the 2022 preprint [[9]](#ref-9).

The only floor here is a shuffled-ECoG model (Results); two candidates per phrase put guessing near 50% TER (inference). The margin over shuffle is 3.6 points overt-to-covert and 4.1 covert-to-covert, 7% to 8% relative (inference). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt and covert reading, 80 tracks | Cued production | – | standard |
| M02 Training-only supervision | MFCC target; covert from perception audio | Paired-audio target | – | standard |
| M03 Training and adaptation | Overt-trained model on covert trials | Imagined-only, of 28 (pattern match 17) | [[5]](#ref-5) (2025): above chance from attempted speech | standard |
| M04 Use-time action | 8 cued sentences, silent reading | Classification, of 65 (pattern match 38) | [[5]](#ref-5) (2025): 14-33% WER, 50 words | standard |
| M05 Sensors | ECoG, 24-72 electrodes | Clinical ECoG | – | standard |
| M06 Processing and decoding | Transformer seq2seq [[10]](#ref-10) | Seq2seq lineage | – | standard |
| M07 Lexicon and LM | None, greedy | None | – | standard |
| M08 Output | 3 phrase tokens | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Prompt text, trigger timing | Prompt labels | – | standard |
| M12 Evaluation | 5-fold CV, shuffle control | Within-participant CV, of 9 (pattern match 5) | [[5]](#ref-5) (2025): online, unseen sentences | standard |
| M13 Device and cost | Offline, epilepsy monitoring | Offline | – | standard |

## Where the claims outrun the evidence

- “Overt models” can decode text from covert speech (Discussion) rests on 46.3% against 49.9% for shuffle (p = 0.0014, Fig. 2b).
- Equality of 46.3% and 46.6% (d = 0.07) is inferred from non-significance, with no equivalence test; the printed p = 2.9 is six times the uncorrected 0.49 (inference), so six comparisons were corrected (Methods), not ten (Fig. 2).
- The Methods announce three in-sample patterns, list two, and Covert→Overt is not reported (§Evaluation items).
- The same text at 5 characters/s, cut by the same trigger, lets an overt-trained model transfer through reading responses (inference). Neither this paper nor Martin et al. [[2]](#ref-2) has a viewing-only control; the authors tie js14's occipital saliency, one of two exceptions among 16, to reading (Discussion).
- Results say the Transformer "outperformed the BLSTM in all cases" but not significantly on covert tests (p = 0.068 and 0.11, Fig. 2); the Discussion's "superior performance for all three types of speech" ignores this.

## What the field needs next

- M12: track-grouped folds, a held-out session and the analytic floor.
- M04: viewing-only and auditory-cued covert controls, to separate reading from covert speech.
- M03: an equivalence test, and joint overt and covert training as in [[5]](#ref-5).

## Questions for the authors

- Folds are unspecified (§Evaluation method): were a track's three segments kept in one fold, so drift is not scored as transfer?
- Were the recorded electrooculograms compared across conditions or regressed out, and does transfer survive?
- What is the corrected p for overt-to-covert against covert-to-covert?
- Do results hold without js1 to js3, whose MFCC targets came from js4's audio?

## Appendix: literature search

Setting for all topics: decoders of imagined, covert or inner speech from human neural recordings; target first public 2024-02 (bioRxiv), so prior = first public before 2023-08 and [concurrent] = 2023-08 to 2024-08. M12 narrows the same setting to intracranial recordings. Same-group work: 2 prior, both overt (Komeiji 2022 [[10]](#ref-10), Shigemi 2023, ICASSP); 1 [concurrent], imagined-speech synthesis (bioRxiv 2024-08).

**M03 overt-to-imagined-neural-transfer.** Inclusion rule: imagined-speech decoders (scalp EEG, MEG, ECoG, sEEG, intracortical) in studies that also record an overt condition; design compared: how overt data enter the imagined decoder; reviews, theses, datasets without a decoder, perception-only and speaker-identification studies excluded; attempted speech by paralysed users is not overt speech; versions once. Boundary: the published M04 overt-to-silent-transfer table counts any signal, mostly EMG, video and ultrasound silent articulation; its neural imagined-speech priors (Martin 2014, Soroush 2022, Lee 2022) are all here, and the training-data choice is M03. Ledger counts: slot-filled 1526, pattern match 328 (unique studies). Population: the published prior screen (20 unique, before 2022-07) plus 7 from a full-text screen of 83 prior candidates naming an overt condition, plus Rekrut et al. named by citation [[11]](#ref-11); 28 dated prior, 6 date-unresolved records not counted. Designs (pattern match): imagined trials only 17 (Proix et al. train per condition), overt-trained model applied to imagined trials 5 (Rekrut included), overt data in imagined training 5, other cross-decoding 1. Known-item recall 0.4 (10 of 25 seeds); 14 of the 15 misses fall outside the rule and the other is a version of an included study (published table: 1.0, 4 seeds).

**M04 inner-speech-sentence-decoding.** Inclusion rule: decoders of imagined, covert or inner speech from neural recordings; design compared: the use-time output (classification, synthesis or reconstruction, imagined-sentence-to-text, word or token error rate); reviews, ethics papers, theses, EMG, fNIRS and fMRI, overt, perceived, read-text or attempted-speech decoders excluded record by record; versions once. Ledger counts: slot-filled 5595, pattern match 1053 (unique studies). Population: 105 pattern-matched prior records screened, 65 decoders kept, 34 excluded, 6 merged; date-unresolved records not counted. Designs (pattern match): classification 38, synthesis or reconstruction 13, both 2, neither 16, imagined sentence to text 0. The published WER pattern's 5 records (2024-04 cutoff) hold no neural inner-speech WER before 2023-08. Known-item recall 1.0 (published table).

**M12 intracranial-imagined-speech-test-partition.** Inclusion rule: human ECoG, sEEG or intracortical decoders of imagined, covert or inner speech; design compared: test partition and chance reference; attempted speech, overt-only decoders, reviews and theses excluded; versions once. Ledger counts: slot-filled 6960, pattern match 89 (unique studies). Population: 75 prior intracranial candidates screened, 8 included (Leuthardt et al. 2011 merged with its author manuscript), Wandelt et al. (medRxiv 2022-11) added from a published table; 9 unique. Designs (pattern match): within-participant cross-validation 5, overt-trained model on same-session covert trials 1, online 3, held-out session 0, held-out participant 0. Known-item recall 1.0 (published table).

Papers read: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[7]](#ref-7), [[6]](#ref-6), [[8]](#ref-8), [[5]](#ref-5) [later] in the cited passages; [[12]](#ref-12) and [[9]](#ref-9) in Results.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Komeiji, S., Mitsuhashi, T., Iimura, Y., Suzuki, H., Sugano, H., Shinoda, K., et al. “Feasibility of decoding covert speech in ECoG with a Transformer trained on overt speech.” *Scientific Reports*, 2024, 14(1), 11491. doi:[10.1038/s41598-024-62230-9](https://doi.org/10.1038/s41598-024-62230-9). Target. Version of record read; first public as bioRxiv preprint 10.1101/2024.02.05.578911 (2024-02-06). [wiki: pmc-11106343-coverttransf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11106343-coverttransf/article.md) [wiki: doi-10.1038-s41598-024-62230-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-024-62230-9/article.md) [wiki: doi-10.1101-2024.02.05.578911](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.02.05.578911/article.md) [wiki: doi-10.21203-rs.3.rs-3927907-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-3927907-v1/article.md) [wiki: pmc-11106343-covert](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11106343-covert/article.md) [wiki: pmc-11106343-ecogtransformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11106343-ecogtransformer/article.md)
2. <a id="ref-2"></a>Martin, S., Brunner, P., Holdgraf, C., Heinze, H., Crone, N. E., Rieger, J., et al. “Decoding spectrotemporal features of overt and covert speech from the human cortex.” *Frontiers in Neuroengineering*, 2014, 7, 14. doi:[10.3389/fneng.2014.00014](https://doi.org/10.3389/fneng.2014.00014). Prior; deciding prior for M03 and M04. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spectrotemporal-features-of-overt-and-covert-speech-from-the-human-cortex) [wiki: doi-10.3389-fneng.2014.00014](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fneng.2014.00014/article.md) [wiki: pmc-4034498-overtcovert](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4034498-overtcovert/article.md) [wiki: pmc-4034498-spectemp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4034498-spectemp/article.md)
3. <a id="ref-3"></a>Angrick, M., Ottenhoff, M. C., Diener, L., Ivucic, D., Ivucic, G., Goulis, S., et al. “Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity.” *Communications Biology*, 2021, 4(1), 1055. doi:[10.1038/s42003-021-02578-0](https://doi.org/10.1038/s42003-021-02578-0). Prior; deciding prior for M03. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi) [wiki: doi-10.1038-s42003-021-02578-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-021-02578-0/article.md) [wiki: pmc-8460739-realtimesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8460739-realtimesynth/article.md)
4. <a id="ref-4"></a>Soroush, P. Z., Herff, C., Ries, S. K., Shih, J. J., Schultz, T., Krusienski, D. J. “The Nested Hierarchy of Overt, Mouthed, and Imagined Speech Activity Evident in Intracranial Recordings.” *bioRxiv*, 2022. doi:[10.1101/2022.08.04.502829](https://doi.org/10.1101/2022.08.04.502829). Prior; deciding prior for M03 (bioRxiv v1, 2022-08-06); journal version NeuroImage 269:119913 (2023), doi:10.1016/j.neuroimage.2023.119913. [wiki: doi-10.1101-2022.08.04.502829](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.08.04.502829/article.md)
5. <a id="ref-5"></a>Kunz, E. M., Abramovich Krasa, B., Kamdar, F., Avansino, D. T., Hahn, N., Yoon, S., et al. “Inner speech in motor cortex and implications for speech neuroprostheses.” *Cell*, 2025, 188(17), 4658-4673.e17. doi:[10.1016/j.cell.2025.06.015](https://doi.org/10.1016/j.cell.2025.06.015). Later; first public as bioRxiv 10.1101/2024.10.04.616375 (2024-10). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inner-speech-in-motor-cortex-and-implications-for-speech-neuroprostheses) [wiki: doi-10.1016-j.cell.2025.06.015](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.cell.2025.06.015/article.md) [wiki: cell-40816265-innersp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cell-40816265-innersp/article.md) [wiki: pmc-12360486-inner-motor](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-inner-motor/article.md) [wiki: pmc-12360486-innercell](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-innercell/article.md) [wiki: pmc-12360486-innermtrcx](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-innermtrcx/article.md)
6. <a id="ref-6"></a>Proix, T., Delgado Saa, J., Christen, A., Martin, S., Pasley, B. N., Knight, R. T., et al. “Imagined speech can be decoded from low- and cross-frequency intracranial EEG features.” *Nature Communications*, 2022, 13(1), 48. doi:[10.1038/s41467-021-27725-3](https://doi.org/10.1038/s41467-021-27725-3). Prior; first public as bioRxiv 10.1101/2021.01.26.428315. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/imagined-speech-can-be-decoded-from-low-and-cross-frequency-intracranial-eeg-features) [wiki: doi-10.1038-s41467-021-27725-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-021-27725-3/article.md) [wiki: pmc-8748882-cfc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8748882-cfc/article.md) [wiki: pmc-8748882-imaginedecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8748882-imaginedecog/article.md) [wiki: pmc-8748882-lcf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8748882-lcf/article.md) [wiki: doi-10.1101-2021.01.26.428315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2021.01.26.428315/article.md)
7. <a id="ref-7"></a>Lee, S., Lee, Y., Kim, S., Ko, B., Lee, S. “Towards Neural Decoding of Imagined Speech based on Spoken Speech.” *arXiv preprint*, 2022. arXiv:[2212.02047](https://arxiv.org/abs/2212.02047). Prior; EEG spoken-to-imagined transfer. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-neural-decoding-of-imagined-speech-based-on-spoken-speech) [wiki: arxiv-2212.02047](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.02047/article.md)
8. <a id="ref-8"></a>Dash, D., Ferrari, P., Wang, J. “Decoding Imagined and Spoken Phrases From Non-invasive Neural (MEG) Signals.” *Frontiers in Neuroscience*, 2020, 14, 290. doi:[10.3389/fnins.2020.00290](https://doi.org/10.3389/fnins.2020.00290). Prior; nearest closed-set imagined-phrase prior for M04 (MEG, five phrases). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-and-spoken-phrases-from-non-invasive-neural-meg-signals) [wiki: doi-10.3389-fnins.2020.00290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2020.00290/article.md)
9. <a id="ref-9"></a>Wandelt, S. K., Bjånes, D. A., Pejsa, K., Lee, B., Liu, C., Andersen, R. A. “Representation of internal speech by single neurons in human supramarginal gyrus.” *Nature Human Behaviour*, 2024, 8(6), 1136-1149. doi:[10.1038/s41562-024-01867-y](https://doi.org/10.1038/s41562-024-01867-y). Prior by its medRxiv preprint 10.1101/2022.11.02.22281775 (2022-11, one participant); the two-participant journal version is 2024-05. [wiki: doi-10.1038-s41562-024-01867-y](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41562-024-01867-y/article.md) [wiki: pmc-11199147-internalsmg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11199147-internalsmg/article.md)
10. <a id="ref-10"></a>Komeiji, S., Shigemi, K., Mitsuhashi, T., Iimura, Y., Suzuki, H., Sugano, H., et al. “Transformer-Based Estimation of Spoken Sentences Using Electrocorticography.” *ICASSP 2022 - 2022 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 1311-1315. doi:[10.1109/ICASSP43922.2022.9747443](https://doi.org/10.1109/ICASSP43922.2022.9747443). Prior; same group, overt-speech Transformer ECoG decoder (named by citation, ref. 20 of the target).
11. <a id="ref-11"></a>Rekrut, M., Selim, A. M., Krüger, A. “Improving Silent Speech BCI Training Procedures Through Transfer from Overt to Silent Speech.” *2022 IEEE International Conference on Systems, Man, and Cybernetics (SMC)*, 2022, 2650-2656. doi:[10.1109/SMC53654.2022.9945447](https://doi.org/10.1109/SMC53654.2022.9945447). Prior; scalp-EEG overt-to-silent transfer, named by citation in the published review of Lee et al. 2022; not in the ledger.
12. <a id="ref-12"></a>Martin, S., Brunner, P., Iturrate, I., Millán, J. d. R., Schalk, G., Knight, R. T., et al. “Word pair classification during imagined speech using direct brain recordings.” *Scientific Reports*, 2016, 6(1), 25803. doi:[10.1038/srep25803](https://doi.org/10.1038/srep25803). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/word-pair-classification-during-imagined-speech-using-direct-brain-recordings) [wiki: doi-10.1038-srep25803](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-srep25803/article.md) [wiki: pmc-4863149-ecog-word-pairs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4863149-ecog-word-pairs/article.md) [wiki: pmc-4863149-wordpair](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4863149-wordpair/article.md) [wiki: pmc-pmc4863149](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc4863149/article.md)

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
- [`components/M03/overt-to-imagined-neural-transfer.csv`](../../components/M03/overt-to-imagined-neural-transfer.csv): M03 topic "overt-to-imagined-neural-transfer", every candidate paper with its decision (1526 slot-filled, 328 pattern match, usual design in 13, 4 read in full)
- [`components/M04/inner-speech-sentence-decoding.csv`](../../components/M04/inner-speech-sentence-decoding.csv): M04 topic "inner-speech-sentence-decoding", every candidate paper with its decision (5595 slot-filled, 1053 pattern match, usual design in 69, 6 read in full)
- [`components/M12/intracranial-imagined-speech-test-partition.csv`](../../components/M12/intracranial-imagined-speech-test-partition.csv): M12 topic "intracranial-imagined-speech-test-partition", every candidate paper with its decision (6960 slot-filled, 89 pattern match, usual design in 3, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores (M07) and cross-language pretraining (M03) are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding (M06) and autoencoder guidance (M02) are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [An Accurate and Rapidly Calibrating Speech Neuroprosthesis](../an-accurate-and-rapidly-calibrating-speech-neuroprosthesis/) (2024). Reaches 2.5% online large-vocabulary WER and 248 h of home use in one participant; rapid calibration is a cross-study claim and the 97.5% conversation accuracy matches the Copy Task figure.
- [Decoding Imagined Speech from EEG Data: A Hybrid Deep Learning Approach to Capturing Spatial and Temporal Features](../decoding-imagined-speech-from-eeg-data-a-hybrid-deep-learning-approach/) (2024). 3D-CNN plus LSTM on topographic maps (M06) is standard; five-class 44.7% trails earlier Track 3 work (48.10%, 82.6%); one 80/20 split, no validation or chance (M12, behind).
- [Online speech synthesis using a chronically implanted brain–computer interface in an individual with ALS](../online-speech-synthesis-using-a-chronically-implanted-brain-computer-interface-in-an-individual-with/) (2024). Closed-loop word synthesis (M06) from a chronic ECoG implant in ALS (M13) holds on six keywords at 80% listener accuracy; standard designs, one participant, stability untested.
- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG (M06) is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
