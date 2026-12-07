# Evaluator: a language model separate from the writer

Target: Le Cornu and Milner, "Reconstructing intelligible audio speech from visual speech features", Interspeech 2015, 3355-3359, doi:10.21437/Interspeech.2015-139. Review checked: `reconstructing-intelligible-audio-speech-from-visual-speech-features.md` (body 6,990 characters), slots/verdict/extra/row/refs JSON, topic audits (M06, M08, M12 entries for this review), the evidence notes. Sources checked against the source texts and Crossref.

## Checked and correct

- Version: `isca-cornu15-v2speech/source/text.txt` is the Interspeech 2015 paper itself (header "INTERSPEECH 2015 3355 10.21437/Interspeech.2015-139").
- Numbers against Table 5 and Sections 5.2-6: 48.6 / 40.0 / 37.5 / 26.9 audio-only; 59.4 / 51.9 / 54.7 / 45.8 audiovisual; video-only 49.4; chance 19%. Oracle gains 8.6 (GMM) and 10.6 (DNN) audio-only; the authors' "7.5 %" equals 59.4 - 51.9; "around 13 % lower" equals 40.0 - 26.9. "over 50 %" is reached only in audiovisual rows. 9.4 points = 19% of 49.4. 20 listeners x 3 sentences = 60 presentations per configuration. R2 ranges 0.63-0.69 (Table 3) and 0.27-0.53 (Table 2) are right.
- Quotes are exact: "over 50 %", "similar intelligibility to using just the video", "stopped once test data R2 values ceased to improve", "rather constrained", "differ in their audio and visual features as well as the method of estimation", "no voicing or fundamental frequency information can be inferred".
- SOTA values: Le Cornu and Milner 2017 CLA F 84.5 (SD 7.4), 32 subjects, speakers 3 and 4, typed through a web interface (Table VIII); Vid2speech 82.6% on S4 with the GRID vocabulary given and each word classified into its options (Sec. 4.3, Table 2); Kefalas et al. Table IV best WER 4.07% (row "End-to-end WGAN (2022) [20]", four seen GRID speakers); Michelsanti et al. vid2voc-M ESTOI 0.448 (Table 3).
- Dates and decisions asked about: Toutios and Narayanan 2013 (EMA, Maeda model, F0 copied, MOS test) is a valid prior; Aryal and Gutierrez-Osuna, Interspeech 2015, is correctly [concurrent]; the Aryal CSL paper ("Available online 5 March 2015") falls at the start of the concurrent window; Felps et al. 2010 is correctly excluded (MFCC error only, waveform synthesis only announced in the conclusion). FAAVSP 2015 (Vienna, 11-13 September 2015) is correctly [concurrent].
- Joint-density GMM in 3 (Toth 2009, Hueber 2011, Bocquelet 2014) and DNN in 1 (Bocquelet 2014) of the 13 listed priors; Milner and Almajai 2007 does model "the joint density of clean audio and visual speech features using a Gaussian mixture model" with a MAP estimate (Abstract, Sec. 3).
- Hueber 2010 CIs (Fig. 10), Bocquelet 2014 Quade test with 11 scores per condition (Sec. 2.5.1), Toutios 2013 SDs (Table 1, Sec. 4) are present in the texts.
- All 9 DOIs resolve on Crossref to the stated titles, authors and pages.

## Findings

### 1. Major: "None uses noise alone" is contradicted by Bocquelet et al. 2014
- Location: M08 Usual approach ("4 do not, using constant pitch [[2]], [[3]] ..."; "None uses noise alone"); slots.json M08 note ("noise alone in none"); Appendix M08 ("noise alone 0"); M08 audit `noise_note`.
- Evidence: Bocquelet et al. 2014, Sec. 2.5.3: "Excitation signal was designed with constant pitch for the vowels and null pitch for the VCVs." Null pitch into the MLSA filter is a fully unvoiced (noise) excitation, the same choice as the target's UNV systems, and the VCV stimuli are the consonant half of the listening test. The audit classifies Bocquelet as constant pitch only.
- Fix: replace "None uses noise alone (pattern match, each match [process wording], Appendix)." with "Bocquelet et al. already drove consonant tests with null pitch, constant pitch for vowels (Section 2.5.3) [[3]]." (about +10 characters). Set the Appendix to "noise alone for consonant stimuli 1 (Bocquelet 2014)" and the slots.json note accordingly. M08 stays standard; the "new choice" wording in the M08 verdict line should become "a choice shown on one speaker".

### 2. Major: an in-setting prior in the source collection is missing from the population, and a second is unlisted
- Location: Appendix setting paragraph (13 prior, 90 excluded, "0 unclassified"); M06 audit `population_decisions_` and `dated_counts_`.
- Evidence: `isca-toutios12_interspeech`, Toutios and Maeda, "Articulatory VCV Synthesis from EMA Data", Interspeech 2012 (doi:10.21437/Interspeech.2012-664): "time-varying parameters of an articulatory model are calculated automatically from electromagnetic articulography (EMA) data ... Corresponding audio files are available online" (Abstract). It is a prior in the setting (EMA to audible speech, model fitting, glottis by rules) and appears in no prior, concurrent, later or excluded list. `isca-brumberg09_bcisynth` (Brumberg, Kennedy, Guenther, Interspeech 2009, intracortical control of a formant synthesizer) is also unlisted; it reports the Guenther 2009 experiment and should be merged into that group (the Hueber 2010 entry of the same audit already lists it). Version folders `isca-hueber12_interspeech`, `isca-hofe11_interspeech`, `isca-bocquelet15_interspeech`, `isca-csapo17_interspeech` are also not listed with their groups.
- Fix: add Toutios 2012 as a prior (continuous mapping by model fitting; excitation by rules, so "not from the test utterance"); merge Brumberg 2009 into guenther09-bmi and the four version folders into their groups. Counts become 14 prior, continuous 11 of 14, EMA 5; M08 "not from the test utterance" 5 of 14 (with finding 6 applied, copied 5, so a tie). Update body numbers "10 of 13", "6 of the 13", "none of the 13" (character-neutral).

### 3. Major: the M12 basis is miscounted; "behind" holds on corrected counts but is argued on the wrong ones
- Location: M12 section; table row M12 "Listener test (pattern match 10)"; slots.json M12; Appendix M12; Verdict sentence 3.
- Evidence: Of the 10 pattern matches, Toth 2009 says "we did not conduct a formal listening evaluation"; Zahner 2014 defers it ("There will be more work on evaluating the framework by conducting listening tests"); Engwall 2005, Hueber 2007 and Guenther 2009 have no listener test of the synthesized audio. Confirmed listener tests: Kaburagi 1998 (pairwise), Hueber 2010, Hueber 2011 (3 transcribers), Hueber 2012 (XAB), Hollenstein 2013, Toutios 2013, Bocquelet 2014 = 7. Spread on listener scores is also reported by Hueber et al. 2012 (XAB choice "σ=9%" and "Fleiss' Kappa coefficient=0.53±0.02", Sec. 4), which the confirmed list misses: 4 of 7. Comparability: only Hueber 2010 is open sentence transcription, and its CIs are for sentences "re-synthesized from their visual data alone, after first labeling it with the correct phonetic transcription" (Sec. 5.3); Bocquelet scores closed-set vowel and VCV identification; Toutios's SD is on a 1-5 intelligibility rating. The verdict names Hueber et al. as "closest", not as the best comparable work.
- Fix: table "Listener test (confirmed 7)", matched 7, tier confirmed; M12 text: "7 of the 13 earlier studies run a listener test; 4 report spread or a test on listener scores (Appendix)", add Hueber 2012's σ; end with "Verdict: behind; the best comparable study, Hueber et al. [[4]], gives intervals on sentence transcription, with oracle phone labels." Verdict sentence 3: "4 of 7 earlier listener studies report spread or a test". Roughly character-neutral if "each configuration rests on 60 sentence presentations (inference)" is shortened.

### 4. Major: the M06 state-of-the-art gap uses a cross-test factor where a same-test baseline exists
- Location: M06 State of the art ("against 40.0% here (speaker 4, 20 listeners, GMM UNV): 44.5 points, a factor of 2.1 (inference)").
- Evidence: Le Cornu and Milner 2017 rerun "as a baseline to our earlier work the regression only approach, REG" [17 = this paper] in the same 32-listener test: REG 33.0 (11.7), CLA F 84.5 (7.4), VID 52.3 (16.2) (Sec. VI-C, Table VIII). 40.0% vs 84.5% mixes two listener panels, replay rules and speaker sets; the published review of the 2017 paper already quotes the 33.0% REG line.
- Fix: "... 84.5% (SD 7.4) ... against 33.0% (SD 11.7) for this paper's regression approach in the same test (Table VIII); here 40.0% with 20 listeners." Drop "44.5 points, a factor of 2.1 (inference)" (about character-neutral).

### 5. Moderate: the boundary is applied inconsistently to articulatory-controlled TTS
- Location: Appendix setting; M06 Usual approach ("the nearest uses facial markers to steer an HSMM synthesizer [[6]]"); prior group hollenstein13-markers.
- Evidence: Hollenstein et al. 2013 synthesize from a text-driven HSMM and change vowels by "controlling the visual parameters in PCA space" with offsets of ±1.5 and ±0.75 set by the authors (Abstract, Sec. 3-4, Table 1); no marker signal is measured on a speaker at synthesis time. Ling et al. 2011 (articulatory control of HMM-based synthesis, `isca-ling11_interspeech`) is excluded as "text input". Both are the same design class. Steiner and Richmond 2009 (finding 15) is a third case.
- Fix: exclude Hollenstein 2013 as text input (or include Ling 2011 and say why); with finding 2 the prior count stays 13. Replace the "nearest" clause with "none maps mouth video alone to speech (Appendix)" and drop reference [6] if no longer cited (saves about 60 characters).

### 6. Moderate: Zahner 2014 is misclassified in M08
- Location: M08 audit `dated_excitation_counts_` (copied from test recording: isca-zahner14_interspeech); body "6 of the 13 earlier studies copy F0 from the test recording".
- Evidence: Zahner et al. 2014 select units whose "target segment contains the MCEPs plus the F0 feature" and evaluate the EMG-predicted voicing (Sec. 4.4-4.5, Fig. 5); "F0 variations are already contained in the speech units" (Sec. 1). Only the cited predecessor [3] "still uses the fundamental frequency (F0) from the simultaneously recorded audible speech signal".
- Fix: move Zahner to "units or TTS model" and to "voicing predicted from the signal" (2). Copied from test recording becomes 5 of 13 (5 of 14 with finding 2), tied with "not from the test utterance". State the tie as the usual approach, as the published 2017 review does ("tied, 8 and 8 of 20").

### 7. Moderate: M05 contradicts the setting used in M06
- Location: table row M05 ("Mouth 2D-DCT (36) or AAM (13) | Mouth features | standard"); slots.json M05 note "Features of the group's audio-visual enhancement work."
- Evidence: The Appendix applies one setting to all slots, and in it no prior uses mouth video alone (EMA, ultrasound with lip video, EMG, intracortical, PMA). "Mouth features" as the usual approach comes from enhancement work outside the setting. The review then places the input novelty under M06, whose topic is the estimator.
- Fix: M05 usual approach "EMA or ultrasound (mouth video alone 0 of 13)", verdict standard with note "new input in the setting, one speaker, cannot be judged ahead"; in the Verdict move "the real departure, mouth video as the only input" to M05 (character-neutral).

### 8. Moderate: priors named by the deciding priors are not reported
- Location: Appendix M06 and M08.
- Evidence: Toda, Black and Tokuda 2008 (Speech Communication 50, GMM mapping from EMA to spectrum) is the reference method of Bocquelet 2014 ("We considered the trajectory GMM approach proposed by Toda et al. [13]") and Hueber 2012 [9], and is cited by Hueber 2011 [16]. Kello and Plaut 2004 (JASA, neural network forward mapping) is Bocquelet [16] and Felps [6]. Janke et al. 2012 (ICASSP, EMG-to-speech) and Nakamura et al. 2011 (EMG-to-F0) are Zahner [8] and [5]. None is in the source collection. They support continuous mapping and joint GMMs, and Nakamura 2011 predicts F0 from the signal, which bears on M08.
- Fix: one Appendix sentence: "Named by the read priors but not in the population (no text): Toda et al. 2008 (GMM, EMA), Kello and Plaut 2004 (network, EMA), Janke et al. 2012 (EMG), Nakamura et al. 2011 (F0 from EMG)." Also report the target reference-list check (finding 14).

### 9. Moderate: process wording in the published text
- Location: M08 Usual approach "(pattern match, each match [process wording], Appendix)".
- Evidence: the bracketed phrase is banned process wording.
- Fix: removed by the replacement in finding 1.

### 10. Minor: Michelsanti et al. best row is 0.455, not 0.448
- Location: M08 State of the art; table M08; extra.json M08 SOTA.
- Evidence: Table 3, speaker-dependent: vid2voc-M 0.448, vid2voc-M-VSR 0.455 (best except WORLD, in bold). Both predict F0, aperiodicity and voicing; the VSR variant adds a recognition decoder in training. Kefalas et al. Table IV lists Vid2Voc at 0.455 on the same split.
- Fix: "ESTOI 0.455 (with a recognition decoder in training; 0.448 without)" or say why the non-VSR row is chosen.

### 11. Minor: the concurrent voicing result needs its conditions
- Location: M08 last paragraph; "What the field needs next" M08.
- Evidence: Le Cornu and Milner, FAAVSP 2015: 88% is three-class frame accuracy (non-speech, unvoiced, voiced) with a CNN, speaker-dependent; speaker-independent best is 63% (Abstract). The 2017 journal still states "it is likely to be difficult to estimate a reliable voicing decision" (Sec. II). The contrast is fair because the item is labelled [concurrent] and not called a contradiction, but the conditions are needed.
- Fix: "classifies frames as non-speech, unvoiced or voiced at 88% speaker-dependent, 63% speaker-independent [[12]]".

### 12. Minor: Hueber 2010 listener test used oracle phone labels
- Location: "Where the claims outrun the evidence", last bullet ("though [[4]] synthesized speech from tongue and lip video with listener tests").
- Evidence: Hueber et al. 2010, Sec. 5.3: the 20 test sentences were synthesized "after first labeling it with the correct phonetic transcription".
- Fix: "... with listener tests on correctly labelled phones." (+30 characters; offset by finding 5).

### 13. Minor: verification_status names an internal file
- Location: extra.json `verification_status.quotes` (it named the internal notes file).
- Fix: "every quote matches the source text".

### 14. Minor: the target's reference-list check and its own estimator citation are not reported
- Location: Appendix setting paragraph; M06 Usual approach ("the one the group built for visually derived Wiener filters [[5]]").
- Evidence: The target cites Yehia et al. 1998 [9] and Barker and Berthommier 1999 [10] (face-to-acoustic correlation and estimation, no synthesis evaluation) and Mermelstein 1973 [26]; none is a prior in the setting, but the check should be stated. The target attributes its estimator to Almajai and Milner 2011, IEEE TASLP 19(6) (its [6]), not to the 2007 AVSP paper.
- Fix: Appendix: "Target reference list: no prior in the setting ([9], [10] correlation analyses; [26] articulatory model)." M06: "the group's estimator for visually derived Wiener filters (2007 [[5]]; the target cites the 2011 journal version)".

### 15. Minor: Steiner and Richmond 2009 excluded for the wrong reason
- Location: M06 audit excluded map: `isca-steiner09_interspeech`: "acoustic-to-articulatory inversion or analysis".
- Evidence: The paper resynthesizes a waveform from a gestural score fitted to EMA, with F0 from the original (Sec. 3, Fig. 3); the gesture identities come "from textual input and lexical lookup" (Sec. 2.1, "Gestural score generation"), and no listener test is run.
- Fix: reason "text-driven gestural score (text input)", consistent with finding 5. Count unchanged.

## Severity count

Major 4 (1-4), moderate 5 (5-9), minor 6 (10-15). Total 15.

## Effect on verdicts

- M06 standard: holds (continuous mapping 11 of 14 after finding 2; joint GMMs further supported by finding 8).
- M08 standard: holds, but the novelty statement goes: noise-only excitation for consonants was already used (finding 1), and the usual approach becomes a tie (finding 6).
- M12 behind: holds on corrected counts (4 of 7 earlier listener studies report spread), with Hueber 2010 named as the best comparable study and its oracle labels stated (finding 3).
- M05: standard, with the input novelty stated there (finding 7).

## Character budget

Net change of fixes 1, 3, 4, 5, 10, 11, 12 and 14 is about +60 characters; finding 5 (dropping the Hollenstein clause) and shortening "each configuration rests on 60 sentence presentations (inference)" to "60 presentations each (inference)" recover about 90. The body stays under 7,000.
