# Towards decoding inner speech from EEG and MEG

Richard Csaky, Mats W. J. van Es, Oiwi Parker Jones, Mark Woolrich. bioRxiv, 2025. DOI: [10.1101/2025.10.13.682161](https://doi.org/10.1101/2025.10.13.682161)

## Verdict

Inner speech stayed at chance: five-word EEG decoding beat chance in 3 of 10 sessions at first report (February 2025), and the October 2025 preprint gives 23.2% over all ten sessions against 20% chance [[1]](#ref-1), [[2]](#ref-2), far below the 82.6% that won the 2020 BCI competition on five imagined words and phrases [[3]](#ref-3), still the best on that benchmark, where a heard cue announces each word. Silent reading, 30-40% for five words, is visual decoding, as the authors say. The sensor comparison is ahead: none of the 6 earlier language decoders in the Appendix used optically pumped magnetometers (OPM), and this study sets OPM-MEG against two SQUID systems and EEG in the same participants, but three participants and unequal OPM coverage do not support its ranking of OPM below SQUID. The identical-cue paradigm is standard: it is the design of the same group's 2021 fMRI study [[4]](#ref-4). Its value is as a control: without word identity in the cue, decoding falls to chance, against 93% for a word-cued MEG protocol [[5]](#ref-5). The claim of more trials per participant than any other inner speech dataset holds only for one-second repetitions: Chisco [concurrent] has 6,681 sentence trials per participant [[6]](#ref-6), P4 about 3,600 four-cue epochs<!--calc-->.

## Against the field, component by component

### M04 Task: identical cues, repeated and self-generated inner speech

**Usual approach:** Non-invasive inner-speech decoders announce each class with a word-specific cue just before imagery: a heard word, then four cross-cued repetitions (2020 BCI competition, 15 subjects) [[3]](#ref-3); a written phrase, then a fixation second (MEG, eight subjects) [[5]](#ref-5). The paper keeps the cross cue identical across words and labels generative trials by a later button press (Sec. 2.1).

**State of the art:** With identical cues and self-generated items, the only prior result is a median of 47% over three syllable classes, chance 33.33%, from fMRI in one participant (2021) [[4]](#ref-4); no EEG or MEG study reports above-chance decoding under this design (Appendix).

The paper follows that study (Sec. 2), the 1 prior with the design (Appendix). Verdict: standard. The cue-only control shows that the evoked response belongs to the cross cue, unchanged when inner speech is added (App. A.1, Fig. 18). Word-cued protocols lack this control: in the MEG phrase study imagery directly follows the written phrase (its Sec. 2.2), and the segment before the phrase appears already decodes at 43.77% against a stated 30% chance (its Table 1). The competition protocol matches the repetitive task, yet the paper gives no number for repetitive trials (Sec. 3.3). The gap from 82.6% and 93% to chance makes cue-locked activity the first explanation any such result must exclude.

### M05 Sensors: OPM-MEG against SQUID MEG and EEG in the same participants

**Usual approach:** All 6 earlier language decoders found record SQUID MEG or scalp EEG, none OPM-MEG; one decoded words from MEG and EEG in the same participants [[7]](#ref-7) (Appendix). The paper records 3 participants with EEG, Elekta and CTF SQUID MEG and 150-180 OPM channels at 60 locations (Sec. 2.2), 3750 silent-reading trials per system (Table 2, as text in the first author's [later] thesis [[8]](#ref-8)).

**State of the art:** The strongest comparison is [later]: with sensor-matched arrays, OPM-MEG decoded written words and pictures better than SQUID-MEG in the same participants, most clearly for words (bioRxiv 2025) [[9]](#ref-9); no shared accuracy figure exists.

The closest prior read compared OPM-MEG with EEG in one participant on a visual speller, 97.7% online, not on language [[10]](#ref-10). Verdict: ahead by design, repeated in three participants. The conclusion is weak: accuracies appear only as bars (Fig. 10) with no test between systems, OPM coverage of visual cortex was worse in two participants, as the authors state (Sec. 3.4), and visual cortex drives decoding everywhere (Fig. 11), so the ranking measures occipital coverage.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Same tasks as at test | Imagery of a word-cued item | – | standard |
| M02 Training-only supervision | Word labels only | Class labels only | – | standard |
| M03 Training and adaptation | Per-session models, 5-fold cross-validation | Within-participant cross-validation | – | standard |
| M04 Use-time action | 5 words, identical cues, repeated and self-chosen; silent reading | Word-specific cue before imagery | 47%, 3 syllables, fMRI, one participant [[4]](#ref-4) | standard |
| M05 Sensors | EEG, Elekta and CTF SQUID MEG, OPM-MEG, same 3 participants | Of 6 prior: SQUID MEG or EEG, no OPM (6) | – | ahead |
| M06 Processing and decoding | Covariance or epoch features into LDA | Linear classifier on epoch features | – | standard |
| M07 Lexicon and LM | None | None (closed set) | – | not applicable |
| M08 Output | One of 5 words | One of the cued words | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Shown word; button-press report | Cue identity | – | standard |
| M12 Evaluation | Per-session folds, chance 20%, corrected tests | Within-session folds, chance stated | – | standard |
| M13 Device and cost | Offline; no data statement | Offline analysis | – | not reported |

## Where the claims outrun the evidence

- Trial count (Abstract): Chisco [concurrent] has 6,681 imagined-sentence trials and over 900 minutes of EEG per participant [[6]](#ref-6). Thesis Table 6.1 gives 8304 repetitive and 7680 generative EEG trials over 11 sessions, so P4 has about 14,500 one-second repetitions but about 3,600 four-cue epochs<!--calc-->; the claim holds only if each repetition counts.
- Jaw EMG, mouth video and eye tracking were recorded (Sec. 2), but no analysis is reported; eye movements over word shapes remain an unexamined source of the 30-40%.
- The inner-speech conclusions rest mainly on P4, the first author, who gave 10 of the 11 EEG sessions (Sec. 3.1; thesis Table 6.1).

## What the field needs next

- M04: an identical-cue block inside a word-cued protocol such as the competition's, with later repetitions decoded apart from the first and a cue-only null.
- M05: OPM-MEG with occipital and temporal coverage matched to SQUID arrays, in ten or more participants, with numeric accuracies and a paired test.
- M13: release of the dataset with session, trial and response labels.

## Questions for the authors

- What accuracy did repetitive inner-speech trials reach per session?
- Were the four repetitions of one epoch kept in the same cross-validation fold?
- What are the accuracies behind Fig. 10, and how many OPM channels entered each model?
- Where will the dataset be released?

## Appendix: literature search

Window: prior = first public before 2024-08; [concurrent] 2024-08 to 2025-08; [later] after 2025-08. The study is first public 2025-02 as a master-class abstract (EEG and MEG inner speech, silent reading) [[2]](#ref-2), labelled [concurrent] by date; the preprint with the OPM comparison is 2025-10. The first author's thesis holding the same study is merged with the target. Today's best on the 2020 competition data remains 82.6% in the topic table for that benchmark (16 unique studies). Read in full or at the deciding passage besides the target: Parker Jones and Voets 2021, the 2020 BCI competition review, Dash et al. 2020, Wittevrongel et al. 2021, Chisco, and Liang et al.

- M04, noninvasive-inner-speech-identical-cue-self-generated-words. Inclusion rule: decoders of inner, imagined or covert speech items from non-invasive brain recordings (EEG, MEG, OPM-MEG, fMRI, fNIRS) whose cues are identical across classes, the item being fixed in advance or chosen by the participant and reported afterwards; reviews excluded; versions merged. Slot-filled: 5,595 unique studies; keyword match: 3 unique studies, plus 9 records from main-text keyword matches; 12 records (7 unique titles) screened, each included or excluded, unclassified 0. Prior with the design: 1 (fMRI, one participant [[4]](#ref-4)); EEG or MEG with the design before the target: 0; [concurrent]: 1 review (four records); [later]: 1 silent-reading decoder and 1 review. Known-item recall 1.0 (2 of 2). The word-cued protocols named in the text lie outside this keyword population and are not counted.
- M05, noninvasive-word-decoding-opm-modality-comparison. Inclusion rule: decoders of words, phrases, sentences or speech content (heard, read, imagined, attempted, overt or typed) from scalp EEG, SQUID MEG or OPM-MEG, from main-text keyword matches for optically pumped magnetometers over the whole collection plus the decoders the target cites; reviews, datasets without a decoder, non-language BCIs and muscle magnetometry excluded; versions merged. Slot-filled: 7,329 unique studies; keyword match: 11 unique studies, plus 59 records from main-text keyword matches and 1 from the target's reference list; 78 records (55 unique titles) screened, unclassified 0. Prior designs (of 6, labelled study by study): OPM input 0; SQUID MEG only 5; same participants with two non-invasive brain modalities compared 1 [[7]](#ref-7). [Concurrent]: 2 (SQUID MEG; EEG and MEG in mostly different participants). [Later]: OPM-MEG against SQUID-MEG on written words [[9]](#ref-9), OPM-MEG with EEG on heard speech, and 3 SQUID or EEG decoders. Closest prior outside the population, read: [[10]](#ref-10). Known-item recall 1.0 (2 of 2).

## References

Numbered by first citation. BibTeX in the same order and keys: [towards-decoding-inner-speech-from-eeg-and-meg.bib](towards-decoding-inner-speech-from-eeg-and-meg.bib).

1. <a id="ref-1"></a>Csaky, R., van Es, M. W. J., Parker Jones, O., Woolrich, M. “Towards decoding inner speech from EEG and MEG.” *bioRxiv preprint*, 2025. doi:[10.1101/2025.10.13.682161](https://doi.org/10.1101/2025.10.13.682161). Target. Version 1, posted 14 October 2025; first public report of the study: Csaky master-class abstract, February 2025. [wiki: doi-10.1101-2025.10.13.682161](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2025.10.13.682161/article.md)
2. <a id="ref-2"></a>Cernera, S., Gemicioglu, T., Berezutskaya, J., Csaky, R., Verwoert, M., Polyakov, D., et al. “Master classes of the tenth international brain-computer interface meeting: showcasing the research of BCI trainees.” *Journal of Neural Engineering*, 2025, 22(2), 022001. doi:[10.1088/1741-2552/adb335](https://doi.org/10.1088/1741-2552/adb335). Published 28 February 2025; the master-class abstract by Csaky is the first public report of the target study (EEG and MEG inner speech, silent reading; no OPM). [concurrent] [wiki: pmc-12085107-bcimeet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12085107-bcimeet/article.md)
3. <a id="ref-3"></a>Jeong, J., Cho, J., Lee, Y., Lee, S., Shin, G., Kweon, Y., et al. “2020 International brain-computer interface competition: A review.” *Frontiers in Human Neuroscience*, 2022, 16, 898300. doi:[10.3389/fnhum.2022.898300](https://doi.org/10.3389/fnhum.2022.898300). Track 3: imagined speech, five words or phrases, 15 subjects. [wiki: pmc-9354666-bcicomp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bcicomp/article.md) [wiki: pmc-9354666-bci2020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bci2020/article.md) [wiki: doi-10.3389-fnhum.2022.898300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2022.898300/article.md)
4. <a id="ref-4"></a>Parker Jones, O., Voets, N. L. “A note on decoding elicited and self-generated inner speech.” *bioRxiv preprint*, 2021. doi:[10.1101/2021.05.23.445249](https://doi.org/10.1101/2021.05.23.445249). Same group as the target (third author). [wiki: doi-10.1101-2021.05.23.445249](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2021.05.23.445249/article.md)
5. <a id="ref-5"></a>Dash, D., Ferrari, P., Wang, J. “Decoding Imagined and Spoken Phrases From Non-invasive Neural (MEG) Signals.” *Frontiers in Neuroscience*, 2020, 14, 290. doi:[10.3389/fnins.2020.00290](https://doi.org/10.3389/fnins.2020.00290). Published 7 April 2020. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-and-spoken-phrases-from-non-invasive-neural-meg-signals) [wiki: pmc-7154084-megphrases](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7154084-megphrases/article.md) [wiki: doi-10.3389-fnins.2020.00290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2020.00290/article.md) [wiki: doi-10.3389-fnhum.2020.00290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2020.00290/article.md)
6. <a id="ref-6"></a>Zhang, Z., Ding, X., Bao, Y., Zhao, Y., Liang, X., Qin, B., et al. “Chisco: An EEG-based BCI dataset for decoding of imagined speech.” *Scientific Data*, 2024, 11, 1265. doi:[10.1038/s41597-024-04114-1](https://doi.org/10.1038/s41597-024-04114-1). Published 21 November 2024. [concurrent] [wiki: pmc-11582579-chisco](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11582579-chisco/article.md)
7. <a id="ref-7"></a>Chan, A. M., Halgren, E., Marinkovic, K., Cash, S. S. “Decoding word and category-specific spatiotemporal representations from MEG and EEG.” *NeuroImage*, 2011, 54(4), 3028-3039. doi:[10.1016/j.neuroimage.2010.10.073](https://doi.org/10.1016/j.neuroimage.2010.10.073). Cited by the target (Sec. 4.5).
8. <a id="ref-8"></a>Csaky, R. “Decoding non-invasive brain activity with novel deep-learning approaches.” *DPhil thesis, University of Oxford (arXiv preprint)*, 2025. arXiv:[2510.24733](https://arxiv.org/abs/2510.24733). Thesis dated Michaelmas 2023; Chapter 6 holds this study, with Tables 6.1-6.2 as text. [later] [wiki: arxiv-2510.24733](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.24733/article.md)
9. <a id="ref-9"></a>Liang, J., Bezsudnova, Y., Kowalczyk, A., Sun, Y., Jensen, O. “Decoding with multivariate pattern analysis is superior for optically pumped magnetometer-based magnetoencephalography compared to superconducting quantum interference device-based systems.” *bioRxiv preprint*, 2025. doi:[10.1101/2025.10.14.681912](https://doi.org/10.1101/2025.10.14.681912). bioRxiv October 2025; published as 'Enhanced Neural Decoding with Optically Pumped Magnetometer MEG Using Multivariate Pattern Analysis', IEEE TNSRE 2026, doi:10.1109/TNSRE.2026.3719472 (wording cited from that version). [later] [wiki: pmc-7619495-opmmeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7619495-opmmeg/article.md) [wiki: doi-10.1109-tnsre.2026.3719472](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2026.3719472/article.md)
10. <a id="ref-10"></a>Wittevrongel, B., Holmes, N., Boto, E., Hill, R., Rea, M., Libert, A., et al. “Practical real-time MEG-based neural interfacing with optically pumped magnetometers.” *BMC Biology*, 2021, 19, 158. doi:[10.1186/s12915-021-01073-6](https://doi.org/10.1186/s12915-021-01073-6). [wiki: pmc-8356471-opmmeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8356471-opmmeg/article.md)
