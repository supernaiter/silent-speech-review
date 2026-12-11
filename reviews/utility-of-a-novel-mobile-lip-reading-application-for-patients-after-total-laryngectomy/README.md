# Utility of a Novel Mobile Lip-Reading Application for Patients After Total Laryngectomy

Fassler, C. A., Krishnapura, S. G., Sharbel, D., Rosenthal, E., Netterville, J., Mannion, K., Langerman, A., Sinard, R., Rohde, S., Topf, M. C. · Otolaryngology–Head and Neck Surgery 174(2), 582-586 · 2026 · [doi:10.1002/ohn.70098](https://doi.org/10.1002/ohn.70098)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Not described; vendor-trained recognizer | Prompted recordings from many speakers [@musalia2023user] |  | ✕ Not reported (Training data and speakers not stated.) |
| M02 Teacher signal | Not described | – |  | ✕ Not reported (–) |
| M03 Train / calibrate | No calibration to the patient described | Speaker-independent model, optional user calibration [@musalia2023user] |  | ✕ Not reported (Authors propose preoperative practice.) |
| M04 Use-time act | Silent mouthing of library phrases from postoperative day 1 | Silent mouthing of a closed phrase set |  | ● Standard (Same task as the earlier bedside study.) |
| M05 Sensing | Tablet camera video of the face | Handheld-device camera video |  | ● Standard (–) |
| M06 Decoding | Server-side recognizer, method not stated | Lip-region features, DNN or DTW matching [@musalia2023user] |  | ✕ Not reported (Which recognizer ran is not stated.) |
| M07 Runtime aids | Fixed phrase library, size not stated | Closed phrase set |  | ✕ Not reported (Chance level cannot be computed.) |
| M08 Output | Phrase text spoken by text-to-speech | Phrase text and synthetic audio |  | ● Standard (–) |
| M09 Confirmation | Three candidates shown; patient selects; speech output | Three ranked candidates, user confirms [@musalia2023user] |  | ● Standard (–) |
| M10 Correction | Re-recording; Table 1 calls R1-R3 video attempts | – |  | ✕ Not reported (Attempts and ranks are conflated.) |
| M11 Eval reference | How a correct transaction was judged is not stated | Intended phrase confirmed by the user |  | ✕ Not reported (–) |
| M12 Evaluation | Pooled accuracy over 652 transactions, per-patient table, custom survey | Pooled phrase accuracy per recording |  | ● Standard (No comparison arm; valid-transaction rule not stated.) |
| M13 Hardware & limits | 16 laryngectomy patients on the ward from postoperative day 1, with minimal coaching by research staff | Laryngectomy patients tested in a lab after healing or with an established voice | 5 of 8 | ▲ Ahead (0 of 7 prior laryngectomy studies tested patients in the first postoperative days; the one lip-video study with a laryngectomy speaker was a laboratory test.) |

</details>

## Verdict

No earlier result shares this study's measure [[1]](#ref-1): the only bedside figures for the same app, 75% first choice and 86% over the three candidates of one recording from 14 tracheostomy patients [[2]](#ref-2), differ in patient group, denominator and staff help, and this paper names no recognizer, while this paper's 43% and 67% count success on the first and within three attempts over 652 transactions; at face value they are lower, and no later study reports a matched figure. Its one change is the operating context (M13), and it is ahead: none of the 8 earlier decoders with results from voiceless patients tested laryngectomy patients in the first postoperative days, the only earlier visual decoder with a laryngectomy speaker combined lip video with tongue ultrasound in a laboratory [[3]](#ref-3), and every laryngectomy study that states timing waited for healing or an established voice [[4]](#ref-4), [[5]](#ref-5) (Appendix). Every other component is the app as shipped; recognizer, library size and correctness rule are not stated. The text defines the 67% as success within three video attempts, but the table's labels read as candidate ranks (Table 1). Feasibility in 16 patients holds; preference over writing and home use rest on a survey with no comparison arm.

## Against the field, component by component

### M13 Operating context: laryngectomy patients on the ward from postoperative day 1

**Usual approach:** 5 of the 8 earlier decoders that report results from voiceless patients' own silent articulation recorded laryngectomy participants in a laboratory session after healing or once they spoke with a tracheo-esophageal voice or an electrolarynx (Appendix): Meltzner et al. recruited patients at least 6 months after surgery [[4]](#ref-4), Kim et al. four or five years after [[5]](#ref-5), and later studies used established electrolarynx or tracheo-esophageal speakers [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8); timing is not given for one sEMG patient [[9]](#ref-9) or for the laryngectomy speaker of an ultrasound-and-lip-video recognizer [[3]](#ref-3). Here 16 laryngectomy patients use the app from postoperative day 1, with daily visits of 5 to 10 minutes over 7 to 10 days (Methods).

**State of the art:** the nearest lip-video figures from voiceless patients remain the 2023 bedside study of the same app: 75% rank-1 and 86% over three candidates with its neural recognizer, on 516 phrase-identifiable of 616 recordings from 14 tracheostomy patients, mostly aided by staff [[2]](#ref-2). At face value it is 32 points lower on first choice<!--calc-->; its 67% matches nothing in 2023 if it counts attempts. No later study reports lip-video accuracy from patients [[10]](#ref-10), [[11]](#ref-11).

Ahead by design, repeated over 16 patients and resting on the participant sections of the priors; the authors themselves note that earlier work ran in controlled settings or on healthy controls (Introduction). The gap does not show that the app fails after laryngectomy: the 2023 study excluded unidentifiable recordings [[2]](#ref-2), this one counts "valid transactions" by an unstated rule and does not say whether the neural (75%) or time-warping (48% rank-1) recognizer ran.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Not described; vendor-trained recognizer | Prompted recordings from many speakers [[2]](#ref-2) | – | not reported |
| M02 Training-only supervision | Not described | – | – | not reported |
| M03 Training and adaptation | No calibration to the patient described | Speaker-independent model, optional user calibration [[2]](#ref-2) | – | not reported |
| M04 Use-time action | Silent mouthing of library phrases from postoperative day 1 | Silent mouthing of a closed phrase set | – | standard |
| M05 Sensors | Tablet camera video of the face | Handheld-device camera video | – | standard |
| M06 Processing and decoding | Server-side recognizer, method not stated | Lip-region features, DNN or DTW matching [[2]](#ref-2) | – | not reported |
| M07 Lexicon and LM | Fixed phrase library, size not stated | Closed phrase set | – | not reported |
| M08 Output | Phrase text spoken by text-to-speech | Phrase text and synthetic audio | – | standard |
| M09 Confirmation | Three candidates shown; patient selects; speech output | Three ranked candidates, user confirms [[2]](#ref-2) | – | standard |
| M10 Correction | Re-recording; Table 1 calls R1-R3 video attempts | – | – | not reported |
| M11 Reference construction | How a correct transaction was judged is not stated | Intended phrase confirmed by the user | – | not reported |
| M12 Evaluation | Pooled accuracy over 652 transactions, per-patient table, custom survey | Pooled phrase accuracy per recording | – | standard |
| M13 Device and cost | 16 laryngectomy patients on the ward from postoperative day 1, with minimal coaching by research staff | Tested in a lab after healing or with an established voice, of 8 prior (5) | Nearest, unmatched: [[2]](#ref-2) (2023): 75% first choice, 86% over three candidates, same app, 14 tracheostomy patients | ahead |

## Where the claims outrun the evidence

- The text defines R1 to R3 as video attempts (Results; Table 1 title and legend), but the column labels ("Return 1 (R1)", and a "Rank-1 accuracy (R1 + R2 + R3)" column that holds R1 alone, e.g. 5 of 11 = 45.45% for patient 1) and the three candidates per recording, reported as ranks in 2023 [[2]](#ref-2), make the figures readable as ranks.
- The earlier study's "74% to 86%" (Methods) spans two recognizers [[2]](#ref-2), not a range of conditions.
- Demographic and survey shares fit 15 patients, not 16 (73% male, 80% and 20% indication, 86.7% preoperative visit, 66.7% care-team use; § Results), and 69.7% is a whole share of neither<!--calc-->.
- Preference over writing and independent home use (§ Conclusion) rest on a custom survey without a writing arm; the authors themselves call for such comparisons and note that nursing feedback was not collected.

## What the field needs next

- M13 and M12: a crossover against a writing board on the ward, with time to message, message success including failed transactions, and nursing ratings.
- M03: preoperative enrollment, as the authors propose (Conclusion), calibrating on each patient's own recordings, as in lip reading trained on video recorded before voice loss [[12]](#ref-12) or the user-calibrated time-warping recognizer [[2]](#ref-2).
- M07 and M11: report the phrase library size, chance level, the logged intended phrase, and accuracy per postoperative day.

## Questions for the authors

- Do R1 to R3 denote the three candidates returned for one recording, or up to three recordings of the same phrase?
- Which recognizer ran, was it adapted to any patient, and how many phrases did the library hold?
- How was a transaction judged correct (top candidate or any of the three), and how many were discarded as invalid?
- Do the demographic percentages refer to 15 or 16 patients, and is 69.7% a share of patients or a scale mean?

## Appendix: literature search

- Slot and topic: M13, voiceless-patient-silent-speech-use.
- Inclusion rule: speech decoders (any non-acoustic signal including lip video) that report results from the silent articulation of people left without voice by total laryngectomy, tracheostomy or ventilation, labelled by signal, setting and time since loss of voice. Excluded: tests on healthy speakers only (for example the intensive-care lip-reading corpus of young healthy adults [[13]](#ref-13)), lip video recorded before voice loss [[12]](#ref-12), laryngectomy participants serving only as listeners, acoustic aids and voice conversion of alaryngeal audio, electrolarynx pitch control, brain-computer interfaces, reviews and qualitative studies; versions merged by title; prior = first public before 2025-07, [concurrent] = 2025-07 to 2026-07, [later] = after 2026-07.
- Counts: M13 slot-filled in 6,075 unique studies; keyword matches for laryngectomy, tracheostomy or voice impairment in M13 text of 101 unique studies, plus 291 entries by main-text keyword match; 407 candidate entries, each given an include or exclude decision; every lip-video entry whose main text mentions these conditions (132) was dispositioned, and every work the target cites on silent speech was dispositioned.
- Population: 8 unique prior decoders with results from voiceless patients (5 in the collection, plus [[9]](#ref-9) and [[3]](#ref-3) from their abstracts, and [[2]](#ref-2)); [concurrent] none; [later] 1 [[11]](#ref-11); the [later] qualitative study of the same app [[10]](#ref-10) is excluded.
- Usual design: laryngectomy participants tested in a laboratory session after healing or with an established alaryngeal voice, 5 of 8 (confirmed, participants read, unique studies, prior). Lip video with laryngectomy participants: 1 of 8, in a laboratory [[3]](#ref-3). Laryngectomy participants in the first postoperative days: 0 of 7. Bedside use: 1 of 8 [[2]](#ref-2).
- Read in full: [[2]](#ref-2). Read at the participant sections: [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8).
- Recall sample: 30 keyword matches checked, none with the target's design. Known-item recall: 5 of 5.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Fassler, C. A., Krishnapura, S. G., Sharbel, D., Rosenthal, E., Netterville, J., Mannion, K., et al. “Utility of a Novel Mobile Lip-Reading Application for Patients After Total Laryngectomy.” *Otolaryngology-Head and Neck Surgery*, 2026, 174(2), 582-586. doi:[10.1002/ohn.70098](https://doi.org/10.1002/ohn.70098). Target. [wiki: doi-10.1002-ohn.70098](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-ohn.70098/article.md) [wiki: pmc-12860178-lrapp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12860178-lrapp/article.md) [wiki: pmc-12860178-sravi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12860178-sravi/article.md) [wiki: pmc-12860178-sravi-tl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12860178-sravi-tl/article.md)
2. <a id="ref-2"></a>Musalia, M., Laha, S., Cazalilla-Chica, J., Allan, J., Roach, L., Twamley, J., et al. “A user evaluation of speech/phrase recognition software in critically ill patients: a DECIDE-AI feasibility study.” *Critical Care*, 2023, 27, 277. doi:[10.1186/s13054-023-04420-x](https://doi.org/10.1186/s13054-023-04420-x). Same app at the bedside of 14 tracheostomy patients; cited by the target.
3. <a id="ref-3"></a>Cai, J., Hueber, T., Manitsaris, S., Roussel, P., Crevier-Buchman, L., Stone, M., et al. “Vocal tract imaging system for post-laryngectomy voice replacement.” *2013 IEEE International Instrumentation and Measurement Technology Conference (I2MTC)*, 2013, 676-680. doi:[10.1109/I2MTC.2013.6555501](https://doi.org/10.1109/I2MTC.2013.6555501). Ultrasound and lip video, HMM recognition, three speakers including one laryngectomy speaker, laboratory (abstract).
4. <a id="ref-4"></a>Meltzner, G. S., Heaton, J. T., Deng, Y., De Luca, G., Roy, S. H., Kline, J. C. “Silent Speech Recognition as an Alternative Communication Device for Persons with Laryngectomy.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2386-2398. doi:[10.1109/TASLP.2017.2740000](https://doi.org/10.1109/TASLP.2017.2740000). sEMG, laryngectomy participants at least 6 months after surgery; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-recognition-as-an-alternative-communication-device-for-persons-with-laryngectomy) [wiki: doi-10.1109-taslp.2017.2740000](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp.2017.2740000/article.md)
5. <a id="ref-5"></a>Kim, M., Cao, B., Mau, T., Wang, J. “Speaker-Independent Silent Speech Recognition From Flesh-Point Articulatory Movements Using an LSTM Neural Network.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2323-2336. doi:[10.1109/TASLP.2017.2758999](https://doi.org/10.1109/TASLP.2017.2758999). EMA, two laryngectomy patients four or five years after surgery. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-independent-silent-speech-recognition-from-flesh-point-articulatory-movements-using-an-lstm) [wiki: doi-10.1109-taslp-2017-2758999](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2758999/article.md)
6. <a id="ref-6"></a>Vojtech, J. M., Chan, M. D., Shiwani, B., Roy, S. H., Heaton, J. T., Meltzner, G. S., et al. “Surface Electromyography-Based Recognition, Synthesis, and Perception of Prosodic Subvocal Speech.” *Journal of Speech, Language, and Hearing Research*, 2021, 64(6S), 2134-2153. doi:[10.1044/2021_JSLHR-20-00257](https://doi.org/10.1044/2021_JSLHR-20-00257). sEMG, four laryngectomy participants using an electrolarynx. [wiki: doi-10.1044-2021_jslhr-20-00257](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1044-2021_jslhr-20-00257/article.md)
7. <a id="ref-7"></a>Cao, B., Sebkhi, N., Bhavsar, A., Inan, O. T., Samlan, R., Mau, T., et al. “Investigating Speech Reconstruction for Laryngectomees for Silent Speech Interfaces.” *Proc. Interspeech 2021*, 2021, 651-655. doi:[10.21437/Interspeech.2021-1842](https://doi.org/10.21437/Interspeech.2021-1842). EMA, two laryngectomees with established TEP or electrolarynx speech. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/investigating-speech-reconstruction-for-laryngectomees-for-silent-speech-interfaces) [wiki: isca-cao21-laryngectomy](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cao21-laryngectomy/article.md) [wiki: isca-cao21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cao21_interspeech/article.md)
8. <a id="ref-8"></a>Cao, B., Teplansky, K., Sebkhi, N., Bhavsar, A., Inan, O. T., Samlan, R., et al. “Data Augmentation for End-to-end Silent Speech Recognition for Laryngectomees.” *Proc. Interspeech 2022*, 2022, 3653-3657. doi:[10.21437/Interspeech.2022-10868](https://doi.org/10.21437/Interspeech.2022-10868). EMA, the same two alaryngeal speakers. [wiki: isca-cao22b-ssaugment](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cao22b-ssaugment/article.md) [wiki: isca-cao22b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cao22b_interspeech/article.md)
9. <a id="ref-9"></a>Rameau, A. “Pilot Study for a Novel and Personalized Voice Restoration Device for Patients with Laryngectomy.” *Head & Neck*, 2020, 42(5), 839-845. doi:[10.1002/hed.26057](https://doi.org/10.1002/hed.26057). sEMG, one laryngectomy patient, two words; cited by the target.
10. <a id="ref-10"></a>McClintock, C., Connolly, B., McAuley, D. F., McConnell, R., Blackwood, B. “Exploring the acceptability of a lip-reading app in acute and critical care: perspectives from patients with tracheostomies, relatives and healthcare professionals.” *Intensive and Critical Care Nursing*, 2027, 98, 104579. doi:[10.1016/j.iccn.2026.104579](https://doi.org/10.1016/j.iccn.2026.104579). Same app, qualitative acceptability study; online September 2026. [later] [wiki: doi-10.1016-j.iccn.2026.104579](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.iccn.2026.104579/article.md)
11. <a id="ref-11"></a>Kaushal, N. K., Comstock, D. C., Belafsky, P. C., Ramirez-Aristizabal, A., Miller, L. M. “Noninvasive Speech Restoration After Total Laryngectomy Using Surface Electromyography: Pilot Study.” *Laryngoscope Investigative Otolaryngology*, 2026, 11(5), e70559. doi:[10.1002/lio2.70559](https://doi.org/10.1002/lio2.70559). sEMG synthesis, one laryngectomy patient. [later] [wiki: doi-10.1002-lio2.70559](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-lio2.70559/article.md) [wiki: pmc-13537912-laryngsemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13537912-laryngsemg/article.md) [wiki: pmc-13537912-larysemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13537912-larysemg/article.md) [wiki: pmc-13537912-semg-larynx](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13537912-semg-larynx/article.md) [wiki: pmc-13537912-semg_laryngectomy](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13537912-semg_laryngectomy/article.md) [wiki: pmc-13537912-semglar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13537912-semglar/article.md)
12. <a id="ref-12"></a>Voutos, Y., Drakopoulos, G., Chrysovitsiotis, G., Zachou, Z., Kikidis, D., Kyrodimos, E., et al. “Multimodal Lip-Reading for Tracheostomy Patients in the Greek Language.” *Computers*, 2022, 11(3), 34. doi:[10.3390/computers11030034](https://doi.org/10.3390/computers11030034). Lip reading trained on video recorded before voice loss (abstract).
13. <a id="ref-13"></a>Laux, H., Hallawa, A., Assis, J. C. S., Schmeink, A., Martin, L., Peine, A. “Two-stage visual speech recognition for intensive care patients.” *Scientific Reports*, 2023, 13, 928. doi:[10.1038/s41598-022-26155-5](https://doi.org/10.1038/s41598-022-26155-5). Healthy speakers recorded in an ICU room. [wiki: doi-10.1038-s41598-022-26155-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-26155-5/article.md) [wiki: pmc-9844948-icuvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9844948-icuvsr/article.md) [wiki: pmc-9844948-vsricu](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9844948-vsricu/article.md)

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
- [`components/M13/voiceless-patient-silent-speech-use.csv`](../../components/M13/voiceless-patient-silent-speech-use.csv): M13 topic "voiceless-patient-silent-speech-use", every candidate paper with its decision (6075 slot-filled, 101 pattern match, usual design in 5, 5 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
