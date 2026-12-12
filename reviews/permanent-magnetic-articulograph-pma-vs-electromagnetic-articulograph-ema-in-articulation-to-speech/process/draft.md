# Permanent Magnetic Articulograph (PMA) vs Electromagnetic Articulograph (EMA) in Articulation-to-Speech Synthesis for Silent Speech Interface

Beiming Cao, Nordine Sebkhi, Ted Mau, Omer T. Inan, Jun Wang. Proc. Eighth Workshop on Speech and Language Processing for Assistive Technologies (SLPAT), 17-23, 2019. [doi:10.18653/v1/W19-1703](https://doi.org/10.18653/v1/W19-1703)

## Verdict

No earlier study had run two articulography trackers through one synthesiser, so the paper's [[1]](#ref-1) mel-cepstral distortion (MCD) of 7.74 dB for its best PMA input against 6.87 dB for EMA, tongue tip only (Fig. 5), had no prior counterpart (the nearest, 4.895 dB from six EMA coils on one speaker [[2]](#ref-2), uses another corpus); none has followed, and the latest PMA synthesiser reports 9.41 to 12.4 dB on other data [[3]](#ref-3) [later]. The changed component is the sensing comparison (M05), ahead by design: none of 26 earlier articulography synthesisers compares two devices, or raw magnetic field readings with localised positions (Appendix). Its conclusion that EMA "significantly outperformed" PMA (§4.2) does not hold: different speakers and teams, audio at 96 kHz versus 22,050 Hz, and different learning rates (§2.3, §3.1), the first two conceded by the authors (§4.2). Evaluation (M12) is behind earlier synthesisers scored by listeners [[4]](#ref-4), [[5]](#ref-5); here the output was too unintelligible to test (§3.2), so a 0.87 dB gap has no perceptual meaning<!--calc-->. The usable finding is that raw and positional PMA input do not differ, for one tracer.

## Against the field, component by component

### M05 Sensors: PMA versus EMA, raw field versus position

**Usual approach:** Before 2018-12, 25 of 26 earlier articulography synthesisers use one tracking device with its native output and compare no sensing alternatives (Appendix); every earlier PMA synthesiser feeds the composite field, because that PMA "does not attempt to identify the Cartesian position or orientation of the magnets" [[4]](#ref-4). The paper compares a 24-magnetometer PMA with a Wave EMA, and raw 72-channel field with localised position (§2.3).

**State of the art:** No later study compares the two trackers (Appendix). PMA, 2024: 9.41 to 12.4 dB MCD on another database [[3]](#ref-3) [later]; EMA, 2022: 18.5% listener word error, one speaker [[6]](#ref-6) [later].

The closest prior design is the group's comparison of position and sensor orientation from one EMA device on one speaker, where position gave 4.895 dB and orientation 5.19 dB [[2]](#ref-2). Raw field against localised position had been compared only for PMA recognition, where the raw field won [[7]](#ref-7); for synthesis the paper finds no difference (p < 0.85, §4.1) and names the inconsistency itself (§4.1). Raw, positional and combined inputs lie within 0.14 dB of each other<!--calc--> (Fig. 5), which supports the authors' case for device-independent positional input (§4.1). Verdict: ahead, by design, with 10 speakers per device; the device ranking fails under M12.

### M12 Evaluation: between-group contrast, distortion only

**Usual approach:** The earlier input comparison holds speaker and recordings fixed [[2]](#ref-2), and earlier synthesisers are scored by listeners: 68% of phones identified [[8]](#ref-8), 74.81% words correct over six PMA speakers [[4]](#ref-4), 30.1% word error from EMA [[5]](#ref-5), about 75% intelligibility in real time [[9]](#ref-9) (Appendix). The paper contrasts two speaker groups by MCD alone.

**State of the art:** EMA, 2022: 18.5% listener word error, one speaker [[6]](#ref-6) [later]; no listener result exists for a PMA-versus-EMA contrast.

The EMA lead of 0.87 dB over the best PMA input<!--calc--> is confounded three times. Speakers and laboratories differ (§2.1, §2.2; conceded in §4.2). EMA audio was upsampled from 22,050 Hz to 48 kHz, so its 60 mel-cepstra describe spectra empty above about 11 kHz, while PMA audio keeps content to 24 kHz (§2.3); an empty band is easy to predict and favours EMA whatever the tracker<!--calc-->. Learning rates differ, 0.008 for PMA and 0.005 for EMA (§3.1), with no stated selection. With 12 test phrases per speaker (§3.2), no per-speaker spread and unnamed ANOVA factors (§4.1), the reported p < 0.01 cannot separate device from laboratory and recording. Verdict: behind, against the four listener-tested synthesisers above, best read [[4]](#ref-4); the missing controls undo the device ranking, not the raw-versus-position result, which stays within the same PMA recordings.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt voiced read phrases, parallel audio | Overt speech with parallel audio | – | standard |
| M02 Training-only supervision | Paired-audio regression | Paired-audio regression | – | standard |
| M03 Training and adaptation | Speaker-dependent, one model per speaker | Speaker-dependent training | – | standard |
| M04 Use-time action | Overt voiced articulation; unvoiced repetitions unused | Overt articulation | – | standard |
| M05 Sensors | PMA (one tongue-tip magnet, 24 magnetometers) vs Wave EMA tongue-tip coil; raw field vs position | One device, no sensing comparison (25 of 26) (25) | – | ahead |
| M06 Processing and decoding | Frame-wise DNN, 6 x 512 ReLU, deltas | Statistical mapping to vocoder features | – | standard |
| M07 Lexicon and LM | None | None | – | standard |
| M08 Output | 60-dim mel-cepstra; excitation and waveform unstated | Parametric vocoder features | – | not reported |
| M09 Confirmation | None, offline | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Parallel recorded audio | Parallel audio as reference | – | standard |
| M12 Evaluation | MCD only, two speaker groups, different labs | Listener test of the output | 18.5% listener WER, EMA, one speaker [[6]](#ref-6) | behind |
| M13 Device and cost | Headset PMA anchored to a support; laboratory EMA | Laboratory articulography | – | standard |

## Where the claims outrun the evidence

- "Significantly outperformed" (§4.2) rests on between-group data the authors expect to show "variations in the outcome" (§4.2).
- PMA is praised as "wireless, affordable, portable" (§5), but the headset was anchored to a support during recording (§2.1); M13 was not exercised.
- The silent speech framing is untested: unvoiced PMA repetitions were recorded and only voiced speech was used (§2.1; M04).
- With the EMA tongue-back and lip coils discarded (§2.2), the contrast says little about either device as used; the authors credit multi-point PMA systems with "high performance" (§4.2).
- The waveform path from 60-dimensional mel-cepstra (F0, aperiodicity) is not stated (§2.3, §3.1; M08).

## What the field needs next

1. M05 and M12: the same speakers wearing both devices in one session, as the authors plan (§4.2), with one audio sampling rate and learning rates chosen on validation data.
2. M05: raw field versus position with several tracers on tongue and lips.
3. M12: listener transcription, as earlier PMA work reports [[4]](#ref-4).
4. M04: the comparison on silent articulation.

## Questions for the authors

- Which factors entered the three-way ANOVA, and what was its unit?
- How were the learning rates of 0.008 and 0.005 chosen?
- How does the gap change when PMA audio is low-passed to the EMA bandwidth?

## Appendix: literature search

Setting (one definition for M05 and M12): decoders that synthesise speech audio or acoustic synthesis parameters from measured point-tracking articulography (EMA or PMA); recognisers, inversion, talking heads, model-only articulatory synthesisers, reviews and corpora excluded; versions merged by title. Prior = first public before 2018-12 (target first public 2019-06, SLPAT 2019); [concurrent] 2018-12 to 2019-12; [later] after 2019-12. Dated population: 22 studies in the collection, taken from the topic table articulography-to-speech-synthesis and extended with Bocquelet et al. 2016 (PLOS Computational Biology), plus 4 in-setting works outside the collection ([[2]](#ref-2); Cheah et al. 2018, cited by the target; Toda, Black and Tokuda 2008; Kello and Plaut 2004), 26 unique studies. Same-group prior designs: [[2]](#ref-2) in the setting; [[7]](#ref-7) (PMA recognition, raw field versus position, as reported in §4.1 of the target) outside it. No [concurrent] study in the setting.

- **M05 / articulography-synthesis-sensing-comparison.** Inclusion rule: synthesisers driven by measured EMA or PMA, classified by how the articulatory input is sensed and represented (one device; two devices compared; raw magnetometer field versus localised positions, or position versus orientation, from one device). Counts: 7,329 unique studies slot-filled; 108 unique studies by keyword matches in the main text (6 further studies by main-text wording alone). Usual design at target time: one device with its native output, 25 of 26 (confirmed); position versus orientation from one EMA device, 1 of 26 [[2]](#ref-2); two devices compared, 0 of 26; raw field versus position, 0 of 26; earlier PMA synthesisers feeding the composite field, 7 of 7. All years, main-text keyword matches over the 108: position wording 16, orientation wording 3, device-comparison wording 2 (the target and a 2026 review). Absence check over the whole collection: the device-comparison wording matches only the target and that review; a recall sample of 6 passages holds no study of the same design. Read: [[4]](#ref-4), [[2]](#ref-2), [[3]](#ref-3), [[6]](#ref-6). Known-item recall 0.89 (8 of 9; the missed seed, Liu et al. 2016, is in the dated population).
- **M12 / listener tests in the same setting.** Earlier listener-tested synthesisers named and read at the reported passage: [[8]](#ref-8), [[4]](#ref-4), [[5]](#ref-5), [[9]](#ref-9); within-speaker input comparison: [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [permanent-magnetic-articulograph-pma-vs-electromagnetic-articulograph-ema-in-articulation-to-speech.bib](permanent-magnetic-articulograph-pma-vs-electromagnetic-articulograph-ema-in-articulation-to-speech.bib).

1. <a id="ref-1"></a>Cao, B., Sebkhi, N., Mau, T., Inan, O. T., Wang, J. “Permanent Magnetic Articulograph (PMA) vs Electromagnetic Articulograph (EMA) in Articulation-to-Speech Synthesis for Silent Speech Interface.” *Proc. Eighth Workshop on Speech and Language Processing for Assistive Technologies (SLPAT 2019)*, 2019, 17-23. doi:[10.18653/v1/W19-1703](https://doi.org/10.18653/v1/W19-1703). Target. Published version, ACL Anthology. [wiki: doi-10.18653-v1-w19-1703](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-w19-1703/article.md)
2. <a id="ref-2"></a>Cao, B., Kim, M., Wang, J. R., van Santen, J., Mau, T., Wang, J. “Articulation-to-Speech Synthesis Using Articulatory Flesh Point Sensors' Orientation Information.” *Proc. Interspeech 2018*, 2018, 3152-3156. doi:[10.21437/Interspeech.2018-2484](https://doi.org/10.21437/Interspeech.2018-2484).
3. <a id="ref-3"></a>Lobato Martín, J., Pérez Córdoba, J. L., Gonzalez-Lopez, J. A. “Direct Speech Synthesis from Non-audible Speech Biosignals: A Comparative Study.” *Proc. IberSPEECH 2024*, 2024, 86-90. doi:[10.21437/IberSPEECH.2024-18](https://doi.org/10.21437/IberSPEECH.2024-18). [later] [wiki: iber24-pma2speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iber24-pma2speech/article.md) [wiki: doi-10.21437-iberspeech.2024-18](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-iberspeech.2024-18/article.md)
4. <a id="ref-4"></a>Gonzalez, J. A., Cheah, L. A., Gomez, A. M., Green, P. D., Gilbert, J. M., Ell, S. R., et al. “Direct Speech Reconstruction From Articulatory Sensor Data by Machine Learning.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2362-2374. doi:[10.1109/TASLP.2017.2757263](https://doi.org/10.1109/TASLP.2017.2757263). [wiki: doi-10.1109-taslp-2017-2757263](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2757263/article.md)
5. <a id="ref-5"></a>Taguchi, F., Kaburagi, T. “Articulatory-to-Speech Conversion Using Bi-directional Long Short-term Memory.” *Proc. Interspeech 2018*, 2018, 2499-2503. doi:[10.21437/Interspeech.2018-999](https://doi.org/10.21437/Interspeech.2018-999). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/articulatory-to-speech-conversion-using-bi-directional-long-short-term-memory) [wiki: isca-taguchi18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-taguchi18_interspeech/article.md)
6. <a id="ref-6"></a>Wu, P., Watanabe, S., Goldstein, L., Black, A. W., Anumanchipalli, G. K. “Deep Speech Synthesis from Articulatory Representations.” *Proc. Interspeech 2022*, 2022, 779-783. doi:[10.21437/Interspeech.2022-10892](https://doi.org/10.21437/Interspeech.2022-10892). arXiv:[2209.06337](https://arxiv.org/abs/2209.06337). [later] [wiki: arxiv-2209.06337](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.06337/article.md)
7. <a id="ref-7"></a>Kim, M., Sebkhi, N., Cao, B., Ghovanloo, M., Wang, J. “Preliminary Test of a Wireless Magnetic Tongue Tracking System for Silent Speech Interface.” *2018 IEEE Biomedical Circuits and Systems Conference (BioCAS)*, 2018, 1-4. doi:[10.1109/BIOCAS.2018.8584786](https://doi.org/10.1109/BIOCAS.2018.8584786). Prior, PMA recognition; reported through the target's Sec. 4.1.
8. <a id="ref-8"></a>Gonzalez, J. A., Cheah, L. A., Gilbert, J. M., Bai, J., Ell, S. R., Green, P. D., et al. “A Silent Speech System based on Permanent Magnet Articulography and Direct Synthesis.” *Computer Speech & Language*, 2016, 39, 67-87. doi:[10.1016/j.csl.2016.02.002](https://doi.org/10.1016/j.csl.2016.02.002). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-silent-speech-system-based-on-permanent-magnet-articulography-and-direct-synthesis) [wiki: doi-10.1016-j.csl.2016.02.002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.csl.2016.02.002/article.md)
9. <a id="ref-9"></a>Gonzalez, J. A., Green, P. D. “A Real-Time Silent Speech System for Voice Restoration after Total Laryngectomy.” *Revista de Logopedia, Foniatría y Audiología*, 2018, 38, 148-154. doi:[10.1016/j.rlfa.2018.07.004](https://doi.org/10.1016/j.rlfa.2018.07.004). [wiki: doi-10.1016-j.rlfa.2018.07.004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.rlfa.2018.07.004/article.md)
