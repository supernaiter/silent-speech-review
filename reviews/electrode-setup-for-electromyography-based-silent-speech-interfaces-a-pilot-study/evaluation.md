Evaluator: a language model separate from the writer

# Evaluation: Electrode Setup for EMG-Based Silent Speech Interfaces: A Pilot Study (doi-10.3390-s25030781)

Files read: `<slug>.md`, `verdict.json` (identical to `<slug>.verdict.json`), `<slug>.slots.json`, `<slug>.json`, `<slug>.audit/M05-emg-speech-electrode-subset.audit.json`. Sources checked: the target's text (`papers/doi-10.3390-s25030781/source/text.txt`, `article.xml`), Salomons 2023 Appl. Sci. (`doi-10.3390-app13137746`), Salomons 2023 Interspeech (`isca-salomons23_interspeech`), Meltzner 2018 (`doi-10.1088-1741-2552-aac965`), Meltzner 2017 (`doi-10.1109-taslp.2017.2740000`), Deng 2014 (`isca-deng14b_interspeech`), Zhu 2021 (`doi-10.1088-1741-2552-abca14`), del Blanco 2026 (`arxiv-2606.09667`), Hwang 2026 (`arxiv-2602.06460`); Crossref for all DOIs, arXiv API for both arXiv ids. No `linkedin.txt` exists in the work dir.

Gate-style checks that pass: body length by the check_review.py rule ([[n]](#ref-n) counted as [n], comments dropped) is about 6,850 characters (within 2,500-7,000); no banned or pipeline words before the Appendix ("pattern match", "slot-filled", "ledger", "wiki", "(inference)" absent there); no M12 section; `short` has no slot codes; state-of-the-art cells are "–" except M05; `<!--calc-->` present on the 255-subset figure (2^8 − 1 = 255, correct); window labels (prior < 2024-07, concurrent 2024-07 to 2025-07, later after 2025-07; target epub 2025-01-28) are right for every cited work; all quoted strings checked ("may not guarantee finding the best performing subset", "individually", "Optimal setup", "more than the number used in related studies", "the most accurate") occur in the sources; 48.42% = "all the channels except FRT" (nine channels incl. SBO), Table 3 durations, 40 mm / 24 mm, Table 1 counts all match.

## Findings

1. **major — Meltzner 2018 subset search was not on 19 subjects; the "6 to 19 speakers" range is wrong (Verdict, M05 section, M05 verdict line, audit verdict).**
   Text at fault: "four earlier studies scored channel combinations with trained recognizers on 6 to 19 speakers"; "Meltzner et al. scored all 2,047 subsets of 11 sensors on 19 subjects (best 10.4% WER with 8 sensors)"; "four read priors score channel combinations across 6 to 19 speakers"; audit: "best read: Meltzner 2018, all 2047 subsets of 11 sensors on 19 subjects".
   Evidence: Meltzner 2018 (Methods) has 19 subjects in total split over three corpora: Corpus 1 n = 9, Corpus 2 n = 4, Corpus 3 n = 6. The 11-sensor DE 2.1 setup was used for Corpus 1 and 2 only; the subset passage ("Final system", directly after the Corpus 2 HLDA analysis) says only "averaged across all speakers" and never states how many subjects entered the 2,047-subset search. The other three priors: Deng 2014 six speakers; Meltzner 2017 n = 7 for the subset WERs; Zhu 2021 12 subjects. So the supported range is 6 to 12, with Meltzner 2018 unstated (at most 13 subjects had 11 sensors).
   The `behind` verdict itself survives (4 read priors that score combinations on more than one speaker vs one speaker with single-channel scores; rule of ≥3 met), but the stated scale of the best comparator is wrong.
   Fix: "on 6 to 12 speakers" and "Meltzner et al. scored all 2,047 subsets of their 11 sensors (best 10.4% WER with 8 sensors; the number of subjects in the subset search is not stated, the 11-sensor corpora hold 9 and 4 subjects)". Consider naming Zhu 2021 (sequential forward selection over 120 sites, 12 subjects) as the closest comparator, since like the target it explores sites rather than subsets of a fixed array.

2. **major — "No later study reports this measure" is false; today's standing is missing.**
   Text at fault (Verdict sentence 1, verdict.json `standing.basis`, `standing.today: null`): "no later study reports this measure, and the set's later use gives 83.2% WER for EMG-only silent speech synthesis [3] [later]".
   Evidence: the cited del Blanco 2026 [3] reports, in the same Table III that gives 83.2% WER, "%Phone Acc." for frame-level phone labels obtained with the Montreal Forced Aligner ("a set of 29 phones plus an additional silence token", Sec. IV), on the ReSSInt eight-channel set: sEMG-only 63.6 ± 0.6% (w/o random masking, the same row as 83.2% WER) and 58.4 ± 0.6% (full model); multimodal 76.3%. Conditions differ (silent utterances, laryngeal multi-speaker training, deep model, 30 classes incl. silence, bootstrapped 95% CI), but it is the same group, same sensor set and same frame-level phone-accuracy family — closer than the WER the review chose.
   Fix: replace the clause with "a later study of the same group on the same eight-channel set reaches 63.6 ± 0.6% frame-level phone accuracy from silent sEMG alone (30 classes incl. silence, multi-speaker deep model) [3] [later]", fill `standing.today` with that line and its conditions, and add 63.6% to the M05 state-of-the-art cell or drop the WER from the Verdict.

3. **major — Target's author list includes the academic editor.**
   Text at fault: byline and ref 1 "Salomons, I., del Blanco, E., Navas, E., Hernáez, I., Agostini, V." (also in `.bib`, `.json`, `.refs.json`, `refs.json`, `.row.json`).
   Evidence: Crossref lists four authors (Salomons, del Blanco, Navas, Hernáez); `article.xml` gives Valentina Agostini with `<role>Academic Editor</role>`.
   Fix: drop "Agostini, V." everywhere.

4. **minor — "The only earlier result on the same measure" omits the group's Interspeech 2023 study.**
   Text at fault (verdict.json `standing.basis`): "The only earlier result on the same measure, features and classifier family is the group's 2023 study".
   Evidence: Salomons et al., Interspeech 2023 ("Spanish Phone Confusion Analysis for EMG-Based Silent Speech Interfaces", `isca-salomons23_interspeech`), same eight channels, TD features, LDA, feed-forward network, frame-based accuracy: mean test 35.98% over 28 sessions of six speakers, with a most-frequent-class chance of 13.10% test. It is lower, so "level with the best" stands, but the basis sentence is wrong, and the chance figure answers part of Question 4.
   Fix: "The best earlier result on the same measure … is the group's Appl. Sci. 2023 study (their Interspeech 2023 analysis gives 35.98% mean test accuracy over 28 sessions, chance 13.10%)"; optionally sharpen Question 4 to cite that chance level.

5. **minor — "Level with the best" needs two conditions stated.**
   Text at fault: "the pilot reaches 48.42% with nine channels … level with the same group's earlier result … (best session 50.54%, mean 41.68 ± 6.14% …)".
   Evidence: 48.42% is "the highest test accuracy" among three classifiers chosen on the test set (Sec. 3.2), while Appl. Sci. 2023 reports one network per session; and the 2023 eight-channel set is the output of this pilot (Appl. Sci. 2023, Sec. 2.1.2: "performed a pilot study"), so the earlier publication is downstream of the same experiment. "Level" is a fair reading (inside the 24.72-50.54% session range, above the mean), but a reader cannot see that the number is a best-of-three on test.
   Fix: add "best of three classifiers on the test set" after 48.42%, and say once that the 2023 set came from these pilot sessions.

6. **minor — `short` contradicts the review's own anchor.**
   Text at fault: "the final eight-channel set is never tested".
   Evidence: the review's standing anchor [2] tests that eight-channel set on 16 sessions (41.68 ± 6.14%).
   Fix: "is not tested in this paper".

7. **minor — Meltzner 2017 "four sensors per person" misstates the subset design.**
   Text at fault: "in laryngectomy speakers, four sensors per person gave 13.6% WER against 10.3% for eight (n = 7)".
   Evidence: the Abstract says "4 locations per individual", but Results say 13.6% is the mean WER of one common subset {2,5,6,8} "the most effective for the largest number of subjects (3)"; per-subject custom subsets are a separate analysis.
   Fix: "the best common four-sensor subset gave 13.6% mean WER against 10.3% for all eight (n = 7)".

8. **minor — Muscle-naming inconsistency is in the Discussion too.**
   Text at fault: "The Abstract lists the depressor labii superioris; Table 2 names the same DLI channel depressor labii inferioris."
   Evidence: Sec. 4 also writes "the depressor labii superioris (DLI)"; Appl. Sci. 2023 (Sec. 2.1.2) lists "Depressor labii inferioris (channel 4)".
   Fix: "The Abstract and Sec. 4 name the depressor labii superioris; Table 2 and the group's 2023 paper name the same DLI channel depressor labii inferioris."

9. **minor — The usual-design count carries a mislabelled tier.**
   Text at fault (Appendix): "Usual design at the target's time: search over trained models, 5 of 14 (pattern match, unique studies)"; `.slots.json` M05 `matched_tier: "pattern match (unique studies)"`; `.json`/`extra.json` `"tier": "pattern match, unique studies"`.
   Evidence: the 14-member dated population in the audit was assigned designs from the sources (each member has a `source` location such as "read (Sec. 4.3)"), so the 5/14 count is a design count, not a keyword count. The label understates it and puts "pattern match" in published JSON where it is not the rendered matched_tier of a keyword count. The Appendix's "pattern match 42 unique studies (all years, main text)" is a keyword count and may keep a plain label ("keyword matches").
   Fix: label the 5/14 count "design count, unique studies" in the Appendix and the JSON tier fields; write "keyword matches 42" for the candidate count.

10. **minor — "More than the number used in related studies" critique attacks a sentence the authors already scoped.**
    Text at fault: "It holds only within muscle-targeted setups; the paper's own Table 1 lists 8 monopolar electrodes, 11 bipolar bars and 120 high-density electrodes."
    Evidence: Sec. 4 lists the comparison set explicitly as refs [13]-[26] (the muscle-targeted section of Table 1), i.e. the authors restrict it themselves. The real overreach is that the sentence implies novelty while Meltzner 2011/2017 (8 bars) and Gaddy (8 electrodes) in the same Table 1 already used eight channels.
    Fix: "The authors compare only with the muscle-targeted studies [13]-[26]; region-targeted setups in their own Table 1 already used eight (Meltzner 2011, 2017; Gaddy and Klein) or eleven channels."

Count: 10 findings (3 major, 7 minor).
