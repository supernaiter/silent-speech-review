# Evaluator: a language model separate from the writer

Review evaluated: "Ultrathin crystalline-silicon-based strain gauges with deep learning algorithms for silent speech interfaces" (Kim et al., Nature Communications 13:5815, 2022, doi:10.1038/s41467-022-33457-9), with its Supplementary Information. Date: 2026-12-07.

Checked and confirmed (no finding): the dated population of 23 equals the 21 of the triboelectric lip-language review plus Ravenscroft et al. (Sensors, 2021-12) and Lu et al. (2022-03), and every per-category count (M05 sensing principle and channels, M06 decision rule, M12 speakers and split) is that review's count plus these two studies. No other closed-set word classifier from a wearable face or neck sensor first public between 2021-09 and 2022-03 was found in the searched literature, apart from the dating question in finding 3. The 18-channel gold-nanomesh facial gauge on 3 vowels is Supplementary Table 1 row [2], whose Supplementary Reference 2 is Wang et al., Science Advances 6, eabb7043 (2020), the same work as main-text ref. 13. The sEMG control facts (4 channels from 8 electrodes, about 0.1 mm² contacts, SNR measured while the jaw is clenched, 46/54 against 58/42 sets) match Fig. 5 and its caption. All Supplementary Table 5 values (CONV + SVM 86.27, Ours 87.53, Fold 4 90.55 against 90.5) and Supplementary Table 8 values (56, 83, 88) match. Hong et al. 2026 (85.8%, 26 words, subject-independent stratified 5-fold, 6 participants) and Lin et al. 2026 (95.83%, 30 words) match their sources. The Fig. 3e caption (87.53%) against the Results text (91.55% for Fold 3) is reported correctly. The reused M05, M06 and M12 tables are append-only on top of origin/main, and no published key was changed. The E-MASK author list in the References matches the paper's own first page. The body is 7,000 characters, at the limit, so every fix below needs a matching cut. The method restatements ("The paper stacks seven 3D convolutions...", "The paper uses eight channels at four sites.", "The paper mixes 100 sets...") can go first.

## Findings

### 1. High: the "unprecedented" bullet misreads the Abstract and does not credit the authors
- Location: "Where the claims outrun the evidence", first bullet; notes entry t61.
- Evidence: the Abstract reads "collected strain data of unprecedently large wordsets (100 words)". The qualifier "strain data" is in the Abstract itself, so the review's statement that "the Abstract does not" bound the claim to strain gauges is wrong. The Introduction says "We believe that this result is comparable with the state-of-the-art result of the SSI using the sEMG dry electrode" and cites ref. 12, the 110-word tattoo-like sEMG study. The authors therefore credit ref. 12 themselves, and the review presents it as a contradiction they missed. Among strain-based word classifiers (Supplementary Table 1; the review's own M05 population: 15, 20 and, if counted, 21 classes), 100 words is the largest. The review also quotes "Unprecedently" with a capital letter that the source does not have.
- Fix: delete the bullet, or rewrite it to say that the claim holds for strain sensors and that the authors themselves place ref. 12's 110 words at 92.64% as the sEMG state of the art. Correct t61 so that it no longer says the claim is not bounded.

### 2. High: the M12 "standard" verdict conflicts with the "behind" verdict in the published triboelectric review
- Location: M12 section; the 13-components table; slots M12; the M12 verdict note added to the reused table.
- Evidence: the triboelectric review rated the same split "behind, typical of the field: fewer speakers than most priors, without AlterEgo's repeated runs." This target has two participants (subjects A and B: 58 and 42 strain sets; 46 and 54 sEMG sets). The bin "two or more speakers 16 of 23" puts two speakers together with studies that test 9 to 12. From the review's own member list, 14 of the 23 priors test three or more speakers (for example Raugas 2010, 9 speakers, which the review cites as [8]). The paper also reports no seed repetition (notes t36). Both reasons given for "behind" in the published review therefore also apply here. The "behind" rule is met: at least 3 earlier papers meet a condition the target does not, and the best of them was read. What does separate this paper is its held-out A6 test, a design used by only 2 of 23 priors, and its per-fold range.
- Fix: either rate M12 "behind" (typical of the field: 2 speakers against 3 or more in 14 of 23; no seed spread), or keep "standard" and say in one sentence why the held-out A6 test outweighs the speaker count, so that the difference from the triboelectric verdict is explicit. Report the 14-of-23 figure in the Appendix.

### 3. Medium: E-MASK is dated [concurrent], but its own first page gives March 2022
- Location: M05 section, Appendix "[Concurrent]"; reference 6; the M05 usual-approach sentence on "the 3 mechanical priors".
- Evidence: the paper's own ACM reference format reads "Augmented Humans 2022 (AHs 2022), March 13–15, 2022". The review dates it 2022-04-18. With a window of "prior before 2022-04", a work presented in March 2022 is a prior. Counted as a prior, the population becomes 24 with 4 mechanical priors, one of them with eight strain channels. "The 3 mechanical priors give one output channel each" would then be false, and the eight-channel strain design would not be new at the target's time.
- Fix: date E-MASK by its conference presentation (2022-03) and recount M05/M06/M12. Otherwise, state in the Appendix the reason for the April date. M05 stays "standard" either way.

### 4. Medium: the sEMG inference contradicts the review's own numbers, and the authors' rationale is not credited
- Location: M05 section, last sentence ("channel count, not sensing principle, is the likelier cause of the 45-point gap (inference)").
- Evidence: the review sets 49.87% with 2 strain channels (Fig. 3d) against 42.60% with 4 sEMG channels (Fig. 5g). Two strain channels beat four sEMG channels, so channel count does not explain the gap. The confound the data point to is electrode size: the sEMG contacts were shrunk to about 0.1 mm², and the authors themselves say "To make a fair comparison, we downscaled the sEMG electrodes to be identical size of our strain gauges." Their Conclusion also overstates the match: "eight EMG electrodes with the same dimensions as ours only yielded an accuracy of approximately 42.60%". Eight electrodes form four channels.
- Fix: replace the inference with these points. The control is matched for contact area by design (credit the authors). It has half the channels. Even 2 strain channels exceed it, so the remaining question is how much of the gap comes from the shrunken electrodes, which is what conventional-size electrodes on the same words would answer.

### 5. Medium: "The decoder adds little" and "no spread is reported" do not follow from Supplementary Table 5
- Location: Verdict, third sentence; M06 section; slots M06 note.
- Evidence: the paper does not define "CONV + SVM". If it means the paper's own convolutional features with an SVM head, as the M06 section itself reads it ("Convolutional features, not the end-to-end head, carry the gain"), then the table shows that the classifier head does not matter, not that the 3D CNN decoder adds little. The Verdict sentence contradicts the M06 sentence. Per-fold values are reported for both rows, so a paired spread is available: Ours minus CONV + SVM is +0.15, +3.05, +1.35, −0.05 and +1.8 points on Folds 1–5 (inference). The 3D CNN wins on 4 of 5 folds.
- Fix: say that the end-to-end softmax head adds 1.26 points over an SVM on the same convolutional features, and give the per-fold differences. Drop "no spread is reported" or limit it to seeds. Add a question asking what CONV + SVM is.

### 6. Medium: "What the paper adds is the ablation" is a novelty claim the population contradicts
- Location: M05 section ("What the paper adds is the ablation averaged over all channel combinations (Fig. 3d)").
- Evidence: Zhu et al. 2021 (J. Neural Eng. 18:016005, doi:10.1088/1741-2552/abca14), a member of the review's own 23 priors, is built around accuracy against the number of selected high-density sEMG channels (sequential forward selection). The sentence gives no Appendix count, and none of the reviewed tables records ablation design.
- Fix: limit the claim to the exhaustive averaging over all channel combinations and cite Zhu et al. 2021 as the prior channel-count ablation, or delete the sentence.

### 7. Medium: the paper's main sensor claim, silicon over metal and organic gauges, is never tested on words, and the review omits this
- Location: M05 section; "Where the claims outrun the evidence".
- Evidence: the summary paragraph states that doped single-crystalline silicon "establishes a more accurate system for SSI through deep learning model training with high reliability and repeatability". The only comparison with metal is sensitivity (Fig. 2g: 42.7, 28.9 and 20.8 times) and waveforms of one word (Fig. 2h–i). No metal or organic gauge is classified. The organic-sensor repeatability argument (Introduction) is not tested either. The published textile-strain review makes the same point about this paper ("showed only waveforms in which a metal gauge gave almost indistinguishable changes").
- Fix: add one bullet saying that the material advantage is shown in sensitivity, not in word accuracy, and keep it consistent with the textile review.

### 8. Medium: the M05 state-of-the-art sentence compares across protocols
- Location: M05 "State of the art" ("so 87.53% on 100 words is the largest vocabulary among these works, not a lower accuracy").
- Evidence: Hong et al. 2026 report 85.8% under subject-independent folds over 6 participants. The target reports 87.53% under randomly mixed folds of two subjects' sets, and the review's own M12 shows 56% on a held-out set. "Not a lower accuracy" sets these side by side as if they were comparable.
- Fix: keep the vocabulary statement, delete "not a lower accuracy", and name the speaker protocol on both sides.

### 9. Medium: a relevant concurrent 100-class sEMG classifier is missing
- Location: Appendix, "[Concurrent]" list.
- Evidence: Wu et al., "A novel silent speech recognition approach based on parallel inception convolutional neural network and Mel frequency spectral coefficient", Frontiers in Neurorobotics 16:971446 (2022-09), doi:10.3389/fnbot.2022.971446. It is a closed set of 100 phrase classes from six sEMG channels with 28 subjects, which is within the setting and within the ±6-month window. It bears on the 100-word scale (M05) and on speaker count (M12). It cannot count as a missed citation.
- Fix: add it to the [concurrent] list, since the list currently names only E-MASK and the Myo-Speech classifier.

### 10. Low: the conditions behind the Lin 2026 state-of-the-art value are incomplete
- Location: M05 and M06 "State of the art"; slots M06 sota.
- Evidence: Lin et al. report that "test accuracy gradually improved, peaking at 95.83% with a 75% overlap". The value is the best of several window-overlap settings judged on test accuracy. The speaker protocol for the 30 words is not stated in the review. The published triboelectric review labels the value "within individuals".
- Fix: add "within individuals; best window overlap on test accuracy; 30 words".

### 11. Low: verdict.short implies a paired drop
- Location: verdict.json "short" (also in the row summary).
- Evidence: "falls to 56% from 87.53%" pairs one subject's held-out A6 test with the pooled two-subject five-fold mean. The body marks the same comparison as (inference) on different test sets.
- Fix: for example, "a held-out recording set reaches 56% before adaptation".

### 12. Low: the supplementary notes entries quote table titles instead of values
- Location: notes entries s1, s2, s3 and s9; claim-table rows that rely on them (for example Verdict, claim 3).
- Evidence: each quote is only the caption title (for example "Supplementary Table 5. Comparison with the conventional methods"). None contains 86.27, 90.55, 40.85 or 55. The values are correct, but the quote does not carry them.
- Fix: quote the row label with its values (for example "CONV + SVM 79.95 84.8 90.2 90.55 85.85 86.27 40.85").

### 13. Low: verification_status and one appended table entry contain process wording
- Location: extra.json (and the copy inside the review JSON) verification_status: the "quotes" item (it describes where the quotes were matched), the "dois" item (it describes resolving the identifiers), the first open item (it describes the format in which Supplementary Tables 3 and 4 are presented) and the second open item (it describes how the review marks an inference). The M12 table entry added for this review has a "tier" value with a parenthetical about passages.
- Evidence: these items describe the writer's checking, not facts about the paper.
- Fix: state open items as facts about the paper, for example "Supplementary Tables 3 and 4 give no values the review uses; the A6 test-set size is not stated". Remove the parenthetical from the tier value.

### 14. Low: the accelerometer prior is counted but not cited
- Location: M05 "Usual approach" ("a throat accelerometer").
- Evidence: the prior is in the 23 (doi:10.1126/sciadv.1601185, 2016-11, 4 commands) and the published triboelectric review cites it, but here it has no reference number.
- Fix: cite it.

### 15. Low: the M06 body counts sum to 22, not 23
- Location: M06 "Usual approach".
- Evidence: HMM 6 + LDA or SVM 5 + neural network 5 + several 6 = 22. The Appendix adds "nearest stored example 1".
- Fix: add the missing category.

### 16. Low: the LRW naming bullet can be settled from the paper
- Location: "Where the claims outrun the evidence", second bullet; slots M11.
- Evidence: Data availability says "The silent speech data for 100 LRW words". The words shown (ABSOLUTELY, AFTERNOON, FAMILY/FAMILIES, INCREASE/DEGREES) are English words, as in LRW. "LRW-1000" in the Fig. 1 caption and ref. 48 are therefore a naming and citation error, not an undecided source.
- Fix: describe it as a mis-cited benchmark. M11 can read "Prompted words from LRW (mis-cited as LRW-1000)".

### 17. Low: the authors' caveats are paraphrased incompletely
- Location: last bullet of "Where the claims outrun the evidence".
- Evidence: the Supplementary Table 8 note attributes the low A1-only result to "the shortage of training datasets and the slight mismatch of sensor locations". The review mentions only the second. The same note also frames two A6 sets as "manageable customization for the initial use of the system", a caveat that the review should credit before its M12 criticism.
- Fix: quote both causes in full and credit the customization caveat.

### 18. Low: paper inconsistencies that could become questions
- Location: M06 section ("seven 3D convolutions"); Questions for the authors.
- Evidence: the main text says "seven 3D convolution layers and three fully connected (FC) layers", but Supplementary Table 10 lists blocks Conv 1 to Conv 8, several with two Conv3d operators each. Supplementary Table 9 lists the training row "B + A1, A2" twice, with 25% and 38%.
- Fix: drop the architecture restatement, which also frees characters. Optionally ask about the two inconsistencies.

## Counts

High 2, Medium 7, Low 9; total 18.
