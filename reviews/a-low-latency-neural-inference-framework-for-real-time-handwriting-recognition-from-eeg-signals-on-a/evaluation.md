Evaluator: a language model separate from the writer

# Evaluation: A low-latency neural inference framework for real-time handwriting recognition from EEG signals on an edge device

Target: doi-10.1038-s41598-025-24972-y (alias arxiv-2510.19832). Version check passed: the source text is the Scientific Reports 15:41040 article (Received 8 Aug 2025, Accepted 16 Oct 2025); arXiv 2510.19832 v1 was posted 2025-10-07 (arXiv API), so the first-public date and the ±6-month window (2025-04-07 to 2026-04-07) in the review are right. The numbers checked against the text are right: 89.83%, 88.84%, 914.18 ms, 202.62 ms, 5406.84 mJ, 1052.42 mJ, 72.62% vs 76.95%, 5.41× vs 5.14×, 41.25 ms vs 6.70 ms, LOSO 3.55%, 40 BPM to the 144th beat, 6 to 8 letters per session, TCNet 76.95% in Table 5, the "new benchmark" quote, the Fig. 6 caption on neighbouring letters, and reference 49 (EEG-TCNet). The comparator figures are also right: Yang and Ouyang, best 22.44% with 3.85% chance in random order; Soni et al., 81.80%, 5.80 ms and 22.68 mJ per word, posted 2026-09-15. The DOIs I checked resolve to the titles given.

## Findings

1. **Major: the M13 "ahead by design" ignores embedded EEG decoders that measure on-device latency and energy, and gives no reason for the narrow boundary.**
   Text at fault: "Ahead by design: none of the 159 earlier studies or the deciding prior has these measurements (Appendix), and they hold whatever the labels mean." The Verdict also says "On-device inference (M13) is ahead".
   Evidence: the authors call imagined handwriting "a form of motor imagery" (Abstract). Embedded scalp-EEG motor-imagery decoders with latency and energy measured on the device were published years earlier. Wang, Hersche, et al., "An Accurate EEGNet-based Motor-Imagery Brain-Computer Interface for Low-Power Edge Computing" (arXiv 2004.00077, first posted 2020-03-31), reports 101 ms and 4.28 mJ per inference on a Cortex-M4F, and 44 ms and 18.1 mJ on a Cortex-M7. The target's own reference 49 (EEG-TCNet, [12]) is from the same line of work. The rules say novelty counts precedents from any signal, or else the review must justify a narrower boundary in so many words. The review restricts M13 to "language decoders" without that justification. The design (feature or network inference on an embedded board, with latency and energy measured) is not new. What is new is applying it to an imagined-character task.
   Fix: either downgrade M13 to standard, or keep `ahead` only as "first demonstration for a language or character decoder". In that case, state the boundary and its reason in the M13 section, name Wang et al. 2020 as the prior embedded EEG decoder with measured latency and energy, and note that its per-inference figures (101 ms, 4.28 mJ) are far below 202.62 ms and 1052.42 mJ. Rewrite "they hold whatever the labels mean" as a claim about language decoders only.

2. **Major: the population of "159 earlier scalp EEG language decoders" is not a population of decoders, and the M12 and M13 table counts are keyword counts presented as design counts.**
   Text at fault: "of 159 earlier scalp EEG language decoders, one names embedded hardware"; "46 of 159 earlier scalp EEG language decoders state a randomized or pseudo-randomized class order"; table cells "Randomized class order, of 159 (46)" and "Off-device decoding, of 159 (159)"; slots.json M12 matched=46 and M13 matched=159.
   Evidence: the prior entries included in the M13 audit cover many records that are not scalp-EEG decoders:
   - reviews and perspectives (pmc-6174918-dsbci-review, doi-10.1016-j.tics.2023.08.014, pmc-4538954-innerspeech, doi-10.1109-msp.2024.3484629, pmc-10950764-speechimgrev, doi-10.1088-1741-2552-aae466);
   - perception, ERP or neurophysiology studies with no decoder (isca-colin01-mmnmcgurk, isca-calabresi07-srerp, pmc-3995015-deverp, pmc-5714499-efference, pmc-4465382-selfmon, doi-10.1016-j.nicl.2018.05.026, pmc-8346888-infantcodes, doi-10.1177-0165025417728582);
   - non-EEG decoders (pmc-11224314-imgchars, intracortical Utah-array spiking data; pmc-7116116-imaginedchars, high-field fMRI; doi-10.1038-s42003-024-06913-z, fMRI).

   The rules require decoders/systems only and exclude perception studies when the setting is production. The "159 of 159" figure for M13 comes from the absence of a keyword. No design was checked. The M13 audit also has `fulltext_pattern: null` and an empty `recall_sample`, so the absence claim has no recall sample of the kind the rules require.
   Fix: refilter the population to scalp-EEG decoders of imagined, inner or covert speech or characters, and recount both the denominator and the 46. Label M12 as a count of studies whose main text names a randomized order (keyword matches), or set matched=null. Set M13 matched=null, or report the absence as "0 of N report on-device latency or energy" with a recall sample. Do the same everywhere the number 159 appears (Verdict, M13, M12, Appendix, JSON notes).

3. **Major: a prior 26-letter handwriting EEG decoder is labelled [later] and left out of the standing and M12 comparison.**
   Text at fault: Appendix M06, "[later] [3] and four other 2026 studies". The M06 audit records doi-10.1109-tbme.2026.3691322 (Neural Spelling) as "later: 2026". The Verdict says the target "had no earlier result on the same task".
   Evidence: Neural Spelling (Jiang, Zhou, et al.) was first public as arXiv 2501.17489 v1 on 2025-01-29, more than 6 months before 2025-10-07, so it is prior. It decodes all 26 English letters from scalp EEG during handwriting (stylus writing, 32 participants, 25 trials per letter in cued trials with jittered fixation), with a top-1 accuracy of 33.10% ± 11.54% in the TBME version. It is executed rather than imagined writing, so the "no earlier result on the same task" sentence can stand. However, it belongs in the M06 population (whose inclusion rule covers executed handwriting), which makes 5 prior decoders, not 4. It is also the strongest prior evidence for the M12 argument: a trial-based 26-letter EEG design reaches about a third of 89.83%.
   Fix: relabel it as prior and cite it with arXiv 2501.17489. Add it to the M06 population (5 prior) and to the M12 comparison as the prior trial-based 26-letter handwriting benchmark, using the v1 numbers if they differ. Check the other 2026 records in the population for earlier preprints in the same way.

4. **Minor: an M06 usual-approach paper is not a character decoder.**
   Text at fault: "CSP features into an SVM [8]; none of the three earlier character decoders read classifies raw EEG"; table "of 3 read (3)", tier "confirmed".
   Evidence: Tong et al. 2023 (Sec. 2.2) classifies speech-and-write imagery of one cue ("yòu shǒu") against left- and right-hand motor imagery, a binary paradigm comparison. It does not classify characters, so it fails the stated inclusion rule ("decoders that classify written characters"). Pei and Ouyang and Ullah and Halim were read only at the abstract level, yet the tier is "confirmed".
   Fix: drop Tong from the M06 population, or describe it as a paradigm study. Recount the design count with Neural Spelling added (finding 3). Mark the tier for the abstract-only papers accordingly.

5. **Minor: inferences are marked as arithmetic and stated as facts.**
   Text at fault: "are amplitude and slow-spectrum statistics that also drift between recording blocks<!--calc-->" and "so the classifier can recognize the block<!--calc-->".
   Evidence: neither sentence is arithmetic. The first is an empirical claim about EEG nonstationarity with no citation. The second is conditional on a window-level split that the paper does not state.
   Fix: remove the calc markers. Word both as inferences: "could also track…", "if the split is by window, adjacent seconds of one block…". Cite a nonstationarity or block-confound source for the first, or drop it. Add <!--calc--> to "chance for 27 classes is 3.70%" and drop the [3] citation there, because the figure is 1/27.

6. **Minor: an internal inconsistency in the paper is missed.**
   Evidence: in Tables 2 and 5, EEdGeNet on raw data has accuracy 43.63 ± 2.77, but recall 46.63 ± 3.44 and a 95% CI of [43.19, 50.08] that is not centred on 43.63. Every other row has recall equal to accuracy and a centred CI, which suggests 46.63 is the correct accuracy.
   Fix: add this to the "Inconsistencies" bullet.

7. **Minor: the body is over the length cap.**
   Evidence: the text before "## Appendix" is 7,476 characters (7,421 without comments), above the 7,000 limit.
   Fix: trim about 500 characters, for example the duplicate 89.83 vs 20% framing between the Verdict and the M12 state-of-the-art line, or the "Real time" sentence, which appears in both the Verdict and the claims section.

8. **Minor: the M12 state-of-the-art cell compares a protocol with a result from a different setting.**
   Text at fault: table M12 "About 20%, random order ([concurrent])" and "more than four times below 89.83%".
   Evidence: Yang and Ouyang use 5 participants, per-subject validation with the maximum over folds (its own caveat, noted in the wiki registration), and capital letters. The comparison mixes protocols, and a concurrent study is not "state of the art".
   Fix: keep the cell, but name the conditions (5 participants, per-subject, 26 classes, chance 3.85%, randomized order), or use "–" and leave the contrast in the prose. With finding 3, the prior Neural Spelling result (26 letters, trial-based, 33.10% top-1) is the better anchor.

9. **Minor: a concurrent same-task speller is mentioned but not cited.**
   Text at fault: Appendix M06, "and a [concurrent] speller".
   Evidence: the audit identifies it as "Mind-pinyin speller…EEG-based imagined handwriting", Expert Systems with Applications, doi:10.1016/j.eswa.2025.129999 (Crossref issue 2026-03). It is an imagined-handwriting EEG decoder in the concurrent window, but it has no reference entry. The Verdict also calls Yang and Ouyang "the only randomized-order study of the task" (verdict.json basis) without checking this paper.
   Fix: add a reference entry labelled [concurrent], and either check its protocol or soften "only".

10. **Minor: a reference year is inconsistent.**
    Text at fault: ref 11, "*Cognitive Neurodynamics*, 2022, 17, 373-384".
    Evidence: volume 17(2) is the 2023 issue (Crossref published-print 2023-04). The 2022 date is online-first.
    Fix: use 2023, or write "2022 (online), 17, 373-384 (2023)" for consistency with the other references.

11. **Minor: JSON carries tier notes.**
    Text at fault: slots.json M02, M09 and M10, `matched_tier: "slot_filled (sparse; not a field-practice count)"`.
    Evidence: this is a parenthetical process note inside a published JSON value.
    Fix: use the plain tier label "slot_filled".

Count: 11 findings (3 major, 8 minor).
