Evaluator: a language model separate from the writer

Evaluation of `continuous-and-discrete-decoding-of-overt-speech-with-scalp-electroencephalography-eeg.md` (2026-12-11).
Target source checked: wiki `papers/doi-10.1088-1741-2552-ad8d0a/source/sc_text.txt` (bioRxiv 10.1101/2024.05.23.595510 v1, the only bioRxiv version per api.biorxiv.org). The journal full text could not be reached. Its abstract (OpenAlex) and Crossref record (JNE 22(2) 026017, VoR 2025-03-14) were checked.
Comparators checked: wiki texts of arXiv 1908.05743, arXiv 2510.27247, NeuroTalk, Clayton 2020, Csapó 2023, Bhadra 2023; arXiv versions of Krishna et al. ICASSP 2020 (arXiv 2002.12756v2) and NER 2021 (arXiv 2004.04731v2); arXiv API search of Krishna's EEG papers; Crossref for every DOI.

## What holds

- All target numbers check against v1: Table 4 (25.91, 25.98, 26.85, 26.73, 28.37; per-cell min 22.14, max 30.91), Table 1 (11.32 / 11.44 / 12.24 against 12.69), Sec. 4.2.2 ("up to 99%"), Sec. 4.2.3 (15.9% to 18.5%, chance 2.8%), Sec. 3.9 (25 MFCCs, centred 0.3 s window, MCD with no 10/ln10 factor), Sec. 4.2.6 (5.5 to 7.1 intracranial comparison). 8.7% = (28.37 − 25.91)/28.37 = 8.67%, correctly marked calc.
- Quotes "that the still-present EMG contamination" (Sec. 4.1.1), "channels that could be contaminated with EMG noise" (Sec. 5), "can be decoded from non-invasive EEG" (Sec. 4.2.6) and "tackling the issue of EMG interference" (Sec. 5) are in v1.
- **M12 claim, checked as requested.** In v1 the paralabial EMG sensors appear only in Sec. 3.1 (lines 189-198 of the text). They are never mentioned again: no EMG-only decoder, no EMG regressor in cleaning, no EMG-EEG coherence analysis. "Never get a decoder of their own" is correct **for v1**. See finding 1 for the journal version and finding 7 for a sharper version of the point.
- **Standing vs Kim 2025.** arXiv 2510.27247 Sec. IV.A gives EEG alone in overt speech MCD 4.18 and EEG+EMG 3.81. The test set is 30 unseen sentences (444/30 split, Sec. III.A), there are 15 participants and a 128-channel actiCAP. The [later] label (2025-10) is right. Its MFCC output is 80-dimensional ("(B, l/8, 80)"), which supports "another scale".
- **Standing vs Krishna 2019.** arXiv 1908.05743 Table 11 gives spoken EEG to spoken MFCC with 13 coefficients, 32 electrodes and ICA for EMG. 5.737 is consistent with the ICASSP 2020 text ("compared to 5.737 demonstrated by authors in [1]"). The prior label is right (v1 2019-08). See finding 3 for the stronger prior the standing misses.
- Chronology window (prior before 2023-11) and labels are right. Bhadra 2023 (bioRxiv 2023-09) is prior. Csapó (arXiv 2023-06) is prior.
- DOIs 10.1609/aaai.v37i5.25745, 10.21437/Interspeech.2020-2745, 10.21437/Interspeech.2023-40, 10.1109/ICASSP40776.2020.9053340, 10.1109/NER49283.2021.9441306, 10.1038/s41586-019-1119-1, 10.1101/2023.09.11.557181 and 10.1038/s42003-025-07464-7 match their titles, venues and years.
- The body is 6,930 characters with [n]. It is English only, and `short` has no slot codes.

## Findings

1. **major. Some claims rest on v1 but appear under the journal citation, and the journal version was revised.**
   - Text at fault: the header line ("Journal of Neural Engineering 22(2), 2025 … doi:10.1088/1741-2552/ad8d0a"), together with unscoped absence claims and quotes:
     - "The two paralabial EMG channels (Sec. 3.1) never get a decoder of their own"
     - "never separated from the two lip EMG channels"
     - "'Tackling the issue of EMG interference' (Sec. 5)"
     - every "Sec. x / Table y" locator.
   - Evidence: the published abstract (OpenAlex) differs from v1. It reads "Statistically significant participant-independent decoding performance", "utilizing small input window sizes for real-time application", "even in the presence of EMG artifacts" and "By addressing the challenges of EMG interference". v1 reads "tackling the issue of EMG interference". So the journal version added statistical testing and reworded the conclusion the review quotes. Section and table numbering may also have moved. No number in the review comes from journal-only content: only the title word "scalp", the volume/issue and the online date do, and those are correct. But a reader who follows the DOI may not find the quote. The absence claims are also not established for the version cited first. Nothing before the Appendix says the locators are v1's, and `verification_status` records this only in JSON.
   - Fix (no process wording):
     - Write the locators as bibliographic facts, e.g. "(preprint Sec. 4.2.6)", "(preprint Table 4)".
     - Or add one sentence to Ref. 1 only: "Section, table and quotation locations refer to bioRxiv v1".
     - Scope the two "never" sentences: "In the preprint, the two paralabial EMG channels … never get a decoder of their own".
     - Quote the conclusion as v1 wording, or use the journal abstract's "addressing the challenges of EMG interference", which is verifiable from the published abstract.

2. **major. Two cited priors are wrongly treated as "no source text / unclassified", and the counts built on that are wrong.**
   - Text at fault:
     - "two cited by the paper are unclassified [7], [8]"
     - "3 of 6 earlier decoders … regress spectral features"
     - "of the four classified earlier decoders, 2 apply one removal pipeline … and 2 state none"
     - Verdict: "four earlier instances with source text, and two of them already removed muscle artifacts"
     - Appendix design lists and `component_review.design_counts`.
   - Evidence: open arXiv versions exist.
     - Krishna et al., "Speech Synthesis using EEG", arXiv 2002.12756 (ICASSP 2020): GRU regression from spoken EEG to "MFCC features of dimension 13". It also states "EEGlab's Independent component analysis (ICA) toolbox was used to remove … electromyography (EMG)".
     - "Advancing Speech Synthesis using EEG", arXiv 2004.04731 (NER 2021): attention regression from spoken EEG to MFCC 13 / 128, with the same ICA removal of EMG.
   - Corrected design counts:
     - Spectral acoustic features in 5 of 6 priors (MFCC 3, vocoder 1, mel 1), plus tongue images 1.
     - Muscle-artifact removal in 4 of 6 (ICA ×3, BSS with EMG reference ×1), none stated in 2.
     - Pipeline comparison 0 of 6. EMG-only decoder 0 of 6.
   - Fix: read the two arXiv versions at the matching passages, reclassify them, and update the Verdict ("four of six already removed muscle artifacts"), the M08/M06/M12 Usual-approach lines, the table cells, the Appendix and the JSON. This also removes "with source text" and "classified/unclassified" from the body (see finding 6).

3. **major. The standing misses a stronger prior on the same task, which the target itself cites.**
   - Text at fault: "shares no measure with the earlier scalp-EEG result on spoken MFCCs, 5.737 on 13 coefficients [2]". Also `standing.prior_best` = 5.737, and in M08 "not with the scalp-EEG value of 5.737 it cites".
   - Evidence: Krishna et al. ICASSP 2020 (the target's [11]; arXiv 2002.12756 Sec. 2) reports: "For synthesizing speech from EEG signals recorded in parallel with spoken speech, with our approach we were able to achieve a mel cepstral distortion (MCD) value as low as 0.433 compared to 5.737 demonstrated by authors in [1]". The conditions differ: MFCCs normalized before MCD, 4 subjects, four repeated utterances, 10% test split. So "no shared measure" still stands, but 5.737 is not the best earlier spoken-EEG MFCC value, and calling it "the earlier … result" implies uniqueness.
   - Fix: make `prior_best` "MCD as low as 0.433 on normalized 13-dim MFCCs, four utterances, 4 subjects [@krishna2020speech]". In the Verdict, name both 0.433 [7] and 5.737 [2], each with its scale or condition, and keep "no shared measure". In M08, say the paper compares with neither.

4. **minor. The population misses a further prior overt-speech EEG acoustic decoder.**
   - Text at fault: "giving 6 unique prior studies" (Appendix).
   - Evidence: Krishna et al., "Predicting Different Acoustic Features from EEG and towards direct synthesis of Audio Waveform from EEG", arXiv 2006.01262 (2020-05). The abstract says: "takes raw EEG waveform signals as input and directly produces audio waveform … predicting 16 different acoustic features from EEG features … for both spoken and listen condition". It meets the inclusion rule and is prior.
   - Fix: screen it, add it to the population (7 priors), and update the denominators.

5. **major. The M06 verdict contradicts the review's own design finding and the verdict rule.**
   - Text at fault: "The comparison is new in design but does not show that cleaning helps … Verdict: standard." Also the Verdict: "Both changed components are standard".
   - Evidence: the rules judge protocol, not results. `ahead` (a) applies when none of the N earlier studies has the design and the deciding priors were read. The review states 0 of the earlier decoders compare removal pipelines on decoding (still 0 of 6 or 7 after finding 2). A result that goes against the paper's own conclusion is a separate finding, not a veto. But the M06 population is limited to continuous-output decoders, while the paper's pipeline comparison is mainly on discrete classification of overt speech. The absence claim has not been checked against overt-speech EEG classifiers, for example those the target cites as [29] Zhao & Rudzicz 2015, [30] Nieto et al. 2022 and [31] Lee & Lee (EEG-Transformer).
   - Fix: run the absence check over overt-speech EEG decoders of any output type, including the target's cited classifiers, with a recall sample. If no earlier study compares removal pipelines on decoding, set M06 to `ahead` by design, name the closest prior, and keep "the comparison cuts against the paper's conclusion" as its own point. Otherwise drop "new in design".

6. **minor. Process wording before the Appendix and in JSON.**
   - Text at fault:
     - Verdict: "has four earlier instances with source text"
     - M08: "two cited by the paper are unclassified"
     - M06 and M12: "the four classified earlier decoders", "0 of the 4 classified earlier decoders"
     - Table cells: "4 of 4 classified"
     - `verdict.json` `position` ("with source text") and `standing.basis` ("the four classified earlier studies")
     - `<slug>.json` design labels "unclassified (no source text)".
   - Evidence: "source text" and "classified" describe the review's own process, which review-format rules 3 and 8 ban before the Appendix.
   - Fix: after finding 2 all priors can be classified, so write "of the six earlier decoders". Drop "with source text".

7. **minor. The M05 cell is inaccurate, and a sharper M12 point is missed.**
   - Text at fault: M05 "63-channel EEG, EOG, 2 lip EMG sensors". M12: "never get a decoder of their own".
   - Evidence: Sec. 3.1 says the two EMG sensors were "relocated from EEG locations O1 and O2" of the 63-channel system, which leaves 61 EEG sites plus 2 EMG. The paper never says whether those two channels were excluded from the "all channels" decoder input (Secs. 3.8, 4.2.3, 4.2.4).
   - Fix: change the cell to "61 EEG sites plus 2 paralabial EMG (of a 63-channel system), 4 EOG". Add the question "Were the two paralabial EMG channels part of the decoder input?", tied to M12.

8. **minor. An overreach is missed on the continuous cleaning claim.**
   - Text at fault: Verdict: "the least aggressive cleaner decodes best in the continuous task (Sec. 4.2.6)". It gives no margin.
   - Evidence: Table 4 averages are ICA-ICLabel 25.91 against pre-processed 25.98, a 0.07 MCD (0.3%) difference<!--calc--> over "three training sessions" with no spread reported. On this the authors conclude "it appears that decoding MFCCs benefits from some level of cleaning" (Sec. 4.2.6).
   - Fix: give the 0.07 margin and add the authors' sentence to "Where the claims outrun the evidence". This is a legitimate M12 point, a lead smaller than an unknown run spread.

9. **minor. `short` is hard to read alone and overgeneralizes.**
   - Text at fault: "No shared measure with earlier EEG speech-to-MFCC work: 25.91 against 28.37 for chance. Uncleaned data decode best …"
   - Evidence: no metric or direction is given. "Uncleaned data decode best" holds for the discrete tasks only (Table 4: ICLabel 25.91 < uncleaned 25.98).
   - Fix: "Spectral distortion 25.91 vs 28.37 for a mean predictor (lower is better), on a scale no other EEG study shares; uncleaned data decode phonemes best and no muscle-only control is run, so the brain origin is unshown."

10. **minor. "it cites" overstates.**
    - Text at fault: M08: "not with the scalp-EEG value of 5.737 it cites [2]". Ref. 2: "Cited by the target as [81]".
    - Evidence: in v1, [80] and [81] appear only in the reference list. No in-text citation of either was found in the main text.
    - Fix: "it lists in its references".

11. **minor. The M08 state-of-the-art cell carries a number on a different scale.**
    - Text at fault: the table cell "MCD 4.18 from EEG alone, 30 unseen sentences [3]".
    - Evidence: the review's own text says the scales differ. Kim et al. use 80-dim MFCCs, unseen sentences and an unstated MCD scaling. The rule allows the state-of-the-art cell only for the same task and condition.
    - Fix: add the conditions to the cell ("80 MFCCs, unseen sentences, other scale") or use "–" and keep the value in the prose.

12. **minor. The evidence in "Neither comparison holds" is weak.**
    - Text at fault: "and per-participant values span 22.14 to 30.91 (Table 4)".
    - Evidence: the range mixes cleaning methods (22.14 is ICLabel for P3, 30.91 is EEMD-ICA for P9). The stronger evidence of scale dependence is that the mean predictor itself spans 24.23 to 32.47 across participants (Table 4, Chance column).
    - Fix: cite the chance-column span instead.

13. **minor. The bibliographic detail is incomplete.**
    - Text at fault: the header and Ref. 1: "Journal of Neural Engineering 22(2), 2025" / "2025, 22(2)".
    - Evidence: Crossref gives article number 026017, VoR online 2025-03-14 and issue 2025-04.
    - Fix: add "026017".

14. **minor. linkedin.txt carries the errors in findings 2 and 3.**
    - Text at fault:
      - "Continuous acoustic output from overt-speech EEG had four earlier instances; two of them already removed muscle artifacts."
      - "the closest earlier value, 5.737 on 13 coefficients (Krishna et al.), goes uncompared."
    - Evidence: as in findings 2 and 3. Six or seven earlier instances exist, four of them with ICA or BSS muscle removal, and 0.433 (ICASSP 2020) is a lower earlier value. The rest of linkedin.txt (25.91/28.37, nine participants, 150 ms window, Kim 4.18/3.81, the lip EMG never decoded alone) matches the review and v1.
    - Fix: update both sentences after fixing findings 2 and 3, and scope "never decoded alone" to the preprint as in finding 1.

Count: 14 findings (4 major: 1, 2, 3, 5; 10 minor).
