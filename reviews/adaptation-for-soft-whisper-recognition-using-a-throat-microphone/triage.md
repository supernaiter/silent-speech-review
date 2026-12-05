# Triage of the evaluation

16 accepted, 1 rejected.

1. Accepted. Zheng et al. ASRU 2003 (read in full: bone-to-clean mapping learned from paired recordings, Sec. 5-6) and Graciarena et al. IEEE SPL 2003 (POF mapping from a stereo database, described in Graciarena 2004 Sec. 1) added as prior paired-channel designs that need both microphones at test. M02 usual approach is now 3 of 5 prior (transcripts only); simulated training data 0 of 5; the Verdict says the paper reverses the direction of prior stereo-trained mappings. M02 audit inclusion rule widened; plan, extra.json, slots, Appendix updated. Verdict stays standard.
2. Accepted. M12 prior population widened to Zheng 2003 (interfering talker present, Sec. 4.1), Graciarena 2003 (tank noise added and recorded in a tank cockpit) and Strand 2003 (earplug terminal in extreme noise, classified from its title). All 5 earlier conducted-sensor recognizers test noise; the three read in full (Nakajima 2003, Heracleous 2003, Zheng 2003) each do. This meets the three-paper rule for behind: M12 re-judged behind on the merits. Verdict, M12 section, table row, slots, verdict.json, extra.json and the M12 audit (suffixed keys) updated.
3. Accepted. The authors' own Sec. 3 statement that all steps except MLLR and FSA use the adaptation data of all test speakers is now quoted and credited in M02 and M03; Question 1 narrowed to which sentences fitted the phone transforms.
4. Accepted. New bullet: Table 3's diagonal pools to 58.8% (inference), which is Table 2's supervised-plus-unsupervised MLLR value, not its supervised 60.0%. The "spread larger than any later gain" clause removed.
5. Accepted in part. The untuned 18.8% WER is kept as an explicitly stated no-adaptation reference, now with year, air microphone, Irish-English read speech, 33 utterances per speaker and "no throat microphone"; open vocabulary noted in extra.json.
6. Accepted. M03 state of the art now says the 17 hours are whispered and normal speech (text, extra.json, audit).
7. Accepted. M12 state of the art now carries one speaker, 15 Japanese phrases, in-ear microphone, 80 dB(A), no adaptation; timing set to later; the Heracleous 2007 clause dropped from the body (kept as [later] in the Appendix).
8. Accepted. The Verdict and verdict.json now quote the authors' "potential advantage of noise robustness" (Sec. 3.1) and attribute the quiet-room design to Sec. 2.2.
9. Accepted. Itoh et al. 2001 reported as "design not reported" in both slots: M03 2 of 3 with a known design, M04 3 of 5 with a known design; "unclassified" removed.
10. Accepted. Tooling wording removed from the Appendix, review JSON, extra.json, plan.json and this review's audit entries ("more studies by full text"; tier "pattern match, unique studies"; the known-item note dropped). Wording inside published topic-table keys is kept unchanged, as required for those tables.
11. Accepted. The follow-up's concession is scoped to its own model choice, and its significance remark to its own smaller gains, in the body and verdict.json.
12. Accepted. M02 tier now stated as 3 of 5 prior, pattern match, unique studies; the known-item note removed.
13. Rejected. 12.9% CER is the configuration the abstract and Table 1 report as the paper's result; 12.8% is one initialisation variant in Table 2. The headline value with its conditions is kept.
14. Accepted. DOIs added for Heracleous ASRU 2003 (10.1109/ASRU.2003.1318406) and Heracleous 2005 (10.1145/1107548.1107577, pp. 93-97); target pages 1493-1496; Graciarena 2003 and Strand 2003 entries carry their DOIs.
15. Accepted. Role of the Jou 2005 read entry set to concurrent in the M03 entries; a read entry for Graciarena 2004 (concurrent, Sec. 1) added under this review's M12 key; Heracleous 2007 role set to later.
16. Accepted. The M02 inclusion rule and patterns copied into plan.json; "see audit" removed.
17. Accepted. The "controls are sound" sentence deleted.
