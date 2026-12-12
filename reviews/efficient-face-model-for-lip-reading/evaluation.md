Evaluator: a language model separate from the writer

# Evaluation: efficient-face-model-for-lip-reading (Saitoh, AVSP 2013; wiki isca-saitoh13_avsp)

Checked: the target text and PDF (Fig. 3 bar heights measured from a 300 dpi render of page 5, scaled on the three printed values: M1 DP 65.2, M1 HMM 69.8, M18 HMM 82.4, all reproduced within 0.2 points), Papandreou 2009 (wiki sc_text), Kumaravel 2015, Yang 2017, Zhang 2022, Cox 2008, Lucey 2008, JSALT 2000, Hilder 2009, Ngiam 2011, Wu 2007, the M05 audit keys for this review, claims.md, slots/verdict/json. The gates: check_review.py gives 0 FAIL and 1 WARN (36 papers read across the shared topic table, budget 8). That WARN comes from the shared table. This review names 8 papers that it read, and each one carries a claim. None of the citations is there only to pass a gate. Martinez 2004 [7] is the weakest: it appears only as an example inside a count, which is legitimate. The 82.4% figure, 30 speakers, 3-30 HMM states, the "highest recognition rate was selected" rule (§4.2), the 14.9% SD and the "<1%" M10/M18 difference all match the paper. The Fig. 3 readings in the review are correct: M2 DP 81.1 and HMM 76.2, M10 DP 77.4, M4 DP 50.6 and HMM 55.8. The quotes and the 28-settings arithmetic are correct. The body is 6,916 characters before the Appendix. The DOI for [2] matches Crossref (17(3), 423-435, 2009). The arXiv ids for [4] and [6] match their titles.

## Findings

1. **major: the standing is mischaracterized, and the Verdict contradicts itself.**
   - Text at fault: Verdict, sentence 1, "The headline has no shared measure: ... (the best earlier CUAVE visual-only figure, 83%, is on six unseen speakers [2]) and was matched by a [later] 81.03% under a near-identical protocol". Also verdict.json `standing.at_publication: "no shared measure"` and `basis`, plus `short` "No shared measure: ...".
   - Evidence: Papandreou 2009 used the same CUAVE "Normal" portion, the same 50 isolated digits per speaker and the same measure (digit word accuracy). See §VI-A: "digit classification experiments ... 36 ... speakers uttering 50 isolated English digits each".
   - Its split is harder. It is speaker-independent, rotated over six non-overlapping groups of six speakers so that all 36 speakers are tested ("six repetitions of our experiments on independent test sets"). The review's "on six unseen speakers" understates this.
   - Papandreou also picked its best coefficient count on the test results ("performs overall the best (83% WACC)"), so both papers were tuned on test results.
   - verdict.json itself calls this "a harder condition". A prior that scores 83% under a harder split, against the target's 82.4% under an easier, speaker-dependent split, means the target did not lead at publication. It was at best level, and the 0.6-point gap is far inside the target's 14.9% across-speaker SD. That is a finding about standing, not "no shared measure".
   - The same sentence also says a later work used a "near-identical protocol". If that is true, a shared measure exists.
   - Today the target is level with the matched 81.03% [3] and well behind 96.22% [4], which was reached under a harder, speaker-independent split (with audio in feature learning; the review discloses this).
   - Fix: change the standing and the Verdict opening to say: "At publication 82.4% speaker-dependent did not lead: the best earlier CUAVE visual-only result, 83% under six-fold speaker-independent rotation over all 36 speakers [2], is a harder protocol; the later matched speaker-dependent protocol gives 81.03% [3], level, and unseen-speaker accuracy is now 96.22% with audio-aided feature learning [4]". Set `at_publication` to "level with a harder-condition prior (not ahead)" and update `basis` and `short` to match. Replace "on six unseen speakers" with "six-fold speaker-independent rotation over all 36 speakers (30 train / 6 test per fold), mouth-ROI visemic AAM with per-speaker neutral-face adaptation".

2. **major: Zhang et al. do not reverse the eyes-and-eyebrows finding. Their ablation supports it, and it supports the outline finding.**
   - Text at fault:
     - Verdict: "The eyes-and-eyebrows finding repeats Cox et al. and is reversed for learned features: a [later] study cuts LRS3 error from 40.3% with lip input to 34.6% with the entire face [6]".
     - M05 State of the art: "masking the eyes raises WER from 42.5% to 42.7% [6]".
     - Claims bullet 3: "yet with learned features the entire face beats the lips [6]; the Abstract generalises to lip reading".
     - Next-step 3 and the same sentence in verdict.json `position` / json `expert_take_long`.
   - Evidence: Zhang Table 3 masks the top 30% of the face (eyes) and WER moves only from 42.5% to 42.7%, a 0.2-point change in one run at 30 h labelled (not the 433 h setting quoted just before it). Masking the neck and then the sides raises WER to 44.1% and then 47.6%.
   - The authors conclude (§4.2): "the neck and two side areas of the face image contribute the most for lipreading except the lip ROI".
   - So the gain from the whole face comes from the lower face, jaw and sides, which is roughly the target's "outline". The eye region adds almost nothing, which agrees with the target's eyes result rather than reversing it.
   - Fix: replace the reversal with: "A [later] learned-feature study agrees on both counts: entire-face input lowers LRS3 WER from 40.3% to 34.6% (433 h), but masking the eye region changes WER only from 42.5% to 42.7% (30 h, one run), while the neck and sides carry most of the gain [6]." Drop "reversed for learned features" from the Verdict, position and expert_take_long. Reword claims bullet 3 so the limit is the target's hand-built features and one corpus, not a contradiction. Reconsider next-step 3. Note that this later result supports the outline half of the target's positive conclusion, which weakens "not stable" for outline but not for nose.

3. **minor: "repeats Cox et al." overstates what Cox showed.**
   - Text at fault: Verdict, "The eyes-and-eyebrows finding repeats Cox et al."; M05 verdict line, "the eyes result repeats it".
   - Evidence: Cox 2008 §3 compared one complete-face AAM with one mouth-only AAM and printed no full-face number. The complete face also contains the nose and outline (target Table 1, column [4, 2]: 73 points including nose 7 and outline 12).
   - What the target repeats is the whole-face-against-lips result: M1 at 69.8% HMM against M2 at about 76%. Isolating the eyes (M3, M4, M7 against M2) is new. Cox's result is equally consistent with "everything beyond the lips hurts", which runs against the target's nose and outline claim.
   - Fix: "The whole-face result (M1 below M2) repeats Cox et al., who did not isolate single parts; isolating eyes and eyebrows is new but agrees with them".

4. **minor: the instability claim can rest on the paper's own bars. "Highest of all 20 bars" is ambiguous.**
   - Text at fault: "With DP matching the lips-only M2 has the highest of all 20 bars, about 81%"; Verdict "it is not stable".
   - Evidence from measured Fig. 3 heights:
     - Under HMMs, nose alone adds nothing: M5 76.2 against M2 76.2.
     - Outline alone lowers accuracy: M6 64.5.
     - Only the combined models gain. M10 81.2, M13 81.2, M14 82.2, M19 81.9 and M18 82.5 sit within 1.3 points of each other.
     - Under DP, the nose models M11 (79.1) and M5 (78.8) are also below M2 (81.1).
     - There are 40 bars in all, and M18 HMM (82.5) and M14 HMM (82.2) are higher than M2 DP.
   - Fix: write "the highest of the 20 DP bars". Add one clause: "under HMMs neither nose (M5 ≈ 76%) nor outline (M6 ≈ 65%) helps alone; only the combinations reach 81-82%, five models within about 1 point".

5. **minor: Lucey et al. 2008 is reported only as a counter-finding.**
   - Text at fault: "The positive half meets an earlier counter-finding: ... Lucey et al. found the nose area the least informative patch".
   - Evidence: Lucey §4 also finds, in profile, that the region "containing the lips and jaw is the most useful for lipreading (patches 5, 6, and 8)". That is earlier support for the outline (jaw) half.
   - The nose finding concerns the appearance of a fixed patch. It does not test nose points used as a geometric reference, a distinction the review itself makes in the next sentence.
   - Fix: "Lucey et al. found the nose patch least informative but the lips-and-jaw patches most useful [10]: earlier evidence against the nose half and for the outline half."

6. **minor: the `<!--calc-->` marker is misused.**
   - Text at fault: "points to shape normalisation, which the grid does not separate from speech information<!--calc-->."
   - Evidence: the marker is for the reviewer's own arithmetic. This sentence is an inference with no arithmetic in it.
   - Fix: remove the marker. The wording "points to" already signals an inference. Keep the marker on "28 settings".

7. **minor: the venue for reference [4] is wrong.**
   - Text at fault: ref 4, "*IEEE Conference on Computer Vision and Pattern Recognition Workshops (CVPRW)*, 2017"; bib line 36, `booktitle = {... Workshops (CVPRW)}`.
   - Evidence: the arXiv 1704.03152 comment reads "To appear in CVPR 2017". The CVF open-access page content_cvpr_2017/html/Yang_Deep_Multimodal_Representation_CVPR_2017_paper.html resolves (HTTP 200). This is the main conference.
   - Fix: change the venue to "IEEE Conference on Computer Vision and Pattern Recognition (CVPR), 2017" in the md, the bib and json references.

8. **minor: the design labels in the topic population are applied inconsistently.**
   - Text at fault: Appendix, "lips plus other face parts 5 ...; whole face 2 ...; region not stated 1".
   - Evidence, first case: Hilder 2009 (target ref. 4) is labelled "region not stated". The target's Table 1 gives the [4, 2] model 73 points with eyes, eyebrows, nose and outline. Saitoh 2010 was labelled from that same table ("as described in the target, Table 1"), so Hilder should be labelled whole face on the same basis.
   - Evidence, second case: Potamianos 2003 and 2005 ("lower-face ROI with jaw and cheeks") count as lips plus other parts. Concurrent Kalantari 2013, with the same kind of ROI ("mouth ROI containing jaw and cheeks"), is labelled mouth region.
   - The usual design (mouth only, about 71 of 82) does not change, but the subcounts do.
   - Fix: apply one rule to all three and restate the subcounts. For example, whole face 3, region not stated 0, and either lower-face ROIs as lips-plus for Kalantari too or as mouth for Potamianos.

9. **minor: the absence claim "no speaker-dependent precedent on that corpus" is not bounded.**
   - Text at fault: Verdict, "had no speaker-dependent precedent on that corpus"; verdict.json "No earlier work reports speaker-dependent CUAVE digits".
   - Evidence: Ngiam 2011 Table 1(b) lists earlier CUAVE visual-only results on other splits: Lucey & Sridharan 2006 at 77.08%, Papandreou 2007 at 75.7% and Pitsikalis 2006 at 68.7%. These are not in the collection, and their speaker dependence was not checked.
   - The speaker-independent priors in the collection, Papandreou 2009 at 83% and Wu 2007 at 58.2% (24/12 speakers), are all at or below 83%.
   - Fix: bound the claim to the decoders examined ("no earlier speaker-dependent CUAVE result among the 82 prior decoders examined"). Better, after finding 1, drop the absence claim and lead with the comparison to the harder-condition prior.

Count: 9 findings (2 major, 7 minor).
