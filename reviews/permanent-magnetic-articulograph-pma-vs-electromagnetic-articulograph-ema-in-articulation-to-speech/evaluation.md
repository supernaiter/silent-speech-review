Evaluator: a language model separate from the writer

# Evaluation: Cao et al. 2019, PMA vs EMA in articulation-to-speech synthesis (SLPAT 2019, doi:10.18653/v1/W19-1703)

Sources checked: target text (wiki papers/doi-10.18653-v1-w19-1703/source/text.txt, ACL Anthology published PDF, sha256 daf3a940..., matches the reviewed version); Gonzalez et al. 2017 TASLP (taslp_text.txt, author manuscript); Gonzalez et al. 2017 Interspeech (isca-gonzalez17_interspeech); Cao et al. 2018 Interspeech (ISCA archive PDF cao18b, fetched for this check); Lobato Martín et al. 2024 (iber24-pma2speech); Wu et al. 2022 (arxiv-2209.06337); Cao et al. 2023 MagTrack, JSLHR (doi-10.1044-2023_jslhr-22-00319); Cao, Wisler and Wang 2022 (doi-10.3390-s22166056); Gonzalez et al. 2014 Interspeech; DOIs resolved through doi.org and Crossref.

Verified without finding: 7.83 / 7.88 / 7.74 / 6.87 dB (Fig. 5); 0.87 dB and 0.14 dB differences; p < 0.85, p < 0.01, three-way ANOVA (§4.1, §4.2); 96,000 Hz, 22,050 Hz, 48 kHz (§2.3); learning rates 0.008 / 0.005 (§3.1); 110/10/12 split (§3.2); headset anchored (§2.1); listening test omitted for low intelligibility (§3.2); Cao 2018 position 4.895 dB and orientation O[xyz] 5.19 dB on mngu0, one speaker (Table 2); Gonzalez 2017 TASLP 74.81% words correct (RNN, whispered excitation, Table II, 21 listeners); Gonzalez 2016 68%; Taguchi 2018 30.1%; Gonzalez and Green 2018 about 75%; Wu 2022 18.5% human-transcription WER (Table 3); Lobato 2024 9.41-12.4 dB; all nine DOIs match their titles, venues and years. No linkedin.txt in the work dir, which is correct for a non-arXiv workshop paper. "Ahead" for the first two-tracker synthesis comparison survives the counterexample hunt: no earlier synthesiser in the population (Gonzalez/Cheah/Gilbert PMA line, Cao 2018, Bocquelet, Taguchi, Aryal, Liu, Tobing, Toutios) runs two tracking devices through one mapping; Gonzalez 2017 Interspeech compares PMA with oracle phone/senone labels (Table 3), not two sensors; Gonzalez 2014 is a phonetic-classification study, not a synthesiser. The authors' own claim (§1) agrees.

## Findings

1. **Major. Missed later same-group PMA-versus-EMA comparison; "no later study" is wrong.**
   Text at fault: "**State of the art:** No later study compares the two trackers (Appendix)." (M05); also What the field needs next item 1, "the same speakers wearing both devices in one session, as the authors plan (§4.2)".
   Evidence: Cao, Ravi, Sebkhi, Bhavsar, Inan, Xu, Wang, "MagTrack: A Wearable Tongue Motion Tracking System for Silent Speech Interfaces", JSLHR 2023, doi:10.1044/2023_JSLHR-22-00319 (in the collection) compares the group's wearable magnetic tracker with the NDI Wave on the same subject and the same stimuli: "The commercial electromagnetic articulograph achieved 64.53% from the same subject (66.73% using MagTrack data)" (Abstract), concluding "MagTrack showed comparable results with the commercial electromagnetic articulograph when using the same localized information. Adding raw magnetic signals would improve the performance of MagTrack." It is a recognition study (phoneme error rate), so "none has followed" in the Verdict holds for synthesis only, but the unqualified M05 line is false. It is also the strongest later evidence for the review's own position: once the speaker is held fixed, the tracker gap shrinks to about 2 points PER, and the raw field adds information in recognition, as in Kim et al. 2018. The absence check missed it because its PMA-plus-EMA pattern needs the words "PMA"/"permanent magnet", while MagTrack calls itself a "wearable electromagnetic articulograph".
   Fix: rewrite the M05 State-of-the-art line to "No later synthesiser compares the two trackers; the only later tracker comparison is the group's own same-subject recognition test, where the wearable magnetic tracker came within 2.2 points of the Wave (66.73% versus 64.53% PER) [later]" <!--calc--> and cite MagTrack 2023 as [later]. Use it in the M12 section as support for the speaker confound, and reword next-step 1 to "a same-speaker synthesis comparison, which the group has so far run only for recognition with one speaker". Add "wearable electromagnetic articulograph" / "MagTrack" to the absence-check synonyms in the Appendix.

2. **Major. Standing and state of the art omit the stronger earlier PMA synthesis result and call the weakest later one the state of the art.**
   Text at fault: Verdict, "(the nearest, 4.895 dB from six EMA coils on one speaker [[2]], uses another corpus); none has followed, and the latest PMA synthesiser reports 9.41 to 12.4 dB on other data [[3]] [later]"; M05 "**State of the art:** ... PMA, 2024: 9.41 to 12.4 dB MCD on another database [[3]]"; verdict.json standing.basis/today.
   Evidence: the review gives a cross-corpus EMA number as the nearest earlier value for the EMA arm but none for the PMA arm, although earlier PMA synthesisers report MCD: Gonzalez et al. 2017 Interspeech Table 3, "PMA 5.56" dB (RNN, phonetically rich corpus, several magnets); Gonzalez et al. 2017 TASLP Fig. 4a puts the RNN near 5.5 dB on six speakers. The target's best PMA input (7.74 dB, one tracer) is about 2.2 dB worse than that <!--calc-->, which the authors themselves anticipate (§4.2: multi-point PMA systems "have achieved high performance"). Lobato 2024 is the latest PMA synthesiser, not the best; "State of the art" must name the best result in the declared setting, not the most recent. MCD definitions and corpora differ in all of these, so none is like-for-like.
   Fix: in the Verdict add the PMA counterpart: "earlier multi-magnet PMA synthesisers reached about 5.5 dB on another corpus [Gonzalez 2017 Interspeech]". In the M05 State-of-the-art line replace "PMA, 2024: 9.41 to 12.4 dB" with the best PMA result or say "the most recent PMA synthesiser, 2024, reports 9.41 to 12.4 dB; no later PMA result beats the 2017 multi-magnet figures", and add one clause that MCD values across corpora and MCD formulas are not comparable. Update verdict.json standing.basis/today to match. "First of its kind" can stay.

3. **Major. M08 "not reported" is the wrong verdict; the paper states the output, and it omits excitation prediction.**
   Text at fault: M08 row "60-dim mel-cepstra; excitation and waveform unstated | ... | not reported"; slots.json M08 note "F0 and aperiodicity source not given".
   Evidence: §3.1 states the output exactly: "The output dimension is 180 (60-dim. MCCs + Δ + ΔΔ)". So the model predicts no F0, aperiodicity or voicing; the paper does report that much. Earlier articulography synthesisers predict the full vocoder parameter set: the group's own Cao et al. 2018 predicts MGCs, BAPs, log-F0 and V/UV (Sec. 3.1, Table 2); Gonzalez et al. 2016 and 2017 predict MFCC, 5-band aperiodicity, F0 and voicing (TASLP Fig. 4); Taguchi and Kaburagi 2018 likewise. The authors concede BAP, F0-RMSE and V/UV are needed (§4.2). What is unreported is only where excitation came from for the audio samples of §3.2.
   Fix: M08 verdict `behind` (spectral envelope only, against at least three earlier synthesisers that predict excitation, best read Gonzalez 2017 TASLP), keep "excitation source for the listened samples unstated" as a sub-note, and change the "claims outrun" bullet to say the model predicts no excitation (§3.1), not that the path is unstated.

4. **Minor. "The first two conceded" misattributes the sampling-rate confound to the authors.**
   Text at fault: Verdict, "different speakers and teams, audio at 96 kHz versus 22,050 Hz, and different learning rates (§2.3, §3.1), the first two conceded by the authors (§4.2)".
   Evidence: §4.2 concedes different subjects and different teams/laboratories only; the sampling-rate difference is stated in §2.3 but never discussed as a confound.
   Fix: "the speaker and laboratory difference conceded by the authors (§4.2)".

5. **Minor. An inference is presented as fact and hidden behind the arithmetic marker.**
   Text at fault: "so its 60 mel-cepstra describe spectra empty above about 11 kHz, while PMA audio keeps content to 24 kHz (§2.3); an empty band is easy to predict and favours EMA whatever the tracker<!--calc-->."
   Evidence: 11,025 Hz is arithmetic; "keeps content to 24 kHz" assumes the PMA microphone chain had bandwidth up to 24 kHz, and "favours EMA" is the reviewer's reasoning, untested in the paper; extra.json itself records it as "the reviewer's inference". The calc marker is for arithmetic, not for reasoning.
   Fix: "an empty band is likely easier to predict and would favour EMA independently of the tracker; the paper reports no band-limited control".

6. **Minor. Tension between "ahead by design" and the review's own verdict that the device contrast fails.**
   Text at fault: M05 "Verdict: ahead, by design, with 10 speakers per device; the device ranking fails under M12." and slots.json M05 note "First two-device and raw-versus-position comparison".
   Evidence: the between-group design (different speakers, laboratories, sampling rates) is what makes the ranking fail; crediting the same design as "ahead" without saying which part earns it reads as contradictory. The raw-versus-position comparison is within speaker and valid, but the same group had already run it for recognition (Kim et al. 2018, as reported in §4.1), so it is a first only for synthesis.
   Fix: "Verdict: ahead as a first demonstration: the first synthesis comparison of two trackers and of raw field against position; only the within-speaker raw-versus-position result is interpretable."

7. **Minor. M12 usual approach has no count.**
   Text at fault: "**Usual approach:** ... earlier synthesisers are scored by listeners" and table "Listener test of the output" with no count.
   Evidence: of the 26 prior studies, several report only objective measures (Kaburagi 1998, Steiner 2009, Felps 2010, Hofe 2011, Toutios 2012, Berry 2014 and the 2017 JASA study doi:10.1121/1.4978364 have no listener-test wording in the main text); listener tests are common, not universal. The `behind` rule itself is met (four earlier listener-tested synthesisers, best read Gonzalez 2017 TASLP), but "usual" needs a denominator.
   Fix: give "listener test in N of 26" from the dated population, or reword to "the strongest earlier synthesisers are scored by listeners".

8. **Minor. The M12 state-of-the-art cell is not same-task, same-condition.**
   Text at fault: table M12 "18.5% listener WER, EMA, one speaker [[6]]".
   Evidence: Wu 2022 is EMA-only on mngu0 (one speaker, full coil set), not a PMA-versus-EMA contrast or a tongue-tip-only input. The format rule allows SOTA cells only for the same task and condition.
   Fix: "–" in the table; keep Wu 2022 in the prose as context.

9. **Minor. Table rendering duplicates the count.**
   Text at fault: M05 row "One device, no sensing comparison (25 of 26) (25)".
   Fix: set the slots.json field to "One device, no sensing comparison" so the renderer appends "(25 of 26)" once, or drop the count from the field text.

10. **Minor. Body length over the cap.**
    Evidence: from "## Verdict" to "## Appendix" the body is about 7,100 characters (about 7,040 without the calc markers), above the 7,000 limit.
    Fix: trim the M12 section (the usual-approach list of four listener scores can shrink to two) or the last two "claims outrun" bullets.

11. **Minor. Process wording in JSON and Appendix.**
    Text at fault: extra.json/<slug>.json verification_status.open_items "is reported through the target's Sec. 4.1; bibliographic data from the DOI record", "counted in the dated population as one PMA device, through the target's citation"; Appendix "25 of 26 (confirmed)", "the missed seed"; reference 7 "reported through the target's Sec. 4.1".
    Evidence: these are process notes or tier labels (close to the banned "described through"); "seed" and "(confirmed)" are pipeline vocabulary.
    Fix: drop the two open_items about provenance; write "25 of 26" and "the missed known item"; reference 7: "Prior, PMA recognition; cited in §4.1 of the target."

12. **Minor. Questions for the authors miss the excitation path.**
    Fix: add "Where did F0 and aperiodicity come from when the synthesised samples of §3.2 were generated: the original recordings or a constant?"

Count: 12 findings, 3 major (1, 2, 3), 9 minor.
