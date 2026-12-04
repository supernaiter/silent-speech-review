# Evaluator: a language model separate from the writer

Review: feature-extraction-using-multimodal-convolutional-neural-networks-for-visual-speech-recognition (Tatulli and Hueber, ICASSP 2017, doi:10.1109/ICASSP.2017.7952701). Date: 2026-12-04.
Checked against: the target text (work dir src/text.txt, which matches wiki paper.pdf), wiki source text of every cited prior and of the additional priors named below, Crossref for every DOI, the work-dir notes, slots, verdict, refs, row, audits and claim table, the published topic tables in silent-speech-review/components, and a read-only run of check_review.py (0 FAIL, 1 WARN read budget 11 > 8, body 6,987 chars).

Severity: major = changes a verdict basis or a stated fact the review relies on; medium = wrong or incomplete evidence, count or condition that a reader would carry away; minor = wording, labels, JSON hygiene.

Totals: major 3, medium 7, minor 7 (17 findings).

---

## 1. Major: a cited prior contradicts "PCA, the weaker standard coding" and the LDA next-step
- Location: Verdict, sentence 3 ("unsupervised PCA, the weaker standard coding [3]"); M06 paragraph after State of the art ("no supervised projection ... is tested, and DCT had already beaten PCA by about 5% [3]"); What the field needs next, bullet 1 (LDA projection of PCA and DCT).
- Evidence: Hueber et al. 2010 [5], Speech Communication 52(4), Sec. 2 (just after Fig. 5): "The authors also tried other dimensionality reduction techniques such as Linear Discriminant Analysis and fast linear transforms (Discrete Cosine Transform). These alternatives however were unable to improve the recognition results." So in the target authors' own lineage, a supervised linear projection (LDA) and DCT did not beat EigenTongues/EigenLips. The ~5% DCT gain of Cai et al. 2011 [3] is word accuracy with a 5k/20k language model on one silently articulating English speaker, and the authors limit it to "the current portable REVOIX SSI setup" (Sec. 5.2). The two priors disagree. The review was read in [5] Sec. 1 only (verification_status), so it misses the sentence.
- Fix: drop "the weaker standard coding" from the Verdict, or state the disagreement: DCT beat PCA by about 5% word accuracy with a language model on Cai's portable silent setup [3], while Hueber et al. found that neither LDA nor DCT improved on PCA [5]. Rewrite next-step bullet 1 to acknowledge [5] (for example, LDA or a linear layer on the same 30 PCA coefficients, trained on the target's corpus and scored the same way). Keep the supervision confound, because [5] reports no numbers, but stop presenting PCA as the known-weaker coding.

## 2. Major: the 15-point silent-speech drop is cited without the conditions that make it a different task
- Location: Verdict, last sentence ("silent articulation of this corpus lost 15 points [4]"); Where the claims outrun the evidence, bullet 1 ("silent articulation of the same corpus loses 15 points [4]").
- Evidence: Hueber and Bailly 2016 [4], Sec. 4.2.1 and Table 3: training on 388 modal sentences (P1 and P2); test on 100 VCV items in a carrier sentence; the decoding graph was "constrained to sequences such as [t u t a p ɛ l V1 C V2 s e s a]"; only the V1CV2 phones were scored (N_p = 300). The 95% confidence interval was 6% for vowels and 8% for consonants. The modal baseline is 59.3%, not about 78%. The silent recordings (P3, P5) are not among the 488 sentences that the target uses (Sec. 3.1 of the target; Sec. 3.2 of [4]). The M12 section gives "VCV items" and "models trained on modal speech", but the Verdict and the bullet do not.
- Fix: in the Verdict and the bullet, give the condition: "on constrained VCV items from the same speaker, phone accuracy fell from 59.3% vocalized to 44.3% silent (300 phones, interval 6–8%) [4]". Replace "this corpus" and "the same corpus" with "the same speaker's silent recordings". Add the relative drop (about 25%, inference).

## 3. Major: wrong decoder in the M06 usual approach ("decoded by GMM-HMMs" for all 9)
- Location: M06 `**Usual approach:**` ("All 9 prior ultrasound recognizers ... code tongue and lip images as PCA or DCT coefficients, about 30 per stream, decoded by GMM-HMMs"); slots.json M06 field "PCA or DCT into GMM-HMM" with matched 9.
- Evidence: Florescu et al. 2010 [9] (wiki isca-florescu10, Sec. 4.2): "a Dynamic Time Warping (DTW) technique was adopted for the isolated word recognition step". Only 8 of the 9 use HMMs. "About 30 per stream" also does not hold for the population. Hueber et al. 2008 uses "20 and 15" EigenTongue/EigenLips coefficients (Interspeech 2008 segmental-vocoder paper, Sec. 2.3, recognizer of the same study), and [4] uses 30 and 25.
- Fix: "code tongue and lip images as PCA or DCT coefficients (9 of 9, confirmed), decoded by HMMs in 8 and by DTW in 1 [9]". Drop "about 30 per stream" or write "15 to 30 per stream". Make the slots.json field say "PCA or DCT features (confirmed 9 of 9)" so that matched counts only the feature design.

## 4. Medium: population boundary is not applied consistently (Hueber et al. 2011 and 2012 excluded, Hueber and Bailly 2016 included)
- Location: Appendix M06 and M12 (9 prior studies; 5 vocalized-only, 4 silent); M12 `**Usual approach:**`; slots.json M12 matched 5 with n 9; audit decisions (isca-hueber11-usmapping and isca-hueber12-trajhmm "exclude").
- Evidence: [4] is in the population only because of its intermediate phonetic-decoding step (Table 1 phone accuracy). Two earlier papers from the same group report the same kind of step on PCA ultrasound plus lip features and are excluded as synthesis. Hueber et al., Interspeech 2011, doi:10.21437/Interspeech.2011-239 (wiki isca-hueber11-usmapping / doi-10.21437-interspeech.2011-239), Sec. 4: "the performance of the intermediate phonetic decoding stage was measured by evaluating the recognition accuracy". Hueber et al., Interspeech 2012, doi:10.21437/Interspeech.2012-225 (wiki isca-hueber12-trajhmm), Table 1: "Unconstrained (Acc=68.4%)", "Constrained (Acc=78.3%)". Both use one vocalizing female English speaker (ARCTIC) and 30 PCA coefficients per stream. With the rule applied evenly, the population is 11 prior studies: PCA/DCT 11 of 11 (M06 verdict unchanged), vocalized-only 7 of 11, silent tested 4 of 11. The Hueber 2008 segmental-vocoder paper (doi:10.21437/Interspeech.2008-527) reuses the 2008 recognizer. It belongs as a recorded duplicate exclusion, but it does not appear in the decisions list at all.
- Fix: include both papers, or state in the inclusion rule why an intermediate decoding step counts for [4] and not for them. Update the counts in the text, the table, the Appendix, extra.json and the M12 audit together. Record the 2008 vocoder paper as excluded (same recognizer as Hueber et al. 2008).

## 5. Medium: the joint and separate fusion designs had AVSR precedents in the wiki, but only Noda is named
- Location: Verdict, sentence 2 ("the design is the lip CNN-to-HMM pipeline of Noda et al. [2] given a second stream"); M06 `**Usual approach:**`.
- Evidence: three prior wiki papers. (a) Ninomiya et al., Interspeech 2015 (isca-ninomiya15_interspeech): deep bottleneck features per modality, combined "using multi-stream HMMs". This is the S2 design with audio and lips in place of two visual streams. (b) Mroueh et al., arXiv 1501.05396 (2015-01): "uni-modal deep networks are trained separately and their final hidden layers fused to obtain a joint feature space". This is the S3/S4 fusion-layer idea, scored by phone error rate. (c) Ngiam et al. 2011, "Multimodal Deep Learning" (w2076462394-ngiamavsr): a shared audio-visual representation. The paper's named contribution, joint multimodal feature learning, therefore also has precedent outside ultrasound. The review never addresses this, and it is the strongest support for "standard" on the joint form.
- Fix: in the M06 section, add one sentence that cites [Ninomiya 2015] for per-stream learned features into a multi-stream HMM and [Mroueh 2015] for fusing modality networks at a hidden layer, both prior. Read their method passages before citing them. The verdict stays standard. Apply the same setting definition (any signal) to the novelty sentence, or state why the boundary is ultrasound recognizers only.

## 6. Medium: a concurrent learned-feature ultrasound recognizer is left out; the wrong concurrent work is named
- Location: M06 `**Usual approach:**` last sentence (Jaumard-Hakoun 2016 [6] as the [concurrent] work); Verdict ("learned features are new to ultrasound recognition").
- Evidence: Liu, Ji, Wang and Denby, "Comparison of DCT and autoencoder-based features for DNN-HMM multimodal silent speech recognition", Proc. ISCSLP 2016, doi:10.1109/ISCSLP.2016.7918434 (Crossref issued 2016-10). This is learned (autoencoder) tongue and lip features in an ultrasound recognizer. It is [concurrent] (window 2016-09 to 2017-09), cited as [59] in Ji et al. (arxiv-1709.06818). The M06 audit note already refers to an ISCSLP 2016 study. Jaumard-Hakoun 2016 is a synthesis study (Interspeech 2016, Crossref 2016-09-08; [concurrent] is correct). The concurrent dates check out: Jaumard-Hakoun 2016-09 and Ji arXiv 2017-09 both fall inside the window, and neither is used as a prior.
- Fix: name Liu et al. 2016 as the [concurrent] learned-feature ultrasound recognizer, with its Crossref DOI. Keep or drop [6]. The "new to ultrasound recognition" sentence stays true for prior work only.

## 7. Medium: the M12 state of the art is not on M12's own step
- Location: M12 `**State of the art:**`; slots.json M12 sota (Tóth 2018, 28.4% PER).
- Evidence: M12 is the evaluation condition (vocalized against silent test, speakers per model). Tóth et al. 2018 is again one vocalizing speaker (Hungarian female, ultrasound only, phone bigram tuned on dev; Table 1 test 28.4%). It is a recognition score and does not advance the test condition. Ribeiro et al. 2021 [8], already cited, evaluates silent and modal speech across many speakers (TaL corpus). That is the later state of the art on M12's own step.
- Fix: make [8] the M12 state of the art, with its condition (multi-speaker, silent against modal test, WER with an in-domain bigram). Keep Tóth only as the nearest phone-level number, or drop it. Say that no gap is drawn because the metric differs.

## 8. Medium: "Read in full" in the Appendix covers papers read in passages only
- Location: Appendix, both topics ("Read in full: [4], [2], [3], [7]" and "[4], [5], [9], [3], [10]").
- Evidence: extra.json verification_status.reading lists the passages read: Florescu 2010 Abstract only; Hueber 2010 Sec. 1 only; Cai 2011 Secs. 2 and 5; Tóth Secs. 1 and 3.4 with Table 1; Li 2019 and Ribeiro 2021 in table passages. Finding 1 comes directly from an unread section of [5]. The rules require a mention to be kept separate from a read.
- Fix: label the list "read (sections)" with the locations, or read [5] Sec. 2 and [9] Secs. 4–5 in full, which findings 1 and 3 need anyway.

## 9. Medium: the comparison with Hueber and Bailly 2016 omits model differences
- Location: M06 paragraph ("B1 (74.7%) is below the 77.6% of [4] ... that study does not count voicing-only confusions and uses 25 EigenLips"); Verdict sentence 3.
- Evidence: [4] Sec. 4.1.1: "400 of them were actually used for the estimation of the GMM and HMMs" and 27 for tuning. Its phone models are context-independent ("33 models x 3 states = 99"). It uses 33 phonetic classes (Sec. 3.2), anisotropic-diffusion filtering and 32x32 ROIs (Sec. 3.3). The target uses tied-state triphones (Sec. 3.2) and 34 phonemes (Sec. 3.1). The voicing rule alone can make [4]'s number higher, so in the Verdict, "scored below" reads as evidence of a weak baseline when it may be a scoring difference.
- Fix: in the Verdict, write "scored under a different rule than the 77.6% ..." or move the comparison out of the Verdict. In the M06 paragraph, add "monophone against triphone models, 33 against 34 classes".

## 10. Medium: the later state of the art for M06 omits the result that bears on the review's own point
- Location: M06 `**State of the art:**`.
- Evidence: Li et al. 2019 [7], Table 2, on the same SSC setting: DCT 6.45 and 6.58; Deep AE 7.72 and 7.37; Denoising CAE 6.24 and 6.17 (feature lengths 30 and 60). Unsupervised learned features beat DCT by at most 0.28 WER points, and plain autoencoders were worse than DCT. The SSC is one English speaker articulating silently (Cai 2011 [3] Sec. 2). The review states neither the speaker nor the silent articulation.
- Fix: add "one silently articulating English speaker" and "against 6.45% for DCT in the same system" to the state-of-the-art line. This supports the supervision confound with a read number.

## 11. Minor: process notes in the published References and .bib
- Location: References [1] ("Title, authors and pages from the paper's first page (author manuscript with IEEE pagination); DOI from Crossref.") and [4] ("DOI from Crossref."); the same notes appear in refs.json, <slug>.refs.json and the .bib note fields.
- Evidence: these notes describe how the review was made, not the work cited. The DOI for [4] is correct: 10.1016/j.csl.2015.03.005 resolves in Crossref to Hueber and Bailly, CSL 36:274–293, 2016-03. The wiki folder id doi-10.1016-j.csl.2015.09.008 does not resolve in Crossref. The review text never mentions the mismatch, which is correct; the mismatch belongs in verification_status only.
- Fix: delete "Title, authors and pages ..." and "DOI from Crossref." from all reference notes.

## 12. Minor: banned wording in published JSON
- Location: slots.json M08 note "Inherited." and M11 note "Inherited."; the M06 audit usual_approach.note "... ISCSLP 2016 study, which is not in the wiki". That note is carried from the published table components/M06/ultrasound-tongue-speech-recognition.json, where it already exists.
- Fix: replace the slot notes with content (M08: "Phone output, as in [@hueber2016]"; M11: "Audio forced alignment, manually checked (Sec. 3.1)"). For the audit, name the study instead (Liu et al. 2016, ISCSLP, [concurrent]; see finding 6) and drop "which is not in the wiki" when appending. The other text is clean: no Japanese, no model names, and no other banned strings in the md, compact, claims, row, verdict or refs.

## 13. Minor: the Appendix "several speakers" classification is inconsistent
- Location: Appendix M12 ("one speaker per model 8, several speakers 1"); audit design for Florescu "speakers_per_model: several".
- Evidence: Florescu 2010 computes scores "for each speaker" with per-speaker DTW references (Sec. 4.2.2), so each model covers one speaker, as in [4] with two speakers (classified "2 (separate models)" and counted as one per model).
- Fix: write "one speaker per model 9 of 9; studies with more than one speaker 2 ([9], [4])".

## 14. Minor: the "closed 5k bigram" condition is not in the quote
- Location: M06 `**State of the art:**`; slots.json M06 sota "5k bigram".
- Evidence: Li 2019 says only "Wall Street Journal (WSJ) language model was deployed" and refers the setting to [1] (Ji et al.). The notes entry s1 has the quote "Rate of 6.17% is obtained with DCAE, compared to the", which is truncated and contains no language-model words. "Closed" appears nowhere.
- Fix: write "WSJ language model as in Ji et al." or take the 5k bigram from the Ji/Cai source with a quote. Drop "closed".

## 15. Minor: the question about the speaker is answered by the paper
- Location: Questions for the authors, bullet 3 ("which speaker of [4] is used?").
- Evidence: the target's Sec. 3.1 says "the same database used in [10] which contains 488 sentences pronounced by a male French speaker". In [4], speaker A is the male speaker (Fig. 5 caption). The review itself already uses "the male speaker of the same 488 sentences".
- Fix: keep only the voicing-rule question.

## 16. Minor: the row key_result pairs mismatched systems
- Location: <slug>.row.json en.key_result ("80.4% phone accuracy (CNN, 2-stream HMM) vs 74.7% PCA and 84% audio ASR").
- Evidence: Table 1: the 2-stream PCA system is B2 at 73.1%; 74.7% is B1, the 1-stream system.
- Fix: "80.4% (S4, 2-stream) vs 73.1% PCA 2-stream (74.7% best PCA) and 84% audio ASR".

## 17. Minor: half of Florescu's finding is left out
- Location: M12 paragraph ("isolated-word systems trained on vocalized speech degrade on silent articulation [9]"); What the field needs next, bullet 3.
- Evidence: Florescu 2010, Abstract: "... but that training with silently articulated speech allows to recover much of this loss". This bears directly on the proposed next step (label transfer for silent data).
- Fix: add the second half of the claim and tie it to the M04/M12 next-step bullet.

---

## Checks that passed
- Every quotation from the target matches the text exactly: "only 4% lower", "a good candidate for a practical VSR system" (Sec. 4; the review capitalises the first letter), "the upper bound reachable by a VSR system" (Sec. 3.3) and "provides satisfying results" (Sec. 3.2). M13 not reported is defensible because the practicality claim comes with no timing.
- Numbers: Table 1 values 84 / 74.7 / 73.1 / 77.8 / 79.9 / 75.8 / 80.4; differences 3.1, 6.8, 0.5 and 3.6; relative error cuts of 12% and 25%; D = 30 and the 80% variance rule; the 34-unit fusion layer; 8-fold cross-validation; insertion penalty and stream weights tuned on the training set (0.7/0.3). In [4]: 77.6 for male speaker A with no priors, 2Δ = 1.8, 25 EigenLips, the voicing rule, 488 sentences in 8 subsets of 61, 27 tuning sentences, and 59.3 against 44.3. Cai 2011: "about 5%". Li: 6.17. Tóth: 28.4 test.
- The authors' own caveats are credited correctly: S4 against S2 within the interval (Sec. 4 item 2, Sec. 5), and no claim that the architecture is optimal.
- The Noda 2014 precedent is correct: CNN with phoneme labels from audio forced alignment, outputs used as features for a GMM-HMM in isolated-word recognition; the target cites it as [15] (Sec. 1).
- DOIs checked in Crossref: 10.1109/ICASSP.2017.7952701; 10.21437/Interspeech.2014-293; 10.21437/Interspeech.2011-410; 10.1016/j.csl.2015.03.005; 10.1016/j.specom.2009.11.004; 10.21437/Interspeech.2016-385; 10.21437/Interspeech.2021-23 (resolves; Crossref search returns it); 10.21437/Interspeech.2010-195; 10.21437/Interspeech.2018-1078. All are correct.
- Spread: no run count is invented. The review says that no spread over folds or training runs is given.
- Body length: 6,987 characters by check_review.py, within the 7,000 limit.
