# Inner speech in motor cortex and implications for speech neuroprostheses

Kunz, Abramovich Krasa, Kamdar, Avansino, Hahn, Yoon, Singh, Nason-Tomaszewski, Card, Jude, Jacques, Bechefsky, Iacobacci, Hochberg, Rubin, Williams, Brandman, Stavisky, AuYong, Pandarinath, Druckmann, Henderson, Willett. Cell 188(17), 4658–4673.e17 (2025). [doi:10.1016/j.cell.2025.06.015](https://doi.org/10.1016/j.cell.2025.06.015); preprint [doi:10.1101/2024.10.04.616375](https://doi.org/10.1101/2024.10.04.616375)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued inner speech plus earlier attempted speech | Cued imagined trials |  | ● Standard (Pooled; no inner-only control.) |
| M02 Teacher signal | Cued text as CTC phoneme targets | Cued labels |  | ● Standard (Unchanged.) |
| M03 Train / calibrate | Inner speech labelled as silence | Imagery-naive (authors) |  | ▲ Ahead (Offline; silence label 0 of 80 prior.) |
| M04 Use-time act | Inner-speech sentences online, 50 and 125k words | Closed-set classification, 69 of 125 | 69 of 125 | ▲ Ahead (Online sentences 0 of 125; 125k: two participants.) |
| M05 Sensing | Utah arrays, precentral gyrus | Arrays over speech motor cortex |  | ● Standard (Unchanged.) |
| M06 Decoding | GRU RNN with CTC | RNN-CTC decoders |  | ● Standard (Unchanged.) |
| M07 Runtime aids | n-gram WFST; rescoring for T15 only | n-gram LM |  | ● Standard (Differs across participants.) |
| M08 Output | Text | Text |  | ● Standard (Unchanged.) |
| M09 Confirmation | Inner-speech keyword unlock | Attempt detection, 9 of 79 | 9 of 79 | ● Standard (One participant, one session.) |
| M10 Correction | None | None in cued tests |  | – Not applicable (Cued evaluation.) |
| M11 Eval reference | Cued sentence text | Cued prompt |  | ● Standard (Unchanged.) |
| M12 Evaluation | Aggregate WER, bootstrap CI, shuffled chance | Online WER with chance |  | ● Standard (T15 retrained during evaluation.) |
| M13 Hardware & limits | Percutaneous BrainGate2 | Percutaneous systems |  | ● Standard (Unchanged.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the use-time action (M04: inner-speech sentences online), training (M03: inner speech labelled as silence) and an operation request (M09: a keyword unlock). M04 is ahead: none of 125 pattern-matched prior decoder studies decodes inner speech into sentences online (Appendix), and the closest stop at eight items [[2]](#ref-2), unintelligible synthesis [[3]](#ref-3) or offline fMRI [[4]](#ref-4); it repeats in three participants at 50 words, in two at 125,000. It trails attempted speech: 26–54% WER at 125,000 words against 9.8% WER on day two and 2.5% by session 15 for attempted speech in the same group's ALS participant [[5]](#ref-5). M03 is ahead, offline; M09 is standard (one participant, one session, a 2019 idea [[6]](#ref-6)). Retraining during evaluation and rescoring differed by participant; effort and speed claims rest on participant reports.

## Against the field, component by component

### M04 Use-time action: inner-speech sentences online

**Usual approach:** Imagined-speech decoders classify a closed set: 69 of 125 pattern-matched prior decoder studies name closed-set classification and 5 a word error rate (before 2024-04, Appendix). The paper reuses the attempted-speech RNN–CTC–n-gram pipeline [[7]](#ref-7): 24%, 14% and 33% WER at 50 words (T12, T15, T16), 26–54% at 125,000 words (T15, T16).

**State of the art:** [later] The same recordings decoded offline with a pretrained transformer reach 16.39% (T12) and 13.61% (T15) WER at 50 words [[8]](#ref-8) (arXiv 2025), on a validation half used for model selection.

Deciding priors: eight items online, a one-participant preprint in 2022 and 79% and 23% in two participants (chance 12.5%) in the [concurrent] journal version [[2]](#ref-2); unintelligible real-time synthesis [[3]](#ref-3); imagined stories decoded offline in fMRI [[4]](#ref-4); online spelling from silent attempts, not inner speech [[9]](#ref-9). Ahead, as the authors' preprint claimed. Their offline test shows the cost: attempted speech decoded better for T15 and T16, on par for T12 (Fig. 3E).

### M03 Training: inner speech labelled as silence

**Usual approach:** Decoders are trained on the target mode only, the imagery-naive training the authors attribute to current BCIs (Results). Alternatives sit outside the decoder: 16 of 80 prior studies name a rest class and 8 an overt-versus-imagined classifier (Appendix), such as offline task discrimination in 4 ECoG patients [[10]](#ref-10), per-mode detectors in 7 sEEG participants [[11]](#ref-11) and real-time separation of perception from production [[12]](#ref-12).

**State of the art:** None of the 80 prior studies labels a non-target mode as silence, and across all years only this paper's two versions do (Appendix); its offline result, public since 2024 (10 seeds, three participants, 30 test sentences each), is the only reference.

Ahead, offline: the closest prior gives perception its own class, without imagined speech [[12]](#ref-12); the authors concede it is untested online (Results). Fig. 3E shows the need: attempted-speech decoders read inner speech above chance.

### M09 Operation request: inner-speech keyword unlock

**Usual approach:** Closed-loop intracranial speech BCIs cue trials or detect attempts: 9 of 79 prior studies name attempt detection and none gates output with its own keyword (before 2025-02, Appendix); a silent attempt started an online speller, a hand attempt ended it [[9]](#ref-9). The paper suppresses output until the language model detects "chittychittybangbang".

**State of the art:** A neural wake word was proposed from offline ECoG of overt syllables in 2019 (5 detections, 2 false positives in 60 utterances) [[6]](#ref-6); three decoded enter commands unlocked control in 2023 [[13]](#ref-13); the paper's 98.75% (95% CI 93.23–99.97%) is the only online inner-speech keyword figure among the 79 (Appendix).

It rests on 80 trials in T12 in one session, with 43.45% WER on unlocked trials: standard, as the mechanism is prior and unrepeated (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued inner speech plus earlier attempted speech | Cued imagined trials | – | standard |
| M02 Training-only supervision | Cued text as CTC phoneme targets | Cued labels | – | standard |
| M03 Training and adaptation | Inner speech labelled as silence | Imagery-naive (authors) | This paper (preprint 2024), offline | ahead |
| M04 Use-time action | Inner-speech sentences online, 50 and 125k words | Closed-set classification, 69 of 125 (69) | [later] offline, same data: 16.39% / 13.61% WER [[8]](#ref-8) | ahead |
| M05 Sensors | Utah arrays, precentral gyrus | Arrays over speech motor cortex | – | standard |
| M06 Processing and decoding | GRU RNN with CTC | RNN-CTC decoders | – | standard |
| M07 Lexicon and LM | n-gram WFST; rescoring for T15 only | n-gram LM | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | Inner-speech keyword unlock | Attempt detection, 9 of 79 (9) | This paper, online: 98.75%, 80 trials | standard |
| M10 Correction | None | None in cued tests | – | not applicable |
| M11 Reference construction | Cued sentence text | Cued prompt | – | standard |
| M12 Evaluation | Aggregate WER, bootstrap CI, shuffled chance | Online WER with chance | – | standard |
| M13 Device and cost | Percutaneous BrainGate2 | Percutaneous systems | – | standard |

## Where the claims outrun the evidence

- At 50 words only T15's decoder retrained through evaluation, at 125,000 words T15's and T16's did, and only T15 had rescoring (§STAR Methods): 14% against 24% and 33%, and the 26–54% range, mix participant and protocol.
- The 125,000-word range rests on 15, 29 and 25 sentences, sessions unmatched to its ends (§STAR Methods).
- Lower effort and normal speaking rates (§Discussion) rest on stated preference (§Results); no rate or effort scale is reported.
- The decoder is trained with attempted-speech data (§Results) and T15 mixed inner speech with imagined listening (§STAR Methods).
- Imagery-silenced training is tested on block-wise data after block-wise mean subtraction (§STAR Methods); on interleaved trials, where mean differences survive, it is untested<!--calc-->.
- The keyword language model makes keyword starts as likely as not, matching the test (§STAR Methods); false unlocks in free thought are unmeasured, and the authors call these safeguards "initial explorations" (§Limitations).

## What the field needs next

- M04: inner versus attempted speech online in the same participants at 125,000 words, frozen decoders, one language model, words per minute and an effort scale.
- M03: imagery-silenced decoders in closed loop on interleaved trials, with false outputs per hour.
- M09: the keyword gate over hours of free use in several participants, with false unlocks per hour.

## Questions for the authors

- Which session gave 26% and which 54%, and what do T15's and T16's decoders reach frozen?
- What are the per-participant rates in Fig. 7B?

## Appendix: literature search

Setting: speech decoders of any signal type; the M09 population is limited to closed-loop intracranial speech decoders, which have a use-time output to gate. One filtered decoder population per topic: titles normalised and merged (versions once), reviews, theses and dataset papers removed, the two target versions excluded. First public: preprint 2024-10 for M03 and M04 (prior before 2024-04); the keyword gate and the 125,000-word sessions first appear in the journal version (2025-08; prior before 2025-02).

- M04 inner-speech-sentence-decoding. Inclusion rule: decoders whose ledger names imagined, inner, covert, internal or unspoken speech; compared by use-time output (closed-set classification, synthesis, offline language decoding, online sentence decoding). Ledger counts: 5,595 slot-filled; 1,053 pattern match (unique studies, all years); 377 after filtering. Prior (pattern match, 125, including decoders of other signals that mention imagined speech): closed-set classification 69, speech synthesis 41, online or real-time 64, intracranial 73, word error rate 5, both a word error rate and an online term 3 (an EEG binary imagined-speech BCI, an fMRI semantic decoder evaluated offline, an EMG articulation study); online inner-speech sentence decoding to text 0. Read in full: [[2]](#ref-2), [[3]](#ref-3), [[5]](#ref-5), [[4]](#ref-4), [[9]](#ref-9) (deciding and boundary priors); [[8]](#ref-8) (state of the art, [later]). Known-item recall 1.0 (5 seeds).
- M03 inner-speech-silence-label-training. Inclusion rule: decoders whose ledger names both an imagined and an overt or attempted condition; compared by how the non-target mode enters training. Ledger counts: 1,526 slot-filled; 321 pattern match (unique studies); 267 after filtering. Prior (pattern match, 80): rest or silence class 16, overt-versus-imagined classifier 8, pooled training of both modes 0, non-target mode labelled as silence 0 (all years: the 2 target versions only). Read in full: [[10]](#ref-10), [[11]](#ref-11), [[12]](#ref-12) (deciding priors; the last missed by the pattern). Known-item recall 0.5 (2 seeds).
- M09 neural-speech-bci-output-gating. Inclusion rule: closed-loop intracranial speech decoders; compared by what enables output (keyword or wake word, speech or attempt detection, explicit switch, activation command). Ledger counts: 82 slot-filled; 223 pattern match (unique studies); 164 after filtering. Prior (pattern match, 79, including one lip-reading paper): speech or attempt detection 9, keyword or wake word 2 (a lip-reading paper and a citation; 0 as own design), explicit switch 2, activation command 0. Read in full: [[6]](#ref-6), [[13]](#ref-13), [[9]](#ref-9) (deciding priors outside the ledger pattern). Known-item recall 0.67 (3 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Kunz, E. M., Abramovich Krasa, B., Kamdar, F., Avansino, D. T., Hahn, N., Yoon, S., et al. “Inner speech in motor cortex and implications for speech neuroprostheses.” *Cell*, 2025, 188(17), 4658–4673.e17. doi:[10.1016/j.cell.2025.06.015](https://doi.org/10.1016/j.cell.2025.06.015). Preprint: bioRxiv doi:10.1101/2024.10.04.616375 (2024-10-05), as Representation of verbal thought in motor cortex and implications for speech neuroprostheses [wiki: pmc-12360486-innercell](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-innercell/article.md) [wiki: cell-40816265-innersp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cell-40816265-innersp/article.md) [wiki: pmc-12360486-inner-motor](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-inner-motor/article.md) [wiki: doi-10.1016-j.cell.2025.06.015](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.cell.2025.06.015/article.md) [wiki: pmc-12360486-innermtrcx](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-innermtrcx/article.md) [wiki: doi-10.1101-2024.10.04.616375](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.10.04.616375/article.md)
2. <a id="ref-2"></a>Wandelt, S. K., Bjånes, D. A., Pejsa, K., Lee, B., Liu, C., Andersen, R. A. “Representation of internal speech by single neurons in human supramarginal gyrus.” *Nature Human Behaviour*, 2024, 8(6), 1136–1149. doi:[10.1038/s41562-024-01867-y](https://doi.org/10.1038/s41562-024-01867-y). Preprint: medRxiv doi:10.1101/2022.11.02.22281775 (2022-11-05), as Online internal speech decoding from single neurons in a human participant [wiki: doi-10.1038-s41562-024-01867-y](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41562-024-01867-y/article.md) [wiki: pmc-11199147-internalsmg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11199147-internalsmg/article.md)
3. <a id="ref-3"></a>Angrick, M., Ottenhoff, M. C., Diener, L., Ivucic, D., Ivucic, G., Goulis, S., et al. “Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity.” *Communications Biology*, 2021, 4, 1055. doi:[10.1038/s42003-021-02578-0](https://doi.org/10.1038/s42003-021-02578-0). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi) [wiki: doi-10.1038-s42003-021-02578-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-021-02578-0/article.md) [wiki: pmc-8460739-realtimesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8460739-realtimesynth/article.md)
4. <a id="ref-4"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26(5), 858–866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). Preprint: bioRxiv doi:10.1101/2022.09.29.509744 [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md)
5. <a id="ref-5"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An Accurate and Rapidly Calibrating Speech Neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609–618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). Preprint: medRxiv doi:10.1101/2023.12.26.23300110 (2023-12-26) [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: doi-10.1056-NEJMoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-NEJMoa2314132/article.md) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md) [wiki: pmc-11328962-rapidcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11328962-rapidcal/article.md)
6. <a id="ref-6"></a>Milsap, G., Collard, M., Coogan, C., Rabbani, Q., Wang, Y., Crone, N. E. “Keyword Spotting Using Human Electrocorticographic Recordings.” *Frontiers in Neuroscience*, 2019, 13, 60. doi:[10.3389/fnins.2019.00060](https://doi.org/10.3389/fnins.2019.00060). [wiki: doi-10.3389-fnins.2019.00060](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2019.00060/article.md) [wiki: pmc-6389788-ecogkws](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6389788-ecogkws/article.md)
7. <a id="ref-7"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620(7976), 1031–1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). Preprint: bioRxiv doi:10.1101/2023.01.21.524489 (2023-01-21) [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: pmc-10468393-neuroprosthesis](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10468393-neuroprosthesis/article.md) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md)
8. <a id="ref-8"></a>Zhang, Y., He, L., Fan, C., Liu, T., Yu, H., Le, T., et al. “A cross-species neural foundation model for end-to-end speech decoding.” *International Conference on Learning Representations (ICLR 2026)*, 2026. arXiv:[2511.21740](https://arxiv.org/abs/2511.21740). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding) [wiki: arxiv-2511.21740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.21740/article.md)
9. <a id="ref-9"></a>Metzger, S. L., Liu, J. R., Moses, D. A., Dougherty, M. E., Seaton, M. P., Littlejohn, K. T., et al. “Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis.” *Nature Communications*, 2022, 13, 6510. doi:[10.1038/s41467-022-33611-3](https://doi.org/10.1038/s41467-022-33611-3). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa) [wiki: pmc-9643551-bravospell](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9643551-bravospell/article.md) [wiki: doi-10.1038-s41467-022-33611-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-022-33611-3/article.md) [wiki: pmc-9643551-bravospelling](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9643551-bravospelling/article.md)
10. <a id="ref-10"></a>Proix, T., Delgado Saa, J., Christen, A., Martin, S., Pasley, B. N., Knight, R. T., et al. “Imagined speech can be decoded from low- and cross-frequency intracranial EEG features.” *Nature Communications*, 2022, 13, 48. doi:[10.1038/s41467-021-27725-3](https://doi.org/10.1038/s41467-021-27725-3). Preprint: bioRxiv doi:10.1101/2021.01.26.428315 [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/imagined-speech-can-be-decoded-from-low-and-cross-frequency-intracranial-eeg-features) [wiki: doi-10.1038-s41467-021-27725-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-021-27725-3/article.md) [wiki: doi-10.1101-2021.01.26.428315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2021.01.26.428315/article.md) [wiki: pmc-8748882-cfc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8748882-cfc/article.md) [wiki: pmc-8748882-imaginedecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8748882-imaginedecog/article.md) [wiki: pmc-8748882-lcf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8748882-lcf/article.md)
11. <a id="ref-11"></a>Soroush, P. Z., Herff, C., Ries, S. K., Shih, J. J., Schultz, T., Krusienski, D. J. “The Nested Hierarchy of Overt, Mouthed, and Imagined Speech Activity Evident in Intracranial Recordings.” *NeuroImage*, 2023, 269, 119913. doi:[10.1016/j.neuroimage.2023.119913](https://doi.org/10.1016/j.neuroimage.2023.119913). Preprint: bioRxiv doi:10.1101/2022.08.04.502829 (2022-08-06) [wiki: doi-10.1101-2022.08.04.502829](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.08.04.502829/article.md)
12. <a id="ref-12"></a>Moses, D. A., Leonard, M. K., Makin, J. G., Chang, E. F. “Real-time decoding of question-and-answer speech dialogue using human cortical activity.” *Nature Communications*, 2019, 10, 3096. doi:[10.1038/s41467-019-10994-4](https://doi.org/10.1038/s41467-019-10994-4). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-decoding-of-question-and-answer-speech-dialogue-using-human-cortical-activity) [wiki: doi-10.1038-s41467-019-10994-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-019-10994-4/article.md) [wiki: pmc-6667454-qa](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qa/article.md) [wiki: pmc-6667454-qadialogue](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qadialogue/article.md) [wiki: pmc-6667454-qadecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qadecode/article.md)
13. <a id="ref-13"></a>Luo, S., Angrick, M., Coogan, C., Candrea, D. N., Wyse-Sookoo, K., Shah, S., et al. “Stable Decoding from a Speech BCI Enables Control for an Individual with ALS without Recalibration for 3 Months.” *Advanced Science*, 2023, 10(35), 2304853. doi:[10.1002/advs.202304853](https://doi.org/10.1002/advs.202304853). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/stable-decoding-from-a-speech-bci-enables-control-for-an-individual-with-als) [wiki: pmc-10724434-stablebci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10724434-stablebci/article.md) [wiki: doi-10.1002-advs.202304853](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-advs.202304853/article.md)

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
- [`components/M03/inner-speech-silence-label-training.csv`](../../components/M03/inner-speech-silence-label-training.csv): M03 topic "inner-speech-silence-label-training", every candidate paper with its decision (1526 slot-filled, 321 pattern match, 4 read in full)
- [`components/M04/inner-speech-sentence-decoding.csv`](../../components/M04/inner-speech-sentence-decoding.csv): M04 topic "inner-speech-sentence-decoding", every candidate paper with its decision (5595 slot-filled, 1053 pattern match, usual design in 69, 6 read in full)
- [`components/M09/neural-speech-bci-output-gating.csv`](../../components/M09/neural-speech-bci-output-gating.csv): M09 topic "neural-speech-bci-output-gating", every candidate paper with its decision (82 slot-filled, 223 pattern match, usual design in 9, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
