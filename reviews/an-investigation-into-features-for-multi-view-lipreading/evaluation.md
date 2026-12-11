Evaluator: a language model separate from the writer

# Evaluation: An Investigation Into Features For Multi-View Lipreading (doi-10.1109-icip.2010.5650963)

Sources checked: target source text and the Fig. 7 PDF page (QUB accepted manuscript, the target itself); isca-lucey07-multipose [2]; isca-lucey07-pose [4]; isca-lucey08-poseinv [8]; isca-lucey08_avsp [9]; doi-10.5281-zenodo.42298 [3]; doi-10.2991-jcis.2008.61 (HIT-AVDB-II, target ref. [15]); the M05/M06 audits; a separate keyword scan of pre-2011 lip-reading texts in the collection for head-pose and multi-view terms (45 papers, all checked against the population). DOIs checked against Crossref (Interspeech 2007-281, 2008-664, BMVC C.31.161, MM 3240508.3241911, ICIP 5650963) and Zenodo (42298): all match title, authors and year. Gate: check_review.py 0 FAIL, 1 WARN (read budget); body 6,927 characters.

Overall: the two absence claims hold within the population, and the numbers checked (22.78, 45.56, 33.06, 40.56, 81.65, 51.09, 58.3, 20.0, 38 subjects, 20 speakers, 3600 digits, 360 test digits per angle) all match their sources. Fig. 7 does show MCPVa below Tri at every size at 90 degrees. The standing label is the main problem.

## Findings

**1. Major. The standing label "first of its kind" contradicts its own basis and the prior work.**
Text at fault: verdict.json `standing.at_publication`: "first of its kind", with `basis`: "... so the profile WER has no shared measure."
Evidence: the headline the paper reports is the profile-view WER of a frontal-trained model and its 50% relative gain (Abstract; Sec. 4.2). Frontal-trained lip readers tested on profile video already existed: [2] Table 1 (81.65% to 51.09%, 38 subjects), [4] Table 1 (87.07% to 54.85%), and [8], which tested CUAVE in three real poses. So the capability was not new. What was new is the test grid (ten angles), and that is the M05 `ahead` verdict, not a system-level standing. The review's own `basis` and its Verdict ("so there is no shared measure today") point to "no shared measure".
Fix: set `at_publication` to "no shared measure". Keep "first error curve over ten head-pose angles" as the M05 point, and change the first Verdict sentence so that "first" describes the sweep and not the result. Also change `short` ("First lip-reading test over ten head angles") to make clear that the first is the test grid.

**2. Minor. The "three views" prior is partly synthetic, and the "next step" quotation belongs to [2].**
Text at fault: M05: "none more than three views (frontal, left and right profile) [[4]]" and "Before the paper, the widest pose test was three views (2007) [[4]], whose authors named ±30° and ±60° as the next step (Sec. 5)."
Evidence: in [4], the left profile is a mirror of the right profile ("we used the extracted right profile ROIs, and then just mirrored these images to obtain the left profile ROIs", Sec. 3.1; "the results were identical when testing on the left or right profile views", Sec. 4.2). Its Sec. 5 gives ±30° and ±60° only as an expectation ("It would be expected that this trend would continue when more view-points are added (i.e ±30o, ±60o etc)"). The stated plan is in [2] Sec. 5: "In future work, we plan to develop our system across more poses (e.g. ±90o, ±60o, ±30o, and frontal)". The first test on three real recorded poses is [8] (CUAVE, 2008).
Fix: cite [8] for the three-pose test and say that [4]'s third view is a mirrored copy. Attribute the ±30°/±60° plan to [2] Sec. 5.

**3. Minor. An earlier four-angle corpus, cited by the target, is left out of the M05 state-of-the-art paragraph.**
Text at fault: "Later corpora are larger but coarser: 20 speakers at 30°, 60° and 90° (2011) [[3]] [later], then OuluVS2 ..."
Evidence: HIT-AVDB-II (Lin et al., JCIS 2008; target ref. [15]) recorded 30 subjects in four simultaneous views at 0°, 30°, 60° and 90°. It specifies a DCT + SCHMM benchmark but reports no recognition result. It is in the M05 topic candidates but is correctly absent from the 86 decoders. Its absence from the prose makes the paper's corpus look more unusual than it was. The M05 `ahead` survives only because HIT-AVDB-II published no decoder result, and the review should say so.
Fix: add one sentence. An earlier corpus already had four simultaneous angles 30° apart across 30 subjects (2008, cited by the target as [15]) but reported no lip-reading result, so the target's first is a reported error curve on a 10-degree grid, not a multi-angle corpus.

**4. Minor. The population of 86 includes non-decoders, against its own inclusion rule.**
Text at fault: Appendix, "86 prior ... decoders". Table: "One frontal view, of 86 (75)" and "No pose handling, of 86 (72)".
Evidence: the inclusion rule excludes "Perception, synthesis, tracking-only, corpus-only and survey papers". Yet these are included as prior decoders with "frontal-view features with no pose handling":
- isca-wu06d_interspeech (real-time visual speech synthesis with a 3D avatar);
- doi-10.1155-s1110865702206046 (Jiang et al. 2002, a correlation analysis of face, tongue and acoustics);
- doi-10.21437-interspeech.2006-619 (Almajai 2006, audio-feature prediction from visual features);
- isca-melenchon07-vis (objective viseme extraction);
- isca-almajai09_avsp (visually derived Wiener-filter enhancement), which is borderline.
Several corpus papers (CUAVE, GRID, AVICAR, AV@CAR, the Czech corpora) are also included, and each needs a reported recognition result to qualify. The absence claims are unaffected, but the denominators and the usual-approach counts are inflated by about 4 to 5.
Fix: exclude these, recount (roughly 81 to 82 prior decoders, with the frontal and no-pose counts reduced by the same amount), and carry the new denominators through the body, slots.json, the audit and the Appendix.

**5. Minor. The ten-angle curve is the baseline's alone. The proposed mask was tested at four angles and is not best at 30 degrees.**
Text at fault: Verdict: "the first lip-reading error curve over ten head-pose angles (Appendix): frontal-trained ... models reached 22.78% WER on profile video with the cross-pose mask ...". M06: "free of a pose estimate at test".
Evidence: Fig. 6 (all ten angles) covers only the Tri mask. Fig. 7 compares the masks only "for frontal, 30, 60 and 90 degree pose angles" (Sec. 4.2). In Fig. 7 at 30°, the Even mask is lower than MCPVa at most sizes. At 0°, MCPVa rises to about 6% WER while Even stays near 1.5 to 2%. The authors themselves conclude that "there is no optimum selection for all pose angles" (Sec. 4.2) and propose dynamic selection. Dynamic selection would need pose knowledge again, so "free of a pose estimate" holds only for a mask fixed for profile use.
Fix: state that the new mask was tested at four of the ten angles and wins only at 60° and 90°. Qualify "free of a pose estimate at test" accordingly, for example: "free of a pose estimate only if one accepts a near-frontal loss (Fig. 7, 0° and 30°)".

**6. Minor. The in-sample charge is stated as fact, while the review's own Questions treat it as open.**
Text at fault: Verdict: "the mask was fitted to the 0° and 90° recordings of the two speakers who also supply the 90° test (Sec. 2), so the 50% figure is in-sample". `short`: "with the mask fitted to the profile test data". Questions: "Was the variance map of Fig. 1 computed from both speakers ...?"
Evidence: Sec. 2 says only "on our database" for 0° and 90°. The tested MCPVa mask is a coarse approximation ("approximated using the first two even columns of a triangular selection", Sec. 3.3), not the variance ranking itself. Because phase 1 has only two speakers and all 90° data form the test set, overlap is certain. "Fitted" and "in-sample" still overstate the leakage, since a binary choice of columns was guided by the map.
Fix: say that the mask shape was chosen from a variance map computed on the same 0° and 90° recordings later used for the profile test (Sec. 2; Sec. 3.4), so the 90° gain is not an independent check. Mark this as an inference and keep the question. Change `short` to match.

**7. Minor. The standard-error calculation ignores pairing and clustering.**
Text at fault: "with 360 test digits per angle, the standard error of the 22.78-point difference is about 3.4 points<!--calc-->".
Evidence: the figure, sqrt(0.2278·0.7722/360 + 0.4556·0.5444/360) ≈ 3.4, treats the two masks as independent samples. Both masks are scored on the same 360 digits, which come from two speakers repeating two fixed strings (Sec. 3.1), so the items are neither independent nor unpaired. The conclusion, that the gap is far larger than sampling error, stands either way.
Fix: write "an unpaired binomial approximation gives about 3.4 points" or simply "well beyond binomial sampling error<!--calc-->".

## Checks without findings

- M05 count. None of the 86 earlier decoders tested more than three views. This holds within the population and against the extra keyword scan (45 pre-2011 lip-reading texts with head-pose or multi-view terms). The only multi-angle item before 2010 is HIT-AVDB-II, which has no reported result (finding 3). Human perception studies at several angles are correctly out of scope.
- M06 claim. None of the 86 selects coefficients by a cross-pose criterion. Confirmed against [7] (an even-column symmetry rule motivated by tracking errors, not a cross-pose criterion), [2] and [4] (projection), [8] (a pose estimator) and [9] (a patch saliency analysis per view, with no cross-pose selection). No counterexample was found.
- Chronology. [3] (EUSIPCO, August 2011) is 11 months after ICIP 2010 (September), so the [later] label is correct. All other [later] labels are correct.
- Format. English only, with no pipeline words before the Appendix. The State of the art table cells are "–" throughout, which is correct given the mismatched protocols. `short` has no slot codes. M12 has no section.

7 findings: 1 major, 6 minor.
