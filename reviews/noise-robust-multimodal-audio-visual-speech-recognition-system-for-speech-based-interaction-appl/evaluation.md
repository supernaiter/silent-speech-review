Evaluator: a language model separate from the writer

# Evaluation: Jeon & Kim 2022, Sensors 22(20):7738 (doi-10.3390-s22207738 / pmc-9609693-mavsr)

Sources checked: the target text in the wiki folder (it is the target article: title, Jeon & Kim, Sensors 22(20) 7738; the manifest's author field "Komol et al." is wrong, but the text is the right paper). Also checked: the authors' April 2022 paper (doi-10.3390-s22082938) text; the audits for M03 and M06; Crossref records for all five DOIs; silent-speech-review origin/main (there is no published review of the April 2022 paper; three published reviews cite the two Jeon papers, and their descriptions of 40 speakers, 20 vs 54 keywords and repetitions 21-30/51-60/81-90 for validation match the papers). I ran a collection-wide scan for commercial speech APIs (Google/Azure/Watson/"speech-to-text API"). It found no earlier paper that fuses a commercial recognizer's output with video. Lip2Wav (arXiv 2005.08209) uses Google ASR only to score synthesized speech.

Confirmed correct: the standing is "no shared measure" (the data is unreleased, per the Data Availability Statement, and no other system is scored on it). The 98.12% and 91.42% values are the means of Table A3 clean AV and A rows. The -20 dB values 88.84/88.79, 87.70, 88.57 are correct. The 40 participants with mean age 29.14 appear in both papers. The April paper is 20 keywords, Microsoft API + Word2Vec + 3D-CNN/BiGRU/CTC, has no spatial attention, and compares seven models (six alternative front-ends). "53 classes" is in Appendix A. The Sec. 2 quote, the Sec. 3.1 provider/date caveat and the Sec. 6 conversation caveat are all in the paper. Lu & Li 2019: 88.2%, 6 speakers, 80/20. Chung 2017 Table 5: Google Speech API 22.6% WER clean. The target is not an arXiv paper (arxiv_id empty) and there is no linkedin.txt in the work dir. All DOIs, titles, venues and years match Crossref. Body from "## Verdict" to "## Appendix" is 6,970 characters, inside the cap, so any added words must be offset.

Main finding (point 2) verified: Table A3 has only A, V and AV rows. Sec. 4.2 names only "audio-only, visual-only, and audiovisual". Nothing in the paper passes the cloud transcript through the trained keyword classifier without video. The 6.7-point claim (Abstract; Sec. 6) therefore compares an open-vocabulary recognizer with a closed-set trained classifier, so the confound stands. Its wording needs one fix (finding 4).

## Findings

1. **Major. The fused audio input is misdescribed as a single word string.**
   - Text at fault (M03 section): "the target fuses one returned word string, so a misrecognized word enters as a confident wrong vector and the alternatives are discarded". Also, under "What the field needs next": "fusion of the N-best list or confidences".
   - Evidence: target Sec. 3.1 says "a list of words is output, transformed into a 300-dimensional vector, and concatenated into a single vector". The April 2022 paper, which the target follows, says (evaluation-method paragraph): "The five-word lists following the OSCR API were converted into vectors using the pre-trained Word2Vec model and concatenated into one single vector." So a list of up to five returned words is fused, not one string. The contrast drawn with lattice rescoring [4] rests on this error.
   - Fix: "the target embeds a fixed list of returned words with no recognizer scores, so vision cannot weigh audio hypotheses by confidence as lattice rescoring does [4]". In the needs-next item, keep "confidences" and drop "N-best list" (or write "scored N-best list").

2. **Major. M03 denominator and the "none of 110" claim contradict the review's own prior.**
   - Text at fault (Verdict): "used by none of 110 earlier audio-visual recognizers (standard, Appendix)". Also "108 of 110" in Usual approach, the table and slots (n=110, matched=108). The Appendix says "commercial cloud recognizer output fused with video 0" and "the authors' April 2022 paper ... added as a same-group prior".
   - Evidence: the audit's design counts sum to 110 without the April paper (108 + 1 + 1 + 0). The April paper is listed separately under `prior_same_group_added` with exactly the target's design (Microsoft API, Word2Vec, concatenated 3D-CNN/BiGRU/CTC). The review calls it earlier and a prior, and M06 includes it in its denominator of 4. So the earlier population is 111, and 1 of them uses the cloud-fusion design. "None of 110 earlier" is false as written, and the two slots treat the same paper differently.
   - Fix: change to 111 earlier recognizers, with 108 of 111 training audio with video and 1 of 111 (the authors' April 2022 paper [2]) using the cloud-fusion design. Verdict: "used by no earlier recognizer outside the authors' own April 2022 paper (1 of 111, Appendix)". Update the table cell, slots.json (n=111, matched=108) and the Appendix tallies.

3. **Minor. The April 2022 paper's label is inconsistent.**
   - Text at fault (References [2]; refs.json timing): "Same authors; published 2022-04-12, six months before the target. [concurrent]".
   - Evidence: the Verdict ("six months earlier"), M06 ("2 of 4 earlier ... one being the authors' April 2022 paper") and the Appendix ("same-group prior") all treat it as prior. The target cites it (reference "End-to-end lip-reading open cloud-based speech architecture") and builds on it: Sec. 3.1 selects Azure because of "previous studies". The date gap is exactly six months (Crossref: 2022-04-12 vs 2022-10-12), on the window edge. The writer lessons say the same group's earlier papers count as priors.
   - Fix: label it "Prior; same authors; cited by the target" in the .md, refs.json (timing null/prior) and the .bib note.

4. **Minor. How the audio-only row is scored is stated as fact without a source in the target.**
   - Text at fault (Verdict): "the audio-only row is the open-vocabulary cloud transcript" with "(Sec. 5.5, Table A3)". Also under "claims outrun": "Audio-only scores ... are the cloud transcript against the prompted keyword".
   - Evidence: the target never says how A is scored. The procedure is stated in [2]: "If the two words were found to be the same, the recognized word would be true; otherwise, it would be false". The -20 dB A values (1.44% to 2.08%) sit at the 1/54 = 1.85% <!--calc--> chance level, which is consistent with that reading.
   - Fix: "the audio-only row, scored as in [2] by matching the returned word to the prompt, ..." and cite [2] next to Sec. 5.5/Table A3.

5. **Minor. The validation split is described wrongly.**
   - Text at fault: "which holds later repetitions by the same speakers (Sec. 4.1)".
   - Evidence: Sec. 4.1 puts repetitions 21-30, 51-60 and 81-90 in validation and 1-20, 31-50, 61-80 and 91-100 in training, so the two sets are interleaved, not later.
   - Fix: "which holds repetitions 21-30, 51-60 and 81-90 by the same speakers, interleaved with training repetitions (Sec. 4.1)".

6. **Minor. The content of Sec. 5 is overstated.**
   - Text at fault: "Sec. 5 has only hyperparameter sweeps."
   - Evidence: Sec. 5 also has the confusion-matrix analysis (5.4) and the noise evaluation (5.5).
   - Fix: "Sec. 5 has no front-end or cloud-recognizer comparison and no timing or cost measurement."

7. **Minor. The April 2022 numbers are placed beside a clean-condition mean without their condition.**
   - Text at fault (Verdict; verdict.json standing.basis): "reported 89.76% to 95.01% across eight noise types on a 20-keyword set".
   - Evidence: these are the best AV word accuracies per noise type over SNR levels in [2]. Cafeteria is 89.76% ± 1.96% and car is 95.01% ± 1.18% (results section; Supplementary Table S6). They are not clean-condition values, but they sit next to the target's clean 98.12%.
   - Fix: add "best over SNR levels per noise type".

8. **Minor. The M06 boundary is narrow and leaves out the obvious origin of the design.**
   - Text at fault: "2 of 4 earlier self-recorded word lip-readers".
   - Evidence: a population of 4 makes "usual" fragile. The 3D-CNN + BiGRU + CTC stack is LipNet's (Assael et al. 2016, arXiv:1611.01599). The target cites LipNet in Sec. 2, and [2] uses it as baseline Model A. The verdict (standard) is unaffected, but restricting the population to self-recorded data is not justified for a network-architecture component.
   - Fix: add a sentence or Appendix note that the stack is LipNet's (prior), or justify the self-recorded boundary in the Appendix.

9. **Minor. There is a process note in the JSON.**
   - Text at fault (<slug>.json verification_status.open_items): "Table A3 values are taken from the text extraction of the appendix table; Figure 14 and Figure 15 were not compared with it."
   - Evidence: this describes the writer's process, which the lessons ban in JSON fields.
   - Fix: delete the item, or replace it with a paper-side item (for example, "evaluation speaker count not reported").

10. **Minor. There is a process remark in the Appendix.**
    - Text at fault: "Known-item recall: 0 of 1 (0.0; the April 2022 paper, added by citation); the table's first run gave 0.67."
    - Evidence: the value from the earlier run of the topic table is process history, not this review's data.
    - Fix: drop "the table's first run gave 0.67".

Count: 10 findings (2 major, 8 minor).
