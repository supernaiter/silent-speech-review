# Evaluator: a language model separate from the writer

Review evaluated: "Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface" (Hueber, Benaroya, Denby, Chollet, Interspeech 2011, doi:10.21437/Interspeech.2011-239). Each finding was checked against the target text and the source passages of the cited papers. The findings are ordered by severity.

Findings: 2 critical, 5 major, 8 minor (15 in all).

---

## 1. Critical: the design of two of the six M06 priors is credited to a paper that does not describe them

**Location:** Verdict sentence 2; M06 "Usual approach"; 13-components row M06 ("3 of 6 ... 3 of 6"); Appendix "Population" and "M06"; the `component_review.population` block (`same_group_added`); the plan's `setting`; and the entries appended to the published M06 and M12 tables (`prior_same_group`, `tier`: "the 2 same-group reports of 2004 and 2006 as described by the authors' 2016 paper").

**Evidence:** The 2016 paper (Hueber and Bailly, CSL) does not cite Denby and Stone 2004 anywhere; its reference list goes from Combescure 1981 to Denby et al. 2006 and Denby et al. 2010. It cites Denby et al. 2006 once, in Sec. 1: "In our approach (Denby et al., 2006; Hueber et al., 2010b), articulatory movements are captured using a medical ultrasound transducer placed beneath the chin, and a video camera". The same section describes that approach as phone recognition followed by unit selection, not frame-wise neural regression. Among the papers read in full, only the 2007 Eigentongue paper describes the two reports (Sec. 3.1.1): "As in [3] and [4], our first approach considers the tongue surface to be the only ultrasound image information relevant to the prediction of speech characteristics". That sentence names tongue-contour input and does not name an MLP or spectral targets. The text's "3 regressed spectra frame-wise with MLPs" therefore depends on two papers that nobody read, and their attributed design is supported by no source. The published 2016 review keeps the same two papers out of its headline count ("not counted ... with them the phone-first share is 5 of 8"), so the two group reviews count the same population differently. The Appendix also says the 2008 and 2010 unit-selection reports "share one system", but the headline still counts them as 2 of 3 designs.

**Fix:** Base the headline on the 4 confirmed priors. Phone-HMM decoding then unit selection is 3 of 4 (2 systems once 2008 and 2010 are merged), MLP regression to LSFs is 1 of 4, and GMM or HMM generation is 0 of 4. Name Denby and Stone 2004 and Denby et al. 2006 as uncounted same-group priors, as the 2007 Eigentongue paper describes them (tongue contours used to predict speech characteristics), and unclassified for M06, M08 and M12. The usual approach then becomes phone decoding first, as in the 2016 review. Phone decoding is also the step the target's HMM branch keeps. Correct the JSON, the plan and both appended table entries before they are published. Table entries are append-only after publication. Possible text: "Of 4 confirmed prior ultrasound-to-speech studies (Appendix), 3 decoded phones and selected units (2 systems) [5], [6], [7], 1 regressed LSFs with MLPs [8]; GMM or HMM generation appears in 0 of 4." This is about the same length as the current line.

## 2. Critical: the M08 comparison with 2019 is contradicted by the paper it cites

**Location:** Verdict sentence 4 ("a level CNNs did not exceed on four speakers in 2019 (78.84% average)"); M08 "State of the art"; M08 body ("so the metric did not move by 2019 (inference)"); 13-components row M08 (SoA "78.84% voicing accuracy").

**Evidence:** Csapó et al. 2019, Sec. 4.2: "Note that in [11] we achieved accuracies of 86–88%, but that study used only one speaker (with roughly twice as large training data as here)". The 2019 paper also calls its own 77–81% "similar to earlier results in articulation-to-voicing prediction [8, 16, 11]". Reference [11] is Grósz et al., ICASSP 2018 (doi:10.1109/ICASSP.2018.8461732). It is in the wiki and already in the M12 topic's read list. Its Table 1 gives test voiced accuracy of 85.7% with 1 frame and 87.2% with 5 frames, for one Hungarian female speaker, ultrasound only, with 310 training and 87 test sentences. With less training data than the target (310 against 900 sentences) and without lip video, that result exceeds 0.82. The 2019 figure is also not like-for-like with the target: 180 training sentences per speaker, single-frame CNN input chosen for real-time use, 9 test sentences per speaker, Hungarian.

**Fix:** For M08 state of the art, use Grósz et al. 2018 ([later]): 87.2% frame voicing accuracy, one speaker, ultrasound only, 310 training sentences, 87-sentence test, DNN over 5 frames. Keep Csapó 2019 only as the four-speaker figure with its conditions. In the Verdict, write for example "0.82 voicing accuracy on one speaker, exceeded by 2018 (87.2%, one speaker, ultrasound only) [n]". Delete "so the metric did not move by 2019". The new reference costs about as many characters as the deleted clause saves.

## 3. Major: the 69% GMM preference is presented as a like-for-like test of the 2011 ranking

**Location:** Verdict sentence 3; "Where the claims outrun the evidence", bullet 1.

**Evidence:** In the 2016 paper (Sec. 4.1.3.3) the comparison is GMM+dyn against HMM+dyn. HMM+dyn is the full-covariance HMM that also conditions on the articulatory frame (the 2012 design), not the 2011 HMM that generates from decoded states alone, so both arms changed. The test is XAB similarity on the first 30 P2 sentences of French speaker A with ten listeners. HMM+dyn had 0.7 dB lower spectral distortion, and "Most participants reported to have privileged stability over quality". The published 2016 review frames the same result this way: "its 80% XAB preference was over a diagonal HMM ..., whereas here it loses to GMM+dyn". Bullet 1 also says that "only the HMM side has lexical constraints and dynamic features". In the target, the GMM input already includes first and second derivatives of the visual features (Sec. 3: "concatenated with their first and second derivative in one and same visual feature vector"). What the GMM lacks is trajectory generation on the output (MLPG). The unconstrained HMM, a phone loop with no lexicon, also beat the GMM (5.8 against 6.0 dB), so lexical constraints account only for the constrained gap.

**Fix:** Verdict: "...listed as future work (Sec. 6); with it, against a full-covariance HMM that also uses the articulatory frame, listeners preferred the GMM in 69% of XAB trials for one French speaker [2]." Bullet 1: "only the HMM side generates trajectories under a continuity constraint, and the constrained HMM alone has lexical constraints". Cut "on French speech" from bullet 1 so the net length stays about the same.

## 4. Major: the 2012 re-evaluation belongs in the findings, and its protocol is stated in the source

**Location:** "Questions for the authors", item 4; M06 body.

**Evidence:** The 2012 paper, Sec. 4: "The first 1110 sentences of the recorded database were divided into 37 lists of 30 sentences. A K-fold validation (leave-one-out) technique was employed ... while the other 34 lists composed the training set". Under that protocol the baseline HMM mapping (the 2011 method) scores 68.4% phone accuracy and MCD1 6.01 dB unconstrained (Table 1). With the phonetic target given it scores 5.76 dB, against 5.4 and 4.6 dB at P = 100% in the target (Sec. 5). The question asks the authors something the 2012 paper already answers. The same HMM mapping moves by 0.21 dB between the two protocols, even though its phone accuracy rose, and that shift is as large as its whole 0.2 dB unconstrained edge over the GMM.

**Fix:** Delete question 4 and add a bullet under "Where the claims outrun the evidence": "Under the 2012 37-list cross-validation of the same corpus, the same HMM mapping scored 6.01 dB MCD1 at 68.4% phone accuracy [10] (Table 1), against 5.8 dB at 62% here; the protocol alone moves it by as much as its 0.2 dB edge over the GMM (inference)." Label the two protocols as different. The bullet is about the length of the question it replaces.

## 5. Major: the M06 and M08 verdicts rest on a cross-signal precedent that the Appendix excludes

**Location:** Verdict sentence 2; M06 verdict line ("both mappings are borrowed"); Appendix "Population" ("Cross-signal GMM mapping on EMA (Toda et al. 2008, reference 16 of the target) is a counterexample and is not counted"); M08 verdict line.

**Evidence:** The population is ultrasound only. In it, GMM regression and HMM generation appear in 0 of the confirmed priors, and image-based voicing appears in 0 of 4. Under that definition the target's designs are not the usual ones. The "standard" verdict therefore rests on Toda et al. 2008, which is outside the papers read in full and is known only through the target's reference 16 and the 2016 paper's Sec. 2.1. The Appendix calls the same paper a counterexample that is not counted. Published reviews count precedents from any signal when they decide novelty. The text neither follows that convention nor justifies the narrower boundary, and it mixes the two: M04 uses an any-signal population.

**Fix:** State the basis in one clause for each slot. For M06: "new on ultrasound (0 of 4 confirmed priors, Appendix) but in use on EMA (Toda et al. 2008, the target's reference 16), and shown on one speaker without repetition". For M08: "0 of 4 predicted voicing, but one speaker without repetition, so not ahead". In the Appendix, replace "counterexample and is not counted" with "cross-signal precedent cited by the target".

## 6. Major: M04 is "not reported" although the cell states what was done, and its count comes from another population

**Location:** M04 section; 13-components row M04 ("Vocalized test only" | "Silent test of overt-trained decoder (5 prior)" | not reported); Verdict last clause.

**Evidence:** The paper states its use-time action: vocalized test only. A filled cell paired with `not_reported` is a frequent-error item in the writer's checklist. The usual-approach cell takes a lineage count (5, without a denominator) from the any-signal overt-to-silent population. In this review's own population, all 4 confirmed ultrasound-to-speech priors tested vocalized speech. The 2008 paper lists silent testing as future work (Sec. 4: "the system should be evaluated on more realistic test databases containing either whispered or totally silent speech"). The target's practice is therefore the usual one at the time. The real gap is the claim in Sec. 6 ("Preliminary tests showed that the performance of statistical models trained on vocalized visual speech decreases ...") given without numbers. In addition, "an uncited co-authored study had quantified it" overstates the match. Florescu et al. 2010 measured DTW template matching of 50 isolated words by 4 French speakers on a portable system (Table 2: 75.3% vocalized, 45.7% silent), not statistical models trained on vocalized data. The target does cite a co-authored silent-articulation study, the EMA pilot [18].

**Fix:** Set the M04 verdict to standard: vocalized test, as in 4 of 4 confirmed ultrasound-to-speech priors. Give the cell a count with its denominator, or "–". Move the point to "Where the claims outrun the evidence": "The silent decline (Sec. 6) has no number; a co-authored study the paper does not cite had measured one for DTW word matching, 75.3% vocalized against 45.7% silent (4 French speakers, 50 words) [4]." In the Verdict, replace "had quantified it" with "had measured it for DTW word matching".

## 7. Major: the missing majority-class baseline is overstated, because sensitivity and specificity are reported

**Location:** Verdict sentence 4 ("without a majority-class baseline"); M08 body ("The voiced-frame share is not given"; "Verdict: standard; shown once, no baseline"); "What the field needs next", M08 item; question 2.

**Evidence:** Sec. 5 reports accuracy 0.82, sensitivity ("sensibility") 0.80 and specificity 0.84. Both classes are recognized well above 0.5, so the balanced accuracy, about 0.82, is above chance whatever the voiced share. A missing class share limits only the raw-accuracy comparison with a majority-class rate. The authors' own caveat about indirect relations and corpus effects (Sec. 5) is credited correctly.

**Fix:** Drop "without a majority-class baseline" from the Verdict and "no baseline" from the M08 verdict line ("standard; one speaker"). Reword the next-steps item as "voicing or F0 from images across speakers, reported as balanced accuracy". Delete question 2. This saves about 90 characters.

## 8. Minor: the 2012 state-of-the-art line combines two conditions

**Location:** M06 "State of the art", sentence 2.

**Evidence:** In the 2012 paper, the change from 6.01 to 5.68 dB is the unconstrained scenario (Acc = 68.4%, Table 1). The 80% XAB preference used the constrained scenario (Acc = 78.3%), and the excitation (pitch, aperiodic component and energy) was taken from the original sound X (Sec. 4). The MCD gain was significant (paired t-tests, p < 0.001).

**Fix:** "MCD1 6.01 to 5.68 dB unconstrained; 80% XAB preference with original excitation [10]."

## 9. Minor: the M04 state-of-the-art line omits that Zheng et al. train on silent data, and cites the preprint only

**Location:** M04 "State of the art"; reference 11.

**Evidence:** Zheng et al. 2023 use silent pseudo targets and domain-adversarial training on silent articulation (the metric field in the appended M04 entry says so). The method is therefore not an overt-trained decoder applied without retraining, which is what the M04 inclusion rule describes. The paper was published at ICASSP 2023, doi:10.1109/ICASSP49357.2023.10096920.

**Fix:** Add "silent data used in training" to the condition, and add the ICASSP DOI to the reference.

## 10. Minor: the Tongue2Speech lines leave out conditions that decide the result

**Location:** M06 and M12 "State of the art"; 13-components rows M06 and M12.

**Evidence:** The 15.93% is Whisper-Medium ASR WER, with open vocabulary and the recognizer's own language model, on TaL1 (one male speaker, six sessions, day 1 excluded), ultrasound only, offline. The text gives "one speaker, vocalized" but not "ultrasound only" or "Whisper-Medium". The published 2016 review includes "ultrasound only".

**Fix:** Add "ultrasound only, Whisper-Medium" to the M06 line (about 25 characters).

## 11. Minor: the 2016 word accuracies in the M12 state-of-the-art line need their caveat

**Location:** M12 "State of the art" ("60.4% and 54% word accuracy for GMM and HMM on a French speaker").

**Evidence:** The 2016 paper, Sec. 4.1.3.2: "with a 95% confidence interval of 10% (due to the size of the test set which contains 210 words), the difference was not statistically significant". Its HMM is the full-covariance HMM+dyn, not the 2011 HMM.

**Fix:** Append "(not significant, 210 words)".

## 12. Minor: the authors' own concessions are presented as the reviewer's findings

**Location:** "Where the claims outrun the evidence", bullets 1 and 3; M06 body (visual-only decoder).

**Evidence:** Bullet 3 ("The authors' statement that the statistical mappings do not beat their concatenative system (Sec. 5) has no number") faults a concession the authors make against their own method. It is not an overclaim. Bullet 1 calls the transcription an "unscored impression" without crediting the authors, who say it "was not possible to synthesize intelligible speech 'consistently', neither with the GMM-based mapping approach, nor with the HMM-based approach" (Sec. 5). The visual-only decoder result (70.8% and 83.3%) is reported by the authors, who draw the conclusion themselves: "it could be useful in the future to consider the use of alternative strategies to combine visual and acoustic modalities at the classifier level" (Sec. 5).

**Fix:** Delete bullet 3, which saves about 120 characters. In bullet 1, add "as the authors concede for intelligibility (Sec. 5)". In M06, write "the visual-only decoder, as the authors note, beats ...".

## 13. Minor: question 3 is answered by the paper and repeats a finding

**Location:** "Questions for the authors", item 3; "Where the claims outrun the evidence", bullet 2.

**Evidence:** Sec. 4.2 says the constrained decoder "was forced to recognize words contained in the CMU Arctic sentences", and the test sentences are CMU Arctic sentences (Sec. 2, Sec. 5). Bullet 2 already draws the inference.

**Fix:** Delete question 3 (about 60 characters).

## 14. Minor: the 2012 and 2016 papers are recorded as state of the art in the appended table entries

**Location:** Appended `read_fulltext` entries in the published M06 and M12 tables.

**Evidence:** The 2012 paper (M06, M12) and the 2016 paper (M06) are added with role "sota". The state of the art recorded for both topics is Tongue2Speech. The two papers are [later] same-group comparisons.

**Fix:** Record them with the role used for later comparison papers, or leave them out of the shared tables. The tables are append-only, so correct the entries before publication.

## 15. Minor: the recall figures and the open-item status overstate what this review shows

**Location:** Appendix (known-item recall 1.0, 0.57 and 1.0); `verification_status.open_items` (empty).

**Evidence:** The known-item recall values are table-level figures from the reused published tables and do not belong to a seed set from this target. The Appendix reports them without saying so. `open_items` is empty although the priors in finding 1 are still unclassified.

**Fix:** Write "known-item recall of the reused table: ...", and list the two unclassified 2004 and 2006 reports under `open_items`.

---

## Checks with no finding

- **Version.** The wiki source is the Interspeech 2011 article itself (pp. 593–596, first page as cited), and its SHA-256 matches the recorded value.
- **Window.** First public is 2011-08, so priors run to before 2011-02 and the concurrent window is 2011-02 to 2012-02. The BIOSIGNALS 2011 paper on the M04 list (doi:10.5220/0003169702950300) dates from the event of 26–29 January 2011, so it is correctly a prior. Florescu et al. 2010 (Interspeech, September 2010) is prior and is not in the target's reference list.
- **Published tables.** The M04, M06 and M12 entries are append-only on top of the current main branch. Every earlier key, candidate and `read_fulltext` entry is unchanged, the published `tally` and `ledger_tally` are untouched, and the only additions are keys suffixed with this slug, new `read_fulltext` entries and the `used_by` slug. Findings 1 and 14 concern the content of those additions.
- **DOIs.** All 11 resolve to the stated titles, including 10.1016/j.csl.2015.03.005 for the 2016 paper.
- **Numbers checked in their sources.**
  - Target: 62%, 70%, 70.8%, 83.3%, 6.0/5.8/5.6 dB, 0.82/0.80/0.84, 3 listeners and 15 sentences, 900/82/150 sentences.
  - 2012 paper: 6.01 to 5.68 dB, 68.4%, 80%, "only the decoded state sequence was used".
  - 2016 paper: 69%, 60.4% and 54%.
  - Csapó 2019: 74.84–81.84% and 78.84%, 180 sentences.
  - Florescu 2010: 75.3% and 45.7% (Table 2: vocalized reference, vocalized and silent tests).
  - Tongue2Speech: 15.93%. Zheng 2023: 43.114% and 59.960%.
  - Speech Communication 2010: 7 listeners, 20 sentences from correct labels.
- **Quotes.** The quotes in the text are verbatim apart from PDF spacing.
- **Wording.** No banned process wording, model names or Japanese, Chinese or Korean text appear in the text, the JSON fields, the plan or the appended table entries.
- **Consistency with the published 2016 review.** M12 (the 2011 transcription is the first listener test on image-driven synthesis) and M04 (5 prior studies: EMG 4, ultrasound 1) agree. The M06 population count does not agree (finding 1).

## Length

Finding 1 is length-neutral. Findings 2, 3, 4 and 6 add roughly what they remove. Findings 7, 12 and 13 together free about 270 characters. Findings 8–11 cost about 90 characters. The body stays under 7,000 characters.
