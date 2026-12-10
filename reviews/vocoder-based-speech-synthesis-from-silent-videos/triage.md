# Triage: Vocoder-Based Speech Synthesis from Silent Videos (revision of 2026-12-11)

Evaluation: vocoder-based-speech-synthesis-from-silent-videos.eval.md (21 findings, 5 major). Each finding was checked against notes.json and, where needed, the source passage.

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Mira et al. Table III lists Vocoder-based at 22.14% against 21.11% for the GAN (notes mi1), and Table VII lists 55.23% against 37.10% for unseen speakers (mi3). The WER order reverses between the two re-scorings. | Verdict sentences 1-3; M06 section; standing (rests on ESTOI); `short`; slots M06 note; en.key_result |
| 2 | accepted | Kefalas Table IV gives 4.07% for the end-to-end WGAN of 2022, which is trained on paired GRID data only; 3.67% uses about 3,500 h of audio pre-training (a1, a3). Mira et al. added as a reference. | Verdict; M06 State of the art; M06 table cell; standing.today; audit state_of_the_art (4.07, extra-data value in metric); refs.json |
| 3 | accepted | The vid2voc-M row (t39, 0.448) is the label-matched row. The released samples have ESTOI 0.455, so they are the transcript-trained model and no label-matched WER exists. | Verdict sentence 1; M06 section; slots M06 note; standing.paper |
| 4 | accepted | Ephrat Sec. 6.1 uses S1-S4 (e1); 0.462 is reached on S2 and S4 (e2). | M06 section; standing.basis |
| 5 | accepted | At the target's time: 0 of the 10 prior video synthesizers use a text loss on a shared encoder (LipSound's CTC is a second stage; Kumar 2018's classifier is separate); 1 synthesizer (Toth 2018) among 6 prior keyword-matched studies. Recorded in the M02 audit under a slug-suffixed key. | M02 Usual approach; table cell; Appendix M02; extra.json |
| 6 | accepted | The EMG value is another review's top-level state of the art. | extra.json M02 state_of_the_art set to Kim 2023 (noted as a different corpus); slug key in the M02 audit |
| 7 | accepted | The quotes come from the target text; the pid was wrong. | t34-t37 and t62 now point to isca-michelsanti20-vid2voc; verify_quotes now finds them (115 found, 0 missing) |
| 8 | partly | The preferred option (slug keys only in the shared table) fails check_review's ahead gate: the shared table's read entries from other reviews (23 deciding priors) would all have to be cited (tested). | Fallback used: the separate topic file is kept; a slug-suffixed pointer key `prior_time_topic_<slug>` was added to a fresh copy of components/M06/video-to-speech-synthesis.json (origin/main 9e5b83e, slug kept in used_by) at components-append/M06/; the Appendix names the shared table as the source of the all-years counts |
| 9 | accepted | Sec. 2.3: "The video encoder is inspired by [17]" (t90); Sec. 2.2: preprocessing "As in [17]" (t91). | M06 heading, cell and attribution sentence; Verdict sentence 4 |
| 10 | accepted | No run spread is published. The label-matched gap (0.119) is far larger than the 0.016 range among the four configurations, and it survives the independent re-scoring. | M06 section |
| 11 | accepted | — | "halves" removed; calc markers added in the Verdict and M06 |
| 12 | accepted | t77: no seeds or repetitions are reported. | "no repeated runs reported" in the Verdict, M02, slots M02/M12 and en.limitations; sign-consistency sentence restored |
| 13 | accepted | Sec. 3.2 quotes (t68, t92). | Claims bullet 3 credits the authors and adds both re-scorings |
| 14 | accepted | Decisions for all 187 candidates, taken from the decided population at the 2020-10 cutoff and regrouped for this target's window (109 excluded with reasons, 78 included). | M06 audit `population_decisions_<slug>`, `decision_counts_<slug>`; Appendix |
| 15 | accepted | Sec. 2.2: "As done in [27]" and "as in [28]" (t93). | M06 audit `same_group`; Appendix; M06 Usual approach |
| 16 | accepted | — | Appendix recall wording; audit note |
| 17 | accepted | — | claims.md rebuilt and remapped (row for Ephrat with e1/e2; Table 2 / t94 for the shared targets; Sec. 2.1 for the grammar) |
| 18 | accepted | — | notes question reworded |
| 19 | accepted | Target Sec. 2.4: WORLD synthesis. | row and <slug>.json evidence statement; expert_true_value qualified for seen and unseen speakers |
| 20 | accepted | DOIs and pages taken from the reference entries of related published reviews. | Ref Vougioukas: pages 4125-4129, arXiv 1906.06301, first public 2019-06; Kim: DOI 10.1109/ICASSP49357.2023.10095582; Mira added |
| 21 | rejected | Lip2Wav's 0.535 was dropped from the Verdict to keep the body below the cap. It remains in standing.today, and Lip2Wav stays in the Appendix as [concurrent]. | — |

Gates after triage: check_review 0 FAIL, 1 WARN (10 papers read besides the target, from read entries in the shared M02 table); verify_quotes 115 found, 0 missing; audit_tally 0 FAIL for both audits. Body length 6,721 characters.
