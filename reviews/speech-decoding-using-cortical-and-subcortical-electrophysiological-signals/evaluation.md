Evaluator: a language model separate from the writer

# Evaluation: speech-decoding-using-cortical-and-subcortical-electrophysiological-signals

Target: Wu et al., Front Neurosci 18:1345308 (2024); first public bioRxiv v1 2023-11-13 (doi:10.1101/2023.11.12.566678). Version check: the wiki source text is the journal article, and the bioRxiv v1 text is also present. Concurrent window: 2023-05-13 to 2024-05-13.

Checked and correct: all eight DOIs, titles, venues, volumes and years (checked against Crossref); 58.3%, 86.5%, 51.5/51.7%, chance 1/7, 1/8, 1/4, 407 characters, 290 contacts, 70-150 Hz, "325.82 ratio", 1,000 repeated splits, one cortical plus one subcortical channel, left-dominant (Wada) participants with only right-hemisphere contacts; the swapped chance levels in the v1 Abstract (12.5% place, 14.3% manner) are confirmed; the quotes from Soroush, Feng, Verwoert 2025, Verwoert 2022, Bush 2022 and the Tankus 2021 PubMed abstract (21 patients, 100%, chance 20%) all match their sources. Zhang 2024 is correctly labelled [concurrent] (bioRxiv 2024-03-18, about 4 months after the target). Liu 2023 (Sci Adv, 2023-06-07) is also concurrent, so "no shared measure" at first public holds. Lotte 2015 classifies only binary place features, which is not the same measure. The 8-of-12 arithmetic matches the members listed in the audit (the union of 5 contamination, 1 screen and 5 silent). Body from Verdict to Appendix is 6,871 characters. No banned wording appears before the Appendix or in the JSON. English only. `short` has no slot codes.

## Findings

1. **major. The "today" tone anchor is not like-for-like, and the 34.7-point gap is overstated.**
   Text: "today the best intracranial tone accuracy is 93% (chance 25%), from ECoG in five participants [[2]] [concurrent], 34.7 points higher on another signal and task<!--calc-->" (Verdict). The same claim appears in `standing.today`, and `short` has "trails today's 93% ECoG tone decoder".
   Evidence: In Zhang 2024 (Cell Reports, Results), 93% ± 3% is reached only "after introducing a language model" on 10 sentences with a 40-character vocabulary. Its tone decoder without the language model reaches "57% ± 12% … chance = 25%" on manually aligned signals, and 58% ± 9% on the sentence task. That is the same level as the target's 58.3%, which is per-syllable with no language model. A later, closer match exists: Science Advances 11(45), 2025, doi:10.1126/sciadv.adz9968 ("Real-time decoding of full-spectrum Chinese using brain-computer interface"). It reports per-syllable tone decoding over 394 syllables at a median of 69.1% (99% CI 66.0-71.6, chance 25%), from ECoG in one participant, with no language model in that figure. The concurrent same-group sEEG tone decoder (Feng 2023, ref [7], Fig. 3i) gives 50.60%, 52.75%, 41.19% and 38.48% across four participants. That is the closest same-signal figure, and the Verdict omits it.
   Fix: Make `today` the 69.1% per-syllable tone result ([later] 2025, ECoG, one participant, no language model). Say that Zhang's concurrent tone decoder is at 57-58% without a language model and reaches 93% only with sentence context and a language model. Add Feng 2023 at 38-53% per participant on sEEG [concurrent]. Restate the gap as about 11 points on per-syllable tone<!--calc-->, then update `short` and `standing`.

2. **major. The Verdict contradicts the M05 section and the Appendix on Soroush.**
   Text: "cortical against subcortical sEEG channels had been compared for speech detection [[4]]" (Verdict).
   Evidence: The review's own Usual-approach line and Appendix say Soroush compares "relative contact depth", and that "cortical against subcortical structures" has 0 of 12 priors. In Soroush (Results, Fig. 6), "subcortical" means deep or white-matter contacts grouped by relative depth, not thalamic or limbic nuclei. Quoting "in both cortical and subcortical areas" in the M05 body without saying this gives the same misreading.
   Fix: Change the Verdict to "relative contact depth (grey against white matter) had been compared for speech detection [4]". In the M05 body, add "by relative depth" after the Soroush quote.

3. **major. Tankus 2012 is misclassified in both topics.**
   Text: M12, "4 have none … The paper is with the 4", and the Appendix "neither 4". M05, Appendix "speech content from a subcortical structure 1 (Tankus 2021, subthalamic only)".
   Evidence: Tankus 2012 (Nat Commun 3:1015, Methods: Data analysis) "analysed 606 [units] that were not responsive during any auditory control". In those auditory controls, patients listened to another person uttering the vowels. That is an auditory-channel screen. The decoded population includes entorhinal (124), hippocampal (103), amygdala (92) and parahippocampal (64) units, structures the target itself designates "subcortical". These units decode produced vowels at 93% (chance 20%; Results, Fig. 3).
   Fix: M12 counts become auditory-channel screen 2, either control 9 of 12, neither 3<!--calc-->. The verdict stays behind and is stronger. M05 counts become speech content from structures the target calls subcortical 2 (Tankus 2012 pooled with cortex, Tankus 2021). Cite Tankus 2012 as a read prior in the M05 body; at present the M05 verdict leans on Tankus 2021, which was read only at the abstract.

4. **minor. Bush 2022 does not by itself "undo" the thalamic-tone conclusion.**
   Text: "It undoes a named conclusion: that 'thalamic neural signals are best for tone prediction' (§Discussion) is not separated from voice pitch reaching the contacts", and in the Verdict "voice pitch is known to leak into subthalamic and cortical recordings".
   Evidence: Bush 2022 recorded intraoperatively during DBS surgery and traced the artifact to vibration of the stereotactic frame, cables and connectors (Results, vibration sensor). The target used chronic epilepsy-monitoring sEEG with no frame. In ten chronic sEEG participants, Verwoert 2022 found no contamination. Transferring the artifact to the target's thalamic contacts is an inference, and the sentence should be worded as one. What does hold is narrower. The best feature band (70-150 Hz) overlaps a typical F0, tones are pitch contours, and no control is reported, so the neural origin of the thalamic advantage is untested. The 8-of-12 count includes Meng 2021, which was classified from its title only; say so in the Appendix.
   Fix: Change "voice pitch is known to leak" to "voice pitch has been shown to leak into intraoperative DBS and cortical recordings [5]". Keep the M12 section, but phrase the consequence as "the thalamic advantage is not shown to be neural". Optionally add Roussel et al. 2020 (J Neural Eng 17:056028), which shows acoustic contamination in chronic clinical intracranial recordings, as the better-matched evidence.

5. **minor. The Abstract-against-legend inconsistency is real, but stated without the Results sentence.**
   Text: the first bullet of "Where the claims outrun the evidence".
   Evidence: Both quotes are exact: the Abstract and the Fig. 4 legend (E,F) and (A,B). However, Results says thalamic signals "profoundly improved classification results when combined with" the temporal gyri. This supports a narrower reading of the Abstract, namely better than the cortical channel alone. The contradiction is only with "highest" taken overall, and the bioRxiv v1 Abstract has the same wording.
   Fix: Add one clause: "Results supports only an improvement over the cortical channel alone".

6. **minor. A limit is credited to the authors that they do not state.**
   Text: "…and one cortical plus one subcortical channel in the combined analysis (§Results); the authors state these limits (§Discussion)".
   Evidence: The limitations paragraph in the Discussion names two participants, the right-hemisphere focus and epilepsy. It does not name the single-channel pairing.
   Fix: Change to "the authors state the first two limits (§Discussion)".

7. **minor. A stale member label in this review's M12 audit key.**
   Text: `prior_tally_speech-decoding-…` members, "D09 Verwoert 2022 (same participants P01-P10 as the target)".
   Evidence: The label was carried over from the Verwoert 2025 target. Wu et al. recorded two Mandarin-speaking patients in Hangzhou.
   Fix: Delete the parenthetical in this review's key only.

8. **minor. The Appendix tone-term statement has a date gap.**
   Text: "none dated before 2023 is an intracranial tone decoder of produced speech".
   Evidence: The prior cutoff is 2023-05, so records from 2023-01 to 2023-04 are not covered by this sentence.
   Fix: Change to "none first public before 2023-05".

3 major, 5 minor (8 findings).
