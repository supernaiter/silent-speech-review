Evaluator: a language model separate from the writer

Review: lip-decoder-converting-lip-movements-to-text-using-nlp-and-deep-learning (wiki pid irjmets-83126-lipdecoder). Evaluated 2026-12-11 against the target text (papers/irjmets-83126-lipdecoder/source/text.txt, sha256 a7c99dbf...), the source texts of the named priors in the wiki, the stjmzu.org article page and Crossref records.

Overall: the standing ("no shared measure") is right, and no stronger matched prior or later result exists on HT2K. All quotes and Table 4.1 values match the paper. The M12 `behind` verdict holds, but on 3 priors, not 4. The main problems are the population (one study dated wrongly, one duplicate counted twice, and the Verdict's wording on multi-language precedent) and an incomplete check of the target's reference list.

## Findings

1. **Major. The Assamese study is [concurrent], not prior.**
   Text at fault: References entry 7, "Prior (issue dated January 2025)". Also the Appendix population ("6 prior studies ... Prasad et al. 2025"), the M12 Appendix line "Stated: 4 of 6 (... Prasad et al.)", the M12 Usual approach line "80/20 [[7]]", the Verdict "4 of those 6", and the M12 section "four earlier studies, all read".
   Evidence:
   - The article page (stjmzu.org/index.php/journal/article/view/36) says "Published 2025-09-29", with citation_date 2025/09/29 and DC.Date.issued 2025-10-10.
   - Crossref gives published-online 2025-10-10, and the DOI was created 2025-07-24.
   - "Vol. 13 No. 1 (2025): January 2025" is the nominal issue label only.
   - Nothing was public before July 2025, which is inside the ±6-month window of the target (2025-09). The writer's own open item notes the September registration.
   Fix:
   - Label [7] [concurrent] and remove it from the prior population.
   - M01: 5 prior studies, or 4 after finding 3.
   - M12: 3 of 5 state size and partition (Borde, Kumar, LipBengal), or 3 of 4 after finding 3.
   - In the M12 Usual approach line, drop "80/20 [[7]]" or label it [concurrent].
   - Update slots.json (M01 n/matched, M12 n=5 or 4, matched=3; M12 note), the audit design_counts, and extra.json.
   - `behind` still meets the ≥3 rule, with LipBengal as the best prior read.

2. **Major. "None of 6 earlier Indian-language lip readers covers more than one Indian language" picks a denominator that hides a counterexample in the review's own population.**
   Text at fault: Verdict, "none of 6 earlier Indian-language lip readers covers more than one Indian language (Appendix), so five languages would be new". Also M01, "the design is new among the 6 earlier studies (Appendix)".
   Evidence:
   - The Appendix population is 8 prior studies. One of them, Naik et al. [[8]] (Marathi and Gujarati; Crossref published-online 2025-02-01, which is prior), covers two Indian languages. The Appendix itself says "1 of 2 without source text by title".
   - The writer's rules say known studies without source text are not dropped.
   - So the review's evidence supports only this: earlier work covered at most two Indian languages, and five would be new.
   - The Appendix line "[concurrent] and [later]: ... none covers more than one Indian language" is also wrong. Zero-AVSR (Yeo et al., arXiv 2503.06273, v1 March 2025, [concurrent]) trains an audio-visual recognizer on MARC. That corpus includes Hindi (99.0 h), Bengali, Marathi, Gujarati, Urdu, Assamese, Odia, Telugu (18.8 h), Tamil (18.3 h), Kannada (3.6 h) and Malayalam (Table 8). Evaluation is on MuAViC, not on Indian languages.
   Fix:
   - Verdict: "of 8 earlier Indian-language lip readers, one, a Marathi and Gujarati tool [[8]], covers two Indian languages and the rest one each (Appendix), so five would be new".
   - Rephrase the M01 sentence the same way.
   - In the Appendix, add Zero-AVSR as a [concurrent] multi-language training corpus with no Indian-language test result, and correct "none covers more than one Indian language".

3. **Minor. The two Kannada reports are probably one experiment counted twice.**
   Text at fault: the Appendix population lists "Shashidhar et al. 2021" and "Rudregowda et al. 2023" as separate studies. The counts "6 of 6" and "size only: 2 of 6" follow from that.
   Evidence:
   - Shashidhar R (Research Square 2021) and Shashidhar Rudregowda (Acoustics 2023) are the same first author, with Patil Kulkarni as second author.
   - Both describe the same 11 male and 13 female subjects and report the same 91.90% Kannada accuracy with VGG16.
   - The rules require multiple reports of one experiment to be deduplicated, and same-group papers to be marked.
   - The same group's audio-visual English and Kannada study (Research Square rs-173380/v1, 2021, in the wiki) is missing from the candidate list. It has one Indian language, so the multi-language count does not change.
   Fix: merge [[3]] and [[6]] into one study (or state why they are distinct experiments), and say they come from one group. Recompute: 4 prior studies examined plus 2 by title; M12 3 of 4. Add rs-173380 as an include or an exclude with a reason.

4. **Major. Only two of the target's references are flagged, but most of the literature survey cites works that cannot be located.**
   Text at fault: Appendix, "the target's references 3 and 9 match no published work". Also the References bullet in "Where the claims outrun the evidence", which flags only the year of ref. 4 and the author of ref. 21.
   Evidence: Crossref bibliographic searches on title, authors and venue return no matching work for references 1, 2, 5, 6, 7, 8 and 10, as well as 3 and 9:
   - [1] "LRS2 and LRS3: Large-scale lip reading datasets", ICASSP 2018: no such paper. LRS3 appeared as an arXiv dataset paper in 2018.
   - [5] Martinez, Fernandez, Lopez, Pattern Recognition Letters 138: no such paper. Martinez et al. 2020 is the temporal-convolution ICASSP paper by Martinez, Ma, Petridis and Pantic.
   - [6] Ma, Tao, Li, WACV 2021: not found.
   - [7] Jin, Wang, Xu, IEEE TMM 24: not found.
   - [8] Zhao, Chen, Wu, Neurocomputing 521: not found.
   - [10] Miled et al., JVCIR 82, 103354: not found.
   - [2] Zhou, Zhao, Fu, IEEE Access 7: not found.
   - [9] also has a venue error: ICME 2024 was held in Niagara Falls. Brisbane hosted ICME 2023.
   - The survey also misdescribes ref. 4 as "3D-CNNs combined with Bi-GRUs" (Sec. 2.2). The cited paper combines residual networks with LSTMs, as its title says.
   - Most of Sec. 2, including the cross-lingual claim attributed to ref. 7 and the multilingual Indian-language back end attributed to ref. 9, therefore rests on works that cannot be found. The Novelty bullet sets ref. 9 against the novelty claim as if it were a precedent.
   Fix:
   - Re-check refs. 1–11, then state the result as a finding: "Of the eleven works cited in the literature survey (Sec. 2), at least nine, refs. 1–3 and 5–10, match no publication with the stated title, authors and venue."
   - Drop ref. 9 as a counter-precedent in the Novelty bullet, and keep [[8]] and [[9]] (Putcha) there.
   - Update the Questions ("Which publications are references 1–3 and 5–10?").

5. **Minor. The State of the art cells for M01 and M12 give a result on a different task and condition.**
   Text at fault: table cells "LipBengal: 500 Bengali words, 150 speakers, LipNet 84.6% word accuracy (2024)" and "LipBengal 84.6% word accuracy on a 60/20/20 split (2024)".
   Evidence: the review itself says this "does not compare with 82.6%, because vocabulary, speakers and split differ or are unknown". The format rule allows a State of the art cell only for the same task and condition, otherwise "–".
   Fix: set `sota` to "–" for M01 and M12 in slots.json, and keep LipBengal in the text as the nearest reference.

6. **Minor. The WER inference is wrong.**
   Text at fault: "Word error rate counts insertions, so it equals 100 minus word accuracy only when none occur; identical complements in all five rows indicate the error column was derived from the accuracy column".
   Evidence: the paper does not define "Word Recognition Accuracy" (Sec. 4.1). If it is the usual word accuracy net of insertions, (N−S−D−I)/N, then WER = 100 − accuracy by definition, and identical complements show nothing about derivation.
   Fix: "The paper does not define word recognition accuracy; the WER column is its exact complement in all five rows<!--calc-->, so Table 4.1 carries one measure, not two." Keep the Verdict sentence, which is already correct.

7. **Minor. The review misses that the headline average does not match the table.**
   Evidence:
   - The unweighted mean of the five Table 4.1 accuracies (85.2, 84.6, 81.5, 79.3, 78.9) is 81.9%. Sec. 4.1 states "an average recognition accuracy of 82.6%".
   - The stated average implies an unstated weighting, presumably by per-language test size. That ties back to the missing HT2K composition (M01).
   Fix: add to "Where the claims outrun the evidence": "The five accuracies in Table 4.1 average 81.9%<!--calc-->, not the 82.6% of Sec. 4.1; the weighting behind 82.6% is not given."

8. **Minor. The review misses that the announced metrics were not reported.**
   Evidence:
   - The Abstract claims "high sentence-level accuracy".
   - Sec. I says the system is evaluated "using metrics such as Word Error Rate (WER), Character Error Rate (CER), and Sentence Accuracy".
   - Sec. IV reports neither CER nor sentence accuracy. The unit of recognition (word or sentence) is never fixed, although Sec. 4.2 discusses "longer sentences".
   Fix: add one clause to the M12 section or to the claims section.

9. **Minor. The noise claim is inconsistent with the per-language rows (optional).**
   Evidence: Sec. 4.1 says the accuracy "dropped by ~5%, but still remained above 75%". A 5-point drop from Kannada 78.9 and Telugu 79.3 gives 73.9 and 74.3<!--calc-->, so the claim can hold only for the average. No noisy test set is described.
   Fix: add to the claims section, or leave it as a question.

10. **Minor. The LipBengal author list is wrong in refs.json, the .bib and the References.**
    Text at fault: "Sahed, M. T. R., Aronno, M. H. I., Nyeem, M. M. A., Wahed, M. A., Ahsan, M. M. R., Islam, M. N., et al." The bib has 8 invented full names.
    Evidence: Crossref (10.1016/j.dib.2024.111254) and the wiki manifest list 9 authors: Sahed, Md. Tanvir Rahman; Aronno, Md. Tanjil Islam; Nyeem, Hussain; Wahed, Md. Abdul; Ahsan, Tashrif; Islam, R Rafiul; Ovi, Tareque Bashar; Kundu, Manab Kumar; Sadeef, Jane Alam.
    Fix: replace the list in refs.json and rebuild the .bib and References.

11. **Minor. The M12 yardstick is misnamed.**
    Text at fault: "Verdict: behind against the best comparable work: four earlier studies, all read, state the partition the paper omits."
    Evidence: a frequency count ("4 of 6") is a typical-of-the-field yardstick. The best comparable work (LipBengal) should be named as the best prior read. After finding 1, the count is three.
    Fix: "Verdict: behind, typical of the field: three earlier studies [[4]] [[5]] [[2]], all read, state corpus size and partition together; the best of them, LipBengal [[2]], uses a 60/20/20 split."

12. **Minor. The Appendix uses process wording.**
    Text at fault: "15 unique studies on the record text", "6 prior studies with source text", "without source text by title".
    Evidence: the writer's rules ban wording about our own materials ("without text", and variants of it). The Appendix should give plain data.
    Fix: "keyword matches: 15 unique studies"; "6 prior studies examined"; "2 prior studies known from the target's references, classified by title".

13. **Minor. The statement about the target's ref. 4 is incomplete.**
    Text at fault: "Reference 4 is listed as Interspeech 2018; it appeared at Interspeech 2017 [[10]]."
    Evidence: the target also gives the place as Hyderabad and the pages as 3658–3662. The real paper was in Stockholm, pp. 3652–3656. The method attributed to it (Sec. 2.2, 3D-CNN with Bi-GRUs) is not the one it reports.
    Fix: add "and is described with a method it does not use (Sec. 2.2)", or fold this into finding 4.

14. **Minor. Questions for the authors.**
    Evidence: "Which publication is reference 9?" is too narrow given finding 4. There is also no question on how the 82.6% average is weighted (finding 7) or on CER and sentence accuracy (finding 8).
    Fix: widen the reference question and add the two others.

Checked and correct:
- All quotes from the target match the text: Sec. 4.1 "limited data"; Sec. 4.2 "Speaker independence was validated"; Sec. 4.3 claims; the Abstract novelty claim and the LRS2, LRS3 and LRW claim; Sec. 3.4 "trained with language models".
- Table 4.1 values and the WER complements match.
- Borde (1200 utterances, 10×10×12; 70/30; 63.88%), Kumar et al. (35/5/12 speakers; 3 Hindi phrases), LipBengal (500 words, 150 speakers, 60/20/20, 84.6%, epub 2024-12-25) and Putcha (75%, machine translation, GRID) match their sources.
- DOIs for [[2]], [[4]], [[6]], [[7]], [[8]], [[9]] and [[10]] resolve to the stated titles. CONIT 10.1109/CONIT61985.2024.10627583 matches Kulkarni and Kirange. Ref. 21's Gautam is the sixth author of [[8]].
- The body is 6,978 characters with [n]. It is English only, with no pipeline words before the Appendix, and `short` has no slot codes.
- The M12 section names conclusions it undoes ("Speaker independence was validated" and the Sec. 4.3 comparisons), so it is justified.

Count: 14 findings (3 major, 11 minor).
