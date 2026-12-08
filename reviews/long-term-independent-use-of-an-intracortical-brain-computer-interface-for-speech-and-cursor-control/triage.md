# Triage

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Target Methods: "Unlike the linear decoder, the RNN was not updated online during calibration" (after day 654); the daily task trains the click decoder and normalization. Wilson 2023 Results: an open-loop block each day, research sessions, no click decoder; Jarosiewicz 2016 Abstract: 11 research sessions over 29 days. Only 2 comparable 2D cursor precedents, so the rule for "behind" is not met. | M03 verdict changed to standard (Verdict, M03 section, slots.json, verdict.json, extra.json); new notes t50, c25, c26 |
| 2 | applied | Discussion sentence quoted in full ("independent and stable long-term use"); Dekleva Methods: 18 self-run home sessions. The full "none to our knowledge ... simultaneously" clause is quoted. | M13 paragraph 3 |
| 3 | applied | Results: "As of 22.6 months after the implant surgery, he had accumulated more than 3,800 h of BCI use"; usage before day 281 needed a research assistant; Discussion: 364/397 days after independent use. The 15x ratio is removed. | Verdict sentence 2; M13 State of the art; en.session; note t51 |
| 4 | applied | Methods: "... incentivizing accurate reporting" and "we did not have a way to independently check the ground truth of independent use sentences"; Card 2024 Fig. 4 legend: 925 sentences with known true labels. | Verdict last sentence; claims bullet 1; needs-next M12; notes t52, t53, c24 |
| 5 | applied | M12 had no section; Card 2024 already used self-reports (52.9% and 32.3%). | M12 removed from incidental (extra.json, plan.json); slots.json M12 field, note and state-of-the-art cell; note c30 |
| 6 | applied | Wairagkar Methods: the Transformer predicts "spectral and pitch features". The verdict basis is now that the change is not tested with repetitions. | Verdict sentence 4; M06 section; slots.json M06 note; note c28 |
| 7 | applied | Results: vocalized >99%, silent 96.5%; the speaking mode for 99.2% is not stated. The 68% clause is dropped. The audit state of the art is now Card 2024 (role sota), and the target is listed with role target. | M06 State of the art; table; M06 audit; extra.json |
| 8 | applied | Methods: a threshold of about two thirds marks the lower bound of "mostly correct"; Results list strategy, length and system updates themselves. | Claims bullets 2 and 3 |
| 9 | applied | Target 1.67 ± 0.21 equals Singer-Clark's preliminary blocks (c20). | Gaze bullet dropped |
| 10 | applied | Fogg Methods: "All self-generated speech trials with T21 were closed loop and collected during research sessions". | M13 State of the art; refs.json note; note c29 |
| 11 | applied | Singer-Clark gives "independently" for self-directed computer use, with no statement of researcher absence (Abstract, Results 3.5). Reclassified as staff-run at home, not merged, because its cursor design is distinct. | Audits (independent 3, staff-run 34, home 7); Verdict; M13; Appendix; slots.json M13 matched 34 |
| 12 | applied | Brandman 2018 lists Brandman, Stavisky and Hochberg (author list checked). Jarosiewicz 2016 and Wilson 2023 are BrainGate2 studies, listed as same trial rather than same group. | Appendix; M03 ("two from its own trial"); refs.json notes |
| 13 | applied | Read Wilson Results (open-loop block each day), Jarosiewicz Abstract (11 sessions, 29 days) and Fan Methods (15 sessions); recorded in read_fulltext. The Appendix lists now say "Read:" with the passages read. | Audits; Appendix; extra.json reading |
| 14 | applied | Fan Methods: "15 evaluation sessions in total"; Wilson: research sessions over one month. | M03 State of the art; table cell |
| 15 | applied | The audit design is "neither term", which includes "not stated". | M03 Usual approach; Appendix M03 |
| 16 | applied | Discussion: "It involved a single participant". | Verdict sentence 1 |
| 17 | applied | The cursor throughput is not about the speech decoder. | Sentence dropped from M06; c18 and c20 moved to M03 |
| 18 | applied | The audit, table and text now all use Wilson 2023 for the M03 state of the art; Fan is a prior in the text. | M03 audit; slots.json; extra.json |
| 19 | applied | Target ref. 14 is Weiss 2019; Jarosiewicz 2016 builds on Jarosiewicz 2015. | Appendix |
| 20 | applied | Sample redrawn (seed 2) from 190 term-search hits outside the population with an implant term: 0 new studies, 1 later report of an included study (nighttime use of the Utrecht ECoG system, 2026), merged. | Audits recall_sample_check; Appendix; extra.json |
| 21 | applied | Internal rule wording removed. | M13 paragraph 3 ("too few to call it behind") |

Accepted 21, rejected 0.
