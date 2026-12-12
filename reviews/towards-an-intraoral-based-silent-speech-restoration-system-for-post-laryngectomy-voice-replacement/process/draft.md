# Towards an Intraoral-based Silent Speech Restoration System for Post-Laryngectomy Voice Replacement

Lam A. Cheah, James M. Gilbert, Jose A. Gonzalez, Jie Bai, Stephen R. Ell, Phil D. Green, Roger K. Moore. Biomedical Engineering Systems and Technologies (BIOSTEC 2016), CCIS 690, 22-38, 2017. [doi:10.1007/978-3-319-54717-6_2](https://doi.org/10.1007/978-3-319-54717-6_2)

## Verdict

At publication the retainer stood below the best comparable result, about 85.5% word accuracy on connected digits for one speaker (Fig. 9) [[1]](#ref-1) against 95.90% for the group's earlier magnet prototype [[2]](#ref-2), as reported in [[3]](#ref-3), and about 92.5% for its headset in the same figure; it lifts the intraoral figure from 75.7% [[4]](#ref-4) and remains the best one today (Appendix). Its one change, a semi-rigid retainer with the front magnetometer moved off the midline (M05, M13), is standard: the sealed unit came from the conference version, and the gain mixes sensor position with retainer material and fit (§4.5, §6.1). The abstract's "comparable to the external PMA version" overreaches, since the intraoral word error is about twice the headset's in Fig. 9<!--calc-->. Its own Fig. 11 goes unused: at a matched 80 Hz the devices are within about one point, making sampling rate, not placement, the leading suspect for the gap left to further work (§6.2).

## Against the field, component by component

### M05 Sensors: front magnetometer moved off the palatal midline

**Usual approach:** Of 25 magnetically sensed speech decoders first public before 2016-09, 24 sensed from outside the mouth, 18 with wired articulograph coils and 6 with magnetometers on a headset or frame; the only one with magnetometers in the mouth is the conference version of this work [[4]](#ref-4) (Appendix). The chapter keeps its three tri-axial magnetometers at 80 Hz (§4.2, §4.3) and moves the front sensor to the side in the Type II retainer (§6.1).

**State of the art:** Magnet sensing on connected digits peaks at 95.90% word accuracy (2013), with sensors outside the mouth [[2]](#ref-2), as reported in [[3]](#ref-3); the best intraoral figure is this chapter's about 85.5% (Fig. 9) (Appendix).

The relocation targets saturation of the front sensor by the tongue-tip magnet (§6.1). With deltas, Type II reaches about 87% word accuracy against about 75.7% for Type I (Fig. 7), but the retainers also differ in material (soft against Essix C+) and fit (full arch against clasps) (§4.5), so the gain of about 11 points<!--calc--> cannot be assigned to sensor position. Fig. 11 bears more directly on the device gap: at 80 Hz the headset reaches about 89% and the retainer about 88.5%, against about 93.5% for the headset at 100 Hz. The 100-to-80 Hz drop on the headset alone is about two thirds of the 7-point gap in Fig. 9<!--calc-->. The authors list sampling rate among four possible causes (§6.2) but draw no conclusion, and do not weigh the halved sensitivity (230 against 440 LSb/gauss, Table 3) or the missing cancellation (§5.1). Verdict: standard.

### M13 Device: a clasped semi-rigid retainer for the sealed unit

**Usual approach:** Of 4 speech decoders with sensors on an intraoral appliance first public before 2016-09, 3 read the plate with equipment outside the mouth, such as a pseudopalate with circuits bent around the incisors [[5]](#ref-5); the fourth, the conference version, sealed sensors, battery and radio in a retainer [[4]](#ref-4) (Appendix). The chapter adds a clasped Type II retainer (§4.5).

**State of the art:** The best later intraoral recogniser, SilentSpeller (2022), reached 93% word accuracy in silent spelling with its palate cabled to a module outside the mouth (§3.2); its sealed in-mouth prototype reports no recognition results (§8.1.1) [[6]](#ref-6) [later].

The step from the conference version is a retainer, not a new device: the same 40 mAh battery (§4.2) and about one hour of continuous operation (§4.4). The stability that motivates the retainer (§3) returns as a conclusion (§7) without a test under head movement, which the speaker was asked to avoid (§5.1). Verdict: standard; the sealed unit was first shown in the conference version (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt read digit strings, parallel audio | Overt speech with parallel audio | – | standard |
| M02 Training-only supervision | Prompt labels, corrected from audio | Prompt or transcript labels | – | standard |
| M03 Training and adaptation | Speaker-dependent HMMs per session | Speaker-dependent training | – | standard |
| M04 Use-time action | Overt articulation | Overt articulation | – | standard |
| M05 Sensors | 3 tri-axial magnetometers in a semi-rigid retainer, front sensor off the midline | Sensing outside the mouth (EMA coils or magnetometers on a headset) (24) | 95.90% word accuracy, connected digits, magnets sensed outside the mouth, one speaker [[2]](#ref-2) | standard |
| M06 Processing and decoding | Whole-word HMMs on field values plus deltas | HMM recogniser on articulator signals | – | standard |
| M07 Lexicon and LM | 11-digit vocabulary, connected strings | Closed vocabulary | – | standard |
| M08 Output | Digit strings, text-to-speech playback | Text labels | – | standard |
| M09 Confirmation | None, offline | None | – | not applicable |
| M10 Correction | None, offline | None | – | not applicable |
| M11 Reference construction | Prompt labels, endpoints corrected from audio | Prompt labels | – | standard |
| M12 Evaluation | One speaker, two sessions, rotated folds within session | Rotated folds within one speaker | – | standard |
| M13 Device and cost | Sealed retainer (Type II semi-rigid): microcontroller, 40 mAh battery, Bluetooth | Sensor plate read by equipment outside the mouth (3) | – | standard |

## Where the claims outrun the evidence

- "close comparable" (§6.2) is followed at once by "this degradation"; in Fig. 9 the intraoral word error is about 14.5% against about 7.5%<!--calc-->, and sequence accuracy about 66% against about 72.5% (Fig. 10).
- One condition, three values: Type II with deltas reads about 87% in Fig. 7, about 85.5% in Fig. 9 and about 88.5% at 80 Hz in Fig. 11; the headset reads about 92.5% in Fig. 9 and about 93.5% at 100 Hz in Fig. 11. The sessions behind each figure are not stated (§6).
- Error was still falling with more training sets (Fig. 8); the authors stopped for speaker fatigue and detaching magnets (§6.1).
- Active current is 29.5 mA in Table 1 and 30.5 mA in Table 3.
- "a major step towards creating a viable SSI" (§7) rests on overt digits from one speaker already proficient with the headset (§5.1).

## What the field needs next

1. M05: retainers differing only in sensor position, in interleaved sessions, and both devices at one sampling rate in the same sessions.
2. M13: measured battery life, and recognition after reinsertion on other days under head movement.
3. M04: silent articulation by laryngectomy users.

## Questions for the authors

- Which sessions and retainer feed Fig. 7, 9 and 11, and were the headset results recorded for this chapter?
- Were the lower rates of Fig. 11 obtained by decimation or by new recordings?
- Were Type I and Type II recorded in the same sessions, with the same magnet placement?

## Appendix: literature search

Setting: speech decoders (recognition or synthesis) whose test input comes from sensors on the articulators or inside the mouth. Prior = first public before 2016-09 (target first public 2017-03, CCIS 690 online); [concurrent] 2016-09 to 2017-09; [later] after 2017-09. Versions merged by title; the conference version [[4]](#ref-4) counts as a separate earlier design, since it reports the soft retainer only.

- **M05 / magnetometer-speech-sensing.** Inclusion rule: the topic table's rule (speech decoders whose test input is measured with magnetic sensors on or near the face, jaw, tongue or neck), classified by where the sensing elements sit. Counts: 7,329 slot-filled; 352 unique studies with keyword matches; every candidate decided. Prior unique studies: 25; wired EMA coils 18, magnetometers outside the mouth 6, magnetometers inside the mouth 1 (confirmed). [concurrent]: 5 (EMA 3, magnetometers outside the mouth 2, inside the mouth 0). [later] with magnetometers inside the mouth: 0. From the target's reference list, not in the collection: Fagan 2008, Gilbert 2010, [[2]](#ref-2) and Cheah 2015, all with sensors outside the mouth. Read in full: [[4]](#ref-4), [[3]](#ref-3). Known-item recall 1.0 (5 of 5 seeds).
- **M13 / intraoral-sensing-unit-for-speech-decoding.** Inclusion rule: speech decoders (any signal) that recognise or synthesise speech from sensors on an appliance inside the mouth, classified by whether sensing electronics, power and radio are sealed in the mouth or the plate is read by external equipment; phonetic palatography, inversion, feedback displays, corpora, reviews and non-speech intraoral interfaces excluded. Counts: 6,075 slot-filled; 48 unique studies with keyword matches plus 129 records with main-text keyword matches only, each with an include or exclude decision. Prior unique studies: 4; plate read by external equipment 3, self-contained 1 (confirmed). [concurrent]: 1, connection not stated. [later]: 2; cabled 1 ([[6]](#ref-6)), connection not stated 1. Read in full: [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6). Known-item recall 1.0 (5 of 5 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [towards-an-intraoral-based-silent-speech-restoration-system-for-post-laryngectomy-voice-replacement.bib](towards-an-intraoral-based-silent-speech-restoration-system-for-post-laryngectomy-voice-replacement.bib).

1. <a id="ref-1"></a>Cheah, L. A., Gilbert, J. M., Gonzalez, J. A., Bai, J., Ell, S. R., Green, P. D., et al. “Towards an Intraoral-Based Silent Speech Restoration System for Post-laryngectomy Voice Replacement.” *Biomedical Engineering Systems and Technologies (BIOSTEC 2016), Communications in Computer and Information Science 690*, 2017, 22-38. doi:[10.1007/978-3-319-54717-6_2](https://doi.org/10.1007/978-3-319-54717-6_2). Target. [wiki: doi-10.1007-978-3-319-54717-6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-978-3-319-54717-6/article.md)
2. <a id="ref-2"></a>Hofe, R., Ell, S. R., Fagan, M. J., Gilbert, J. M., Green, P. D., Moore, R. K., et al. “Small-vocabulary speech recognition using a silent speech interface based on magnetic sensing.” *Speech Communication*, 2013, 55(1), 22-32. doi:[10.1016/j.specom.2012.02.001](https://doi.org/10.1016/j.specom.2012.02.001).
3. <a id="ref-3"></a>Gonzalez, J. A., Cheah, L. A., Bai, J., Ell, S. R., Gilbert, J. M., Moore, R. K., et al. “Analysis of Phonetic Similarity in a Silent Speech Interface based on Permanent Magnetic Articulography.” *Proc. Interspeech 2014*, 2014, 1018-1022. doi:[10.21437/Interspeech.2014-266](https://doi.org/10.21437/Interspeech.2014-266). [wiki: isca-gonzalez14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez14_interspeech/article.md) [wiki: isca-gonzalez14-pma](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez14-pma/article.md)
4. <a id="ref-4"></a>Cheah, L. A., Bai, J., Gonzalez, J. A., Gilbert, J. M., Ell, S. R., Green, P. D., et al. “Preliminary Evaluation of a Silent Speech Interface based on Intra-Oral Magnetic Sensing.” *Proc. 9th International Joint Conference on Biomedical Engineering Systems and Technologies (BIOSTEC 2016), Vol. 1: BIODEVICES*, 2016, 108-116. doi:[10.5220/0005824501080116](https://doi.org/10.5220/0005824501080116). Earlier conference version of the target (soft retainer only). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/preliminary-evaluation-of-a-silent-speech-interface-based-on-intra-oral-magnetic-sensing) [wiki: doi-10.5220-0005824501080116](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0005824501080116/article.md)
5. <a id="ref-5"></a>Birkholz, P., Dächert, P., Neuschaefer-Rube, C. “Advances in combined electro-optical palatography.” *Proc. Interspeech 2012*, 2012, 703-706. doi:[10.21437/Interspeech.2012-220](https://doi.org/10.21437/Interspeech.2012-220). [wiki: isca-birkholz12_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-birkholz12_interspeech/article.md)
6. <a id="ref-6"></a>Kimura, N., Gemicioglu, T., Womack, J., Zhao, Y., Li, R., Bedri, A., et al. “SilentSpeller: Towards mobile, hands-free, silent speech text entry using electropalatography.” *Proc. CHI Conference on Human Factors in Computing Systems (CHI '22)*, 2022. doi:[10.1145/3491102.3502015](https://doi.org/10.1145/3491102.3502015). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silentspeller) [wiki: doi-10.1145-3491102.3502015](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3491102.3502015/article.md)
