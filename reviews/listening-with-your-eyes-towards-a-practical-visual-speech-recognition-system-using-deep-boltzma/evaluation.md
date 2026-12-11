Evaluator: a language model separate from the writer

# Evaluation: iccv15-sui_dboltzmann (Sui, Bennamoun, Togneri, ICCV 2015)

Sources checked: target text (wiki papers/iccv15-sui_dboltzmann/source/sc_text.txt, CVF open-access version, pp. 154-162); Sui et al. 2017 Speech Communication (wiki doi-10.1016-j.specom.2017.01.005, accepted manuscript); Ngiam et al. 2011 (wiki w2076462394-ngiamavsr); Barker and Berthommier 1999 (wiki openaccess_avsp_barker99); Almajai et al. 2006 (wiki isca-almajai06_interspeech); Crossref records for all six DOIs. The ICASSP 2015 paper [2] could not be fetched (publisher and mirrors refused), so its own protocol statement is unconfirmed here.

## Verified as correct
- Every target number quoted: 69.1, 67.8, 57.3, 54.7, 52.3, 53.1 (Table 4); 34.2, 79.8, 59.9 (Table 2); 64.4, 69.1 (Table 3); 125 speakers, three speaker-disjoint folds, mean of three runs (Sec. 4.1); unimodal DBM 2048-1024-256 set up but never reported (Sec. 4.3); zero padding makes the model "fail to work properly" (Sec. 4.4); "first work" claim (Sec. 5).
- Own arithmetic: 1.3 points; word error 32.2% to 30.9%; relative 4.0% (1.3/32.2 = 4.04%). All marked <!--calc-->.
- Ngiam et al.: "is trained to reconstruct both modalities when given only video data"; CUAVE Table 1b, RBM Video 65.4% ± 0.6% versus Video-Only Deep Autoencoder 68.7% ± 1.8%, Bimodal Deep Autoencoder 66.7%. The review's reading, that the target's dismissal (Sec. 2) fits the bimodal variant and not the cross-modally trained video model, is right.
- 2017 journal paper: 162 speakers, 10 speaker-disjoint folds (Sec. 4.1.1); CHAVF 69.18% (Table 5); received 30 November 2015. Planar rows DCT + LDA 54.66%, DCT + MMI 52.32%, LBP-TOP + mRMR 53.06%. Labelled [later] correctly (first public 2017).
- Labels: ICASSP 2015 (April 2015) prior; Le Cornu and Milner (Interspeech, September 2015) [concurrent] against an ICCV December 2015 target; both correct under the six-month window.
- Barker and Berthommier 1999 estimate line spectral pairs and RMS energy from lip and jaw parameters taken from video (Abstract); Almajai et al. 2006 make a "maximum a posteriori (MAP) prediction of audio features solely from the visual features" (Abstract). Both do what the target actually does (frame-level acoustic feature estimation from visual features), so the contradiction of the Sec. 5 "first work" claim stands.
- 120 of 122 (M02) and 118 of 122 (M06) add up against the Appendix labels (120 + 1 + 1; 118 + 4).
- Citations: all DOIs resolve to the stated titles, venues, years and pages (ICCV 154-162; ICASSP 1518-1522; Speech Communication 90, 26-38; Interspeech 2006-619, 2014-293 pp. 1149-1153, 2015-139 pp. 3355-3359).
- English only; no banned or pipeline words before the Appendix; `short` has no slot codes; no M12 section; state-of-the-art cells "–". Body length by the gate's rule (citations collapsed) is about 6,950 characters, inside the limit but at the cap.

## Findings

1. **Major. Standing rests on an unverified "same protocol" and contradicts the review's own baseline finding.**
   Text at fault (Verdict, verdict.json `standing.prior_best`, M06 State of the art, JSON `key_result`): "67.8% on the same protocol [2]"; "at publication 67.8% on the same folds (2015) [2]"; "against 67.8% for the authors earlier system on the same folds".
   Evidence: the target never states the protocol of the [23] rows; Table 4 just lists them. Reference 2's note itself says "as reported in the target's Table 4", and the ICASSP paper was not read. The review then argues (claims section) that Table 4's hand-crafted baselines match the 162-speaker, ten-fold figures of the 2017 paper, and asks the authors (Questions) whether the 67.8% was run on the same 125-speaker folds. The review cannot both assert "same folds" and question it. If Table 4 really belongs to the 162-speaker, ten-fold protocol, the 2017 CHAVF 69.18% is a matched later result that ties the target, and "no later result exists on this protocol" is wrong.
   Fix: word the anchor as "67.8%, the authors' earlier augmented bottleneck feature as listed in the target's Table 4, whose protocol is not stated". Keep "level with" (the 1.3 points with no spread still do not separate the two). In "today", say the 2017 69.18% ties the target if Table 4 is on the journal protocol, and is otherwise on a different protocol. Remove "on the same folds" from `key_result` and add the missing apostrophe ("authors'").

2. **Minor, but it strengthens a finding. All six hand-crafted baselines match, not three.**
   Text at fault: "Three hand-crafted baselines in Table 4 (DCT + LDA 54.7%, DCT + MMI 52.3%, LBP-TOP + mRMR 53.1%) equal, to rounding, the planar rows".
   Evidence: 2017 Table 5 (planar) also has DCT + mRMR 52.21% (target 52.2%), DCT + CMI 51.14% (target 51.1%) and LBP-TOP + MMI 52.46% (target 52.5%). Six of six hand-crafted rows agree to rounding, which makes "unless this is chance" much weaker as an escape.
   Fix: "All six hand-crafted baselines in Table 4 (54.7%, 52.3%, 52.2%, 51.1%, 52.5%, 53.1%) equal, to rounding, the planar rows of the same group's journal paper (54.66%, 52.32%, 52.21%, 51.14%, 52.46%, 53.06%), stated there for 162 speakers in ten folds". Drop "unless this is chance" and say that one of the two protocol statements is wrong.

3. **Minor. The 2017 "visual-only" comparator uses stereo depth, a different input.**
   Text at fault: "the same group's later 69.18% with a visual-only feature"; "visual-only cascade feature and no audio in training".
   Evidence: 2017 CHAVF is the "Hybrid" row of Table 5, combining planar gray with stereo-camera depth (Bumblebee). The planar-only best in that table is LBP-TOP + mRMR + LDA at 57.24%.
   Fix: "69.18% with a gray-plus-stereo-depth video feature (planar video alone: 57.24%)".

4. **Minor. Cited decoders were dropped from the M06 (and M02) population.**
   Text at fault (Appendix): "Cited works with no record in the collection (Huang and Kingsbury 2013; Srivastava and Salakhutdinov 2012, 2014; [2]) are excluded from the count"; body: "four learn the feature with a neural network, two of them feeding HMMs".
   Evidence: the lessons require every decoder the target cites to be in the population, counted as having no source text, and the same group's earlier papers to be counted as priors. Huang and Kingsbury 2013 (a deep belief network for audio-visual recognition feeding HMMs) and the authors' own ICASSP 2015 bottleneck-feature tandem system [2] are prior neural-feature recognizers, and [2] is the direct antecedent. With them included, at least 6 of 124 prior recognizers learn a neural feature, at least 4 of them into HMMs. M02 is unaffected in substance: both are video-alone at test (121 of 124). Srivastava and Salakhutdinov 2012 is image and text and can stay out, with that reason stated.
   Fix: add Huang and Kingsbury 2013 and [2] to the population (labelled as having no source text), and restate the M06 count as 118 of 124 and the M02 count as 121 of 124, with recall updated. The verdicts do not change.

5. **Minor. "Standard" is used where the design was not usual.**
   Text at fault (Verdict): "Training the visual feature with clean audio is standard: Ngiam et al. did so".
   Evidence: by the review's own count, 1 of 122 prior recognizers used the design. The verdict code `standard` is defensible (not a first demonstration, no matched-result gain), but the prose reads as "the usual approach", which 120 of 122 contradicts.
   Fix: "Training the visual feature with clean audio is not new: Ngiam et al. did so in 2011 (1 of 122 prior recognizers), tested on video alone and gained on CUAVE".

6. **Minor. Understated attribution of the 59.9-to-69.1 climb.**
   Text at fault: "Most of the climb from 59.9% to 69.1% comes from LDA and DCT concatenation (Table 3)".
   Evidence: Table 3 starts from the DBM feature at 59.9%, and both later steps are LDA (64.4%) and DCT concatenation (69.1%). All 9.2 points come from those two stages<!--calc-->.
   Fix: "All of the climb from 59.9% to 69.1% (9.2 points) comes from LDA and DCT concatenation (Table 3)", keeping the calc marker.

7. **Minor. Earliest visual-to-acoustic estimate is earlier than 1999.**
   Text at fault: "contradicted by visual-to-acoustic estimation since 1999".
   Evidence: Barker and Berthommier position their work as extending Yehia et al. (OPTOTRAK markers on the face, Speech Communication 1998), whose correlations they "roughly agree" with. Barker is the earliest video-based case, so the citation is apt; only "since" overstates.
   Fix: "by video-based estimation of speech acoustics from lip and jaw features since 1999 [5], [6]" (or add Yehia et al. 1998 as a marker-based precedent).

8. **Minor. Unsupported JSON field.**
   Text at fault (JSON `en.session`): "Single recording session per speaker".
   Evidence: the target says nothing about sessions. The same group's 2017 paper says AusTalk has two digit sessions, and 14 of its 162 speakers attended both.
   Fix: "Not stated (AusTalk digit session; some speakers recorded twice)" or "not reported".

9. **Minor. Ngiam's error bars are not one standard deviation.**
   Text at fault: "68.7% ± 1.8 against 65.4% ± 0.6".
   Evidence: Ngiam's Table 1 caption says "the error bars show the variation (± 2 s.d.) due to random initialization".
   Fix: "68.7% ± 1.8 against 65.4% ± 0.6 (± 2 s.d. over initializations)". This also shows that Ngiam's gain clears its run spread, which supports the M02 point.

Count: 9 findings (1 major, 8 minor).
