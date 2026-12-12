# Triage of the evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | MagTrack (JSLHR 2023, doi-10.1044-2023_jslhr-22-00319), Abstract: "The commercial electromagnetic articulograph achieved 64.53% from the same subject (66.73% using MagTrack data)"; a same-subject recognition comparison, later, outside the synthesis setting | Verdict sentence 4; M05 State of the art; M12 State of the art; next step 1; Appendix absence check with the synonyms; audit later list and synonym check; reference [4] |
| 2 | accepted | Gonzalez et al. 2017 Interspeech, Table 3: "PMA 5.56 4.50 23.77 13.23" (prior, several magnets) | Verdict sentence 1; M05 State of the art (best PMA value, not the latest); verdict.json standing; audit state_of_the_art moved to the 5.56 dB value, Lobato 2024 kept as the latest |
| 3 | accepted | Target §3.1: "The output dimension is 180 (60-dim. MCCs + ∆+ ∆∆)."; excitation predicted by Cao 2018 (Table 2), Gonzalez 2017, Gilbert 2017 (p. EL309), Taguchi 2018, Liu 2016 | M08 verdict changed to behind, new M08 section; slots note; question on the excitation of the §3.2 samples; Appendix M08 entry; audit m08_excitation_prior |
| 4 | accepted | §4.2 concedes different subjects and teams only; the sampling rate appears in §2.3 without discussion | Verdict sentence 3 |
| 5 | accepted | The bandwidth argument is reasoning, not arithmetic | M12 paragraph reworded as "likely ... would favour", calc marker kept only on the 11 kHz figure |
| 6 | accepted in part | Ahead by design is earned by the two-tracker and raw-versus-position comparison among synthesisers; kept "by design" (rule a), added which part is interpretable and that raw versus position is first only for synthesis | M05 verdict sentence; slots note |
| 7 | accepted in part | No full listener-test count over the 26 was made | M12 usual approach reworded to "the strongest earlier synthesisers"; table field kept without a count |
| 8 | accepted | Wu 2022 is EMA only, full coil set, one speaker | M12 State of the art cell set to "–" |
| 9 | accepted | Renderer appends the count | slots.json M05 field without the count |
| 10 | accepted | Body was close to the cap | body trimmed to 6,848 characters |
| 11 | accepted | Provenance wording in JSON and Appendix | open_items reduced to the bandwidth inference; "(confirmed)" and "seed" removed from the Appendix; reference [6] note "cited in §4.1 of the target" |
| 12 | accepted | §3.2 samples' excitation unstated | question added |

Counts: 10 accepted, 2 accepted in part, 0 rejected.
