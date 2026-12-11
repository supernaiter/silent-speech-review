# Towards decoding inner speech from EEG and MEG

Richard Csaky, Mats W. J. van Es, Oiwi Parker Jones, Mark Woolrich. bioRxiv, 2025. DOI: [10.1101/2025.10.13.682161](https://doi.org/10.1101/2025.10.13.682161)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Same tasks as at test | Imagery after a word-specific cue |  | ● Standard (Same tasks as in training; no separate training-time action.) |
| M02 Teacher signal | Word labels only | Class labels only |  | ● Standard (No auxiliary targets.) |
| M03 Train / calibrate | Per-session models, 5-fold cross-validation | Within-participant cross-validation |  | ● Standard (Transfer between tasks and sessions not assessed (Sec. 3.3).) |
| M04 Use-time act | 5 words; repeated after a shown word, or self-chosen at identical cues; silent reading | Word-specific cue before imagery |  | ● Standard (Design of Parker Jones and Voets 2021 (fMRI) [@parkerjones2021note].) |
| M05 Sensing | EEG, Elekta and CTF SQUID MEG, OPM-MEG, same 3 participants | Of 6 prior OPM-related language decoders: SQUID MEG or EEG, no OPM |  | ▲ Ahead (First same-participant comparison of OPM-MEG with SQUID MEG and EEG for word decoding; closest earlier OPM-vs-SQUID comparison used tones [@iivanainen2023single].) |
| M06 Decoding | Covariance or epoch features into LDA | Linear classifier on epoch features |  | ● Standard (Many unsuccessful decoders listed (Sec. 4.5).) |
| M07 Runtime aids | None | None (closed set) |  | – Not applicable (Closed set of five words.) |
| M08 Output | One of 5 words | One of the cued words |  | ● Standard (help, hungry, tired, pain, thirsty.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Shown word; button-press report | Cue identity |  | ● Standard (Report after the trial, as in the 2021 fMRI study.) |
| M12 Evaluation | Per-session folds, chance 20%, corrected tests | Within-session folds, chance stated |  | ● Standard (Fold assignment of the four repetitions of one epoch not stated.) |
| M13 Hardware & limits | Offline; no data statement | Offline analysis |  | ✕ Not reported (Dataset offered to the community without access details.) |

</details>

## Verdict

At first public (the first author's [concurrent] thesis, April 2024 [[1]](#ref-1)) and in the preprint [[2]](#ref-2), inner speech stayed at chance: no EEG session beat chance after correction, and a cross-session model on four-cue generative epochs reached 23.2% against 20% chance; no earlier five-word result shares that condition, the 82.6% that won the 2020 BCI competition [[3]](#ref-3) is attributed by a [later] analysis to temporal leakage [[4]](#ref-4), and a [later] nested benchmark gives 33.4% on those data and 20.3% on another five-word set, chance 20% [[5]](#ref-5). The null sits where leakage-controlled decoding stands today. Silent reading, 30-40% for five words, is visual decoding, as the authors say. The sensor comparison is ahead: the first same-participant test of OPM-MEG against two SQUID systems and EEG for word decoding (Appendix); the earlier OPM-SQUID comparison used tones [[6]](#ref-6). The paradigm is standard, taken from the same group's 2021 fMRI study [[7]](#ref-7). The paper's word-cued repetitive trials were also at chance (Sec. 3.3), so the absence of a word cue does not explain the gap from published figures; the [later] leakage finding does.

## Against the field, component by component

### M04 Task: identical cues, repeated and self-generated inner speech

**Usual approach:** Two widely used five-class protocols cue each item before imagery: a heard word, then four cross-cued repetitions (2020 BCI competition, 15 subjects) [[3]](#ref-3); a written phrase, then a preparation second before reading it aloud (MEG, eight subjects) [[8]](#ref-8). The paper's repetitive task has this structure (a shown word, then four crosses, Sec. 2.1); only its generative task keeps cues identical, with a button-press report.

**State of the art:** For self-generated items under identical cues, the prior result is fMRI in one participant: 47% median when trained on cued items and tested on self-generated ones, 32% when trained on self-generated items alone, chance 33.33% (2021) [[7]](#ref-7). Under nested cross-validation the [later] best five-class EEG figure is 33.4% (chance 20%) [[5]](#ref-5).

The paper follows that fMRI design (Sec. 2), the 1 prior with it (Appendix). Verdict: standard. The authors report that repetitive trials did no better than generative ones (Sec. 3.3), so word-cued imagery was also at chance with session-level folds. The high published figures sit on designs where nearby repetitions share trials: the competition released its trials in random order, which prevents grouped folds [[4]](#ref-4), and in the MEG study, a delayed overt-reading task, the segment before the phrase appears already decodes at 43.77% against a stated 30% chance (its Table 1).

### M05 Sensors: OPM-MEG against SQUID MEG and EEG in the same participants

**Usual approach:** The 6 earlier language decoders among the OPM-related matches record SQUID MEG or scalp EEG, none OPM-MEG; one decoded words from MEG and EEG in the same participants [[9]](#ref-9) (Appendix). The paper records 3 participants with EEG, Elekta and CTF SQUID MEG and 150-180 OPM channels at 60 locations (Sec. 2.2), 3750 silent-reading trials per system (thesis Table 6.2).

**State of the art:** [Later], sensor-matched OPM-MEG decoded written words better than SQUID-MEG in the same participants (bioRxiv 2025) [[10]](#ref-10); no shared accuracy figure exists.

Closest priors: OPM-MEG against EEG in one participant on a visual speller, 97.7% online [[11]](#ref-11), and a 24-channel OPM against whole-head SQUID in six participants on auditory tones, where SQUID scored higher on two of three pairs [[6]](#ref-6); a [concurrent] OPM study decoded the N400m with one system [[12]](#ref-12). Verdict: ahead by design, repeated in three participants. The authors themselves say the modality comparison is hard to conclude from and needs more subjects, and that worse OPM coverage of visual cortex may explain the lower OPM scores (Sec. 3.4). Beyond those caveats, accuracies appear only as bars (Fig. 10), untested between systems, and visual cortex drives decoding everywhere (Fig. 11).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Same tasks as at test | Imagery after a word-specific cue | – | standard |
| M02 Training-only supervision | Word labels only | Class labels only | – | standard |
| M03 Training and adaptation | Per-session models, 5-fold cross-validation | Within-participant cross-validation | – | standard |
| M04 Use-time action | 5 words; repeated after a shown word, or self-chosen at identical cues; silent reading | Word-specific cue before imagery | 47% transfer, 32% self-generated, chance 33.33%, fMRI [[7]](#ref-7) | standard |
| M05 Sensors | EEG, Elekta and CTF SQUID MEG, OPM-MEG, same 3 participants | Of 6 prior OPM-related language decoders: SQUID MEG or EEG, no OPM | – | ahead |
| M06 Processing and decoding | Covariance or epoch features into LDA | Linear classifier on epoch features | – | standard |
| M07 Lexicon and LM | None | None (closed set) | – | not applicable |
| M08 Output | One of 5 words | One of the cued words | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Shown word; button-press report | Cue identity | – | standard |
| M12 Evaluation | Per-session folds, chance 20%, corrected tests | Within-session folds, chance stated | – | standard |
| M13 Device and cost | Offline; no data statement | Offline analysis | – | not reported |

## Where the claims outrun the evidence

- Trial count (Abstract): the claim held at first public, but the October 2025 preprint repeats it after Chisco [later] reported 6,681 eight-second sentence trials and over 900 minutes of EEG per participant [[13]](#ref-13). Thesis Table 6.1 gives 8304 repetitive and 7680 generative EEG trials over 11 sessions, so P4 has about 14,500 one-second repetitions but about 3,600 four-cue epochs<!--calc-->.
- Jaw EMG and eye tracking were recorded (Sec. 2) but not analysed; eye movements over word shapes remain an untested source of the 30-40%.
- The inner-speech conclusions rest mainly on P4, the first author, who gave 10 of the 11 EEG sessions (Sec. 3.1; thesis Table 6.1).

## What the field needs next

- M04: report repetitive-trial accuracy with folds grouped by four-cue epoch and session, next to a cue-only null.
- M05: OPM-MEG with occipital and temporal coverage matched to SQUID arrays, in ten or more participants, with numeric accuracies and a paired test.
- M13: release of the dataset with session, trial and response labels.

## Questions for the authors

- What accuracy did repetitive inner-speech trials reach per session?
- Were the four repetitions of one epoch kept in the same cross-validation fold?
- What are the accuracies behind Fig. 10, and how many OPM channels entered each model?
- Where will the dataset be released?

## Appendix: literature search

Window: prior = first public before 2023-10; [concurrent] 2023-10 to 2024-10; [later] after 2024-10. The study is first public 2024-04 as Chapter 6 of the first author's DPhil thesis (Oxford ORA, with the OPM comparison), merged with the target; a short [later] report appeared in 2025 [[14]](#ref-14) and the preprint in 2025-10. Read in full or at the deciding passage besides the target: Parker Jones and Voets 2021, the 2020 BCI competition review, Dash et al. 2020, Wittevrongel et al. 2021, Chisco, Liang et al., Tates et al. and Van Dyck and Van Hulle; Iivanainen et al. 2023 at its abstract.

- M04, noninvasive-inner-speech-identical-cue-self-generated-words. Inclusion rule: decoders of inner, imagined or covert speech items from non-invasive brain recordings (EEG, MEG, OPM-MEG, fMRI, fNIRS) whose cues are identical across classes, the item being fixed in advance or chosen by the participant and reported afterwards; reviews excluded; versions merged. Slot-filled: 5,595 unique studies; keyword match: 3 unique studies, plus 9 records from main-text keyword matches; 12 records (7 unique titles) screened, each included or excluded, unclassified 0. Prior with the design: 1 (fMRI, one participant [[7]](#ref-7)); EEG or MEG with the design before the target: 0; [concurrent]: none; [later]: 1 silent-reading decoder and 2 reviews. Known-item recall 1.0 (2 of 2). The word-cued protocols named in the text lie outside this keyword population and are not counted.
- M05, noninvasive-word-decoding-opm-modality-comparison. Inclusion rule: decoders of words, phrases, sentences or speech content (heard, read, imagined, attempted, overt or typed) from scalp EEG, SQUID MEG or OPM-MEG, from main-text keyword matches for optically pumped magnetometers over the whole collection plus the decoders the target cites and a search for counterexamples; reviews, datasets without a decoder, non-language BCIs and muscle magnetometry excluded; versions merged. Slot-filled: 7,329 unique studies; keyword match: 11 unique studies, plus 59 records from main-text keyword matches, 1 from the target's reference list and 2 from the counterexample search; 80 records (57 unique titles) screened, unclassified 0. Prior designs (of 6, labelled study by study; not a count of all EEG or MEG language decoders): OPM input 0; SQUID MEG only 5; same participants with two non-invasive brain modalities compared 1 [[9]](#ref-9). [Concurrent]: 2 (SQUID MEG; OPM-MEG N400m decoding, one system [[12]](#ref-12)). [Later]: OPM-MEG against SQUID-MEG on written words [[10]](#ref-10), OPM-MEG with EEG on heard speech, two EEG and MEG typing decoders, and 2 further SQUID or EEG decoders. Closest priors outside the population: [[11]](#ref-11) (read) and [[6]](#ref-6). Known-item recall 1.0 (2 of 2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Csaky, R. “Decoding non-invasive brain activity with novel deep-learning approaches.” *DPhil thesis, University of Oxford*, 2023. arXiv:[2510.24733](https://arxiv.org/abs/2510.24733). Thesis dated Michaelmas 2023; deposited open access in Oxford ORA in April 2024; arXiv copy October 2025. Chapter 6 is the target study (first public version). [wiki: arxiv-2510.24733](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.24733/article.md)
2. <a id="ref-2"></a>Csaky, R., van Es, M. W. J., Parker Jones, O., Woolrich, M. “Towards decoding inner speech from EEG and MEG.” *bioRxiv preprint*, 2025. doi:[10.1101/2025.10.13.682161](https://doi.org/10.1101/2025.10.13.682161). Target. Preprint version 1, posted 14 October 2025; the study first appeared as Chapter 6 of the first author's DPhil thesis (Oxford ORA, April 2024). [concurrent] [wiki: doi-10.1101-2025.10.13.682161](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2025.10.13.682161/article.md)
3. <a id="ref-3"></a>Jeong, J., Cho, J., Lee, Y., Lee, S., Shin, G., Kweon, Y., et al. “2020 International brain-computer interface competition: A review.” *Frontiers in Human Neuroscience*, 2022, 16, 898300. doi:[10.3389/fnhum.2022.898300](https://doi.org/10.3389/fnhum.2022.898300). Track 3: imagined speech, five words or phrases, 15 subjects. [wiki: pmc-9354666-bcicomp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bcicomp/article.md) [wiki: pmc-9354666-bci2020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bci2020/article.md) [wiki: doi-10.3389-fnhum.2022.898300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2022.898300/article.md)
4. <a id="ref-4"></a>Tates, A., Matran-Fernandez, A., Halder, S., Daly, I. “Unpacking the Success of Riemannian Tangent Space Decoding for Speech Imagery.” *IEEE MetroXRAINE 2026 (in press); University of Essex repository*, 2026. <https://repository.essex.ac.uk/43678/> Author manuscript deposited August 2026. [later] [wiki: essex-43678-riemann](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/essex-43678-riemann/article.md)
5. <a id="ref-5"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). Posted 21 May 2026; nested cross-validation over seven public datasets. [later] [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)
6. <a id="ref-6"></a>Iivanainen, J., Carter, T. R., Trumbo, M. C. S., McKay, J., Taulu, S., Wang, J., et al. “Single-trial classification of evoked responses to auditory tones using OPM- and SQUID-MEG.” *Journal of Neural Engineering*, 2023, 20(5). doi:[10.1088/1741-2552/acfcd9](https://doi.org/10.1088/1741-2552/acfcd9). Accepted manuscript online September 2023.
7. <a id="ref-7"></a>Parker Jones, O., Voets, N. L. “A note on decoding elicited and self-generated inner speech.” *bioRxiv preprint*, 2021. doi:[10.1101/2021.05.23.445249](https://doi.org/10.1101/2021.05.23.445249). Same group as the target (third author). [wiki: doi-10.1101-2021.05.23.445249](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2021.05.23.445249/article.md)
8. <a id="ref-8"></a>Dash, D., Ferrari, P., Wang, J. “Decoding Imagined and Spoken Phrases From Non-invasive Neural (MEG) Signals.” *Frontiers in Neuroscience*, 2020, 14, 290. doi:[10.3389/fnins.2020.00290](https://doi.org/10.3389/fnins.2020.00290). Published 7 April 2020. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-and-spoken-phrases-from-non-invasive-neural-meg-signals) [wiki: pmc-7154084-megphrases](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7154084-megphrases/article.md) [wiki: doi-10.3389-fnins.2020.00290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2020.00290/article.md) [wiki: doi-10.3389-fnhum.2020.00290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2020.00290/article.md)
9. <a id="ref-9"></a>Chan, A. M., Halgren, E., Marinkovic, K., Cash, S. S. “Decoding word and category-specific spatiotemporal representations from MEG and EEG.” *NeuroImage*, 2011, 54(4), 3028-3039. doi:[10.1016/j.neuroimage.2010.10.073](https://doi.org/10.1016/j.neuroimage.2010.10.073). Cited by the target (Sec. 4.5).
10. <a id="ref-10"></a>Liang, J., Bezsudnova, Y., Kowalczyk, A., Sun, Y., Jensen, O. “Decoding with multivariate pattern analysis is superior for optically pumped magnetometer-based magnetoencephalography compared to superconducting quantum interference device-based systems.” *bioRxiv preprint*, 2025. doi:[10.1101/2025.10.14.681912](https://doi.org/10.1101/2025.10.14.681912). bioRxiv October 2025; published as 'Enhanced Neural Decoding with Optically Pumped Magnetometer MEG Using Multivariate Pattern Analysis', IEEE TNSRE 2026, doi:10.1109/TNSRE.2026.3719472 (wording cited from that version). [later] [wiki: pmc-7619495-opmmeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7619495-opmmeg/article.md) [wiki: doi-10.1109-tnsre.2026.3719472](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2026.3719472/article.md)
11. <a id="ref-11"></a>Wittevrongel, B., Holmes, N., Boto, E., Hill, R., Rea, M., Libert, A., et al. “Practical real-time MEG-based neural interfacing with optically pumped magnetometers.” *BMC Biology*, 2021, 19, 158. doi:[10.1186/s12915-021-01073-6](https://doi.org/10.1186/s12915-021-01073-6). [wiki: pmc-8356471-opmmeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8356471-opmmeg/article.md)
12. <a id="ref-12"></a>Wu, H., Wang, R., Ma, Y., Liang, X., Liu, C., Yu, D., et al. “Decoding N400m Evoked Component: A Tutorial on Multivariate Pattern Analysis for OP-MEG Data.” *Bioengineering*, 2024, 11(6), 609. doi:[10.3390/bioengineering11060609](https://doi.org/10.3390/bioengineering11060609). [concurrent]
13. <a id="ref-13"></a>Zhang, Z., Ding, X., Bao, Y., Zhao, Y., Liang, X., Qin, B., et al. “Chisco: An EEG-based BCI dataset for decoding of imagined speech.” *Scientific Data*, 2024, 11, 1265. doi:[10.1038/s41597-024-04114-1](https://doi.org/10.1038/s41597-024-04114-1). Published 21 November 2024. [later] [wiki: pmc-11582579-chisco](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11582579-chisco/article.md)
14. <a id="ref-14"></a>Cernera, S., Gemicioglu, T., Berezutskaya, J., Csaky, R., Verwoert, M., Polyakov, D., et al. “Master classes of the tenth international brain-computer interface meeting: showcasing the research of BCI trainees.” *Journal of Neural Engineering*, 2025, 22(2), 022001. doi:[10.1088/1741-2552/adb335](https://doi.org/10.1088/1741-2552/adb335). Published February 2025; the master-class abstract by Csaky is a later short report of the target study (EEG and MEG inner speech, silent reading). [later] [wiki: pmc-12085107-bcimeet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12085107-bcimeet/article.md)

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
- [`components/M04/noninvasive-inner-speech-identical-cue-self-generated-words.csv`](../../components/M04/noninvasive-inner-speech-identical-cue-self-generated-words.csv): M04 topic "noninvasive-inner-speech-identical-cue-self-generated-words", every candidate paper with its decision (5595 slot-filled, 3 pattern match, usual design in 1, 6 read in full)
- [`components/M05/noninvasive-word-decoding-opm-modality-comparison.csv`](../../components/M05/noninvasive-word-decoding-opm-modality-comparison.csv): M05 topic "noninvasive-word-decoding-opm-modality-comparison", every candidate paper with its decision (7329 slot-filled, 11 pattern match, usual design in 6, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.
- [An instantaneous voice-synthesis neuroprosthesis](../an-instantaneous-voice-synthesis-neuroprosthesis/) (2025). Closed-loop sentence voice from intracortical arrays holds for one participant; the design is standard, forced-choice and proxy-target metrics overstate intelligibility.
- [Brain-to-Text Decoding: A Non-invasive Approach via Typing](../brain-to-text-decoding-a-non-invasive-approach-via-typing/) (2025). Executed typing as the decoded action was ahead for MEG/EEG in 2025; keystroke-locked decoding and an n-gram LM are standard, and decoding needs known keystroke times.
- [Decoding Covert Speech from EEG Using a Functional Areas Spatio-Temporal Transformer](../decoding-covert-speech-from-eeg-using-a-functional-areas-spatio-temporal-transformer/) (2025). On the 2020 BCI Competition imagined-word set, 54.8% trails earlier per-subject results (66.93%, 82.6%); the brain-region grouping is not shown to help; the word cue is uncontrolled.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
