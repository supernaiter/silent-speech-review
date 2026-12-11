Evaluator: a language model separate from the writer

# Evaluation: Phoneme-to-viseme mappings: the good, the bad, and the ugly (arxiv-1805.02934)

Sources checked: target arXiv v1 text (wiki papers/arxiv-1805.02934, sha256 20b32ad6...); Bear et al. 2014 (arxiv-1710.01093); Bear, Cox, Harvey 2015 (arxiv-1710.01122); Bear, Harvey, Lan 2015 (arxiv-1710.01142); Bear 2016 PhD thesis (arxiv-1710.01288, dated July 2016); Bear and Harvey 2016 ICASSP (arxiv-1710.01169); Bear and Harvey 2018 CSL (arxiv-1805.02948); Bear and Harvey 2019 (arxiv-1909.07147); Cox et al. 2008 (isca-cox08_avsp); Crossref for all DOIs; the work-dir audit (M08-viseme-map-recognition-units.audit.json, slug-suffixed keys).

Checked and correct: first public 2017-07 (Crossref record created 2017-07-29; print 2017-12), prior/concurrent/later windows, [later] label on [5]; all four DOIs match their titles, venues and years; arXiv ids 1710.01093, 1710.01122, 1710.01142, 1909.07147 match; quotes "perform better than previously known units", "Our algorithm is", "exactly right for the individual", "not mixing vowel and consonant phonemes significantly improves", "Speaker-independent visemes are unlikely to perform well" are in the target; 26.67-41.53% and 20.60-36.53% (Sec. 4.3), 3/3/6 RMAV speakers (Sec. 4.3), Woodward 4:24 (Table 5), Lee 31.55% and Hazen 32.33% (2014 Table 3), 2019 values 0.059 and 0.09-0.10 (Sec. 10, Table 9), benchmark mismatch Sec. 4.3 vs Fig. 7 caption, compression-factor wording (Sec. 3.4). No `ahead` verdicts and no `behind` verdicts are given, so the ahead/behind rules are not triggered.

## Findings

1. **Major: standing omits the stronger matched prior on the stated task.**
   Text at fault (Verdict, sentence 1; verdict.json `standing`): "stood level with the best on its headline task, speaker-dependent word classification of the AVLetters2 alphabet".
   Evidence: Cox et al. 2008 (the target's own reference [78], the paper that introduced AVLetters2; wiki isca-cox08_avsp) ran speaker-dependent word classification on the same alphabet data with the same seven-fold leave-one-repetition-out split and mouth AAM features, using whole-word HMMs, and state in the abstract that "it is possible for the performance of visual-only lip-reading to be very close to that of audio-only recognition for the single speaker and multi-speaker configurations". The target's viseme-unit classifiers reach 20.60-36.53% word correctness (Sec. 4.3). On the task as worded, the paper is far behind the best prior result, not level with it. Being level holds only within viseme-unit classifiers measured against the Lee map.
   Fix: either (a) narrow the headline task in the prose and in `standing.task` to "viseme-unit word classification against published maps on AVLetters2", and add one clause saying that whole-word HMMs on the same data and split were already close to audio-only level in 2008 [Cox et al. 2008], or (b) call the standing behind the 2008 word-unit result. Add Cox et al. 2008 to the references.

2. **Major: "no later work reports this task" is false.**
   Text at fault (Verdict sentence 1; verdict.json `standing.today`: "no later result on this task").
   Evidence: Bear and Harvey, "Comparing heterogeneous visual gestures for measuring the diversity of visual speech signals", Computer Speech & Language 52, 165-190, 2018, doi:10.1016/j.csl.2018.05.001, arXiv:1805.02948 (v1 2018-05, [later]), uses "the same speaker-dependent P2V maps as [31]" as its same-speaker-dependent baseline (Sec. 4.1) and reports AVLetters2 word correctness 14.06, 11.87, 42.08 and 32.75% for Speakers 1-4 (Table 12), on the same four talkers and the same maps. The audit itself counts one later speaker-dependent-from-confusions study. (Doklady BGUIR 2026 also reports AVLetters2, but speaker-independent, so it is not matched.)
   Fix: replace "no later work reports this task" with the 2018 figures, labelled [later] and same group, and update `standing.today`; note that the 2018 per-speaker figures differ from the target's 20.60-36.53% range for the same talkers and maps, which adds to the unstated-protocol point.

3. **Major: M03 design count and novelty claim miss the closest RMAV prior.**
   Text at fault (M03 Usual approach): "of 155 prior decoders, 5 name speaker-dependent visemes and 3 derive them from recognizer confusions, all three by the target's authors [2], [4]"; (M03 body) "What it adds is the RMAV run"; (M08 body) "The continuous half is new".
   Evidence: Bear, Harvey and Lan 2015 [3] (arxiv-1710.01142, prior) states in its abstract "we use a structured approach for devising speaker-dependent viseme classes ... Viseme classes are based upon the mapping of articulated phonemes, which have been confused during phoneme recognition, into viseme groups", on the same 12 RMAV (LiLIR) speakers with ten folds and word correctness. The audit's confusion pattern misses it (the 3 are arxiv-1710.01093, 1710.01122 and the 2016 thesis 1710.01288). So per-speaker confusion-derived visemes had already been run on continuous RMAV speech; what is new in 2017 is only the strict/relaxed, mixed/split variant on RMAV. Also, the third counted item, the July 2016 thesis, already contains the target's AVLetters2 half nearly word for word (Ch. 7, Secs. 7.5.2-7.6, incl. "For Speaker 1 and Speaker 3, no new viseme map significantly improves upon Lee's performance"), yet the review cites only [2] and [4] for "all three".
   Fix: count 4 of 155 (add [3]), cite the thesis as a same-group prior (or name all four), and reword: "What it adds is the strict/relaxed variant on RMAV; per-speaker confusion-derived classes on the same 12 RMAV speakers were already in [3] (2015)". Same change in M08 ("The continuous half is new" -> "The continuous 120-map ranking is new"). Verdict `standard` stands.

4. **Minor: "level" overstates independence; prior_best number is not like-for-like.**
   Text at fault (verdict.json `standing.prior_best`): "significant gains over Lee (31.55% mean word correctness, consonants) for Talkers 2 and 4"; Verdict: "as Bear et al. 2014 had already reported".
   Evidence: 31.55% is the Lee consonant map averaged over all vowel pairings (2014 Table 3), i.e. the benchmark, not the 2014 best new-map result, and it is set against the paper's per-speaker range 20.60-36.53%. The AVLetters2 half is the same experiment re-reported (same talkers, maps, folds; text identical to the 2016 thesis), so it is not an independent result that matches the best.
   Fix: say "re-reports the 2014 result (same talkers, maps and folds)" rather than "level with"; give the 2014 new-map result for the talkers it improved (or drop the 31.55% figure and say the benchmark was Lee).

5. **Minor: the RMAV score-level inference rests on a later paper when matched prior and later figures exist.**
   Text at fault (claims list): "while the same authors' later RMAV phoneme HMMs score 0.059 with a word network [5]; we infer the unstated test-time network decides the level of these scores."
   Evidence: [3] (2015, prior) used "a bigram word network to support recognition" on the same 12 speakers and gives phoneme-classifier word correctness 0.045-0.090 (Table 3), with all-speaker mean word correctness under 0.1 for every viseme-set size (Fig. 3); the 2018 CSL paper gives 4.74-8.04% for the same per-speaker maps on RMAV with a "bigram word lattice" (Table 12, Sec. 3). The target reports 26.67-41.53% with a method it calls "identical".
   Fix: anchor the sentence on [3] and the 2018 paper (same speakers, same unit type, stated network) and keep it worded as an inference.

6. **Minor: internal inconsistency missed.**
   Evidence: Sec. 4.3 plots "our best performing speaker-dependent visemes (B1) on continuous speech" (Fig. 8), while Sec. 6 says "The best of Bear visemes is the strict confused phonemes with split vowels and consonants (B2) for both isolated and continuous speech."
   Fix: add one bullet to "Where the claims outrun the evidence" and, optionally, a question for the authors.

7. **Minor: body over the length cap.**
   Evidence: from "## Verdict" to "## Appendix" the body is 7,029 characters (7,302 including title and byline); the cap is 7,000.
   Fix: trim; the fixes above can replace rather than add text (e.g. shorten the M08 isolated-word paragraph, which restates Table 8).

8. **Minor: keyword counts presented as design counts in the body.**
   Text at fault (M08 Usual approach): "of 155 prior lip-reading decoders, 34 name viseme units and 28 phoneme units; 5 compare published viseme sets as recognition units, 3 of them on continuous speech".
   Evidence: the audit marks these as keyword matches with related-work mentions included (upper bounds). The comparison list includes arxiv-1710.01142, which derives its own classes and tests no published map, and the thesis, which is a prior version of the target's AVLetters2 half.
   Fix: say "mention" in the body ("34 mention viseme units") or give checked design counts; drop 1710.01142 from the viseme-set comparison count (5 -> 4 if the thesis stays; state it).

9. **Minor: process notes in JSON.**
   Text at fault (<slug>.json `verification_status.open_items`): "the comparison with the 2019 RMAV figures is marked as inference" and "its source text is held outside the collection".
   Fix: delete both entries or restate them as gaps in the paper (e.g. "the test-time recognition network is unstated").

Count: 9 findings (3 major, 6 minor).
