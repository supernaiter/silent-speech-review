Evaluator: a language model separate from the writer

# Evaluation: arxiv-2401.09802 (Kim et al., Efficient Training for Multilingual VSR, MM '24)

Version check: the source text is arXiv v2 (18 Jul 2024). I compared it with arXiv v1 (18 Jan 2024). Tables 3, 5 and 7 and the text on 5 and 8 epochs are the same in both. The only difference is that v1's Table 7 leaves the language-specific hours blank, while v2 gives them (384, 152, 331, 420). The standing is therefore not affected by the version.

What holds up:
- The mTEDx standing against Ma et al. 2022 is correct. The values 56.3 / 57.4 / 66.2 / 61.5 are the best of ten runs; the ten-run means are 56.6±0.3, 57.9±0.7, 67.0±0.6 and 62.1±0.6 (Tables S12-S16). Ma et al. decode with per-language external language models (Supplementary S5); the target uses none.
- Yeo et al. (arXiv 2309.08535, Sep 2023) is correctly labelled [concurrent]: it is within six months of 2024-01. Its values (45.71, 51.8, 58.30, 47.89) match.
- The epoch arithmetic is correct. Fine-tuning for 5 epochs takes 34.9 h (Sec. 4.3.2), while Sec. 4.2 and Table 11 use 8 epochs. 34.9/5×8 = 55.8 h, and 6.6 + 55.8 = 62.4 h, which is more than the 52.5 h baseline.
- Auto-AVSR's paper reports 19.1% at 3,448 h (Table 4 and Sec. 4.3). The value 20.5% does not appear anywhere in that paper.
- All eight DOIs match their titles, venues and pages, and all seven arXiv ids match their titles.
- No banned words appear in the body, and the body is within the length limit.

## Findings

1. **Major. English standing: the direction word is wrong and the decoding conditions do not match.**
   - Text: Verdict, "on LRS3 English its 24.4% stayed below Auto-AVSR's 19.1%". Also, under "Comparison table": "Table 7 lists Auto-AVSR at 20.5%; its paper reports 19.1% with the same 3,448 hours".
   - Evidence: a WER of 24.4% is worse than 19.1%, so "below" reads backwards. Auto-AVSR's visual-only models "are incorporated with a transformer-based language model" (Auto-AVSR Sec. 3, data paragraph). The target decodes with no language model (Sec. 4.2). The 19.1% figure therefore uses an external language model and the 24.4% figure does not. A no-language-model Auto-AVSR figure is the likely source of the 20.5%. The review's own accusation also leaves the language-model condition out.
   - Fix: write "trailed Auto-AVSR's 19.1% (with an external language model; the target uses none)". In the claims section, say that the paper's 19.1% includes a language model and that the 20.5% in Table 7 does not appear in Auto-AVSR's paper. Keep the question to the authors.

2. **Major. M06: a keyword count is presented as a design count, and the `standard` verdict is not justified under the rule the review applies.**
   - Text: "continuous visual input ... in 545 of 545 earlier studies with lip-reading wording (Appendix)".
   - Evidence: the audit's usual approach has tier "pattern match", n = 545 and population = 545. These 545 are all prior keyword-matched studies. They were never classified as continuous-input decoders, and some are not decoders at all. Rule 2 requires design counts, not keyword hits. The same audit reports design_prior = 0. Under SKILL step 4 rule (a), an absence of the design in prior work gives `ahead` by design, and a cross-modal precedent can block that only if it is named and read. The review gives `standard` without naming any read precedent. "The paper presents the unit input as a transfer of audio-unit practice (Sec. 2.2)" cites the target, not a deciding prior. In addition, the audit lists VSP-LLM (Feb 2024, concurrent) as read with role "prior".
   - Fix:
     - Write the usual approach as "keyword-matched lip-reading studies" with no design claim, or classify a sample and report it with a denominator.
     - State the basis for `standard` explicitly: name and read an earlier discretized-unit-input recognizer from audio. Examples are the audio-unit work the target cites in Sec. 2.2 ([41]; [34], whose unit-to-unit translation it follows), or vq-wav2vec (2019) feeding discrete units to a recognizer. Say that the setting counts precedents from any signal.
     - If that precedent cannot be supported, the rule gives `ahead` by design, with the small single-run gain (0.5 to 2.4 points) stated as a separate finding.
     - Change the VSP-LLM audit role to concurrent.

3. **Minor. The framing of the Ma et al. comparison works against the review's own standing.**
   - Text: under "Where the claims outrun the evidence": "Ma et al. rows are best-of-ten with a language model."
   - Evidence: both run selection and the language model favour the prior work. The target's lead (8.0 to 14.6 points<!--calc-->) is far beyond Ma et al.'s best-to-mean gap of at most 0.8 points. This point therefore strengthens the "new best" standing rather than exposing an overreach. The real confound is data (5,512 h of multilingual pre-training and 384 against 87 Spanish hours), and the review already makes that point.
   - Fix: move this sentence into the standing basis, as "the comparison is conservative on run selection and language model, not on data". Remove it from the overreach list.

4. **Minor. The Yeo et al. comparison is selective, and an inference is stated as fact.**
   - Text: Verdict, "Most of the lead over earlier work comes from more labelled hours and the multilingual encoder: the [concurrent] per-language models of Yeo et al. ... sit within 0.6 points of the paper's no-unit ablation in Spanish and Italian".
   - Evidence: in French the no-unit ablation is 56.2 against Yeo's 58.3, which is 2.1 better. In Portuguese it is 51.1 against 47.9, which is 3.2 worse (Tables 5 and 7)<!--calc-->. The decomposition into causes is an inference.
   - Fix: give all four differences and word the conclusion as an inference, for example "points to more labelled hours and the multilingual encoder".

5. **Minor. The quote about curriculum learning reverses its meaning.**
   - Text: "Removing it 'dramatically decreases' WER (Sec. 4.3.4)".
   - Evidence: the paper says "the performance dramatically decreases and even shows worse performances than the without pre-training method in some languages". A decrease in WER would be an improvement. The authors also qualify their claim with "in some languages": the ablation is worse in English, Spanish and Italian (Table 5). The review's French and Portuguese observation therefore does not contradict the authors.
   - Fix: write "Removing it 'dramatically decreases' performance, the authors write". Keep the 0.0 to 3.6 point range as the overstatement, and drop the "yet French and Portuguese beat" contrast or note that the authors already restrict their claim.

6. **Minor. The review quotes the qualified 10-times claim instead of the unqualified ones.**
   - Text: "The 'about 10 times' speed-up (Sec. 1) is per pre-training epoch".
   - Evidence: the contribution bullet in Sec. 1 already limits the claim: "accelerate the pre-training time by about 10 times". The claims that outrun the evidence are "we can boost the training more than 10 times faster than the standard VSR training" (Sec. 1), "expedite training by a factor of about 12 compared to previous VSR training methods" and "we can greatly boost training time even if considering both the pre-training and finetuning stages" (Sec. 4.3.2).
   - Fix: quote these sentences, and credit the bullet's qualifier to the authors.

7. **Minor. The authors' novelty claim is not credited to them, and the review points to a weaker location for the overclaim.**
   - Text: "The shared model is the first at sentence level among the 16 earlier multilingual studies (Appendix)" and "The conclusion drops the sentence-level qualifier (Sec. 5)".
   - Evidence: the authors make the first-at-sentence-level claim themselves: "To the best of our knowledge, this is the first work exploring sentence-level multilingual VSR with a single trained model" (Sec. 1). The unqualified overclaim is in the Table 6 caption and Sec. 4.3.5: "there is no prior work that can perform multilingual VSR with a single model". Luo et al. 2020 contradicts that statement.
   - Fix: credit the Sec. 1 claim to the authors and present the review's count as confirming it. Cite the Table 6 caption and Sec. 4.3.5 as the place where the qualifier is dropped.

8. **Minor. Luo et al.'s figures are the plain baseline, not their best shared model.**
   - Text: "81.03% and 44.58% accuracy, Table 3".
   - Evidence: in Luo et al. Table 3, 81.03% and 44.58% are TM-ML, the plain shared baseline. Their best shared model, SBL-All-Flag, reaches 87.32% and 56.85% (Table 4).
   - Fix: report 87.32% and 56.85% (Table 4), or label the quoted values as the baseline.

9. **Minor. A concurrent comparator in the target's own Table 7 is missing.**
   - Evidence: Kim et al., ICCV 2023 (arXiv 2308.09311, Aug 2023, [concurrent], same group) reports per-language mTEDx WER of 56.9 / 59.7 / 64.9 / 58.6. The standing does not change, but the review never names this work.
   - Fix: add one clause labelled [concurrent].

10. **Minor. Standard deviations are called a spread.**
    - Text: "Ma et al.'s ten-run spread on these tests is 0.3 to 0.7 points".
    - Evidence: 0.3 to 0.7 are standard deviations (Tables S12-S16).
    - Fix: write "standard deviation 0.3 to 0.7 points over ten runs".

11. **Minor. The M03 state-of-the-art line leaves out Italian.**
    - Text: "(2023; 45.7% Spanish, 58.3% French, 47.9% Portuguese)", followed by differences for all four languages.
    - Fix: add "51.8% Italian". The table cell should also list all four values or none.

12. **Minor. The "today" claim has no support in the Appendix, and a JSON field contains a process note.**
    - Text: "no later visual-only mTEDx result in the population is lower (Appendix)". In the JSON `open_items`: "MultiVSR ... has no source text in the collection, so its mTEDx results, if any, are not compared".
    - Evidence: the M03 Appendix entry has no line on later visual-only mTEDx results, and "in the population" is pipeline wording. I checked the later papers in the collection that mention mTEDx or MuAViC: XLAVS-R, Burchi et al. 2024, ViSpeR, Whisper-Flamingo, mWhisper-Flamingo, Zero-AVSR and MoHAVE. They report audio-visual results or results on other test sets. None reports a lower visual-only mTEDx WER, so the claim holds.
    - Fix: add a one-line later-results search to the Appendix and write "no later visual-only mTEDx result is lower (Appendix)". Remove the process note from `open_items` and `extra.json`, or rewrite it as a plain open item.

13. **Minor. The scope of the English comparison is unstated.**
    - Evidence: at the time, the best earlier LRS3 visual-only result was 17.0% (ViT3D-CM, 90,000 h of non-public data, as cited in Auto-AVSR Sec. 4.3). Auto-AVSR's 19.1% is the best result on public data. Reference 3's note says this, but the Verdict does not.
    - Fix: write "against the best public-data result, Auto-AVSR's 19.1%".

Count: 13 findings (2 major, 11 minor).
