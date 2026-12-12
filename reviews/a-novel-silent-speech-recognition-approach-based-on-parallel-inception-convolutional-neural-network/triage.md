# Triage of the independent evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | PubMed abstract of the 2021 EMBC paper (PMID 34891354): PICNN, log MFSC, 100-class daily-demand dataset, 88.44%, 1.19 points over Inception CNN. Target cites it only for feature combinations (Sec. 4.1). | Notes w1-w3, t30, t31; Verdict; M06 section and slot note; M12 section (1.19-point lead); new item in "claims outrun" on "first time" MFSC and "newly proposed" PICNN; Appendix label source |
| 2 | accept | Wang 2021: 110 words and phrases from an ASL list, 1100 x 101 feature matrix, LDA, tenfold cross-validation; conditions differ in every deciding respect. | Standing now "new best" against the 2021 88.44% on the same corpus design (subject count and split unstated); Wang 2021 kept as context with its conditions; first Verdict sentence, short, verdict.json standing |
| 3 | accept in part | Kurotaki is a 30-word per-subject result; not matched. M06 state-of-the-art cell set to "–"; today states that later figures (95.2% on 96 words, per-subject, EMG and IMU, Shafiq 2024, Sec. IV) use per-subject models. Kurotaki kept only as the M12 protocol reference; its year is kept as 2026 because 97.2% is the journal-version value (the 2025 preprint reported 94.3%). | Verdict; M06 State of the art; slots M06; standing.today; refs (shafiq2024fusion); M06 audit own keys |
| 4 | accept | Deng 2009 Sec. 3: root compression before the DCT; Meltzner 2017 MFCC. | Verdict sentence dropped; M06: "root-compressed mel cepstra ... MFCCs ... MFSC uses log compression and no DCT"; note p14 |
| 5 | accept | Sec. 4.3 and Sec. 5.2 state the shuffle. | M12 credits the authors' statement; "subject-dependent figure from one model pooled over seen subjects"; per-session statement marked as own inference |
| 6 | accept | Sec. 2.2 says only "in a low voice". | "voiced rather than silent articulation", marked as own inference; JSON mode "Low voice (voiced)" |
| 7 | accept | The design label of the 2021 paper comes from its abstract, not the target. | Appendix population note; M06 audit member label and setting (own keys) |
| 8 | accept | Body trimmed: 6,668 characters on the gate count, 6,965 counting link markup. | Whole body |
