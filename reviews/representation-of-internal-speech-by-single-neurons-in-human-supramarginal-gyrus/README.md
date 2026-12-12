# Representation of internal speech by single neurons in human supramarginal gyrus

Sarah K. Wandelt, David A. Bjånes, Kelsie Pejsa, Brian Lee, Charles Liu, Richard A. Andersen. Nature Human Behaviour 8(6), 1136–1149 (2024). [doi:10.1038/s41562-024-01867-y](https://doi.org/10.1038/s41562-024-01867-y); preprint [doi:10.1101/2022.11.02.22281775](https://doi.org/10.1101/2022.11.02.22281775)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued internal speech of 8 words | Cued imagined trials |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Cue-defined word labels | Cued labels |  | ● Standard (Unchanged.) |
| M03 Train / calibrate | Per-participant LDA, refit after each online run | Per-participant fit |  | ● Standard (Unchanged.) |
| M04 Use-time act | Online 8-word internal speech, LDA | Offline decoding, of 8 | 6 of 8,995 | ● Standard (Online covert word classes have an fNIRS prior; participant 2 replicates weakly.) |
| M05 Sensing | Utah arrays in SMG (S1 as control) | Surface ECoG, of 8 | 6 of 8,995 | ● Standard (Single units and SMG arrays have priors.) |
| M06 Decoding | Firing rates, PCA and LDA, 8 classes | Closed-set classification |  | ● Standard (Unchanged.) |
| M07 Runtime aids | None | None |  | ● Standard (Unchanged.) |
| M08 Output | One of 8 words on screen | Class label |  | ● Standard (Unchanged.) |
| M09 Confirmation | Correct or wrong colour feedback | None |  | – Not applicable (Cued trials.) |
| M10 Correction | None | None |  | – Not applicable (Cued trials.) |
| M11 Eval reference | Prompted word | Prompt labels |  | ● Standard (Unchanged.) |
| M12 Evaluation | Leave-one-out within session; online runs; S1 and audio control | Within-participant CV, of 8 | 5 of 8,995 | ● Standard (No EMG; no held-out session.) |
| M13 Hardware & limits | Percutaneous Utah arrays, 2 participants | Clinical implants |  | ● Standard (Unchanged.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the site (M05: Utah arrays in supramarginal gyrus, SMG), the use-time action (M04: online eight-word internal speech) and, incidentally, the evaluation (M12). All three are standard: single units had decoded covert phonemes in an intact participant months earlier [[2]](#ref-2), the same group had decoded spoken words from SMG arrays [[3]](#ref-3), and online covert word classification with a linear discriminant existed in fNIRS [[4]](#ref-4). The pairing is new and participant 1 carries it: 79% online over eight words in the 5 runs with 16–20 training repetitions per word (59% in the other 8; chance 12.5%), where none of the 8 intracranial priors classified words online (Appendix). Participant 2 reaches 23% online and 24% offline, so the site works, unreliably (§Abstract). The strongest confound is cue carry-over: word identity is decodable at 46% in the cue phase and 31% in the delay before internal speech (Figure 5a), and every online trial starts with the written word. Overt leakage is argued from audio and S1 arm and hand arrays, without EMG (§Discussion).

## Against the field, component by component

### M05 Sensors: intracortical arrays in SMG

**Usual approach:** Of 8 intracranial imagined-speech decoders first public before 2022-05, 6 read surface ECoG [[5]](#ref-5), [[6]](#ref-6), 1 sEEG [[7]](#ref-7) and 1 single units from penetrating electrodes in speech motor cortex of an intact participant [[2]](#ref-2); none of the 8 has an array in SMG (Appendix).

**State of the art:** [later] In 2025, inner speech of seven words was decoded above chance (14.3%, offline) from inferior 6v arrays in three participants with dysarthria [[8]](#ref-8); that site is ventral motor cortex, not SMG.

The authors write: "While, to our knowledge, internal speech has not previously been decoded from SMG, evidence for internal speech representation in the SMG exists." (§Introduction) This holds against the 8 priors (Appendix). Replication is thin (55% and 24% offline), and the authors themselves say pre-surgical mapping "may be required to determine the best candidate implant locations within the SMG" (§Discussion). Verdict: standard.

### M04 Use-time action: online classification of internal speech

**Usual approach:** 6 of the 8 priors work offline; the 2 online ones steer a cursor with imagined phoneme versus rest [[9]](#ref-9) or synthesise audio the target calls "not discernable" (§Introduction) [[7]](#ref-7) (Appendix). In fNIRS, covert "yes", "no" and rest were classified online; 9 of 12 participants above chance, 83.8% in the final block [[4]](#ref-4).

**State of the art:** [later] In 2025, inner-speech sentences were decoded online at 24%, 14% and 33% word error rate on a 50-word vocabulary in three participants with dysarthria [[8]](#ref-8) (intracortical, language model, attempted-speech data added in training). Not comparable with eight-way accuracy; no gap is computed.

Participant 2 averages 23% over 7 runs (§Results). Not ahead: fNIRS classified covert words online first [[4]](#ref-4), and participant 2 replicates only weakly. Verdict: standard.

### M12 Evaluation: test partition and overt-leakage control

**Usual approach:** Of the 8 priors, 5 use within-participant cross-validation [[6]](#ref-6), 1 applies an overt-trained model to covert trials [[10]](#ref-10) and 2 test online; none holds out a session or mentions EMG (term search, Appendix). The paper does likewise: leave-one-out within sessions, online runs refit after each run (§Results).

**State of the art:** [later] In 2026, an HD-ECoG speech-imagery study used video and audio surveillance in nine participants and orofacial EMG in four, at median 80.4% syllable accuracy (chance 16.7%) [[11]](#ref-11).

The authors remove 3 trials with audible speech and state that S1 "served as a control for synchronized face and lip movements" (§Discussion). Their S1 arrays lie in arm and hand cortex and respond to vocalized speech (§Discussion), so they cannot rule out sub-audible articulation<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued internal speech of 8 words | Cued imagined trials | – | standard |
| M02 Training-only supervision | Cue-defined word labels | Cued labels | – | standard |
| M03 Training and adaptation | Per-participant LDA, refit after each online run | Per-participant fit | – | standard |
| M04 Use-time action | Online 8-word internal speech, LDA | Offline decoding, of 8 (confirmed 6) | [[8]](#ref-8) (2025): 14-33% WER, 50 words, attempted-speech data in training | standard |
| M05 Sensors | Utah arrays in SMG (S1 as control) | Surface ECoG, of 8 (confirmed 6) | [[8]](#ref-8) (2025): inner speech from inferior 6v arrays, offline | standard |
| M06 Processing and decoding | Firing rates, PCA and LDA, 8 classes | Closed-set classification | – | standard |
| M07 Lexicon and LM | None | None | – | standard |
| M08 Output | One of 8 words on screen | Class label | – | standard |
| M09 Confirmation | Correct or wrong colour feedback | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted word | Prompt labels | – | standard |
| M12 Evaluation | Leave-one-out within session; online runs; S1 and audio control | Within-participant CV, of 8 (confirmed 5) | [[11]](#ref-11) (2026): orofacial EMG in 4 of 9 | standard |
| M13 Device and cost | Percutaneous Utah arrays, 2 participants | Clinical implants | – | standard |

## Where the claims outrun the evidence

- Cue carry-over: participant 1 decodes 46% offline in the cue phase, 31% and 34% in the delays, against 55% in the internal phase (Fig. 5a). The authors argue the internal phase exceeds the delay, so they "did not simply decode sustained activity from the cue phase" (§Discussion), and that cue and internal similarity "may stem from internal speech activation during the silent reading of the cue" (§Results). A higher internal score does not show the cue adds nothing<!--calc-->, and no condition shows the cue without internal speech.
- "We averaged 79%" (§Abstract) covers the 5 runs with 16–20 repetitions per word; the other 8 average 59% (P = 0.029, Fig. 5b); all 13 runs average about 67%<!--calc-->.
- "High-performance" (§Abstract) rests on participant 1 (participant 2: 23% online).
- Strategy robustness rests on a four-word task (94% highest, chance 25%) on one session day and self-report (§Methods).

## What the field needs next

- M04: a cue-only control (written word, delay, distractor task) decoded with the same model.
- M12: orofacial EMG during internal speech; a frozen decoder tested on a held-out session day.
- M05: SMG against ventral premotor arrays in the same participant.

## Questions for the authors

- What do the ventral premotor arrays (both participants, §Methods) and participant 2's primary motor array give for internal speech?
- Were participant 2's nine written-cue sessions (§Results) recorded on seven days (§Methods)?

## Appendix: literature search

Setting for all three topics: human intracranial (surface ECoG, sEEG or depth, intracortical) decoders of imagined, covert, inner or internal speech, from one population; attempted speech by paralysed users excluded, e.g. Guenther 2009, online intracortical speech synthesis [[12]](#ref-12) (the target's ref. 19), and Brumberg 2011, offline phoneme classification from intracortical spike clusters [[13]](#ref-13). Target first public 2022-11 (medRxiv preprint, participant 1 only; participant 2 data from January 2023, Methods); prior = first public before 2022-05, [concurrent] = 2022-05 to 2023-05. Term search of the study records (intracranial term and imagined-speech term): 89 unique studies, 84 after merging versions, each decided: 7 prior decoders included; 18 prior excluded (reviews 9, overt only 2, scalp EEG 2, no decoder 2, listening only 2, MEG 1); 7 [concurrent] excluded, among them one decoder in the setting [[14]](#ref-14); 51 later; the target. A whole-collection term search (microelectrode, Utah-array, intracortical, single-unit or microwire terms within 300 characters of imagined, inner, internal or covert speech, reference lists removed) gave 79 unique studies, 26 dated up to 2022, all 26 passages read: one decoder in the setting added [[2]](#ref-2), one 2012 thesis on a locked-in participant excluded, the rest mentions. Prior population: 8 unique studies. Same-group work: [[3]](#ref-3) (vocalized speech, SMG), read; earlier parietal studies of the group cited in the target (motor imagery, written action verbs, memory) decode no speech. Unclassified: 0.

- M05 intracranial-imagined-speech-sensor-and-site. Inclusion rule: the setting; design compared: sensor type and site; ECoG grids with SMG contacts count as surface ECoG. Counts: slot-filled 7329, term search 89 (unique studies). Designs (confirmed, of 8): surface ECoG 6 [[5]](#ref-5), [[10]](#ref-10), [[15]](#ref-15), [[6]](#ref-6), [[16]](#ref-16), [[9]](#ref-9); sEEG 1 [[7]](#ref-7); penetrating electrodes with single units 1 [[2]](#ref-2); array in SMG 0. Known-item recall 1.0 (7 seeds). Read: [[2]](#ref-2), [[3]](#ref-3), [[7]](#ref-7), [[9]](#ref-9), [[6]](#ref-6) (priors); [[8]](#ref-8) (state of the art, [later]).
- M04 intracranial-imagined-speech-online-word-decoding. Inclusion rule: the setting; design compared: offline or online operation and output; other signals read as deciding priors, not counted. Counts: slot-filled 5595, term search 89 (unique studies). Designs (confirmed, of 8): offline 6; online 2; closed-set classification 5 (offline); reconstruction or synthesis 2; online classification of item identity 0. Outside the setting: [[4]](#ref-4) (fNIRS, online, 12 participants). Known-item recall 1.0 (7 seeds). Read: [[9]](#ref-9), [[7]](#ref-7), [[4]](#ref-4), [[6]](#ref-6), [[2]](#ref-2) (priors); [[8]](#ref-8) (state of the art, [later]).
- M12 intracranial-imagined-speech-evaluation-and-leakage-control. Inclusion rule: the setting; design compared: test partition, and EMG as articulator control (term mentions). Counts: slot-filled 6960, term search 89 (unique studies). Designs (confirmed, of 8): within-participant cross-validation 5; overt-trained model on covert trials 1; online test 2; held-out session or participant 0; EMG mentioned 0 (term search). Known-item recall 1.0 (7 seeds). Read: the priors above; [[11]](#ref-11) (state of the art, [later]).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wandelt, S. K., Bjånes, D. A., Pejsa, K., Lee, B., Liu, C., Andersen, R. A. “Representation of internal speech by single neurons in human supramarginal gyrus.” *Nature Human Behaviour*, 2024, 8(6), 1136-1149. doi:[10.1038/s41562-024-01867-y](https://doi.org/10.1038/s41562-024-01867-y). Target. First public as medRxiv preprint doi:10.1101/2022.11.02.22281775 (2022-11-05), titled Online internal speech decoding from single neurons in a human participant, with participant 1 only. [wiki: doi-10.1038-s41562-024-01867-y](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41562-024-01867-y/article.md) [wiki: pmc-11199147-internalsmg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11199147-internalsmg/article.md)
2. <a id="ref-2"></a>Ganesh, A., Cervantes, A. J., Kennedy, P. R. “Slow Firing Single Units Are Essential for Optimal Decoding of Silent Speech.” *Frontiers in Human Neuroscience*, 2022, 16, 874199. doi:[10.3389/fnhum.2022.874199](https://doi.org/10.3389/fnhum.2022.874199). Prior; first public as Research Square preprint doi:10.21203/rs.3.rs-1196637/v1 (2022-01-03). [wiki: pmc-9382878-slowfiring](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9382878-slowfiring/article.md) [wiki: doi-10.3389-fnhum.2022.874199](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2022.874199/article.md) [wiki: doi-10.21203-rs.3.rs-1196637-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1196637-v1/article.md) [wiki: pmc-9382878-slowunits](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9382878-slowunits/article.md)
3. <a id="ref-3"></a>Wandelt, S. K., Kellis, S., Bjånes, D. A., Pejsa, K., Lee, B., Liu, C., et al. “Decoding grasp and speech signals from the cortical grasp circuit in a tetraplegic human.” *Neuron*, 2022, 110(11), 1777-1787.e3. doi:[10.1016/j.neuron.2022.03.009](https://doi.org/10.1016/j.neuron.2022.03.009). Prior; same group; first public as bioRxiv preprint doi:10.1101/2021.10.29.466528 (2021-11-01). [wiki: pmc-9186423-graspspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9186423-graspspeech/article.md)
4. <a id="ref-4"></a>Rezazadeh Sereshkeh, A., Yousefi, R., Wong, A. T., Chau, T. “Online classification of imagined speech using functional near-infrared spectroscopy signals.” *Journal of Neural Engineering*, 2019, 16(1), 016005. doi:[10.1088/1741-2552/aae4b9](https://doi.org/10.1088/1741-2552/aae4b9). arXiv:[1809.00395](https://arxiv.org/abs/1809.00395). Prior; first public as arXiv:1809.00395 (2018-09). [wiki: arxiv-1809.00395](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.00395/article.md)
5. <a id="ref-5"></a>Pei, X., Barbour, D. L., Leuthardt, E. C., Schalk, G. “Decoding vowels and consonants in spoken and imagined words using electrocorticographic signals in humans.” *Journal of Neural Engineering*, 2011, 8(4), 046028. doi:[10.1088/1741-2560/8/4/046028](https://doi.org/10.1088/1741-2560/8/4/046028). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-vowels-and-consonants-in-spoken-and-imagined-words-using-electrocorticographic-signals-in-h) [wiki: pmc-3772685-vowelcons](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3772685-vowelcons/article.md) [wiki: doi-10.1088-1741-2560-8-4-046028](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-8-4-046028/article.md)
6. <a id="ref-6"></a>Martin, S., Brunner, P., Iturrate, I., Millán, J. d. R., Schalk, G., Knight, R. T., et al. “Word pair classification during imagined speech using direct brain recordings.” *Scientific Reports*, 2016, 6, 25803. doi:[10.1038/srep25803](https://doi.org/10.1038/srep25803). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/word-pair-classification-during-imagined-speech-using-direct-brain-recordings) [wiki: doi-10.1038-srep25803](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-srep25803/article.md) [wiki: pmc-4863149-ecog-word-pairs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4863149-ecog-word-pairs/article.md) [wiki: pmc-pmc4863149](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc4863149/article.md)
7. <a id="ref-7"></a>Angrick, M., Ottenhoff, M. C., Diener, L., Ivucic, D., Ivucic, G., Goulis, S., et al. “Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity.” *Communications Biology*, 2021, 4, 1055. doi:[10.1038/s42003-021-02578-0](https://doi.org/10.1038/s42003-021-02578-0). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi) [wiki: doi-10.1038-s42003-021-02578-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-021-02578-0/article.md) [wiki: pmc-8460739-realtimesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8460739-realtimesynth/article.md)
8. <a id="ref-8"></a>Kunz, E. M., Abramovich Krasa, B., Kamdar, F., Avansino, D. T., Hahn, N., Yoon, S., et al. “Inner speech in motor cortex and implications for speech neuroprostheses.” *Cell*, 2025, 188(17), 4658-4673.e17. doi:[10.1016/j.cell.2025.06.015](https://doi.org/10.1016/j.cell.2025.06.015). First public as bioRxiv preprint doi:10.1101/2024.10.04.616375 (2024-10-05). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inner-speech-in-motor-cortex-and-implications-for-speech-neuroprostheses) [wiki: doi-10.1016-j.cell.2025.06.015](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.cell.2025.06.015/article.md) [wiki: doi-10.1101-2024.10.04.616375](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.10.04.616375/article.md) [wiki: cell-40816265-innersp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cell-40816265-innersp/article.md) [wiki: pmc-12360486-inner-motor](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-inner-motor/article.md) [wiki: pmc-12360486-innercell](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-innercell/article.md) [wiki: pmc-12360486-innermtrcx](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-innermtrcx/article.md)
9. <a id="ref-9"></a>Leuthardt, E. C., Gaona, C., Sharma, M., Szrama, N., Roland, J., Freudenberg, Z., et al. “Using the electrocorticographic speech network to control a brain-computer interface in humans.” *Journal of Neural Engineering*, 2011, 8(3), 036004. doi:[10.1088/1741-2560/8/3/036004](https://doi.org/10.1088/1741-2560/8/3/036004). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/using-the-electrocorticographic-speech-network-to-control-a-brain-computer-interface-in-humans) [wiki: doi-10.1088-1741-2560-8-3-036004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-8-3-036004/article.md)
10. <a id="ref-10"></a>Martin, S., Brunner, P., Holdgraf, C., Heinze, H., Crone, N. E., Rieger, J., et al. “Decoding spectrotemporal features of overt and covert speech from the human cortex.” *Frontiers in Neuroengineering*, 2014, 7, 14. doi:[10.3389/fneng.2014.00014](https://doi.org/10.3389/fneng.2014.00014). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spectrotemporal-features-of-overt-and-covert-speech-from-the-human-cortex) [wiki: doi-10.3389-fneng.2014.00014](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fneng.2014.00014/article.md) [wiki: pmc-4034498-overtcovert](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4034498-overtcovert/article.md)
11. <a id="ref-11"></a>Zhao, Z., Wang, Z., Liu, Y., Qian, Y., Yin, Y., Gao, X., et al. “A neural architecture for imagined and overt speech motor dynamics.” *Nature Neuroscience*, 2026, 29(12), 3116-3129. doi:[10.1038/s41593-026-02456-0](https://doi.org/10.1038/s41593-026-02456-0). Published online 2026-09. [later] [wiki: natneuro-02456-motordyn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/natneuro-02456-motordyn/article.md)
12. <a id="ref-12"></a>Guenther, F. H., Brumberg, J. S., Wright, E. J., Nieto-Castanon, A., Tourville, J. A., Panko, M., et al. “A Wireless Brain-Machine Interface for Real-Time Speech Synthesis.” *PLoS ONE*, 2009, 4(12), e8218. doi:[10.1371/journal.pone.0008218](https://doi.org/10.1371/journal.pone.0008218). Attempted speech; outside the imagined-speech setting. Cited by the target as ref. 19. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-wireless-brain-machine-interface-for-real-time-speech-synthesis) [wiki: doi-10.1371-journal.pone.0008218](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0008218/article.md)
13. <a id="ref-13"></a>Brumberg, J. S., Wright, E. J., Andreasen, D. S., Guenther, F. H., Kennedy, P. R. “Classification of Intended Phoneme Production from Chronic Intracortical Microelectrode Recordings in Speech-Motor Cortex.” *Frontiers in Neuroscience*, 2011, 5, 65. doi:[10.3389/fnins.2011.00065](https://doi.org/10.3389/fnins.2011.00065). Attempted speech; outside the imagined-speech setting. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/classification-of-intended-phoneme-production-from-chronic-intracortical-microelectrode-recordings-i) [wiki: pmc-3096823-phoneme-intracortical](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3096823-phoneme-intracortical/article.md) [wiki: pmc-3096823-phonintent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3096823-phonintent/article.md)
14. <a id="ref-14"></a>Soroush, P. Z., Herff, C., Ries, S. K., Shih, J. J., Schultz, T., Krusienski, D. J. “The Nested Hierarchy of Overt, Mouthed, and Imagined Speech Activity Evident in Intracranial Recordings.” *bioRxiv*, 2022. doi:[10.1101/2022.08.04.502829](https://doi.org/10.1101/2022.08.04.502829). Journal version NeuroImage 269:119913 (2023), doi:10.1016/j.neuroimage.2023.119913. [concurrent] [wiki: doi-10.1101-2022.08.04.502829](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.08.04.502829/article.md)
15. <a id="ref-15"></a>Ikeda, S., Shibata, T., Nakano, N., Okada, R., Tsuyuguchi, N., Ikeda, K., et al. “Neural decoding of single vowels during covert articulation using electrocorticography.” *Frontiers in Human Neuroscience*, 2014, 8, 125. doi:[10.3389/fnhum.2014.00125](https://doi.org/10.3389/fnhum.2014.00125). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neural-decoding-of-single-vowels-during-covert-articulation-using-electrocorticography) [wiki: pmc-3945950-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3945950-covertvowel/article.md) [wiki: doi-10.3389-fnhum.2014.00125](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2014.00125/article.md) [wiki: pmc-3945950-covertvowl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3945950-covertvowl/article.md)
16. <a id="ref-16"></a>Proix, T., Delgado Saa, J., Christen, A., Martin, S., Pasley, B. N., Knight, R. T., et al. “Imagined speech can be decoded from low- and cross-frequency intracranial EEG features.” *Nature Communications*, 2022, 13, 48. doi:[10.1038/s41467-021-27725-3](https://doi.org/10.1038/s41467-021-27725-3). Prior; first public as bioRxiv preprint doi:10.1101/2021.01.26.428315. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/imagined-speech-can-be-decoded-from-low-and-cross-frequency-intracranial-eeg-features) [wiki: doi-10.1038-s41467-021-27725-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-021-27725-3/article.md) [wiki: doi-10.1101-2021.01.26.428315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2021.01.26.428315/article.md) [wiki: pmc-8748882-cfc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8748882-cfc/article.md) [wiki: pmc-8748882-imaginedecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8748882-imaginedecog/article.md) [wiki: pmc-8748882-lcf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8748882-lcf/article.md)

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
- [`components/M04/intracranial-imagined-speech-online-word-decoding.csv`](../../components/M04/intracranial-imagined-speech-online-word-decoding.csv): M04 topic "intracranial-imagined-speech-online-word-decoding", every candidate paper with its decision (5595 slot-filled, 89 pattern match, usual design in 6, 6 read in full)
- [`components/M05/intracranial-imagined-speech-sensor-and-site.csv`](../../components/M05/intracranial-imagined-speech-sensor-and-site.csv): M05 topic "intracranial-imagined-speech-sensor-and-site", every candidate paper with its decision (7329 slot-filled, 89 pattern match, usual design in 6, 6 read in full)
- [`components/M12/intracranial-imagined-speech-evaluation-and-leakage-control.csv`](../../components/M12/intracranial-imagined-speech-evaluation-and-leakage-control.csv): M12 topic "intracranial-imagined-speech-evaluation-and-leakage-control", every candidate paper with its decision (6960 slot-filled, 89 pattern match, usual design in 5, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores and cross-language pretraining are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A brain-to-text framework of decoding natural tonal sentences](../a-brain-to-text-framework-of-decoding-natural-tonal-sentences/) (2024). With a concurrent sEEG preprint, first character-level decoding of Mandarin sentences from brain implants (14-25% word error), but the language model includes the test sentences.
- [A hybrid neural network based on the small-world network for inner speech recognition](../a-hybrid-neural-network-based-on-the-small-world-network-for-inner-speech-recognition/) (2024). Below the best of its time: 27.66% on four inner-speech words vs 36.1% before; its spiking small-world front end is never shown to add anything, and its comparison table mixes recordings.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding and autoencoder guidance are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables](../adaptive-lda-classifier-enhances-real-time-control-of-an-eeg-brain-computer-interface-for-decoding-i/) (2024). Online EEG control of two imagined syllables: 55.7% adaptive vs 52.3% static per 500-ms window, no prior on the same measure; first controlled online test, but per-person tuning is scored in-sample.
- [ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals](../adt-network-a-novel-nonlinear-method-for-decoding-speech-envelopes-from-eeg-signals/) (2024). Below the best earlier envelope decoder: r 0.168 beats HappyQuokka only after its subject conditioner is removed (0.159; 0.185 as designed); the anticausal mask helps but the code does not enforce it.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
