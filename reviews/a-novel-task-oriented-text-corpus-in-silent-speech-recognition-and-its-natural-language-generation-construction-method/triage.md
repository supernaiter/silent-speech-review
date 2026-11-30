# Triage of the independent evaluation (2026-11-30)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | The decoder screen excluded studies whose metric sentence did not match; rescreened with any recognition metric plus a named automatic recognizer, sc_text fallback. Deng 2014 (Sec. 2.1, Tables 1 and 4) and Meltzner 2017 (Sec. II, IV) read: designed, phoneme-balanced corpora with common phrases, text messages, ALS message-bank sentences and WER. Needs or AAC set now 9 prior (Wang 2014 x2, Wang 2015, Deng 2014, Mohanchandra 2016, Wang 2016 JSLHR, Kim 2017 x2, Meltzner 2017), greetings 7. "Since 2014" removed. | Verdict, M11, M12 usual approach, claims bullet on the corpus premise, Appendix, audit, extra.json, row |
| 2 | applied | Behind rule met on the condition "needs- or application-oriented prompt set stated and scored by recognition": Wang 2014, Mohanchandra 2016, Deng 2014, Meltzner 2017 (all read); best comparable work Meltzner 2017. M11 changed from standard to behind. | Verdict, M11, slots.json, verdict.json, audit behind_check, row position_in_field |
| 3 | applied | Recount: 634 prior included, 292 with a detected design, 342 unclassified; usual approach is now standard read corpus 160 of 292 classified. | M11 usual approach, Appendix, slots.json (n 292, matched 160), audit |
| 4 | applied | §4 has several sentences; the result is one sentence. | M12 |
| 5 | applied | Word frequency is §3.3 step 2; manual judgement §3.2 step 4. | M11 |
| 6 | applied | Conditions added to both state-of-the-art cells; M12 line states Moses 2021 is a reporting standard, not a prompt-set comparison. | slots.json M11, M12; M12 state of the art |
| 7 | applied | §1 cites EEG work at references 12-13 (Krishna; Nguyen). | Claims bullet on EEG |
| 8 | applied | OuluVS2 phrases are greetings; Petridis bullet replaced by Deng 2014 and Meltzner 2017; OuluVS counted as everyday greeting phrases, separate from needs sets. | Claims, Appendix, refs note |
| 9 | applied | Hueber 2010 Sec. 2: balance needed because the approach combines phone recognition and diphone synthesis. | M11 |
| 10 | applied | Wadkins added to the audit read list (concurrent); recall miss named as the later seed; ICAET venue error recorded as an open item. | audit, Appendix, extra.json |
| 11 | applied in part | M04 cell changed to "No use-time task (no recording)". The modality:eeg tag is kept: row tags index the intended modality and input_modality states that no signals were recorded. | slots.json M04 |
