# Triage of the independent evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Lucey et al. 2008 (isca-lucey08_avsp) Abstract and Sec. 3-4: holistic and grid-patch features fused by a two-stream HMM, 26.76% vs 27.66% WER, frontal view. A keyword check over lip-reading records found 6 prior patch decoders. The OuluVS2-only boundary is kept for the standing and for the M03/M12 counts, and the reason is now stated. | Verdict; M06 section; Appendix (second topic); slug-suffixed keys appended to M06/lip-landmark-geometric-stream (fresh copy from origin/main, earlier keys unchanged); refs; extra.json |
| 2 | accepted | Sterpu and Harte 2017, Sec. 4.2: "other three models perform similarly ... ≈25% ... significantly lower than DCT". Patch models were better only in fitting. | M06 section sentence rewritten; notes u4 |
| 3 | accepted (no action) | The title is already correct in the heading, the reference and the .bib. | none |
| 4 | accepted | 1709.00443 Table 2: 91.8 (1.1). The 0.9-point gap is within that spread. | Verdict first sentence ("not above ... within that model's 1.1-point run spread"); standing basis; short |
| 5 | accepted | 1904.01954 Table 1: Han et al. 2017, max 95.0, trained on all views (Sec. 6). | M03 state of the art; OuluVS2 audit (excluded for all-view training); Appendix; standing basis |
| 6 | accepted | The camera view is not stated; the prior splits its 40 training speakers 35/5. | verdict.json basis reworded (frontal view inferred; same test speakers and data restriction) |
| 7 | accepted | Fung and Mak 2018 postdates Petridis 2017, so its 87.6 is now attributed to the target's Table 6 and to Petridis 2019 Table 1. | extra.json verification_status (title note dropped; plot values stated plainly); OuluVS2 audit entry |
| 8 | accepted | Three of the four validation-holding decoders are by Petridis et al.; the three decoders outside the collection are unclassified. | M12 section; Appendix; slots note |
| 9 | accepted | The paper names only training and test speakers. The selection on test data is now worded as an inference from Table 4 and Fig. 5. | Verdict; M12 heading and text; slots choice |
| 10 | accepted in part | Bar readings agree that 2 of the 5 lower speakers are about 2 points below the better single network. I added that qualifier but did not add the evaluator's count of 5 speakers clearly above, to keep the body length down. | Claims-outrun bullet |
| 11 | accepted | The note duplicated the [concurrent] label. | refs.json note for petridis2019smallscale |
