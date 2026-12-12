# Permanent Magnetic Articulograph (PMA) vs Electromagnetic Articulograph (EMA) in Articulation-to-Speech Synthesis for Silent Speech Interface

Beiming Cao, Nordine Sebkhi, Ted Mau, Omer T. Inan, Jun Wang. Proc. Eighth Workshop on Speech and Language Processing for Assistive Technologies (SLPAT), 17-23, 2019. [doi:10.18653/v1/W19-1703](https://doi.org/10.18653/v1/W19-1703)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt voiced read phrases, parallel audio | Overt speech with parallel audio |  | ● Standard (132 AAC phrases (§2.1).) |
| M02 Teacher signal | Paired-audio regression | Paired-audio regression |  | ● Standard (Mel-cepstra from the parallel recording.) |
| M03 Train / calibrate | Speaker-dependent, one model per speaker | Speaker-dependent training |  | ● Standard (110/10/12 phrases per speaker (§3.2).) |
| M04 Use-time act | Overt voiced articulation; unvoiced repetitions unused | Overt articulation |  | ● Standard (Silent use untested (§2.1).) |
| M05 Sensing | PMA (one tongue-tip magnet, 24 magnetometers) vs Wave EMA tongue-tip coil; raw field vs position | One device, no sensing comparison | 25 of 26 | ▲ Ahead (First synthesis comparison of two trackers and of raw field vs position; device ranking confounded (M12).) |
| M06 Decoding | Frame-wise DNN, 6 x 512 ReLU, deltas | Statistical mapping to vocoder features |  | ● Standard (Same group found LSTM better than DNN [@cao2018articulation].) |
| M07 Runtime aids | None | None |  | ● Standard (Direct synthesis.) |
| M08 Output | 60-dim mel-cepstra only; no F0, aperiodicity or voicing | Envelope plus predicted excitation |  | ▼ Behind (Five earlier synthesisers predict excitation, incl. the group's 2018 study; excitation of the §3.2 samples unstated.) |
| M09 Confirmation | None, offline | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Parallel recorded audio | Parallel audio as reference |  | ● Standard (Audio resampled to 48 kHz (§2.3).) |
| M12 Evaluation | MCD only, two speaker groups, different labs | Listener test of the output |  | ▼ Behind (Between-group device contrast; no listener test (§3.2, §4.2).) |
| M13 Hardware & limits | Headset PMA anchored to a support; laboratory EMA | Laboratory articulography |  | ● Standard (Portability not exercised (§2.1).) |

</details>

## Verdict

No earlier study had run two articulography trackers through one synthesiser, so the paper's [[1]](#ref-1) mel-cepstral distortion (MCD) of 7.74 dB for its best PMA input against 6.87 dB for EMA, tongue tip only (Fig. 5), had no prior counterpart; on other corpora, multi-magnet PMA had reached 5.56 dB [[2]](#ref-2) and six EMA coils 4.895 dB [[3]](#ref-3), and no later synthesiser has repeated the contrast. The changed component is the sensing comparison (M05), ahead by design: none of 26 earlier articulography synthesisers compares two devices, or raw magnetic field readings with localised positions (Appendix). Its conclusion that EMA "significantly outperformed" PMA (§4.2) does not hold: speakers, laboratories, audio sampling rates (96 kHz versus 22,050 Hz) and learning rates all differ (§2.3, §3.1), and the authors concede only the speaker and laboratory difference (§4.2). With the speaker held fixed, the group's later magnetic tracker came within about 2 points of the Wave in recognition [[4]](#ref-4) [later]<!--calc-->. Output (M08) and evaluation (M12) are behind: mel-cepstra only (§3.1), no listener test (§3.2), where earlier synthesisers predicted excitation and were scored by listeners [[3]](#ref-3), [[5]](#ref-5). The usable finding is that raw and positional PMA input do not differ, for one tracer.

## Against the field, component by component

### M05 Sensors: PMA versus EMA, raw field versus position

**Usual approach:** Before 2018-12, 25 of 26 earlier articulography synthesisers use one tracking device with its native output and compare no sensing alternatives (Appendix); earlier PMA synthesisers feed the composite field, since that PMA "does not attempt to identify the Cartesian position" of the magnets [[5]](#ref-5). The paper compares a 24-magnetometer PMA with a Wave EMA, and raw 72-channel field with localised position (§2.3).

**State of the art:** No later synthesiser compares the trackers (Appendix); the group's same-subject recognition test, 2023, gives 66.73% phoneme error for its magnetic tracker against 64.53% for the Wave [[4]](#ref-4) [later]. Best PMA synthesis: 5.56 dB with several magnets, 2017 [[2]](#ref-2), on another corpus.

The closest prior design compares position and orientation from one EMA device on one speaker: 4.895 against 5.19 dB [[3]](#ref-3). Raw field against position had been compared only for PMA recognition, where the raw field won [[6]](#ref-6); for synthesis the paper finds no difference (p < 0.85, §4.1) and names the inconsistency itself. Raw, positional and combined inputs lie within 0.14 dB<!--calc--> (Fig. 5), supporting device-independent positional input (§4.1). Verdict: ahead, by design, as the first synthesis comparison of two trackers and of raw field against position; only the within-speaker raw-versus-position result is interpretable (M12).

### M08 Output: spectral envelope only

**Usual approach:** Earlier synthesisers predict F0 and voicing too: the group's 2018 study [[3]](#ref-3), the PMA systems [[5]](#ref-5), [[7]](#ref-7) and EMA [[8]](#ref-8) (Appendix). The paper predicts "60-dim. MCCs" only (§3.1).

**State of the art:** EMA, 2022: 18.5% listener word error with recorded F0, one speaker [[9]](#ref-9) [later].

The authors concede these measures are needed (§4.2). Verdict: behind, against five earlier synthesisers, best read [[5]](#ref-5).

### M12 Evaluation: between-group contrast, distortion only

**Usual approach:** The earlier input comparison holds the speaker fixed [[3]](#ref-3); the strongest earlier synthesisers are scored by listeners, 74.81% words correct over six PMA speakers [[5]](#ref-5), 30.1% word error from EMA [[8]](#ref-8), two more PMA tests [[10]](#ref-10), [[11]](#ref-11). The paper compares two speaker groups by MCD alone.

**State of the art:** 2023, speaker fixed, recognition: about 2 points between trackers<!--calc--> [[4]](#ref-4) [later]; no listener result for the contrast.

The EMA lead of 0.87 dB over the best PMA input<!--calc--> is confounded three times. Speakers and laboratories differ (§2.1, §2.2; conceded in §4.2). EMA audio was upsampled from 22,050 Hz, leaving nothing above about 11 kHz<!--calc-->; such a band is likely easier to predict and would favour EMA whatever the tracker, with no band-limited control (§2.3). Learning rates differ, 0.008 for PMA and 0.005 for EMA, with no stated selection (§3.1). With 12 test phrases per speaker (§3.2) and unnamed ANOVA factors (§4.1), p < 0.01 cannot separate device from laboratory. Verdict: behind, against the four listener-tested synthesisers, best read [[5]](#ref-5); the confounds undo the device ranking, not the raw-versus-position result.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt voiced read phrases, parallel audio | Overt speech with parallel audio | – | standard |
| M02 Training-only supervision | Paired-audio regression | Paired-audio regression | – | standard |
| M03 Training and adaptation | Speaker-dependent, one model per speaker | Speaker-dependent training | – | standard |
| M04 Use-time action | Overt voiced articulation; unvoiced repetitions unused | Overt articulation | – | standard |
| M05 Sensors | PMA (one tongue-tip magnet, 24 magnetometers) vs Wave EMA tongue-tip coil; raw field vs position | One device, no sensing comparison (25) | – | ahead |
| M06 Processing and decoding | Frame-wise DNN, 6 x 512 ReLU, deltas | Statistical mapping to vocoder features | – | standard |
| M07 Lexicon and LM | None | None | – | standard |
| M08 Output | 60-dim mel-cepstra only; no F0, aperiodicity or voicing | Envelope plus predicted excitation | – | behind |
| M09 Confirmation | None, offline | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Parallel recorded audio | Parallel audio as reference | – | standard |
| M12 Evaluation | MCD only, two speaker groups, different labs | Listener test of the output | – | behind |
| M13 Device and cost | Headset PMA anchored to a support; laboratory EMA | Laboratory articulography | – | standard |

## Where the claims outrun the evidence

- "Significantly outperformed" rests on data the authors expect to show "variations in the outcome" (§4.2).
- "Portable" (§5), yet the headset was anchored to a support (§2.1).
- Silent articulation is untested: only voiced speech was used (§2.1; M04).
- With the EMA tongue-back and lip coils discarded (§2.2), the contrast says little about either device as used (§4.2).

## What the field needs next

1. M05 and M12: a same-speaker synthesis comparison, which the group has so far run only for recognition with one speaker [[4]](#ref-4), at one audio sampling rate.
2. M08 and M12: F0 and voicing predicted from both trackers, scored by listener transcription as in earlier PMA work [[5]](#ref-5).

## Questions for the authors

- Which factors entered the three-way ANOVA, and what was its unit?
- How were the two learning rates chosen?
- Where did F0 and aperiodicity come from for the synthesised samples of §3.2?

## Appendix: literature search

Setting (one definition for M05 and M12): decoders that synthesise speech audio or acoustic synthesis parameters from measured point-tracking articulography (EMA or PMA); recognisers, inversion, talking heads, model-only articulatory synthesisers, reviews and corpora excluded; versions merged by title. Prior = first public before 2018-12 (target first public 2019-06, SLPAT 2019); [concurrent] 2018-12 to 2019-12; [later] after 2019-12. Dated population: 22 studies in the collection, taken from the topic table articulography-to-speech-synthesis and extended with Bocquelet et al. 2016 (PLOS Computational Biology), plus 4 in-setting works outside the collection ([[3]](#ref-3); Cheah et al. 2018, cited by the target; Toda, Black and Tokuda 2008; Kello and Plaut 2004), 26 unique studies. Same-group prior designs: [[3]](#ref-3) in the setting; [[6]](#ref-6) (PMA recognition, raw field versus position, cited in §4.1 of the target) outside it. No [concurrent] study in the setting.

- **M05 / articulography-synthesis-sensing-comparison.** Inclusion rule: synthesisers driven by measured EMA or PMA, classified by how the articulatory input is sensed and represented (one device; two devices compared; raw magnetometer field versus localised positions, or position versus orientation, from one device). Counts: 7,329 unique studies slot-filled; 108 unique studies by keyword matches in the main text (6 further studies by main-text wording alone). Usual design at target time: one device with its native output, 25 of 26; position versus orientation from one EMA device, 1 of 26 [[3]](#ref-3); two devices compared, 0 of 26; raw field versus position, 0 of 26; earlier PMA synthesisers feeding the composite field, 7 of 7. All years, main-text keyword matches over the 108: position wording 16, orientation wording 3, device-comparison wording 2 (the target and a 2026 review). Absence check over the whole collection: the device-comparison wording matches only the target and that review; a recall sample of 6 passages holds no study of the same design; a search for the synonyms "wearable electromagnetic articulograph" and "MagTrack" adds [[4]](#ref-4), a [later] recognition study outside the setting. Read: [[5]](#ref-5), [[3]](#ref-3), [[12]](#ref-12), [[9]](#ref-9). Known-item recall 0.89 (8 of 9; the missed known item, Liu et al. 2016, is in the dated population).
- **M12 / listener tests in the same setting.** Earlier listener-tested synthesisers read at the reported passage: [[10]](#ref-10), [[5]](#ref-5), [[8]](#ref-8), [[11]](#ref-11); within-speaker input comparison: [[3]](#ref-3).
- **M08 / excitation prediction in the same setting.** Earlier synthesisers predicting F0 or voicing, read at the reported passage: [[3]](#ref-3), [[2]](#ref-2) with [[5]](#ref-5) (one experiment), [[7]](#ref-7), [[8]](#ref-8); Liu et al. 2016 (EMA, cascaded excitation) completes five.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Cao, B., Sebkhi, N., Mau, T., Inan, O. T., Wang, J. “Permanent Magnetic Articulograph (PMA) vs Electromagnetic Articulograph (EMA) in Articulation-to-Speech Synthesis for Silent Speech Interface.” *Proc. Eighth Workshop on Speech and Language Processing for Assistive Technologies (SLPAT 2019)*, 2019, 17-23. doi:[10.18653/v1/W19-1703](https://doi.org/10.18653/v1/W19-1703). Target. Published version, ACL Anthology. [wiki: doi-10.18653-v1-w19-1703](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-w19-1703/article.md)
2. <a id="ref-2"></a>Gonzalez, J. A., Cheah, L. A., Green, P. D., Gilbert, J. M., Ell, S. R., Moore, R. K., et al. “Evaluation of a Silent Speech Interface Based on Magnetic Sensing and Deep Learning for a Phonetically Rich Vocabulary.” *Proc. Interspeech 2017*, 2017, 3986-3990. doi:[10.21437/Interspeech.2017-802](https://doi.org/10.21437/Interspeech.2017-802). [wiki: isca-gonzalez17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez17_interspeech/article.md) [wiki: isca-gonzalez17_pmassl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez17_pmassl/article.md)
3. <a id="ref-3"></a>Cao, B., Kim, M., Wang, J. R., van Santen, J., Mau, T., Wang, J. “Articulation-to-Speech Synthesis Using Articulatory Flesh Point Sensors' Orientation Information.” *Proc. Interspeech 2018*, 2018, 3152-3156. doi:[10.21437/Interspeech.2018-2484](https://doi.org/10.21437/Interspeech.2018-2484).
4. <a id="ref-4"></a>Cao, B., Ravi, S., Sebkhi, N., Bhavsar, A., Inan, O. T., Xu, W., et al. “MagTrack: A Wearable Tongue Motion Tracking System for Silent Speech Interfaces.” *Journal of Speech, Language, and Hearing Research*, 2023, 66(8S), 3206-3221. doi:[10.1044/2023_JSLHR-22-00319](https://doi.org/10.1044/2023_JSLHR-22-00319). [later] [wiki: doi-10.1044-2023_jslhr-22-00319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1044-2023_jslhr-22-00319/article.md)
5. <a id="ref-5"></a>Gonzalez, J. A., Cheah, L. A., Gomez, A. M., Green, P. D., Gilbert, J. M., Ell, S. R., et al. “Direct Speech Reconstruction From Articulatory Sensor Data by Machine Learning.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2362-2374. doi:[10.1109/TASLP.2017.2757263](https://doi.org/10.1109/TASLP.2017.2757263). [wiki: doi-10.1109-taslp-2017-2757263](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2757263/article.md)
6. <a id="ref-6"></a>Kim, M., Sebkhi, N., Cao, B., Ghovanloo, M., Wang, J. “Preliminary Test of a Wireless Magnetic Tongue Tracking System for Silent Speech Interface.” *2018 IEEE Biomedical Circuits and Systems Conference (BioCAS)*, 2018, 1-4. doi:[10.1109/BIOCAS.2018.8584786](https://doi.org/10.1109/BIOCAS.2018.8584786). Prior, PMA recognition; cited in §4.1 of the target.
7. <a id="ref-7"></a>Gilbert, J. M., Gonzalez, J. A., Cheah, L. A., Ell, S. R., Green, P., Moore, R. K., et al. “Restoring speech following total removal of the larynx by a learned transformation from sensor data to acoustics.” *The Journal of the Acoustical Society of America*, 2017, 141(3), EL307-EL313. doi:[10.1121/1.4978364](https://doi.org/10.1121/1.4978364). [wiki: doi-10.1121-1.4978364](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1121-1.4978364/article.md)
8. <a id="ref-8"></a>Taguchi, F., Kaburagi, T. “Articulatory-to-Speech Conversion Using Bi-directional Long Short-term Memory.” *Proc. Interspeech 2018*, 2018, 2499-2503. doi:[10.21437/Interspeech.2018-999](https://doi.org/10.21437/Interspeech.2018-999). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/articulatory-to-speech-conversion-using-bi-directional-long-short-term-memory) [wiki: isca-taguchi18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-taguchi18_interspeech/article.md)
9. <a id="ref-9"></a>Wu, P., Watanabe, S., Goldstein, L., Black, A. W., Anumanchipalli, G. K. “Deep Speech Synthesis from Articulatory Representations.” *Proc. Interspeech 2022*, 2022, 779-783. doi:[10.21437/Interspeech.2022-10892](https://doi.org/10.21437/Interspeech.2022-10892). arXiv:[2209.06337](https://arxiv.org/abs/2209.06337). [later] [wiki: arxiv-2209.06337](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.06337/article.md)
10. <a id="ref-10"></a>Gonzalez, J. A., Cheah, L. A., Gilbert, J. M., Bai, J., Ell, S. R., Green, P. D., et al. “A Silent Speech System based on Permanent Magnet Articulography and Direct Synthesis.” *Computer Speech & Language*, 2016, 39, 67-87. doi:[10.1016/j.csl.2016.02.002](https://doi.org/10.1016/j.csl.2016.02.002). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-silent-speech-system-based-on-permanent-magnet-articulography-and-direct-synthesis) [wiki: doi-10.1016-j.csl.2016.02.002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.csl.2016.02.002/article.md)
11. <a id="ref-11"></a>Gonzalez, J. A., Green, P. D. “A Real-Time Silent Speech System for Voice Restoration after Total Laryngectomy.” *Revista de Logopedia, Foniatría y Audiología*, 2018, 38, 148-154. doi:[10.1016/j.rlfa.2018.07.004](https://doi.org/10.1016/j.rlfa.2018.07.004). [wiki: doi-10.1016-j.rlfa.2018.07.004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.rlfa.2018.07.004/article.md)
12. <a id="ref-12"></a>Lobato Martín, J., Pérez Córdoba, J. L., Gonzalez-Lopez, J. A. “Direct Speech Synthesis from Non-audible Speech Biosignals: A Comparative Study.” *Proc. IberSPEECH 2024*, 2024, 86-90. doi:[10.21437/IberSPEECH.2024-18](https://doi.org/10.21437/IberSPEECH.2024-18). [later] [wiki: iber24-pma2speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iber24-pma2speech/article.md) [wiki: doi-10.21437-iberspeech.2024-18](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-iberspeech.2024-18/article.md)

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
- [`components/M05/articulography-synthesis-sensing-comparison.csv`](../../components/M05/articulography-synthesis-sensing-comparison.csv): M05 topic "articulography-synthesis-sensing-comparison", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Other sensors

- ["Notic My Speech" - Blending Speech Patterns With Multimedia](../notic-my-speech-blending-speech-patterns-with-multimedia/) (2020). No shared measure at publication: 13.70% viseme error on five-view OuluVS2; a later table puts the architecture at 87.0% phrase accuracy, below 96.8%. Its 4.99-point gain is over its own baseline.
- [An epidermal sEMG tattoo-like patch as a new human-machine interface for patients with loss of voice](../an-epidermal-semg-tattoo-like-patch-as-a-new-human-machine-interface-for-patients-with-loss-of-voice/) (2020). Below the best earlier EMG result (89-92% on 5-6 commands vs 95.5% on 10 digits with 3 channels, 2005); the skin patch repeats the group's 2019 design; one tester, no voice-loss patient.
- [Silent Speech Decoding Using Spectrogram Features Based on Neuromuscular Activities](../silent-speech-decoding-using-spectrogram-features-based-on-neuromuscular-activities/) (2020). Below the 97.3% on ten silent digits of 2005 at publication (90%, ten classes); first image-pretrained features for speech EMG, but never tested against training from scratch.
- [Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis](../ultrasound-based-articulatory-to-acoustic-mapping-with-waveglow-speech-synthesis/) (2020). Decoding, output standard: mel + pretrained WaveGlow is new to ultrasound but predates it from ECoG; 0.10 dB MCD gain, vocoder not isolated; evaluation behind: no intelligibility test.
- [Articulatory-to-Speech Conversion Using Bi-directional Long Short-term Memory](../articulatory-to-speech-conversion-using-bi-directional-long-short-term-memory/) (2018). No matched benchmark at the time: 30.1% listener WER from EMA alone on the full mngu0 split; predicting F0 and voicing from articulation predates it, and its superiority claims rest on other data.
- [Rethinking the Methods and Algorithms for Inner Speech Decoding and Making Them Reproducible](../rethinking-the-methods-and-algorithms-for-inner-speech-decoding-and-making-them-reproducible/) (2022). Below the best earlier result: 29.21% on six imagined words against 45.00% on the same recordings in 2021; the claimed state of the art does not hold, and the tuning gains rest on pooled-trial tests.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
