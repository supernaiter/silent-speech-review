Evaluator: a language model separate from the writer

Target: Kang et al., Sensors 25(8):2624, first public 2025-04-21 (epub). Source checked: the wiki text of doi-10.3390-s25082624 (same article as pmc-12031478-emg-pzt-siltext; the PMC XML gives the same dates). Comparators checked: Lin 2025 (doi-10.1016-j.snr.2025.100407, full text incl. Table 3), Moon 2024 (doi-10.3390-s24134125, Sec. 4), Shafiq 2024 (doi-10.1109-access.2024.3356597, abstract and methods), Tian 2022 (Crossref record, ECNU repository abstract summary and news coverage only; publisher page refused). No linkedin.txt exists in the work dir, so there was nothing to check against it.

Verified correct: every quote from the target (Sec. 2.2, 4, 5, 6, abstract); Table 6 and Table 7 values; 800 = 8 x 100 trials; 160 test trials; 153/160 = 95.625%, 151/160 = 94.375%, 152/160 = 95.00%, 149/160 = 93.125%, 142/160 = 88.75%, 141/160 = 88.125%; PZT-over-EMG gaps 4.38 (CNN) and 6.25 (SNN) points; all 18 Table 6 accuracies equal k/240 to two decimals; the claim that "Siamese ... superior across all input configurations" fails for raw EMG; no wearer count anywhere in the paper; Lin's 8.5% is a validation WER; DOIs, venues, volumes and years of all six references (Crossref for Tian, Lin, Shafiq); Lin first public 2025-11-21 (Crossref record created), so [later] is right; Moon 2024 and Shafiq 2024 are prior. Body length 6,923 characters before the Appendix; no pipeline words before the Appendix.

## Findings

1. **major — Tian 2022 carries the M05 verdict, the usual-approach count and the standing comparator, but it was not read and its speaking mode is unknown.**
   Text: "Fusing a mechanical channel with EMG is not new: the 2022 dual-channel graphene EMG and mechanical sensor already fuses both channels for a 71-word vocabulary [2] ... Verdict: standard."; Verdict: "the closest earlier EMG-plus-mechanical recognizer reports 96.85% on 71 words [2], [3]"; table cell "(1 of 2 earlier EMG-plus-mechanical recognizers) (1)"; Appendix "1 fusing the mechanical channel into recognition, confirmed".
   Evidence: the audit lists Tian with `in_collection: false`, "via: later work's comparison table", and it is absent from `read_fulltext`; its only source is one row of Lin 2025 Table 3 ("EMG+DGEMS | 71 | | 96.85"), whose own reference entry for Tian even gives the wrong author list. What is available about Tian points to voiced speech: two patches on the chin **and throat**, motivation that "the performance of ASR degrades in the case of noisy environment", and a headline noise-robustness test (">95% accuracy" under noise). Nothing found says the words were mouthed. A throat patch with noise tests is what a voiced-speech recognizer looks like. The inclusion rule says "silent articulation primarily", and the review never says what Tian's speaking mode was. If Tian is voiced, then no prior *silent* recognizer fuses a mechanical channel with EMG (Shafiq uses the IMU only for activity detection). M05 would then be either a first demonstration for silent speech (`ahead` by rule c), or `standard` only under a setting boundary that explicitly admits voiced speech. Voiced work may be included under the current scope rules, but the condition must then be stated.
   Fix: obtain Tian (Cell Reports Physical Science is open access) and read the methods for speaking mode, sites and fusion. Then either (a) keep `standard` and write "a 2022 voiced-speech recognizer with chin and throat patches already fuses EMG and a mechanical channel", with the Appendix naming the boundary (voiced and silent), or (b) if the setting stays silent-only, drop Tian from the count (0 of 1 prior silent recognizers fuse the channel) and judge M05 as a first demonstration. Add Tian to `read_fulltext` as role prior. Do not label it "confirmed" until read.

2. **major — The standing names the wrong nearest prior and omits the closer silent one.**
   Text: Verdict sentence 1 and `standing.prior_best` "nearest: 96.85% on 71 words with a dual-channel EMG and mechanical sensor [@tian2022dualchannel] ...".
   Evidence: Shafiq 2024 [6], read by the writer, is explicitly subvocal ("Subvocal voice recognition", Abstract; "articulating each word subvocally", Sec. on protocol), uses EMG plus an IMU, has 6 subjects, and reports 98.6% on 70 isolated words and 92% on 96 words. That is closer to the target's condition (silent, closed set, EMG plus a mechanical sensor, wearable) and higher than Tian, which is probably voiced (finding 1). "No shared measure" itself is defensible, because no earlier or later work uses this letter set.
   Fix: in Verdict sentence 1 and `standing.prior_best`, name Shafiq 2024 (98.6% on 70 subvocally articulated words, EMG with IMU used for activity detection, 6 subjects) as the nearest silent EMG-plus-mechanical result. Keep Tian only with its speaking mode stated.

3. **major — The feature-selection conclusion overstates Table 6. Table 6 is mixed, not contradictory.**
   Text: Verdict "the claim that feature selection helps is contradicted by the paper's own Table 6"; `short` "the fusion, model and feature-selection gains are one to three test trials"; bullet "Feature selection ... (77.08 to 74.58, 79.58 to 76.25, 69.58 to 62.08), and RF on combined features drops from 91.25% to 88.33%."
   Evidence: Table 6 has nine all-vs-selected comparisons. Selection **raises** five of them: EMG SVM 80.83 to 82.50, EMG RF 71.67 to 79.17, EMG DT 50.42 to 72.08, combined SVM 87.08 to 90.83, combined DT 68.33 to 83.33. It **lowers** four: all three PZT comparisons and combined RF. The bullet quotes only the four declines. The feature-selection gains are also not "one to three test trials": on the implied 240-trial set, DT on EMG rises by 52 trials (121 to 173) and DT combined by 36 trials (164 to 200)<!--calc-->. What does hold: the best feature-based result (RF, 91.25%) uses no selection, and selection hurts every PZT model. The paper's blanket "positively impacted model performance" (Sec. 5) therefore overreaches.
   Fix: Verdict: "the claim that feature selection helps holds for EMG features and for two of three models on combined features, but selection lowers every PZT result and the best feature-based model (RF, 91.25%) uses no selection (Table 6)<!--calc-->." Rewrite the bullet with both directions. Remove "feature-selection" from the trial-count clause in `short`.

4. **major — The M12 usual approach misdescribes the group's earlier protocol.**
   Text: "Small closed-set silent-speech studies report one accuracy per configuration on a random split, as the group's earlier phoneme study did with 60 samples from two individuals [4]."
   Evidence: Moon 2024 Sec. 4: "cross-validation is utilized with 10% of the samples reserved for the validation set ... ten iterations ... every sample in the dataset is included in the cross-validation study", and for the LSTM "cross-validation on the entire dataset was performed three times". The 95% figure ("Only three signals ... were misclassified") counts errors over all 60 samples. That is cross-validation, not one random split. The target's single random 60/20/20 split is therefore a step back from the group's own earlier protocol, which is a stronger point than the one the review makes.
   Fix: "The group's earlier phoneme study evaluated every one of its 60 samples by ten-fold cross-validation and repeated the LSTM runs three times [4]; this paper drops to one random 60/20/20 split with no repeats." Update the M12 `field` text accordingly.

5. **major — The state-of-the-art cell and lines use a result from a different task, metric and language.**
   Text: M05 table cell "8.5% WER, 1,396 words, EMG plus strain (2025) [3]"; M05 "State of the art: ... 8.5% WER on 1,396 silently articulated words"; Verdict "today the one later EMG-plus-mechanical system reports 8.5% WER on 1,396 words".
   Evidence: Lin 2025 evaluates 1,396 **Mandarin** words, five subjects pooled, subject-dependent, 7:1:2 random split, and reports a **validation** WER read from the training curve (Sec. 3.2). The target reports accuracy on eight English letters. The format rule allows a state-of-the-art cell only for the same task and condition, and otherwise requires "–". The rules also forbid setting a WER beside an accuracy as if they were comparable.
   Fix: set the M05 `sota` to "–". In the prose, describe Lin as later related work: "a later EMG-plus-strain system reports 8.5% validation WER on 1,396 Mandarin words, five speakers pooled [3]; nothing later uses letters". Keep "no shared measure" for today.

6. **minor — "One to three trials" for fusion holds only against PZT alone, and the M12 section never derives the "three".**
   Text: Verdict "The claims that fusion 'significantly enhances' accuracy and that the Siamese network beats the CNN rest on one to three test trials".
   Evidence: against raw EMG, fusion gains 10 trials (CNN 142 to 152) and 12 trials (SNN 141 to 153)<!--calc-->. The 1 to 3 trials apply only to fusion over PZT (SNN 151 to 153 = 2, CNN 149 to 152 = 3) and to SNN over CNN (fused 1, PZT 2)<!--calc-->. The M12 section states 2 and 1 but never states 3.
   Fix: write "fusion over PZT alone" in the Verdict. In M12, add "and three with the CNN (149 to 152)<!--calc-->". Optionally anchor "not shown" with the review's own binomial estimate: at 95% on 160 trials one standard error is about 1.7 points, larger than every gap of 1 to 3 trials (0.6 to 1.9 points)<!--calc-->.

7. **minor — The 1/240 statement is slightly too strong.**
   Text: "The feature-based accuracies in Table 6 are all multiples of 1/240, not 1/160".
   Evidence: all 18 values fit k/240 (verified). Three of them also fit k/160: 91.25 = 146/160, 82.50 = 132/160, 76.25 = 122/160. The inference that Table 6 used a different test set from Table 7 stands: 15 of 18 values cannot be k/160, and every Table 7 value is k/160. The `<!--calc-->` marking is present and correctly placed. The question to the authors is well posed.
   Fix: "all 18 are multiples of 1/240 and 15 of them cannot be multiples of 1/160<!--calc-->".

8. **minor — "The opposite of the paper's framing" understates what the authors themselves say.**
   Text: "The EMG electrode is the weaker part of the device, the opposite of the paper's framing."
   Evidence: the authors state the same result twice: "indicating that PZT signals contain highly discriminative information" (Sec. 4) and "PZT signals contain more discriminative information ... than EMG" (Sec. 5). Only the title, abstract and introduction lead with EMG.
   Fix: "The title and introduction lead with EMG, yet the authors' own Table 7 and Sec. 5 show the PZT plate carries more of the result."

9. **minor — A `<!--calc-->` marker sits mid-sentence.**
   Text: "rest on one to three test trials<!--calc-->, and the claim that feature selection ...".
   Evidence: the format rule puts the marker inside the sentence, before its full stop.
   Fix: move the marker to before the sentence's final period, or split the sentence. This happens anyway if finding 3 is applied.

10. **minor — Appendix wording and the recall figure.**
    Text: "Counts: slot-filled 7,329 unique studies scanned; pattern match 22 unique studies ... Known-item recall 0.67 (2 of 3)."
    Evidence: the writer lessons ask for "keyword matches" in place of "pattern match". The recall seeds include the target itself, which is trivially found. Without it the search found 1 of 2 known works (Lin found, Shafiq missed), with Tian outside the collection.
    Fix: "keyword matches 22 unique studies"; "known-item recall 1 of 2 known works besides the target (0.50)".

11. **minor — The audit gives the wrong provenance for Shafiq.**
    Text (audit JSON): Shafiq candidate `"via": ["cited by target"]`.
    Evidence: the target's reference list (30 entries, PMC XML) cites neither Shafiq nor Tian.
    Fix: change the `via` to "later work's comparison table" (Lin Table 3), or to however it was actually found.

Count: 11 findings (5 major, 6 minor).
