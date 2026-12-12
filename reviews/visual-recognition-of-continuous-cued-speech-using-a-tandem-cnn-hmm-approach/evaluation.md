Evaluator: a language model separate from the writer

# Evaluation: Visual recognition of continuous Cued Speech using a tandem CNN-HMM approach (isca-liu18h-cuedspeech)

Sources checked: target text (wiki isca-liu18h-cuedspeech/source/text.txt, Interspeech 2018 pp. 2643-2647; correct article, correct authors, although the wiki manifest lists wrong authors); Heracleous, Beautemps, Hagita, EUSIPCO 2012 (open proceedings PDF, sha256 038ce37e... matches external_sources.json); Heracleous 2009 (wiki); EcoCued, arXiv 2401.17604 (wiki, Sec. V-A and Table IV); Wang 2021 cross-modal KD (wiki, Tables 1-2); Sankar 2022 (wiki); Liu 2021 TMM (wiki); Tatulli 2017 (wiki); the local cued-speech reviews of Wang 2021 CMKD, Sankar 2022 multistream, Liu 2021 re-synchronisation and Papadimitriou 2025. DOIs 1-14 checked: all match title, venue, year and pages. check_review.py run read-only: 0 FAIL, 1 WARN (9 papers read), body 6,905 characters.

What holds: the "first of its kind" standing at publication. Heracleous 2012 used painted lips and finger marks ("The speakers' lips were painted blue, and color marks were placed on the speakers' fingers", Sec. 2.1) on "50 French isolated words and short phrases, each one repeated 29 times", with 31 monophone HMMs and early (concatenative) fusion; 82.9% and 81.5% are correct. No earlier recogniser in the wiki or the target's reference list decoded connected sentences or decoded lips and hand jointly from unmarked video. Target numbers (73.3/61.5, 68.3/58.4, 51.0/36.5, 74.0, ~4% interval, 238x2 sentences, 50 fps, 720x576, 34 classes, stream weights) all match. Heracleous 2009 95.2% (multistream, Table 1), Sankar 2022 68.52/72.33 and the 6-point correction, Liu 2021 72.04/76.63 all match.

## Findings

1. **Major. The "today" comparison with EcoCued is presented as like-for-like and EcoCued is called the best later system.**
   Text: Verdict "on the same French corpus the best later system reports 24.8% error against this paper's 38.5% [[3]]"; standing.today "24.8% error on the same corpus, random 4:1 sentence-disjoint split"; M01 and M06 table cells "24.8% error, same corpus [[3]]"; M06 State of the art "24.8% error on the same corpus with a random 4:1 sentence-disjoint split [[3]], against 38.5% here".
   Evidence: EcoCued Sec. V-A relabels French with "35 French phonemes" (target: 34 classes), resamples video to 30 fps (target: 50 fps), uses one split of the 238 distinct sentences ("randomly split as 4 : 1 without repeated sentences"), and reports CER. Its own Table IV lists the target ([7]) as "ResNet18 + HMM 38.0", a re-implementation, not the 38.5 the review derives from 61.5% accuracy. CMML ([14] in EcoCued) is at 24.9, a tie. Two of the earlier cued reviews say this outright: the Sankar 2022 review's standing ("24.8% phoneme-level error on a 35-phoneme relabelling with a sentence-disjoint 4:1 split ... is not like-for-like") and the Liu 2021 review's standing ("under a different protocol (238 sentences, one 4:1 split, 35 phonemes)"). The Wang 2021 CMKD review says EcoCued's table "copies this paper's frame-level row". EcoCued is also not the lowest later error on this corpus. Wang 2021 CMKD reports 79% accuracy (cos+CTC, Table 2), about 21% error<!--calc-->, and the Sankar 2022 review records 79.6% for Wang 2021 hand-shape. Both are on shuffled splits, so neither is like-for-like either.
   Fix: in the Verdict, standing.today and the M06 State of the art, say that there is no later figure under the target's protocol (ten sentence-disjoint partitions, 34 classes). EcoCued reaches 24.8% CER on a 35-phoneme relabelling with one 4:1 split, and in its own table it places a re-implementation of this system at 38.0<!--calc-->. Drop "best later system". Set the M01 and M06 State of the art cells to "–", or carry the conditions in the cell ("24.8% CER, 35-phoneme relabelling, one 4:1 split [[3]]").

2. **Major. The M01 State of the art under-reports [12].**
   Text: "74.2% accuracy with an audio teacher on an 80/10/10 split (2021) [[12]]".
   Evidence: 74.2% is the frame-level JLF3 row (Table 1). The paper's best is the sequence-level "cos+CTC 79%" on French (Table 2), also with the audio teacher. The Wang 2021 CMKD review leads with 79%.
   Fix: "79% accuracy (CTC plus cosine audio-teacher term; 74.2% frame-level) on one 80/10/10 split with unstated handling of repeated sentences (2021) [[12]], [later]". Add the split caveat, because the Sankar 2022 review measured an 8-12-point shuffling bias on this corpus.

3. **Major. The standing leaves out the stronger later results on the same task (French, one cuer, connected sentences, unmarked video) on CSF22.**
   Text: standing.today and Verdict sentence 1 limit "today" to CSF18 and EcoCued. The review never cites the M06 topic table's own state-of-the-art entry (arxiv-2306.08290, 22.5% PER on the CSF2022 108-sentence test set) or the 8.35% PER of Papadimitriou 2025 recorded there.
   Evidence: the M06 audit's state_of_the_art and the Papadimitriou 2025 review's standing ("8.35% PER ... CSF22 official split (108 test sentences, one professional cuer)"). The standing's own task definition ("connected French cued speech sentences from video without artificial marks, one cuer, no lexicon or language model") is met by those systems. Only the corpus differs.
   Fix: add to standing.today and the Verdict: "on the larger [later] CSF22 corpus with one professional cuer, phoneme error has fallen to 22.5% (2023) [Sankar 2023] and 8.35% (2025) [Papadimitriou 2025]; different corpus and split". Cite both, labelled [later].

4. **Major. The populations behind "0 of 5" and "5 of 5" are incomplete.**
   Text: Appendix "Target references without source text, excluded from the count: Heracleous et al. 2010 [[13]] ..."; "Same-group 2009-2010 papers in Signal Processing Letters, VECIMS and ICPR are not counted"; body "all 5 earlier recognisers", "0 of 5 used connected sentences".
   Evidence: the rules require the authors' own earlier papers to be counted as same-group priors, and known studies without source text to be counted as such rather than dropped. Heracleous 2010 Speech Communication (doi 10.1016/j.specom.2010.03.001, verified) is a cued speech recogniser, and it is the target's own comparator (74.0%). Heracleous, Aboutabit, Beautemps, "Lip Shape and Hand Position Fusion for Automatic Vowel Recognition in Cued Speech for French", IEEE Signal Processing Letters 16:339-342, 2009 (doi 10.1109/LSP.2009.2016011, verified) is a recogniser with marks. The VECIMS and ICPR papers the Appendix names are recognisers by its own description. The direction of both `ahead` verdicts does not change: on the target's description and the visible titles, all of them use marks and isolated tokens or words. The denominators are wrong, though, and the "first demonstration" and "by design" claims cite them.
   Fix: include these studies. Report, for example, "0 of 9 (4 without source text, classified from the target's Sec. 1 and their abstracts)" for M01 and the matching count for M06, in the body, the slots.json `n`/`matched` and the audits. Or justify the narrower boundary explicitly in the Appendix. Keep the denominator consistent with the Wang 2021 CMKD review, which counts 6 earlier systems.

5. **Minor. The capability behind M06 "first demonstration" is not named, and hand-only classifiers are not addressed.**
   Text: slots M06 note "First decoder on unmarked video"; body "Verdict: ahead by first demonstration; the closest priors [[8]], [[2]] need marks."
   Evidence: the target's own refs [8] and [9] (Burger 2005, Caplier 2004) are earlier cued speech hand-gesture classifiers. The target says only [8] used a colour glove, so [9] may have worked without marks. They are excluded from the population as static classifiers, but the bare phrase "first decoder on unmarked video" invites that counterexample.
   Fix: name the capability as "joint lip-and-hand phoneme decoding from unmarked video". Add to the Appendix that static hand-shape or hand-position classifiers (Caplier 2004, Burger 2005) are outside the decoder population.

6. **Minor. The fusion finding cites only the accuracy gap.**
   Text: "rests on a 3.1-point accuracy gap inside the paper's own interval of about 4% (Table 2)".
   Evidence: the correctness gap is 5.0 points (68.3 to 73.3), which exceeds the stated ~4% per-estimate interval. The conclusion still holds, because the difference of two estimates each at about ±4% has an interval of about ±5.7<!--calc-->. As written, though, the review looks selective.
   Fix: "3.1 accuracy and 5.0 correctness points, both within the about ±5.7-point interval for the difference of two estimates at about ±4% each<!--calc-->".

7. **Minor. Standing basis wording.**
   Text: verdict.json standing.basis "later systems on the released corpus report lower error, EcoCued on a single sentence-disjoint split rather than the ten partitions used here."
   Evidence: see Finding 1. The basis names only the split and omits the 35-phoneme relabelling, the CER metric and the 30 fps resampling.
   Fix: "EcoCued on one 4:1 split with 35-phoneme labels and CER rather than ten partitions and 34 classes; no later system was rerun under the target's protocol".

8. **Minor. JSON vocabulary.**
   Text: `"fulltext_only_folders": 103` in the main JSON (lines 56, 89) and extra.json (lines 24, 57).
   Evidence: "folders" is on the banned list for published JSON values and keys.
   Fix: rename the key in the review's copy of the tally (e.g. `further_entries_naming_cued_speech`), or drop it.

Count: 8 findings (4 major, 4 minor).
