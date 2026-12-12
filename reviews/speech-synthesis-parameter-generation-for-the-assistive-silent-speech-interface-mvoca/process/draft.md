# Speech Synthesis Parameter Generation for the Assistive Silent Speech Interface MVOCA

Robin Hofe, Stephen R. Ell, Michael J. Fagan, James M. Gilbert, Phil D. Green, Roger K. Moore, Sergey I. Rybchenko. Proc. Interspeech 2011, 3009-3012, 2011. [doi:10.21437/Interspeech.2011-753](https://doi.org/10.21437/Interspeech.2011-753)

## Verdict

In August 2011 the paper's linear prediction of F1 and F2 from PMA signals (mean correlations 0.56 and 0.71 over five random splits of one speaker's 100 sentences, Table 1) [[1]](#ref-1) shared no measure with earlier articulatory-to-acoustic decoders; the nearest, an EMA study, had reached mean correlations of 0.60 for linear estimation and 0.67 for a small network on line spectrum pairs in 2005 [[2]](#ref-2), and today the same sensor gives 74.81% words correct on transcribed sentences from six speakers [[3]](#ref-3) [later]. Both changed components, the mapping (M06) and the output (M08), are behind the best comparable work: 12 of 14 earlier decoders in this setting learned a non-linear mapping and 7 of the 8 with text rendered audible speech (Appendix), whereas the paper fits a linear regression to two formant tracks and synthesises nothing. Its conclusion of "a direct relationship" (§5) rests on positive correlations without a baseline, from overt speech of one speaker with parallel audio (§3), which the intended laryngectomy users cannot supply. The real-time and feedback arguments (§2.2, §4) are untested here, although a formant synthesiser driven with feedback within 50 ms had been shown from intracortical signals in 2009 [[4]](#ref-4).

## Against the field, component by component

### M06 Processing: linear regression to formants

**Usual approach:** Before 2011-02, 12 of 14 decoders mapping measured articulation to acoustic parameters were non-linear: lookup or unit selection 4, GMM or HMM regression 4 [[5]](#ref-5), [[6]](#ref-6), networks 4 [[2]](#ref-2); none used a linear map as its main design (Appendix). The paper regresses F1 and F2 linearly on 36 inputs, 12 field channels with velocities and accelerations (§3, §4).

**State of the art:** On the same sensor, a DNN mapping reached 69.48% words correct for six speakers in 2017, with GMM, DNN and RNN mappings not significantly different (Table II) [[3]](#ref-3) [later]; no formant correlations are reported there, so the gap cannot be stated on the paper's measure.

The closest prior compared linear estimation with a one-hidden-layer network on the same EMA and facial data and found the linear output "clearly not enough to achieve acceptable speech synthesis" (Sec. 5.1) [[2]](#ref-2). The paper's correlations fall in the same range, on two formants and with no listening check, so they do not show that a linear map suffices; a small network adds little cost per frame, so speed (§4) hardly favours linear<!--calc-->. A GMM mapping from ultrasound appeared at the same conference [[7]](#ref-7) [concurrent]. Verdict: behind, against the best comparable work [[2]](#ref-2) and 11 further non-linear priors (Appendix).

### M08 Output: formant tracks without a waveform

**Usual approach:** 7 of the 8 earlier decoders in this setting with text rendered audible speech, among them [[2]](#ref-2) and [[6]](#ref-6); 1 is unresolved and none stopped at parameters (Appendix). Direct frame-wise mapping, the route §2.2 argues for, was already usual (12 of 14, Appendix). The paper outputs predicted F1 and F2 only (Table 1).

**State of the art:** PMA direct synthesis reached 74.81% words correct with whispered excitation, six speakers and 21 listeners, in 2017 [[3]](#ref-3) [later].

The case for direct synthesis rests on users adapting through auditory feedback (§2.2), a loop already run with an intracortical decoder driving F1 and F2 of a formant synthesiser, where vowel hit rate rose from 45% to 70% with practice [[4]](#ref-4); it lies outside this articulatory setting and is uncited. Without F0, voicing or frication, left to future work (§5), nothing can be heard, so neither intelligibility nor feedback is testable. Verdict: behind, against [[2]](#ref-2), which rendered and judged its predicted spectra.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt read sentences, parallel audio | Overt speech with parallel audio | – | standard |
| M02 Training-only supervision | Formant tracks from parallel audio | Acoustic features from parallel audio | – | standard |
| M03 Training and adaptation | Speaker-dependent least squares | Speaker-dependent training | – | standard |
| M04 Use-time action | Overt speech | Overt articulation | – | standard |
| M05 Sensors | 7 magnets, 12 field channels | EMA coil tracking | – | standard |
| M06 Processing and decoding | Linear regression, 36 inputs | Non-linear mapping (12) | 69.48% words correct, DNN, 6 PMA speakers [[3]](#ref-3) | behind |
| M07 Lexicon and LM | None | None | – | standard |
| M08 Output | F1 and F2 tracks, no waveform | Audible speech (7) | 74.81% words correct, whispered, 6 PMA speakers [[3]](#ref-3) | behind |
| M09 Confirmation | None, offline | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Automatic tracker output | Parallel audio as reference | – | standard |
| M12 Evaluation | r and error, 5 overlapping splits | Listener test or spectral distortion | – | standard |
| M13 Device and cost | Offline, real time argued | Laboratory recording | – | not reported |

## Where the claims outrun the evidence

- "a direct relationship" (§5) has no baseline such as the mean training formant (Table 1), and uses only the 38.1% of frames kept as valid speech after hand pruning (§3); whether test frames were pruned is not stated.
- "Set1 was the worst and set2 the best performer in both formants" (§4) holds for correlation, not error: set 3 has the largest F1 error (98.7 Hz), set 4 the smallest F2 error (199.9 Hz) (Table 1).
- The five splits redraw 10 test sentences from the same 100 (§4), so the spread (F1 0.48 to 0.61, F2 0.62 to 0.76; Table 1) is not an independent estimate; the authors read it as a need for more data (§4).
- Real-time use (§4) is argued from an operation count, not measured.

## What the field needs next

1. M06: linear against non-linear mappings with context windows on the same PMA data, held out by session, against a mean-formant baseline.
2. M08: predicted formants rendered through a formant synthesiser and transcribed by listeners, then closed-loop use as in [[4]](#ref-4).
3. M03: a training route for users without voice, such as reference-speaker audio aligned to silently mouthed PMA data.

## Questions for the authors

- Were test frames restricted to the valid 38.1%, and how do correlations change on all speech frames?
- Was the 50 ms lag tested by shifting the audio against the sensor frames?
- What does a mean-formant predictor score on the same splits?

## Appendix: literature search

Setting for M06 and M08 (one definition): decoders that synthesise speech audio or acoustic synthesis parameters from measured articulatory signals (EMA, PMA, ultrasound with or without lip video, surface EMG); inversion, talking heads, recognisers, NAM and other body-conducted acoustic input, target-driven articulatory synthesisers, corpora and reviews excluded; versions merged by title. Prior = first public before 2011-02 (target first public 2011-08); [concurrent] 2011-02 to 2012-02; [later] after 2012-02. Intracortical decoders are outside the setting; [[4]](#ref-4) is named as a cross-signal precedent and not counted. The group's earlier designs are recognisers ([[8]](#ref-8); Gilbert et al. 2010, the target's reference 4), outside the setting. The target's 13 references contain no decoder in the setting.

- **M06 / articulatory-to-acoustic-mapping-family.** Inclusion rule: topic table rule, re-dated for this target. Counts: 7,345 slot-filled; 140 unique studies by keyword match over all years, each with an include or exclude decision, plus 6 candidates from this review's own keyword search (NAM conversion, model-driven or robotic synthesis, a book chapter), all excluded. Prior in the setting: 14 unique studies; 8 checked in their own text, the family of the other 6 taken from the studies that cite them. Mapping family: lookup or unit selection 4, GMM or HMM regression 4, network 4, model-based synthesiser 2, linear as main design 0; linear estimation as a comparison condition 1 ([[2]](#ref-2)); non-linear data-driven 12 of 14. Output, same population (M08): audible speech rendered 7 of 8 with text, unresolved 1 (Steiner and Richmond 2009), parameters only 0, the other 6 unclassified; route: direct frame-wise 12 of 14, recognised phones constraining unit selection 2 of 14. [concurrent]: [[7]](#ref-7). Read: [[2]](#ref-2), [[6]](#ref-6), [[4]](#ref-4), [[7]](#ref-7), [[3]](#ref-3). Known-item recall 1.0 (8 of 8 in-setting studies up to 2011 found by this review's keyword search are in the table).

## References

Numbered by first citation. BibTeX in the same order and keys: [speech-synthesis-parameter-generation-for-the-assistive-silent-speech-interface-mvoca.bib](speech-synthesis-parameter-generation-for-the-assistive-silent-speech-interface-mvoca.bib).

1. <a id="ref-1"></a>Hofe, R., Ell, S. R., Fagan, M. J., Gilbert, J. M., Green, P. D., Moore, R. K., et al. “Speech Synthesis Parameter Generation for the Assistive Silent Speech Interface MVOCA.” *Proc. Interspeech 2011*, 2011, 3009-3012. doi:[10.21437/Interspeech.2011-753](https://doi.org/10.21437/Interspeech.2011-753). Target. [wiki: isca-hofe11-mvoca](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe11-mvoca/article.md) [wiki: isca-hofe11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe11_interspeech/article.md)
2. <a id="ref-2"></a>Engwall, O. “Articulatory synthesis using corpus-based estimation of line spectrum pairs.” *Proc. Interspeech 2005*, 2005, 1909-1912. doi:[10.21437/Interspeech.2005-599](https://doi.org/10.21437/Interspeech.2005-599). [wiki: isca-engwall05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-engwall05_interspeech/article.md)
3. <a id="ref-3"></a>Gonzalez, J. A., Cheah, L. A., Gomez, A. M., Green, P. D., Gilbert, J. M., Ell, S. R., et al. “Direct Speech Reconstruction From Articulatory Sensor Data by Machine Learning.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2362-2374. doi:[10.1109/TASLP.2017.2757263](https://doi.org/10.1109/TASLP.2017.2757263). [later] [wiki: doi-10.1109-taslp-2017-2757263](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2757263/article.md)
4. <a id="ref-4"></a>Guenther, F. H., Brumberg, J. S., Wright, E. J., Nieto-Castanon, A., Tourville, J. A., Panko, M., et al. “A Wireless Brain-Machine Interface for Real-Time Speech Synthesis.” *PLoS ONE*, 2009, 4(12), e8218. doi:[10.1371/journal.pone.0008218](https://doi.org/10.1371/journal.pone.0008218). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-wireless-brain-machine-interface-for-real-time-speech-synthesis) [wiki: doi-10.1371-journal.pone.0008218](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0008218/article.md) [wiki: pmc-2784218-wireless](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wireless/article.md) [wiki: pmc-2784218-wirelesssynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wirelesssynth/article.md)
5. <a id="ref-5"></a>Toda, T., Black, A. W., Tokuda, K. “Statistical mapping between articulatory movements and acoustic spectrum using a Gaussian mixture model.” *Speech Communication*, 2008, 50(3), 215-227. doi:[10.1016/j.specom.2007.09.001](https://doi.org/10.1016/j.specom.2007.09.001).
6. <a id="ref-6"></a>Toth, A. R., Wand, M., Schultz, T. “Synthesizing Speech from Electromyography using Voice Transformation Techniques.” *Proc. Interspeech 2009*, 2009, 652-655. doi:[10.21437/Interspeech.2009-229](https://doi.org/10.21437/Interspeech.2009-229). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/synthesizing-speech-from-electromyography-using-voice-transformation-techniques) [wiki: isca-toth09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth09_interspeech/article.md)
7. <a id="ref-7"></a>Hueber, T., Benaroya, E., Denby, B., Chollet, G. “Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface.” *Proc. Interspeech 2011*, 2011, 593-596. doi:[10.21437/Interspeech.2011-239](https://doi.org/10.21437/Interspeech.2011-239). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/statistical-mapping-between-articulatory-and-acoustic-data-for-an-ultrasound-based-silent-speech-int) [wiki: isca-hueber11-usmapping](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11-usmapping/article.md) [wiki: isca-hueber11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11_interspeech/article.md)
8. <a id="ref-8"></a>Hofe, R., Ell, S. R., Fagan, M. J., Gilbert, J. M., Green, P. D., Moore, R. K., et al. “Evaluation of a Silent Speech Interface Based on Magnetic Sensing.” *Proc. Interspeech 2010*, 2010, 246-249. doi:[10.21437/Interspeech.2010-102](https://doi.org/10.21437/Interspeech.2010-102). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/evaluation-of-a-silent-speech-interface-based-on-magnetic-sensing) [wiki: isca-hofe10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10_interspeech/article.md) [wiki: isca-hofe10-magsense](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10-magsense/article.md) [wiki: isca-hofe10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10/article.md)
