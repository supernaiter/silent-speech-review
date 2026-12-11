Evaluator: a language model separate from the writer

# Evaluation: lip-reading-to-distinguish-phrases-using-squeezenet

Date: 2026-12-11. Work dir: /home/user/lw/lip-reading-to-distinguish-phrases-using-squeezenet/ (local fallback).
Sources checked: target text (wiki `mjpas-306-squeezenet/source/text.txt`; both target ids hold the same PDF, sha256 122977a7…d4cc), Petridis et al. 2019/2020 (arxiv-1904.01954) Table 1 and Sec. 5, Petridis et al. 2018 (arxiv-1802.06399) Secs. 2-5 and Tables 1-2, Petridis et al. 2017 multi-view (arxiv-1709.00443), Sepas-Moghaddam et al. 2021 (arxiv-2105.02802) Tables 2-3, Isobe et al. 2021 (mdpi-fi13070182) Table 4, the audit file, and Crossref records for the seven DOIs (one did not resolve through the API: 10.1109/LSP.2016.2603342, a well-known MTCNN DOI, accepted).

What holds: the 10-vs-6 participant contradiction (Sec. 4 vs Sec. 5) and the 18,000-vs-32,400 frame contradiction (Sec. 4 vs Sec. 5) are quoted correctly; 24,729 + 7,680 = 32,409 and 24,729/32,409 = 76.3% are right. 93.6% (s.d. 1.0, max 95.6, 40 train/validation subjects, 12 test subjects) is the right reading of Table 1 of [2]. 69.7% (s.d. 2.1), 20/8/11 participants, frontal camera only, ten runs, and the 8.5-point normal-to-silent loss match [3] Sec. 4.2, Table 2 and Sec. 5. The ibug-avs.eu link to [3] is right ([3] footnote 2). 91.02% frontal for [6] matches Table 4. The design counts 9 / 3 / 0 and the split count 8 of 12 match the audit labels. All checked DOIs match title, venue, volume and pages. Body length is within 2,500-7,000 by the gate's measure. No banned words found before the Appendix.

## Findings

1. **major** - Headline unit stated as fact, contradicted by the review's own Questions.
   Text: Verdict "it scores 7,680 test frames from an 80/20 division counted in frames"; `short` "Its 90% is a per-frame score with no held-out speakers"; standing.basis "The target scores frames divided by count".
   Evidence: the paper never says the 90% is computed over the 7,680 test frames. Sec. 5 ties it to "6 participants" ("A precision rate of 90% was achieved Utilizing 6 participants"), and the Abstract gives "accuracy of 90%" with no unit. The review's own Questions ask "Is the 90% a per-frame or a per-utterance accuracy". "no held-out speakers" is also not stated in the paper. The paper gives no split at all.
   Fix: Verdict: "it is reported after an 80/20 division counted in frames (24,729 / 7,680 frames, Sec. 5), with no per-utterance score and no stated speaker split". short: "Its 90% comes from a division counted in frames with no stated speaker split; earlier work on the same ten phrases scores whole utterances of unseen speakers (93.6% on OuluVS2, 69.7% on its iBUG source)."

2. **major** - "No study since passes either mark" is too broad, and the Appendix does not support it.
   Text: Verdict "no study since passes either mark (Appendix)".
   Evidence: the review's own population includes Sepas-Moghaddam et al. 2021 (arxiv-2105.02802, included in the audit), which reaches 96.8% (0°-45°-90°) and 95.6% (0°-90°) on the ten OuluVS2 phrases (Table 3, speaker-independent with 12 test subjects, Sec. 4.3). Both exceed 93.6. Those are multi-view results, so the mark holds only for the frontal view alone, and the sentence does not say so. Outside the collection, Zhao, Ma, Feng and Song, "Speech Guided Disentangled Visual Representation Learning for Lip Reading", ICMI 2021 (doi:10.1145/3462244.3479952), reportedly reaches 96.5% on OuluVS2 phrases with LRW pretraining. The publisher page returned 403, so the view and split are unverified, but the claim cannot rest on "(Appendix)" when the Appendix counts 0 later works and searches only the collection.
   Fix: "on the frontal view with held-out speakers, no later study in the population passes 93.6% (best: 91.02% [6], Appendix); multi-view systems reach 96.8% [Sepas-Moghaddam 2021, later than [2]]". Check Zhao et al. 2021 before keeping any "no study since" wording.

3. **major** - Wrong statement about the deciding priors' frame handling.
   Text: M06 "the one prior that labels each frame passes the frames through a BLSTM and takes 'the majority label over each utterance' (Sec. 3 of [3])"; also "0 classify frames one by one".
   Evidence: frame-level labelling with a majority vote is the Petridis group's standard design, not one paper's. [2] gives labels to "each frame" and uses "The majority label over each utterance" (arxiv-1904.01954 lines 388-389). [4] "provides a label for each input frame" (arxiv-1701.05847 Sec. 3). Petridis et al. 2017 multi-view (arxiv-1709.00443) "Each frame is labelled". The AV-fusion paper (arxiv-1709.04343) gives "a label for each input frame. The majority label …". At least five of the twelve prior recognizers classify each frame. The real difference from the target is that a BLSTM supplies temporal context before the per-frame label, and that a vote combines the labels into one per utterance.
   Fix: "the Petridis-group recognizers [4] [2] [3] also label every frame, but after a BLSTM has seen the sequence, and take the majority label over the utterance". Reword "0 classify frames one by one" to "0 classify frames without temporal context or an utterance-level vote".

4. **minor** - Comparator choice on the iBUG corpus is not mode-matched.
   Text: Verdict and State of the art "69.7% for normal speech with 11 held-out participants".
   Evidence: the review itself says the target does not state the speech mode. [3] Table 2 matched-mode results are 69.7 (normal), 70.8 (whispered) and 64.4 (silent). The best matched-mode value on that corpus is therefore 70.8. [3] Sec. 5 also states that its numbers are lower than OuluVS2 because of "fully automatic extraction of the mouth ROIs and the presence of some segmentation errors". That caveat belongs to the authors and matters when 69.7 is put beside the target's 90.
   Fix: "64.4-70.8% across matched speech modes (69.7% normal) with 11 held-out participants [3], with automatic ROIs and some segmentation errors as the authors note (Sec. 5 of [3])".

5. **minor** - OuluVS2 comparator stated as the mean without the stronger single-run priors.
   Text: Verdict "the best earlier results … 93.6% (mean of ten runs…)".
   Evidence: in Table 1 of [2], the prior single-run numbers on the frontal view are 95.0 (Han et al. 2017, trained on all views), 94.1 (Chung and Zisserman 2016b, LRW pretraining) and 93.2 (Chung and Zisserman 2016a). [2]'s own maximum is 95.6. Petridis et al. 2017 multi-view gives a frontal maximum of 94.7 (arxiv-1709.00443). The mean is a fair conservative choice, but "best earlier result" should name the maximum together with the mean, since the target reports one number.
   Fix: "93.6% mean of ten runs (max 95.6%; 94.1% with LRW pretraining [Chung and Zisserman 2016b])".

6. **minor** - The "8 of 12" figure loses its qualifier in the Verdict.
   Text: Verdict "8 of the 12 hold out test speakers (Appendix)".
   Evidence: the Appendix and M12 restrict this to "stated in the study's own text". Two of the other four (arxiv-1710.07161, isca-zimmermann17_avsp) use the OuluVS2 challenge test set, which is the speaker-independent 12-subject protocol. The unqualified figure understates the field norm.
   Fix: "8 of the 12 state held-out test speakers in their own text and two more use the speaker-independent challenge test set (Appendix)", or keep the qualifier.

7. **minor** - Repeated reports of one experiment are counted as separate studies.
   Text: Appendix "temporal back end 9"; M06 "of 12 earlier recognizers".
   Evidence: the frontal single-view encoder+BLSTM result of 91.8 (1.1) appears in arxiv-1709.00443 (line 215), in arxiv-1904.01954 Table 1 ("End-to-End (Raw Image) 91.8 (1.1)") and in Isobe Table 4 as [11]. arxiv-1701.05847 and arxiv-1709.04343 (video-only rows) carry the same visual stream. The rules say to dedupe multiple reports of the same experiment. The 0-of-N verdict does not change, but the denominators may.
   Fix: dedupe the Petridis-group visual-only reports or state in the Appendix that same-group papers reusing one visual model are counted separately, and why.

8. **minor** - Inference stated as fact.
   Text: M12 "no individual is held out"; Claims "Sec. 3 describes the author's cameras".
   Evidence: the paper states no split. Sec. 3 says the clips "were captured through the installation of cameras in front of a diverse group of participants", and Sec. 4 says "The location where we recorded the videos is https://ibug-avs.eu/". Neither claims the author's own cameras explicitly.
   Fix: "the paper names no held-out individual (Sec. 5)" and "Sec. 3 describes cameras placed in front of the participants".

9. **minor** - Metric wording inconsistency in the paper is not raised.
   Evidence: the 90% is called "accuracy" in the Abstract and a "precision rate" in Sec. 5. For a ten-class problem these differ. This is an internal inconsistency of the kind the "claims outrun" section is for.
   Fix: add it to the Participants bullet, quoting both.

10. **minor** - Year of [2] is inconsistent.
    Text: State of the art "(2019) [2]", M12 "(2019) [2]", and standing; the reference reads "Pattern Recognition Letters, 2020".
    Evidence: the first public version is arXiv 1904.01954 (2019-04), and the journal year is 2020 (Crossref). The frequent-errors list requires years to agree.
    Fix: write "(arXiv 2019, PRL 2020)" once, or use 2020 throughout with first-public dating in the Appendix.

11. **minor** - Table cell rendering duplicates the count.
    Text: M06 "Prior ten-phrase recognizers (12): decision from the whole frame sequence (12) (12)"; M12 "… test speakers held out (8) (8)".
    Evidence: the `field` text already carries the count, and the renderer appends `matched` again.
    Fix: drop the count from `field` in slots.json (e.g. "Prior ten-phrase recognizers: decision from the whole frame sequence") and keep `n`/`matched`.

Count: 11 findings (3 major, 8 minor).
