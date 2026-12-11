Evaluator: a language model separate from the writer

# Evaluation: Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition (arxiv-2106.13686-cmkdcs)

Sources checked: target text (papers/arxiv-2106.13686-cmkdcs/source/sc_text.txt, arXiv v1 2021-06-25, the same article as Interspeech 2021-432); Liu 2018 (isca-liu18h-cuedspeech, Sec. 3.2, Table 2); Liu TMM (arxiv-2001.00854, Sec. V-B and VI); Sankar 2022 (arxiv-2204.04965, Sec. 3.3-3.4, Table 1); EcoCued (arxiv-2401.17604, Tables I and IV, Sec. V-A); CMML (arxiv-2212.01083-cmlcsr, Tables 1-3); Afouras (arxiv-1911.12747) and Zhao (arxiv-1911.11502) at the quoted passages; Aboutabit 2006/2007/2008 and Heracleous 2009 opening sections; later cued speech systems in the collection (arxiv-2503.21785, arxiv-2508.00391: no French results). Published topic table read from origin/main (b4f4956) and diffed against the work-dir copy. Crossref checked for 12 of 12 DOIs (the ACM DOI resolved through the paper's own text).

What holds: every number and quote taken from the target, Liu 2018, the TMM paper and Sankar 2022 matches its source; the 15.5, 12.6, 12.1, 1.0 and ±2.3 calculations are correct as arithmetic; all DOIs and arXiv ids match their titles, venues and years; prior/concurrent/later labels are right (Fully Conv issued 2021-01-24, inside the ±6-month window of 2021-06-25; Afouras and Zhao are 2019-11, prior); the topic table edits are append-only (no published key changed or removed, `tally` untouched, five `read_fulltext` entries and seven slug-suffixed keys added, all quotes found verbatim in their sources). The central insight, that the 79% is carried by the CTC student (77%) and not by the teacher, is correct and well placed.

## Findings

1. **Major. Standing "new best" against Liu 2018 is not a matched comparison, and the review argues against it itself.**
   Text: verdict.json `"at_publication": "new best"`; `short` "New best French cued speech accuracy in 2021 (79% vs 61.5%)"; Verdict sentence 1.
   Evidence: same corpus and same metric (accuracy with insertions; Liu 2018 Sec. 3.2, target Sec. 3.2), but a different split: one 80/10/10 partition with sentence handling not stated (target Sec. 3.2) against the mean of ten sentence-disjoint 80/20 partitions (Liu 2018 Sec. 3.2). The standing rule asks for the same split. The review's own M12 section then argues that the 77% CTC student "is level with the 77.1%" that Sankar 2022 obtains only after shuffling, which suggests leakage. On Sankar's numbers, shuffling adds 8.3 to 12.2 points (70.9 vs 79.2; 64.9 vs 77.1). That is about the size of the frame-level lead (74.2 - 61.5 = 12.7 <!--calc-->) and below the sequence-level lead (17.5). The review cannot call the result a new best and also imply the split leaked. The TMM paper (76.63%, ten splits, std < 0.5%) reports correctness only, with ground-truth hand positions (Sec. VI), so it is rightly not the anchor, but the basis should say so.
   Fix: set `at_publication` to "no shared measure". Basis: "Same corpus and metric, but one split with unstated handling of repeated sentences against ten sentence-disjoint splits; the 17.5-point lead exceeds the 8-12-point shuffling bias later measured on this corpus [@sankar2022multistream], the 12.7-point frame-level lead does not; the TMM system reports correctness with ground-truth hand positions only." Rewrite Verdict sentence 1 and `short` to match, e.g. "79% French cued speech accuracy on one unmatched split, against 61.5% for the best earlier system over ten sentence-disjoint splits; a CTC student gives 77% without the audio teacher." If the writer keeps "new best", it must instead adopt Sankar's "No shuffling" label (finding 4) and drop the leakage suggestion in M12. Choose one.

2. **Major. The EcoCued "today" figure is a different measure and, read as written, is worse than the paper's own result.**
   Text: Verdict "today the best later figure on that corpus is 24.8% phoneme error under a sentence-disjoint split [3]"; standing `today`; M03 "1.0 point below the 25.8% at which that table lists this paper <!--calc-->".
   Evidence: EcoCued Table IV reports CER. Table I and Sec. V-A use the 238 distinct sentences only (193 train / 45 test, 12,872 "characters"), randomly split 4:1, with dlib/mediapipe front-ends at 30 fps. That is a different subset, unit count and split from the target's 476 recordings. The JLF rows in EcoCued (35.6, 27.5, 27.5, 25.8 on French) are exactly 100 minus the target's Table 1 values, so they are copied, not rerun. The "1.0 point below" comparison therefore sets a rerun against a copied number from another protocol. Also, 24.8% error is about 75.2% accuracy <!--calc-->, below the paper's own 79% (21% error). A reader of the Verdict infers that the paper has been overtaken, which no matched measure shows. No later French result is higher on a matched protocol: arxiv-2503.21785 and arxiv-2508.00391 report no French numbers, and Sankar 2022's best order-preserving value is 70.9% on the corrected V2 transcriptions.
   Fix: in verdict.json set `today` to "no matched later figure: the best later French figure, 24.8% character error on 238 distinct sentences split 4:1 [@liu2024ecocued], lists this paper's frame-level row copied from its own table; the 79% has not been rerun." In the Verdict replace the clause with "no later work reran it; the best later French figure, 24.8% character error on a 4:1 split of the distinct sentences [3], is on another protocol." Delete the "1.0 point below" sentence in M03, or state that the 25.8% is copied. Change "phoneme-level error" to "character (phoneme) error rate" throughout, including the slots `sota` cells and the appended `state_of_the_art_<slug>` metric.

3. **Major. M03 "ahead by design" is not supported under the stated rules.**
   Text: "Verdict: ahead by design. None of the 6 earlier cued speech recognisers ... the CTC student holds on three data sets."; Verdict "The training component is ahead by design for cued speech"; slots M03 `ahead`.
   Evidence: (a) The rules count precedents from any signal unless a narrower boundary is explicitly justified. Afouras (2019-11, Fig. 1: "CTC loss on the ASR-generated transcripts is combined with minimizing the KL-divergence between the student and teacher posterior distributions") is the same design as the target's KL+CTC variant. Zhao (2019-11) distils at sequence and frame levels. Li et al. ICASSP 2019, which Afouras calls the closest work, distils an ASR teacher into an audio-visual student. The review itself calls the design "[prior] practice in lip reading", and it marks M02 (the same audio teacher) `standard` with the note "Audio-teacher distillation already existed in lip reading". The only boundary given is a bare statement in the appended inclusion rule ("outside this population"), with no reason why a lips-plus-hand student differs from a lips-only one for this design. (b) By SKILL.md step 4, a design that existed elsewhere and is first made to work for a new task is `ahead` only under (b) or (c). (b) needs a matched condition beyond run spread, which finding 1 rules out. (c) does not apply, since continuous cued speech recognition existed (Liu 2018). (c) Repetition: the teacher term, the paper's contribution, gains on 2 of 3 sets for cosine (+2.0, +2.8, -1.1) and on 0 of 3 for KL (-2.0, -0.2, -3.4) (Table 2). "The CTC student holds on three data sets" compares against nothing prior on the two British sets: the only British comparator, Fully Conv, is concurrent. (d) What carries the gain, a CTC-trained recurrent sequence model, was standard in visual speech recognition by 2021.
   Fix: change M03 to `standard`. Write: "The audio-teacher term transfers the lip-reading design [5], [6] to cued speech. It is the first neural sequence recogniser and the first audio teacher among the 6 earlier cued speech systems (Appendix), but the teacher term helps on 2 of 3 data sets with cosine and on none with KL, and the lead over the HMM systems rests on an unmatched split." Remove "ahead by design" from the Verdict. With standing set to "no shared measure" (finding 1), the "best of its time needs an ahead" rule no longer applies. If the writer keeps `ahead`, it must state and justify the cued-speech boundary in the prose and the Appendix, and must not also call M02 `standard` for the same element.

4. **Major. The review omits that its key source classifies this paper as not shuffled and better on the original corpus.**
   Text: M12 "the CTC-only 77% is level with the 77.1% that the CTC recogniser of [4] obtains on the original corpus only after shuffling, and 12.1 points above its order-preserving 64.9%"; Verdict "on a corpus where shuffling repeated sentences adds more than 8 points [4]".
   Evidence: Sankar 2022 Table 1 lists "Wang et al. [13] CNN Cross-distillation No 74.2", with "No" in the Shuffling column, and the text says "when considering the original CSF corpus, our system performs significantly worse than the one proposed in [13] (64.9% vs. 74.2%)" (Sec. 3.4). The review uses [4] for the leakage suggestion but hides that [4] read the target as unshuffled. The 77 vs 77.1 match also crosses front-ends (the target's 2018 CNN features against Sankar's MediaPipe features), so it is weak evidence of leakage.
   Fix: add to M12: "Sankar et al. list this paper as unshuffled and below it on the original corpus (64.9% vs 74.2%) [4]; the paper itself does not state how the two recordings of each sentence were split (Sec. 3.2)." Reword the 77 vs 77.1 sentence as an inference that crosses front-ends, or drop it.

5. **Major. M12 says the split "undoes" a named conclusion, but the review's own numbers show only part of it is in doubt.**
   Text: "This undoes two named conclusions. 'We verify the effectiveness of knowledge distillation' (Sec. 3.3.2): ... ±2.3 points, wider than the 2-point cosine gain <!--calc-->. And the size of the lead".
   Evidence: the quoted conclusion covers frame-level distillation, where the gain is 9.8 points (64.4 to 74.2, Table 1), far outside ±2.3. The review itself writes "the teacher repairs a weak objective" and accepts that gain. The ±2.3 interval is for one system's accuracy, not for a paired difference on the same test set, which has a smaller spread; the TMM paper reports std < 0.5% across ten splits on this corpus (Sec. V-B). "The size of the lead" is not a conclusion the paper names.
   Fix: "This leaves the sequence-level teacher gain (+2 points, Table 2) within the test-set uncertainty of one 10% split (about ±2.3 points for one system <!--calc-->); the frame-level gain (9.8 points) stands, but against a cross-entropy student 12.6 points below the CTC student." Drop "two named conclusions" and "the size of the lead".

6. **Minor. Count: "All 6 earlier cued speech recognisers were trained as HMMs" is wrong for 2 of 6.**
   Text: M03 usual approach; Appendix "HMM training 6 of 6", "three HMM studies from 2006-2008"; appended `prior_time_tally_<slug>` `hmm_training: 6`.
   Evidence: Aboutabit 2006 ("lip-shape classification of vowels for each cued speech hand position") and Aboutabit 2008 ("a three dimensional mono-Gaussian classifier of the three lip parameters ... for each of the five CS hand positions") are Gaussian vowel classifiers, not HMMs. The misclassification comes from the published table's `filtered_population`, but the writer's per-target tally repeats it.
   Fix: "HMM training 4 of 6, Gaussian segment classifiers 2 of 6 (Aboutabit 2006, 2008); neural sequence loss 0 of 6; audio teacher 0 of 6." In the body write "4 of the 6 earlier cued speech systems were HMMs and the other 2 were Gaussian vowel classifiers". Add a corrected `prior_time_tally_<slug>` value under the slug-suffixed key only; do not touch the published keys.

7. **Minor. The teacher effect is reported selectively.**
   Text: Verdict "the teacher, which adds 2 points on French and loses on the five-cuer British set".
   Evidence: Table 2: cos+CTC 71.4% against CTC 68.6% on the single-cuer British set (+2.8), and KL+CTC is below CTC on all three sets.
   Fix: "the cosine term adds 2 to 3 points on the two single-cuer sets and loses 1.1 on the five-cuer set; the KL term loses on all three (Table 2)".

8. **Minor. "Later tables carry this paper only at 74.2%" is too broad.**
   Text: Verdict; claims section "Later tables of the same group list only the frame-level rows".
   Evidence: CMML Table 2 reran "JLF + COS + CTC [10]" on the Chinese corpus (33.5 / 68.2 CER single / multi-cuer, against 35.6 / 41.9 for CNN + CTC), and EcoCued Table II reran "JLF". The sequence-level variant has been rerun, though not on French. The multi-cuer result (68.2 vs 41.9) supports the review's point that the teacher term fails across cuers.
   Fix: "on French, later tables carry this paper only at 74.2% [4], [3]"; optionally add "rerun on the Mandarin multi-cuer set, the cosine-plus-CTC variant reaches 68.2% character error against 41.9% for plain CTC [9]".

9. **Minor. The "first attempt" sentence attacks a claim the paper did not make.**
   Text: "The 'first attempt' claim (Sec. 1) holds for cued speech only".
   Evidence: the claim reads "the first attempt to apply cross-modal knowledge distillation method to automatic CS recognition", which is already scoped to cued speech. The overreach is elsewhere: "we innovatively propose a cross-modal knowledge distillation architecture" (Sec. 1) and "a novel sequence-level knowledge distillation strategy" (Sec. 2.3), neither of which cites [5] or [6].
   Fix: "The 'first attempt' claim (Sec. 1) is correct for cued speech, but 'a novel sequence-level knowledge distillation strategy' (Sec. 2.3) and the 'innovatively' proposed architecture (Sec. 1) leave out the lip-reading precedents [5], [6]."

10. **Minor. M11 choice misattributes reference construction.**
    Text: slots M11 "Text converted to phonemes by LIA_PHON and eSpeak".
    Evidence: Sec. 3.1 uses Lliaphon and eSpeak for the Common Voice teacher data ("Datasets for teacher model pre-training"). The French student references come from the corpus (Liu 2018; TMM Sec. V-A: Lliaphon output "post-checked manually").
    Fix: "Teacher transcripts converted by LIA_PHON (French) and eSpeak (English); student references from the corpus transcriptions".

11. **Minor. M12 state-of-the-art cell is not a result on the same condition.**
    Text: M12 `sota` "24.8% error, 4:1 sentence-disjoint split [@liu2024ecocued]".
    Evidence: an evaluation-protocol slot has no result on the same condition, and by finding 2 the value is on another subset and metric.
    Fix: set the M12 `sota` to "–". Keep the protocol reference in the prose.

12. **Minor. The Appendix and the appended table describe the lip-reading precedents as "the two earliest".**
    Text: Appendix "read as the two earliest audio-teacher designs for lip reading"; appended `inclusion_rule_<slug>` "checked separately against the two earliest such studies".
    Evidence: both are 2019-11. Li et al. ICASSP 2019 (May 2019) is earlier, distils an ASR teacher into an audio-visual student, and is cited by Afouras as the closest work. It is not a lip-only student, so "earliest for lip reading" can be defended, but "two earliest such studies" in the JSON is not.
    Fix: "the two earliest lip-only audio-teacher designs" in both places, or name Li et al. 2019 as the earliest audio-visual one.

13. **Minor. The Fully Conv shuffling is stated more firmly than its source.**
    Text: "Fully Conv [12] is [concurrent] and used a shuffled split according to [4]".
    Evidence: Sankar 2022 writes "as it seems to be the case in this study".
    Fix: "and, according to [4], probably used a shuffled split".

14. **Minor. The M13 note names the wrong teacher for the French result.**
    Text: slots M13 note "No training or inference cost for the 1,118-hour teacher".
    Evidence: the French teacher used 350 h and the English teacher 1,118 h (Sec. 3.1).
    Fix: "No training or inference cost for the 350-hour (French) and 1,118-hour (English) teachers."

Count: 14 findings (5 major, 9 minor).
