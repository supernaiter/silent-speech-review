Evaluator: a language model separate from the writer

# Evaluation: Speaker-independent classification of phonetic segments from raw ultrasound in child speech (arxiv-1907.01413)

Source checked: wiki `papers/arxiv-1907.01413/source/text.txt` (arXiv v1, 2019-07-01). It is the ICASSP 2019 paper itself (same title, authors and content; Crossref gives ICASSP 2019, pp. 1328-1332, issued 2019-05). Comparators checked: Kim et al. 2017 (TASLP), Fabre et al. 2015, Al Ani et al. 2024, Xu et al. 2024 (OJEMB, doi:10.1109/OJEMB.2024.3374966, in the wiki), Shandiz et al. 2021 (Interspeech), Potamianos et al. 2001, and the M03/M12 audits. All six DOIs resolve to the stated titles, venues and years.

## Findings

1. **Major: a later result on the same task, split and metric was missed, so the standing, the M12 state-of-the-art cell, `short` and linkedin.txt are wrong.**
   Text at fault: "a later figure on the task, 82.32% precision on nine children [3], uses another metric and split" (Verdict); verdict.json `today: null` and basis "No earlier or later work reports held-out-speaker accuracy on the UXTD four-class task with all 58 children"; `short` "has no matched earlier or later figure"; M12 State of the art "82.32% precision, nine children (2024)"; linkedin.txt "has no matched earlier figure, and the later 82.32% ... is precision on a nine-child subset".
   Evidence: Xu, You, Zhu, Feng, Feng, Yang, "Masked Modeling-Based Ultrasound Image Classification via Self-Supervised Learning", IEEE OJEMB 5:226-237, 2024 (wiki `doi-10.1109-ojemb.2024.3374966`, open access). Its Sec. on ultrasound tongue images uses the same four place classes, UXTD with 58 speakers, about 10,700 mid-phone examples, and the four scenarios "Similar to [11]", with leave-one-patient-out for subject-independent. Its Table II copies the target's no-mean rows exactly (Raw UTI + CNN 66.56 / 74.70 / 59.42 / 72.67%), which confirms the protocol is the same. It reports subject-independent **accuracy** of 84.03% (patch masking), 84.94% (horizontal) and **85.18% (vertical masking)**. One condition differs: self-supervised pretraining on about 460,819 unlabelled frames from all utterances, which very likely include the held-out children's frames. The paper compares only against the no-mean baseline. The same line began with Xiong et al., ICASSP 2022, pp. 8262-8266 and You et al., ICASSP 2023, "Raw ultrasound-based phonetic segments classification via mask modeling". Both are on UXTD and both are cited in Al Ani 2024 (Sec. 2: "previously used in studies by (Ribeiro et al., 2019) and (Xiong et al., 2022)"; "You et al. ... increased the classification accuracy in four different circumstances by an average of 13.33%"). The writer read Al Ani 2024, so these pointers were in a source it had read. The JSON `later_work_open` note shows the writer stopped at the closed-access ICASSP versions and missed the open journal extension in the collection.
   Fix: set `today` to 85.18% [Xu et al. 2024, OJEMB], subject-independent accuracy on the same 58-child leave-one-out split, with self-supervised pretraining on unlabelled frames that likely include the test children. Name You et al. 2023 / Xiong et al. 2022 as the earlier versions of this line. Replace the Al Ani precision figure in the M12 SOTA cell and the M03 SOTA line ("no later speaker-conditioned result" can stay, but add that the best later accuracy, 85.18% without speaker conditioning, beats the target's 67.00% with it by 18.18 points<!--calc-->). Rewrite `short` and linkedin.txt to match. Add [later] references for Xu et al. 2024 and, if a locator is confirmed, Xiong et al. 2022.

2. **Major: "no shared measure" is the wrong standing label.**
   Text at fault: `at_publication: "no shared measure"` and "The headline has no shared measure".
   Evidence: the target defines the UXTD four-class 58-child leave-one-out accuracy task (Sec. 2.2, 2.4). No earlier work reports it: the M12 audit's 27 priors include none, and Xu 2017 and Fabre 2015 are different tasks. Later work (finding 1) adopts exactly this measure. The paper is therefore the first result on a task that later became shared.
   Fix: `at_publication: "first of its kind"`. Keep Xu 2017 as the closest earlier speaker-independent ultrasound classifier, and give today's standing as in finding 1.

3. **Minor: the M03 "first in ultrasound" wording uses the M12 denominator and sits uneasily next to `standard`.**
   Text at fault: "Feeding the mean is a new form and the first speaker conditioning in an ultrasound decoder (0 of 27, Appendix), but not a new design: standard."
   Evidence: the 27 is the M12 split-design population, labelled only by train/test speaker split, not by speaker conditioning. The M03 Appendix population is 17 decoders with "ultrasound members 0", which is a different statement. On point (1) of the brief, the `standard` verdict itself holds. Kim et al. 2017 extracted "an i-vector from articulatory data of each utterance and the i-vector is combined with articulatory data" (Sec. III-C), "concatenated with fMLLR-transformed features as input" (Sec. IV). That is a label-free, signal-derived speaker vector appended to the input. It is per utterance rather than per speaker, so the review's "speaker vector" is acceptable but should say "per-utterance". SKILL.md says a component "first made to work for this task" is `ahead` under (b) or (c). Neither applies here: (b) has no prior matched value, and (c) fails because speaker-independent ultrasound classification was already shown by Xu 2017 and Fabre 2015. The review does not say this.
   Fix: write "none of the 27 earlier ultrasound decoders in the split audit conditions on the speaker (Appendix)", or label conditioning in that audit explicitly. Add one clause on why this is not `ahead`: no earlier matched value, and the capability was already shown [2][6]. Write "a per-utterance i-vector" for Kim.

4. **Minor: decoders the target cites are left out of the M12 denominator.**
   Text at fault: "22 of 27 earlier ultrasound decoders ... and one holds out a speaker with no data from them" and Appendix "Cited by the target but outside the collection: [2]".
   Evidence: writer_lessons require that the population include "every decoder the target itself cites". Xu 2017 (ref [25]) is an earlier held-out-speaker ultrasound classifier, so the counts should be 22 of 28 with no held-out test and 2 with a held-out speaker. Liu et al. 2016 (ISCSLP, ref [22]) is also excluded only because it is not in the collection. Count dates: target first public is the ICASSP proceedings, Xplore 2019-04-17 (per the writer's own `bibliography` note), so the prior cutoff should be 2018-10, not 2018-11. No member falls in that month, so the counts do not move. The arXiv version (2019-07) is later and does not change prior/concurrent labels.
   Fix: include the cited decoders in the denominators (28, or 29 with Liu 2016 if its split is known), state the held-out count as 2, and correct the cutoff wording in the audit.

5. **Minor: the concurrent count in the M12 Appendix is inflated by old papers.**
   Text at fault: "16 [concurrent]".
   Evidence: the audit's concurrent list includes `isca-hueber08b_interspeech` (2008, "Phone Recognition from Ultrasound and Optical Video Sequences", a version of the prior `isca-hueber08_interspeech`) and `isca-sung14_interspeech` (2014, Korean palatalization phonetics, not a decoder).
   Fix: merge the Hueber 2008 item as a version of the prior entry and exclude Sung 2014 (phonetics). The concurrent count becomes at most 14.

6. **Minor: the mean-frame leakage point understates what the paper says.**
   Text at fault: "The held-out child's mean frame may come from that child's test frames (Fig. 2 shows both); if so, ..." and the first question for the authors.
   Evidence: Sec. 2.4 defines the speaker mean as "the pixel-wise mean of all raw frames associated with a given speaker", and the Conclusion says "Using the mean of all ultrasound frames for a new speaker". As written, the paper describes a mean that includes the test frames.
   Fix: quote Sec. 2.4 and the Conclusion and state the issue directly: as described, the speaker-independent condition uses the test child's unlabelled test frames. Keep the question as a request for confirmation.

7. **Minor: Potamianos 2001 is cited as the label-free precedent but is not in the M03 population.**
   Text at fault: "lip reading used feature mean normalization [5]".
   Evidence: the 17 M03 members include Potamianos 2003 (labelled adaptation) but not Potamianos 2001. Potamianos 2001 does use FMN ("feature mean normalization (FMN) is employed"). The six label-free members are Vanegas 1998, Jou 2005, Lan 2010, Wang 2014, Wang 2015 and Kim 2017.
   Fix: either add Potamianos 2001 to the population (making it 18) or cite a member, for example Lan et al. 2010 or Vanegas et al. 1998, for lip-reading normalization.

8. **Minor: process notes in the JSON.**
   Text at fault: `verification_status.later_work_open` ("... are closed access; whether they report ... is open, so the standing today is left without a matched value") and `xu2017` ("characterized from the target's Sec. 1.2").
   Evidence: rules.txt and writer_lessons ban process notes in JSON fields.
   Fix: delete `later_work_open` once finding 1 is applied, and rephrase `xu2017` as a bibliographic fact or drop it.

## Points checked and found correct

- Table 1 contradiction (brief point 3): the adapted CNN falls from 72.67% to 71.30% and the adapted PCA DNN from 68.37% to 68.02% with the speaker mean. The multi-speaker CNN gain of 0.11 points is right. "Speaker means improve results across all scenarios" is quoted exactly (Sec. 3). The finding stands.
- Other numbers: 59.42 to 67.00 (+7.58), 54.15 to 60.52, the gap to seen speakers 15.28 to 7.81, "CNN best in 6 of 7 rows", and Fig. 3 (68.89 at 50 frames vs 66.56 dependent; about 185 examples per speaker) all match the paper.
- Kim et al.: the i-vector and fMLLR each degraded LSTM/BLSTM, and the paper uses leave-two-subjects-out with 6 folds. Fabre et al.: below 40 images, the speaker-independent system "outperforms significantly the speaker-dependent one".
- Al Ani: 82.32% precision on nine children is correct as stated.
- Format: English only; no banned words before the Appendix; Verdict has 5 sentences; body 6,775 characters from the Verdict heading.
- linkedin.txt matches the review's content and dates ("ICASSP 2019; arXiv 2019"), but it repeats the finding-1 error.

Count: 8 findings (2 major, 6 minor).
