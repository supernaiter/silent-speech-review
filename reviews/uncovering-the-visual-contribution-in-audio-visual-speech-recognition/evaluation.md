# Evaluator: a language model separate from the writer

Review evaluated: "Uncovering the Visual Contribution in Audio-Visual Speech Recognition" (Lin and Harte, ICASSP 2025, doi:10.1109/ICASSP49660.2025.10888423; arXiv:2412.17129, first public 2024-12). Date of evaluation: 2026-12-06.

Summary: 0 high, 11 medium, 9 low. Total 20 findings.

What checks out (no action needed):
- Window and population: prior before 2024-06, [concurrent] 2024-06 to 2025-06, [later] after; 161 + 31 + 57 + 8 = 257. The bins and the stated-SNR and run-variability counts reconcile exactly with the published modality-attention review over the same 257 studies (stated SNR 131 and run variability 25 after that review's 2018-05 cut-off, in both).
- The reused M12 topic table is append-only on top of the current main branch: every published key (including tally, ledger_tally, read_fulltext, candidates, used_by and all earlier per-review entries) is unchanged; only five keys ending in this review's slug, 11 read_fulltext entries and one used_by entry were added.
- Target numbers: effective SNR gains 3.7 / 6.1 / 4.0 dB (LRS2) and 2.5 / 4.4 / 2.3 dB (LRS3) (§IV.A, Fig. 1); AV WER at 0 dB pink noise 3.5 / 15.6 / 13.0 (Table I); 818 h against 3,448 h (§II.B); 2,276 / 1,697 / 593 words (§VI.A); 14 correlations in Table II; 58%, 73%, about 70% and 65% relative increases (§V.B); the occlusion begins at the forced-aligned word start and covers the initial or middle third (§V.A); the 400 ms visual lead (§II.A.2). The point differences (2.6, 2.4, 9.0, 11.4) and the roughly 2% variance figure for −0.151 are correct.
- Potamianos et al. 2001: about 6 dB for machines and humans at a 10 dB audio-only reference, "such gains signiﬁcantly diverge at other SNRs" (Abstract), fourteen listeners (Sec. 4). Makkook 2007: reference at 10 dB on isolated-word classification, about 10 dB and 16 dB gains (Sec. 6.6.2).
- Sterpu et al. 2020 (TASLP): the abstract states "the cause of initially seeing no improvement over audio-only speech recognition on the more challenging LRS2" and that WLAS "is affected by the same problem"; learnt asynchronies "between 20ms audio lead to 80ms video lead" (Sec. V). The target's reference list does not contain this paper.
- Krason et al.: "words that are used more frequently and acquired earlier in life also predict MaFI scores" (Discussion).
- Jain and Harte 2026: 2,189 MaFI words, mean |ρ| 0.35 against 0.22 (Sec. 4.2), split-half ceiling 0.74 (Sec. 6). The work is labelled [later] wherever it is cited.
- All seven DOIs resolve to the stated titles, authors and pages. No banned process wording, model names or CJK characters appear in the review, JSON fields, plan, reference notes or appended table entries. Body about 6,770 characters with the table, so any added text must be offset by cuts.
- M07 not reported (no decoder or LM stated for any system) alongside M12 standard is a reasonable pair of verdicts. Standard rather than ahead is the right call for M12, because the masks and the MaFI analysis have no repetition across corpora or runs.

---

## 1. Decoder of AVEC stated as fact although M07 is "not reported" (medium)
- Location: Where the claims outrun the evidence, bullet 1; reference note for [9].
- Evidence: The bullet says AVEC "differs in data (§II.B) and decoder, with 6-gram beam search and Transformer rescoring [9]". The 6-gram and Transformer rescoring come from AVEC's own paper (Sec. 3.2). The target never says which decoding or LM it used for any system, and the review itself rates M07 "not reported". The only decoder difference the target states is "A VEC is a non-autoregressive method with CTC loss only" (§II.B.2).
- Fix: "AVEC also differs in data (§II.B) and in decoding (CTC only, §II.B.2); its own paper decodes with a 6-gram LM and Transformer rescoring [9], and the target does not say whether either was used (M07)."

## 2. The paper's own contradiction about the "lowest" gain is not named (medium)
- Location: Verdict sentence 3; Where the claims outrun the evidence, bullet 2.
- Evidence: §IV.A says Auto-AVSR "has the lowest effective SNR gain of 3.7 dB on LRS2 and 2.5 dB on LRS3". The next sentence says AV-RelScore has "the lowest of 2.3 dB on LRS3". §VII then generalises: "the system with the best WER had the lowest effective SNR gain". On LRS3 this is false by the paper's own Fig. 1 values. The review gives the 0.3 / 0.2 dB swap as an inference but does not point to the inconsistent sentences. Those sentences are the strongest evidence against the abstract's claim.
- Fix: In bullet 2, quote both §IV.A sentences and the §VII sentence, and say that the conclusion contradicts the LRS3 values.

## 3. AV Align: the target cites the original paper as a success, and Sterpu et al. 2018 is missing from the recall statement (medium)
- Location: M12 *Masks* paragraph ("the paper cites neither"); Appendix ("Same-group prior AVSR decoders: 3", "Known-item recall 1.0 (7 of 7 AVSR works cited by the target)").
- Evidence: The target's reference [6] is Sterpu, Saam and Harte, "Attention-based audio-visual fusion for robust automatic speech recognition" (ICMI 2018). That paper introduced AV Align, and the target cites it among works showing "improved performance compared to audio-only systems" (§I). The same group's 2020 TASLP paper found that AV Align initially gave no gain on LRS2. The target therefore cites the system as evidence of visual benefit while leaving out the group's own later finding that it did not use video. The 2018 paper is not among the ledger studies, so the target cites 8 AVSR works, not 7. The rules say a cited prior that is missing from the ledger must be named, and here it is not. The same-group prior count should be 4.
- Fix: Name Sterpu et al. 2018 (labelled as cited by the target), change "the paper cites neither" to "the paper cites the 2018 AV Align paper as an audio-visual gain (§I, [6]) but not the 2020 finding that it gained nothing on LRS2", and give the recall as 7 of 8, with the missing work named.

## 4. The effective SNR gain is older than 2001 (medium)
- Location: Verdict sentence 2 ("the gain is the 2001 measure"); M12 *Gain*.
- Evidence: Potamianos et al. 2001 write (Introduction) that "effective SNR gains have been reported to be 16 dB for word recognition, in [8], and 11 dB for white noise and sentences of limited syntactical variety, in [16]". Their [8] is Sumby and Pollack 1954 and their [16] is Summerfield et al. The target itself describes the dB difference between audio-only and audio-visual SRTs from MacLeod and Summerfield 1987 (§II.A.1, its [3]). 2001 is when the measure was first applied to machine AVSR, not when it was introduced.
- Fix: "the dB-shift measure of human audiovisual benefit (Sumby and Pollack 1954; MacLeod and Summerfield 1987, cited in §II.A.1), applied to AVSR in 2001 [2]".

## 5. Potamianos et al. 2003 understated (medium)
- Location: M12 *Gain* ("multi-stream HMMs reached 7.5 dB [3]"); reference note [3].
- Evidence: Sec. 5.4 gives 7.5 dB for the jointly trained two-stream HMM, then "Further improvements (9 dB)" for the three-stream hybrid, and "approximately a 10 dB SNR gain" for a jointly trained product HMM. "Reached 7.5 dB" reads as the maximum, but the multi-stream maximum is 9 dB and the best gain reported is about 10 dB.
- Fix: "two-stream HMMs reached 7.5 dB, three-stream hybrids 9 dB and product HMMs about 10 dB [3]".

## 6. The starting-point confound uses the wrong baseline (medium)
- Location: Verdict sentence 4.
- Evidence: Each gain is measured from the system's audio-only WER at 0 dB (§IV, Fig. 1), but the sentence gives audio-visual WER without occlusion (Table I: 15.6 against 3.5). Audio-visual WER is the result being measured, not the starting point. The claim that a weaker audio-only model leaves more room for a dB shift is the reviewer's reasoning, not a reported result.
- Fix: Give the audio-only WERs at 0 dB as read from Fig. 1 (marked as figure values), or keep Table I as a measure of overall strength and mark the confound "(inference)".

## 7. AV-RelScore was trained with lip occlusion; this confounds the occlusion test (medium)
- Location: M12 *Masks*; Where the claims outrun the evidence.
- Evidence: The target notes that AV-RelScore "introduced audio-visual corruption modelling, including lip occlusions" (§II.B.3). Hong et al. occlude random chunks of the lip stream during training. Of the three systems, only AV-RelScore saw occluded lips in training, so its even 65% response at both positions (§V.B) and its comparison with the other two partly measure robustness to occlusion learnt in training, not where visual information is used. Inpainted frames are also outside the training data for Auto-AVSR and AVEC. The review cites [6] only as earlier random-chunk testing.
- Fix: Add one clause to *Masks*: "AV-RelScore alone was trained on occluded lips (§II.B.3, [6]), so its flat response is not comparable with the other two."

## 8. Authors' own caveats are presented as the review's findings (medium)
- Location: Verdict sentence 4; M12 *MaFI*; M12 *Gain*.
- Evidence:
  - The authors themselves attribute Auto-AVSR's lower WER to data: "likely due to its notably larger training dataset" (§IV.A).
  - They flag the small overlap: "It is important to note that ... only 593 words overlapping" (§VI.A).
  - They control frequency partly: "IWERs tend to be either 1 or 0 for low-frequency words, so our analysis focuses on words that occur more than six times" (§VI.A).
  - They state a 10 dB result: "none reached this level of effective SNR gain when compared at 10 dB" (§IV.A).

  The review does not credit any of these before criticising. The frequency confound in particular should say that a frequency filter exists, even though no covariate is used.
- Fix: Add short credits, for example "the authors note the data difference (§IV.A) but not its effect on the gain", "the authors flag the 593-word overlap", and "the more-than-six filter removes rare words but does not control frequency".

## 9. The state-of-the-art line leaves out the conditions that decide the result and overstates who scored the humans (medium)
- Location: M12 **State of the art**; table cell for M12.
- Evidence: Jain and Harte compare video-only models (Auto-AVSR Large and Small, AV-HuBERT, VSP-LLM, released weights) on isolated-word MaFI clips, which are outside the LRS3 training domain. They use Spearman correlation and define training frequency as log LRS3 counts (Secs. 2–4). The human responses come from the MaFI study's 410 participants (Sec. 2.1), not from new listening tests. "The same group scored human lipreaders" implies the group collected human data. The line does not say video-only, isolated words, out of domain, or Spearman (the target uses Pearson), so a reader may compare it with the target's AV results as if like for like.
- Fix: "[later] the same group compared four video-only models with the MaFI participants' responses on 2,189 isolated words (out of domain, Spearman): LRS3 training frequency predicts model WER better than MaFI (mean |ρ| 0.35 against 0.22); human split-half ceiling 0.74 [5]."

## 10. Precedents are counted in AVSR only while the state of the art comes from VSR; a prior same-item human–machine lipreading comparison exists (medium)
- Location: M12 **Usual approach** and **State of the art**; Appendix.
- Evidence: The rules ask for one setting boundary across a slot, or an explicit reason for a narrower one. Word-level visual informativeness and human comparison are counted only among AVSR decoders (0 prior), but the state of the art is a VSR study outside that population. In the VSR setting, Fernandez-Lopez, Martinez and Sukno 2017 (arXiv:1704.08028, among the ledger studies) compared 24 human lipreaders with an automatic visual-only system on the same database. They concluded that the gap "might be more related to the use of context than to the ability to interpret mouth appearance" (Abstract). That is the same conclusion as [5], reached nine years earlier. "Same-item human comparison" is therefore not new in 2026, and the review does not say why the boundary stops at AVSR.
- Fix: Either justify the AVSR-only boundary in the Appendix in one sentence, or count VSR priors for the human-comparison and word-informativeness designs and cite the 2017 study as prior [VSR].

## 11. The published table entry labels its usual-approach design wrongly (medium)
- Location: Appended topic-table entry for the usual approach, the extra JSON usual-approach field.
- Evidence: The design is given as "audio-visual against audio-only error at stated SNRs (mention count)" with n = 125. But 125 is the audio-only comparison count, and only 79 prior studies match stated SNRs. The review text correctly separates the two. Because this entry is published, the label must match its count.
- Fix: "audio-visual against audio-only error (mention count); stated SNRs 79; effective SNR gain 2".

## 12. "0 recognisers" among the 30 word-mask hits is inaccurate as worded; no recall sample backs the absence (low)
- Location: Appendix, "Across all ledger studies: mask inside each word 30 hits, 0 recognisers"; audit read outcome "(neuroimaging and perception methods)".
- Evidence: Across the ledger, the hits for this design include recognisers that mask only in training (for example AV-HuBERT, arXiv:2201.02184), video-to-speech systems, lip and tongue segmentation and EEG decoding, not only neuroimaging and perception. A wider search for occlusion near "each word", "word boundary" or "word onset" finds no prior test-time word-position mask, so the absence holds. But the wording is wrong, and the recall sample that the absence rule requires is not reported.
- Fix: "30 hits, none a test-time mask inside each word (training-time masks, segmentation masks, neuroimaging and perception methods)", and report a recall sample or the wider search.

## 13. The MaFI study count does not reconcile with its itemisation (low)
- Location: Appendix ("MaFI 6 studies"); audit read outcome.
- Evidence: The itemisation names three kinds (the norms, one perception study, the [later] VSR study). The ledger holds, as distinct studies, the norms, the target, the VSR study and two perception or computational studies (an eLife study and an audiovisual-benefit preprint). Neither 6 nor the "one perception study" matches.
- Fix: Give the unique-study count and name what each is.

## 14. "400 ms in the paper's own example" (low)
- Location: Where the claims outrun the evidence, bullet 3.
- Evidence: The 'drive' example and its 400 ms lead come from Karas et al. (target's [11]), which the target reports in §II.A.2. The writer's own notes record it as "The paper cites a 400 ms visual head start".
- Fix: "400 ms in the example the paper takes from Karas et al. (§II.A.2)".

## 15. "WLAS" in Sterpu et al. is a reimplementation (low)
- Location: M12 *Masks* ("AV Align and WLAS initially gained nothing from video on LRS2").
- Evidence: Sec. IV-H trains WLAS without its auxiliary pre-training and curriculum, "we denote the network by AV Cat instead of WLAS", and reports that it "performs just slightly worse than the audio system".
- Fix: "AV Align and a WLAS-style concatenation model".

## 16. Two different frequency measures are treated as one (low)
- Location: M12 *MaFI* ("MaFI is itself predicted by word frequency [8], the stronger predictor of VSR errors [5]").
- Evidence: Krason et al. use general lexical log-frequency. Jain and Harte use log occurrence counts in the LRS3 training corpus (Sec. 4.2). The two are related, but neither paper shows that the same variable does both jobs.
- Fix: "by lexical frequency [8]; training-corpus frequency is the stronger predictor of VSR errors [5] [later]".

## 17. Krason et al.'s counterpoint is left out (low)
- Location: M12 *MaFI*.
- Evidence: The same paper reports that phoneme and viseme features "contribute to the visual informativeness of words beyond these lexical variables" (Results, Part 1). Without this, the review implies that MaFI may stand in for frequency alone.
- Fix: Add "though MaFI carries variance beyond lexical factors [8]" (about 50 characters).

## 18. Run variability is used as a criticism without saying why the verdict is not "behind" (low)
- Location: M12 closing verdict line.
- Evidence: "13 of 161 prior decoders report the run variability this paper omits" is a mention count that includes significance-test wording. The best of these, Sterpu et al. 2020, was read (five repeats with 95% confidence intervals). The text does not say that the "behind" rule was considered and rejected because this is not typical of the field. The released-checkpoint design also makes bootstrap intervals over test items, not seeds, the relevant spread.
- Fix: "13 of 161 (pattern match) report run variability, too few to be typical of the field, so not behind; bootstrap intervals over test items were available to the authors."

## 19. Quotes are not exact in case (low)
- Location: Verdict ("Low WER does not guarantee high SNR gains"); bullet 3 ("A mismatch with human speech perception").
- Evidence: The source reads "low WER does not guarantee high SNR gains" (Abstract) and "a mismatch with human speech perception" (§VII).
- Fix: Use lower case inside the quotation marks, or write "[L]ow" and "[A]".

## 20. Typography in published strings (low)
- Location: M12 *Gain* quote; reference 5 title.
- Evidence: The quote keeps the PDF ligature character in "signiﬁcantly". Reference 5 ends "Lipreaders?." with a doubled terminal mark.
- Fix: Write "significantly" with plain letters, and drop the period after the question mark in the title.
