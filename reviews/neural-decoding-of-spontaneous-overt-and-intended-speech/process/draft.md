# Neural Decoding of Spontaneous Overt and Intended Speech

Dash D, Ferrari P, Wang J. Journal of Speech, Language, and Hearing Research, 2024. [doi:10.1044/2024_JSLHR-24-00046](https://doi.org/10.1044/2024_JSLHR-24-00046)

## Verdict

As the first noninvasive decoder of uncued, self-chosen words (Appendix), the paper's 90.40% for overt and 67.19% for intended yes/no (7 participants, last 30% of trials as test) [[1]](#ref-1) had no matched predecessor; cue-based yes/no results the authors cite reach 63–75%, and the only later result on the same data is 62.1–68.3% with all sensors, 85.8–91.4% only with sensors picked on the test split [[2]](#ref-2). The change that matters is how speech is elicited (M04), and it is ahead: 19 of 20 earlier EEG or MEG decoders of articulated speech cue every trial, and the one self-paced study decoded when a movement was coming, not which word [[3]](#ref-3) (Appendix). The claim to show spontaneous speech decoding "for the first time" (Limitations) is too broad: an intracortical system decoded self-paced conversation in a preprint about eight months earlier [[4]](#ref-4)<!--calc-->. The weak component is the intended-speech window (M12, behind): it ends at acoustic onset, after articulation has begun by the authors' own account, while 3 of 20 earlier studies decode a window that closes before articulation (Appendix). The 67.19% shows that MEG before voicing separates yes from no, not intention apart from movement, as the authors concede (Discussion).

## Against the field, component by component

### M04 Use-time action: uncued, self-chosen words

**Usual approach:** 19 of 20 earlier EEG or MEG decoders of articulated speech cue every trial with a word, phrase, picture, sound or question (Appendix), as this laboratory's phrase paradigm did [[5]](#ref-5); here participants pick yes or no themselves about every 4–5 s, labelled from their own audio (Method, Protocol).

**State of the art:** The strongest uncued decoder is intracortical: self-paced conversation at 97.5% accuracy, one participant with ALS, 125,000-word vocabulary (2023 preprint) [[4]](#ref-4). Noninvasively, the only later uncued result is this dataset with sensor selection (2026, [later]): 62.1% and 62.5% for intended speech with all 203 gradiometers [[2]](#ref-2).

The two closest earlier designs each lack half the change. Brumberg et al. had participants say self-chosen /p/ words at their own pace, but decoded the timing of an intended movement, not the word [[3]](#ref-3); Moses et al. let participants choose an answer, but timed it with a response cue [[6]](#ref-6). Removing the cue answers the stimulus and task confound the authors name (Introduction); choosing a word, while avoiding alternation, remains a non-motor task inside the pre-speech window<!--calc-->. Verdict: ahead by design, on two words and seven participants.

### M12 Evaluation: the intended-speech window

**Usual approach:** 11 of 20 earlier EEG or MEG decoders of articulated speech state no muscle-contamination control and 5 remove artifacts only (Appendix); this paper is in the second group, with ICA for eye and heart and no EMG or articulator tracking (Method).

**State of the art:** 3 of 20 earlier studies decode a window that closes before articulation (Appendix): Brumberg et al. aligned EEG to lip EMG onset (2015) [[3]](#ref-3), and Wilmskoetter et al. used the first 500 ms after a picture when responses came on average 1634 ms later [[7]](#ref-7).

The intended window has the word's length and ends at acoustic onset (Method). The authors cite articulation artifacts at least 300 ms before acoustic onset (Limitations), concede that motor artifacts in the window could have contributed, and found overt MEG decoding "a combination of both neural and movement signals" in their own movement-tracking study (Discussion). The chronological 70/30 split is to the paper's credit. Verdict: behind against the best comparable work, met by three earlier studies, the closest being self-paced overt speech with EEG aligned to EMG onset [[3]](#ref-3). It undoes the conclusion that "spontaneous intended speech can be decoded from neural signals" (Discussion), not the overt result.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Per-participant recordings of self-paced yes/no, one session | Per-participant recordings | – | standard |
| M02 Training-only supervision | Word labels from the participant's own audio | Class labels | – | standard |
| M03 Training and adaptation | Per-participant LDA and 1D CNN, tuned by fourfold CV on the first 70% | Per-participant training | – | standard |
| M04 Use-time action | Uncued, self-paced, self-chosen yes or no, about one word per 4-5 s | Per-trial cue (prompt, picture, sound or question) (19) | Same data [later]: intended 62.1-62.5% at all sensors [[2]](#ref-2) | ahead |
| M05 Sensors | 306-channel MEG; 203 gradiometers used | EEG or MEG | – | standard |
| M06 Processing and decoding | LDA on per-sensor RMS features; two-block 1D CNN | Hand-crafted features + shallow classifier | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Word class (yes or no) | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Voice activity detection on the microphone, checked by listening | Cue labels | – | standard |
| M12 Evaluation | Chronological 70/30 split; intended window ends at acoustic onset; ICA for eye and heart | No muscle-contamination control stated (11) | – | behind |
| M13 Device and cost | Laboratory MEG in a shielded room, offline | Laboratory | – | standard |

## Where the claims outrun the evidence

- "In the absence of perceptual interference" (Abstract): the overt and postspeech windows contain the participant's own voice, auditory feedback by the authors' account [[1]](#ref-1).
- "On par with current literature" (Discussion): the cited 63–73% and 64–75% are cue-based EEG and fNIRS results, while the 67.19% window includes articulation before voicing [[1]](#ref-1).
- Postspeech decoding above chance (Fig. 4B) is read as speech staying "dynamically linked to ongoing neural processes (for up to a few seconds)". With words every 4–5 s, the intended window can then carry the previous word, which predicts the current one whenever human random choices are not independent<!--calc-->.
- The CNN-over-LDA gain mixes features (LDA uses RMS features) and classifier (Results) [[1]](#ref-1).

## What the field needs next

- M12: record jaw kinematics or facial EMG and decode a window ending before kinematic onset (Limitations), with a label-shuffled null; report accuracy when the window ends 300 ms before acoustic onset.
- M04: uncued production of more words, and attempted production in paralysis, where acoustic onset is absent.
- M11: release the data, not yet shared (Data Availability Statement).

## Questions for the authors

- How many test trials per word does each participant have after the 70/30 split?
- Were trials with marked muscle artifacts excluded?
- What is the postspeech accuracy, and does the intended window predict the previous word?

## Appendix: literature search

Population for both topics: decoders of speech content or speech activity from scalp EEG or MEG recorded during articulated speech, first public before 2024-01, every candidate decided, versions merged by title: 20 prior unique studies (the M12 topic table below). Target first public 2024-08; [concurrent] 2024-02 to 2025-02.

- M04 uncued-self-initiated-speech-production-decoding (new). Inclusion rule: the population above; design compared is how each production is elicited (a per-trial cue versus self-paced productions without a cue) and whether self-chosen content is decoded; intracranial, fNIRS and fMRI records are outside the setting but every keyword match among them is decided. Counts: slot-filled 3,232 unique studies (M04, neural-signal records); keyword matches (spontaneous, self-paced, self-initiated, uncued, without cues, free choice, natural conversation, own pace, volitional) 64 unique studies (80 records), all decided. Among the 20 prior (confirmed): per-trial cue 19; self-paced without a cue 1, decoding movement timing only [[3]](#ref-3); self-paced with self-chosen content decoded 0. Outside the setting: an intracortical self-paced conversation mode [[4]](#ref-4) (prior) and an ECoG decoder of freely chosen answers produced at a response cue [[6]](#ref-6) (prior). Read: [[3]](#ref-3), [[4]](#ref-4), [[6]](#ref-6) (prior), [[2]](#ref-2) (state of the art).
- M12 articulated-speech-noninvasive-muscle-artifact-control (topic table, appended). Inclusion rule: the population above; design compared is the control for muscle contamination. Counts: slot-filled 6,960 unique studies (M12); keyword matches 407 unique studies (main text). Among the 20 prior (confirmed): no control stated 11, artifact removal only 5, decoding window before articulation 3, EMG-only decoder as a modality comparison 1, decoding from the muscle reference alone 0. The target: artifact removal only, window ending at acoustic onset. Read: [[3]](#ref-3), [[7]](#ref-7) (prior), [[2]](#ref-2) (state of the art).

## References

Numbered by first citation. BibTeX in the same order and keys: [neural-decoding-of-spontaneous-overt-and-intended-speech.bib](neural-decoding-of-spontaneous-overt-and-intended-speech.bib).

1. <a id="ref-1"></a>Dash, D., Ferrari, P., Wang, J. “Neural Decoding of Spontaneous Overt and Intended Speech.” *Journal of Speech, Language, and Hearing Research*, 2024, 67(11), 4216-4225. doi:[10.1044/2024_JSLHR-24-00046](https://doi.org/10.1044/2024_JSLHR-24-00046). Target. [wiki: doi-10.1044-2024-jslhr-24-00046](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1044-2024-jslhr-24-00046/article.md) [wiki: pmc-12379578-dashspont](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12379578-dashspont/article.md) [wiki: pmc-12379578-intentsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12379578-intentsp/article.md) [wiki: pmc-12379578-spont-intend](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12379578-spont-intend/article.md) [wiki: pmc-12379578-spontaneous](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12379578-spontaneous/article.md)
2. <a id="ref-2"></a>Alba Diaz, P. A., Kwon, J., Berstis, K., Weed, M., Ferrari, P., Wang, J. “Optimal sensor set for MEG-based spontaneous and intended speech decoding toward practical communication.” *Frontiers in Human Neuroscience*, 2026, 20, 1925703. doi:[10.3389/fnhum.2026.1925703](https://doi.org/10.3389/fnhum.2026.1925703). Same laboratory and dataset; state of the art on this dataset. [later] [wiki: pmc-13642280-megsensorset](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megsensorset/article.md) [wiki: fnhum-1925703-meg-sensor-set](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/fnhum-1925703-meg-sensor-set/article.md) [wiki: pmc-13642280-megopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megopt/article.md) [wiki: pmc-13642280-megsens](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megsens/article.md) [wiki: pmc-13642280-megsensor](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megsensor/article.md) [wiki: pmc-13642280-megsensors](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megsensors/article.md) [wiki: pmc-13642280-megspk](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megspk/article.md)
3. <a id="ref-3"></a>Brumberg, J. S., Castro, N., Rao, A. “Temporal dynamics of the speech readiness potential, and its use in a neural decoder of speech-motor intention.” *Proc. Interspeech 2015*, 2015, 1126-1130. doi:[10.21437/Interspeech.2015-295](https://doi.org/10.21437/Interspeech.2015-295). Prior; self-paced uncued EEG with self-chosen words, window aligned to lip EMG onset; deciding prior for M04 and M12. [wiki: isca-brumberg15-readiness](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-brumberg15-readiness/article.md)
4. <a id="ref-4"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An Accurate and Rapidly Calibrating Speech Neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609-618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). Prior (medRxiv 10.1101/2023.12.26.23300110, 2023-12); intracortical self-paced conversation mode. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: pmc-11328962-rapidcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11328962-rapidcal/article.md) [wiki: doi-10.1056-NEJMoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-NEJMoa2314132/article.md) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md)
5. <a id="ref-5"></a>Dash, D., Ferrari, P., Wang, J. “Decoding Imagined and Spoken Phrases From Non-invasive Neural (MEG) Signals.” *Frontiers in Neuroscience*, 2020, 14, 290. doi:[10.3389/fnins.2020.00290](https://doi.org/10.3389/fnins.2020.00290). Prior; same laboratory, cued phrase paradigm. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-and-spoken-phrases-from-non-invasive-neural-meg-signals) [wiki: doi-10.3389-fnins.2020.00290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2020.00290/article.md) [wiki: pmc-7154084-megphrases](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7154084-megphrases/article.md)
6. <a id="ref-6"></a>Moses, D. A., Leonard, M. K., Makin, J. G., Chang, E. F. “Real-time decoding of question-and-answer speech dialogue using human cortical activity.” *Nature Communications*, 2019, 10, 3096. doi:[10.1038/s41467-019-10994-4](https://doi.org/10.1038/s41467-019-10994-4). Prior; ECoG, freely chosen answers produced at a response cue. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-decoding-of-question-and-answer-speech-dialogue-using-human-cortical-activity) [wiki: pmc-6667454-qa](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qa/article.md) [wiki: pmc-6667454-qadecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qadecode/article.md) [wiki: pmc-6667454-qadialogue](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qadialogue/article.md) [wiki: doi-10.1038-s41467-019-10994-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-019-10994-4/article.md)
7. <a id="ref-7"></a>Wilmskoetter, J., Roth, R., McDowell, K., Munsell, B., Fontenot, S., Andrews, K., et al. “Semantic Categorization of Naming Responses Based on Prearticulatory Electrical Brain Activity.” *Journal of Clinical Neurophysiology*, 2023, 40(7), 608-615. doi:[10.1097/WNP.0000000000000933](https://doi.org/10.1097/WNP.0000000000000933). Prior; EEG decoding window that ends before the earliest spoken response. [wiki: pmc-10628367-semcat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10628367-semcat/article.md)
