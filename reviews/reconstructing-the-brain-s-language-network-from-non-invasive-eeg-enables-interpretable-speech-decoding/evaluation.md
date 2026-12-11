Evaluator: a language model separate from the writer

Evaluation of the review of Zhao et al., "Reconstructing the brain's language network from non-invasive EEG enables interpretable speech decoding" (Research Square, rs-10426644 v1, posted 2026-08-18). Date: 2026-12-11.
Sources checked: the target's text in the wiki folder (doi-10.21203-rs.3.rs-10426644-v1, PDF text, sha256 of the PDF 315a1ea1...); Tables 1 and 2 parsed cell by cell; the passages of arXiv 2312.10987, 2405.06459 / Sci. Rep. 16:350, 2506.00854, 2510.27247, 2603.03312 and 2505.13446 in the wiki; Crossref, OpenAlex, Semantic Scholar and arXiv for every DOI and arXiv id; arXiv 2410.19838 and 2611.03623 abstracts; the CCSUMSP abstract summary (ScienceDirect page returned 403; full text paywalled).

## Findings

1. **Major. Standing: the "best prior" on The Little Prince is not CCSUMSP.**
   Text at fault (Verdict, sentence 1; `verdict.json` `standing.prior_best`; `short`): "3.6 points (11% relative) below the strongest earlier system, CCSUMSP, rerun by the authors on the same split at 32.7%" and "(29.1% vs 32.7%)".
   Evidence: in Table 2 (sentence level, The Little Prince) BIOT-6D, a prior foundation model rerun by the same authors on the same split, reaches 31.7 ± 0.7% CER, lower than CCSUMSP's 32.7 ± 0.3%. The authors call CCSUMSP only "the strongest conventional baseline" (Results), meaning the strongest of the five specialised models. The review itself quotes BIOT-6D's 31.7% in the M06 section, so the Verdict and the M06 section disagree. On Garnett Dream CCSUMSP (30.1%) is the strongest rerun, and the lead there is 1.1 points.
   Fix: give the standing as 29.1% against BIOT-6D 31.7% (2.6 points, about 8% relative <!--calc-->) on The Little Prince, and 29.0% against CCSUMSP 30.1% (1.1 points, about 4% relative) on Garnett Dream. Cite BIOT (Yang et al., NeurIPS 2023) as a reference. Update `standing.prior_best`, `basis` and `short` to match.

2. **Major. The review misses a numerical integrity problem in the tables that carry the standing.**
   Text at fault: none (an omission). It affects every sentence built on Table 2: the standing, the 0.4-, 0.9- and 1.6-point gaps, and the 1.7-point context step.
   Evidence, from the target's own Tables 1 and 2:
   (a) In Table 1, BLEU equals 1 − CER/100 to three decimals in 38 of 39 model-by-corpus cells. Examples: CCSUMSP 33.7 → 0.663; BIOT-6D 32.5 → 0.675; CAGNNF 31.8 → 0.682. In Table 2 the same identity holds for all five specialised baselines and both CAGNNF variants. Examples: CCSUMSP 32.7 → 0.673 and 30.1 → 0.699; Context-CAGNNF 29.1 → 0.709. BLEU and CER are different metrics and do not sum to one.
   (b) The standard deviations do not fit that identity. CCSUMSP has CER ± 0.3 but BLEU ± 0.031. If BLEU were 1 − CER for every run, the BLEU spread would be 0.003.
   (c) Table 2 equals Table 1 minus exactly 1.0 CER point and plus exactly 0.010 BLEU, with identical standard deviations. This holds for EEG-to-Text, DeWave, Wave2Vec, EEG2TEXT, CCSUMSP, CAGNNF and Context-CAGNNF on both books. The shift differs only for the foundation-model rows. Character-level and sentence-level runs would not differ by a constant offset with identical spreads.
   Fix: add this to "Where the claims outrun the evidence" as a location-backed inconsistency (Tables 1 and 2). In the standing basis, say that the matched numbers rest on these tables. Add a question asking how BLEU was computed and whether the Table 2 entries are separate runs.

3. **Major. "The only earlier published result on these recordings" is wrong, and the review never asks whether the CCSUMSP rerun matches CCSUMSP's own protocol.**
   Text at fault: "the only earlier published result on these recordings, 6.38% BLEU-1 on one reader, shares no measure [3]". The standing basis repeats it ("the only earlier published ChineseEEG sentence result").
   Evidence: CCSUMSP itself (Huang, Wang and Luo, Information Fusion 119, 103022; online 2025-02) is a cross-subject Chinese EEG decoding framework. Its abstract reports improved cross-subject decoding accuracy and generalisation on the ChineseEEG dataset, so CCSUMSP published its own ChineseEEG result before the target. The review's Appendix lists CCSUMSP as "cited by the target without source text and unclassified". That leaves the "best prior" as the authors' rerun, with no check against the original paper's own numbers and protocol. The rerun is also asymmetric. The specialised baselines "were trained from scratch on the same data", while CAGNNF gets resting-state pretraining on HBN-EEG and HCP and masked-token pretraining on ChineseEEG (Methods, Training Strategy). The review raises only the asymmetry in the 100 calibration sentences.
   Later results: none found on this split. arXiv 2611.03623 (2026-11) is sentence retrieval, and the ChineseEEG-2 papers (e.g. arXiv 2607.25626, 2609.24095) use other recordings. So "today: no later result on this split" stands.
   Fix: name CCSUMSP's own ChineseEEG result and its measure. If its metric differs, say "no shared measure" for it too, rather than "only earlier result". State in the standing basis that the best prior is an author rerun, trained from scratch, without the target's pretraining stages. Add the pretraining asymmetry to the "Label matching (M03)" bullet.

4. **Minor. M06 `ahead` "by design": the closest source-space prior is missing, and the basis should be (c), not (a).**
   Text at fault: "ahead by design: 0 of 19 earlier EEG or MEG text generators decode from a source-space cortical representation (Appendix)". Also the Appendix: "the Unlocking study names source-space pooling only as others' work".
   Evidence: the "others' work" is Gideoni, Timms and Parker Jones, "Non-invasive neural decoding in source reconstructed brain space" (arXiv 2410.19838, v1 2024-10-20). It decodes speech-related targets from source-reconstructed MEG, so source-space input for non-invasive speech decoding existed before the target. It falls outside the inclusion rule because it does not generate text, which keeps the 0 of 19 count true. I found no earlier EEG or MEG open-vocabulary text generator that decodes from source space. Défossez-type MEG decoders, NeuSpeech, MAD, Brain2Qwerty, the "Unlocking" study and the MEG semantic-reconstruction decoder (2309.07701) all use sensor space; the latter cites a minimum-norm study only in its references. Under SKILL step 4, "a component that existed elsewhere but is first made to work for this task" is `ahead` under (b) or (c), not by design.
   The denominator is also small. The target's own baselines DeWave and CCSUMSP are unclassified, and several ZuCo text generators are absent from the population (e.g. CET-MAE, arXiv 2402.17433; Amrani et al., arXiv 2312.09430). DeWave is known to be sensor-space, so the absence claim survives.
   Fix: keep `ahead`, but rest it on (c), first source-space open-vocabulary text decoder from EEG or MEG. Name Gideoni et al. 2024 as the closest prior, with a citation. State the boundary (text generators only) in the same sentence.

5. **Minor. M12 "not reported": the reasoning misstates what the paper leaves out.**
   Text at fault: M12 row "Held-out readers, same books; no noise control | Held-out text or noise-input control | – | not reported", with the note "Text-disjoint test not stated". Also the Verdict: "the test sentences are not stated to be absent from training".
   Evidence: the paper does state the split. Held-out subjects are tested on "the remaining sentences", and every ChineseEEG reader reads the same two novels (Methods; [5]). Training readers therefore saw the test sentences: the overlap follows from the stated design and is not missing information. The noise-input control is a missing control, not an unreported condition.
   The review ties both to the headline result, which is exactly the case where rule 10 allows M12 a section or a `behind`. But `behind` needs at least 3 earlier comparable studies with a text-disjoint split or a noise control, with the best one read. Yin et al. 2023 and Jo et al. 2024 are read; a third, e.g. a sentence-disjoint ZuCo study before 2026-02, would be needed. The usual-approach cell "Held-out text or noise-input control" has no count, and a noise control is not the field's usual practice.
   Fix: write "test sentences were read by the training readers (same two books; Methods)" as a fact, marked <!--calc--> as inference. Either audit the M12 topic and grade it `behind` with the count, or keep `not reported` with a note saying the noise control is the missing element. Replace the usual-approach cell with a counted design or a plain description of the usual split.

6. **Minor. Table cell and tier mislabelled for M06.**
   Text at fault: "Sensor-space input (19 of 19) (19)" and `matched_tier` "pattern match (of 19 earlier text generators)".
   Evidence: the count appears twice. The Appendix says all 19 studies were classified by design, with keyword matches used only to screen, so the label "pattern match" misdescribes the tier.
   Fix: set `field` to "Sensor-space input" and the tier to unique studies, classified (19).

7. **Minor. A false "inconsistency".**
   Text at fault: "Results cite a t-test, the table notes a Wilcoxon test".
   Evidence: Methods says "paired t‑tests or Wilcoxon signed‑rank tests were used for group comparisons" depending on the data distribution. The two statements fit that rule.
   Fix: drop the clause, or replace it with finding 2, which is a real inconsistency.

8. **Minor. "Same-group priors: none" overlooks the encoder's own origin.**
   Text at fault: Appendix, "Same-group priors: none."
   Evidence: the NPI module comes from Luo et al., "Mapping effective connectivity by virtually perturbing a surrogate brain" (Nature Methods 2025, doi 10.1038/s41592-025-02654-x; target ref. 23). Co-author Changsong Zhou is an author of that paper. It is not a text decoder, so the count is unaffected.
   Fix: name it as a same-group method prior for the encoder, outside the text-generator count.

9. **Minor. The number of the error-informed correction is attributed loosely.**
   Text at fault: "the error-informed correction starts from 30.1% and 30.0%, Table 1's character-level values, although the error analysis is sentence-level".
   Evidence: the Results ("reduced the CER from 30.1 to 27.6 ... and from 30.0 to 27.5") do match Table 1. But the target text does not say that the error analysis is sentence-level: it classifies character errors (orthographic, omission, semantic) mapped to ERP windows.
   Fix: drop "although the error analysis is sentence-level", or cite the passage that says so.

## Other checks
- Numbers: 29.1/29.0, 32.7/30.1, 30.8/29.7, 31.7/31.3, Dice 0.63→0.88, 4.6 s, 0.433 BLEU, 6.38% BLEU-1, 2.71% vs 0.04%, and 11.6%/11.8% all match their sources. The arithmetic (3.6, 0.4, 0.9, 1.6, 1.7) is correct but rests on finding 1 for the standing. The quote "The decoder will predict next token regardless of encoded brain signals" matches arXiv 2312.10987. The quotes "on a speech perception dataset" / "on ChineseEEG" match Methods.
- Chronology: SemKey (arXiv 2603.03312) falls within ±6 months of 2026-08 and is correctly labelled [concurrent]. DELTA (2025-11), Kim et al. (2025-10), EEG2TEXT-CN (2025-06), Yin et al. (2023-12), Jo et al. (arXiv 2024-05) and Wang and Ji (2021-12) are correctly prior.
- Citations: all DOIs and arXiv ids match their titles. Venues and years are right (Jo et al.: Sci. Rep. 16, 350, 2026; Wang and Ji: AAAI 36(5) 5350-5358, 2022; ChineseEEG: Sci. Data 11, 550, 2024; CCSUMSP: Inf. Fusion 119, 103022, 2025).
- Format: English only. No banned or pipeline words before the Appendix or in the JSON values checked ("pattern match" appears only as a tier label). The body is about 6,990 characters, close to the 7,000 cap, so fixes 1–3 need offsetting cuts. `short` has no slot codes. There is no separate M12 section. All state-of-the-art cells are "–".

Count: 9 findings (3 major, 6 minor).
