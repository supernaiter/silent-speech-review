# Triage of the independent evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Almajai and Milner, EUSIPCO 2008 (target ref. [4]), read in the EURASIP Open Library PDF: frame accuracy "remains above 97% at all SNRs" for one GRID speaker trained and tested (Sec. 5); visual-only "97% to 72%" on an unseen speaker (Sec. 4.3); video 25 fps upsampled to 100 fps (Sec. 4). The page range was left out because the paper does not give it. | Verdict sentence 1; standing.prior_best and basis; M06 section; References; notes a1-a5; audits |
| 2 | accept | F-w/o threshold is a running average (Sec. 3.2.2); "determined empirically" refers to D-w/o (Sec. 3.2.4); F-w/o weight 0.9 except 0.5 at music 0 dB (Table 4); F-w weight 0.9 to 0.0 (Table 3); features differ (Secs. 2.1, 2.2); F-w/o loses clean (6.7 vs 4.7) and white 10 dB (6.8 vs 6.4). | M12 section removed; the "undoes" wording dropped; the feature confound moved to M06; the tuning point moved to claims-outrun |
| 3 | accept | Almajai and Milner 2008 score frames against labels and test an unseen speaker (Sec. 4.3). | M12 tally: labels 3 of 5, held-out speakers 1 of 5; slots M12; Appendix |
| 4 | accept | Fusion is 4 of 13, not the usual design; the read prior Almajai and Milner 2008 already weights audio and visual streams by SNR (Sec. 3.3 of that paper). | Verdict sentence 2; M06 section; slots M06 note |
| 5 | accept in part | Sodoyer et al. 2009 (JASA, doi:10.1121/1.3050257, Feb 2009, visual VAD per abstract) and de Cuetos et al. 2000 (doi:10.1109/ICASSP.2000.859318, audio-visual intent-to-speak detection) confirmed. The de Cuetos design label rests on its title and the descriptions in Siatras et al. 2006 and Potamianos et al. 2003, not on a reading of its text. | Population 13: visual-only 6, fusion 4; slots; Appendix; audits; Aubrey/Rivet version merge stated |
| 6 | accept | Takeuchi et al. 2010: (0.4, 14.0) is "The original (i.e. n = 1) result" of the AdaBoost fusion (Sec. 3.3); Table 4 best clean, e.g. (1.8, 12.1). | State of the art line; standing.today |
| 7 | accept | Music 0 dB: OR 28.2 against AND 27.1 (Tables 8, 9). | Claims-outrun bullet |
| 8 | accept in part | The gate counts 6,857 body characters, within the cap; the open_items process note was rewritten. | extra.json verification_status |
| 9 | accept | Almajai and Milner learned their weight on training data (Sec. 3.3 of that paper). | What the field needs next, M12 |
