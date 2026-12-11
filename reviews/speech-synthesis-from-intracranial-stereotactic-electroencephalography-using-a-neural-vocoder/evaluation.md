Evaluator: a language model separate from the writer

# Evaluation: Arthur & Csapó 2024, Infocommunications Journal 16(1) (doi-10.36244-icj.2024.1.6)

Scope checked: review .md, verdict.json, slots.json, <slug>.json, extra.json, both audits, the target text in the collection, Verwoert 2022 (Sci Data and PMC versions), Kohler arXiv 2111.01457, Angrick 2019 JNE, MiSTR (arXiv 2508.03166) and its 2026 chapter version (arXiv 2604.05751), Buragohain 2026 (Interspeech), NeuroIncept (arXiv 2501.03757, publisher HTML), Crossref records for all eight DOIs, and the medRxiv record of Angrick et al. (ALS online synthesis). check_review.py: 0 FAIL, 1 WARN (read budget), body 6,851 characters.

What holds:
- "No shared measure" at publication is correct. Among all collection texts that mention the Verwoert dataset, none first public before 2024-03 reports MCD on it. A web search found none either. The dataset paper reports correlations only, under a non-shuffled 10-fold scheme. NeuroIncept (2025-01) and Buragohain (2026) report PCC/STGI only.
- Table I numbers, the 16% figure (5.39 to 4.55 dB is 15.6%), the two counterexamples to "consistently produced the lowest MCD" (sub-05 6.08 vs 6.12, sub-07 4.31 vs 4.32), 9 non-Dutch listeners, 16 words, naturalness 18–29, and the validation-set gap (§III-B vs §III-D) all match the paper.
- The Verwoert quote ("may be applied to the current dataset") is exact. The Kohler facts hold: pretrained NVIDIA WaveGlow "without any modifications", 5 independent runs, ahead of DenseNet for all three participants. Kohler is absent from the target's reference list, and so is Angrick EMBC 2021.
- M06 counts (9 deep / 8 linear / 3 unit selection of 20; sEEG 2 of 5) and M08 counts (5/4/3/3/2 + 3 unclassified = 20) agree with the audit's per-study list. All five neural-vocoder studies use pretrained or corpus-trained vocoders (for example, Angrick 2019 trained WaveNet on a separate ~24 h corpus).
- Every DOI matches its title on Crossref, including MiSTR 10.21437/Interspeech.2025-1334 (pp. 2930–2934) and Buragohain 10.21437/Interspeech.2026-377 (pp. 4796–4800). Venues and years are correct.

## Findings

1. **Major: the "today" standing rests on a table that is not one protocol, and the review misreads it.**
   - Text at fault (Verdict): "the lowest MCD on the dataset today, 3.90 dB, uses tenfold cross-validation, not this split [[3]]". Also M08: "the lowest later MCD is 3.92 dB for MiSTR (2025), with a seq2seq baseline at 3.90 dB in the same tenfold table". Also verdict.json `standing.today`.
   - Evidence: MiSTR Table 1 lists "Regression [24]" at 5.39 dB and "3D-CNN [22]" at 5.04 dB. [22] is the target. Both values are exactly the target's Table I means under its 80/20 split. MiSTR's §3.3 still says every baseline used "the same 10-fold cross-validation setup". At least two rows are therefore the target's own 80/20 numbers, not tenfold re-runs, so the table mixes protocols. MiSTR also lists the target's 3D-CNN (5.04) and omits its best system, the FC-DNN at 4.55 dB. The 3.90 dB row is a "Seq2Seq [20]" baseline attributed to Duraivel 2023, a µECoG phoneme decoder that never ran on this dataset. Calling it "the lowest MCD on the dataset today" credits an unverifiable re-implementation. The 2026 chapter (arXiv 2604.05751) reprints the same table and adds no new result.
   - Fix: restate today's standing along these lines: "The best later MCD on this dataset is MiSTR's 3.92 dB (2025) [3] [later], 0.63 dB<!--calc--> below the target. MiSTR's table reproduces the target's own 80/20 means (5.39 and 5.04 dB) beside its tenfold rows and omits the target's 4.55 dB, so the gap has no matched protocol." Drop the claim that 3.90 dB is the dataset's lowest MCD, or label it as a baseline row attributed to a µECoG phoneme decoder. Update `standing.today`, the M08 state-of-the-art line and the M08 table cell to match.

2. **Minor: a prior study is labelled concurrent, which shifts the counts.**
   - Text at fault (Appendix and audits): "Angrick 2024 online synthesis ALS", first public 2024-04, [concurrent].
   - Evidence: the medRxiv preprint 10.1101/2023.06.30.23291352 was posted 2023-07-01, before the 2023-09 cutoff. It is an ECoG recurrent decoder with a neural vocoder (LPCNet).
   - Fix: move it to prior and update the counts in the Verdict, both component sections, the Appendix and slots/extra. The new figures are 21 prior studies, deep network 10 of 21, neural vocoder 6 of 21 (18 classifiable), and [concurrent] 6, with neural vocoder 4 of 6. The verdicts do not change.

3. **Minor: the target's departure from the dataset paper's protocol is missing from "claims outrun".**
   - Evidence: the target says it follows Verwoert et al. to enable "direct comparison" (§I-A). Verwoert reports "a non-shuffled 10-fold" scheme, while the target uses a single per-speaker 80/20 split (§III-B). §IV-B and §IV-C then relate its MCD to Verwoert's tenfold correlations. The 5.39 dB baseline is a re-run on a different partition from the dataset paper.
   - Fix: add one bullet saying that the "direct comparison" claim does not hold for the partition. This also explains why later tenfold results are not matched.

4. **Minor: the M06 state-of-the-art cell compares a different metric under a weak protocol.**
   - Text at fault: "[[7]] (2026): PCC 0.9349, same data, 80:20".
   - Evidence: Buragohain splits 80:20 into training and *validation* only, uses early stopping on that same validation set, and scores "1000 samples randomly chosen from the validation set". There is no held-out test portion. The target reports no PCC at all.
   - Fix: add "validation set, no held-out test" to the cell and the text. Alternatively, put "–" in the cell, since no matched metric exists. The prose already says the gap has no matched number.

5. **Minor: the `short` omits today's standing.**
   - Text at fault: "Its 4.55 dB distortion on a public sEEG word dataset had no published comparator; …".
   - Evidence: rule 6/9 wants standing at publication and today first.
   - Fix: add a clause such as "a later model reports 3.92 dB under a mixed protocol".

6. **Minor: the M12 row is inconsistent.**
   - Text at fault: table row "M12 Evaluation | Per-speaker MCD; naturalness test, 9 listeners | – | – | standard". extra.json lists M12 as incidental.
   - Evidence: a verdict of "standard" with no usual approach stated has no basis. The body's evaluation criticisms (no intelligibility measure, naturalness only, 9 non-Dutch listeners) point to "behind" or need a comparator.
   - Fix: either give the usual evaluation (correlation plus MCD or STOI, listener intelligibility) with a count and judge it, or mark the row "not applicable" and drop M12 from incidental.

Count: 6 findings (1 major, 5 minor).
