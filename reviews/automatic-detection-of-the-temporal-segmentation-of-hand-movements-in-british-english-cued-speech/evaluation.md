Evaluator: a language model separate from the writer

# Evaluation: Automatic Detection of the Temporal Segmentation of Hand Movements in British English Cued Speech (isca-liu19e_cshandseg)

Version check: the wiki source text (source/sc_text.txt, ISCA PDF, pp. 2285-2289, DOI 10.21437/Interspeech.2019-2353) is the target article itself. All numbers below were checked against it.

Checked and correct (no finding):
- 60.68% / 65.38% headline, 47.98% / 50.77% audio, 58.74% / 63.14% M-HPM, 77.49% ground truth, "std is about 0.2%", 0.172 s, a = -0.494, ΔΔ about 0.1 s with std 0.077 s over 138 diphthongs, c = 0.225, d = 0.28, 0.150 s vs 0.077 s, 77.49% vs 62.26% "probably" (all Sec. 3-4). The roughly 2-point gain is stated by the authors ("increases about 2%", "outperforming the M-HPM by 2.24%", Sec. 4). The calc lines 1.94, 2.24, 10.76/12.70 and 12.37/14.61 are right.
- "First of its kind" holds. The authors claim "the first work to study the temporal organization of hand movements in British English CS" (Abstract) and "The first British English CS dataset" (Sec. 2.1). No earlier English hand-position recognition result was found. Earlier American English work (Duchnowski et al., AVSP 1998, automatic cue generation) is cue synthesis and correctly falls outside the inclusion rule. The French 61.91% (thesis, LSTM, five positions) is correctly labelled as the closest reference rather than a matched prior.
- Liu 2018 thesis: the title, Université Grenoble Alpes, 2018 and HAL tel-01960233 are right (HAL: defended 2018-09-11). Aboutabit et al. ICASSP 2006: the title, pages I-633-I-636 and DOI are right (checked against the DOI record). "Hand kinematics" matches its abstract ("Gaussian modeling of the hand position and minimum of velocity"). AVSP 2007 is listed on HAL as the "6th" conference, as cited.
- All 11 DOIs resolve to the stated titles and venues. The Gao 2023 figures (96.06 / 95.76 / 90.01, five Mandarin cuers, "cuer-dependent piecewise linear") and the Liu 2018 Interspeech "did not bring significant improvements" passage both check out.

## Findings

1. **Major: standing "today" and the M06 state-of-the-art line miss a hand-position result on the same corpus.**
   Text at fault: "no later hand-position result exists on this corpus" (M06 State of the art); "no later hand-position result on this corpus" (verdict.json standing.today).
   Evidence: the [concurrent] re-synchronization paper [10] (arXiv 2001.00854, Table II) reports multi-Gaussian hand-position accuracy on the same CA corpus of 97 British English sentences: 54.61% with audio segmentation, 65.03% with HPM segmentation and 92.02% with ground truth. It uses ground-truth target-finger positions, not the ABMM centroid, so it is not matched. It is still a hand-position result on this corpus.
   Fix: "the only other hand-position figures on this corpus, in the group's [concurrent] paper, use annotated finger positions rather than automatic tracking (65.03% with the monophthong model, 92.02% with true segments) [10]". Mirror this in standing.today.

2. **Major: the later PER figure has the wrong metric name and is not the best later result on the 97 sentences.**
   Text at fault: "later work on this corpus reports 33.0% phoneme error rate" (Verdict, standing.today); "33.0% phoneme error rate, 2024" (M06 SOTA).
   Evidence:
   - The 2024 TASLP paper's Table IV is titled "PERFORMANCE COMPARISONS (CER)". Its British column is the 97-sentence single-cuer set with 19 test sentences and a 4:1 split, and it cites the target for the dataset. Its dataset table, however, lists that cuer as "1-HI" at 30 fps, whereas the target has a hearing interpreter at 25 fps. Identity is likely, but the source does not settle it.
   - Wang et al., Interspeech 2021 (arXiv 2106.13686; wiki arxiv-2106.13686-cmkdcs) already reports 71.4% accuracy = 28.6% PER (cos+CTC, Table 2) on the same "97 British English sentences" with an 80/10/10 split. This is earlier than and better than 33.0%.
   - Papadimitriou & Potamianos, Interspeech 2025 (wiki isca-papadimitriou25_interspeech, Table 2) report 16.23% PER on the British English set ("98 sentences", 5-fold 60/20/20, 25 fps).
   Fix: say "character error rate" for [3], or drop it. Cite the best later figure with its protocol, e.g. "later recognisers on this corpus reach 16.23% phoneme error rate (5-fold, 2025) [new ref]". Note that all of these use a different task and metric, so no state-of-the-art cell changes.

3. **Major: the M12 cell states the opposite of what is meant and conflicts with its own note.**
   Text at fault: "Not reported: lag constants fitted on held-out sentences only" (table and slots.json M12.choice). The note says "Lag constants fitted on all sentences".
   Evidence: the paper reports its evaluation (100 random 80/20 sentence splits, mean accuracy, "std is about 0.2%", Sec. 4). What it does not report is whether the constants of Eq. 2 and Eq. 4 are refitted on each training split. Under SKILL.md, `not_reported` means "the paper needed to state it and does not". That verdict is defensible only for that missing statement, and the current cell wording inverts it.
   Fix: "100 random 80/20 sentence splits; not stated whether lag constants are refitted per split" with verdict `not_reported`. Alternatively, describe the protocol and keep the selection issue in "claims outrun". M12 correctly has no section of its own.

4. **Major: test-set inclusion is an inference but is stated as a fact in the Verdict and in `short`.**
   Text at fault: "every lag constant is fitted on all 97 sentences, test sentences included (Sec. 3)" (Verdict, position); "with timing constants fitted on test sentences too" (short).
   Evidence: Sec. 3 says the mean is that "of all the ∆t", the slope "is built from the dataset", and ΔΔ is computed "for all 138 diphthongs in the dataset". Sec. 4 then draws random 80/20 splits "of the dataset". The paper never says the constants are refitted per split, and never says outright that test sentences were used. The overlap is the natural reading, but it is still an inference. Two further constants were also set by inspection: the turning point "experimentally set" at L-1 s, and t2_0 "about L-0.8s" read from Fig. 4.
   Fix: "the lag constants are reported as fitted on the whole dataset (Sec. 3), and nothing says they are refitted on each training split, so test sentences most likely shaped them". Shorten `short` to the same effect ("timing constants apparently fitted on the full dataset").

5. **Minor: the binomial spread calculation rests on an unstated scoring unit.**
   Text at fault: "with about 20 test sentences (about 210 vowels) per split, binomial sampling alone moves accuracy by about 3 points".
   Evidence: for the LSTM, the paper scores one max-voted label per segment. For the multi-Gaussian it does not state whether scoring is per frame or per segment ("Given any test data...", Sec. 4). 1045 × 0.2 ≈ 209 vowels is right, and sqrt(0.6·0.4/209) ≈ 3.4 points.
   Fix: add "if each vowel segment is scored once", and keep "most likely a standard error" as the inference it is.

6. **Minor: the "Unsupported" sentence leaves out concurrent evidence in the other direction.**
   Text at fault: "the group's continuous recogniser found no significant gain from lag-based segmentation [4]".
   Evidence: [4] does say this ("did not bring significant improvements here"). The [concurrent] paper [10] (abstract; Table III), however, reports that HPM-based re-synchronization raised continuous French CS phoneme correctness by about 4.6 points (72.04% to 76.6%) and vowel correctness from 70.12% to 74.65%. Separately, the forced-alignment input is described in Sec. 2.1; Algorithm 1 only takes "audio based temporal segmentation" as its input.
   Fix: "the group's 2018 recogniser found no significant gain [4], while its [concurrent] French system gained about 4.6 points [10]; neither tests the diphthong term". Cite Sec. 2.1 together with Algorithm 1.

7. **Minor: the `ahead` verdict does not say what form of repetition it rests on, and the design claim needs a tighter boundary.**
   Text at fault: "Verdict: ahead by design, demonstrated on one cuer."
   Evidence:
   - rules.txt asks a single-participant study to state its form of repetition. Here the gain appears for both classifiers and as an average over 100 random splits, on one cuer and one corpus.
   - The counterexample hunt also needs a boundary. The kinematics-based segmentation [6] locates every attained hand target directly from velocity minima, so in principle it times each half of a slide without a model. It was only ever demonstrated on French, which has no slides. The novelty is therefore a diphthong-specific term inside an audio-driven lag model.
   Fix: add "repeated across two classifiers and 100 random splits of one cuer's data". Reword the novelty as "the first audio-driven lag model with a separate term for the second half of a diphthong slide".

8. **Minor: the denominators disagree.**
   Text at fault: table "among 7 classified French priors (3)" against slots.json M06 n = 8, matched = 3; Verdict "none of the eight"; body "a keyword check across 171 cued speech papers" against Appendix "165 candidates".
   Fix: use one denominator for M06, either "3 of 8 (1 unclassified)" or n = 7 throughout, and explain in the Appendix why 171 differs from 165. Also check whether Caplier et al. 2004 (SPECOM, French hand-gesture recognition, cited in [4]) belongs among the priors, and record the decision.

9. **Minor: pipeline vocabulary before the Appendix.**
   Text at fault: "a keyword check across 171 cued speech papers finds hand timing for diphthongs in this paper alone (Appendix)" (M06 section).
   Evidence: rule 8 bans "keyword match" before the Appendix, and this is the same thing under another name.
   Fix: "no other cued speech paper in the collection describes hand timing for diphthongs (Appendix)".

10. **Minor: process notes in the JSON.**
    Text at fault: `<slug>.json` and extra.json verification_status "gates": "check_review, verify_quotes and audit_tally at 0 FAIL" (script names); "added_priors": "... (sha256 ...), design as stated in its abstract".
    Evidence: writer_lessons bans tool and script names, process notes and checksums in JSON values.
    Fix: remove the "gates" entry and the sha256 and process wording from added_priors.

11. **Minor: the standing anchor could quote the classifier-matched French figure.**
    Text at fault: "closest prior 61.91% LSTM hand-position accuracy on five French positions".
    Evidence: the target itself compares with French multi-Gaussian figures (45.41% audio; 62.26% ground truth, Sec. 4). The thesis notes that the French LSTM 61.91% "almost reaches the upper limit 62.26%", whereas the British LSTM is well below its own ground-truth ceiling.
    Fix (optional): add the French multi-Gaussian figure from the same source if it is given, or note in standing.basis that French predicted segmentation nearly reaches its ceiling while British does not.

Count: 11 findings (4 major, 7 minor).
