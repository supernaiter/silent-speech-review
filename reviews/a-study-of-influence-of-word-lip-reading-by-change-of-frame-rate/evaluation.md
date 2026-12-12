Evaluator: a language model separate from the writer

# Evaluation: a-study-of-influence-of-word-lip-reading-by-change-of-frame-rate (wiki pid isca-saitoh10_avsp)

Sources checked: target source text (papers/isca-saitoh10_avsp/source/text.txt; it is the AVSP 2010 paper itself, version check passes); Chitu 2010 thesis, downloaded from the TU Delft URL in ref 3 (Sec. 1.5 publication list, Sec. 2.3, Sec. 8.3; defence date 2 Nov 2010); JSALT 2000 report (oa-W3099202502, Sec. 3 and reference list); arxiv-2606.09667 Sec. IV-C/Table II; pmc-9874941-eventcam; isca-saitoh11_avsp; the M05 audit JSON; Crossref for refs 2, 6, 8 and arXiv for ref 7. check_review.py: 0 FAIL, 0 WARN, body 6,806 characters.

Points the caller asked about, in short:
- Potamianos 1998 and Chitu 2010: the thesis quotes are exact (Sec. 2.3: "trained a lip reader using the same features but extracted at different frame rates, namely, 60, 30, 20, 15, 12, 10 and some other smaller steps", "lower limit for acceptable lip reading performance is 15 Hz", "strings of four digits"; Sec. 8.3: subsampling grid 5-90, "below the 10Hz limit ... highly degraded", ~30 Hz peak for normal speech, ~50 Hz for letters). The M05 section and ref 2's note say the account comes from the thesis. The Verdict sentence does not say so (finding 4). "Matched training and test rates" for the thesis is not stated in Sec. 8.3 (finding 6).
- 94.6% and ≥90%: both correct (Sec. 3.2 Table 3, the mean over ten speakers for TF(Si,Ai,St); Sec. 3.3: "10 or more fps ... not less than 90%"). The "at 60 fps" qualifier is implied by the 60 fps recording, not stated. The 94.6% is the best of 17 feature sets screened on the same evaluation (finding 7).
- M05 standard (62 of 62; 38 of 46 at 25–30 fps): the audit backs 62, 38, 8 and 16. Its label for the 38 is "30 fps or less", not "25 to 30 fps". The 62-of-62 "confirmed" also covers 16 papers that state no rate (finding 5).
- Free start on the test sequence: this follows from the boundary conditions as printed (g(i,0)=0 for all i, g(0,j)=∞), but the review states it as fact (finding 3).
- The 30/15 fps "contradiction" is not in the source and does not hold as a contradiction (finding 1).

## Findings

1. **major.** Text: "Its recommendation that test video run faster than training video (§4) contradicts its own 30 fps training, 15 fps test operating point (§3.3)." The same claim appears in "Where the claims outrun the evidence" ("The recommendation contradicts the operating point").
   Evidence: §4 says "it is desirable for the frame rate of recognition data to be higher than learning data", and gives condition (2) for ≥90%: "When LFPS = 30, the condition is RFPS ≥15." Condition (2) is a sufficiency statement over RFPS = 15, 20, 30 and 60, and that range includes test rates above the training rate. It does not prescribe testing below the training rate, so nothing is logically contradicted. The source never notes any tension; this is the reviewer's inference, stated as fact and placed in the Verdict. What does hold is weaker: the paper's own data show test rates at half the training rate still reach 90%, which tempers the "test rate matters more" recommendation.
   Fix: in both places, replace "contradicts" with something like "sits uneasily with its own finding that training at 30 fps and testing at 15 or 20 fps still gives at least 90% (§3.3, §4)". Mark this as the review's reading, or drop it from the Verdict.

2. **major.** Text: "the JSALT 2000 report lists frame-rate reduction as untested [[9]]". Similar wording appears in the Appendix and in ref 9's note ("lists frame-rate reduction among untested video degradations"). The report is used to support the claim that the authors' "seldom discussed" statement "holds for the field at large".
   Evidence: the report (Sec. 3) says only that no visual noise was added in *its own* experiments ("Many such cases of 'visual noise' could have been considered, for example ... frame rate reduction ..."). The next sentence says "Some preliminary studies on the effects of video degradation to speechreading can be found in [22, 78, 101]". Its [78] is Potamianos, Graf and Cosatto 1998, and its [101] is Williams et al., "Frame rate and viseme analysis ...". The report therefore points to the earlier frame-rate studies. Citing it as evidence that the topic was untested inverts what it says. It is also a second readable source, independent of the thesis, that names Pot98 as a video-degradation study.
   Fix: write "the JSALT 2000 report did not degrade frame rate in its own experiments and cites the 1998 study [2] among earlier video-degradation studies [9]". Use it to corroborate [2], not the authors' novelty claim. Update ref 9's note and the Appendix line to match.

3. **minor.** Text: "The DP recursion starts with g(i, 0) = 0 for every test frame and an infinite cost on the reference side, so the test sequence has a free start ... can arise from this design alone." The Verdict also says "the matcher treats the two sequences differently (§2.6)".
   Evidence: the equations are as printed in §2.6, and the free-start consequence is correct for that printed initialisation. However, this is the reviewer's derivation. The printed boundary may also be a typesetting variant of the usual g(0,0)=0 initialisation, and the paper never discusses it. "can arise" is suitably hedged; "so the test sequence has a free start" and "therefore not mirror operations" are not.
   Fix: write "As printed, the initialisation (g(i,0)=0 for all i, g(0,j)=∞) would let the path skip leading test frames at no cost, so dropping test frames and dropping reference frames need not be mirror operations; the larger fall ... could arise from this alone."

4. **minor.** Text (Verdict): "against a 1998 lip reader whose floor was 15 Hz on four-digit strings [[2]], [[3]]" and "it was varied twelve years earlier [[2]]".
   Evidence: the 1998 paper was not read. Its design, its 15 Hz floor and its four-digit task are known only through Chitu 2010, Sec. 2.3. The M05 section and ref 2's note say so, but the Verdict cites [2] alone for the "twelve years earlier" sentence. The rules say a verdict must not rest on an unread paper. The M05 verdict of standard still holds without the 1998 study: a new grid shown once, on one corpus, is standard under the lessons. The JSALT reference list (finding 2) gives a second, readable pointer to the same 1998 study.
   Fix: write "varied twelve years earlier, as the concurrent thesis reports [[2]], [[3]]". In the M05 verdict line, state that "standard" also follows from the grid being shown once.

5. **minor.** Text: "38 of the 46 that state a rate use 25 to 30 fps (Appendix)". The table also has "25 to 30 fps where stated (62)".
   Evidence: the audit label for these 38 is "stated video rate 30 fps or less", and the Appendix says "stated rate 30 fps or less 38". No lower bound of 25 fps was coded, so the body claims more than the count shows. Separately, "one recording rate shared by training and test, 62 of 62 (confirmed)" includes 16 papers that state no frame rate. For those 16, a shared rate is inferred from the fact that no rate is varied, not confirmed.
   Fix: write "30 fps or less" in the body and table, or recode the 38 with a lower bound. For the 62, write "none of the 62 varies the rate between training and test" and drop "confirmed" for the 16 without a stated rate.

6. **minor.** Text: "the [concurrent] Delft thesis (2010), subsamples 100 Hz Dutch recordings to 5-90 Hz at matched training and test rates". The Appendix and the M05 state-of-the-art cell say the same ("Matched rates").
   Evidence: thesis Sec. 8.3 says "we sub-sampled the data to the following levels" and gives the results. It does not say explicitly that training and test were subsampled to the same rate. Matched rates are the natural reading, but they are an inference. The 5-90 Hz grid and the 100 Hz NDUTAVSC recording are correct.
   Fix: write "subsamples its 100 Hz recordings (data subsampled as a whole) to 5-90 Hz", or mark "matched" as inferred.

7. **minor.** Text (standing, Verdict): "it reaches 94.6% at 60 fps".
   Evidence: in §3.2, 94.6% is the best of 17 trajectory-feature combinations, chosen empirically and scored with the same leave-one-out evaluation (Table 3). So the headline figure is a selected maximum, not a held-out result. "At 60 fps" is implied by the 60 fps recording but is not stated in §3.2.
   Fix: add "(best of 17 feature sets screened on the same evaluation, §3.2)" to the standing paper line or the Verdict sentence.

8. **minor.** Text: "Speaker analysis rests on two speakers. The word-dependence and utterance-time conclusions use speakers E and J only (§3.4)."
   Evidence: Fig. 11 plots all ten speakers. Fig. 13 plots the all-speaker curve (Tall) alongside E and J. The utterance-time conclusion therefore uses the all-speaker mean as well as E and J. The word-dependence claim (Fig. 12 confusion matrices) and the Jσ analysis (Table 4) do use E and J only.
   Fix: write "The word-dependence and mouth-shape-variance conclusions use speakers E and J only (Fig. 12, Table 4)".

9. **minor.** Text: "no numbers for the 144 rate pairs".
   Evidence: 144 = 12 × 12 is the review's own arithmetic, and it carries no <!--calc--> marker.
   Fix: add <!--calc--> before the full stop of that sentence.

10. **minor.** Text (Appendix): "recognition compared across frame rates 0 of 62 with source text, 2 outside the collection [[2]]".
   Evidence: the second of the two is Chitu and Rothkrantz, SPECOM 2007. The thesis (Sec. 2.3) describes that paper as an analysis of frames per viseme and "the amount of information lost when the frame rate is lowered". It does not describe a recognition comparison. notes.json records that the paper is known by title only.
   Fix: count 1 outside the collection with a recognition comparison (the 1998 study). Put SPECOM 2007 in its own line as a frame-rate data-coverage study by the same Delft group.

11. **minor.** Text: "No later result uses this corpus or a matched frame-rate grid (Appendix)".
   Evidence: the Appendix's whole-collection keyword check stops at 2011, and later works are covered only by the 30-item recall sample. No all-years count supports the "no later result" absence claim. The review also leaves out the authors' own follow-up, isca-saitoh11_avsp (AVSP 2011). That paper cites the target as ref. 8 and runs a real-time lip reader at 15.4 fps (81.6% on 50 phrases, three speakers, sitting). It is the real-time test the target's §4 promises, and it partly answers the review's "frame dropping is not a slower camera" point.
   Fix: give the all-years keyword-match count and the number of matches checked, or bound the claim. Add the 2011 system as [later] same-group work, noting that it does not cross training and test rates.

Checked and correct: ten male speakers, 25 words, speaker-dependent leave-one-out (§3.1–3.2); the 11 pseudo rates from 30 to 2 fps (§3.3); the D = g(I,J)/(I+J) normalisation; the authors' own real-time caveat, credited to §4; the Fig. 12 LFPS 4/40 discrepancy, which is real (text says 4, caption says 40); the prior/concurrent/later labels (target 2010-09; thesis defended 2010-11-02, concurrent; Pot98 1998, prior; refs 7 and 8 later). DOIs match their titles: 10.1109/ICIP.1998.999008 (ICIP98, pp. 173–177); 10.21437/Eurospeech.2001-294; 10.3389/frai.2022.1070964 (vol. 5, issued 2023-01-11); arXiv 2606.09667 (v1 2026-06-08). The ref 8 rates (29.97, 60, 100, 200 fps; best at 60) and the ref 7 inference-only rates (30 down to 5 fps, Table II) match their sources. No banned wording appears before the Appendix. The Verdict has 4 sentences. `short` has no slot codes. The state-of-the-art cells are "–" except M05.

Count: 11 findings (2 major, 9 minor).
