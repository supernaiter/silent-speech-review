# A Silent Speech System based on Permanent Magnet Articulography and Direct Synthesis

Jose A. Gonzalez, Lam A. Cheah, James M. Gilbert, Jie Bai, Stephen R. Ell, Phil D. Green, Roger K. Moore. Computer Speech & Language 39: 67-87, 2016. [doi:10.1016/j.csl.2016.02.002](https://doi.org/10.1016/j.csl.2016.02.002)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt read speech, parallel audio | Overt speech with parallel audio |  | ● Standard (As in the group's earlier PMA corpora.) |
| M02 Teacher signal | Paired-audio regression | Paired-audio regression |  | ● Standard (Parallel audio targets.) |
| M03 Train / calibrate | Speaker-dependent EM fit | Speaker-dependent training |  | ● Standard (Selection data not separated from test folds (§4.4.1).) |
| M04 Use-time act | Overt articulation only | Overt articulation |  | ● Standard (Silent and laryngectomee use not tested (§4).) |
| M05 Sensing | PMA headset, 6 magnets, 9 channels | EMA coils |  | ● Standard (Device fitted to speaker M1 (§5).) |
| M06 Decoding | MFA joint density, MLE or MMSE | Statistical mapping from parallel data | 7 of 11 | ● Standard (Equal to Toda GMM (§4.4); MFA known from voice conversion [@uto2006voice].) |
| M07 Runtime aids | None | None |  | ● Standard (No language model or lexicon.) |
| M08 Output | Whispered speech, F0 discarded | F0 copied from the recording | 5 of 11 | ● Standard (Same-group formant precedent [@hofe2011speech].) |
| M09 Confirmation | None, offline | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Parallel audio; intended syllable | Parallel audio as reference |  | ● Standard (Original audio as reference.) |
| M12 Evaluation | MCD, XAB, MOS; open transcription, one speaker | Listener test (mention count) | 6 of 11 | ● Standard (No laryngectomy participant, as in 0 of 23 priors (Appendix).) |
| M13 Hardware & limits | Offline, glued magnets | Laboratory articulography |  | ● Standard (Runtime and latency not measured (§4).) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the PMA-to-acoustic mapping (M06), a mixture of factor analysers (MFA) for a Gaussian mixture, and the output (M08), whispered direct synthesis instead of recognise-then-synthesise; both are standard. The MFA matched Toda's GMM rather than beating it (§4.4), faced no neural baseline although an EMA DNN had cut distortion by 9.8% against GMM trajectory optimisation (one speaker, 60-ms context) [[2]](#ref-2), and was already a voice-conversion model [[3]](#ref-3). Whispered output suits a sensor without voicing; the group later found it more intelligible than predicted F0, though not significantly [[4]](#ref-4) [later]. The laryngectomy framing outruns the data, overt speech of non-impaired speakers, as the authors concede (§4). Intelligibility rests on one speaker's syllables, 68% correct (§4.5.2), and the advantages the authors call potential over recognise-then-synthesise were not measured (§5).

## Against the field, component by component

### M06 Processing: MFA joint-density mapping

**Usual approach:** Before 2015-09, 7 of 11 prior EMA or PMA synthesisers learn a statistical mapping from parallel recordings, 4 of 11 drive a model-based synthesiser; GMM joint density appears in 3 of 11, plus the target's own baseline, Toda 2008 (Appendix). The best prior calls GMM plus trajectory optimisation "the conventional approach" [[2]](#ref-2); the paper keeps it with factor-analysed covariances.

**State of the art:** Same sensor, 2017 [[4]](#ref-4) [later]: 6 healthy speakers, speaker-dependent, Arctic sentences, 21 listeners; 67.07% words correct for GMM-MLE, 69.48% for DNN-MLEGV, 67.69% for an RNN, 95% intervals of about 5 points; EMA results differ in sensor and metric.

No prior articulography synthesiser uses an MFA (Appendix) and only the group's [concurrent] paper does [[5]](#ref-5), but joint-density MFA conversion was published for voice conversion [[3]](#ref-3), [[6]](#ref-6), uncited although §1 says the model "is proposed in this work". GMM and MFA give "more or less the same results" above 15 latent dimensions (§4.4). Long windows help after PLS reduction for GMM and MFA alike (§4.2, Fig. 5), where [[2]](#ref-2) saw GMM accuracy fall beyond 20 ms; the gain is PLS's, not the MFA's<!--calc-->. The 2017 authors found mapping families not significantly different [[4]](#ref-4). Verdict: standard.

### M08 Output: whispered direct synthesis

**Usual approach:** Of the 11 priors, 5 copy F0 from the recording [[7]](#ref-7), [[8]](#ref-8), 2 use constant pitch or rules [[9]](#ref-9), none of the 8 classified predicts F0, one outputs no waveform, 3 are unclassified (Appendix). The paper outputs whispered speech (§4.2).

**State of the art:** Same sensor, 2017: 74.81% words correct with whispered excitation against 67.69% with predicted F0 and voicing, not significant (Table II) [[4]](#ref-4) [later]. EMA F0 prediction appeared in [concurrent] work [[10]](#ref-10).

Same-group precedents, credited in §1: formants F1 and F2 linearly predicted from 12 PMA channels, correlations 0.56 and 0.71, no waveform [[11]](#ref-11), and a 2015 shared-GPDM mapping (Appendix); earlier PMA systems recognised words first [[12]](#ref-12). The field's copied-F0 design appears as an oracle condition that raised MOS significantly (§4.4.2, Fig. 7). Verdict: standard.

### M12 Evaluation: listener tests and intended users

**Usual approach:** 6 of 11 priors mention a listener test, 2 of 11 report mel-cepstral distortion; 0 of 23 prior decoders naming laryngectomy tested a laryngectomy user, 1 unresolved (Appendix). The paper adds MCD, XAB, MOS and open transcription.

**State of the art:** PMA, 2017: 74.81% words correct over 6 speakers, 92.00% for the best [[4]](#ref-4) [later]; one laryngectomy patient, sEMG, 2026: 20.2% WER from 5 listeners on 19 closed-domain phrases [[13]](#ref-13) [later]. Neither is like-for-like with 68% of syllables.

The CV test (25 listeners, open responses; §4.5.2) is narrow: one speaker, M1, for whom the device was fitted (§4.1, §5); TIDigits intelligibility was judged informally (§4.4.2); folds are random utterance sets from sessions on different days (§4.1, §4.3), so sessions are mixed<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt read speech, parallel audio | Overt speech with parallel audio | – | standard |
| M02 Training-only supervision | Paired-audio regression | Paired-audio regression | – | standard |
| M03 Training and adaptation | Speaker-dependent EM fit | Speaker-dependent training | – | standard |
| M04 Use-time action | Overt articulation only | Overt articulation | – | standard |
| M05 Sensors | PMA headset, 6 magnets, 9 channels | EMA coils | – | standard |
| M06 Processing and decoding | MFA joint density, MLE or MMSE | Statistical mapping from parallel data (7) | 69.48% words correct, DNN-MLEGV, 6 PMA speakers [[4]](#ref-4) | standard |
| M07 Lexicon and LM | None | None | – | standard |
| M08 Output | Whispered speech, F0 discarded | F0 copied from the recording (5) | 74.81% whispered vs 67.69% predicted F0, not significant, 6 PMA speakers [[4]](#ref-4) | standard |
| M09 Confirmation | None, offline | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Parallel audio; intended syllable | Parallel audio as reference | – | standard |
| M12 Evaluation | MCD, XAB, MOS; open transcription, one speaker | Listener test (mention count) (6) | 74.81% words correct, 6 PMA speakers, sentences [[4]](#ref-4) | standard |
| M13 Device and cost | Offline, glued magnets | Laboratory articulography | – | standard |

## Where the claims outrun the evidence

- "completely intelligible" digits (§4.4.2) rest on informal listening over 11 words; the authors credit vocabulary knowledge for the CV gap (§5).
- No PMA recogniser [[12]](#ref-12) runs on these data to test the advantages of §5.
- MFA efficiency (§4.4.1) and real-time use (§1) have no runtime or latency; the authors concede delay from longer windows (§4.4.1) and MLE's real-time difficulty (§3.2.2).
- Mixture count and window come from the folds that report MCD (the 2017 follow-up holds out 10% for validation [[4]](#ref-4)); the GMM reuses the 64 MFA mixtures, "a fairer comparison" for the authors (§4.4.1), which can favour MFA<!--calc-->.

## What the field needs next

1. M06: PLS window length against DNN context on the same PMA folds, with folds held out by session.
2. M12: open transcription of digits and sentences for all three speakers.
3. M04: the same models driven by silently mouthed PMA input, then by a laryngectomy user miming to their own recordings (§1).
4. M08: predicted voicing scored by transcription on silently mouthed PMA input.

## Questions for the authors

- How were the 64 and 128 mixtures and the 240-ms window chosen without the test folds?
- How many sessions per speaker, and did folds share sessions?
- What would CV accuracy be if listeners had the 48-syllable list?
- Why were the EMA DNN synthesisers of 2014 and 2015 not used as baselines?

## Appendix: literature search

Setting for M06, M08 and the first M12 topic: decoders that synthesise speech audio or synthesis parameters from measured point-tracking articulography (EMA or PMA); reviews, inversion, talking heads, recognisers and model-only articulatory synthesisers excluded; versions merged by title. Prior = first public before 2015-09 (target first public 2016-03); [concurrent] 2015-09 to 2016-09. Dated population: the published table's full-text pattern (articulography AND synthesis) over wiki papers to 2017, 168 title-merged keys, filtered to 11 prior unique studies; [concurrent]: Tobing 2015, Aryal 2015 (Interspeech), Bocquelet 2015, [[5]](#ref-5), [[10]](#ref-10). The second M12 topic keeps the published cross-signal setting, because the user group, not the sensor, defines it. The point-tracking boundary keeps input of the same kind as PMA; cross-signal mappings named in §1 (HMM, unit selection) are not counted. Same-group prior designs: [[11]](#ref-11) and Gonzalez et al. 2015 (UK Speech, shared-GPDM PMA-to-acoustic mapping, through the target's citation) in the setting; PMA recognisers [[12]](#ref-12), Hofe 2010, Gonzalez 2014 and Fagan 2008 outside it.

- **M06 / articulography-to-speech-synthesis.** Inclusion rule: published table rule (speech synthesised from measured EMA, PMA or magnetic tracking; inversion, talking heads and model-only synthesisers excluded). Ledger counts: 69 unique studies pattern match, all years; usual design all years: parametric vocoder features, 40 of 69 (pattern match). At target time: statistical mapping 7 of 11, model-based synthesiser 4 of 11, unclassified 0; GMM joint density 3 of 11 and neural networks 3 of 11 (pattern match, classified in context); MFA 0 of 11, and in the whole wiki only the target and [[5]](#ref-5); voice-conversion MFA: [[3]](#ref-3), [[6]](#ref-6). Read in full: [[2]](#ref-2), [[11]](#ref-11), [[4]](#ref-4). Known-item recall 1.0 (published table).
- **M08 / articulatory-f0-prediction.** Inclusion rule: published table rule (speech generated from a non-acoustic signal with F0 or voicing predicted or evaluated). Ledger counts: 138 unique studies pattern match; usual design all years: voiced/unvoiced decision plus F0 regression, 31 of 138 (pattern match). At target time in the setting: F0 copied from the recording 5 of 11, constant or rule-based source 2 of 11, predicted from articulation 0 of 8 classified, no waveform 1 of 11, unclassified 3 of 11. Read in full: [[11]](#ref-11), [[4]](#ref-4). Known-item recall 1.0 (published table).
- **M12 / listener-intelligibility-test.** Inclusion rule: published table rule (human listeners transcribe or identify speech synthesised from non-acoustic signals). Ledger counts: 37 unique studies pattern match, 79 in the topic population; usual design all years: crowd workers, 15 of 79 (pattern match). At target time in the setting: listener test mentioned 6 of 11 (mention count), mel-cepstral distortion 2 of 11, no listener-test mention 5 of 11. Read in full: [[4]](#ref-4). Known-item recall 1.0 (published table).
- **M12 / laryngectomy-participant-silent-speech-evaluation.** Inclusion rule: published table rule (non-acoustic decoders whose text names laryngectomy as the intended use, classified by whether people with a laryngectomy are tested). Ledger counts: 49 unique studies pattern match; usual design all years: no laryngectomy participant, 35 of 36 (confirmed). At target time: 23 prior studies, laryngectomy participant tested 0, none 22, unresolved 1 (Fagan 2008, participant status not stated). Known-item recall 1.0 (published table).
- Named in the target's reference list and described through its citation: Toda, Black and Tokuda 2008, GMM mapping from EMA to spectrum, the baseline (§4.4); Toutios, Ouni and Laprie 2011, EMA to articulatory-model control parameters (§1).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Gonzalez, J. A., Cheah, L. A., Gilbert, J. M., Bai, J., Ell, S. R., Green, P. D., et al. “A Silent Speech System based on Permanent Magnet Articulography and Direct Synthesis.” *Computer Speech & Language*, 2016, 39, 67-87. doi:[10.1016/j.csl.2016.02.002](https://doi.org/10.1016/j.csl.2016.02.002). Target. Crossref record created 14 March 2016. [wiki: doi-10.1016-j.csl.2016.02.002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.csl.2016.02.002/article.md)
2. <a id="ref-2"></a>Aryal, S., Gutierrez-Osuna, R. “Data driven articulatory synthesis with deep neural networks.” *Computer Speech and Language*, 2016, 36, 260-273. doi:[10.1016/j.csl.2015.02.003](https://doi.org/10.1016/j.csl.2015.02.003). Available online 5 March 2015. [wiki: doi-10.1016-j.csl.2015.02.003](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.csl.2015.02.003/article.md)
3. <a id="ref-3"></a>Uto, Y., Nankaku, Y., Toda, T., Lee, A., Tokuda, K. “Voice conversion based on mixtures of factor analyzers.” *Proc. Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-585](https://doi.org/10.21437/Interspeech.2006-585).
4. <a id="ref-4"></a>Gonzalez, J. A., Cheah, L. A., Gomez, A. M., Green, P. D., Gilbert, J. M., Ell, S. R., et al. “Direct Speech Reconstruction From Articulatory Sensor Data by Machine Learning.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2362-2374. doi:[10.1109/TASLP.2017.2757263](https://doi.org/10.1109/TASLP.2017.2757263). [later] [wiki: doi-10.1109-taslp-2017-2757263](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2757263/article.md)
5. <a id="ref-5"></a>Gonzalez, J. A., Cheah, L. A., Gilbert, J. M., Bai, J., Ell, S. R., Green, P. D., et al. “Direct Speech Generation for a Silent Speech Interface based on Permanent Magnet Articulography.” *Proc. 9th International Joint Conference on Biomedical Engineering Systems and Technologies (BIOSIGNALS)*, 2016, 96-105. doi:[10.5220/0005754100960105](https://doi.org/10.5220/0005754100960105). [concurrent] [wiki: doi-10.5220-0005754100960105](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0005754100960105/article.md)
6. <a id="ref-6"></a>Wu, Z., Kinnunen, T., Chng, E. S., Li, H. “Mixture of Factor Analyzers Using Priors From Non-Parallel Speech for Voice Conversion.” *IEEE Signal Processing Letters*, 2012, 19(12), 914-917. doi:[10.1109/LSP.2012.2225615](https://doi.org/10.1109/LSP.2012.2225615).
7. <a id="ref-7"></a>Steiner, I., Richmond, K. “Towards unsupervised articulatory resynthesis of German utterances using EMA data.” *Proc. Interspeech 2009*, 2009. doi:[10.21437/Interspeech.2009-590](https://doi.org/10.21437/Interspeech.2009-590). [wiki: isca-steiner09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-steiner09_interspeech/article.md)
8. <a id="ref-8"></a>Toutios, A., Narayanan, S. S. “Articulatory Synthesis of French Connected Speech from EMA Data.” *Proc. Interspeech 2013*, 2013. doi:[10.21437/Interspeech.2013-628](https://doi.org/10.21437/Interspeech.2013-628). [wiki: isca-toutios13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toutios13_interspeech/article.md)
9. <a id="ref-9"></a>Bocquelet, F., Hueber, T., Girin, L., Badin, P., Yvert, B. “Robust Articulatory Speech Synthesis using Deep Neural Networks for BCI Applications.” *Proc. Interspeech 2014*, 2014, 2288-2292. doi:[10.21437/Interspeech.2014-449](https://doi.org/10.21437/Interspeech.2014-449). [wiki: isca-bocquelet14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bocquelet14_interspeech/article.md) [wiki: doi-10.21437-interspeech.2014-449](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2014-449/article.md)
10. <a id="ref-10"></a>Liu, Z., Ling, Z., Dai, L. “Articulatory-to-Acoustic Conversion with Cascaded Prediction of Spectral and Excitation Features Using Neural Networks.” *Proc. Interspeech 2016*, 2016, 1502-1506. doi:[10.21437/Interspeech.2016-715](https://doi.org/10.21437/Interspeech.2016-715). [concurrent] [wiki: isca-liu16g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu16g_interspeech/article.md)
11. <a id="ref-11"></a>Hofe, R., Ell, S. R., Fagan, M. J., Gilbert, J. M., Green, P. D., Moore, R. K., et al. “Speech Synthesis Parameter Generation for the Assistive Silent Speech Interface MVOCA.” *Proc. Interspeech 2011*, 2011, 3009-3012. doi:[10.21437/Interspeech.2011-753](https://doi.org/10.21437/Interspeech.2011-753). [wiki: isca-hofe11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe11_interspeech/article.md) [wiki: isca-hofe11-mvoca](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe11-mvoca/article.md)
12. <a id="ref-12"></a>Hofe, R., Bai, J., Cheah, L. A., Ell, S. R., Gilbert, J. M., Moore, R. K., et al. “Performance of the MVOCA Silent Speech Interface Across Multiple Speakers.” *Proc. Interspeech 2013*, 2013, 1140-1143. doi:[10.21437/Interspeech.2013-311](https://doi.org/10.21437/Interspeech.2013-311). [wiki: isca-hofe13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe13_interspeech/article.md) [wiki: isca-hofe13-mvocaspeakers](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe13-mvocaspeakers/article.md)
13. <a id="ref-13"></a>Kaushal, N. K., Comstock, D. C., Belafsky, P. C., Ramirez-Aristizabal, A., Miller, L. M. “Noninvasive Speech Restoration After Total Laryngectomy Using Surface Electromyography: Pilot Study.” *Laryngoscope Investigative Otolaryngology*, 2026, 11(5), e70559. doi:[10.1002/lio2.70559](https://doi.org/10.1002/lio2.70559). [later] [wiki: doi-10.1002-lio2.70559](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-lio2.70559/article.md) [wiki: pmc-13537912-larysemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13537912-larysemg/article.md) [wiki: pmc-13537912-semg-larynx](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13537912-semg-larynx/article.md) [wiki: pmc-13537912-semglar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13537912-semglar/article.md)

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
- [`components/M06/articulography-to-speech-synthesis.csv`](../../components/M06/articulography-to-speech-synthesis.csv): M06 topic "articulography-to-speech-synthesis", every candidate paper with its decision (7345 slot-filled, 69 pattern match, usual design in 40, 3 read in full)
- [`components/M08/articulatory-f0-prediction.csv`](../../components/M08/articulatory-f0-prediction.csv): M08 topic "articulatory-f0-prediction", every candidate paper with its decision (3268 slot-filled, 138 pattern match, usual design in 31, 5 read in full)
- [`components/M12/laryngectomy-participant-silent-speech-evaluation.csv`](../../components/M12/laryngectomy-participant-silent-speech-evaluation.csv): M12 topic "laryngectomy-participant-silent-speech-evaluation", every candidate paper with its decision (6960 slot-filled, 49 pattern match, usual design in 35, 38 read in full)
- [`components/M12/listener-intelligibility-test.csv`](../../components/M12/listener-intelligibility-test.csv): M12 topic "listener-intelligibility-test", every candidate paper with its decision (6960 slot-filled, 37 pattern match, usual design in 15, 5 read in full)


## More reviews in Lip & face video

- [A three-dimensional approach to Visual Speech Recognition using Discrete Cosine Transforms](../a-three-dimensional-approach-to-visual-speech-recognition-using-discrete-cosine-transforms/) (2016). Level with the best earlier VidTimit viseme result (39.4% vs about 37-38%); its claim that 3D features beat 2D rests on other papers' numbers from different test speakers.
- [An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging](../an-articulatory-based-singing-voice-synthesis-using-tongue-and-lips-imaging/) (2016). First singing synthesis driven by tongue and lip images (4.3 dB spectral distortion vs 5.2 dB for its PCA arm), but pitch comes from a throat sensor and the listening test reports no scores.
- [An Optimal Set of Flesh Points on Tongue and Lips for Speech-Movement Classification](../an-optimal-set-of-flesh-points-on-tongue-and-lips-for-speech-movement-classification/) (2016). Best 25-word EMA classification of its time (96.88% vs 93.71% earlier) with four tongue and lip sensors, but subset tests existed since 2010 and its table does not show the set is minimal.
- [Deep Complementary Bottleneck Features for Visual Speech Recognition](../deep-complementary-bottleneck-features-for-visual-speech-recognition/) (2016). Pixel bottleneck features predate it (Takashima 2015); DCT injection is new, but its 2-3 point gain has no spread reported and a size tuned on test; 58.1% matches 2009 AVLetters work.
- [Direct Speech Generation for a Silent Speech Interface based on Permanent Magnet Articulography](../direct-speech-generation-for-a-silent-speech-interface-based-on-permanent-magnet-articulography/) (2016). Magnet-sensor speech synthesis with no matched earlier score; the group's 2017 follow-up reached 92% intelligibility for one speaker. Its session-shift compensation is new but shown once.
- [Dynamic Stream Weighting for Turbo-Decoding-Based Audiovisual ASR](../dynamic-stream-weighting-for-turbo-decoding-based-audiovisual-asr/) (2016). An oracle bound, not a recogniser: 96.06% average GRID accuracy with transcript-chosen weights, 1.83 points over an oracle-weighted coupled-HMM decoder; no blind estimator shown to approach it.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
