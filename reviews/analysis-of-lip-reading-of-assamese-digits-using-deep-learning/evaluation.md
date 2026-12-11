Evaluator: a language model separate from the writer

# Evaluation: Analysis of Lip Reading of Assamese Digits using Deep Learning (stj-13-1-18-assamese-lip)

**What I checked against:**
- the target's OCR text;
- the source texts of Lu and Li 2019, Aripin and Setiawan 2024, Jeon and Kim 2022, and Pourmousa and Özen 2024;
- the journal's article and issue pages;
- Crossref records for all five DOIs;
- the Dual-Stream Former review and the M12 topic table on origin/main.

**Confirmed, no finding:**
- **Target numbers:** 83/76/68% (Table 5); 30 speakers, digits 0–10, 3 repetitions; 2,230 samples before augmentation; 20% test and 10% validation; the preprocessing order; Fig. 8 shows digits 0–9.
- **Comparators:** Lu and Li 88.2/84.9%, six speakers, random 80/20 split. Aripin and Setiawan 95.42% on ten words. Jeon and Kim use a 3D CNN with a bidirectional GRU. Pourmousa and Özen keep their test set disjoint.
- **Citations:** all five DOIs, titles, venues and years are correct.
- **Format:** the body is 6,674 characters, with no banned words before the Appendix. M06 5/9 and M12 7/9 match the audit tallies.

1. **Major.** The first-public date is "2025-09" (Appendix, refs.json, extra.json).
   - **Evidence:** the paper header reads "Vol. 13 Issue 1 | Jan 2025". The issue page says "All contributions were originally published in print and are now digitally available". 2025-09-29 is the online re-release. The published Dual-Stream Former review counts this paper as prior (January 2025), so the two published reviews contradict each other.
   - **Fix:** set first_public to 2025-01. The prior window then ends 2024-07. Label Pourmousa and Özen 2024 [concurrent] (Crossref record created 2024-07-17, online 2024-09-01). Recount: M06 5 of 8 (other 3). M12: test kept apart 1 (Aripin), training/validation or train/test only 2, not stated 5, so 7 of 8. Rewrite "Pourmousa and Ozen are one of the two exceptions" as a [concurrent] mention. If the writer keeps 2025-09, the Appendix must say why the print-first statement is set aside, and the Dual-Stream Former review needs a correction.

2. **Major.** The M12 verdict text reads "standard against a field where 7 of 9 earlier studies keep no test set apart" and "standard, because usual practice is no stricter", with the table cell "(7)".
   - **Evidence:** the target names a 20% test set and a 10% validation set, which is the "test set kept apart" label (as for Aripin and Setiawan). The published Dual-Stream topic-table key gives this paper exactly that label. The augmentation-before-division problem is a separate question: whether the test set is really independent.
   - **Fix:** say that on paper the target keeps a test set apart (1 of 8 earlier studies do; Appendix), and that the order of augmentation and division, plus the missing speaker separation, leave its independence unshown. Justify "standard" on that basis: fewer than three earlier studies have a stricter verified design, so "behind" is not available. Add the target's label to the Appendix.

3. **Minor.** "with the same random 80/20 division" (Verdict).
   - **Evidence:** the target never says "random" and also has a 10% validation set. Lu and Li have no validation set, use ImageNet-pretrained VGG19 weights, and have up to 100 repetitions from each of six speakers.
   - **Fix:** name these conditions.

4. **Minor.** "its 7-point lead" (Verdict) is the reviewer's own arithmetic. Fix: add `<!--calc-->`.

5. **Minor.** "7 of 9 earlier studies keep no test set apart" (Verdict) leaves out "or do not state the division" (5 of the 7 are "not stated"). Fix: add it.

6. **Minor.** "from 2,230 to 6,200 after augmentation".
   - **Evidence:** Table 3 gives 2,230 before augmentation, 4,500 after augmentation and 6,200 "After Data Gain".
   - **Fix:** quote all three sizes with their labels.

7. **Minor.** The M06 state-of-the-art cell uses Lu and Li 88.2%, which is a different language, corpus and condition. Fix: set the cell to "–" and keep the comparison in the prose and `standing`.

8. **Minor.** The Appendix leaves earlier work unclassified or missing.
   - **Pourmousa and Özen 2022 (Turkish numbers):** Pourmousa and Özen 2024 describe it (Sec. 2: 70 speakers, 20 numbers, CNN, 56.25%). It can be classified, and it is the second number-recognition comparator.
   - **Miled et al.:** the target's own [20] describes it as CNN + Bi-GRU at 90.38%. It went online in 2022-06, not 2023.
   - **Atila and Sabaz 2022:** ResNet-18 + Bi-LSTM, 84.5% on self-recorded Turkish words; it is cited by Pourmousa and Özen and is missing from the population.
   - **Fix:** classify or add these from the papers that describe them, and recount. The standing does not change.

9. **Minor.** The M12 state of the art cites only Aripin and Setiawan's 95.42%, which is not shown to be speaker-disjoint. The later Dual-Stream Former study tests on ten speakers held out from training. Fix: add it as [later].

10. **Minor.** "Ozen" should be "Özen".

Count: 10 findings (2 major, 8 minor).