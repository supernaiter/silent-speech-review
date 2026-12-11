Evaluator: a language model separate from the writer

# Evaluation: Improving Body Transmitted Unvoiced Speech with Statistical Voice Conversion (Nakagiri et al., Interspeech 2006, doi:10.21437/Interspeech.2006-583)

Sources checked: target text and PDF figures (Table 1, Figs. 4-7, rendered at page level); Toda and Shikano 2005 (isca-toda05_interspeech) Secs. 4.1-4.3, Table 3; Toda et al. ICASSP 2009 Sec. 4.2; Shah et al. 2025 Table 2 and Sec. 2; Shah et al. MultiNAM (arXiv 2412.18839) Table II; Heracleous et al. EURASIP 2007 Sec. 6 and refs; Heracleous et al. EUSIPCO 2004 (naist-4544) Sec. 3; Crossref for all 12 DOIs. The wiki manifest for the target carries a wrong title, authors and DOI; the review correctly uses the paper's first page (DOI 2006-583, Crossref agrees). Gate: check_review.py 0 FAIL, 0 WARN, body 6,876 characters.

Answers to the four points asked:
- Standing vs Toda 2005: the 75.85% vs 71.77% comparison is same speaker (one Japanese female), same 50 sentences, same ten listeners, same measure (word correct by dictation, replays allowed). The 2005 published 84.29% is a different speaker (Japanese male, Toda 2005 Sec. 4.1), pause-divided fragments (Sec. 4.3), and model selection on 53 held-out pairs rather than the evaluation set; same measure name only. The review handles this correctly in `standing.basis`, but see findings 5 and 6.
- M08 counts: "1 of 1 earlier" is correct within the wiki but omits an in-scope prior (finding 4); "5 of 7 later" double-counts the target through a same-group overview (finding 3).
- M03 "first demonstration": not supported to the review's own standard (finding 2).
- Earlier NAM work with whisper output: none found. A main-text keyword search of the whole wiki for conversion to whisper / noise excitation (202 records) has only four pre-2007 non-target hits (Traunmüller 1994, Siciliano 2003, Fernández 2005, Carlin 2006), none a silent-speech synthesizer; Toda 2005's constant-F0 condition is still pulse-excited. The ahead-by-design claim for M08 stands.

## Findings

1. **Major. M08 "ahead ... by result on the matched condition".**
   Text: "Verdict: ahead, by design (no earlier converter or record from any signal outputs whisper; Appendix) and by result on the matched condition."
   Evidence: rule (b) requires a lead beyond the run spread on a matched condition. The 4.08-point word-correct lead has no test or listener spread (Table 1; notes t25), and the review itself says so in the Verdict ("The 4.08-point lead has no significance test"). One speaker, one listening panel, and no other repetition is named, though the strict rules require a single-speaker study to name its repetition. The one result with stated spread is Fig. 5 naturalness: NAM-to-Whisper ≈3.85 against NAM-to-Speech ≈1.8 MOS, with non-overlapping 95% intervals (read from the plot).
   Fix: rest M08 on design (a) only, e.g. "Verdict: ahead by design: no earlier converter outputs whisper (Appendix). The naturalness gain over NAM-to-Speech is beyond its 95% intervals (Fig. 5), but the intelligibility gain is untested and comes from one speaker." Name the repetition explicitly: two independent listener panels (dictation, ten listeners; opinion, five listeners) on one speaker.

2. **Major. M03 "ahead as a first demonstration".**
   Text: "is ahead as a first demonstration but rests on distortion alone" (Verdict) and "Parity in four input-target cells and the source features (Fig. 7) is the repetition behind the verdict: ahead, the first converter taking two body-conducted styles with one model."
   Evidence: (i) The four cells are one speaker, one data split and one tuning-on-test procedure (Sec. 5.1), so they are not independent repetitions. The writer lessons say "A novel component shown once is 'standard'." (ii) The capability "accept both NAM and another style" already existed before 2006 through switching. Heracleous et al., EUSIPCO 2004 (wiki naist-4544, Sec. 3.1) selected the matching model by GMM style discrimination at 92.1% word accuracy. This is the "one solution" the target sets aside in Sec. 4 and never tests. So pooling is a design difference, not a first capability, and it is evaluated against a 1-study prior population. (iii) The pooled models got double the data (Sec. 5.1), and there is no listening test (notes t26).
   Fix: change M03 to standard, or keep ahead only under rule (a) with the thin denominator stated ("0 of 1 prior converters pooled styles"). In either case name EUSIPCO 2004 as the prior two-style system that used switching. Add the missing control to the needs-next and questions: a style-switching baseline (GMM style detector plus matched models) at equal data.

3. **Major. Later M08 count and the "adopted" framing.**
   Text: "Of 7 later murmur converters through 2018 classified in the Appendix, 5 output whisper alone or beside speech [6], [7], [8], [4]" and, in the Verdict, "later murmur and EMG systems adopted whisper output [4], [5]".
   Evidence: (i) Toda et al. ICASSP 2009 [6], Sec. 4.2, restates the target's own NAM-to-Whisper and pooled-model results and cites them as "[10]" ("we have proposed the voice conversion method from NAM to whisper"). Its own experiments (Sec. 5) are on body-transmitted voiced speech. It is a report of the same experiment, not an independent adopter, so the count is at most 4 of 6. (ii) Five are counted but four are cited; the fifth (Tsuruta 2015, a NAIST thesis) is uncited. (iii) Of the remaining whisper adopters, Moriguchi 2013 and Tajiri 2015 (and the thesis) are Toda's own group. The only independent group that adopted it is Shah et al. 2018. (iv) The 2018 cutoff hides the turn back to voiced output: every murmur converter since 2020 in the collection outputs voiced speech, including Shah et al. 2024 (isca-shah24-namssl), MultiNAM (arXiv 2412.18839) and Shah et al. 2025 [3]. (v) Later adoption cannot support an `ahead` judged against prior work (review-format rule 7), yet the Verdict gives it as part of the reason.
   Fix: recount as "4 of 6 later converters through 2018 (excluding the same-group overview [6], which restates this paper), 3 of them from the same group". Extend or justify the cutoff, and add "converters since 2020 output voiced speech [3], ...". In the Verdict, move "later ... adopted whisper output" out of the justification for ahead, or drop it.

4. **Minor. Prior population "1 of 1" misses an in-scope converter.**
   Text: "Prior population: 1 converter [[2]], voiced output with estimated F0 (1 of 1, confirmed)."
   Evidence: the inclusion rule admits "whispered ... unvoiced speech" input. Morris and Clements, "Reconstruction of speech from whispers," Medical Engineering & Physics 24 (2002), doi:10.1016/S1350-4533(02)00060-7 (Crossref), and "Estimation of speech spectra from whispers," ICASSP 2002, doi:10.1109/ICASSP.2002.5745577, convert whispered speech into voiced speech before 2006. This does not change the M08 verdict, but the denominator is 2, not 1.
   Fix: "2 of 2 prior converters output voiced speech (Toda and Shikano 2005; Morris and Clements 2002)", with a reference, or state why whisper-input converters without a body-conducted sensor are excluded.

5. **Minor. The baseline is not "the earlier NAM-to-Speech method rerun".**
   Text: "71.77% for the earlier NAM-to-Speech method rerun on the same speaker, sentences and listeners" (Verdict, `standing.prior_best`, `position`).
   Evidence: the 2006 NAM2Sp differs from Toda 2005 in four ways. It uses STRAIGHT analysis for the target (Sec. 5.1), STRAIGHT mixed excitation with five-band aperiodic components [11] instead of the 2005 "pulse train and noise" (Toda 2005 Sec. 4.2), a third GMM for aperiodicity (Fig. 2), and GV-based generation [7]. It is a strengthened descendant, which makes the comparison stronger, but the wording misdescribes it.
   Fix: "71.77% for the group's updated NAM-to-Speech (mixed excitation, STRAIGHT targets) on the same speaker, sentences and listeners".

6. **Minor. Wording of the standing.**
   Text: `"at_publication": "new best"`; "gave the most intelligible converted murmur on a matched test".
   Evidence: no earlier published result exists on this speaker or material. The only matched comparator is the authors' own baseline in the same paper, and the lead is untested (finding 1). The 2005 number differs in speaker sex and material (fragments).
   Fix: keep "new best" but qualify it in `basis` and in the first sentence, e.g. "best on its own matched comparison (no earlier result on this speaker or material; lead untested)". Also add to `basis` that the 2005 speaker was male.

7. **Minor. Causal claim stated as fact.**
   Text: "A constant F0 had done worse than the poor estimate, 80.26% against 84.29% [[2]]; noise excitation is what made dropping F0 pay."
   Evidence: this compares across papers (a different speaker and fragments). The 2006 change also swaps the spectral target from speech to whisper, and the authors attribute the gain to better spectral conversion and to avoiding U/V insertion errors (Sec. 5.2.1). Toda 2005 attributes the constant-F0 loss to missing U/V information (Sec. 4.3.1). The excitation alone is not isolated.
   Fix: "...; the likely difference is that noise excitation with a whisper target removes voicing decisions altogether, though excitation and target are not separated."

8. **Minor. Self-inconsistent use of before-conversion distortions.**
   Text: "Fig. 6 even puts murmur closer to speech (7.04 dB) than to whisper (7.37 dB) before conversion, against the Sec. 3.3 statement that whisper is more similar to murmur."
   Evidence: the same bullet argues that distortions toward speech (STRAIGHT analysis) and toward whisper (mel-cepstral analysis) are not comparable (Sec. 5.1), so the 7.04 vs 7.37 contrast cannot contradict anything. Sec. 3.3 rests its similarity claim on the standard deviations in Fig. 4, not on distances.
   Fix: drop the sentence, or recast it as "the before-conversion distortions (7.04 dB to speech, 7.37 dB to whisper) show how the two analyses cannot be compared, rather than supporting the Sec. 3.3 similarity claim."

9. **Minor. State-of-the-art cell outside the condition.**
   Text: M08 row, "16.97% ASR word error, StethoText S01, voiced output, 2025 [[3]]".
   Evidence: rule 4 allows a state-of-the-art cell only for the same task and condition. The review itself says "No shared measure links it to the 2006 corpus" (ASR WER with whisper-medium on StethoText, against listener dictation).
   Fix: put "–" in the table and `slots.json` `sota`. Keep the Shah 2025 sentence in the section text.

10. **Minor. Reference author lists are truncated and pages are missing.**
    Text: ref 7 "Moriguchi, T., Toda, T., Sano, M."; ref 8 "Tajiri, Y., Tanaka, K., Toda, T." (same in the .bib).
    Evidence: Crossref lists Moriguchi, Toda, Sano, Sato, Neubig, Sakti, Nakamura (pp. 3072-3076) and Tajiri, Tanaka, Toda, Neubig, Sakti, Nakamura (pp. 2769-2773). Pages are also missing for [3] (5608-5612), [5] (652-655) and [9] (107-110). All 12 DOIs resolve to the stated titles, venues and years.
    Fix: give the full author lists, or add "et al.", and add the pages.

11. **Minor. JSON field contradicts the paper.**
    Text: `en.speaker: "Not stated"` in the review JSON.
    Evidence: Sec. 5.1 states "a Japanese female speaker".
    Fix: `"speaker": "One Japanese female speaker (speaker-dependent)"`; fill `task` ("NAM/BTW-to-whisper voice conversion") and `key_result` similarly.

Count: 11 findings (3 major, 8 minor).
