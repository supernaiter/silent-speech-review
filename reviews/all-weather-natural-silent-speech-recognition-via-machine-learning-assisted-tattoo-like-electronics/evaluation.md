# Evaluator: a language model separate from the writer

Target: Wang et al., "All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics", npj Flexible Electronics 5:20 (2021), doi:10.1038/s41528-021-00119-7. Checked against the published article (received 8 April 2021, Crossref issue date 2021-08-13), its open-access Supplementary Information (Supplementary Figs. 1–11, Tables 1–3), the named priors (Liu 2020, Raugas 2010, Meltzner 2008, Maier-Hein 2005), the two [later] state-of-the-art papers, and Crossref/DataCite for every DOI.

Confirmed without a finding: first public 2021-08 and the prior cutoff before 2021-02; all seven DOIs resolve to the cited titles, authors and years; the M12 dated population (16 studies: 14 with two or more speakers, 2 with a held-out session); the Raugas 2010 facts (nine speakers, 65 mouthed words, MFCC 80.77% session-dependent against 38.85% session-independent, Table 2; wavelet models "performing no better than random" in the session-independent case, Sec. 4); the Liu 2020 facts (patch under 10 μm, three muscle channels, one tester, wavelet decomposition, LDA, tenfold cross-validation); SilentWear (59.3% silent, unseen day, 8 commands, 4 subjects); the microneedle paper (8.5% WER, 1,396-word dataset, 5 subjects, random 7:1:2 split); the simulated 4.1% / 1.8% local strain against the 0.3% gold yield and the 30% skin-mimic stretch; the 86% (text) against 84% (Fig. 4c(ii)) running value; the 80 dB ASR comparison with no ASR system or microphone named (main text, Fig. 4e and Supplementary Fig. 10); the arithmetic 41.92 points / 52% and 18.2 points / 23%; no Japanese, Chinese or Korean characters and none of the banned process terms in the review, the JSON, the plan, the audits or the reference data.

Findings: 21 (major 4, moderate 10, minor 7). The body is at 6,993 of 7,000 characters, so every fix that adds words must be paid for by cuts in the same section (suggested cuts are given where relevant).

---

## 1. Major: the M12 verdict rests on a participant count the paper does not give, and "every protocol passage" is wrong

- **Location:** Verdict, sentence 3 ("every protocol passage here names "the subject""); M12 section; 13-components table, M12 row ("One subject named").
- **Evidence:** The paper uses the plural in protocol passages: "once participants perform silent speech tasks" (Sec. sEMG-based silent speech recognition by machine learning), "the silent speech users are required to speak 110 words and repeat 10 times each word" (same section), "All participants for the studies were fully voluntary" (Methods, Ethical information), and Fig. 1b shows "a participant". Neither the main text nor the Supplementary Information gives a participant count. The "behind" rule needs the target to fail a condition that at least 3 priors meet; an unreported speaker count does not by itself show that the 92.64% came from one speaker.
- **Fix:** Drop "every protocol passage". Base the one-speaker reading on the paper's own data shape: the 92.64% evaluation uses a 1,100 × 101 feature matrix, which is 110 words × 10 repetitions, one speaker's set (inference; Sec. sEMG-based silent speech recognition). Then state that the participant count is not reported anywhere (main text or supplement), and say in the M12 section how the behind rule is met: 14 of 16 priors test two or more speakers, and the target's reported evaluation is one speaker's matrix (inference). If that inference is not accepted, the M12 verdict for speakers becomes not_reported.

## 2. Major: "within one recording" is not stated, and the supplement shows a second 110-word recording

- **Location:** Verdict, sentence 3 ("tenfold cross-validation within one recording"); verdict short line ("one recording"); M12 section.
- **Evidence:** The paper never says how many sessions the 1,100 trials came from (the review itself asks this in Questions for the authors). Supplementary Table 1 reports the 110-word recognition rate with "Wired DAQ equipment" at 1000, 500 and 250 Hz (91.82%, 91.27%, 81.09%), a different acquisition setup from the four-channel wireless module behind the 92.64%. So at least two 110-word data sets exist (inference), and the review cannot assert that the reported figure is within one recording.
- **Fix:** Replace "within one recording" by "over 1,100 trials with no session split stated (§ sEMG-based silent speech recognition)". In the short line, replace "one recording" by "no held-out session". Keep the question about sessions. Optionally note that Supplementary Table 1 gives 91.27% at 500 Hz on wired equipment, so the 110-word figure is not one fixed number either (cuts elsewhere needed).

## 3. Major: Fig. 2g is misread; tattoo-electrode noise and impedance fall over the 10 hours

- **Location:** M05 section: "The authors report forearm noise and impedance degrading over 10 hours for tattoo-like but not gel electrodes (Fig. 2g)."
- **Evidence:** In Fig. 2g the epidermal-electrode noise SD drops from about 78 μV to near the gel level, and its impedance falls from about 10^6 Ω toward the gel's roughly 10^5 Ω, with a sharp drop after the run at hour 8. The paper's "gradually degrade" refers to the values decreasing, as the Conclusion states: "Long-term attachment not only decreases the interface impedance but also maintains the features of sEMG." The authors attribute the decrease to sweat trapped under the Tegaderm ("dramatically reducing the noise and impedance"). Read as written, the review sentence says the electrodes get worse, which is the opposite of the figure.
- **Fix:** Rewrite as the authors' own report: tattoo-like electrodes start with clearly higher noise and impedance than gel and approach or pass gel only after hours of wear and sweating (Fig. 2g; the authors attribute this to sweat under the Tegaderm). Then make the reviewer's point: recordings made soon after attachment carry more noise than later ones, and the paper does not say when in the wear period the 110-word data were recorded (inference). This adds a confound and removes a wrong claim.

## 4. Major: the M13 count is an all-years pattern count over a different population, shown in the table as a design count

- **Location:** M13 "Usual approach" line (306 of 310); 13-components table, M13 row ("pattern match 306"); slots data for M13 (n 310, matched 306); Appendix M13 entry; review JSON (M13 dated population 0 while the usual approach uses 310).
- **Evidence:** The Appendix opens with "Dated population (one setting across slots)" of 16 sEMG closed-set classifiers, but M13 uses 310 wearable non-acoustic speech studies of all years, including [later] work (its four duration hits include three [later] papers). "None 306" means "no match of a duration regex", which is a pattern or mention count, not a design count at the target's time. The rules require usual-approach counts at the target's time, one setting across slots unless a narrower or broader boundary is justified, and table counts that are design counts with denominators.
- **Fix:** Give the M13 usual approach on the same 16-study dated population (how many of 16 report an on-body wear test of hours; the M13 audit already finds 0 prior wear tests), with tier and denominator. If the 310-study boundary is kept for the absence check, say so explicitly in the Appendix as a separate, wider boundary, label 306 as "no duration wording (pattern match, all years)", and set the table count to the dated figure or to null.

## 5. Moderate: the M13 absence claim has no recall sample

- **Location:** Verdict ("a wear test without prior in the Appendix population"); M13 section; Appendix M13 entry.
- **Evidence:** The M13 topic table has a full-text duration regex but no recall sample; only Liu 2020 is a read prior. The rules require read priors plus the full-text step in its usual form (fulltext_pattern and a read recall sample) for any absence or novelty claim, and the regex can miss phrasing such as "over six hours" or "throughout the day".
- **Fix:** Draw and read the recall sample over the M13 pattern population (non-hits included) and report the recall figure in the Appendix; name any study that turns out to have an hours-long on-body test as a deciding prior. Until then, write "no prior in the 16-study dated population (Appendix)" rather than an unqualified absence.

## 6. Moderate: the M13 state of the art is excluded by the topic's own inclusion rule

- **Location:** M13 "State of the art" line; table M13 row ("27.1 h battery, on-device").
- **Evidence:** The M13 inclusion rule says "battery-life estimates without on-body tracking ... count as hits of the pattern but not as wear tests". The SilentWear 27.1 h figure is a battery estimate from measured power, which the review itself says was "not tracked on the body". A state-of-the-art line must cite a result on the slot's own step.
- **Fix:** Either state that no [later] study in the population reports a tracked on-body wear test of hours (with the count) and put "–" in the table, or name the best tracked on-body duration found. Keep the 27.1 h figure, if at all, as a separate note on power, not as the state of the art for wear testing.

## 7. Minor: the M13 "standard" verdict should name the rule branch and the missing repetition

- **Location:** M13 section ("a test shown once on one subject is standard by rule"); slots note ("Shown once, one subject").
- **Evidence:** No prior in the dated population runs such a test, so the target does not match the usual approach; "standard" can only come from the branch "the difference is not supported well enough to call". For a one-person study the rules ask which form of repetition is missing. The paper has two 10-hour runs (forearm electrical, Fig. 2g; face, Fig. 2h) and about ten time points with classification accuracy, all on one person and one phrase.
- **Fix:** One clause: "standard because the difference is not supported well enough to call: one person, one phrase, no repeat on another day or person; the time points in Fig. 2h are repeated measures within the same wear period, not repetition."

## 8. Moderate: same-group priors are miscounted and mislabelled

- **Location:** M05 "Usual approach" line ("the one prior skin patch is the same group's tattoo-like patch"); Appendix population line ("Named by citation: ... the same group's Dong 2019 epidermal patch and Wang 2020 tattoo electrodes").
- **Evidence:** The Appendix and topic table list Dong et al. 2019, IEEE MEMS ("A Super-Flexible and High-Sensitive Epidermal sEMG Electrode Patch for Silent Speech Recognition", doi:10.1109/MEMSYS.2019.8870672, January 2019; the Liu group at Soochow) as a same-group epidermal patch for silent speech. That is a second prior skin-patch design, so "the one prior skin patch" contradicts the Appendix. Dong 2019 is not in the target's reference list; it is named in another paper's references, so "Named by citation" next to target refs. 9 and 10 misleads. Wang et al. 2020, Sci. Adv. (target ref. 1) maps neck sEMG while speaking vowels, swallowing and chewing, and recognizes sign language from the forearm; it has no speech classifier, so it is not a prior design in this population.
- **Fix:** M05 line: "the prior skin patches are the same group's, Dong 2019 (named in another paper's references; conference design) and Liu 2020 [2], under 10 μm on three channels". Appendix: label Dong 2019 as named through another paper's reference list, not the target's, and describe Wang 2020 as the authors' own tattoo-electrode mapping paper without a speech classifier. If Dong 2019 is a version of Liu 2020, say so and merge; otherwise count it.

## 9. Moderate: the deformation evidence is understated, and the authors' own caveat should be credited

- **Location:** M05 section ("rests on a simulation ... and one 30% stretch of a skin mimic (Fig. 2c–f) ...; no cyclic test supports "enduringly"").
- **Evidence:** Supplementary Fig. 3 shows "The identical impedance of the tattoo-like electrodes under various large deformation", measured on the face (LAO and DAO) across several expressions, and Fig. 2f gives measured resistivity change on three samples (about 5% at 2% strain, about 30% at 4%). The authors themselves state that both simulated strains are "beyond the yield limit of nano-film gold (0.3%)". The 10-hour facial wear test with three meals (Fig. 2h) is also a sustained-deformation test, though on one person.
- **Fix:** "The ~45% claim rests on simulation, which the authors themselves say exceeds the 0.3% gold yield (Fig. 2d–e), one 30% stretch of a skin mimic (Fig. 2c), and impedance on one face across expressions (Supplementary Fig. 3); no cyclic or multi-day test supports "enduringly"." Drop "the authors call this "electricity-preferred"" to pay for the words.

## 10. Moderate: the channel-selection bias claim assumes the selection used the same trials

- **Location:** M12 section ("The four channels were picked by accuracy (Supplementary Fig. 7) without stated selection data, which biases 92.64% upward (inference)").
- **Evidence:** Supplementary Fig. 6 compares one to eight muscles; the wireless module has four channels, so the eight-muscle data must come from other equipment, and Supplementary Table 1 is headed "Wired DAQ equipment". Channel selection therefore probably ran on a separate wired recording, not on the trials behind the 92.64% (inference). The direction of any bias is then unknown.
- **Fix:** Keep the point as a question: "Channels were picked as the best of the four-channel combinations (Supplementary Fig. 7), apparently on an eight-channel wired recording (Supplementary Fig. 6, Table 1); the paper does not say whether it was the same speaker and session as the 92.64% (inference)." Remove "which biases 92.64% upward".

## 11. Moderate: the Raugas comparison is presented as like-for-like with this paper's features

- **Location:** Verdict, sentence 4 ("wavelet features fell to chance [3], and this paper uses wavelet-packet energies"); M12 section ("With 15 wavelet-packet energies per channel here, the cross-session test decides the 110-word claim").
- **Evidence:** Raugas 2010 used DWT coefficient vectors reduced by PCA in a GLDS-kernel SVM on 11 sensors, and in its session-independent test trained on one session only (195 examples against 260 session-dependent; Sec. 3), so the drop combines the session change with less training data. The target uses relative wavelet-packet energies plus ten time-domain features with LDA. The authors of [3] attribute the drop to "slight changes in electrode positions, temperature or tissue properties".
- **Fix:** Keep the confound but mark the link as inference and state the difference in one clause: "a different wavelet feature (DWT coefficients with SVM) and half the training data in the held-out case, so the size of the drop does not transfer (inference)". Pay for it by shortening the SilentWear sentence.

## 12. Moderate: the exercise average is inconsistent beyond the 86/84 discrepancy

- **Location:** "Where the claims outrun the evidence", second bullet; Questions for the authors.
- **Evidence:** The text says "The average recognition rate at four states is 96% in Fig. 4ciii". The four plotted rates in Fig. 4c(ii) (100%, 96%, 96%, 84%) average 94%, and the diagonal of the Fig. 4c(iii) confusion matrix (40, 37, 40, 34, 37 of 40 each) sums to 188 of 200, also 94% (inference). The figure agrees with itself; the prose disagrees with it twice.
- **Fix:** Add to the bullet: "the stated 96% four-state average against 94% from both panels of Fig. 4c (inference)". Extend the question: "Is the running value 86% or 84%, and the four-state average 96% or 94%?"

## 13. Moderate: the authors' own statements on lineage and long-term evaluation are not credited

- **Location:** Verdict, sentence 2; M05 "Usual approach" line; M13 "Usual approach" line.
- **Evidence:** The authors write, in the Introduction, "few researchers except us apply the tattoo-like electrodes to the acquisition of silent speech sEMG signals" and "our previous works take a simple try of recording several words, which evidently cannot be extensively implemented in practice". They also say prior sEMG work is "only verified in the laboratory environment, and their long-term performance is not evaluated". The review presents the same-group lineage and the absence of earlier wear tests as its own findings.
- **Fix:** Credit them first, e.g. Verdict: "As the authors say (Introduction), the patch, wavelet features, LDA and tenfold cross-validation follow their 2020 design [2]; new are ...". M13: "The authors say earlier work did not evaluate long-term performance (Introduction); the Appendix agrees: ...".

## 14. Moderate: the M05 state of the art lacks the conditions that decide it

- **Location:** M05 "State of the art" line; table M05 row.
- **Evidence:** The 8.5% WER comes from a CTC decoder producing word sequences from five EMG channels plus a jaw strain sensor, on a random 7:1:2 split that mixes the 5 subjects' data (speaker-dependent pooling); the same paper reports leave-one-subject-out WER separately (Table 2). The 95.3% is a 16-word closed-set test whose speaker condition the review does not give. Neither number isolates the electrode, which is the M05 step. The same paper does compare its microneedle electrodes with wet Ag/AgCl electrodes on signal RMS (Table 1), which is the electrode comparison this target lacks.
- **Fix:** "8.5% WER with a CTC decoder over EMG plus a strain sensor, 1,396-word dataset, 5 subjects pooled in a random 7:1:2 split [5] [later]; it also compares microneedle against wet electrodes on signal amplitude (Table 1), the comparison missing here." Drop the 95.3% clause to stay in length.

## 15. Minor: "against 11 instructions" misdescribes the prior task

- **Location:** Verdict, sentence 2.
- **Evidence:** Liu 2020 classified five action instructions (89.04%) and six emotion instructions (92.33%) as two separate tasks, not an 11-class task.
- **Fix:** "against 5- and 6-instruction sets".

## 16. Minor: a quotation is not exact

- **Location:** M05 section, ""Enduringly comply with large deformation (~45%)" (Abstract)".
- **Evidence:** The Abstract reads "can enduringly comply with large deformation (~45%) of faces"; the capital E is not in the source.
- **Fix:** Quote "enduringly comply with large deformation (~45%)" in lower case.

## 17. Minor: "four facial channels" includes a submental muscle

- **Location:** Verdict, sentence 1.
- **Evidence:** One of the four sites is the anterior belly of the digastric, under the chin; Supplementary Fig. 5 describes the sites as "facial and neck muscles".
- **Fix:** "four face and chin channels" or simply "four channels".

## 18. Minor: unit spelling differs between table and text

- **Location:** 13-components table, M05 row ("1.2 um") against the body ("1.2 μm").
- **Evidence:** Same quantity, two spellings.
- **Fix:** Use μm in the slot choice text.

## 19. Moderate: a coverage note sits in published JSON, and the supplement it names is open

- **Location:** review JSON and extra data, verification_status, target source line ("Supplementary Figs. and Tables not in the text"); the reader record in the notes says the supplementary tables are "not part of the supplied text or main PDF".
- **Evidence:** This describes what was read, not an open item about the paper. The Supplementary Information is open access (CC BY, 16 pages) and settles several points the review leaves open or gets wrong (findings 2, 9, 10). Process wording should not appear in published fields.
- **Fix:** Read the supplement and record its facts in the notes (Supplementary Fig. 3, Fig. 6, Fig. 7, Table 1, Fig. 10). In verification_status, list only real open items about the paper (for example, participant count not stated in the article or supplement) and drop the sentence about what the text did not include.

## 20. Minor: a target result carries the wrong role in the notes

- **Location:** notes entry for the 80 dB ASR comparison (20% against 100%).
- **Evidence:** It is the target's own result but has role "sota", which can mislead the claim table and later reuse.
- **Fix:** Set the role to target.

## 21. Minor: Questions for the authors miss which model scored the scenario subsets

- **Location:** "Where the claims outrun the evidence", first bullet; Questions for the authors.
- **Evidence:** Fig. 4b–e reports 8-, 5-, 5- and 4-word confusion matrices. The paper does not say whether these come from the 110-class model or from separate small classifiers; chance is 12.5% to 25% for the subsets against 0.91% for 110 classes.
- **Fix:** Add the question: "Were the scenario words (Fig. 4b–e) scored by the 110-word model or by separate 4- to 8-class models?" Pay for it by shortening the darkness clause in the third bullet.
