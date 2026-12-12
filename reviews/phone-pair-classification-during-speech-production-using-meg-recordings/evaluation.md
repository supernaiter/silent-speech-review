Evaluator: a language model separate from the writer

# Evaluation: Phone Pair Classification During Speech Production Using MEG Recordings (iber24-megphone)

Sources checked: target text (wiki iber24-megphone, ISCA archive PDF, IberSPEECH 2024, online 2024-11-11); arXiv 2505.15355 v1 (wiki copy, 21 May 2025); Voigtlaender 2023 (PMC copy); Dash 2020 Interspeech; Sato 2024 bioRxiv (bioRxiv API: v1 2024-05-09, v2 2024-05-27); Inoue 2026; Sharon et al. 2020 IEEE Access (publisher-author PDF); Crossref records of all DOIs; arXiv API author query for "de Zuazo".

Confirmed without finding:
- arXiv 2505.15355 is a separate paper, not a version of the target. It cites the target as its ref. [13] ("Building upon our previous preliminary work [13]"), goes from 10 to 15 phones, drops one participant (17 of 18), and adds neural decoders and a band analysis. It is published as Computer Speech & Language 99, 101939 (2026); the DOI matches in Crossref.
- No arXiv version of the target exists. The arXiv author query returns four de Zuazo entries: 2505.15355, 2512.01443 (MEGConformer), a Whisper-LM paper and a 2026 MEG-to-MEG transfer paper. None is the IberSPEECH paper, so leaving out a preprint link is correct.
- Every DOI matches its title, venue and year: CSL 2026, JNE 2026, Frontiers 2024, Interspeech 2020, Sci Data 2023, PNAS 2023, IberSPEECH 2024. The Sato bioRxiv DOI is confirmed by the bioRxiv API.
- Arithmetic is correct: 76.3−51.2 = 25.1; 76.3−75.2 = 1.1; 76.3−72.2 = 4.1; 76.3−75.7 = 0.6. W = 2.1·10^6 needs n(n+1)/2 ≥ 2.1·10^6, so n ≥ about 2,050; 18 participants × 45 pairs × 5 folds gives 4,050. Every quote checked matches the target text.
- Standing "no shared measure" holds. No earlier decoder reports pairwise phone accuracy from read-aloud MEG. Voigtlaender 2023 (two vowels, /u/ vs /ə/, decoded before speech onset) is a fair choice of nearest MEG prior, and the review states that it uses a different measure.
- M06 standard holds. Dash 2020 did rank seven decoders (NB, KNN, DT, ensembles, SVM, LDA, ANN) on articulated and imagined MEG phrases. The classical-only choice is a minority design (6 of 20), not a new one, so `standard` is right.
- The `short` line has no slot codes. There is no pipeline vocabulary before the Appendix. The body is 6,988 characters, within 2,500-7,000.

## Findings

1. **Severity: major. The M12 section names a conclusion that the missing control does not undo.**
   - Text at fault (Verdict): "Without that control, the conclusion that the results "confirm the presence of phonetic information" in MEG, and the attribution of the lead over listening to motor planning, do not follow."
   - Evidence: The target's sentence is "These findings show the utility of MEG signals in enhancing BCIs for speech production and confirm the presence of phonetic information in them" (Sec. 4), where "them" means the MEG signals. Phonetic information carried by myographic or movement fields would still be "in" the MEG signals, so the quoted clause survives without a control. Two claims do fall:
     - the BCI-utility claim in the same sentence, because a user who cannot articulate produces no articulator artefact;
     - the neural reading.
   - The motor-planning attribution is hedged in the paper ("may be attributed to"), so calling it a conclusion overstates what the authors wrote.
   - Fix: retarget the sentence. For example: "Without that control, the claim that the results show 'the utility of MEG signals in enhancing BCIs for speech production' (Sec. 4) does not follow, and the suggestion that the lead over listening comes from motor planning stays untested." Apply the same change to verdict.json `position`.

2. **Severity: major. The M06 band paragraph and the M06 next experiment contradict later evidence on these same recordings and weaken the M12 case.**
   - Text at fault: "The kept band avoids the broadband movement noise that an MEG movement-tracking study placed above 50 Hz [[5]], but also drops the high gamma range that decoded spoken MEG phrases best [[4]]." Also, under What the field needs next: "M06: band-power features above 31 Hz on the same pairs, to test whether the ranking survives the band [4] found most informative."
   - Evidence, part 1: the later paper [3] already ran this band test on the same recordings with the Elastic Net. Delta alone gives 71.56%, which is "96.7% of the maximum accuracy", and Theta gives 70.72%. Gamma (32-100 Hz) and High-Gamma (60-300 Hz) are near chance, about 50% (Sec. 3, Fig. 4; Conclusions: "higher-frequency bands (Gamma and High-Gamma) produced accuracies near chance level").
   - Evidence, part 2: Dash 2020's best bands for articulation (61-119 Hz and 121-250 Hz) are the ranges where facial EMG dominates during overt speech, so that result is not a clean neural benchmark. Slow articulator and jaw movement artefacts fall inside the 0.2-31 Hz band that was kept, which is exactly where [3] finds nearly all the accuracy. The sentence therefore suggests that the filtering mitigates contamination when the later data point the other way.
   - Fix:
     - Replace the sentence with one stating that the kept 0.2-31 Hz band does not exclude slow movement artefacts, and that on these recordings delta alone carries 96.7% of the accuracy while gamma and high gamma are at chance [3] (later). Move this to M12, where it strengthens `behind`.
     - Drop the M06 next-experiment bullet or replace it. A suitable replacement is a band-limited decoder run on an EMG or articulography reference channel.

3. **Severity: minor. The reference labels contradict the body and each other (window convention).**
   - Text at fault: ref. 3 "Later; same group and recordings ... [concurrent]"; ref. 6 "Prior (2024-05-09); ... [concurrent]".
   - Evidence: the target was first public on 2024-11-11. Under the month window the review declares (prior before 2024-05; concurrent 2024-05 to 2025-05), both papers are [concurrent]: arXiv 2505.15355 v1 is 2025-05-21 and Sato v1 is 2024-05-09. The prose words "Later" and "Prior" contradict those labels.
   - Note on sensitivity: with an exact-date window of ±6 months (2024-05-11 to 2025-05-11), Sato falls 2 days before the window and is prior, and 2505.15355 falls 10 days after it and is later. If the project switches to exact dates, Sato enters the population as a sixth contamination control. That would give the review a read prior holding exactly the control at issue: a decoder trained on EOG and lip EMG alone.
   - Fix: change the prose to "Concurrent; ..." in both entries, keep the month-window labels, and give the 2024-05-09 date in the Appendix exclusion line.

4. **Severity: minor. The `behind` count mixes in controls that cannot apply to this task, and one recommended control repeats the same problem.**
   - Text at fault: "5 of 21 classified earlier decoders control for muscle or movement contamination". The 5 are three "window before articulation" designs (Voigtlaender 2023, Brumberg 2015 readiness, pmc-10628367), one EMG-only decoder (Li 2023) and one tracking test (Anastasopoulou 2024). Also: "the same phone pairs decoded from a window that ends at phone onset".
   - Evidence: in continuous read-aloud speech, the window before each phone onset contains the articulation of the preceding phones, plus anticipatory coarticulation. A pre-onset window is a control only for isolated, cued productions such as Voigtlaender's. For this task the transferable controls are a reference-channel decoder and articulator tracking. Only 2 of the 21 classified decoders hold one, which falls short of the 3-work rule unless Sato counts as prior (see finding 3). The verdict still stands, because the target itself concedes the alternative and the band evidence in finding 2 supports it. The count should be stated honestly all the same.
   - Fix:
     - State in M12 that the pre-onset-window designs are counted as controls for isolated productions, and that the controls transferable to continuous speech are [5], Li 2023 and Sato 2024.
     - Change the next-experiment bullet to: "phone pairs decoded from an EMG, EOG or articulography reference channel alone, and EEG/MEG orthogonalized against it, as in [6] and [7]".

5. **Severity: minor. "Same recordings" and "level" overstate how comparable the later result is.**
   - Text at fault: Verdict "today the same group's 15-phone extension on the same recordings is level at 76.6%"; M06 state-of-the-art cell "same recordings, 15 phones".
   - Evidence: 2505.15355 Sec. 2.1 says "One participant was later excluded ... the present work considers data from 17 participants". It also uses a different phone set, 15 phones with at least 50 instances each.
   - Fix: write "on 17 of the same 18 participants, over pairs of 15 phones, 76.6%". Replace "level" with "a similar value on a larger phone set".

6. **Severity: minor. A prior production-versus-audition study in continuous speech is missing.**
   - Evidence: Sharon, Narayanan, Sur and Murthy, "Neural Speech Decoding During Audition, Imagination and Production", IEEE Access 8 (2020) 149714-149729, doi:10.1109/ACCESS.2020.3016756. It decodes syllable-like units from continuous-speech EEG in all three phases across 30 subjects, with ICA correction of EMG artefacts. The target does not cite it and it is not in the collection.
   - The measure differs (multi-class units scored as 1−unit error rate), so the standing is unchanged. It is, however, an earlier non-invasive study of the same production-versus-perception contrast that the target frames as underexplored ("speech production is a modality much less explored").
   - Fix: add it as a prior in the M12 section, or in the Appendix as a cited-by-us decoder not in the collection, left unclassified. Do not compare its numbers with 76.3%.

7. **Severity: minor. The ablation critique misses two checkable points.**
   - Text at fault: "dropping the wavelet step costs 1.1 points ... not the stated '2%'".
   - Evidence:
     - Sec. 3.2 reports W statistics for the magnetometer, magnetometer-plus-gradiometer, L2 and decimation changes and for the beta filter, but none for removing the wavelets. The paper still says "the statistical significance of all modifications".
     - "No decim." costs 1.2 points<!--calc-->, more than the 1.1 for wavelets, so "followed by wavelets" also has the order wrong.
   - Fix: add these two facts to the Wilcoxon bullet in "Where the claims outrun the evidence".

8. **Severity: minor. The body sits at the length cap.**
   - Evidence: the body is 6,988 characters, and the format says the 7,000 cap is not a target.
   - Fix: when applying findings 2 and 4, trim at least as much as is added. The M06 paragraph after the band sentence and the second half of the listening paragraph are candidates.

Count: 8 findings (2 major, 6 minor).
