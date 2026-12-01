# Evaluator: a language model separate from the writer

Date: 2026-12-01. Target: Wand, M., Schultz, T. "Session-Independent EMG-Based Speech Recognition", BIOSIGNALS 2011, pp. 295-300, doi:10.5220/0003169702950300.
Inputs checked: `session-independent-emg-based-speech-recognition.md`, `slots.json`, `verdict.json`, `notes.json`, the three `*.audit/` files; the target PDF (wiki `papers/doi-10.5220-0003169702950300/source/paper.pdf`, sha256 8e95f682..., which is the published BIOSIGNALS 2011 version: version check passes); `sc_text.txt`; Wand and Schultz 2014 text (Secs. 3, 6); the published Maier-Hein 2005 review. Figures 2-6 were rendered at 600 dpi with pdftoppm and read by pixel position against the gridlines.

## Figure readings (600 dpi, pixel positions against gridlines)

| Figure | Element | Read value | Text value | Result |
|---|---|---|---|---|
| Fig. 4 | SI system bar / SI+MLLR-40 bar | 21.8% / 15.6% | 21.93% / 15.66% | match |
| Fig. 4 | red baseline line | ~19.3% | 19.96% | close (line width) |
| Fig. 5 | red "Session-dependent System (Baseline)" line | 31.1% | 36.21% (Sec. 5.3) | **mismatch confirmed** |
| Fig. 5 | SI-40 / SI-120 / SI-280 bars | 78.0% / 46.3% / 28.6% | – / – / 28.45% | SI-280 matches |
| Fig. 5 | MS-120 / MS-280 bars | 23.7% / 19.0% | – / 19.04% | MS-280 matches |
| Fig. 6 | SI, 108-word bar | 21.7-21.9% | 21.93% | match |
| Fig. 6 | SI, 2102-word bar | 54.6-54.8% | 50.48% (Sec. 5.4) | **mismatch confirmed** |
| Fig. 6 | SD, 108-word bar | **14.3-14.5%** | (11.28% is Fig. 2's SD-280) | **SD baseline in Fig. 6 is not 11.28%** |
| Fig. 6 | SD, 2102-word bar | 32.7-33% | 33% | match |

The two mismatches the review lists (Fig. 5 baseline ~31% vs 36.21%; Fig. 6 SI bar ~55% vs 50.48%) are correct and stay. 21.94% (Sec. 5.1, Fig. 2 paragraph) vs 21.93% (Abstract, Sec. 5.1 Fig. 3 paragraph) is also correct as a reading, but see finding 7.

## Findings

### 1. must-fix: the "SD rises 21.72 points" inference is wrong and the position built on it does not hold
- Location: M07 section, last paragraph ("From 21.93% and 11.28%, SI rises 28.55 points and SD 21.72 (inference), not the similar decay of Sec. 5.4.").
- Evidence: Sec. 5.4 uses "the best speaker-dependent and speaker-independent systems with 280 training sentences" and Fig. 6 plots its own 108-word SD bar at about 14.4% (pixel reading above; notes.json entry t20 already records "SD system on 108 words near 14.5% WER"). The 11.28% comes from Fig. 2 (Sec. 5.1), which Sec. 5.4 does not say it reuses. With the Fig. 6 baseline the SD rise is about 18.6 points, not 21.72. More important, the skill requires relative as well as absolute change: SD 33/14.4 = 2.29x; SI 50.48/21.93 = 2.30x (text) or about 54.7/21.9 = 2.50x (figure). Even with the review's own 11.28%, SD rises 2.93x against SI 2.30x, so the relative decay is not larger for SI. The authors' "This decay appears to be similar for both the SD and the SI systems" (Sec. 5.4) is defensible in relative terms on the text values.
- Suggested fix: delete the sentence. If a point is kept, write: "The 108-word SD bar of Fig. 6 sits near 14.4%, not the 11.28% of Fig. 2, so Sec. 5.4 uses a different SD system or plots other values; relative decay is similar on the text values (2.29x vs 2.30x, inference) and larger for SI on the figure values (2.5x)." Add "Which SD system does Fig. 6 use?" to the existing Figs. 5/6 question.

### 2. must-fix: M04 Verdict sentence "The silent-speech gain (M04) tracks training size (Fig. 5)" picks one side of a collinear pair
- Location: Verdict, sentence 5; M04 section ("so training size explains the gain as well as session diversity (inference)"); "Where the claims outrun" bullet 3.
- Evidence: In the SI arm, training size and session count are collinear by design: 40/120/280 sentences = 1/3/7 sessions (Sec. 5.1). Fig. 5 therefore cannot separate them, in either direction. The M04 section's reading is correct (baseline SD-40 vs SI-280 and MS-280, 40 vs 280 sentences; MS includes the test session, Sec. 5.1; SI-40 at 78%, Fig. 5 read value confirmed), but the Verdict states a stronger, one-sided conclusion than the section. Also missing: the 36.21% baseline line is drawn at about 31% in Fig. 5 (confirmed), which would shrink the SI-280 margin from 7.8 to about 2.6 points (inference); this belongs in the M04 paragraph, not only in the inconsistencies list.
- Suggested fix: Verdict: "The silent-speech claim (M04) compares 280 out-of-session sentences with a 40-sentence in-session baseline; size and session count are collinear (Sec. 5.1, Fig. 5), so session diversity is not isolated." Keep "(inference)" in the M04 section and add the 31% figure line there.

### 3. should-fix: M04 omits the measure that actually tests the authors' claim (audible-to-silent gap)
- Location: M04 section, evidence paragraph.
- Evidence: The claim is robustness to speaking mode (Sec. 1, "We additionally prove ..."). The direct measure is the audible-to-silent gap per system: SD-40 19.96% (Sec. 5.2) to 36.21% (+16.3 points, 1.81x); SI-280 21.93% to 28.45% (+6.5, 1.30x); MS-280 10.45% to 19.04% (+8.6, 1.82x) (inference). The MS ratio equals the SD ratio, so the larger multi-session training does not shrink the relative mode gap; only SI does, and the audible averages cover 32 sessions while silent averages cover 13 sessions, 11 of speaker 1 (Table 1), so the pair is not like-for-like.
- Suggested fix: add one sentence with these ratios marked (inference) and the 32-vs-13-session caveat; it sharpens the position instead of resting only on training size.

### 4. should-fix: M03 verdict reason uses a process reference and does not state the rule
- Location: M03 section, last sentence ("Verdict: standard; the design matches the one held-out-session prior (Appendix), the 2005 review's yardstick.").
- Evidence: The yardstick is consistent with the Maier-Hein 2005 review: same boundary (held-out session of the same speaker after electrode re-attachment), same setting (any sEMG decoder), and the 2005 review's five priors (Chan 2001, Jorgensen 2003, Manabe 2003, Manabe and Zhang 2004, Jorgensen and Binsted 2005) are all inside the 18 here with the same classifications; that review is `ahead` because none of its priors had the design, and here Maier-Hein 2005 is that prior, so `ahead` fails and `behind` fails (1 < 3). The verdict is right. But "the 2005 review's yardstick" refers to our own review series (process wording), and the departure from the usual approach (10 of 18 within one recording) is real, so readers need the reason stated as the rule.
- Suggested fix: "Verdict: standard: the target departs from the usual within-recording design (10 of 18), but its held-out-session design was already in [2] (1 of 18, Appendix), so it is not ahead, and fewer than three priors exceed it."

### 5. should-fix: Table column "Usual approach (count)" for M04 shows a minority design as the usual one
- Location: 13-components table, M04 row ("Audible-trained on silent (confirmed 3)"); slots.json M04 `field`, `n` 18, `matched` 3.
- Evidence: 3 of 18 prior sEMG decoders tested audible-trained models on silent EMG (audit, M04 section); the other 15 used one mode. The usual approach at the target's time is single-mode testing; the row reads as if cross-modal testing were the default. `matched` must be a count of studies using the named usual design.
- Suggested fix: field "One speaking mode, no cross-modal test", matched 15 of 18 (check the 15 in the audit), or keep the field as is and relabel the column text "Cross-modal precedent: 3 of 18". Same check for the M04 "Usual approach" line, which states only the 3.

### 6. should-fix: state-of-the-art lines need the like-for-like numbers and the gap direction
- Location: M03 "State of the art" line; M07 "State of the art" line; Verdict sentence 4.
- Evidence (Wand and Schultz 2014, Secs. 3 and 6; Wand et al. 2018, Sec. 3, Table 2): the later corpora are an enlarged EMG-UKA subset ("substantially enlarged", 32 + 16 sessions, Wand 2014 Sec. 3), not the target's 32 sessions, so "Under the same protocol" overstates; the design (blocks of eight, 280 utterances of 7 sessions, 108 words) is the same, the session set is not. (a) M03: the 2014 like-for-like supervised MLLR number is 21.3% with the 7-session background system (40 sentences), against the target's 15.66%; the review cites only the 15-session 17.5% vs 20.5% SD. (b) M03: 2018 DNN + adversarial 28.5% (evaluation) / 15.6% (development) is higher than the target's 21.93% on the evaluation split; the line must say in which direction the gap runs and why (different sessions; development/evaluation split). (c) M07: like-for-like is the 7-session SI on the 2102-word list, 67.1% (61.1% with unsupervised MLLR), against the target's 50.48%; the review cites only the 15-session 62.3/56.3%. (d) Verdict: "the group's later 7-session GMM systems give 34.9% [4] and 41.4% [5]": "GMM" is the 2018 label (Table 2 "GMM frontend"); 2014 does not use it; 41.4% is the evaluation value (development 30.6%). The position that 21.93% is not reproduced at equal size is supported, but it should say "on an enlarged EMG-UKA session set" and be marked (inference).
- Suggested fix: M03 SOTA: "On an enlarged EMG-UKA set with the same block design (7 of 8 sessions, 108 words), DNN plus domain-adversarial training reaches 28.5% WER on held-out evaluation sessions (15.6% development) without transcribed target data [5] [later] (2018); with 40 transcribed sentences, MLLR gives 21.3% from 7 sessions and 17.5% from 15 against 20.5% session-dependent [4] [later] (2014). The target's 21.93% and 15.66% are lower than these same-size values." M07 SOTA: add "7-session SI 67.1% (61.1% after unsupervised MLLR) against the target's 50.48%".

### 7. minor: 21.94 vs 21.93 is a rounding difference, not an overreach
- Location: "Where the claims outrun the evidence", bullet 4 ("SI-280 is 21.94% and 21.93% (Sec. 5.1)").
- Evidence: Both values are in Sec. 5.1 (Fig. 2 paragraph: "21.94%"; Fig. 3 paragraph: "21.93%") and refer to the same SI-280 systems; a 0.01-point difference does not change any claim.
- Suggested fix: drop this clause; keep the Fig. 5 and Fig. 6 mismatches and add the Fig. 6 SD bar (finding 1).

### 8. should-fix: "hides" overstates the citation issue
- Location: "Where the claims outrun the evidence", bullet 1 ("... hides the group's precedent credited in [3]").
- Evidence: The target cites Maier-Hein et al. 2005 twice (Sec. 2 as speaker adaptation; Sec. 3 for electrode positions), and that paper's title is "Session Independent Non-Audible Speech Recognition ...". The precedent is mislabelled, not hidden. The Verdict's wording ("yet cites it as speaker adaptation (Sec. 2)") is accurate.
- Suggested fix: "mislabels as speaker adaptation the group's precedent that [3] credits with the first across-session results."

### 9. should-fix: M07 verdict has no stated reason
- Location: M07 section, last sentence ("Verdict: standard.").
- Evidence: The section establishes a real size precedent (none of the 18 prior decoders exceeds 108 words, Appendix; consistent with the authors' Sec. 1 claim). Readers need to know why that is not `ahead`: the decoding design (test-word list plus n-gram LM) is the usual one (6 of 6 WER-scored priors), the larger list is closed (all test words included, Sec. 4), and the result is one run on two speakers whose text and figure disagree (Fig. 6).
- Suggested fix: "Verdict: standard: the decoding design is the usual one (6 of 6, Appendix); the size step is a closed-list test with no repetition beyond two speakers."

### 10. minor: "the same LM" is not stated by the paper
- Location: M07 section ("The larger list keeps every test word and the same LM (Sec. 4)").
- Evidence: Sec. 4 names one trigram Broadcast News LM (perplexity 24.24 on the test set) and says the vocabulary was extended in the final experiment; it does not say the LM was kept or re-restricted. The closed-list reading is correct (2102 words = "the entire vocabulary of the full EMG-UKA corpus", which contains the BASE test words).
- Suggested fix: "keeps every test word (Sec. 4), and no change of LM is stated."

### 11. should-fix: missing question on LM-weight tuning data
- Location: Questions for the authors; Verdict sentence 4.
- Evidence: Sec. 4: "We applied lattice rescoring to obtain the best weighting of language model and acoustic model parameters." The data used for this tuning is not stated; with only the 10 BASE sentences as test data, tuning on them would make every reported WER optimistic. The 2018 development/evaluation gap for the same design (GMM 30.6% vs 41.4%, Table 2) shows how much tuning on test-like data can move WER. This is the most direct explanation for the gap the Verdict points to (21.93% vs later 34.9%/41.4%).
- Suggested fix: add "On which data were the language-model weights tuned by lattice rescoring (Sec. 4)?" and, in "Where the claims outrun the evidence", one line that LM-weight tuning data is not stated.

### 12. minor: Raugas et al. 2010 numbers need metric and split
- Location: M03 section ("In [concurrent] work on 65 words, speaker 1 fell from 87.69% (session-dependent) to 43.85% (session-independent) [9]").
- Evidence: notes r3/r4: these are accuracies on 65 isolated words; r2: the "session-independent" training set includes instances 1 and 3 of the second session, so it is not a fully held-out session.
- Suggested fix: "... fell from 87.69% to 43.85% word accuracy on 65 isolated words, with part of the test session in training [9]".

### 13. minor: "without the 2005 gypsum mask" asserts an absence the paper only leaves unstated
- Location: M03 section ("Against 2005: five channels ... without the 2005 gypsum mask").
- Evidence: Sec. 3 names no placement aid (notes t50); it does not say none was used.
- Suggested fix: "with no placement aid stated (Sec. 3), where 2005 used a gypsum mask [2]".

### 14. minor: prior population may miss known pre-2010 sEMG decoders outside the ledger
- Location: Appendix, M03 (18 decoders) and M07 ("none exceeds 108 words").
- Evidence: The 18 cover every prior on the target's reference list and the five priors of the 2005 review with identical classifications; denominators sum correctly (10 + 2 + 3 + 1 + 2 = 18); the ±6-month window (prior before 2010-07, target 2011-01) is applied correctly (Janke 2010a, 2010-01, prior; Raugas, Sridhar, Janke 2010b, 2010-09, [concurrent]). Outside the ledger, earlier sEMG word recognizers exist that are not in the 18, for example Betts and Jorgensen 2006 (NASA, small vocabulary) and Lee 2008 (IEEE TBME, Korean words) (unverified here, from outside knowledge). None is known to hold out a re-attached session or exceed 108 words, so the verdicts do not change.
- Suggested fix: none required for the verdicts; if the population is extended, add them as within-recording or unresolved.

## Items checked and correct
- Version: wiki PDF is the published BIOSIGNALS 2011 paper (title page, DOI, pp. 295-300).
- DOIs (checked on ISCA archive / SCITEPRESS / ACL Anthology): Raugas 2010 = 10.21437/Interspeech.2010-382 (the wiki manifest's 2010-101 is wrong; the review is right); Wand 2014 = Interspeech.2014-301; Wand 2018 = Interspeech.2018-2318; Toth 2009 = Interspeech.2009-229; Jou 2006 = Interspeech.2006-212; Janke 2010a = 10.5220/0002814100220031; Gaddy and Klein 2020 = 2020.emnlp-main.445.
- Target numbers: 21.93, 15.66 vs 19.96 (21% relative), 51.04, 66.93/72.91, 28.43, 11.28, 10.45, 36.21, 28.45, 19.04, 33, 50.48, 24.24, 108, 2102, 24 of 32 sessions, 11 of 13 silent sessions: all match the text and Table 1.
- M03 population (18; 10/2/3/1/2), same-group priors, concurrent labels, and consistency with the Maier-Hein 2005 review's boundary and priors.
- M04 confound reading (40 vs 280 sentences; MS includes the test session's audible training data, Sec. 5.1) and M07 closed-vocabulary reading (2102 = entire EMG-UKA vocabulary, contains every test word, Sec. 4): both correct readings of the paper.
- Gaddy and Klein 2020 (88.8% vs 3.6%, one speaker, closed set, human transcription of synthesized audio) and Benster et al. 2024 (12.2% open vocabulary, one speaker) state their conditions; neither is presented as like-for-like with the target's recognition WER.
- Tone: no model names, no Japanese. Process-flavoured wording only in finding 4 ("the 2005 review's yardstick").

## Required fixes, ordered by impact
1. Finding 1: remove or correct the 21.72-point SD inference and the "not the similar decay" position.
2. Finding 2: rewrite the Verdict's M04 sentence (size and session count are collinear); move the Fig. 5 31% line into M04.
3. Finding 6: like-for-like SOTA numbers (7-session 21.3%, 67.1%) and gap direction; "enlarged session set", not "same protocol".
4. Finding 11: LM-weight tuning data question and caveat.
5. Findings 4, 5, 9: verdict reasons stated as rules; M04 table usual-approach row.
6. Findings 3, 8, 7, 10, 12, 13, 14.

Scores: procedure 7/10; final text 6/10.
