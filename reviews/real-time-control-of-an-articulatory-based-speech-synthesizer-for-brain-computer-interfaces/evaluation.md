# Evaluator: a language model separate from the writer

Target: Bocquelet et al., "Real-Time Control of an Articulatory-Based Speech Synthesizer for Brain Computer Interfaces", PLoS Comput Biol 12(11): e1005119, 2016.
Review evaluated: real-time-control-of-an-articulatory-based-speech-synthesizer-for-brain-computer-interfaces.md (identical to draft-before-evaluation/review.md).
Sources checked: wiki source text of the target (papers/doi-10.1371-journal.pcbi.1005119/source/sc_text.txt, PLOS version of record, sha256 6ca3f409...; this is the target article itself, so the version check passes), the source texts of isca-bocquelet15_interspeech, isca-bocquelet14_interspeech, isca-berry14_interspeech, isca-aryal15_interspeech, arxiv-2209.06337, doi-10.1016-j.rlfa.2018.07.004, doi-10.1038-s41586-019-1119-1, doi-10.1038-s41586-025-09127-3, arxiv-2409.00986, doi-10.1016-j.csl.2015.09.008, isca-gonzalez14_interspeech, isca-nitta10_interspeech, and the four topic audit files.

Note: /mnt/project-files/automation/evaluator-brief.md does not exist; the evaluation follows rules.txt.

## Verified correct

- 86% for 7 vowels (93/76/85/88), 49% for 7 voiced consonants (52/49/48/48), chance 14% (1/7), offline 99% and 61% on the same subsets, 12 listeners (Results, closed-loop intelligibility; Fig 11A).
- 96% (Pitch_27) and 92% (Pitch_14) word accuracy on 30 offline sentences, original pitch (Results; Fig 8; Methods, Evaluation protocol). Authors credit closed vocabulary and syntax (Discussion): correct attribution.
- 34 phone classes in the corpus (Methods; Fig 3A); 7 vowels + 7 consonants tested, so "14 of 34 (inference)" is sound.
- 50 calibration sentences, 40 train / 10 test, frame-by-frame linear map, no past frames (Methods, Articulatory-to-articulatory mapping). 2.5 mm ± 1.5 mm (Results text cites Fig 9C; the Discussion cites 9B, an author slip). P = 0.002 vowels, P = 0.262 VCVs.
- 4 past frames, 25 mel-cepstra, MLSA, Max/MSP, delay under 30 ms (audio chain), 9 coils offline / 6 in real time, four speakers of whom three new.
- Relative drops 13% (99 to 86) and 20% (61 to 49) are arithmetically right.
- 2015 pilot: absent from the target's 64-item reference list (checked in full; the list cites the group's 2014 Interspeech paper as [35] but not the 2015 paper). Pilot description correct: DNN to 25 mel-cepstra, MLSA with white-noise excitation, Max/MSP, one speaker across two sessions, 10 past frames, NN calibration from 50 sentences, 56.8% real-time vs 78.8% offline listener identification (Table 2). DOI 10.21437/Interspeech.2015-520, pp. 2405-2409 confirmed on the PDF text.
- Berry et al. 2014: 4 typically-functioning + 4 dysarthric (TBI) speakers, /e/ and /o/, real-time EMA-driven synthesizer, speaker-specific calibration of a speaker-independent transform; DOI 2014-378, pp. 1588-1592 confirmed. Not cited by the target.
- Aryal and Gutierrez-Osuna 2015: DOI 10.21437/Interspeech.2015-145 is correct (printed on page 3385 and resolves to aryal15_interspeech). The wiki's own registration and manifest for isca-aryal15_interspeech record 2015-315, which is wrong; that is a wiki metadata error, not a review error. Procrustes cross-speaker transforms, offline evaluation: correct.
- Guenther 2009: intracortical, formant vowels, closed loop, one participant: correct.
- Wu 2022: 18.5% WER from 70 listeners' transcriptions, MNGU0 single speaker, offline: correct. DOI 2022-10892 resolves to wu22i_interspeech.
- Anumanchipalli 2019: direct ECoG-to-acoustics decoder offset by 0.54 dB MCD (full data, P1), offline: correct.
- Wairagkar 2025: 43.75% median WER, open transcription: correct.
- All other DOIs resolve or match source text. No Japanese, model names, process notes or disclaimers in the review body, compact.md or claims.md.
- 16-study prior population: the list is plausible. A scan of wiki titles up to 2016 found no in-setting study missing. Exclusions checked: Hueber and Bailly 2016 is ultrasound/video, Gonzalez 2014 PMA is phonetic analysis, Nitta 2010/2011 are model-generated articulatory features. The DNN 4/16 set (Bocquelet 2014, Aryal 2015, Aryal CSL, Bocquelet 2015) is confirmed. Calibration 3/16 (Berry, Aryal, pilot) is confirmed by reading. 14/16 vocoder, 10/16 listener test and 4/16 forced choice are pattern-match upper bounds and are labelled so. My keyword re-scan is consistent with them but cannot confirm them exactly.

## Findings

1. **Medium: "3 of 29 prior keys" uses a contaminated denominator (M06 closed loop).** The 29 prior keys of the causal-synthesis table include a review (Brumberg and Guenther 2010, doi-10.1586-erd.10.34), talking heads (Theobald 2007, Wu 2006, Toutios 2011, Ding 2015), MRI and ultrasound visualisation, inversion (Potard 2009) and duplicate reports of the Guenther system. This breaks the population rule (decoders/systems only, reports of one experiment merged). Either give the count without the 29 denominator, recount the decoders only, or use the single setting definition (2 of 16 closed loops in point-tracking articulography, already in the Appendix) and justify the all-signal boundary used for novelty.

2. **Medium: priors cited by the target but missing from the ledger are not named.** The Appendix names only Toda 2008. The reference list also contains:
   - Cler, Nieto-Castanon, Guenther and Stepp 2014 [62], surface-EMG real-time control of a speech synthesizer, a closed loop that meets the causal-closed-loop inclusion rule;
   - Kello and Plaut 2004 [32], a neural-network articulatory-to-acoustic forward mapping trained on recorded articulatory parameters, a likely in-setting prior for M06 mapping.

   Both are absent from the wiki. Name them in the Appendix, described through the target's citation and labelled.

3. **Medium: same-group prior Bocquelet et al. 2014 (target ref [35]) is not reported as a same-group prior.** It is in the 16-study population and in the M06 DNN 4/16 set. It is the source of the DNN EMA-to-mel-cepstra/MLSA mapping, of the noise-robustness result the target leans on ("This confirms our previous results ... [35]", Discussion), and of an earlier forced-choice VCV listening test. The review names only the 2015 pilot as the group's prior. Add the 2014 paper as a distinct earlier design for M06 and M12.

4. **Medium: "keeps that protocol" overstates continuity with the pilot (M03).** The pilot calibrated one speaker across sessions after a sensor-set change, and the pilot itself says "the calibration was made on modal speech" (Sec. 3.4). The target calibrates new speakers under silent articulation. The pilot does not report a 40/10 split. Separately, the pilot's calibration is cross-session, so "lets new speakers drive" has no same-group precedent. The cross-speaker precedents are Aryal (offline, linear Procrustes) and Berry (real time, speaker-specific). State these differences.

5. **Medium: the offline-versus-closed-loop comparison carries unstated confounds.** The offline 99%/61% came from listeners choosing among 10 vowels and 16 consonants (chance 10%/6%), with 27 articulatory parameters (the offline fixed-pitch condition is FixedPitch_27). The closed loop used 14 parameters and a 7-way choice. "Against 99% and 61% offline on the same items" (Verdict) and the bullet saying the drop "mixes silent articulation and calibration error" should add the parameter count and the response-set size. The larger offline response set makes the offline score harder, so the true drop is likely larger.

6. **Medium: the Gonzalez and Green 2018 state-of-the-art line lacks its deciding conditions.** About 75% words correct is from 21 raters transcribing 9 samples each of speech synthesised from PMA recorded while subjects read aloud (overt). It is speaker-dependent, with a best subject at 92%. The paper does not say the scored samples came from the phone app in closed loop. Pairing the "<50 ms" app delay with the 75% in one clause implies a real-time intelligibility result. Separate them and state "overt speech, listener transcription, real-time status of the scored samples not stated".

7. **Low to medium: the free-control bullet is partly mis-framed.** Methods gives "at least 20 minutes" of adaptation before testing and "about 10 minutes of free control" between each of three repetitions. The Discussion's "about 20 minutes ... between the two productions of test items" can be 2 x 10 minutes. The real inconsistency is "two productions" (Discussion) against three repetitions (Methods). Rephrase. The "no per-repetition data" point stands.

8. **Low: "As in its pilot [2], 12 listeners pick ..." reads as if the pilot also had 12 listeners.** The pilot had 10 listeners, 10 vowels and 12 consonant categories (voicing pairs pooled). The writer's own claims row 16 quotes "Ten subjects". Reword.

9. **Low: an author caveat is presented as a finding.** The Verdict sentence that EMA calibration-error tolerance "does not test cortical decoding of articulators" restates the authors' own Discussion ("This hypothesis will need to be tested in future BCI experiment and compared to a direct decoding ..."). Credit it with its location in the Verdict, as the claims bullet already does.

10. **Low: the verdict reasoning is not spelled out.**
    - M06 closed loop has repetition across four subjects. The review should say why "ahead" fails: the protocol is precedented by the pilot (closed loop, silent articulation, DNN-MLSA) and Berry (multi-speaker real-time EMA control), and the addition is scope (more speakers, consonants), not a new protocol.
    - M03's stated usual approach is "no calibration" (13/16) while the verdict is "standard". Say that "standard" rests on the precedents (pilot, Aryal, Berry), not on matching the usual design.

    I find the verdicts themselves (M03, M06, M12 standard) defensible. The handling of the "first" claim is fair: Berry's speakers produced only two vowels, Guenther's participant produced vowels, and the pilot had one speaker. The narrow claim (different speakers, intelligible consonants) survives. The "some sentences" part rests on unreported conversations, which the review notes.

11. **Low: the "first" claim is paraphrased, not quoted in full.** Quote it once in full: "To our knowledge these results are the first indication that an intelligible articulatory-based speech synthesizer can be controlled in real-time by different speakers to produce not only vowels, but also intelligible consonants and some sentences" (Discussion).

12. **Low: the M03 state-of-the-art figure is not the best adapted result.** Yeo et al. report 40.9% for their parameter-efficient method with about 45 minutes of adaptation data, "marginally higher" than full fine-tuning at 39.6%. "Best adapted result" should become "the proposed adaptation", with the adaptation-data condition stated.

## Outside the review

- The wiki registration and manifest for isca-aryal15_interspeech carry DOI 10.21437/Interspeech.2015-315. The paper prints 10.21437/Interspeech.2015-145, which the review uses correctly.
