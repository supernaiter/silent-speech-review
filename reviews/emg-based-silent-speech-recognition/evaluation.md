Evaluator: a language model separate from the writer

# Evaluation: emg-based-silent-speech-recognition (doi-10.22214-ijraset.2026.82364)

Work dir: /home/user/lw/emg-based-silent-speech-recognition/ (local fallback for the mount work dir).

## What I checked and found right

- Version: the source in the collection is the published IJRASET article itself (vol. 14 issue VII, pp. 1718-1725, PDF sha256 4b2a2246...). Equations 1-5 are images in the PDF; I checked page 1721 as an image: Eq. 3 is the mean absolute value and Eq. 5 is min-max normalization, as the review says.
- Comparator numbers, all against the source text:
  - Tang 2025 (arXiv 2504.13921 v1, posted 2025-04-11; TIM 74, 1-10): "96% accuracy on 10" words, four textile electrodes, "100 times among the 4 subjects", random 80/20 split. Correct.
  - Kurotaki preprint (Research Square, "Posted Date: November 7th, 2025"): 94.3% on 30 words, random 1,500/300 split of 1,800 samples, four channels best. Journal version (Adv. Intell. Syst. 8(9) e70440, published 2026-06-09): "97.2 ± 1.3% across three subjects". arXiv 2608.27048 posted 2026-08-27. Correct.
  - Satterlee 2025 (Sensors 25(19) 6168, published 2025-10-05): EMG alone 90.33% on ten words, one 21-year-old participant, 70/30 split. Correct.
  - Kang 2025 (Sensors 25(8) 2624): EMG-feature SVM 80.83%, raw-EMG CNN 88.75%, 60/20/20 split, eight letters. 88.75 - 80.83 = 7.92. Correct.
  - Putra 2021: naive Bayes on "Ja' wo" ranged 20-100% across four speakers; "5 - cross validation" in Sec. 3.3. Correct.
- Counts: the member table in the three audits gives channels 33 several / 3 one / 1 unresolved; classifier 20 / 9 / 1 / 7; test separation 21 / 1 / 1 / 14. All sum to 37 and match the text, table and Appendix. These are design counts with a stated denominator.
- Table 1 versus the text: the text says precision and recall are "consistently above 93% for all command classes", but Table 1 gives Down recall 92.6%. That contradiction is real. The one-versus-rest arithmetic also holds: the mean OvR accuracy is 1 - 2(0.058)/5 = 97.68% whatever the class balance, but the per-class "Accuracy" values run from 93.0% to 96.2% and none equals its recall.
- Reference-list claims: [6] and [18] share Speech Commun. 52(4) 341-353, which is "Modeling coarticulation in EMG-based continuous speech recognition" (doi:10.1016/j.specom.2009.12.002). [10] duplicates [1]. The cited pages for [3], [4], [12] and [19] hold other articles: TBME 58 p.1224 is doi:10.1109/tbme.2011.2106126 in issue 5; CSL 52 pp.98-116 overlaps doi:10.1016/j.csl.2018.05.002 and doi:10.1016/j.csl.2017.12.009; ESWA 37(6) 4408-4414 overlaps doi:10.1016/j.eswa.2009.11.088 and .087; SPM 35(5) 18-31 overlaps doi:10.1109/msp.2018.2848361 and .2837678. The claim is correct (but incomplete; see finding 5).
- Citations: the DOIs and arXiv ids for refs 1-6 match their titles, venues and years.
- Format: English only. check_review.py reports 0 FAIL, 0 WARN, body 6,870 characters. `short` has no slot codes. M12 is raised against a named conclusion ("reliable classification performance"). State-of-the-art cells are dashes where no audit exists.

## Findings

1. **Major: the standing misses stronger matched priors from the review's own population.**
   - Text at fault: verdict.json `standing.prior_best` ("96% on ten silent words ... [@tang2025headphones]; 94.3% on 30 silent words ..."); the first Verdict sentence; `short` ("on 2-6 times as many classes").
   - Evidence, Raugas 2010: isca-raugas10 is one of the 37 members. Its abstract reports "a mean accuracy of 95.13% over a set of nine speakers on a 65 word closed vocabulary task", limited to the "mouthed (subvocalize)" condition, with wavelet/PCA features and an SVM. This is the target's own design family (features plus SVM). It is higher than 94.2% on 13 times as many classes, averaged over nine speakers, and 15 years earlier. The writer lessons name this exact anchor.
   - Evidence, Shafiq 2024: doi-10.1109-access.2024.3356597 (IEEE Access 12, online 2024-01-22) is also in the population. It reports subvocal isolated words, four channels, features with RF/ANN, "highest accuracy of 98.6% ... corresponding to a vocabulary of 70 words" (best subject). Its channel ablation gives "85.9% for single channel classification of 10 words" averaged over 10 subjects.
   - Fix:
     - Name Raugas 2010 (95.13%, 65 mouthed words, nine speakers, 11 channels, feature SVM) as the strongest prior on the target's own design. Cite it in the Verdict and in M06 as the matched-design anchor; it makes "standard" for M06 sharper.
     - Change `short`/`basis` to "on 2 to 13 times as many classes".
     - Optionally add Shafiq's one-channel ablation (85.9%, ten words, ten subjects) to M05 as a multi-subject one-channel data point. It does not change the 3-of-37 count, because that study records four channels.

2. **Minor: the Verdict credits the Arduino to all three precedents.**
   - Text at fault: "one-channel acquisition read by an Arduino had three earlier precedents".
   - Evidence: only Putra 2021 used an Arduino Uno. Kang 2025 and Satterlee 2025 both acquire with an Intan RHD2216 chip and BLE to a host; neither text mentions an Arduino.
   - Fix: "one-channel acquisition had three earlier precedents, one of them read by an Arduino".

3. **Minor: the first-public date and window boundary.**
   - Text at fault: Appendix "first public before 2026-01 (target first public 2026-07, IJRASET vol. 14 issue VII)".
   - Evidence: the publisher's article page (ijraset.com/research-paper/emg-based-silent-speech-recognition) shows "Publish Date : 2026-05-12". The writer's own verification_status records this date. Crossref gives created 2026-07-22 and published 2026-07-31. The rules use the earliest public date, which moves the prior cutoff to before 2025-11-12.
   - Labels stay unchanged: no member falls between 2025-11-12 and 2025-12-31, and the Kurotaki preprint (2025-11-07) stays prior by five days.
   - Fix: in the Appendix and audits, state the first public date as 2026-05-12 (publisher page) and the prior window as before 2025-11-12.

4. **Minor: the Kurotaki journal version is concurrent but labelled and phrased as earlier.**
   - Text at fault: ref 3 "Prior; ..."; Verdict "was below earlier surface-EMG results ..., 94.3% on 30 words, 97.2% in that study's journal version, the best today".
   - Evidence: the journal version came online 2026-06-09. That is within one month of either first-public date, so it is [concurrent]. Only the 2025-11-07 preprint is prior.
   - Fix: label ref 3 "Prior (preprint 2025-11-07); journal version [concurrent]". In the Verdict, separate the parts: "below earlier results ... (94.3% on 30 words, preprint), and today 97.2 ± 1.3% in the concurrent journal version".

5. **Minor: the reference-list finding is right but understates the problem.**
   - Text at fault: "the pages given for references 3, 4, 12 and 19 belong to other articles".
   - Evidence from Crossref: four more references point at pages held by other articles.
     - [5] IEEE Access 8 pp.195051-195060 falls inside doi:10.1109/access.2020.3033788 (195046-195061).
     - [8] IEEE Sens. J. 19(15) 6454-6463 overlaps doi:10.1109/jsen.2019.2908702 (6452-6459) and doi:10.1109/jsen.2019.2907716 (6460-6466).
     - [13] IEEE TNSRE 28(2) 456-465 overlaps doi:10.1109/tnsre.2020.2965179 (453-460) and .2965029 (461-467).
     - [20] Trends Biotechnol. 38(3) 273-287 overlaps doi:10.1016/j.tibtech.2019.09.001 (264-279) and .2019.08.005 (280-291).
   - Ref [3] also cites issue 4, but p.1224 of vol. 58 is in issue 5.
   - Fix: "the pages given for references 3, 4, 5, 8, 12, 13, 19 and 20 belong to other articles". Optionally add: "eight of the twenty entries cannot be the cited works".

6. **Minor: a voiced study is used to undo a claim about silent decoding, without saying it is voiced.**
   - Text at fault: M12, "That undoes the claim of 'reliable classification performance' (§IV.A): with the same one-sensor Arduino design, five items and four speakers, naive-Bayes accuracy on one item ranged from 20% to 100% across speakers [5]".
   - Evidence: Putra 2021 records spoken Aceh words ("Every word spoken", Sec. 3.2; "10 times of the pronunciation of the word"). Nothing in it describes silent articulation. The point is fair as an inference about speaker variability, but the wording presents it as a direct refutation.
   - Fix: "... across four speakers of spoken words [5]; without a speaker count, the 94.2% cannot support 'reliable' performance".

7. **Minor: the Table 1 point could be more exact in the Verdict.**
   - Text at fault: "Table 1 contradicts the text (§IV.A)".
   - Evidence: the stated contradiction is one recall value 0.4 points below 93% (Down 92.6%). The stronger problem, already in M12, is that the per-class "Accuracy" column fits neither one-versus-rest accuracy nor recall. Its unweighted mean, 94.46%, also differs from the 94.2% "Overall".<!--calc-->
   - Fix: "and Table 1's per-class accuracies fit no stated definition and fall below the text's 'above 93%' for Down recall (§IV.A)". Optionally add the 94.46% mean to M12, marked <!--calc-->.

8. **Minor: the SVM sub-count leaves out a study that ran an SVM.**
   - Text at fault: M06, "20 of 37 earlier studies classify hand-crafted features with a classical or shallow classifier, 3 with an SVM".
   - Evidence: Kang 2025 ([6], counted as "both compared") also trains a feature SVM, so 4 of 37 earlier studies ran an SVM.
   - Fix: "3 with an SVM, 4 counting [6], which also compared a CNN". Mirror the change in the Appendix.

Count: 8 findings (1 major, 7 minor).
