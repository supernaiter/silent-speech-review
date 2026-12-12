# Neural Decoding of Spontaneous Overt and Intended Speech

Dash D, Ferrari P, Wang J. Journal of Speech, Language, and Hearing Research, 2024. [doi:10.1044/2024_JSLHR-24-00046](https://doi.org/10.1044/2024_JSLHR-24-00046)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Per-participant recordings of self-paced yes/no | Per-participant recordings |  | ● Standard (7 of 8 analysed.) |
| M02 Teacher signal | Word labels from the participant's own audio | Class labels |  | ● Standard |
| M03 Train / calibrate | Per-participant LDA and 1D CNN, tuned by fourfold CV on the first 70% | Per-participant training |  | ● Standard |
| M04 Use-time act | Uncued, self-paced, self-chosen yes or no, about one word per 4-5 s | Per-trial cue (prompt, picture, sound or question) | 24 of 25 | ▲ Ahead (The one earlier self-paced study decoded movement timing [@brumberg2015readiness].) |
| M05 Sensing | 306-channel MEG; 203 gradiometers used | EEG or MEG |  | ● Standard (No EMG or kinematics.) |
| M06 Decoding | LDA on per-sensor RMS features; two-block 1D CNN | Hand-crafted features + shallow classifier |  | ● Standard (CNN-LDA gap mixes features and classifier.) |
| M07 Runtime aids | None | None |  | – Not applicable |
| M08 Output | Word class (yes or no) | Class label |  | ● Standard |
| M09 Confirmation | None (offline) | None |  | – Not applicable |
| M10 Correction | None (offline) | None |  | – Not applicable |
| M11 Eval reference | Voice activity detection on the microphone, checked by listening | Cue labels |  | ● Standard (Windows anchored to acoustic onset.) |
| M12 Evaluation | Chronological 70/30 split; intended window ends at acoustic onset; ICA for eye and heart | No muscle-contamination control stated | 11 of 25 | ▼ Behind (3 of 25 earlier studies close the window before articulation.) |
| M13 Hardware & limits | Laboratory MEG in a shielded room, offline | Laboratory |  | ● Standard |

</details>

## Verdict

As the first noninvasive decoder of uncued, self-chosen words (Appendix), the paper's 90.40% for overt and 67.19% for intended yes/no (7 participants, last 30% of trials held out) [[1]](#ref-1) had no matched predecessor; cue-based yes/no results the authors cite reach 63–75%, and the only later result on the same data, with different decoders, is 61.9–71.0% with all sensors and 85.8–91.4% only with sensors picked on the test split [[2]](#ref-2). The change that matters is how speech is elicited (M04), and it is ahead: 24 of 25 earlier EEG or MEG decoders of articulated speech cue every trial, and the one self-paced study decoded when a movement was coming, not which word [[3]](#ref-3) (Appendix). The claim to show spontaneous speech decoding "for the first time" (Limitations) is too broad: an intracortical system decoded self-paced conversation in a preprint about seven months earlier [[4]](#ref-4)<!--calc-->. The weak component is the intended-speech window (M12, behind): it ends at acoustic onset, after articulation has begun by the authors' own account, while 3 of 25 earlier studies decode a window that closes before articulation (Appendix). The 67.19% shows that MEG before voicing separates yes from no, not intention apart from movement, as the authors concede (Discussion).

## Against the field, component by component

### M04 Use-time action: uncued, self-chosen words

**Usual approach:** 24 of 25 earlier EEG or MEG decoders of articulated speech cue every trial with a word, phrase, picture, sound or question (Appendix), as this laboratory's phrase paradigm did [[5]](#ref-5); here participants pick yes or no themselves about every 4–5 s (Method, Protocol).

**State of the art:** The strongest uncued decoder is intracortical: self-paced conversation at 3.7% word error rate, one participant with ALS, 125,000-word vocabulary (preprint 2023) [[4]](#ref-4). Noninvasively, the only later uncued result is this dataset (2026, [later]): 61.9–64.9% intended with all 203 gradiometers, using SVM or random forest on wavelet features [[2]](#ref-2).

Brumberg et al. had participants say self-chosen /p/ words at their own pace, but decoded the timing of an intended movement, not the word [[3]](#ref-3); Moses et al. let participants choose an answer, but timed it with a response cue [[6]](#ref-6). Removing the cue is one answer to the stimulus confound the authors name (Introduction); an earlier MEG study controlled it instead by reversing cue assignment across sessions [[7]](#ref-7). Choosing a word, while avoiding alternation, remains a non-motor task inside the pre-speech window<!--calc-->. Verdict: ahead by design, on two words.

### M12 Evaluation: the intended-speech window

**Usual approach:** 11 of 25 earlier EEG or MEG decoders of articulated speech state no muscle-contamination control and 5 remove artifacts only (Appendix); this paper is in the second group, with ICA for eye and heart and no EMG or articulator tracking (Method).

**State of the art:** The strongest current control decodes around-ear EEG after orthogonalizing it against facial EMG: 24.5% on 64 mouthed words, below EMG alone at 26.9% (2026, [later]) [[8]](#ref-8).

The intended window has the word's length and ends at acoustic onset (Method). 3 of 25 earlier studies decode a window that closes before articulation (Appendix); the closest, Voigtlaender et al., decoded spoken-content information from MEG "several seconds before speech onset", in 24 participants [[7]](#ref-7). The laboratory's own earlier study tracked jaw motion [[9]](#ref-9) and, by the authors' account, found overt MEG decoding "a combination of both neural and movement signals" (Discussion); here no articulator is recorded. The authors cite articulation at least 300 ms before acoustic onset (Limitations) and concede motor artifacts may have contributed (Discussion). Verdict: behind against the best comparable work [[7]](#ref-7). It leaves unsupported the conclusion that "spontaneous intended speech can be decoded from neural signals" (Discussion), not the overt result.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Per-participant recordings of self-paced yes/no | Per-participant recordings | – | standard |
| M02 Training-only supervision | Word labels from the participant's own audio | Class labels | – | standard |
| M03 Training and adaptation | Per-participant LDA and 1D CNN, tuned by fourfold CV on the first 70% | Per-participant training | – | standard |
| M04 Use-time action | Uncued, self-paced, self-chosen yes or no, about one word per 4-5 s | Per-trial cue (prompt, picture, sound or question) (24) | Same data [later]: intended 61.9-64.9% at all sensors [[2]](#ref-2) | ahead |
| M05 Sensors | 306-channel MEG; 203 gradiometers used | EEG or MEG | – | standard |
| M06 Processing and decoding | LDA on per-sensor RMS features; two-block 1D CNN | Hand-crafted features + shallow classifier | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Word class (yes or no) | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Voice activity detection on the microphone, checked by listening | Cue labels | – | standard |
| M12 Evaluation | Chronological 70/30 split; intended window ends at acoustic onset; ICA for eye and heart | No muscle-contamination control stated (11) | Around-ear EEG orthogonalized against EMG, 24.5% on 64 mouthed words [[8]](#ref-8) | behind |
| M13 Device and cost | Laboratory MEG in a shielded room, offline | Laboratory | – | standard |

## Where the claims outrun the evidence

- "In the absence of perceptual interference" (Abstract): the overt window contains the participant's own voice, auditory feedback by the authors' account, and the postspeech window follows it directly [[1]](#ref-1).
- "On par with current literature" (Discussion): the cited 63–75% are cue-based EEG and fNIRS results; the 67.19% window includes pre-voice articulation [[1]](#ref-1).
- Postspeech decoding above chance (Fig. 4B) is read as speech staying "dynamically linked to ongoing neural processes (for up to a few seconds)". With words every 4–5 s, the intended window can then carry the previous word, which predicts the current one whenever human random choices are not independent<!--calc-->.
- The CNN-over-LDA gain mixes features (LDA uses RMS features) and classifier (Method; Results) [[1]](#ref-1).

## What the field needs next

- M12: record jaw kinematics or facial EMG and decode a window ending before kinematic onset (Limitations), with a label-shuffled null, and with the window ending 300 ms before acoustic onset.
- M04: uncued production of more words, and attempted production in paralysis.

## Questions for the authors

- With test trials taken from the end of the session, was accuracy checked for drift over time?
- What is the postspeech accuracy, and does the intended window predict the previous word?

## Appendix: literature search

Population for both topics: decoders of speech content or speech activity from scalp EEG or MEG recorded during articulated speech, first public before 2024-01, every candidate decided, versions merged by title: 20 prior unique studies (the M12 topic table below), plus 5 earlier MEG decoders by the same laboratory from the target's reference list (25). Target first public 2024-08; [concurrent] 2024-02 to 2025-02.

- M04 uncued-self-initiated-speech-production-decoding (new). Inclusion rule: the population above; design compared is how each production is elicited (a per-trial cue versus self-paced productions without a cue) and whether self-chosen content is decoded; intracranial, fNIRS and fMRI records are outside the setting but every keyword match among them is decided. Counts: slot-filled 3,232 unique studies (M04, neural-signal records); keyword matches (spontaneous, self-paced, self-initiated, uncued, without cues, free choice, natural conversation, own pace, volitional) 64 unique studies (80 records), all decided. Among the 25 prior (confirmed): per-trial cue 24 (the 5 same-laboratory studies use its cued phrase paradigm); self-paced without a cue 1, decoding movement timing only [[3]](#ref-3); self-paced with self-chosen content decoded 0. Outside the setting: an intracortical self-paced conversation mode [[4]](#ref-4) (prior) and an ECoG decoder of freely chosen answers produced at a response cue [[6]](#ref-6) (prior). Read: [[3]](#ref-3), [[4]](#ref-4), [[6]](#ref-6) (prior), [[2]](#ref-2) (state of the art).
- M12 articulated-speech-noninvasive-muscle-artifact-control (topic table, appended). Inclusion rule: the population above; design compared is the control for muscle contamination. Counts: slot-filled 6,960 unique studies (M12); keyword matches 407 unique studies (main text). Among the 25 prior (confirmed): no control stated 11, artifact removal only 5, decoding window before articulation 3 (including [[7]](#ref-7)), EMG-only decoder as a modality comparison 1, jaw tracking recorded 1 [[9]](#ref-9), decoding from the muscle reference alone 0, not classified 4 (same laboratory, not in the collection). The target: artifact removal only, window ending at acoustic onset. Read: [[7]](#ref-7), [[3]](#ref-3), [[10]](#ref-10) (prior), [[8]](#ref-8) (state of the art).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Dash, D., Ferrari, P., Wang, J. “Neural Decoding of Spontaneous Overt and Intended Speech.” *Journal of Speech, Language, and Hearing Research*, 2024, 67(11), 4216-4225. doi:[10.1044/2024_JSLHR-24-00046](https://doi.org/10.1044/2024_JSLHR-24-00046). Target. [wiki: doi-10.1044-2024-jslhr-24-00046](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1044-2024-jslhr-24-00046/article.md) [wiki: pmc-12379578-dashspont](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12379578-dashspont/article.md) [wiki: pmc-12379578-intentsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12379578-intentsp/article.md) [wiki: pmc-12379578-spont-intend](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12379578-spont-intend/article.md) [wiki: pmc-12379578-spontaneous](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12379578-spontaneous/article.md)
2. <a id="ref-2"></a>Alba Diaz, P. A., Kwon, J., Berstis, K., Weed, M., Ferrari, P., Wang, J. “Optimal sensor set for MEG-based spontaneous and intended speech decoding toward practical communication.” *Frontiers in Human Neuroscience*, 2026, 20, 1925703. doi:[10.3389/fnhum.2026.1925703](https://doi.org/10.3389/fnhum.2026.1925703). Same laboratory and dataset; state of the art on this dataset. [later] [wiki: pmc-13642280-megsensorset](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megsensorset/article.md) [wiki: fnhum-1925703-meg-sensor-set](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/fnhum-1925703-meg-sensor-set/article.md) [wiki: pmc-13642280-megopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megopt/article.md) [wiki: pmc-13642280-megsens](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megsens/article.md) [wiki: pmc-13642280-megsensor](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megsensor/article.md) [wiki: pmc-13642280-megsensors](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megsensors/article.md) [wiki: pmc-13642280-megspk](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megspk/article.md)
3. <a id="ref-3"></a>Brumberg, J. S., Castro, N., Rao, A. “Temporal dynamics of the speech readiness potential, and its use in a neural decoder of speech-motor intention.” *Proc. Interspeech 2015*, 2015, 1126-1130. doi:[10.21437/Interspeech.2015-295](https://doi.org/10.21437/Interspeech.2015-295). Prior; self-paced uncued EEG with self-chosen words, window aligned to lip EMG onset; deciding prior for M04 and M12. [wiki: isca-brumberg15-readiness](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-brumberg15-readiness/article.md)
4. <a id="ref-4"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An Accurate and Rapidly Calibrating Speech Neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609-618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). Prior (medRxiv 10.1101/2023.12.26.23300110, 2023-12); intracortical self-paced conversation mode. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: pmc-11328962-rapidcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11328962-rapidcal/article.md) [wiki: doi-10.1056-NEJMoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-NEJMoa2314132/article.md) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md)
5. <a id="ref-5"></a>Dash, D., Ferrari, P., Wang, J. “Decoding Imagined and Spoken Phrases From Non-invasive Neural (MEG) Signals.” *Frontiers in Neuroscience*, 2020, 14, 290. doi:[10.3389/fnins.2020.00290](https://doi.org/10.3389/fnins.2020.00290). Prior; same laboratory, cued phrase paradigm. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-and-spoken-phrases-from-non-invasive-neural-meg-signals) [wiki: doi-10.3389-fnins.2020.00290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2020.00290/article.md) [wiki: pmc-7154084-megphrases](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7154084-megphrases/article.md)
6. <a id="ref-6"></a>Moses, D. A., Leonard, M. K., Makin, J. G., Chang, E. F. “Real-time decoding of question-and-answer speech dialogue using human cortical activity.” *Nature Communications*, 2019, 10, 3096. doi:[10.1038/s41467-019-10994-4](https://doi.org/10.1038/s41467-019-10994-4). Prior; ECoG, freely chosen answers produced at a response cue. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-decoding-of-question-and-answer-speech-dialogue-using-human-cortical-activity) [wiki: pmc-6667454-qa](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qa/article.md) [wiki: pmc-6667454-qadecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qadecode/article.md) [wiki: pmc-6667454-qadialogue](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qadialogue/article.md) [wiki: doi-10.1038-s41467-019-10994-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-019-10994-4/article.md)
7. <a id="ref-7"></a>Voigtlaender, V. A., Sandhaeger, F., Hawellek, D. J., Hage, S. R., Siegel, M. “Neural representations of the content and production of human vocalization.” *Proceedings of the National Academy of Sciences*, 2023, 120(23), e2219310120. doi:[10.1073/pnas.2219310120](https://doi.org/10.1073/pnas.2219310120). Prior (bioRxiv 2022-09); MEG content decoding before speech onset; best comparable prior for M12. [wiki: pmc-10265962-meg-vocalize](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10265962-meg-vocalize/article.md) [wiki: doi-10.1073-pnas.2219310120](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1073-pnas.2219310120/article.md) [wiki: doi-10.1101-2022.09.30.510259-vocalmeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.30.510259-vocalmeg/article.md)
8. <a id="ref-8"></a>Inoue, M., Hatakeyama, E., Kita, Y., Sasai, S. “Large-scale training data enhances silent speech decoding with around-ear EEG.” *Journal of Neural Engineering*, 2026, 23(2), 026027. doi:[10.1088/1741-2552/ae54d0](https://doi.org/10.1088/1741-2552/ae54d0). State of the art for M12 (muscle-contamination control). [later] [wiki: doi-10.1088-1741-2552-ae54d0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ae54d0/article.md)
9. <a id="ref-9"></a>Dash, D., Ferrari, P., Wang, J. “Decoding Speech Evoked Jaw Motion from Non-invasive Neuromagnetic Oscillations.” *Proc. International Joint Conference on Neural Networks (IJCNN)*, 2020. doi:[10.1109/IJCNN48605.2020.9207448](https://doi.org/10.1109/IJCNN48605.2020.9207448). Prior; same laboratory, jaw motion tracked during speech.
10. <a id="ref-10"></a>Wilmskoetter, J., Roth, R., McDowell, K., Munsell, B., Fontenot, S., Andrews, K., et al. “Semantic Categorization of Naming Responses Based on Prearticulatory Electrical Brain Activity.” *Journal of Clinical Neurophysiology*, 2023, 40(7), 608-615. doi:[10.1097/WNP.0000000000000933](https://doi.org/10.1097/WNP.0000000000000933). Prior; EEG decoding window that ends before the earliest spoken response. [wiki: pmc-10628367-semcat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10628367-semcat/article.md)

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
- [`components/M04/uncued-self-initiated-speech-production-decoding.csv`](../../components/M04/uncued-self-initiated-speech-production-decoding.csv): M04 topic "uncued-self-initiated-speech-production-decoding", every candidate paper with its decision (3232 slot-filled, 64 pattern match, usual design in 24, 5 read in full)
- [`components/M12/articulated-speech-noninvasive-muscle-artifact-control.csv`](../../components/M12/articulated-speech-noninvasive-muscle-artifact-control.csv): M12 topic "articulated-speech-noninvasive-muscle-artifact-control", every candidate paper with its decision (6960 slot-filled, 407 pattern match, usual design in 11, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores and cross-language pretraining are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A brain-to-text framework of decoding natural tonal sentences](../a-brain-to-text-framework-of-decoding-natural-tonal-sentences/) (2024). With a concurrent sEEG preprint, first character-level decoding of Mandarin sentences from brain implants (14-25% word error), but the language model includes the test sentences.
- [A hybrid neural network based on the small-world network for inner speech recognition](../a-hybrid-neural-network-based-on-the-small-world-network-for-inner-speech-recognition/) (2024). Below the best of its time: 27.66% on four inner-speech words vs 36.1% before; its spiking small-world front end is never shown to add anything, and its comparison table mixes recordings.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding and autoencoder guidance are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables](../adaptive-lda-classifier-enhances-real-time-control-of-an-eeg-brain-computer-interface-for-decoding-i/) (2024). Online EEG control of two imagined syllables: 55.7% adaptive vs 52.3% static per 500-ms window, no prior on the same measure; first controlled online test, but per-person tuning is scored in-sample.
- [ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals](../adt-network-a-novel-nonlinear-method-for-decoding-speech-envelopes-from-eeg-signals/) (2024). Below the best earlier envelope decoder: r 0.168 beats HappyQuokka only after its subject conditioner is removed (0.159; 0.185 as designed); the anticausal mask helps but the code does not enforce it.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
