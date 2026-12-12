Evaluator: a language model separate from the writer

# Evaluation: A Diffusion Network Approach to Visual Speech Recognition (avsp99-movellan99_avsp / isca-movellan99_avsp)

Sources checked: target text (isca-movellan99_avsp/source/text.txt, same paper as avsp99-movellan99_avsp); Luettin et al. ICSLP 1996 (isca-luettin96_icslp, Sec. 6-7, Table 1); Vanegas et al. ICSLP 1998 (isca-vanegas98_icslp, Sec. 3-5, Figs. 1-4) and the IEICE 2000 journal version (w1502046690-nitech); Makkook 2007 (oa-W2257285929, Table 5.7 and refs); Baldwin et al. AVSP 1999 (Sec. 4.2, Table 2); Gray, Movellan, Sejnowski NIPS 9 PDF pages 1-3 (papers.nips.cc); Movellan NIPS 7 abstract (papers.nips.cc); the review's audit entries. DOIs 10.21437/ICSLP.1998-270, 10.21437/ICSLP.1996-15 and 10.1109/89.242489 checked against Crossref; hdl 10012/3065 resolves to UWSpace.

## Point checks requested

**(1) Standing "below the best".** Holds. Vanegas et al. use the same corpus, four digits, 12-fold leave-one-speaker-out ("one of 12 subjects was used for testing and the remaining 11 subjects were used for training. This was repeated 12 times", Sec. 4) and percent correct over the same 96 utterances; 94.8% = 91/96 against the target's 88/96. Dating is right (ICSLP 1998-11-30 is more than six months before 1999-08). Makkook 2007 (92.7%, leave-one-out over the 12 speakers, Table 5.7) is the best later matched result I could find; the IEICE 2000 version of Vanegas repeats 94.8%; no Tulips1 later item in the collection reports more under this protocol. Caveat: see finding 5 (the anchor is itself a best-of-grid figure and the gap is three utterances).

**(2) M06 verdict on the merits.** Within the declared setting (visual and audio-visual recognisers), the design is a first: no earlier lip reader with a known decoder uses continuous-state stochastic dynamics, and the corrected labels (finding 1) do not change that. But the idea is not new to speech recognition: a stochastic linear dynamical system with continuous hidden state was already used as a word/segment model for acoustic recognition (Digalakis, Rohlicek, Ostendorf 1993, IEEE Trans. Speech Audio Process., doi:10.1109/89.242489), and the authors' own NIPS papers [10, 11] supply the model. The contribution is a transfer to lip reading, shown on one corpus with a best-of network and no run count. Under the rule that a new component shown once is "standard", "standard" is the right verdict on the merits, not a gate-avoiding choice. What is wrong is the reason the Verdict gives (finding 3), and the missing out-of-setting counterexample.

**(3) M12 incidental.** The one-utterance figure is right (91.67% = 88/96 vs 90.62% = 87/96; Luettin Table 1, double-contour model, shape + intensity, which matches the target's inner plus outer contour, 10 shape and 20 intensity modes). The shape-only comparison is mis-stated (finding 2): the matched figure is 81.25% (double contour), not 83.33% (single contour).

## Findings

1. **Major. Decoder labels for 3 to 4 of the 7 "not stated" priors are known, and the absence count is overstated.**
   Text: "HMM family 11, non-recurrent network 5, template classifier 1, deterministic recurrent network 1, not stated 7; continuous-state stochastic dynamics 0 of 25" and, in the Verdict, "none of the 25 earlier lip-reading decoders uses".
   Evidence: Movellan 1995 (NIPS 7, the Tulips1 paper) states in its abstract that "the temporal dependencies were captured with standard left-to-right hidden Markov models"; Makkook Table 5.7 lists it as "Delta features/HMMs [53] 89.93%". Gray et al. 1997 (NIPS 9) use HMMs (Fig. 1 caption: "learned by a 1-state HMM"). Gray et al. (p. 2) say Bregler and Konig 1994 "also utilized a TDNN architecture". All three are labelled "decoder not stated in the available record". The 7 "not stated" are all outside the collection, so the main-text absence check does not cover them; "none of 25" is a claim about decoders whose family the review does not know.
   Fix: relabel Movellan 1995 and Gray 1997 as HMM family (13) and Bregler and Konig as non-recurrent network (6); not stated 4. Write "none of the 21 earlier lip readers with a known decoder (4 not stated)" in the Verdict, M06 and the Appendix, and update slots.json M06 (matched 13, n 25) and the audit design_counts. Movellan 1995 is a Tulips1 evaluation by jackknife (Makkook groups it with the leave-one-out results), so M12 can also move to 5 of 7 (state the source) or stay at 4 with the note.

2. **Major. The shape-only baseline is matched to the wrong Luettin figure, so "one to three utterances" is wrong.**
   Text: "The 82.3% shape-only baseline is not a shape-only figure of the cited ICSLP 1996 paper, which reports 83.33% for shape parameters [4]." and "two against the cited paper's 83.33%"; "does not hold beyond one to three test utterances".
   Evidence: Luettin Table 1 has two rows: Single (outer contour) 82.29 / 83.33 / 86.46, and Double (inner and outer contour) 89.58 / 81.25 / 90.62 (intensity / shape / shape + intensity). The target uses "both the inner and outer lip contour" with "the first 10 shape eigenvectors", which is Luettin's Model 2 ("Model 2 consisted of 10 shape modes and 20 profile modes", Sec. 6), i.e. the Double row. The review already takes 90.62 from that row for shape + intensity. The feature-matched shape-only HMM is therefore 81.25% = 78/96, and the diffusion network's 85.4% = 82/96 leads by four utterances; 83.33% is the best shape-only entry but for a different contour model. The target also adds a mouth-corner scale feature that Luettin's shape modes lack (target footnote 2), so even the Double row is not fully matched.
   Fix: in the Verdict write that the paper reports 83.33% (outer contour only) and 81.25% (inner and outer contour, the target's features) for shape, neither equal to 82.3%; in M12 give "three against the quoted 82.3%, four against the matched 81.25%"; change "one to three" to "one to four" in the Verdict, slots M12 note and the verdict JSON; note the scale feature as a remaining mismatch. Re-check "the 82.3% 'shape' figure matches its 82.29% intensity entry" (it is the Single-contour intensity entry; say so).

3. **Minor. The M06 verdict reason is based on results, not design.**
   Text: "it is standard because no measured gain backs it" (Verdict) and the M06 note "one utterance ahead of the same-feature HMM".
   Evidence: the rules judge the design, not the margin. The body's own reason, "new design, shown once", is the valid one. The setting-level absence is real (point 2 above), and a continuous-state stochastic dynamical model was already used for acoustic speech recognition (Digalakis et al. 1993).
   Fix: Verdict: "it is a first among lip readers, but shown on one corpus with one best-of network, and continuous-state stochastic models were already in acoustic recognition (Digalakis et al. 1993), so it stays standard". Add Digalakis et al. as an out-of-setting counterexample in M06 and the references (doi:10.1109/89.242489). Keep the margin argument in M12, where it belongs.

4. **Minor. Relative error reduction is miscomputed.**
   Text: "it moves the error from 9.4% to 8.3%, a relative 12%<!--calc-->".
   Evidence: in utterances the error goes from 9/96 to 8/96, which is 11.1% relative; 12% comes from the rounded percentages ((9.4-8.3)/9.4 = 11.7%).
   Fix: "from 9 to 8 errors in 96, a relative 11%<!--calc-->".

5. **Minor. The standing anchor gets none of the caution applied to the target.**
   Text: "Both sides are best-of selections on the test speakers" (M12) is said of the target and Luettin only; the Verdict states "below the best earlier result, 94.8%".
   Evidence: Vanegas's 94.8% is the maximum over block sizes (5x5, 10x5, 20x5) and training iterations (0-4) in Fig. 3, all scored on the same leave-one-speaker-out folds. The gap to the target is 91 against 88 correct, three utterances, and 94.8% lies inside the 84.4-95.7% interval Makkook gives for 91.7%. The label still holds on the reported numbers.
   Fix: add one clause to the standing basis and the M06 state-of-the-art line: "also the best of a block-size and iteration grid on the test folds; the gap is three utterances in 96".

6. **Minor. The M12 state-of-the-art cell does not match the M12 text.**
   Text: table row M12, "94.8% Tulips1 leave-one-speaker-out [2]"; slots M12 sota the same; the body M12 says "unchanged protocol; a [later] Tulips1 study (2007) attaches 95% intervals".
   Evidence: M12 is the evaluation protocol. An accuracy belongs to M06, and the body names no protocol state of the art in accuracy terms.
   Fix: set the M12 cell and slots sota to "Same protocol; 95% intervals per system, Tulips1 (2007) [3]" or "–".

7. **Minor. A wording rule is broken in the Appendix.**
   Text: "(HMM classifier, 113 of 159 by pattern match)".
   Evidence: "pattern match" is allowed only as the rendered matched_tier label.
   Fix: "113 of 159 keyword matches".

8. **Minor. The later interval source is cited without its target.**
   Text: "inside the 84.4-95.7% interval a later study gives for 91.7% [3]".
   Evidence: Makkook attributes the 91.7% row to Movellan, Mineiro and Williams, "Partially observable SDE models for image sequence recognition tasks", NIPS 13 (2000/2001), a later paper by the same group, not to this AVSP paper.
   Fix: write "a later study gives for the same 91.7% (as reported in the group's NIPS 2000 follow-up)". Optionally list that follow-up as [later] in the Appendix.

9. **Minor. Body length is at the upper bound.**
   The body (Verdict to the end of Questions) measures about 6,960 characters without calc markers, against a 7,000 limit. The fixes above add text, so trim elsewhere (for example the second bullet of "Where the claims outrun the evidence" repeats M12).

Checked and correct: 91.7/90.6/85.4/82.3/89.9/95.5 (target Table 1); quotes "should be interpreted with care", "In all cases the diffusion networks outperformed the best HMMs using equivalent visual preprocessing", "the best obtained diffusion network"; 20 sampled paths; training about 10 times slower and equal test time; Vanegas "an error rate reduction of 76%" and 5-state HMMs; Luettin 6-state HMMs, 90.6% and "only the first few best"; Makkook 92.7% [87.5%, 95.83%] and 91.7% [84.4%, 95.7%]; Baldwin 92.71% leave-one-speaker-out (concurrent, AVSP 1999); 94.8-91.7 = 3.1 points; DOIs match titles.

Count: 9 findings (2 major, 7 minor).
