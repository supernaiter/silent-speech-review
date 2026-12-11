Evaluator: a language model separate from the writer

Evaluation of the review of Soroush et al., "The Nested Hierarchy of Overt, Mouthed, and Imagined Speech Activity Evident in Intracranial Recordings" (bioRxiv 10.1101/2022.08.04.502829), 2026-12-11.

Version check: the source text is bioRxiv v1, "this version posted August 6, 2022" (page header), which is the target. The first public date of 2022-08 is correct. Gate: check_review.py gives 0 FAIL and 1 WARN (read budget, 10 papers besides the target). The gate counts 6,889 body characters. No banned or pipeline words appear in verdict.json, the slug JSON, the row or extra.json.

What holds up after checking:
- Standing "first of its kind" (cross-mode speech activity detector over overt, mouthed and imagined speech). This holds. de Borman et al. 2024 credit the target directly: "More recently, speech detection models were transferred between performed, mouthed and imagined speech with sEEG [21]", and they ran their own transfer "in a way similar to Soroush et al." I found no earlier detector that trains on one speech mode and tests on another. I checked Proix et al. 2022 (Nat Commun; task discrimination and Fisher distances, no cross-mode training), Martin et al. 2016 (word pairs, within condition), Pei et al. 2011 (within condition), Martin 2014 and Angrick 2021 (overt-trained reconstruction and synthesis, correctly kept as boundary priors), and Sharon and Murthy 2020 (separate heard and imagined models).
- M03 `ahead` by design. This holds against prior speech decoders, with repetition over 7 participants. The deciding priors [2] to [5] were read.
- About 0.70 from Fig. 10. I checked this against the PDF. The imagined-to-imagined box median sits at about 0.70, overt-to-overt at about 0.81 and overt-to-imagined at about 0.55. It agrees with the 69% that de Borman et al. 2024 give. Their ref. 21 is the NeuroImage 2023 version, so "journal version" is correct.
- Martin 2017 61%. Verified in thesis Sec. 3.4.2: "mean I = 61%; p<0.01" in subject 2, 55% in subject 1. The metric is the mean of the true-positive and true-negative rates, which is balanced accuracy.
- Fig. 7b gives 27 / 10 / 69 channels (verified in the PDF), so 27 of 106 is correct.
- DOIs, titles, venues and years for refs. 1 to 7 match Crossref, DataCite (thesis 7740) and arXiv (2010.05497).

## Findings

1. **Major. The nested-channel circularity finding overstates its case and does not credit the authors' own checks.**
   - Text at fault: "every channel group starts from overt-significant channels (§III.A.2)" (Verdict), and "Nesting by construction: all three channel groups start from overt-significant channels (§III.A.2), and the count of channels above chance for imagined or mouthed but not overt speech is not given (§III.A, Fig. 8), so Fig. 7b can show only nested sets."
   - Evidence: the core point is correct. The three Fig. 7 groups are defined only as overt, overt-mouthed and overt-mouthed-imagined (§III.A.2). Fig. 8 uses only "each selected channel from Fig. 7a", and Fig. 7a holds only channels in those three groups. So no non-nested group could appear.
   - However, "every" is contradicted by the same section: "This HBO-LBO hierarchy was also consistent when grouping channels using only mouthed and imagined and comparing their mouthed performances" (§III.A.2). That grouping does not start from overt channels.
   - The authors also state "no channels were found to have significantly better performance in imagined or mouthed than overt" (§III.A.1 and §III.A.2). In §IV.A they state "nearly all channels with above-chance performance in the LBO mode also performed above chance in the HBO mode, while the inverse does not hold". The review attacks the claim without first reporting these statements (fairness rule).
   - Fix: replace "every channel group starts" with "the three channel groups in Fig. 7 are defined only as overt-first nested sets (§III.A.2)". Then credit the authors: they report no channel better in a lower mode than in overt (§III.A.2), and a mouthed/imagined-only grouping "also consistent" (§III.A.2). State the finding as: neither check counts the channels that are above chance in a lower mode but not in overt, and Fig. 8 is drawn only from Fig. 7a channels.

2. **Major. The review leaves out the later non-replication of the title claim by the paper it already uses as state of the art.**
   - Text at fault: "Where the claims outrun the evidence" and the Verdict sentence on the title claim. Neither mentions de Borman et al. 2024 on nesting.
   - Evidence: de Borman et al. 2024 [6], Discussion: "However, we did not observe that the imagined speech electrodes were strict subsets of the performed or perceived speech electrodes, in contrast to Soroush et al." They also note: "while a better transfer was observed from imagined to performed speech than in the opposite direction, the detection accuracy drastically decreased compared to the unimodal case." This is the strongest evidence in the field on whether the title claim holds today. It is in a paper the review cites three times and lists as read.
   - Fix: add one bullet under "Where the claims outrun the evidence", and one clause to the Verdict's title-claim sentence. Example: "A later ECoG study with perceived, performed and imagined speech did not find imagined-speech electrodes to be strict subsets of the others [6] [later]." The `standing.today` field could carry the same point.

3. **Minor. The authors' conclusion is quoted without its qualifier.**
   - Text at fault: "That cuts against its own conclusion that overt recordings "can serve as viable surrogates" (§V)."
   - Evidence: the full sentence is "These findings also show that, with proper consideration and treatment, recordings of overt speech can serve as viable surrogates for generating imagined-speech decoding models" (§V). The rules require claims to be quoted in full.
   - Fix: quote it with "with proper consideration and treatment". Then say that the paper does not specify that treatment, and that its own overt-to-imagined median is about 0.55 (Fig. 10).

4. **Minor. Results are misreported as "models tested on imagined speech were the worst".**
   - Text at fault: "imagined-trained models transferred upward better than the reverse, and models tested on imagined speech were the worst (§III.B)".
   - Evidence: only the cross-mode overt-to-imagined and mouthed-to-imagined models were "significantly worse than all other" models (§III.B). Imagined-to-imagined showed "no significant difference" from mouthed-to-mouthed and mouthed-to-overt (§III.B).
   - Fix: "cross-mode models tested on imagined speech were the worst".

5. **Minor. The M03 state-of-the-art line understates de Borman et al. 2024.**
   - Text at fault: "de Borman et al. 2024 [later] add perceived speech in ECoG; perceived-trained models detected imagined speech above chance in 3 subjects [6]. No later study reports a three-mode matrix over participants (Appendix)."
   - Evidence: de Borman et al. report train/test accuracy matrices for performed, perceived and imagined speech (Fig. 6, "Cross-modality transfer"), run "in a way similar to Soroush et al.". They also report between-subject transfer. Their matrices are per selected electrode in selected subjects, not participant-level multi-channel medians.
   - Fix: "de Borman et al. 2024 [later] repeat the cross-mode matrix for performed, perceived and imagined speech per electrode in ECoG, and add between-subject transfer [6]. They report no participant-level multi-channel median."

6. **Minor. The standing comparison in the Verdict is unqualified.**
   - Text at fault: "its imagined-speech median of about 0.70 balanced accuracy over 7 sEEG participants (Fig. 10) tops the only earlier intracranial imagined value, 61% in one of two ECoG patients".
   - Evidence: Martin's value comes from two ECoG patients. It is for paced single words (karaoke task, Sec. 3.1), uses a GMM speech/silence model, and is the better patient's value (the other was 55%). The M06 section and `standing.basis` already say the comparison is not matched, but the first Verdict sentence does not. Angrick et al. 2021 also report an earlier intracranial imagined-trial measure (proportion of decoded speech, Fig. 4d), so "only earlier ... value" holds only for balanced accuracy.
   - Fix: "tops the only earlier intracranial imagined balanced accuracy, 61% in the better of two ECoG patients with paced single words [2], a comparison under different labels, stimuli and sensors".

7. **Minor. The "trains on the covert side" novelty needs its boundary stated.**
   - Text at fault: "The paper trains on the covert side" (M03), and the Appendix: "none trains on covert speech."
   - Evidence: thesis [2], which the review lists as read in full, already has a bidirectional cross-condition analysis that trains on imagery and tests on perception (Sec. 5.4.4, Fig. 5-6: "When the model was trained on the perception condition and tested on the imagined condition (r=0.28) ... compared to when the perception model was applied to imagined data (r=0.19)"). That analysis is music reconstruction, not speech. The `ahead` verdict survives, because it is limited to speech, but the absence claim should name this boundary.
   - Fix: add "(for speech; Martin's thesis already transferred imagery-trained music reconstruction models, Sec. 5.4.4 [2])" to the Appendix boundary-prior line.

8. **Minor. "none mouthed speech or sEEG" ignores the group's own prior sEEG detector.**
   - Text at fault: "2 include imagined speech [2], [5], none mouthed speech or sEEG (Appendix)."
   - Evidence: Soroush et al. 2021 (SMC, target ref. [2]) is a prior sEEG speech activity detector by the same group, and the M06 slot note calls the target "The group's 2021 sEEG design". The sentence holds only for the 11 classified studies.
   - Fix: "none of the 11 uses mouthed speech or sEEG; the group's own 2021 sEEG detector (target ref. 2) is the direct predecessor (Appendix)."

9. **Minor. An inference is worded as fact.**
   - Text at fault: "Label precision: coarser mouthed and imagined labels (§III.B, §IV.C) alone make fewer channels pass threshold in those modes<!--calc-->."
   - Evidence: the selection threshold is relative: mean plus one standard deviation of all channels, per fold (§II.H.2). Uniformly noisier labels therefore do not mechanically reduce the number of selected channels. The claim is a hypothesis.
   - Fix: "coarser mouthed and imagined labels (§III.B, §IV.C) could by themselves lower lower-mode accuracies and so reduce the channels passing significance, without any difference in neural substrate<!--calc-->."

10. **Minor. The year of Verwoert et al. differs between text and References.**
    - Text at fault: "Verwoert et al. 2024 [later]" in M06, but Reference 7 reads "Cell Reports, 2025, 44(9), 116241".
    - Evidence: Crossref dates the journal article 2025-09 and the bioRxiv preprint (10.1101/2024.11.29.626019) 2024-12-03.
    - Fix: write "Verwoert et al. 2025 (preprint 2024)" in the text, or otherwise make the text and the References use the same year.

11. **Minor. Collection-coverage wording appears before the Appendix.**
    - Text at fault: "10 of the 11 earlier speech detectors with source text" (M03), and "8 of the 11 earlier detectors with source text" (M06).
    - Evidence: "with source text" describes the review's own collection, not the field. It is the same kind of process wording as the banned "without text" and "full text".
    - Fix: "10 of the 11 earlier speech detectors examined (Appendix)".

12. **Minor. The location for the auditory-channel control is off.**
    - Text at fault: "Removing 40 auditory-responsive channels (§II.H.2)".
    - Evidence: the screening and removal are described in §II.F, with per-participant counts in Table I (5+3+5+7+10+5+5 = 40). §II.H.2 gives only the follow-up performance of those channels.
    - Fix: "(§II.F, Table I; §II.H.2)".

13. **Minor. Table cells have duplicated counts, and one count runs against the M11 rule.**
    - Text at fault: "Within-participant, within-mode training (10 of 11 earlier detectors) (10)", and "Labels from a paired overt or heard condition (1 of 2) (1)".
    - Evidence: the renderer appends `matched`, so the count appears twice. For M11, one of two studies is not a usual approach, and the skill states that M11 gives no field-practice count.
    - Fix: drop the parenthetical from `field` in slots.json. For M11, set `matched` to null and the field to "No common practice (2 earlier imagined-speech detectors, two different timing sources)".

Count: 13 findings (2 major, 11 minor).
