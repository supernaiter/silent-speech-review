# Triage of the evaluation (19 findings)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Li Table 3 ("Only sEMG 10.52") and Bhadra Methods train separate EMG-only classifiers; target App. D: "either EEG or EMG is fed into the EEG encoder" (t92). The new design is the reference fed to the EEG-trained encoder. | Verdict s3; M12 heading, usual approach, verdict line; Appendix M12 design classes ("separate EMG-only decoder 1, reference fed to the EEG decoder 0"); slots M12 choice/note; verdict.json position |
| 2 | accepted | Sec. 3.1.3 adaptive filter (t6) applies to all models; Table 4 row "–" shows the encoder responds to EOG/EMG input, not that EEG accuracy uses residual artifact. Reading-gaze confound added as inference. | M12 paragraph (filter credited, "uses eye and lip signals" replaced); claims item 1 reworded; Verdict s4 limited to top-10 |
| 3 | accepted | Dash et al. read (k1-k3): 5 to 70 trials per phrase, 4 subjects, MEG, saturation after 40 trials. Yi et al. read (w1, w2): 50 to 950 trials per stimulus, 25 participants. Twotalker names training size only for earlier work, reclassified as mention (21 mention, 3 within-participant, 3 across-participant). Three within-participant designs repeated in several participants exist, best comparable (Dash, articulation) read, so "behind" kept; Défossez marked MEG. | M03 usual approach and verdict line; Verdict s2; Appendix M03; audit designs, read list, note; slots M03; verdict.json; refs (dash2018determining, yi2017vowel; DOIs checked) |
| 4 | accepted | Sec. 6 line 457 names no metric; Table 5 is top-10 and swaps the dataset labels against Table 1 and Sec. 6; hours 1.01/2.20 against 6.7/19.2. | Verdict s5; claims item 4; question 1; notes t102 |
| 5 | accepted | Inoue Sec. 2.2.4 pools "a large-scale dataset including those described in [15]" ([15] = target); 56.6% is the Cross-Task 64-word closed set; chance 1/64 (inference). Kept as state of the art with conditions named, since it is the only later training-amount result. | M03 state of the art; table cell; slots M03 sota; extra.json metric; notes i10, i11 |
| 6 | accepted | Recount by unique study key: 45 studies = 2 prior included, 2 prior excluded, 5 concurrent, 35 later, 1 target; arxiv-2501-04359-augvae aligned with its 2025-01 version (concurrent). Usual design given at the target's time (2 of 2); state of the art for this topic set to none, not the target. Published table values kept unchanged; additions under slug-suffixed keys. | Appendix augmentation entry; audit decisions/tally/state_of_the_art (slug keys); extra.json topic |
| 7 | accepted | Boundary justified in one clause; imagined-speech EMG checks counted as precedents. | Appendix Setting |
| 8 | accepted | Population phrased as "found by the term search"; one tier word ("confirmed") in table, Appendix and slots. | M03 usual approach; Appendix; slots matched_tier |
| 9 | accepted | Inoue Fig. 5: pooled training, 11 participants, 64 words; chance added as inference. | M12 state of the art |
| 10 | accepted | Ballyk not read for this review and on a different task. | Sentence and reference removed; augmentation topic has no state of the art |
| 11 | accepted | The speaking-versus-listening comparison is in Sec. 6, where the authors write "the task difficulty of speech decoding may be harder than that of listening" (t101). | Claims item 3 |
| 12 | accepted | 3.7/76.0 = 4.9%, 7.0/76.0 = 9.2% (inference). | M03 paragraph |
| 13 | accepted | Only top-10 links Table 2 and Table 4. | Verdict s4 limited to top-10; claims item 1 marked inference |
| 14 | accepted | Later same-group papers: Inoue et al. 2025 (Interspeech), Sato et al. 2026 (1000-hour dataset); listed as plain data, not cited (length). "Searched collection" removed. | Appendix Setting |
| 15 | accepted | Target text has no Accou or VLAAI citation. | Appendix Setting |
| 16 | accepted | Published version folder doi-10.1038-s42003-025-07464-7 exists. | refs.json pid for Bhadra |
| 17 | accepted | Process wording removed from text and from values of the new topic files ("term search", "Read:", no folder counts, no table provenance notes, "Versions of one study count once"). The reused published topic file keeps its own published values. | Appendix; extra.json setting; audit scope/via values |
| 18 | accepted | DataCite record of 10.48550/arXiv.2407.07595 matches title and year. | refs.json target doi; row doi |
| 19 | accepted | Citation keys added for all named priors. | verdict.json position |

Counts: 19 accepted, 0 partly, 0 rejected.
