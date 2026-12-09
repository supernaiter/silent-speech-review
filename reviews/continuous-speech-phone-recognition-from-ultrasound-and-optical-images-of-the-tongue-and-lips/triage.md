# Triage of the evaluation (2026-12-09)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| E1 | applied | Uraga & Hain 2006, Table 2: Art57 (EMA, EPG, EGG) 33.2% PER monophones / 29.9% triphones with a phone bigram; Table 7: 15.4% PER triphones in a 1,817-word loop, no statistical LM. Accuracy 66.8% and 84.6% (arithmetic). Prior (2006-09). | Verdict sentence 1; M06 usual approach and paragraph on prior articulatory systems; verdict.json short and standing (at_publication "below the best", prior_best); extra.json standing and topic verdict; refs (uraga2006automatic); notes u1-u5; audit read_fulltext. |
| E2 | applied | Tatulli & Hueber 2017, Sec. 4: "With 80.4% accuracy ... approaches the ultimate accuracy of 84%"; Sec. 3.2 no prior linguistic information; one male French speaker, 488 sentences, 60 fps. DOI 10.1109/ICASSP.2017.7952701 confirmed. Decoder described only as HMM-GMM (tied triphones not confirmed in the text). | Verdict sentence 1; M06 state of the art (gap 25.9 points); table M06/M07 sota cells; standing.today; audit state_of_the_art and sota_candidates; extra.json; refs; notes ta1-ta3. Hueber 2016 removed from the review. |
| E3 | applied | Wrench 2000 Sec. 2.2 bigram on all sentences; laryngograph voicing. Parity wording removed; Wrench kept as a weaker earlier figure with its conditions. | Verdict; M06 paragraph on prior systems. |
| E4 | partly | Denby & Stone 2004 and Denby et al. 2006 are not in the collection; the target's own Sec. 1 places [3] among systems that synthesize speech, cited next to the 2010 review. | Verdict sentence 2 (Sec. 1); Appendix; notes t114; audit decision reasons; verification_status. |
| E5 | partly | Concurrent [7] no longer defines the M05 usual approach; field set to EMG (4 of 8) or EMA/EPG (2 of 8). First-demonstration credit kept on M06, with the reason stated (whole-image front end makes the sensor usable, Sec. 4). | slots M05 field and note; M06 usual approach sentence. |
| E6 | applied | Search narration removed from the body; "rule (c)" removed. | M06 section. |
| E7 | applied | Decision reasons and notes rewritten as content ("later"; review Sec. 3.3 description; no "source text", "earlier topic decision", "main-text scan"). | Audit JSON (own topic); Appendix wording. |
| E8 | applied | Hueber et al. 2008 Sec. 3.2: "(54 % vs 60 %)" on a new 61-minute database and speaker. | M06 verdict paragraph; refs (hueber2008phone); notes h8. |
| E9 | applied | Sec. 5 dictionary "built from the IEEE/Harvard sentences"; Sec. 2 all corpus words transcribed; stated as inference with Secs. 2, 5. | Verdict sentence 3 (calc marker). |
| E10 | applied | Sec. 5: visual HMMs up to 32 Gaussians, acoustic 16 mixtures. | Verdict sentence 4. |
| E11 | applied | Table 3 has 42 rows; Sec. 5 trains 45 models. | Claims bullet 3; question on Table 3. |
| E12 | rejected | Optional; the 9.9-point figure from [3] is correct and the review states its source; the 2009 pair (9.7 points) would agree and would not change a conclusion. | — |
| E13 | applied | Zhu 2007 Sec. 1 cites "earlier ultrasonic ASR efforts [6]" (Jennings and Ruck), ultrasonic sensing added to audio; outside the boundary. | Appendix; audit note; notes z2; verification_status. |
| E14 | applied | Body cut from 6,971 to 6,458 characters while adding E1/E2 content. | Whole body. |
| E15 | applied | M03 cell reduced to the unreported item. | slots M03 choice. |
| E16 | applied | prior_best filled with the Uraga figure and condition. | verdict.json, extra.json standing. |
