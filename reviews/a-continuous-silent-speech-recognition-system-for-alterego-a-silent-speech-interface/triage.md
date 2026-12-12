# Triage of the evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Sec. 4.3 calls 16.4% (no language model) and 11.4% final, while Table 5.1 and Sec. 4.2.3 give 14.8% and 10.7%. Sec. 3.3 says test sets were evaluated during training, so 14.8% is no cleaner than 10.7%. | Verdict sentences 1 and 4; M06 State of the art; M12 closing sentence (16.4% is the conservative value); verdict.json short and standing.paper |
| 2 | accepted | Sec. 3.3 states that test sets were evaluated during training, not that they were used for selection. | M12: selection worded as suggested by the two "final" values |
| 3 | accepted | Sec. 4.3 only says "the sentences in the dataset of interest". Sec. 3.2.3 says the sentences share very few bigrams, which makes inclusion of the test sentences an inference with a stated argument. | M12 paragraph rewritten as an inference; Verdict sentence 4; verification_status open item; new notes entry t45 |
| 4 | accepted in part | Elmahdy and Morsy reach 9.44% with the microphone alone and 8.44% with one EMG channel, on murmurs at 12 ± 2 dB. Their study stays in the count, because the inclusion rule names murmured speech, but it is now flagged as a boundary case. | Verdict sentence 2; M06 transplant paragraph; Appendix; audit reason |
| 5 | accepted | Under rule 7, a first demonstration needs repetition across users or sessions, which the thesis lacks. | M06 verdict reasoning |
| 6 | accepted | The PMLR 116 page (kapur20a) shows Kapur, Sarawgi, Wadkins et al.: 15 sentences from 3 MS patients, accuracy 0.81, ML4H workshop December 2019. | Appendix [concurrent] 1; claims-outrun bullet on ALS/MS; refs; audit; notes entry c1 |
| 7 | accepted in part | Hueber 2010 and the Silent Speech Challenge use ultrasound together with lip video. The inclusion rule is reworded rather than excluding them. | Appendix rule and M06 Usual approach: "non-video sensors, alone or with lip video" |
| 8 | accepted | The source has a lower-case "this" in the quoted sentence. | Claims-outrun bullet |
| 9 | accepted | Sec. 3.3 gives within-session testing; Sec. 1.2.2 defines the speaking mode. | Row en fields: session, mode, task, vocabulary, speaker |
| 10 | accepted | The title page says Master of Engineering. | refs.json type mastersthesis; .bib school and type fields |

Counts: 8 accepted, 2 accepted in part, 0 rejected.
