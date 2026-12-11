# Decoding intended speech with an intracortical brain-computer interface in a person with long-standing anarthria and locked-in syndrome

Jude, Haro, Levi-Aharoni, et al. Cell Reports 45(4):117162, 2026 (first public as a bioRxiv preprint, August 2025). [doi:10.1016/j.celrep.2026.117162](https://doi.org/10.1016/j.celrep.2026.117162)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued attempted sentences over many sessions, open then closed loop | Cued attempted sentences |  | ● Standard (Sentence counts per block not given.) |
| M02 Teacher signal | CTC on phonemes of the cued text | Alignment-free phoneme labels |  | ● Standard (No participant audio.) |
| M03 Train / calibrate | Per-session input layers; closed-loop sentences added to training | Per-session adaptation on accumulated data |  | ● Standard (Feedback gain confounded with recency.) |
| M04 Use-time act | Attempted speech with no orofacial movement; reading and internal speech | Attempted speech |  | ● Standard (No articulator movement at all.) |
| M05 Sensing | Two 6v and two 55b arrays, 256 electrodes | 6v arrays; one earlier system added 55b and area 4 |  | ● Standard (Two 55b arrays; 55b already in the decoder.) |
| M06 Decoding | 5-layer GRU, CTC | Recurrent phoneme decoder |  | ● Standard (Unchanged from earlier systems.) |
| M07 Runtime aids | 5-gram WFST language model | n-gram language model |  | ● Standard (125,000 words in the first public version.) |
| M08 Output | Text plus personalised text-to-speech | Text, optional synthesis |  | ● Standard (Voice from pre-ALS recordings.) |
| M09 Confirmation | Decoded words on screen, no confirmation | Display without confirmation |  | ● Standard (Copy task only.) |
| M10 Correction | None | No correction |  | ● Standard (Copy task only.) |
| M11 Eval reference | Cued sentence text; 50-word and conversational corpora | Cued text as reference |  | ● Standard (Overlap with language-model text not stated.) |
| M12 Evaluation | Online WER per block and session; best block reported | Online WER per session |  | ● Standard (No WER over all online sentences.) |
| M13 Hardware & limits | Locked-in ALS, ventilated, eye movement only; six arrays | Participant with dysarthria who vocalizes | 8 of 16 | ▲ Ahead (First sentence decoding in locked-in syndrome.) |

</details>

## Verdict

When it appeared in August 2025, this system [[1]](#ref-1) reached 22% online word error on 50-word sentences, level with the earlier anarthric result (25.6% median [[2]](#ref-2)) but far behind dysarthric users on the same vocabulary size (9.1% [[3]](#ref-3); 0.44% [[4]](#ref-4)), and 48% at best on a 125,000-word vocabulary (first public version; "unconstrained" in the journal), against 2.5% for a dysarthric user [[4]](#ref-4). Today the large-vocabulary best is about 0.8% word error in a dysarthric user [[5]](#ref-5) ([concurrent])<!--calc-->, and a later multi-user decoder brought this same participant to 23.1% offline [[6]](#ref-6) ([later]). The one component the paper changes is who is decoded (M13), and that change is ahead: it is the first sentence-level speech decoding from a person who moves only his eyes, where the 4 earlier locked-in studies, all of one man, decoded vowels, phonemes or speech onset only (Appendix) [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9). Decoder and language model repeat the dysarthric pipeline; the claim that articulatory decoding "had yet to be demonstrated" in locked-in syndrome contradicts the paper's own Introduction. The feedback highlight rests on offline retraining open to a recency confound, and the 55b sentence code on 10 cued items.

## Against the field, component by component

### M13 Participant: locked-in syndrome with ventilator dependence

**Usual approach:** Of 16 earlier implanted speech decoders in people with a neurological speech impairment, 8 recorded participants with dysarthria who still vocalize [[3]](#ref-3), [[4]](#ref-4), 4 anarthric participants after brainstem stroke [[2]](#ref-2), [[10]](#ref-10) and 4 one locked-in man (Appendix). This paper records a man with ALS who moves only his eyes (STAR Methods).

**State of the art:** None of the 16 decodes sentences in this condition (Appendix). Anarthria with residual movement reached a median 25.5% word error on 1,024 words (2023) [[10]](#ref-10). In this participant, a later multi-user model reached 23.1% offline against 65.6% for his own single-user model (2026) [[6]](#ref-6) ([later]). Its best block, 48%, is about twice the anarthric result<!--calc-->; the authors concede only the gap to dysarthric users (Summary).

The earlier locked-in work decodes no words or sentences (Appendix): vowel formants online (hit rate 45% to 70%) [[8]](#ref-8), intended phonemes offline at 16 to 21% [[7]](#ref-7), phones from archived recordings [[9]](#ref-9), speech onset [[11]](#ref-11). All 7 earlier sentence-level studies recorded people who could still vocalize or move the head (Appendix). It repeats across sessions in one participant (Limitations). Verdict: ahead, as a first demonstration; its accuracy is below every earlier sentence decoder.

### M05 Recording site: area 55b

**Usual approach:** Intracortical sentence decoders read area 6v arrays [[3]](#ref-3); Card et al. decoded from 256 electrodes in 6v, 55b and area 4 [[4]](#ref-4). This paper also uses 256 electrodes, with two 55b arrays instead of 55b plus area 4.

**State of the art:** 2.5% word error on 125,000 words with the 6v, 55b and area 4 layout (2024) [[4]](#ref-4). Dorsal 55b separates 10 short sentences at 46% while reading, 30% in internal and 34% in attempted speech (Fig. 5). 55b fed the 48% decoder (Results); the proposed rescoring is untested. The same group's Cell paper on this participant found no significant single-word information in his 55b arrays [[12]](#ref-12) ([concurrent]). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued attempted sentences over many sessions, open then closed loop | Cued attempted sentences | – | standard |
| M02 Training-only supervision | CTC on phonemes of the cued text | Alignment-free phoneme labels | – | standard |
| M03 Training and adaptation | Per-session input layers; closed-loop sentences added to training | Per-session adaptation on accumulated data | – | standard |
| M04 Use-time action | Attempted speech with no orofacial movement; reading and internal speech | Attempted speech | – | standard |
| M05 Sensors | Two 6v and two 55b arrays, 256 electrodes | 6v arrays; one earlier system added 55b and area 4 | 2.5% WER, 125,000 words, 6v + 55b + area 4 [[4]](#ref-4) | standard |
| M06 Processing and decoding | 5-layer GRU, CTC | Recurrent phoneme decoder | – | standard |
| M07 Lexicon and LM | 5-gram WFST language model | n-gram language model | – | standard |
| M08 Output | Text plus personalised text-to-speech | Text, optional synthesis | – | standard |
| M09 Confirmation | Decoded words on screen, no confirmation | Display without confirmation | – | standard |
| M10 Correction | None | No correction | – | standard |
| M11 Reference construction | Cued sentence text; 50-word and conversational corpora | Cued text as reference | – | standard |
| M12 Evaluation | Online WER per block and session; best block reported | Online WER per session | – | standard |
| M13 Device and cost | Locked-in ALS, ventilated, eye movement only; six arrays | Participant with dysarthria who vocalizes (8) | 23.1% WER offline, same participant, multi-user model (2026) [[6]](#ref-6) | ahead |

## Where the claims outrun the evidence

- **Locked-in priority (Discussion; Introduction).** "Articulatory speech decoding had yet to be demonstrated in an individual with locked-in syndrome" cites only a review; intended-phoneme classification [[7]](#ref-7) and vowel synthesis [[8]](#ref-8) in a locked-in man contradict it, and the Introduction itself cites both as articulator-based speech decoding.
- **Feedback (Fig. 4A, Fig. S2).** The highlight rests on retraining with 200 open-loop or 200 closed-loop sentences from day 68, tested on 40 held-out sentences each. Given the drift across days (Fig. S3), closed-loop blocks recorded later in the session could win by recency; block order and shared test sentences are not stated, and the day-75 gain (Fig. 4A) has no matched trial counts. The Discussion caveat ("remains to be seen") is not in the highlight.
- **55b sentence code (Fig. 5B, Fig. 5G).** Accuracy peaks while reading (46%), with the cue on screen; the 20-electrode subset was chosen for sustained activity without stated separation from test trials; the semantic reading rests on two nonsense sentences.
- **Headline number (Fig. 3B).** 48% is one day's best block; later blocks were "sometimes much higher".

## What the field needs next

- M13: online use of the multi-user decoder in this participant, and a second locked-in participant, with word error over every online block.
- M03: interleaved open- and closed-loop blocks with matched recency and identical test sentences.
- M05 and M07: offline 55b rescoring of language-model candidates on the public data.

## Questions for the authors

- What is the word error over all unconstrained online sentences?
- Were the open- and closed-loop held-out sentences identical, and in which order were the day-68 blocks recorded?
- Were test trials excluded when choosing the 55b subset?
- What word error did the 50-word sessions on trial days 164 and 165 reach (Supplemental Table 4 of the first public version)?

## Appendix: literature search

**M13 / implanted-speech-decoding-participant-impairment.** Inclusion rule: decoders of attempted, intended or silent speech from implanted recordings (intracortical microelectrodes, ECoG) in people with a neurological speech impairment, first public before 2025-02, classified by residual motor function (dysarthria with residual vocalization; anarthria with residual non-ocular movement; locked-in syndrome with eye movement only or near-total paralysis) and by output unit. Excluded: reviews, non-speech decoders in the same patients (cursor, click, typing, gesture), participants with intact speech, non-implanted recordings, offline reanalyses of an included study's recordings; versions and further reports of one experiment once. [concurrent] window 2025-02 to 2026-02.
Counts: 6,075 unique studies slot-filled; 203 unique studies by pattern match in their slot records, plus 738 further papers (by source record) matched in the main text only (locked-in or anarthria); every candidate has an include or exclude decision. Confirmed prior population: 16 unique studies. Usual design: participant with dysarthria who still vocalizes, 8 of 16 (confirmed); anarthria with residual head movement or vocal sounds, 4 of 16; locked-in syndrome, 4 of 16, all concerning the same participant (ER); the 2022 study is kept as a distinct design (new phone-classification analysis with a second, intact participant), with outputs vowel formants online, phonemes, phones and speech onset. Sentence-level output: 7 of 16, of which 0 of 4 in locked-in syndrome. Fixed random sample of 30 main-text-only matches: 0 with an implanted speech decoder in an impaired participant. Known-item recall: 1.0 (10 of 10). Excluded locked-in BCIs that are not speech decoders include an ECoG click speller (Vansteensel 2016) and an intracortical neurofeedback speller in the completely locked-in state (Chaudhary 2022).
Read in full: [[8]](#ref-8), [[11]](#ref-11), [[7]](#ref-7), [[9]](#ref-9), [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4) (prior); [[10]](#ref-10) (state of the art for the closest condition); [[12]](#ref-12) (Cell version with T17); [[5]](#ref-5), [[6]](#ref-6) (state of the art today).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Jude, J. J., Haro, S., Levi-Aharoni, H., Hashimoto, H., Acosta, A. J., Card, N. S., et al. “Decoding intended speech with an intracortical brain-computer interface in a person with long-standing anarthria and locked-in syndrome.” *Cell Reports*, 2026, 45(4), 117162. doi:[10.1016/j.celrep.2026.117162](https://doi.org/10.1016/j.celrep.2026.117162). First public as bioRxiv preprint doi:10.1101/2025.08.12.668516 v1 (2025-08-13). [wiki: doi-10.1016-j.celrep.2026.117162](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.celrep.2026.117162/article.md) [wiki: doi-10.1101-2025.08.12.668516](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2025.08.12.668516/article.md) [wiki: pmc-12363778-anarthria-ibci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12363778-anarthria-ibci/article.md) [wiki: pmc-13335209-anarthria](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13335209-anarthria/article.md) [wiki: pmc-13335209-celrep](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13335209-celrep/article.md) [wiki: pmc-13335209-ibcilong](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13335209-ibcilong/article.md) [wiki: pmc-13335209-intended-bci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13335209-intended-bci/article.md)
2. <a id="ref-2"></a>Moses, D. A., Metzger, S. L., Liu, J. R., Anumanchipalli, G. K., Makin, J. G., Sun, P. F., et al. “Neuroprosthesis for decoding speech in a paralyzed person with anarthria.” *New England Journal of Medicine*, 2021, 385(3), 217-227. doi:[10.1056/NEJMoa2027540](https://doi.org/10.1056/NEJMoa2027540). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria) [wiki: doi-10.1056-nejmoa2027540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2027540/article.md) [wiki: pmc-8972947-nejmspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8972947-nejmspeech/article.md)
3. <a id="ref-3"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620, 1031–1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md) [wiki: pmc-10468393-neuroprosthesis](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10468393-neuroprosthesis/article.md)
4. <a id="ref-4"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An accurate and rapidly calibrating speech neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609-618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md) [wiki: doi-10.1056-NEJMoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-NEJMoa2314132/article.md) [wiki: pmc-11328962-rapidcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11328962-rapidcal/article.md)
5. <a id="ref-5"></a>Card, N. S., Singer-Clark, T., Peracha, H., Iacobacci, C., Hou, X., Wairagkar, M., et al. “Long-term independent use of an intracortical brain–computer interface for speech and cursor control.” *Nature Medicine*, 2026, 32(7), 2504-2510. doi:[10.1038/s41591-026-04414-6](https://doi.org/10.1038/s41591-026-04414-6). First public as bioRxiv 10.1101/2025.06.26.661591. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/long-term-independent-use-of-an-intracortical-brain-computer-interface-for-speech-and-cursor-control) [wiki: pmc-13375540-ibciterm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13375540-ibciterm/article.md) [wiki: pmc-13375540-ltbci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13375540-ltbci/article.md) [wiki: pmc-13375540-ltc-speechbci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13375540-ltc-speechbci/article.md)
6. <a id="ref-6"></a>Fogg, Z. M., Card, N. S., Wairagkar, M., Srinivasan, A., Singer-Clark, T., Hou, X., et al. “A generalizable speech neuroprosthesis.” *bioRxiv*, 2026. doi:[10.64898/2026.07.23.739430](https://doi.org/10.64898/2026.07.23.739430). [later] [wiki: doi-10.64898-2026.07.23.739430](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.64898-2026.07.23.739430/article.md) [wiki: pmc-13483768-speechnp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13483768-speechnp/article.md) [wiki: pmc-13483768-gennp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13483768-gennp/article.md)
7. <a id="ref-7"></a>Brumberg, J. S., Wright, E. J., Andreasen, D. S., Guenther, F. H., Kennedy, P. R. “Classification of intended phoneme production from chronic intracortical microelectrode recordings in speech-motor cortex.” *Frontiers in Neuroscience*, 2011, 5, 65. doi:[10.3389/fnins.2011.00065](https://doi.org/10.3389/fnins.2011.00065). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/classification-of-intended-phoneme-production-from-chronic-intracortical-microelectrode-recordings-i) [wiki: doi-10.3389-fnins.2011.00065](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2011.00065/article.md) [wiki: pmc-3096823-phoneme-intracortical](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3096823-phoneme-intracortical/article.md) [wiki: pmc-3096823-phonintent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3096823-phonintent/article.md)
8. <a id="ref-8"></a>Guenther, F. H., Brumberg, J. S., Wright, E. J., Nieto-Castanon, A., Tourville, J. A., Panko, M., et al. “A wireless brain-machine interface for real-time speech synthesis.” *PLoS ONE*, 2009, 4(12), e8218. doi:[10.1371/journal.pone.0008218](https://doi.org/10.1371/journal.pone.0008218). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-wireless-brain-machine-interface-for-real-time-speech-synthesis) [wiki: doi-10.1371-journal.pone.0008218](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0008218/article.md) [wiki: pmc-2784218-wirelesssynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wirelesssynth/article.md) [wiki: pmc-2784218-wireless](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wireless/article.md)
9. <a id="ref-9"></a>Ganesh, A., Cervantes, A. J., Kennedy, P. R. “Slow Firing Single Units Are Essential for Optimal Decoding of Silent Speech.” *Frontiers in Human Neuroscience*, 2022, 16, 874199. doi:[10.3389/fnhum.2022.874199](https://doi.org/10.3389/fnhum.2022.874199). [wiki: pmc-9382878-slowfiring](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9382878-slowfiring/article.md) [wiki: doi-10.3389-fnhum.2022.874199](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2022.874199/article.md) [wiki: doi-10.21203-rs.3.rs-1196637-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1196637-v1/article.md) [wiki: pmc-9382878-slowunits](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9382878-slowunits/article.md)
10. <a id="ref-10"></a>Metzger, S. L., Littlejohn, K. T., Silva, A. B., Moses, D. A., Seaton, M. P., Wang, R., et al. “A high-performance neuroprosthesis for speech decoding and avatar control.” *Nature*, 2023, 620(7976), 1037-1046. doi:[10.1038/s41586-023-06443-4](https://doi.org/10.1038/s41586-023-06443-4). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control) [wiki: doi-10.1038-s41586-023-06443-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06443-4/article.md) [wiki: pmc-10826467-avatarnp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10826467-avatarnp/article.md)
11. <a id="ref-11"></a>Sarmah, E., Kennedy, P. “Detecting silent vocalizations in a locked-in subject.” *Neuroscience Journal*, 2013, 2013, 594624. doi:[10.1155/2013/594624](https://doi.org/10.1155/2013/594624). [wiki: pmc-4437274-silentvoc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4437274-silentvoc/article.md)
12. <a id="ref-12"></a>Kunz, E. M., Abramovich Krasa, B., Kamdar, F., Avansino, D. T., Hahn, N., Yoon, S., et al. “Inner speech in motor cortex and implications for speech neuroprostheses.” *Cell*, 2025, 188(17), 4658-4673.e17. doi:[10.1016/j.cell.2025.06.015](https://doi.org/10.1016/j.cell.2025.06.015). Cell version (2025-08) adds participant T17; earlier preprint bioRxiv 10.1101/2024.10.04.616375 (2024-10) had T12, T15 and T16 only. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inner-speech-in-motor-cortex-and-implications-for-speech-neuroprostheses) [wiki: doi-10.1016-j.cell.2025.06.015](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.cell.2025.06.015/article.md) [wiki: doi-10.1101-2024.10.04.616375](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.10.04.616375/article.md) [wiki: cell-40816265-innersp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cell-40816265-innersp/article.md) [wiki: pmc-12360486-inner-motor](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-inner-motor/article.md) [wiki: pmc-12360486-innercell](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-innercell/article.md) [wiki: pmc-12360486-innermtrcx](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-innermtrcx/article.md)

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
- [`components/M13/implanted-speech-decoding-participant-impairment.csv`](../../components/M13/implanted-speech-decoding-participant-impairment.csv): M13 topic "implanted-speech-decoding-participant-impairment", every candidate paper with its decision (6075 slot-filled, 203 pattern match, usual design in 8, 11 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
