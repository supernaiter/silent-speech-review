# Spelling interface using intracortical signals in a completely locked-in patient enabled via auditory neurofeedback training

Chaudhary, U., Vlachos, I., Zimmermann, J. B., Espinosa, A., Tonin, A., et al. · Nature Communications 13, 1236 · 2022 (first public medRxiv, June 2020) · [doi:10.1038/s41467-022-28859-8](https://doi.org/10.1038/s41467-022-28859-8)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Auditory neurofeedback: match high or low target tones | Cued attempted or imagined movement |  | ● Standard (Attempted and imagined movements gave no consistent responses; neurofeedback from day 86.) |
| M02 Teacher signal | Target tone (high or low) as the label | Cue-timed labels |  | ● Standard (Typically 10 high and 10 low targets per block.) |
| M03 Train / calibrate | Daily baseline, manual channel selection and recalibration | Per-user decoder calibration |  | ● Standard (Firing rates varied within a day; normalization bounds not reported.) |
| M04 Use-time act | Auditory-only: spoken options, tone feedback of firing rate | Visual stimuli or feedback; of 23 prior | 14 of 23 | ● Standard (Auditory operation in 7 prior studies, including an auditory P300 speller (Kübler 2009) and intracortical auditory feedback (Guenther 2009).) |
| M05 Sensing | Two 64-electrode arrays, SMA and primary motor cortex; 1 to 4 channels used | Intracortical arrays or ECoG |  | ● Standard (Spike threshold crossings at 4.5 times RMS.) |
| M06 Decoding | Normalized spike rate of 1 to 4 channels mapped to a tone, hold threshold | Multichannel decoder |  | ● Standard (Multichannel decoding not implemented after unsuccessful attempts (authors).) |
| M07 Runtime aids | Letter groups ordered by German letter frequency | Speller layout, word prediction in some |  | ● Standard (Word prediction present in the released code; use not stated.) |
| M08 Output | Free-spelled German and English sentences, 1.08 characters per minute | Binary yes/no answers; of 7 prior CLIS studies | 4 of 7 | ▲ Ahead (First spelled text in CLIS; 44 of 107 speller days intelligible; 3 prior CLIS studies obtained no communication.) |
| M09 Confirmation | Yes or No to each spoken letter group and letter | Scanning selection |  | ● Standard (End-program option among 30 selections.) |
| M10 Correction | Delete option among the selections | Delete key |  | ● Standard (Phrase editing requested by the patient on day 295.) |
| M11 Eval reference | Intelligibility rated 0 to 2 by three of the authors | Copy-spelling targets |  | ● Standard (No blinding reported.) |
| M12 Evaluation | Neurofeedback accuracy with 50% chance; characters per minute; ITR | Online accuracy and rate |  | ● Standard (No chance reference for the speller output.) |
| M13 Hardware & limits | Percutaneous pedestal; home sessions run by investigators, partly remote | Laboratory or supervised home sessions |  | ● Standard (Not ready for use by family or caretakers (authors).) |

</details>

## Verdict

At first public in June 2020 this was the first spelled text from a person in the completely locked-in state (CLIS), 0.92 characters per minute, with comprehensible output on 20 of 42 speller days [[1]](#ref-1), where the best prior CLIS result was a yes/no answer: 9 and 7 of 10 known-answer questions, 38 s each, by two of three CLIS patients [[2]](#ref-2); the 2022 version reports 1.08 characters per minute on 44 of 107 days, and the one later CLIS study among 13 later locked-in communication studies (Appendix) still reports Yes/No answers only [[3]](#ref-3). The output level is ahead as a first demonstration; the auditory-only operation is standard, used in 7 of 23 earlier locked-in studies (Appendix), including an auditory speller [[4]](#ref-4) and intracortical auditory feedback [[5]](#ref-5). The claim that no earlier technology gave any voluntary communication in CLIS is too strong against [[2]](#ref-2) and [[6]](#ref-6). The CLIS status and the intelligibility ratings by three of the authors carry the main claim and are its weakest parts.

## Against the field, component by component

### M08 Output: spelled sentences in CLIS

**Usual approach:** Of 7 earlier studies with a completely locked-in or completely paralysed participant, 4 obtained binary answers and 3 no communication; none spelled text (Appendix). The answers were fNIRS yes/no above 70% in a now-retracted report [[7]](#ref-7), vibrotactile P300 answers [[2]](#ref-2) and SSVEP answers judged possibly unreliable [[6]](#ref-6); semantic conditioning was unreliable in its CLIS patient [[8]](#ref-8). Spelled text came from 12 of 23 earlier studies (Appendix), none in CLIS, such as the ECoG click speller at 33 s per letter [[9]](#ref-9).

**State of the art:** In 2025 the only later CLIS study among 13 (Appendix), an EEG system with auditory feedback, reports Yes/No answers, assistive questions above chance in all sessions [[3]](#ref-3) [later]; no later study reports text from a person in CLIS.

Against the CLIS priors the gain is one level of output, to 5747 intelligible characters (Results). The rate is about 1.7 times below [[9]](#ref-9) and 23 times below the 24.4 correct characters per minute of a prior intracortical typist with ALS [[10]](#ref-10)<!--calc-->, but those users had vision and residual movement, so the gap mixes patient state with design. Repetition is across days, not people: 44 of 107 speller days gave intelligible output (Fig. 4). Verdict: ahead, as a first demonstration (rule c), with the closest prior [[2]](#ref-2).

### M04 Operation: auditory-only cues and feedback

**Usual approach:** 14 of 23 earlier studies present visual options or feedback (Appendix). Auditory operation preceded this paper in 7, four with CLIS participants; an auditory P300 speller had been tested in four end-stage patients [[4]](#ref-4), and the intracortical vowel synthesizer of [[5]](#ref-5) gave a locked-in user auditory feedback within 50 ms. The paper maps the summed normalized spike rate of one to four channels to a tone the patient raises or lowers (Methods).

**State of the art:** In 2025 a [later] auditory-feedback EEG system gave a CLIS patient Yes/No answers above chance in all sessions on assistive questions [[3]](#ref-3); in patients who were not in CLIS, a [later] auditory interface reached 100% online only in two people with ALS [[11]](#ref-11).

Verdict: standard; the authors themselves state that multichannel decoding was not implemented after unsuccessful attempts (Discussion).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Auditory neurofeedback: match high or low target tones | Cued attempted or imagined movement | – | standard |
| M02 Training-only supervision | Target tone (high or low) as the label | Cue-timed labels | – | standard |
| M03 Training and adaptation | Daily baseline, manual channel selection and recalibration | Per-user decoder calibration | – | standard |
| M04 Use-time action | Auditory-only: spoken options, tone feedback of firing rate | Visual stimuli or feedback; of 23 prior (14) | [[3]](#ref-3) (2025): auditory-feedback EEG Yes/No in CLIS, above chance in all sessions | standard |
| M05 Sensors | Two 64-electrode arrays, SMA and primary motor cortex; 1 to 4 channels used | Intracortical arrays or ECoG | – | standard |
| M06 Processing and decoding | Normalized spike rate of 1 to 4 channels mapped to a tone, hold threshold | Multichannel decoder | – | standard |
| M07 Lexicon and LM | Letter groups ordered by German letter frequency | Speller layout, word prediction in some | – | standard |
| M08 Output | Free-spelled German and English sentences, 1.08 characters per minute | Binary yes/no answers; of 7 prior CLIS studies (4) | [[3]](#ref-3) (2025): Yes/No answers only in CLIS | ahead |
| M09 Confirmation | Yes or No to each spoken letter group and letter | Scanning selection | – | standard |
| M10 Correction | Delete option among the selections | Delete key | – | standard |
| M11 Reference construction | Intelligibility rated 0 to 2 by three of the authors | Copy-spelling targets | – | standard |
| M12 Evaluation | Neurofeedback accuracy with 50% chance; characters per minute; ITR | Online accuracy and rate | – | standard |
| M13 Device and cost | Percutaneous pedestal; home sessions run by investigators, partly remote | Laboratory or supervised home sessions | – | standard |

## Where the claims outrun the evidence

- No existing assistive technology had provided voluntary communication in CLIS (Introduction): two earlier EEG studies report CLIS patients answering yes/no questions [[2]](#ref-2) or operating a binary interface [[6]](#ref-6), the first not cited. The sentence-level claim holds.
- CLIS status rests on the absence of usable eye movements: EOG communication last succeeded in February 2019 as the amplitude fell below 20 µV (Discussion). The authors themselves concede that no accepted definition separates LIS from CLIS and that more sensitive measures could make the CLIS label inaccurate (Discussion [[1]](#ref-1)).
- Intelligibility was rated on a 0–2 scale by three of the authors (Methods), with no blinded rater and no chance reference for the speller. On 63 of 107 speller days the output was not intelligible (Fig. 4).
- Auditory systems are called intrinsically slower (Discussion), but no condition compares feedback senses. The response hold is 250 ms in the Methods and typically 500 ms in Fig. 1.

## What the field needs next

- M11: a blinded rating of the spelled output, with a simulated chance speller driven by the measured yes/no error rates (13.2% and 12.2%, Results).
- M04: auditory against vibrotactile operation in the same CLIS user, to test whether the sense limits the rate.
- M06: offline multichannel decoding of the stored neurofeedback blocks from both arrays, scored on later days, to show whether the signal or the decoder limited control.

## Questions for the authors

- Which channels were used on each speller day?
- Was the word prediction in the released speller configuration active in any analysed session?
- Why is the vibrotactile CLIS study [[2]](#ref-2) not discussed?

## Appendix: literature search

Topic M08, locked-in-bci-communication-output. Inclusion rule: primary studies in which at least one person with ALS or locked-in syndrome (LIS or CLIS) communicates online through a brain signal (EEG, fNIRS, ECoG or intracortical), giving yes/no answers, commands, speech sounds or text; reviews, ethics papers, offline decoding, eye-tracking and EOG systems and other patient groups only are excluded; versions merged by title; every decoder the target cites is screened by the same rule. Candidates: 252 records (keyword matches over the index, pattern match tier, 139 records, 101 unique studies; a further 94 records from a main-text search for "completely locked" or "CLIS"; 18 works without source text in the collection, from the target's reference list, the deciding priors and later searches; 1 further version of an included study). Included: 37 unique studies (prior 23, [concurrent] 1, [later] 13; target excluded). Prior outputs: text 12, binary answers 7, no communication 3, speech sounds 1. Prior studies with a CLIS or completely paralysed participant: 7, binary answers 4 (one retracted), no communication 3, text 0; later: 1 (binary answers), text 0 of 13. Usual design: binary answers, 4 of 7 (confirmed). Read in full or at the matching passage: [[2]](#ref-2), [[6]](#ref-6), [[7]](#ref-7), [[9]](#ref-9), [[8]](#ref-8) (abstract), [[3]](#ref-3) (abstract), [[11]](#ref-11). Known-item recall: 1.0 (5 of 5).

Topic M04, locked-in-bci-stimulus-and-feedback-sense. Inclusion rule: the same population; a study counts under every sense through which options, cues or feedback reach the participant. Of 23 prior studies (keyword matches 101 unique studies before screening): visual 14, auditory 7, tactile 2, unclassified 2. Usual design: visual, 14 of 23 (confirmed). Read in full or at the matching passage: [[5]](#ref-5), [[2]](#ref-2), [[7]](#ref-7), [[10]](#ref-10), [[4]](#ref-4) (abstract), [[3]](#ref-3) (abstract), [[11]](#ref-11). Known-item recall: 1.0 (5 of 5).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Chaudhary, U., Vlachos, I., Zimmermann, J. B., Espinosa, A., Tonin, A., Jaramillo-Gonzalez, A., et al. “Spelling interface using intracortical signals in a completely locked-in patient enabled via auditory neurofeedback training.” *Nature Communications*, 2022, 13, 1236. doi:[10.1038/s41467-022-28859-8](https://doi.org/10.1038/s41467-022-28859-8). First public as medRxiv 10.1101/2020.06.10.20122408 v1 (12 Jun 2020), titled "Verbal Communication using Intracortical Signals in a Completely Locked In-Patient". [wiki: pmc-8941070-clisspelling](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8941070-clisspelling/article.md)
2. <a id="ref-2"></a>Guger, C., Spataro, R., Allison, B. Z., Heilinger, A., Ortner, R., Cho, W., et al. “Complete Locked-in and Locked-in Patients: Command Following Assessment and Communication with Vibro-Tactile P300 and Motor Imagery Brain-Computer Interface Tools.” *Frontiers in Neuroscience*, 2017, 11, 251. doi:[10.3389/fnins.2017.00251](https://doi.org/10.3389/fnins.2017.00251).
3. <a id="ref-3"></a>Liu, D., Racz, F. S., Lalji, Z., Millán, J. d. R. “EEG-Based Auditory BCI for Communication in a Completely Locked-In Patient Using Volitional Frequency Band Modulation.” *arXiv preprint*, 2025. arXiv:[2507.00305](https://arxiv.org/abs/2507.00305). [later]
4. <a id="ref-4"></a>Kübler, A., Furdea, A., Halder, S., Hammer, E. M., Nijboer, F., Kotchoubey, B. “A Brain-Computer Interface Controlled Auditory Event-Related Potential (P300) Spelling System for Locked-In Patients.” *Annals of the New York Academy of Sciences*, 2009, 1157, 90-100. doi:[10.1111/j.1749-6632.2008.04122.x](https://doi.org/10.1111/j.1749-6632.2008.04122.x).
5. <a id="ref-5"></a>Guenther, F. H., Brumberg, J. S., Wright, E. J., Nieto-Castanon, A., Tourville, J. A., Panko, M., et al. “A Wireless Brain-Machine Interface for Real-Time Speech Synthesis.” *PLoS ONE*, 2009, 4(12), e8218. doi:[10.1371/journal.pone.0008218](https://doi.org/10.1371/journal.pone.0008218). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-wireless-brain-machine-interface-for-real-time-speech-synthesis) [wiki: pmc-2784218-wireless](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wireless/article.md) [wiki: pmc-2784218-wirelesssynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wirelesssynth/article.md)
6. <a id="ref-6"></a>Okahara, Y., Takano, K., Nagao, M., Kondo, K., Iwadate, Y., Birbaumer, N., et al. “Long-term use of a neural prosthesis in progressive paralysis.” *Scientific Reports*, 2018, 8, 16787. doi:[10.1038/s41598-018-35211-y](https://doi.org/10.1038/s41598-018-35211-y).
7. <a id="ref-7"></a>Chaudhary, U., Xia, B., Silvoni, S., Cohen, L. G., Birbaumer, N. “Brain-Computer Interface-Based Communication in the Completely Locked-In State.” *PLOS Biology*, 2017, 15(1), e1002593. doi:[10.1371/journal.pbio.1002593](https://doi.org/10.1371/journal.pbio.1002593). Retracted in December 2019 (doi:10.1371/journal.pbio.3000607). [wiki: pmc-5283652-clisfnirs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5283652-clisfnirs/article.md)
8. <a id="ref-8"></a>De Massari, D., Ruf, C. A., Furdea, A., Matuz, T., van der Heiden, L., Halder, S., et al. “Brain communication in the locked-in state.” *Brain*, 2013, 136(6), 1989-2000. doi:[10.1093/brain/awt102](https://doi.org/10.1093/brain/awt102).
9. <a id="ref-9"></a>Vansteensel, M. J., Pels, E. G. M., Bleichner, M. G., Branco, M. P., Denison, T., Freudenburg, Z. V., et al. “Fully Implanted Brain-Computer Interface in a Locked-In Patient with ALS.” *New England Journal of Medicine*, 2016, 375(21), 2060-2066. doi:[10.1056/NEJMoa1608085](https://doi.org/10.1056/NEJMoa1608085). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/fully-implanted-brain-computer-interface-in-a-locked-in-patient-with-als) [wiki: pmc-5326682-als-implant-bci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5326682-als-implant-bci/article.md)
10. <a id="ref-10"></a>Pandarinath, C., Nuyujukian, P., Blabe, C. H., Sorice, B. L., Saab, J., Willett, F. R., et al. “High performance communication by people with paralysis using an intracortical brain-computer interface.” *eLife*, 2017, 6, e18554. doi:[10.7554/eLife.18554](https://doi.org/10.7554/eLife.18554). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/high-performance-communication-by-people-with-paralysis-using-an-intracortical-brain-computer-interf) [wiki: pmc-5319839-ibcityping](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5319839-ibcityping/article.md) [wiki: pmc-5319839-hiprofiBCI](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5319839-hiprofiBCI/article.md)
11. <a id="ref-11"></a>Séguin, P., Maby, E., Fouillen, M., Otman, A., Luauté, J., Giraux, P., et al. “The challenge of controlling an auditory BCI in the case of severe motor disability.” *Journal of NeuroEngineering and Rehabilitation*, 2024, 21, 9. doi:[10.1186/s12984-023-01289-3](https://doi.org/10.1186/s12984-023-01289-3). [later] [wiki: pmc-10795353-audbci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10795353-audbci/article.md)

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
- [`components/M04/locked-in-bci-stimulus-and-feedback-sense.csv`](../../components/M04/locked-in-bci-stimulus-and-feedback-sense.csv): M04 topic "locked-in-bci-stimulus-and-feedback-sense", every candidate paper with its decision (None slot-filled, 101 pattern match, usual design in 14, 8 read in full)
- [`components/M08/locked-in-bci-communication-output.csv`](../../components/M08/locked-in-bci-communication-output.csv): M08 topic "locked-in-bci-communication-output", every candidate paper with its decision (None slot-filled, 101 pattern match, usual design in 4, 8 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Decoding grasp and speech signals from the cortical grasp circuit in a tetraplegic human](../decoding-grasp-and-speech-signals-from-the-cortical-grasp-circuit-in-a-tetraplegic-human/) (2022). First word classification from single neurons in the supramarginal gyrus (about 90% and 76% over two five-word sets), but the words were spoken aloud with no acoustic or silent control.
- [EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech](../eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech/) (2022). Self-attention standard: no attention-free baseline. Channel subset standard: 4 of 33 priors. Evaluation behind: 11.11% chance for 13 classes, no spread.
- [Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis](../generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa/) (2022). Silent NATO code-word spelling, closed-lexicon beam search and a hand-squeeze stop are standard; one participant, and >9,000 words only offline.
- [Imagined speech can be decoded from low- and cross-frequency intracranial EEG features](../imagined-speech-can-be-decoded-from-low-and-cross-frequency-intracranial-eeg-features/) (2022). Adds low-frequency power (precedent: Pei 2011, Ikeda 2014) and phase-amplitude coupling (new) to imagined-speech ECoG decoding; CFC effect unshown: 12 of 144 uncorrected tests.
- [Inner speech recognition through electroencephalographic signals](../inner-speech-recognition-through-electroencephalographic-signals/) (2022). Decoding standard: LSTM decoders predate it (3 read; recurrent terms in up to 15 of 55 priors). Evaluation standard; four-class trial counts exceed the inner-speech trials.
- [Neural decoding of imagined speech from EEG signals using the fusion of graph signal processing and graph learning techniques](../neural-decoding-of-imagined-speech-from-eeg-signals-using-the-fusion-of-graph-signal-processing-and-g/) (2022). Level with, not above, the earlier 51.90% on the same four imagined-speech classes (50.10%); first graph Fourier and learned-graph features, but no ablation shows they add accuracy.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
