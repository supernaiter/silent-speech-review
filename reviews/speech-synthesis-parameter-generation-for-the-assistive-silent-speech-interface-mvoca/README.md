# Speech Synthesis Parameter Generation for the Assistive Silent Speech Interface MVOCA

Robin Hofe, Stephen R. Ell, Michael J. Fagan, James M. Gilbert, Phil D. Green, Roger K. Moore, Sergey I. Rybchenko. Proc. Interspeech 2011, 3009-3012, 2011. [doi:10.21437/Interspeech.2011-753](https://doi.org/10.21437/Interspeech.2011-753)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt read sentences, parallel audio | Overt speech with parallel audio |  | ● Standard (One male speaker (§3).) |
| M02 Teacher signal | Formant tracks from parallel audio | Acoustic features from parallel audio |  | ● Standard (Automatic tracks, hand-pruned (§3).) |
| M03 Train / calibrate | Speaker-dependent linear regression | Speaker-dependent training |  | ● Standard (No route for voiceless users.) |
| M04 Use-time act | Overt speech | Overt articulation |  | ● Standard (No silent condition (§3).) |
| M05 Sensing | 7 magnets, 12 field channels | EMA coil tracking |  | ● Standard (From [@hofe2010evaluation].) |
| M06 Decoding | Linear regression, 36 inputs | Non-linear mapping | 12 of 16 | ▼ Behind (Linear judged insufficient in [@engwall2005articulatory].) |
| M07 Runtime aids | None | None |  | ● Standard (Direct mapping.) |
| M08 Output | F1 and F2 tracks, no waveform | Audible speech | 6 of 9 | ▼ Behind (No F0, voicing or frication (§5).) |
| M09 Confirmation | None, offline | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Automatic tracker output | Parallel audio as reference |  | ● Standard (Tracker quality not assessed (§4).) |
| M12 Evaluation | r and error, 5 overlapping splits | Correlation or spectral error against parallel audio |  | ● Standard (No baseline (Table 1).) |
| M13 Hardware & limits | Offline, real time argued | Laboratory recording |  | ✕ Not reported (No latency measured (§4).) |

</details>

## Verdict

In August 2011 the paper's linear prediction of F1 and F2 from PMA signals (mean correlations 0.56 and 0.71 over five random splits of one speaker's 100 sentences, Table 1) [[1]](#ref-1) shared a measure but no parameter set with earlier work: linear prediction of line spectrum pairs from measured articulation had given correlations of 0.76-0.78 from vocal-tract and facial data [[2]](#ref-2) and 0.54-0.61 from tongue EMA on syllables [[3]](#ref-3), and an EMA synthesiser 0.60 linear against 0.67 with a small network [[4]](#ref-4); today the same sensor gives 74.81% words correct over six speakers and 92.00% for the best one [[5]](#ref-5) [later]. Both changed components, the mapping (M06) and the output (M08), are behind the best comparable work: 12 of 16 earlier studies in this setting learned a non-linear mapping and 6 of the 9 with text rendered audible speech (Appendix), whereas the paper fits a linear regression to two formant tracks and synthesises nothing. Its conclusion of "a direct relationship" (§5) rests on positive correlations without a baseline, from overt speech of one speaker with parallel audio (§3), which the intended laryngectomy users cannot supply. The real-time and feedback arguments (§2.2, §4) are untested, though intracortical formant synthesis with feedback within 50 ms existed in 2009 [[6]](#ref-6).

## Against the field, component by component

### M06 Processing: linear regression to formants

**Usual approach:** Before 2011-02, 12 of 16 studies mapping measured articulation to acoustic parameters were non-linear: lookup or unit selection 4, GMM or HMM regression 4 [[7]](#ref-7), [[8]](#ref-8), networks 4 [[4]](#ref-4); the 2 linear ones were association analyses without synthesis [[2]](#ref-2), [[3]](#ref-3) (Appendix). The paper regresses F1 and F2 linearly on 36 inputs, 12 field channels with velocities and accelerations (§3, §4).

**State of the art:** On the same sensor, a DNN mapping reached 69.48% words correct for six speakers in 2017, with GMM, DNN and RNN mappings not significantly different (Table II) [[5]](#ref-5) [later]; formant correlations are not reported there.

The closest prior compared linear estimation with a one-hidden-layer network on the same EMA and facial data and found the linear output "clearly not enough to achieve acceptable speech synthesis" (Sec. 5.1) [[4]](#ref-4). The paper's correlations fall in the same range, on two formants and with no listening check, so they do not show that a linear map suffices; a five-unit hidden layer as in [[4]](#ref-4) needs about 185 multiply-adds per formant per frame against 36<!--calc-->, so speed (§4) hardly favours linear. A GMM mapping from ultrasound appeared at the same conference [[9]](#ref-9) [concurrent]. Verdict: behind, against the best comparable work [[4]](#ref-4) and 11 further non-linear priors (Appendix).

### M08 Output: formant tracks without a waveform

**Usual approach:** 6 of the 9 earlier studies in this setting with text rendered audible speech, among them [[4]](#ref-4) and [[8]](#ref-8); 2 reported parameter error only and 1 is unresolved (Appendix). Direct frame-wise mapping, the route §2.2 argues for, was already usual (14 of 16, Appendix). The paper outputs predicted F1 and F2 only (Table 1).

**State of the art:** PMA direct synthesis reached 74.81% words correct with whispered excitation over six speakers and 92.00% for the best (Tables II-III), 21 listeners, in 2017 [[5]](#ref-5) [later].

The case for direct synthesis rests on users adapting through auditory feedback (§2.2), a loop already run with an intracortical decoder driving F1 and F2 of a formant synthesiser, where vowel hit rate rose from 45% to 70% with practice [[6]](#ref-6); it lies outside this articulatory setting and is uncited. The authors frame the study as a feasibility test of parameter inference (Abstract), but without F0, voicing or frication, left to future work (§5), nothing can be heard, so neither intelligibility nor feedback is testable. Verdict: behind, against [[4]](#ref-4), which rendered and judged its predicted spectra.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt read sentences, parallel audio | Overt speech with parallel audio | – | standard |
| M02 Training-only supervision | Formant tracks from parallel audio | Acoustic features from parallel audio | – | standard |
| M03 Training and adaptation | Speaker-dependent linear regression | Speaker-dependent training | – | standard |
| M04 Use-time action | Overt speech | Overt articulation | – | standard |
| M05 Sensors | 7 magnets, 12 field channels | EMA coil tracking | – | standard |
| M06 Processing and decoding | Linear regression, 36 inputs | Non-linear mapping (12) | 69.48% words correct, DNN, 6 PMA speakers [[5]](#ref-5) | behind |
| M07 Lexicon and LM | None | None | – | standard |
| M08 Output | F1 and F2 tracks, no waveform | Audible speech (6) | 74.81% words correct over 6 PMA speakers, 92.00% best speaker [[5]](#ref-5) | behind |
| M09 Confirmation | None, offline | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Automatic tracker output | Parallel audio as reference | – | standard |
| M12 Evaluation | r and error, 5 overlapping splits | Correlation or spectral error against parallel audio | – | standard |
| M13 Device and cost | Offline, real time argued | Laboratory recording | – | not reported |

## Where the claims outrun the evidence

- "a direct relationship" (§5) has no baseline such as the mean training formant (Table 1), and uses only the 38.1% of frames kept as valid speech after hand pruning (§3); whether test frames were pruned is not stated.
- "Set1 was the worst and set2 the best performer in both formants" (§4) holds for correlation, not error: set 3 has the largest F1 error (98.7 Hz), set 4 the smallest F2 error (199.9 Hz) (Table 1).
- The five splits redraw 10 test sentences from the same 100 (§4), so the spread (F1 0.48 to 0.61, F2 0.62 to 0.76; Table 1) is not an independent estimate; the authors read it as a need for more data (§4).
- Real-time use (§4) is argued from an operation count, not measured.

## What the field needs next

1. M06: linear against non-linear mappings with context windows on the same PMA data, held out by session, against a mean-formant baseline.
2. M08: predicted formants rendered through a formant synthesiser and transcribed by listeners, then closed-loop use as in [[6]](#ref-6).
3. M03: a training route for users without voice, such as reference-speaker audio aligned to silently mouthed PMA data.

## Questions for the authors

- Were test frames restricted to the valid 38.1%, and how do correlations change on all speech frames?
- Was the 50 ms lag tested by shifting the audio against the sensor frames?

## Appendix: literature search

Setting for M06 and M08 (one definition): decoders that synthesise speech audio or acoustic synthesis parameters from measured articulatory signals (EMA, PMA, ultrasound with or without lip video, surface EMG); inversion, talking heads, recognisers, NAM and other body-conducted acoustic input, target-driven articulatory synthesisers, corpora and reviews excluded; versions merged by title. Prior = first public before 2011-02 (target first public 2011-08); [concurrent] 2011-02 to 2012-02; [later] after 2012-02. Intracortical decoders are outside the setting; [[6]](#ref-6) is named as a cross-signal precedent and not counted. The group's three earlier designs are recognisers ([[10]](#ref-10); Gilbert et al. 2010, the target's reference 4; [[11]](#ref-11)), outside the setting. The target's 13 references contain no study in the setting.

- **M06 / articulatory-to-acoustic-mapping-family.** Inclusion rule: topic table rule, re-dated for this target. Counts: 7,345 slot-filled; 140 unique studies by keyword match over all years, each with an include or exclude decision, plus 6 candidates from this review's own keyword search (NAM conversion, model-driven or robotic synthesis, a book chapter), all excluded. Prior in the setting: 16 unique studies; 9 checked in their own text, the family of the other 7 taken from the studies that cite them. Yehia et al. 1998 and Jiang et al. 2002 are included: both predict line spectrum pairs linearly from measured articulation and report correlations, as association analyses without synthesis. Mapping family: lookup or unit selection 4, GMM or HMM regression 4, network 4, model-based synthesiser 2, linear as main design 2 ([[2]](#ref-2), [[3]](#ref-3)); linear estimation as a comparison condition 1 ([[4]](#ref-4)); non-linear data-driven 12 of 16. Output, same population (M08): audible speech rendered 6 of 9 with text, parameter error only 2 (Felps et al. 2010, which defers its listening test; [[3]](#ref-3)), unresolved 1 (Steiner and Richmond 2009), the other 7 unclassified; route: direct frame-wise 14 of 16, recognised phones constraining unit selection 2 of 16. [concurrent]: [[9]](#ref-9). Read: [[4]](#ref-4), [[3]](#ref-3), [[8]](#ref-8), [[6]](#ref-6), [[9]](#ref-9), [[5]](#ref-5). Known-item recall 1.0 (8 of 8 in-setting studies up to 2011 found by this review's keyword search are in the table).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Hofe, R., Ell, S. R., Fagan, M. J., Gilbert, J. M., Green, P. D., Moore, R. K., et al. “Speech Synthesis Parameter Generation for the Assistive Silent Speech Interface MVOCA.” *Proc. Interspeech 2011*, 2011, 3009-3012. doi:[10.21437/Interspeech.2011-753](https://doi.org/10.21437/Interspeech.2011-753). Target. [wiki: isca-hofe11-mvoca](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe11-mvoca/article.md) [wiki: isca-hofe11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe11_interspeech/article.md)
2. <a id="ref-2"></a>Yehia, H., Rubin, P., Vatikiotis-Bateson, E. “Quantitative association of vocal-tract and facial behavior.” *Speech Communication*, 1998, 26(1-2), 23-43. doi:[10.1016/S0167-6393(98)00048-X](https://doi.org/10.1016/S0167-6393(98)00048-X).
3. <a id="ref-3"></a>Jiang, J., Alwan, A., Keating, P. A., Auer, E. T., Bernstein, L. E. “On the Relationship between Face Movements, Tongue Movements, and Speech Acoustics.” *EURASIP Journal on Applied Signal Processing*, 2002, 2002(11), 1174-1188. doi:[10.1155/S1110865702206046](https://doi.org/10.1155/S1110865702206046). [wiki: doi-10.1155-s1110865702206046](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-s1110865702206046/article.md)
4. <a id="ref-4"></a>Engwall, O. “Articulatory synthesis using corpus-based estimation of line spectrum pairs.” *Proc. Interspeech 2005*, 2005, 1909-1912. doi:[10.21437/Interspeech.2005-599](https://doi.org/10.21437/Interspeech.2005-599). [wiki: isca-engwall05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-engwall05_interspeech/article.md)
5. <a id="ref-5"></a>Gonzalez, J. A., Cheah, L. A., Gomez, A. M., Green, P. D., Gilbert, J. M., Ell, S. R., et al. “Direct Speech Reconstruction From Articulatory Sensor Data by Machine Learning.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2362-2374. doi:[10.1109/TASLP.2017.2757263](https://doi.org/10.1109/TASLP.2017.2757263). [later] [wiki: doi-10.1109-taslp-2017-2757263](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2757263/article.md)
6. <a id="ref-6"></a>Guenther, F. H., Brumberg, J. S., Wright, E. J., Nieto-Castanon, A., Tourville, J. A., Panko, M., et al. “A Wireless Brain-Machine Interface for Real-Time Speech Synthesis.” *PLoS ONE*, 2009, 4(12), e8218. doi:[10.1371/journal.pone.0008218](https://doi.org/10.1371/journal.pone.0008218). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-wireless-brain-machine-interface-for-real-time-speech-synthesis) [wiki: doi-10.1371-journal.pone.0008218](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0008218/article.md) [wiki: pmc-2784218-wireless](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wireless/article.md) [wiki: pmc-2784218-wirelesssynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wirelesssynth/article.md)
7. <a id="ref-7"></a>Toda, T., Black, A. W., Tokuda, K. “Statistical mapping between articulatory movements and acoustic spectrum using a Gaussian mixture model.” *Speech Communication*, 2008, 50(3), 215-227. doi:[10.1016/j.specom.2007.09.001](https://doi.org/10.1016/j.specom.2007.09.001).
8. <a id="ref-8"></a>Toth, A. R., Wand, M., Schultz, T. “Synthesizing Speech from Electromyography using Voice Transformation Techniques.” *Proc. Interspeech 2009*, 2009, 652-655. doi:[10.21437/Interspeech.2009-229](https://doi.org/10.21437/Interspeech.2009-229). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/synthesizing-speech-from-electromyography-using-voice-transformation-techniques) [wiki: isca-toth09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth09_interspeech/article.md)
9. <a id="ref-9"></a>Hueber, T., Benaroya, E., Denby, B., Chollet, G. “Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface.” *Proc. Interspeech 2011*, 2011, 593-596. doi:[10.21437/Interspeech.2011-239](https://doi.org/10.21437/Interspeech.2011-239). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/statistical-mapping-between-articulatory-and-acoustic-data-for-an-ultrasound-based-silent-speech-int) [wiki: isca-hueber11-usmapping](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11-usmapping/article.md) [wiki: isca-hueber11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11_interspeech/article.md)
10. <a id="ref-10"></a>Fagan, M. J., Ell, S. R., Gilbert, J. M., Sarrazin, E., Chapman, P. M. “Development of a (silent) speech recognition system for patients following laryngectomy.” *Medical Engineering & Physics*, 2008, 30(4), 419-425. doi:[10.1016/j.medengphy.2007.05.003](https://doi.org/10.1016/j.medengphy.2007.05.003).
11. <a id="ref-11"></a>Hofe, R., Ell, S. R., Fagan, M. J., Gilbert, J. M., Green, P. D., Moore, R. K., et al. “Evaluation of a Silent Speech Interface Based on Magnetic Sensing.” *Proc. Interspeech 2010*, 2010, 246-249. doi:[10.21437/Interspeech.2010-102](https://doi.org/10.21437/Interspeech.2010-102). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/evaluation-of-a-silent-speech-interface-based-on-magnetic-sensing) [wiki: isca-hofe10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10_interspeech/article.md) [wiki: isca-hofe10-magsense](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10-magsense/article.md) [wiki: isca-hofe10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10/article.md)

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
- [`components/M06/articulatory-to-acoustic-mapping-family.csv`](../../components/M06/articulatory-to-acoustic-mapping-family.csv): M06 topic "articulatory-to-acoustic-mapping-family", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [Audio-Visual Speech Recognition Incorporating Facial Depth Information Captured by the Kinect](../audio-visual-speech-recognition-incorporating-facial-depth-information-captured-by-the-kinect/) (2012). First audio-visual recogniser fed by an active depth sensor, with the group's concurrent PETRA paper; on its own digit corpus depth added under a point over video, too little to show it helps.
- [Phoneme-to-Viseme Mapping for Visual Speech Recognition](../phoneme-to-viseme-mapping-for-visual-speech-recognition/) (2012). Five viseme maps as HMM units: standard; one corpus, one split, no spread, repeating the authors' 2011 four-map ranking. Jeffers leads on class count, as the authors note.
- [A robust audio-visual speech recognition using audio-visual voice activity detection](../a-robust-audio-visual-speech-recognition-using-audio-visual-voice-activity-detection/) (2010). No shared measure: an audio-visual speech detector before audio-visual digit recognition adds 3.3 and 1.4 points at 5 dB, but the pairing existed in 2009 and the gains carry no spread or test.
- [A Study of Influence of Word Lip Reading by Change of Frame Rate](../a-study-of-influence-of-word-lip-reading-by-change-of-frame-rate/) (2010). No shared measure: 94.6% on its own 25-word Japanese corpus with 60 fps video, 90% or more at matched rates down to 10 fps; its claim that test frame rate matters more may stem from the matcher.
- [An Investigation Into Features For Multi-View Lipreading](../an-investigation-into-features-for-multi-view-lipreading/) (2010). No shared measure: on two speakers a new DCT mask cut frontal-trained profile WER from 45.56% to 22.78%; first error curve over ten head angles. The mask was chosen using the profile test data.
- [Evaluation of a Silent Speech Interface Based on Magnetic Sensing](../evaluation-of-a-silent-speech-interface-based-on-magnetic-sensing/) (2010). PMA sensing and velocity-only HMM features are standard; one speaker spoke aloud, pooled sessions were re-split at random, and endpoints came from audio.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
