# A Silent Speech System based on Permanent Magnet Articulography and Direct Synthesis

Jose A. Gonzalez, Lam A. Cheah, James M. Gilbert, Jie Bai, Stephen R. Ell, Phil D. Green, Roger K. Moore. Computer Speech & Language 39: 67-87, 2016. [doi:10.1016/j.csl.2016.02.002](https://doi.org/10.1016/j.csl.2016.02.002)

## Verdict

The paper [[1]](#ref-1) changes the PMA-to-acoustic mapping (M06), a mixture of factor analysers (MFA) in place of a Gaussian mixture, and the output (M08), whispered speech synthesised directly instead of the group's recognise-then-synthesise route; both are standard. The MFA matched Toda's GMM rather than beating it (§4.4) and faced no neural baseline, although an EMA DNN had already cut distortion by 9.8% against GMM trajectory optimisation [[2]](#ref-2). Whispered output suits a sensor without voicing, and the group later found it more intelligible than predicted F0 [[3]](#ref-3) [later]. The laryngectomy framing outruns the data, overt speech of non-impaired speakers, as the authors concede (§4). Intelligibility rests on one speaker's syllables, 68% correct (§4.5.2), and the advantages claimed over recognise-then-synthesise were never measured (§5).

## Against the field, component by component

### M06 Processing: MFA joint-density mapping

**Usual approach:** Before 2015-09, 7 of 11 prior EMA or PMA synthesisers learn a statistical mapping from parallel recordings and 4 of 11 drive a model-based synthesiser; GMM joint density appears in 3 of 11, neural networks in 3 of 11 (Appendix). The best prior calls GMM modelling plus trajectory optimisation "the conventional approach" [[2]](#ref-2); the paper keeps it with factor-analysed covariances.

**State of the art:** Same sensor, 2017 [[3]](#ref-3) [later]: 6 healthy speakers, speaker-dependent, Arctic sentences, 21 listeners; 67.07% words correct for GMM-MLE, 68.96% for DNN-MLE, 67.69% for an RNN with predicted excitation, each with 95% intervals of about 5 points.

None of the 11 priors uses an MFA (Appendix); only the group's [concurrent] conference paper does [[4]](#ref-4). GMM and MFA give "more or less the same results" above 15 latent dimensions and no significant XAB difference, so the authors call MFA "an efficient approximation" (§4.4); no runtime backs the efficiency. MMSE equalling MLE with 200-260 ms windows (§4.4.1) repeats the uncited DNN result that context replaces trajectory smoothing [[2]](#ref-2); [[5]](#ref-5) is also uncited (References). Later, mapping family moved intelligibility by less than the interval (inference). Verdict: standard.

### M08 Output: whispered direct synthesis

**Usual approach:** Of the 11 priors, 4 copy F0 from the recording [[6]](#ref-6), [[7]](#ref-7), 2 use constant pitch or rules [[5]](#ref-5), none predicts F0 from articulation, one outputs no waveform, 4 are unclassified (Appendix). The paper discards F0 and outputs whispered speech (§4.2).

**State of the art:** Same sensor, 2017: 74.81% words correct with whispered excitation against 67.69% with F0 and voicing predicted from PMA [[3]](#ref-3) [later]. EMA F0 prediction appeared in [concurrent] work [[8]](#ref-8).

The route has a same-group precedent, credited in §1: linear prediction of F1 and F2 from 12 PMA channels, correlations 0.56 and 0.71, no waveform, no listener [[9]](#ref-9); earlier PMA systems recognised words first [[10]](#ref-10). This is a scope step over that study (Appendix). Listeners rated the output not significantly below whispered natural speech (§4.4.2). Verdict: standard.

### M12 Evaluation: listener tests and intended users

**Usual approach:** 6 of 11 priors mention a listener test, 2 of 11 report mel-cepstral distortion; 0 of 23 prior decoders naming laryngectomy tested a laryngectomy user, 1 unresolved (Appendix). The paper adds MCD, XAB, MOS and open transcription.

**State of the art:** PMA, 2017: 74.81% words correct over 6 speakers, 92.00% for the best [[3]](#ref-3) [later]; a laryngectomy patient, sEMG, 2026: 20.2% listener WER, 14.9% for the reference speaker [[11]](#ref-11) [later]. Neither is like-for-like with 68% of syllables.

The CV test is strict, 25 listeners typing open responses (§4.5.2), but narrow: one speaker, M1, for whom the device was fitted (§4.1, §5); TIDigits intelligibility was judged informally (§4.4.2); folds split utterances within speaker, sessions not separated (§4.1, §4.3). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt read speech, parallel audio | Overt speech with parallel audio | – | standard |
| M02 Training-only supervision | Paired-audio regression | Paired-audio regression | – | standard |
| M03 Training and adaptation | Speaker-dependent EM fit | Speaker-dependent training | – | standard |
| M04 Use-time action | Overt articulation only | Overt articulation | – | standard |
| M05 Sensors | PMA headset, 6 magnets, 9 channels | EMA coils | – | standard |
| M06 Processing and decoding | MFA joint density, MLE or MMSE | Statistical mapping from parallel data (pattern match 7) | 68.96% words correct, DNN, 6 PMA speakers [[3]](#ref-3) | standard |
| M07 Lexicon and LM | None | None | – | standard |
| M08 Output | Whispered speech, F0 discarded | F0 copied from the recording (pattern match 4) | 74.81% whispered vs 67.69% predicted F0, 6 PMA speakers [[3]](#ref-3) | standard |
| M09 Confirmation | None, offline | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Parallel audio; intended syllable | Parallel audio as reference | – | standard |
| M12 Evaluation | MCD, XAB, MOS; open transcription, one speaker | Listener test (mention count) (pattern match 6) | 74.81% words correct, 6 PMA speakers, sentences [[3]](#ref-3) | standard |
| M13 Device and cost | Offline, glued magnets | Laboratory articulography | – | standard |

## Where the claims outrun the evidence

- "completely intelligible" digits (§4.4.2) rest on informal listening over 11 words; the authors credit vocabulary knowledge for the CV gap (§5).
- Advantages over recognise-then-synthesise (§5) are argued; no PMA recogniser [[10]](#ref-10) runs on these data.
- MFA efficiency (§4.4.1) and real-time use (§1) have no runtime or latency; the authors concede longer windows delay the speech (§4.4.1).
- Mixture count and window come from the folds that report MCD (the 2017 follow-up holds out 10% for validation [[3]](#ref-3)), and the GMM reuses the 64 mixtures tuned for MFA (§4.4.1), favouring MFA.
- For [p], 10 of 15 substitutions are given as 67.7% (§4.5.2); 10/15 is 66.7% (inference).

## What the field needs next

1. M06: MFA, GMM and a context DNN on the same PMA folds, with runtime.
2. M12: open transcription of digits and sentences for all three speakers, with session-held-out splits.
3. M04: the same models driven by silently mouthed PMA input, then by a laryngectomy user miming to their own recordings (§1).
4. M08: predicted voicing against whispered output, scored by transcription, not only by MOS.

## Questions for the authors

- How were the 64 and 128 mixtures and the 240-ms window chosen without the test folds?
- How many sessions per speaker, and did folds share sessions?
- What is the conversion time per second of speech for MFA against GMM?
- What is chance for free transcription of the 48 syllables?
- Why were the EMA DNN synthesisers of 2014 and 2015 not used as baselines?

## Appendix: literature search

Setting for M06, M08 and the first M12 topic: decoders that synthesise speech audio or synthesis parameters from measured point-tracking articulography (EMA or PMA); reviews, inversion, talking heads, recognisers and model-only articulatory synthesisers excluded; versions merged by title. Prior = first public before 2015-09 (target first public 2016-03); [concurrent] 2015-09 to 2016-09. Dated population: the published table's full-text pattern (articulography AND synthesis) over wiki papers to 2017, 168 title-merged keys, filtered to 11 prior unique studies; [concurrent]: Tobing 2015, Aryal 2015 (Interspeech), Bocquelet 2015, [[4]](#ref-4), [[8]](#ref-8). The second M12 topic keeps the published cross-signal setting, because the user group, not the sensor, defines it. Same-group prior designs: [[9]](#ref-9) in the setting; PMA recognisers [[10]](#ref-10), Hofe 2010, Gonzalez 2014 and Fagan 2008 outside it.

- **M06 / articulography-to-speech-synthesis.** Inclusion rule: published table rule (speech synthesised from measured EMA, PMA or magnetic tracking; inversion, talking heads and model-only synthesisers excluded). Ledger counts: 69 unique studies pattern match, all years; usual design all years: parametric vocoder features, 40 of 69 (pattern match). At target time: statistical mapping 7 of 11, model-based synthesiser 4 of 11, unclassified 0; GMM joint density 3 of 11 and neural networks 3 of 11 (pattern match checked by snippet); MFA 0 of 11, and in the whole wiki only the target and [[4]](#ref-4). Read in full: [[2]](#ref-2), [[9]](#ref-9), [[3]](#ref-3). Known-item recall 1.0 (published table).
- **M08 / articulatory-f0-prediction.** Inclusion rule: published table rule (speech generated from a non-acoustic signal with F0 or voicing predicted or evaluated). Ledger counts: 138 unique studies pattern match; usual design all years: voiced/unvoiced decision plus F0 regression, 31 of 138 (pattern match). At target time in the setting: F0 copied from the recording 4 of 11, constant or rule-based source 2 of 11, predicted from articulation 0 of 11, no waveform 1 of 11, unclassified 4 of 11. Read in full: [[9]](#ref-9), [[3]](#ref-3). Known-item recall 1.0 (published table).
- **M12 / listener-intelligibility-test.** Inclusion rule: published table rule (human listeners transcribe or identify speech synthesised from non-acoustic signals). Ledger counts: 37 unique studies pattern match, 79 in the topic population; usual design all years: crowd workers, 15 of 79 (pattern match). At target time in the setting: listener test mentioned 6 of 11 (mention count), mel-cepstral distortion 2 of 11, no listener-test mention 5 of 11. Read in full: [[3]](#ref-3). Known-item recall 1.0 (published table).
- **M12 / laryngectomy-participant-silent-speech-evaluation.** Inclusion rule: published table rule (non-acoustic decoders whose text names laryngectomy as the intended use, classified by whether people with a laryngectomy are tested). Ledger counts: 49 unique studies pattern match; usual design all years: no laryngectomy participant, 35 of 36 (confirmed). At target time: 23 prior studies, laryngectomy participant tested 0, none 22, unresolved 1 (Fagan 2008, participant status not stated). Known-item recall 1.0 (published table).
- Named by the target as its baseline: Toda, Black and Tokuda 2008, GMM mapping from EMA to spectrum (§4.4), described through the target's citation.

## References

Numbered by first citation. BibTeX in the same order and keys: [a-silent-speech-system-based-on-permanent-magnet-articulography-and-direct-synthesis.bib](a-silent-speech-system-based-on-permanent-magnet-articulography-and-direct-synthesis.bib).

1. <a id="ref-1"></a>Gonzalez, J. A., Cheah, L. A., Gilbert, J. M., Bai, J., Ell, S. R., Green, P. D., et al. “A Silent Speech System based on Permanent Magnet Articulography and Direct Synthesis.” *Computer Speech & Language*, 2016, 39, 67-87. doi:[10.1016/j.csl.2016.02.002](https://doi.org/10.1016/j.csl.2016.02.002). Target. Accepted version read; Crossref record created 14 March 2016. [wiki: doi-10.1016-j.csl.2016.02.002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.csl.2016.02.002/article.md)
2. <a id="ref-2"></a>Aryal, S., Gutierrez-Osuna, R. “Data driven articulatory synthesis with deep neural networks.” *Computer Speech and Language*, 2016, 36, 260-273. doi:[10.1016/j.csl.2015.02.003](https://doi.org/10.1016/j.csl.2015.02.003). Available online 5 March 2015. [wiki: doi-10.1016-j.csl.2015.02.003](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.csl.2015.02.003/article.md)
3. <a id="ref-3"></a>Gonzalez, J. A., Cheah, L. A., Gomez, A. M., Green, P. D., Gilbert, J. M., Ell, S. R., et al. “Direct Speech Reconstruction From Articulatory Sensor Data by Machine Learning.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2362-2374. doi:[10.1109/TASLP.2017.2757263](https://doi.org/10.1109/TASLP.2017.2757263). [later] [wiki: doi-10.1109-taslp-2017-2757263](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2757263/article.md)
4. <a id="ref-4"></a>Gonzalez, J. A., Cheah, L. A., Gilbert, J. M., Bai, J., Ell, S. R., Green, P. D., et al. “Direct Speech Generation for a Silent Speech Interface based on Permanent Magnet Articulography.” *Proc. 9th International Joint Conference on Biomedical Engineering Systems and Technologies (BIOSIGNALS)*, 2016, 96-105. doi:[10.5220/0005754100960105](https://doi.org/10.5220/0005754100960105). [concurrent] [wiki: doi-10.5220-0005754100960105](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0005754100960105/article.md)
5. <a id="ref-5"></a>Bocquelet, F., Hueber, T., Girin, L., Badin, P., Yvert, B. “Robust Articulatory Speech Synthesis using Deep Neural Networks for BCI Applications.” *Proc. Interspeech 2014*, 2014, 2288-2292. doi:[10.21437/Interspeech.2014-449](https://doi.org/10.21437/Interspeech.2014-449). [wiki: isca-bocquelet14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bocquelet14_interspeech/article.md) [wiki: doi-10.21437-interspeech.2014-449](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2014-449/article.md)
6. <a id="ref-6"></a>Steiner, I., Richmond, K. “Towards unsupervised articulatory resynthesis of German utterances using EMA data.” *Proc. Interspeech 2009*, 2009. doi:[10.21437/Interspeech.2009-590](https://doi.org/10.21437/Interspeech.2009-590). [wiki: isca-steiner09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-steiner09_interspeech/article.md)
7. <a id="ref-7"></a>Toutios, A., Narayanan, S. S. “Articulatory Synthesis of French Connected Speech from EMA Data.” *Proc. Interspeech 2013*, 2013. doi:[10.21437/Interspeech.2013-628](https://doi.org/10.21437/Interspeech.2013-628). [wiki: isca-toutios13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toutios13_interspeech/article.md)
8. <a id="ref-8"></a>Liu, Z., Ling, Z., Dai, L. “Articulatory-to-Acoustic Conversion with Cascaded Prediction of Spectral and Excitation Features Using Neural Networks.” *Proc. Interspeech 2016*, 2016, 1502-1506. doi:[10.21437/Interspeech.2016-715](https://doi.org/10.21437/Interspeech.2016-715). [concurrent] [wiki: isca-liu16g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu16g_interspeech/article.md)
9. <a id="ref-9"></a>Hofe, R., Ell, S. R., Fagan, M. J., Gilbert, J. M., Green, P. D., Moore, R. K., et al. “Speech Synthesis Parameter Generation for the Assistive Silent Speech Interface MVOCA.” *Proc. Interspeech 2011*, 2011, 3009-3012. doi:[10.21437/Interspeech.2011-753](https://doi.org/10.21437/Interspeech.2011-753). [wiki: isca-hofe11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe11_interspeech/article.md) [wiki: isca-hofe11-mvoca](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe11-mvoca/article.md)
10. <a id="ref-10"></a>Hofe, R., Bai, J., Cheah, L. A., Ell, S. R., Gilbert, J. M., Moore, R. K., et al. “Performance of the MVOCA Silent Speech Interface Across Multiple Speakers.” *Proc. Interspeech 2013*, 2013, 1140-1143. doi:[10.21437/Interspeech.2013-311](https://doi.org/10.21437/Interspeech.2013-311). [wiki: isca-hofe13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe13_interspeech/article.md) [wiki: isca-hofe13-mvocaspeakers](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe13-mvocaspeakers/article.md)
11. <a id="ref-11"></a>Kaushal, N. K., Comstock, D. C., Belafsky, P. C., Ramirez-Aristizabal, A., Miller, L. M. “Noninvasive Speech Restoration After Total Laryngectomy Using Surface Electromyography: Pilot Study.” *Laryngoscope Investigative Otolaryngology*, 2026, 11(5), e70559. doi:[10.1002/lio2.70559](https://doi.org/10.1002/lio2.70559). [later] [wiki: doi-10.1002-lio2.70559](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-lio2.70559/article.md) [wiki: pmc-13537912-larysemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13537912-larysemg/article.md) [wiki: pmc-13537912-semg-larynx](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13537912-semg-larynx/article.md) [wiki: pmc-13537912-semglar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13537912-semglar/article.md)
