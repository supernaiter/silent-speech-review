Evaluator: a language model separate from the writer

# Evaluation: speaker-independent-machine-lip-reading-with-speaker-dependent-viseme-classifiers (arxiv-1710.01122)

Sources checked: the target text and PDF figures (Figs. 2-4 rendered and read; Tables 3, 6, 8, 9, 10), Cox et al. 2008 (isca-cox08_avsp, Sec. 3, Sec. 4, Table 2), Petridis et al. (arxiv-1904.01954 v4, Table 4 and its text), Hu, Nie and Li (arxiv-1810.03414, AVLetters2 experiment and Table 5), Bear et al. 2014 (arxiv-1710.01093), the 2026 AVLetters2 study (bguir-2026-makarvsr), the three topic audits in the work dir, arXiv and Crossref records for the cited identifiers. check_review.py gives 0 FAIL, 1 WARN (read budget), body 6,733 characters.

Points that hold: the Fig. 2 values (cross-speaker cells about 0.01-0.07; guessing line about 0.04; own-speaker cells 0.18, 0.17, 0.45, 0.38), the Fig. 3 comparisons (0.24 and 0.23 against 0.18; 0.26 against 0.17; 0.31 against 0.45; shortfall at most about 0.14), the Fig. 4 averages (about 0.21, 0.23, 0.30), the Table 9 counts (24, 24, 14), the five-speaker corpus (Cox 2008 Sec. 2 and Sec. 3), Petridis 36.8% (mean of ten runs, max 42.6%, five folds, three training and one validation speaker, video only), and Hu et al. 75.87% (video-only input after audio-visual training, four training speakers). No later video-only result on the held-out-speaker protocol beats 36.8% in the collection (the 2026 CNN-RNN study reports 14.3%). Labels prior / [concurrent] / [later] are right for all ten references.

## Findings

1. **Major. The standing anchor of 0.21 is not the comparable Cox 2008 value, and the review contradicts itself.**
   Text at fault: Verdict, "whereas the group's 2008 recognisers trained on four speakers reached 0.21 mean accuracy on the held-out speaker [2]"; verdict.json `standing.prior_best` "0.21 mean accuracy ..." and `basis` "scored three times the paper's best unseen-speaker cell"; `short` "(about 7% vs 21% in 2008)"; M12 section, "The 2008 recognisers trained on four speakers reached 0.044 to 0.132 per held-out speaker (Table 2)".
   Evidence: Cox 2008 Sec. 3 gives 0.21 as "the maximum mean accuracy" over a sweep of 160 AAM feature/HMM settings, with Fig. 3(c) showing "the test accuracy of each fold for the best performing classifier settings". The settings were picked on the held-out results. The other Cox 2008 held-out-speaker figure is Table 2 (with feature mean normalisation): 0.0669, 0.0495, 0.132, 0.044, 0.121. Their mean is 0.083. That is the value Petridis et al. list for "AAM + HMM (Cox et al., 2008)" (8.3, Table 4), and Petridis is the review's own state-of-the-art source. The M12 section quotes the Table 2 range as coming from the same "recognisers trained on four speakers". A reader then sees a mean of 0.21 next to a per-speaker maximum of 0.132. The comparison is also lopsided in two ways. It sets the paper's best single cell (about 0.07, M3(3,4)) against a prior mean. The mean of the paper's twelve cross-speaker cells read from Fig. 2 is about 0.045, near the 0.038 guessing line. In addition, Cox 2008 averages over five speakers while the paper uses four, and it trains on four speakers while the paper trains on one.
   Fix: Anchor the standing on like-for-like means. Compare the paper's mean cross-speaker correctness, about 0.045<!--calc--> (Fig. 2; at most about 0.07 for one cell), with Cox 2008's held-out-speaker mean of 0.083 from Table 2 (listed as 8.3% by [3]). Mention 0.21 only as "the best of 160 settings chosen on the held-out folds". Rewrite `basis` without "three times". Change `short` to something like "Below the best for unseen speakers on AVLetters2 (about 4-5% vs 8% in 2008, 37% today) ...". "Below the best" still holds, with a smaller gap. Name the training-speaker difference (one against four) and the four-against-five speaker sets in `basis`.

2. **Major. The M03 verdict is `standard` even though the review's own counts meet the rule for `ahead` by design.**
   Text at fault: M03 section, "Crossing the map's source with the training speaker is the paper's real contribution ... Verdict: standard; only the origin of the borrowed classes is new." Appendix: "other talkers' confusion classes compared with a talker's own 0" (of 125).
   Evidence: SKILL.md step 4 says `ahead` (a) applies when none of the N earlier studies has the design and the deciding priors were read. Here the count is 0 of 125. The deciding priors [6] and [5] were read. Bear et al. 2014 builds per-talker maps but never applies one talker's map to another (checked: Sec. 5 and Tables 4-5 are talker-dependent only). The design is repeated across four talkers. The review gives the class-count confound (Table 9) as its reason to withhold credit. The rules say such confounds are separate findings and do not veto a design verdict ("standard is not a default").
   Fix: Option one is to set M03 to `ahead` under (a): "None of the 125 earlier decoders (Appendix) tests one talker's confusion-derived classes on another talker with test-talker training; [6] and [5] do not". Keep the class-count confound as a separate finding in the same section. Option two is to keep `standard` and say explicitly why the crossing is an analysis design rather than a change to the M03 component, so that the 0-of-125 count does not apply. As written, the verdict and the Appendix disagree.

3. **Minor. A factual misstatement in the M12 section.**
   Text at fault: "That undoes the title and the Sec. 6 claim: no map is tested in a recogniser that has not seen the test speaker."
   Evidence: Fig. 2 (DSD&D, Sec. 4.2) does test maps in recognisers that never saw the test speaker (Mn(n,q), n ≠ q). What is missing is a recogniser trained on several speakers, and any unseen-speaker result above chance. The Sec. 6 conclusion (degradation comes from the training data, not the map) rests on Fig. 3 against Fig. 2 and does not need multi-speaker training. The missing condition undoes the title and the abstract-level speaker-independence reading more than it undoes Sec. 6.
   Fix: "That undoes the title: no map is tested in a recogniser trained on several speakers, and the only unseen-speaker condition stays at chance, so Sec. 6 shows that maps transfer between speaker-dependent recognisers, not that any map supports speaker-independent recognition."

4. **Minor. The Speaker 1 text-versus-figure discrepancy is reported correctly but given more weight than it carries.**
   Text at fault: claims section, "Sec. 5 gives Speaker 1's result as 15.9%; Fig. 2-4 plot it at about 0.18"; first question.
   Evidence: In all three figures M1(1,1) is plotted at about 0.18, with a one-standard-error bar from about 0.145 to 0.217. Speaker 4's 38.4% in the same sentence matches its plotted point exactly, so 15.9% is a transcription inconsistency. The authors' point ("less than half of Speaker 4's 38.4%") holds with either value: 0.18 is below 0.192<!--calc-->. Listing it as a claim that "outruns the evidence" overstates it.
   Fix: Keep it as a one-line internal inconsistency and say it does not change the authors' comparison: "Sec. 5 gives Speaker 1 15.9% where Figs. 2-4 plot about 0.18, within its error bar; the 'less than half of 38.4%' comparison holds either way." Keep the question.

5. **Minor. The M08 class range in the table is wrong.**
   Text at fault: 13-components table, M08 "Viseme units, 12-17 classes".
   Evidence: Table 3 gives 12, 14, 17 and 15 visemes. Table 6 (pooled) gives 12. The Table 8 leave-one-out maps have v01-v11 for three maps and v12 for one, so 11-12 visemes.
   Fix: "Viseme units, 11-17 classes" (plus silence and garbage).

6. **Minor. The citation for [10] is out of date, and [8] lacks pages.**
   Text at fault: reference 10, "Hu, D., Nie, F., Li, X. ... *arXiv preprint*, 2018"; reference 8 has no pages.
   Evidence: Crossref has "Dense Multimodal Fusion for Hierarchically Joint Representation", ICASSP 2019, doi:10.1109/ICASSP.2019.8683898. The arXiv record for 1710.01142 gives AVSP/FAAVSP 2015, pp. 115-120. All other DOIs and arXiv ids match their titles (checked: 10.1016/j.patrec.2020.01.022, 10.1016/j.csl.2018.05.001 vol. 52 pp. 165-190, 10.1007/978-3-319-14364-4_22 pp. 230-239, 10.5220/0003731903220329 pp. 322-329, 10.1145/1027933.1027972 pp. 235-242; arXiv 1710.01122, 1710.01093, 1710.01142, 1805.02948, 1810.03414, 1904.01954).
   Fix: Cite [10] as ICASSP 2019 with its DOI, keeping arXiv:1810.03414. Fix the "(2018)" in the M12 state-of-the-art line, or keep 2018 as the first-public year and label it so. Add pp. 115-120 to [8]. Update the .bib and refs.json to match.

7. **Minor. The M12 population label is broader than "lip-reading decoders".**
   Text at fault: Verdict and M12, "at least 29 of 123 earlier lip-reading decoders train on several speakers and test on unseen ones".
   Evidence: The 29 include audio-visual recognisers whose held-out-speaker test is audio-visual: Seymour et al. 2007 (MSP stream weighting), Potamianos 2001 and 2003, the Dean 2007 fused-HMM papers and Huang 2005. The population rule explicitly admits AVSR. The count is a valid lower bound: 54 keyword matches checked, 69 decoders without a keyword match excluded. Spot checks of Tao and Busso 2014, Meier 1997 and Seymour 2007 confirm held-out speakers.
   Fix: "at least 29 of 123 earlier lip-reading and audio-visual decoders". Or give the visual-only subset count, if the denominator is meant to mean video-only recognition.

8. **Minor. The "today" line should carry its deciding conditions in one place.**
   Text at fault: Verdict, "today the best video-only result on that protocol is 36.8% [3] ([later])".
   Evidence: 36.8% is correct: the mean of ten runs, five folds, three training plus one validation speaker. This protocol trains on one fewer speaker than Cox 2008. The 75.87% of [10] uses video at test but audio in training, on a four-train split that is not stated as rotated. The M12 section gives these conditions, but the Verdict sentence and `standing.today` do not mention the validation speaker or the max of 42.6%.
   Fix: Add "(mean of ten runs; three training speakers)" to the Verdict clause. Keep [10] out of the "video-only" claim, as is done now.

9. **Minor. Process notes appear in the JSON `verification_status.open_items`.**
   Text at fault: "Fig. 2-4 values of the target are read from the figures."; "Hazen et al. 2004 is characterised from Cappelletta and Harte 2012 (Sec. 2)."
   Evidence: writer_lessons says process notes in JSON fields are stripped before publishing. These two items describe how the review was made, not open questions about the paper.
   Fix: Drop both, or recast them as paper facts: "Figure-only values: Figs. 2-4 give no numeric table." Keep the 29-lower-bound and the 15.2% items.

Count: 9 findings (2 major, 7 minor).
