# Inner speech in motor cortex and implications for speech neuroprostheses

Kunz, Abramovich Krasa, Kamdar, Avansino, Hahn, Yoon, Singh, Nason-Tomaszewski, Card, Jude, Jacques, Bechefsky, Iacobacci, Hochberg, Rubin, Williams, Brandman, Stavisky, AuYong, Pandarinath, Druckmann, Henderson, Willett. Cell 188(17), 4658–4673.e17 (2025). [doi:10.1016/j.cell.2025.06.015](https://doi.org/10.1016/j.cell.2025.06.015); preprint [doi:10.1101/2024.10.04.616375](https://doi.org/10.1101/2024.10.04.616375)

## Verdict

The paper [[1]](#ref-1) changes the use-time action (M04: inner speech decoded online into sentences), training (M03: inner speech labelled as silence) and an operation request (M09: a keyword unlock). M04 is ahead: none of 125 prior imagined-speech decoding studies decodes inner speech into sentences online (Appendix), the closest stop at eight items [[2]](#ref-2) or unintelligible synthesis [[3]](#ref-3); it repeats in three participants. As a channel it trails attempted speech: 26–54% WER at 125,000 words against 9.8% WER (inference), from 90.2% word accuracy, for attempted speech on day two in the same group's ALS participant [[4]](#ref-4). M03 is ahead but offline; M09 is standard (one participant, one session, a 2019 idea [[5]](#ref-5)). Only T15's decoder retrained through evaluation and had rescoring, and the effort and speed claims rest on participant reports.

## Against the field, component by component

### M04 Use-time action: inner-speech sentences online

**Usual approach:** Imagined-speech decoders classify a closed set: 69 of 125 prior studies name closed-set classification and 5 a word error rate (pattern match, before 2024-04, Appendix). The paper runs self-paced inner speech through the attempted-speech RNN–CTC–n-gram pipeline [[6]](#ref-6): 24%, 14% and 33% WER at 50 words (T12, T15, T16), 26–54% at 125,000 words (T15, T16).

**State of the art:** None of the 125 prior studies decodes inner-speech sentences online (Appendix). [later] The same recordings decoded offline with a pretrained transformer reach 16.39% (T12) and 13.61% (T15) WER at 50 words [[7]](#ref-7) (2025), on a validation half used for model selection.

The deciding priors decoded six words and two pseudowords online at 79% and 23% in two participants, chance 12.5% [[2]](#ref-2), and synthesized imagined words in real time in one participant, not intelligibly [[3]](#ref-3). With three participants, M04 is ahead, as the authors' preprint claimed. Their offline test shows the cost: on identical sentences attempted speech decoded better for T15 and T16, on par for T12 (Fig. 3E).

### M03 Training: inner speech labelled as silence

**Usual approach:** Studies recording overt and imagined speech separate modes, if at all, with a separate classifier: 16 of 80 prior studies name a rest or silence class and 8 an overt-versus-imagined classifier (pattern match, Appendix), such as listening, overt and imagined speech discriminated in 13 ECoG patients [[8]](#ref-8) or per-mode speech detectors in 7 sEEG participants [[9]](#ref-9).

**State of the art:** None of the 80 prior studies labels a non-target mode as silence, and across all years only this paper's two versions do (Appendix); its 2025 offline result (10 seeds, three participants, 30 test sentences, 50 words) is the only reference.

Ahead, offline; the authors concede it is untested online (Results). Their Fig. 3E shows the need: attempted-speech decoders read inner speech above chance.

### M09 Operation request: inner-speech keyword unlock

**Usual approach:** Closed-loop intracranial speech BCIs cue trials or detect speech attempts: 9 of 79 prior studies name attempt detection and none gates output with its own keyword (pattern match, before 2025-02, Appendix). The paper suppresses output until the language model detects "chittychittybangbang".

**State of the art:** A neural wake word was proposed from offline ECoG of overt syllables in 2019 (5 detections, 2 false positives in 60 utterances) [[5]](#ref-5), and three decoded enter commands unlocked control in 2023 [[10]](#ref-10); the paper's 98.75% (95% CI 93.23–99.97%) is the only online inner-speech keyword figure among the 79 (Appendix).

It rests on 80 trials in T12 in one session, with 43.45% WER on unlocked trials: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued inner speech plus earlier attempted speech | Cued imagined trials | – | standard |
| M02 Training-only supervision | Cued text as CTC phoneme targets | Cued labels | – | standard |
| M03 Training and adaptation | Inner speech labelled as silence | Rest or silence class, 16 of 80 (pattern match 16) | This paper only (2025), offline | ahead |
| M04 Use-time action | Inner-speech sentences online, 50 and 125k words | Closed-set classification, 69 of 125 (pattern match 69) | [later] offline, same data: 16.39% / 13.61% WER [[7]](#ref-7) | ahead |
| M05 Sensors | Utah arrays, precentral gyrus | Arrays over speech motor cortex | – | standard |
| M06 Processing and decoding | GRU RNN with CTC | RNN-CTC decoders | – | standard |
| M07 Lexicon and LM | n-gram WFST; rescoring for T15 only | n-gram LM | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | Inner-speech keyword unlock | Attempt detection, 9 of 79 (pattern match 9) | Offline ECoG keyword spotting (2019) [[5]](#ref-5) | standard |
| M10 Correction | None | None in cued tests | – | not applicable |
| M11 Reference construction | Cued sentence text | Cued prompt | – | standard |
| M12 Evaluation | Aggregate WER, bootstrap CI, shuffled chance | Online WER with chance | – | standard |
| M13 Device and cost | Percutaneous BrainGate2 | Percutaneous systems | – | standard |

## Where the claims outrun the evidence

- T15's decoder retrained on cued text through the evaluation block, T12's and T16's 50-word decoders not at all, and only T15 had rescoring (§STAR Methods); T15's 14% against 24% and 33% mixes participant and protocol.
- The 125,000-word range rests on 15, 29 and 25 sentences (§STAR Methods), without the session behind each end.
- Lower effort and a path to normal speaking rates (§Discussion) rest on stated preference (§Results); no rate or effort scale is reported.
- The decoder is trained with attempted-speech data (§Results) and T15 mixed inner speech with imagined listening (§STAR Methods); no inner-only decoder is tested.
- The authors note that block-wise recording lets drift separate behaviours (§Results); imagery-silenced training is tested without interleaving, so block offsets may help it (inference).
- The keyword language model makes keyword starts as likely as not, matching the test (§STAR Methods); false unlocks during free thought are not measured, which the authors' "initial explorations" concedes (§Limitations).

## What the field needs next

- M04: inner versus attempted speech online in the same participants at 125,000 words, frozen decoders, one language model, with words per minute and an effort scale.
- M03: imagery-silenced decoders in closed loop on interleaved trials and during counting, with false outputs per hour.
- M09: the keyword gate over hours of free use in several participants, with false unlocks per hour under a realistic keyword prior.

## Questions for the authors

- Which session gave 26% and which 54%, and what does T15's decoder reach frozen?
- What are the false-output rates per participant in Fig. 7B?
- How often did the keyword unlock during counting or prompted thought?

## Appendix: literature search

Setting: speech decoders of any signal type; the M09 population is limited to closed-loop intracranial speech decoders, which have a use-time output to gate. One filtered decoder population per topic: titles normalised and merged (versions once), reviews, theses and dataset papers removed, the two target versions excluded. First public: preprint 2024-10 for M03 and M04 (prior before 2024-04); the keyword gate and the 125,000-word sessions first appear in the journal version (2025-08; prior before 2025-02).

- M04 inner-speech-sentence-decoding. Inclusion rule: decoders whose ledger names imagined, inner, covert, internal or unspoken speech; compared by use-time output (closed-set classification, synthesis, offline language decoding, online sentence decoding). Ledger counts: 5,595 slot-filled; 1,053 pattern match (unique studies, all years); 377 after filtering. Prior (pattern match, 125): closed-set classification 69, speech synthesis 41, online or real-time 64, intracranial 73, word error rate 5, word error rate and online 3 (an EEG binary imagined-speech BCI, an offline fMRI semantic decoder, an EMG articulation study); online inner-speech sentence decoding to text 0. Read in full: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4) (deciding priors); [[7]](#ref-7) (state of the art, [later]). Known-item recall 1.0 (5 seeds).
- M03 inner-speech-silence-label-training. Inclusion rule: decoders whose ledger names both an imagined and an overt or attempted condition; compared by how the non-target mode enters training. Ledger counts: 1,526 slot-filled; 321 pattern match (unique studies); 267 after filtering. Prior (pattern match, 80): rest or silence class 16, overt-versus-imagined classifier 8, pooled training of both modes 0, non-target mode labelled as silence 0 (all years: the 2 target versions only). Read in full: [[8]](#ref-8), [[9]](#ref-9) (deciding priors). Known-item recall 0.5 (2 seeds).
- M09 neural-speech-bci-output-gating. Inclusion rule: closed-loop intracranial speech decoders; compared by what enables output (keyword or wake word, speech or attempt detection, explicit switch, activation command). Ledger counts: 82 slot-filled; 223 pattern match (unique studies); 164 after filtering. Prior (pattern match, 79): speech or attempt detection 9, keyword or wake word 2 (a lip-reading paper and a citation; 0 as own design), explicit switch 2, activation command 0. Read in full: [[5]](#ref-5), [[10]](#ref-10) (deciding priors outside the ledger pattern). Known-item recall 0.67 (3 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [inner-speech-in-motor-cortex-and-implications-for-speech-neuroprostheses.bib](inner-speech-in-motor-cortex-and-implications-for-speech-neuroprostheses.bib).

1. <a id="ref-1"></a>Kunz, E. M., Abramovich Krasa, B., Kamdar, F., Avansino, D. T., Hahn, N., Yoon, S., et al. “Inner speech in motor cortex and implications for speech neuroprostheses.” *Cell*, 2025, 188(17), 4658–4673.e17. doi:[10.1016/j.cell.2025.06.015](https://doi.org/10.1016/j.cell.2025.06.015). Preprint: bioRxiv doi:10.1101/2024.10.04.616375 (2024-10-05), as Representation of verbal thought in motor cortex and implications for speech neuroprostheses [wiki: pmc-12360486-innercell](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-innercell/article.md) [wiki: cell-40816265-innersp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cell-40816265-innersp/article.md) [wiki: pmc-12360486-inner-motor](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-inner-motor/article.md) [wiki: doi-10.1016-j.cell.2025.06.015](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.cell.2025.06.015/article.md) [wiki: pmc-12360486-innermtrcx](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-innermtrcx/article.md) [wiki: doi-10.1101-2024.10.04.616375](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.10.04.616375/article.md)
2. <a id="ref-2"></a>Wandelt, S. K., Bjånes, D. A., Pejsa, K., Lee, B., Liu, C., Andersen, R. A. “Representation of internal speech by single neurons in human supramarginal gyrus.” *Nature Human Behaviour*, 2024, 8(6), 1136–1149. doi:[10.1038/s41562-024-01867-y](https://doi.org/10.1038/s41562-024-01867-y). Preprint: medRxiv doi:10.1101/2022.11.02.22281775 (2022-11-05) [wiki: doi-10.1038-s41562-024-01867-y](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41562-024-01867-y/article.md) [wiki: pmc-11199147-internalsmg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11199147-internalsmg/article.md)
3. <a id="ref-3"></a>Angrick, M., Ottenhoff, M. C., Diener, L., Ivucic, D., Ivucic, G., Goulis, S., et al. “Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity.” *Communications Biology*, 2021, 4, 1055. doi:[10.1038/s42003-021-02578-0](https://doi.org/10.1038/s42003-021-02578-0). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi) [wiki: doi-10.1038-s42003-021-02578-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-021-02578-0/article.md) [wiki: pmc-8460739-realtimesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8460739-realtimesynth/article.md)
4. <a id="ref-4"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An Accurate and Rapidly Calibrating Speech Neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609–618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). Preprint: medRxiv doi:10.1101/2023.12.26.23300110 (2023-12-26) [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: doi-10.1056-NEJMoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-NEJMoa2314132/article.md) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md) [wiki: pmc-11328962-rapidcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11328962-rapidcal/article.md)
5. <a id="ref-5"></a>Milsap, G., Collard, M., Coogan, C., Rabbani, Q., Wang, Y., Crone, N. E. “Keyword Spotting Using Human Electrocorticographic Recordings.” *Frontiers in Neuroscience*, 2019, 13, 60. doi:[10.3389/fnins.2019.00060](https://doi.org/10.3389/fnins.2019.00060). [wiki: doi-10.3389-fnins.2019.00060](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2019.00060/article.md) [wiki: pmc-6389788-ecogkws](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6389788-ecogkws/article.md)
6. <a id="ref-6"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620(7976), 1031–1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). Preprint: bioRxiv doi:10.1101/2023.01.21.524489 (2023-01-21) [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: pmc-10468393-neuroprosthesis](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10468393-neuroprosthesis/article.md) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md)
7. <a id="ref-7"></a>Zhang, Y., He, L., Fan, C., Liu, T., Yu, H., Le, T., et al. “A cross-species neural foundation model for end-to-end speech decoding.” *International Conference on Learning Representations (ICLR 2026)*, 2026. arXiv:[2511.21740](https://arxiv.org/abs/2511.21740). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding) [wiki: arxiv-2511.21740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.21740/article.md)
8. <a id="ref-8"></a>Proix, T., Delgado Saa, J., Christen, A., Martin, S., Pasley, B. N., Knight, R. T., et al. “Imagined speech can be decoded from low- and cross-frequency intracranial EEG features.” *Nature Communications*, 2022, 13, 48. doi:[10.1038/s41467-021-27725-3](https://doi.org/10.1038/s41467-021-27725-3). Preprint: bioRxiv doi:10.1101/2021.01.26.428315 [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/imagined-speech-can-be-decoded-from-low-and-cross-frequency-intracranial-eeg-features) [wiki: doi-10.1038-s41467-021-27725-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-021-27725-3/article.md) [wiki: doi-10.1101-2021.01.26.428315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2021.01.26.428315/article.md) [wiki: pmc-8748882-cfc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8748882-cfc/article.md) [wiki: pmc-8748882-imaginedecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8748882-imaginedecog/article.md) [wiki: pmc-8748882-lcf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8748882-lcf/article.md)
9. <a id="ref-9"></a>Soroush, P. Z., Herff, C., Ries, S. K., Shih, J. J., Schultz, T., Krusienski, D. J. “The Nested Hierarchy of Overt, Mouthed, and Imagined Speech Activity Evident in Intracranial Recordings.” *bioRxiv*, 2022. doi:[10.1101/2022.08.04.502829](https://doi.org/10.1101/2022.08.04.502829). [wiki: doi-10.1101-2022.08.04.502829](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.08.04.502829/article.md)
10. <a id="ref-10"></a>Luo, S., Angrick, M., Coogan, C., Candrea, D. N., Wyse-Sookoo, K., Shah, S., et al. “Stable Decoding from a Speech BCI Enables Control for an Individual with ALS without Recalibration for 3 Months.” *Advanced Science*, 2023, 10(35), 2304853. doi:[10.1002/advs.202304853](https://doi.org/10.1002/advs.202304853). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/stable-decoding-from-a-speech-bci-enables-control-for-an-individual-with-als) [wiki: pmc-10724434-stablebci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10724434-stablebci/article.md) [wiki: doi-10.1002-advs.202304853](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-advs.202304853/article.md)
