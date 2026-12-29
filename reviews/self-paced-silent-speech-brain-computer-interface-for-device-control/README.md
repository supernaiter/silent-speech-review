# Self-paced silent speech brain-computer interface for device control

Luo, Angrick, Coogan, Candrea, Wyse-Sookoo, Schippers, Ganji, Milsap, Anderson, Gordon, Tippett, Maragakis, Clawson, Vansteensel, Tenore, Hermansky, Fifer, Ramsey, Crone. medRxiv preprint (2025), [doi:10.1101/2025.04.09.25325542](https://doi.org/10.1101/2025.04.09.25325542); Communications Biology (2026), [doi:10.1038/s42003-026-10477-5](https://doi.org/10.1038/s42003-026-10477-5)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued reading of command words, mimed; Go and NoGo trials | Cued attempted or overt speech |  | ● Standard (Training needs on-screen cues.) |
| M02 Teacher signal | Cued word identity as class label | Cued class labels |  | ● Standard (Labels from the cue.) |
| M03 Train / calibrate | Trained once, frozen; normalization from one Day-95 session | Trained or refit in the session or on the day of use |  | ● Standard (Frozen as in [@luo2023stable]; navigation decoder declined.) |
| M04 Use-time act | Self-paced, uncued silently mimed commands | Every attempt cued | 8 of 14 | ● Standard (83.78% self-paced vs 85.18% cue-timed, same six words [@luo2023stable].) |
| M05 Sensing | Two 64-channel ECoG grids; 15 detection channels chosen by beta values and anatomy | Speech-cortex ECoG grids |  | ● Standard (Classification channel choice not stated.) |
| M06 Decoding | Beta-energy trough detection; high-gamma InceptionTime ensemble | High-gamma or high-gamma plus low-frequency detectors |  | ● Standard (No beta trough among 4 checked detectors; no peak-rule control.) |
| M07 Runtime aids | 14-command closed vocabulary, no language model | Closed vocabulary without language model for command sets |  | ● Standard (15 entries listed for 14 commands.) |
| M08 Output | Device commands: lights, music, TV, alerts, weather | Text or audio output |  | ● Standard (Spoken commands drove devices before [@luo2023stable].) |
| M09 Confirmation | Keyword activation twice; decoder chosen by application state; screen-free on one day | Screen shows cues or output |  | ● Standard (Screen-free in one session of 13 commands.) |
| M10 Correction | No correction step in scoring; back command in navigation | Correction command |  | ● Standard (Errors flagged, not corrected.) |
| M11 Eval reference | Video transcription plus grasp signal | Transcribed own speech |  | ● Standard (Video-based reference.) |
| M12 Evaluation | Median accuracy, chance, false and missed detections per minute | Accuracy with chance level |  | ● Standard (Accuracy denominator not stated.) |
| M13 Hardware & limits | Chronic ECoG, one participant with ALS, laboratory sessions | Chronic implant in a speech-impaired user |  | ● Standard (Home use claimed from lab sessions.) |

</details>

## Verdict

The headline 97.1% on 14 commands (chance 7.14%) [[1]](#ref-1) has no earlier or later result on its vocabulary; on the one vocabulary shared with earlier work, the same participant's six navigation commands, self-paced mimed control scored 83.78% against 85.18% for cue-timed mimed commands and 90.59% for self-paced overt ones [[2]](#ref-2), level within overlapping confidence intervals<!--calc-->. Both changed components are standard: unprompted silent sentences had been decoded with onsets found in the neural signal [[3]](#ref-3), and self-paced spoken commands had driven devices [[2]](#ref-2). The strongest overreach is display-free control: the 18 scored sessions showed instruction and decoded words on screen, and the one session without an option menu covers 13 commands (Sec. 2.4, Methods). The beta-over-high-gamma detection result (96.11% against 20.00%) lacks its control: one trough-finding algorithm is applied to both bands, with no sign it was inverted for rising high gamma (Sec. 2.2, 2.3, Fig. 3b).

## Against the field, component by component

### M04 Use-time action: self-paced silent commands

**Usual approach:** Cue every attempt: 8 of 14 earlier closed-loop intracranial speech decoders (Appendix), for example [[4]](#ref-4) and [[5]](#ref-5); 2 of 14 start on a detected attempt and then cue items [[6]](#ref-6), [[7]](#ref-7); 4 of 14 allow self-paced attempts in some use, one of them silently [[3]](#ref-3).

**State of the art:** No study in the Appendix population classifies self-paced silent commands; the nearest, [concurrent] (2025), decodes inner speech of cued sentences at 14–33% word error rate on 50 words [[8]](#ref-8).

Metzger et al. 2023 decoded sentences the participant "volitionally and spontaneously attempted to silently say" [[3]](#ref-3); Card et al. 2024 ran self-paced conversation with vocalization [[9]](#ref-9); Wairagkar et al. cued its mimed sentences [[10]](#ref-10). New is the combination: uncued silent commands, no language model, 18 sessions with a frozen decoder. The matched test is the navigation decoder: the same six words as Luo et al. 2023 ("up, down, left, right, enter, and back"), mimed, now self-paced, at 83.78% over 9 sessions against 85.18% when a cross timed each mimed command [[2]](#ref-2); removing the cue changed nothing measurable. Verdict: standard.

### M06 Decoding: beta-band event detection

**Usual approach:** Detect speech from high-gamma energy, alone [[2]](#ref-2), [[11]](#ref-11) or with 0.3–100 Hz low-frequency signals, which contain the beta band [[6]](#ref-6), [[7]](#ref-7): 2 and 2 of the 4 earlier detectors whose features were checked, none with a beta trough (Appendix). The paper detects a trough of 13–30 Hz energy on 15 hand-chosen channels.

**State of the art:** Same measure, different speech mode: medians of 0 false and 0 missed detections per minute on mimed commands (95% confidence upper bounds 0.17 and 0.18) against 0.19 and 0.19 on overt commands with the group's high-gamma peak detector (2023) [[2]](#ref-2), with overlapping intervals.

The case for beta rests on beta changing within 300 ms of the cue while high gamma did not (Sec. 2.2, Fig. 2d), and on an offline simulation over 41 sessions (96.11% against 20.00%, Sec. 2.3). The second needs its control: high gamma rises during attempts and its cumulative change "kept increasing" (Sec. 2.2), so if the trough rule was applied unchanged, the test measures the rule rather than the band. No high-gamma peak rule [[2]](#ref-2) was compared. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued reading of command words, mimed; Go and NoGo trials | Cued attempted or overt speech | – | standard |
| M02 Training-only supervision | Cued word identity as class label | Cued class labels | – | standard |
| M03 Training and adaptation | Trained once, frozen; normalization from one Day-95 session | Trained or refit in the session or on the day of use | – | standard |
| M04 Use-time action | Self-paced, uncued silently mimed commands | Every attempt cued (8) | – | standard |
| M05 Sensors | Two 64-channel ECoG grids; 15 detection channels chosen by beta values and anatomy | Speech-cortex ECoG grids | – | standard |
| M06 Processing and decoding | Beta-energy trough detection; high-gamma InceptionTime ensemble | High-gamma or high-gamma plus low-frequency detectors | – | standard |
| M07 Lexicon and LM | 14-command closed vocabulary, no language model | Closed vocabulary without language model for command sets | – | standard |
| M08 Output | Device commands: lights, music, TV, alerts, weather | Text or audio output | – | standard |
| M09 Confirmation | Keyword activation twice; decoder chosen by application state; screen-free on one day | Screen shows cues or output | – | standard |
| M10 Correction | No correction step in scoring; back command in navigation | Correction command | – | standard |
| M11 Reference construction | Video transcription plus grasp signal | Transcribed own speech | – | standard |
| M12 Evaluation | Median accuracy, chance, false and missed detections per minute | Accuracy with chance level | – | standard |
| M13 Device and cost | Chronic ECoG, one participant with ALS, laboratory sessions | Chronic implant in a speech-impaired user | – | standard |

## Where the claims outrun the evidence

- Screen-free use. The authors write that "BCI use, including initiation of the BCI, did not rely on a screen display" (Sec. 1), yet in the 18 scored sessions the instruction "remained visible" and decoded words appeared on screen (Methods); day 862 showed a menu of all 14 options; day 866 omitted the menu, 12 of 13 correct (Sec. 2.4).
- Prior work. Sec. 1 says silent decoding "required visual displays of timing cues", citing [[6]](#ref-6) and [[2]](#ref-2); true for the second (cross-timed), not for the first's uncued start or [[3]](#ref-3)'s unprompted sentences.
- Headline driver. The same architecture scores 97.10% on 14 commands but 83.78% on 6 (Sec. 2.4), pointing to word distinctiveness, not self-pacing.
- Scoring. Whether missed and false detections enter the accuracy is not stated (Methods); Sec. 2.4 lists 15 entries, "light" twice, for 14 commands.
- Durability. The navigational decoder declined (p = 0.02, Sec. 2.4); "supporting the feasibility of independent home use" (Sec. 3) rests on laboratory sessions. The authors note one participant, residual articulation and mimed rather than covert speech (Sec. 3).

## What the field needs next

- M06: beta-trough, high-gamma-peak and learned detectors on the same mimed sessions.
- M09: screen-free use over many sessions, counting false keyword activations during rest and conversation.

## Questions for the authors

- Is accuracy computed over detected events only, and how were missed detections identified?
- In Fig. 3b, was the trough rule applied unchanged to high gamma, and on day 866 were decoded words still displayed?
- Why does the 14-command decoder outperform the 6-command one, and what is per-word accuracy (Fig. 4e)?

## Appendix: literature search

- Topic M04 intracranial-self-paced-speech-command-control. Inclusion rule: closed-loop decoders turning intracranial recordings during produced, attempted, mimed or imagined speech into output for the user in real time, classified by use-time action (every attempt cued; self-initiated start with cued items; self-paced uncued attempts in any closed-loop use, split by speech mode) and by what the output drives; cued items performed at the user's own pace within a trial count as cued; non-intracranial and peripheral interfaces are outside the setting. Candidates: keyword matches over study records, 223 unique studies (topic table; tier: pattern match), plus a keyword search over all source texts (287 records); every candidate has an include or exclude decision; versions merged by title. Prior population (first public before 2024-10): 14 unique studies. Design counts (confirmed): every attempt cued 8; self-initiated start with cued items 2 [[6]](#ref-6), [[7]](#ref-7); self-paced uncued attempts in some use 4 [[2]](#ref-2), [[9]](#ref-9), [[10]](#ref-10), [[3]](#ref-3), silent 1 [[3]](#ref-3); self-paced silent commands from a closed vocabulary 0; output drives navigation or devices 2. Recall sample of the source-text search: 30 records, 1 in the population (included above), none with self-paced silent commands. Known-item recall: 0.75 (3 of 4 seeds; the missed seed is a scalp-EEG onset detector outside the setting) for the source-text search; 1.0 for the topic table's keyword step. [Concurrent]: [[8]](#ref-8) and two further intracortical or ECoG studies. Papers read at the deciding passages: [[2]](#ref-2), [[6]](#ref-6), [[3]](#ref-3), [[11]](#ref-11), [[7]](#ref-7), [[9]](#ref-9), [[10]](#ref-10), [[8]](#ref-8).
- M06 detection features, same prior population: 4 earlier online neural speech detectors have their features stated in the passages read; high gamma only 2 [[2]](#ref-2), [[11]](#ref-11), high gamma plus 0.3–100 Hz low-frequency signals 2 [[6]](#ref-6), [[7]](#ref-7), beta-band trough 0. Four further detectors are not classified by feature [[4]](#ref-4), [[3]](#ref-3), [[9]](#ref-9) and Moses et al. 2019.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Luo, S., Angrick, M., Coogan, C., Candrea, D. N., Wyse-Sookoo, K., Schippers, A., et al. “Self-paced silent speech brain-computer interface for device control.” *medRxiv*, 2025. doi:[10.1101/2025.04.09.25325542](https://doi.org/10.1101/2025.04.09.25325542). Target. medRxiv v1 posted 10 April 2025; journal version Communications Biology (2026), doi:10.1038/s42003-026-10477-5, with the same headline numbers. [wiki: doi-10.1101-2025.04.09.25325542](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2025.04.09.25325542/article.md)
2. <a id="ref-2"></a>Luo, S., Angrick, M., Coogan, C., Candrea, D. N., Wyse‐Sookoo, K., Shah, S., et al. “Stable Decoding from a Speech BCI Enables Control for an Individual with ALS without Recalibration for 3 Months.” *Advanced Science*, 2023, 10(35), 2304853. doi:[10.1002/advs.202304853](https://doi.org/10.1002/advs.202304853). Prior; same group and participant. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/stable-decoding-from-a-speech-bci-enables-control-for-an-individual-with-als) [wiki: doi-10.1002-advs.202304853](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-advs.202304853/article.md) [wiki: pmc-10724434-stablebci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10724434-stablebci/article.md)
3. <a id="ref-3"></a>Metzger, S. L., Littlejohn, K. T., Silva, A. B., Moses, D. A., Seaton, M. P., Wang, R., et al. “A high-performance neuroprosthesis for speech decoding and avatar control.” *Nature*, 2023, 620(7976), 1037-1046. doi:[10.1038/s41586-023-06443-4](https://doi.org/10.1038/s41586-023-06443-4). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control) [wiki: doi-10.1038-s41586-023-06443-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06443-4/article.md)
4. <a id="ref-4"></a>Moses, D. A., Metzger, S. L., Liu, J. R., Anumanchipalli, G. K., Makin, J. G., Sun, P. F., et al. “Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria.” *New England Journal of Medicine*, 2021, 385(3), 217-227. doi:[10.1056/NEJMoa2027540](https://doi.org/10.1056/NEJMoa2027540). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria) [wiki: doi-10.1056-nejmoa2027540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2027540/article.md) [wiki: pmc-8972947-nejmspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8972947-nejmspeech/article.md)
5. <a id="ref-5"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620(7976), 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). Prior; first public as bioRxiv 10.1101/2023.01.21.524489 (January 2023). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md) [wiki: pmc-10468393-neuroprosthesis](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10468393-neuroprosthesis/article.md)
6. <a id="ref-6"></a>Metzger, S. L., Liu, J. R., Moses, D. A., Dougherty, M. E., Seaton, M. P., Littlejohn, K. T., et al. “Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis.” *Nature Communications*, 2022, 13(1), 6510. doi:[10.1038/s41467-022-33611-3](https://doi.org/10.1038/s41467-022-33611-3). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa) [wiki: doi-10.1038-s41467-022-33611-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-022-33611-3/article.md) [wiki: pmc-9643551-bravospell](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9643551-bravospell/article.md) [wiki: pmc-9643551-bravospelling](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9643551-bravospelling/article.md)
7. <a id="ref-7"></a>Silva, A. B., Liu, J. R., Metzger, S. L., Bhaya-Grossman, I., Dougherty, M. E., Seaton, M. P., et al. “A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages.” *Nature Biomedical Engineering*, 2024, 8(8), 977-991. doi:[10.1038/s41551-024-01207-5](https://doi.org/10.1038/s41551-024-01207-5). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages) [wiki: doi-10.1038-s41551-024-01207-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41551-024-01207-5/article.md)
8. <a id="ref-8"></a>Kunz, E. M., Abramovich Krasa, B., Kamdar, F., Avansino, D. T., Hahn, N., Yoon, S., et al. “Inner speech in motor cortex and implications for speech neuroprostheses.” *Cell*, 2025, 188(17), 4658-4673.e17. doi:[10.1016/j.cell.2025.06.015](https://doi.org/10.1016/j.cell.2025.06.015). Concurrent; first public as bioRxiv 10.1101/2024.10.04.616375 (October 2024). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inner-speech-in-motor-cortex-and-implications-for-speech-neuroprostheses) [wiki: doi-10.1016-j.cell.2025.06.015](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.cell.2025.06.015/article.md) [wiki: cell-40816265-innersp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cell-40816265-innersp/article.md) [wiki: pmc-12360486-inner-motor](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-inner-motor/article.md) [wiki: pmc-12360486-innermtrcx](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-innermtrcx/article.md) [wiki: pmc-12360486-innercell](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-innercell/article.md) [wiki: doi-10.1101-2024.10.04.616375](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.10.04.616375/article.md)
9. <a id="ref-9"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An Accurate and Rapidly Calibrating Speech Neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609-618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). Prior; first public as medRxiv 10.1101/2023.12.26.23300110 (26 December 2023). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: doi-10.1056-NEJMoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-NEJMoa2314132/article.md) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md) [wiki: pmc-11328962-rapidcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11328962-rapidcal/article.md)
10. <a id="ref-10"></a>Wairagkar, M., Card, N. S., Singer-Clark, T., Hou, X., Iacobacci, C., Miller, L. M., et al. “An instantaneous voice-synthesis neuroprosthesis.” *Nature*, 2025, 644(8075), 145-152. doi:[10.1038/s41586-025-09127-3](https://doi.org/10.1038/s41586-025-09127-3). Prior; first public as bioRxiv 10.1101/2024.08.14.607690 (August 2024). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-instantaneous-voice-synthesis-neuroprosthesis) [wiki: pmc-12369848-voice-synth-np](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12369848-voice-synth-np/article.md) [wiki: pmc-12369848-voicesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12369848-voicesynth/article.md) [wiki: doi-10.1101-2024.08.14.607690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.08.14.607690/article.md) [wiki: pmc-11370360-instvoice](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11370360-instvoice/article.md)
11. <a id="ref-11"></a>Angrick, M., Luo, S., Rabbani, Q., Candrea, D. N., Shah, S., Milsap, G. W., et al. “Online speech synthesis using a chronically implanted brain–computer interface in an individual with ALS.” *Scientific Reports*, 2024, 14(1), 9617. doi:[10.1038/s41598-024-60277-2](https://doi.org/10.1038/s41598-024-60277-2). Prior; same group and participant; first public as medRxiv preprint (July 2023). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/online-speech-synthesis-using-a-chronically-implanted-brain-computer-interface-in-an-individual-with) [wiki: doi-10.1038-s41598-024-60277-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-024-60277-2/article.md) [wiki: pmc-11053081-als-ecog-synth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11053081-als-ecog-synth/article.md) [wiki: pmc-11053081-onlinesyn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11053081-onlinesyn/article.md)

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
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M04/intracranial-self-paced-speech-command-control.csv`](../../components/M04/intracranial-self-paced-speech-command-control.csv): M04 topic "intracranial-self-paced-speech-command-control", every candidate paper with its decision (5595 slot-filled, 223 pattern match, usual design in 7, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
