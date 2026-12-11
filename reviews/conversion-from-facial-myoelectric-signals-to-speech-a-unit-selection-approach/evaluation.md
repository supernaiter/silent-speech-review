Evaluator: a language model separate from the writer

# Evaluation: Conversion from Facial Myoelectric Signals to Speech: A Unit Selection Approach (isca-zahner14_interspeech)

Work dir: /home/user/lw/conversion-from-facial-myoelectric-signals-to-speech-a-unit-selection-approach/ (local fallback). Gate re-run here: check_review.py 0 FAIL, 0 WARN, body 6,908 characters.

Sources checked: target text (ISCA PDF, DOI printed on p. 1184), Diener et al. 2015 text in the collection (Sec. 3.1, 4.1-4.3, 5.3, Table 2), Hueber et al. 2008 and Kaburagi and Honda 1998 texts in the collection, Janke 2016 KIT dissertation (fetched from publikationen.bibliothek.kit.edu/1000054490/3842028, Sec. 4.2.3, 9.1.1), Crossref records for all nine DOIs plus 10.21437/Interspeech.2014-164 and 10.1109/TASLP.2017.2738568.

Points the caller asked about, in brief:
- Standing "level with the best": the label is defensible (0.17 and 0.41 dB leads, no spread, 20 and 13 evaluation utterances, settings chosen on them, comparator values taken from the target only), but the stated basis is wrong (Finding 1).
- Diener 2015 4.71 dB: correct number, same four sessions, DTW-scored, correctly flagged as off-scale. Its "baseline" is not the target's method (Finding 1).
- Janke 2016: numbers correct (5.21 DNN, 5.42 unit selection, 5.46 LSTM, 5.69 Gaussian mapping, Sec. 9.1.1), but "larger corpus" mislabels it (Finding 2).
- M06 Hueber 2008 claim: confirmed. Hueber 2008 Sec. 3.1 has a visual target cost, an MFCC concatenation cost and a Viterbi search over a fully connected network of dictionary units. "5 of 23" is a lookup-or-unit-selection family count; only Hueber 2007/2008 have the full cost-plus-Viterbi structure. The wording is accurate but should not be read as five unit-selection systems (Finding 3).
- DOI: 10.21437/Interspeech.2014-300 is correct. Crossref gives the target's title and pp. 1184-1188, and it matches the DOI printed on the PDF. 10.21437/Interspeech.2014-164 is "Word pair approximation for more efficient decoding with high-order language models", so the collection's manifest is wrong, not the review.

## Findings

1. **Major. The "scoring spread" argument rests on a different method being called a rescoring of this one.**
   Text at fault (M06 section): "when the same group rescored this unit selection on Spk1-Single with time alignment and wider units, the figure moved from 5.75 to 5.38 dB [3], a 0.37 dB shift<!--calc--> larger than the 0.17 dB lead on that session". The same premise appears in verdict.json `standing.basis` ("rescoring the same method on Spk1-Single later moved it by 0.37 dB, more than the lead") and in the Verdict line "the lead does not exceed the spread scoring choices produce". It also sits behind the `short` line ("a lead within scoring spread"), the M13 note "Later timing of the same method: about 47.4 times real time" and "the basic search later ran at about 47.4 times real time".
   Evidence: Diener 2015 Sec. 3.1 describes its baseline as selecting units "according to the minimal mean cosine distance" and says "The process of selecting units is simply an exhaustive search of the codebook". The target instead uses a Euclidean target cost (Eq. 1), a cepstral concatenation cost (Eq. 2) and a Viterbi search limited to 100 paths (Sec. 3). Diener 2015 also changes other settings:
   - audio frames of 32 ms (Sec. 4.1) instead of 27 ms;
   - LDA trained on "phoneme sub-state labels" (Sec. 4.2) instead of 45 phones plus silence;
   - an MCD that excludes the first coefficient, computed after DTW (Sec. 4.3);
   - unit width 15 and shift 2.

   The 5.75 to 5.38 change therefore mixes a different search, different costs and different features with the scoring change. It is not a spread produced by scoring choices on one method. The 47.4 times real-time figure also belongs to the exhaustive cosine search, not to the target's 100-path Viterbi.
   Fix:
   - Drop the 0.37 dB spread comparison from the M06 section, `standing.basis`, the Verdict and `short`.
   - Rest "level with" on what holds: no repeated runs or spread reported, 20 and 13 evaluation utterances, unit and stacking settings swept on those same utterances (Sec. 2, Figs. 4 and 7), and comparator values taken from the target.
   - Describe Diener's baseline as "a later cosine-distance, exhaustive-search variant from the same group".
   - Relabel the 47.4 times real-time figure as that variant's timing, both in M13 and in "What the field needs next".
   - Rewrite `short`, for example: "Level with the group's earlier Gaussian mapping on two shared sessions (5.75/5.19 vs 5.92/5.6 dB), on 20 and 13 utterances that also set the unit settings; the claimed naturalness gain is never measured."

2. **Minor. Janke 2016 is not "a larger corpus"; it contains the same four sessions.**
   Text at fault: "on a larger corpus of the same group a deep network beats unit selection, 5.21 against 5.42 dB" (Verdict, `standing.today`). The M06 section has "on a later 500-plus-utterance corpus".
   Evidence: dissertation Sec. 4.2.3, Table 4.2. EMG-ArraySingle-A-500+ has six sessions: Spk1-Single, Spk1-Array, Spk2-Single and Spk2-Array (the target's four, with the same 20/10/13/20 evaluation utterances, re-split into 450/50 train/dev), plus Spk1-Array-Large and Spk3-Array-Large. The 5.21/5.42/5.69 means average over all six sessions. The thesis uses a DTW-MCD for audible EMG (around l. 3465 of the extracted text: "a slightly modified DTW-MCD").
   Fix: write "on a six-session corpus that adds two large sessions to the same four (re-split with a development set, DTW-scored), a deep network leads with 5.21 dB mean, unit selection 5.42, Gaussian mapping 5.69". Also cite the peer-reviewed version, Janke and Diener, "EMG-to-Speech: Direct Generation of Speech From Facial Electromyographic Signals", IEEE/ACM TASLP 25(12):2375-2385, 2017, doi:10.1109/TASLP.2017.2738568 (Crossref-confirmed), alongside or instead of the dissertation.

3. **Minor. "What is new is dropping the phone constraint" ignores a phone-free lookup in a cited prior, and that prior's evidence points the other way.**
   Text at fault: Verdict, "What is new is dropping the phone constraint, untested in the paper." M06 section: "the 4 of those whose search is described restrict it to a known or recognised phone" and "Removing the phone constraint matters".
   Evidence: Kaburagi and Honda 1998 [8] (in the population, counted as restricted) evaluate their database search both with and without phoneme categorization. Their abstract states "phoneme categorization of the input position is performed to restrict the search area ... the quality of speech synthesized from the estimated spectrum can be improved by using the phoneme categorization". A phone-free articulatory-to-acoustic search therefore existed in 1998, and that prior found that the phone restriction helped. Separately, the "5 of 23" in the Verdict is a lookup-or-unit-selection family count. Only the two Hueber papers have the target-cost, concatenation-cost and Viterbi structure, which is fine as worded but easy to misread.
   Fix: narrow the claim to "dropping the phone constraint within a cost-plus-Viterbi unit selection; Kaburagi and Honda's frame lookup ran without phone categorization in 1998 and found that categorization improved quality [8]". Turn "Removing the phone constraint matters" into the open question it is, with the Hueber 2008 Sec. 3.3 quote on one side and Kaburagi 1998 on the other.

4. **Minor. Wrong evaluation-set range.**
   Text at fault: table row M12 and slots.json M12 choice, "MCD and voicing accuracy on 13-20 evaluation utterances per session".
   Evidence: Table 1 lists Spk1-Array with 10 evaluation utterances (20/13/10/20).
   Fix: "10-20 evaluation utterances per session".

5. **Minor. Comparator values are used for the standing without saying so in the Verdict.**
   Text at fault: Verdict, "against 5.92 and 5.6 (Sec. 4.5) [[1]] [[2]], ... level with, not clearly ahead of, the best prior result".
   Evidence: Janke et al. 2012 was not examined. Reference 2 alone says "Values as reported by the target". The target itself says only that "the same data (session Spk1-S and Spk2-S) is shared". It does not say that the evaluation utterances, training amount or feature set match, which the review's own Question 2 concedes.
   Fix: write "against 5.92 and 5.6 that the target reports for the 2012 Gaussian mapping on the same sessions". This is a statement about the paper, not a process note.

6. **Minor. The "default" figure is not the default.**
   Text at fault: "The default gives 6.03 dB mean (Sec. 4.5)".
   Evidence: 6.03 is the TD20 point of the stacking-width sweep (Fig. 4), at the default unit width and shift.
   Fix: "The stacking sweep at default unit settings reaches 6.03 dB mean with TD20 (Sec. 4.5, Fig. 4)".

7. **Minor. Process notes and pipeline words in JSON; wrong `en` fields.**
   Text at fault: `<slug>.json` `verification_status.open_items`, "the 2012 paper itself is not in the collection" and "The wiki manifest gives doi ...". In `en`: "speaker": "Not stated", "session": "Not stated", "mode": "Not stated", and empty "task" and "key_result".
   Evidence: the rules ban "wiki" and process notes in JSON. The paper states two male speakers, four sessions, session-dependent training and audible speech (Sec. 2).
   Fix: remove both open_items (move the manifest DOI error to the operator report). Set speaker to "2 male speakers", session to "session-dependent, 4 sessions", mode to "audible", task to "EMG-to-speech conversion (spectral MCD)", and key_result to "5.75/5.19 dB MCD vs 5.92/5.6 frame-wise Gaussian mapping on two shared sessions".

8. **Minor. Citation details.**
   - Felps et al. 2010 [9] lacks pages; Crossref gives 1990-1993.
   - Kaburagi and Honda 1998 [8] gives "433-436". Crossref and the ISCA page give only "paper 0425", so drop the page range or cite "paper 0425".
   - All DOIs resolve to the right titles, venues and years: 2014-300, 2015-523, 2008-527, 2010-564, ICSLP.1998-357, 2009-229, ICASSP.2012.6287892 and ICASSP.2011.5946468.
   Fix: correct the page fields in the References and the .bib file.

9. **Minor. Duplicated count in the table cell.**
   Text at fault: M06 row, "Frame-wise GMM or HMM regression (7 of 23 prior) (7)".
   Fix: keep one count, "Frame-wise GMM or HMM regression (7 of 23 prior)", by removing "(7 of 23 prior)" from slots.json `field`.

No other errors found. The checks covered: the numbers 5.75/5.19, 5.92/5.6, 0.17/0.41, 6.03, 5.4, 4.14, about 75%, 4.71/5.17, 5.38, 47.4 and 5.21/5.42/5.69; the quotes from the target, Hueber 2008 Sec. 3.3 and Diener 2015; the prior, [concurrent] and [later] labels; English-only text; and the absence of banned words before the Appendix.

Count: 9 findings (1 major, 8 minor).
