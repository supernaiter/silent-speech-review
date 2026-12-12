Evaluator: a language model separate from the writer

# Evaluation: Non-Audible Murmur (NAM) Speech Recognition Using a Stethoscopic NAM Microphone (isca-heracleous04_interspeech)

Version check: the wiki source (papers/isca-heracleous04_interspeech/source/paper.pdf, sc_text.txt) is the Interspeech 2004 - ICSLP paper itself. Its footer prints DOI 10.21437/Interspeech.2004-559. The wiki manifest's DOI (10.21437/Interspeech.2004-427) is wrong: Crossref resolves that DOI to Zhang et al., "Audio-visual speaker localization for car navigation systems". The review correctly uses -559.

Gates: check_review.py gives 0 FAIL, 0 WARN, body 6,982 characters (cap 7,000).

## Findings

1. **major. The standing comparison is not on the same test set. The review's arithmetic suggests otherwise.**
   Text: "the 0.17-point lead is under one word if the target's 24 utterances are of similar length<!--calc-->" (M03 section). Also verdict.json basis: "Same task, toolkit and test size on the prior side".
   Evidence: the 2003 quiet row (ICASSP 2003 Table 1; the same table appears again in IEICE 2006, doi-10.1093-ietisy-e89-d.1.1, Table 1) has Ins 0.28% = 1 word, so its test held 360 words. With 360 words, accuracy can only move in steps of 1/360 (0.278 points). So 93.5% cannot come from that test set: 336/360 = 93.33% and 337/360 = 93.61%. Neither can 92.7, 83.2 or 65.7 (Figs. 9-12). My own check: no test size below 800 words fits all 35 values printed in Figs. 7-12, whether rounded or truncated to one decimal. The target's 24 test utterances therefore hold about twice as many words, or more. They are not the 2003 quiet sentences, or they were scored with different word units.
   "Level" still holds. With 800 or more words, 0.17 points is about 1.4 words, so it is still within noise. But the comparison crosses test sets, and the review must not imply that the tests match.
   Fix:
   - Replace "if the target's 24 utterances are of similar length" with a sentence saying the figure values need a test of at least about 800 words<!--calc-->. That rules out the 360-word 2003 quiet set, so the standing compares different 24-sentence tests, and 0.17 points is one to two words.
   - Change the verdict.json basis to "same task, toolkit, speaker sex and sentence count; different test sentences".
   - Drop "and are they the quiet test sentences of the 2003 study?" from the questions, or reword it, because the arithmetic answers it.

2. **major. The "Initial models" overreach bullet stretches the authors' scoped statement, and it presents their own caveat as the review's finding.**
   Text: "Initial models (Sec. 2.2): "do not have a serious effect" holds for MLLR at six passes (90.3% against 89.7%), but for MAP the same choice is worth 10.3 points".
   Evidence: the paper limits the sentence to the MLLR experiment: "As results show, in this experiment the different initial models do not have a serious effect in the word accuracy" (Sec. 2.2). In Sec. 2.3 the authors themselves report that MAP from normal-speech priors gives results that "are not high", and they attribute this to "the large distance in the acoustic space between the priors and adaptation data".
   Fix: delete the bullet. Alternatively, credit the 10.3-point MAP gap to the authors (Sec. 2.3) inside the M03 section.

3. **minor. The review misses an overreach in Sec. 2.4.**
   Paper: "When the initial models of MAP adaptation were NAM-speech HMMs, combined adaptation and MAP adaptation achieved equal performance."
   Evidence: Fig. 12 peaks at 93.0% and ends at 92.4% after six passes. Fig. 10 shows 93.5% at five and six passes, so the gap is 1.1 points at six passes, about 17% more word errors<!--calc-->.
   Fix: add this bullet in place of finding 2.

4. **minor. The 2,510 versus 2,100 data argument leaves out a decisive later description of the corpus.**
   Text: "it retrains on 1,800 murmur utterances and adapts with 710 more (Sec. 2.1), 2,510 against 2,100<!--calc-->". Also "labels models retrained on 1,800 murmur utterances of unstated speakers" and Question 1.
   Evidence: IEICE 2006 (same group; doi-10.1093-ietisy-e89-d.1.1, Sec. 3.5) describes the corpus of the male NAM speaker as the ATR 525 sentences read four times (2,100) plus 1,255 Mainichi newspaper sentences read twice (2,510). The test was "24 article sentences from Mainichi Newspaper", recorded separately. The target's 1,800 + 710 = 2,510 matches the newspaper set exactly. This strongly suggests (inference) that the 1,800 retraining utterances and the 710 adaptation utterances are disjoint parts of the same speaker's recordings. In that case "speaker-independent" refers only to the JNAS starting models. The figures themselves are correct: ICASSP and Eurospeech 2003 state 2,100 training files.
   Fix: in the M03 data paragraph and the "Speaker-independent" bullet, add that the group's 2006 description makes 2,510 the same male speaker's newspaper-sentence recordings, so the 1,800 retraining utterances are very likely his (inference). Narrow Question 1 accordingly.

5. **minor. The "today" result is cited from its later report.**
   Text: "93.9% with a silicone NAM microphone (48 clean test utterances, 2005) [3]" (sOc-EUSAI, October 2005, doi 10.1145/1107548.1107577).
   Evidence: the same experiment and value (350 adaptation and 48 test utterances, one male speaker, 93.9% silicone and 88.9% stethoscopic) first appeared in Heracleous, Kaino, Saruwatari, Shikano, "Applications of NAM microphones in speech recognition for privacy in human-machine communication", Interspeech 2005, pp. 3041-3044, doi 10.21437/Interspeech.2005-149 (Crossref date 2005-09-04; wiki isca-heracleous05_interspeech). It is still [later].
   Fix: cite the Interspeech 2005 paper as the first report, or name it next to [3].
   The claim itself survives a search for later work. I checked every wiki source that mentions NAM for word accuracy of 94% or more and found no higher NAM dictation result. Covered: EURASIP 2007 (repeats 93.9%), IEICE 2006 (93.3%), Interspeech 2010 audio-visual NAM (quotes 93.9%), the Babani 2011 ICASSP paper and thesis (multi-speaker, lower), and later deep-learning NAM work (conversion, not recognition). The other values of 94% or more are lip-reading, EMG or conversion intelligibility results.

6. **minor. The "level with retraining on about a third of the murmur data" claim rests on a test-selected peak and a test-set crossing.**
   Text: "MLLR then MAP reaches 93.5% at four passes and 92.7% at six (Fig. 11), level with retraining on about a third of the murmur data<!--calc-->".
   Evidence: at the fixed six passes, 92.7% is 0.63 points below 93.33%. Finding 1 shows the two tests differ.
   Fix: say "at six passes 0.6 points below retraining on a different test, with about a third of the data<!--calc-->".

7. **minor. The State of the art cell crosses a condition.**
   Table M03 cell: "93.9%, silicone microphone, 48 clean test utterances, 2005".
   Evidence: the sensor (M05) and the test set differ. On the target's own sensor, the same 2005 study gives 88.9%, below the target. The prose states this, but the cell reads like a same-condition result.
   Fix: write "93.9% with a silicone microphone (stethoscopic 88.9%), other test, 2005", or put "–" in the cell.

8. **minor. Wording.**
   Text: "The headline path is not label-matched with retraining". "Label-matched" is wrong here, because the point is the amount of data.
   Fix: write "data-matched".
   Also, `short` uses "MAP" and "MLLR", which a reader who does not know the field will not recognize. Fix: write "a second adaptation step (MAP) adds a real gain at equal data".

9. **minor. Bibliography detail.**
   The ICASSP 2003 reference gives pages 708-711. Crossref lists volume V, pp. V-708-711.
   Fix: add "vol. 5" to the reference and the BibTeX.
   Checked and correct:
   - target doi 10.21437/Interspeech.2004-559, pp. 1469-1472, 2004
   - ASRU 2003 doi 10.1109/ASRU.2003.1318406, pp. 73-76 (the target's own reference list wrongly gives 1269-1272)
   - 10.1145/1107548.1107577 (93-97)
   - 10.21437/ICSLP.2002-215
   - 10.1109/ASRU.2001.1034676
   - 10.21437/ICSLP.1996-252
   - 10.21437/Interspeech.2004-565
   Labels are correct: Jou 2004 is [concurrent], 2004-10 against a window of 2004-04 to 2005-04, and the sOc-EUSAI paper is [later].

Checked without finding:
- Figure values: Fig. 7 at 6 passes 90.3; Fig. 8 89.7; Fig. 9 83.2; Fig. 10 93.5 at passes 5-6; Fig. 11 93.5 at pass 4 and 92.7 at 6.
- Error reductions: a quarter (24.7%) and 37% (36.9%).
- 93.33 → 90.00 means "half as many errors again" (6.67 → 10.00).
- 88.62% with 350 utterances on 72 pooled test utterances (ASRU 2003).
- Tatara: 4,000 sentences from 80 speakers.
- Quote of the authors' plan for several speakers (Sec. 3).
- No banned vocabulary before the Appendix or in the JSON values.
- The `standard` verdict for M03 is defensible: MAP and MLLR are the generic adaptation methods the paper cites (its refs 3-5), the population has only 4 earlier studies, and the gain over retraining is within noise.

Count: 9 findings, 2 major, 7 minor.
