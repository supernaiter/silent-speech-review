Evaluator: a language model separate from the writer

Evaluation of the review of Zhang & Liu, "Subject Disentanglement Neural Network for Speech Envelope Reconstruction from EEG" (wiki pid arxiv-2501.08693-sdnnet). Date: 2026-12-11.

Sources checked: the target's arXiv v1 PDF in the wiki (text, plus pages 3-4 rendered at 200 dpi so Figs. 2-4 and Table I could be read directly); the wiki text of Wu et al. 2024 (arxiv-2403.16071, Secs. 2.3-2.4, Table 3), Bollens et al. 2025 (scirep-13646-eegcontrast, Results/Regression), Niu et al. 2024 (isca-niu24c_interspeech), the ADT-network paper (doi-10.1177-23312165241282872) and FESDE (arxiv-2406.08644); Crossref records for the target, Bollens (journal version and Research Square preprint), Wand 2017, Niu 2024, Ciccarelli 2019 and VLAAI; arXiv API dates for 2403.16071, 2406.08644, 2501.08693, 2507.07526, 1708.01565 and 2105.09652. I also read the work-dir audits, notes.json, slots.json, verdict.json, extra.json, the plan and linkedin.txt.

What holds up after checking:
- Every figure value I checked matches the plots: Fig. 2 means VLAAI ≈0.142 and MLA-Codec ≈0.155, with every distribution starting at 0.10; Fig. 3 MLA-Codec(I) runs from ≈0.101 to 0.199 (mean ≈0.155) and MLA-Codec(C) from ≈0.081 to 0.125 (mean ≈0.106), and the axis goes down to about 0.07; Fig. 4 SDN-Net median ≈0.169 and MLA-Codec whiskers 0.100-0.200 with median ≈0.157; Table I has 99.8 / 97.2 / 0.26. The arithmetic marked <!--calc--> is right: 9%, 8%, 32%, 35% and "about half" (+48%).
- The M12 claim holds. Fig. 4's MLA-Codec box (whiskers 0.100-0.200, median ≈0.157) matches the inner-subject violin in Fig. 3 (0.101-0.199, mean ≈0.155) and does not match the cross-subject violin (0.081-0.125). The M12 section undoes a named conclusion (the cross-subject claim of §IV), so it meets rule 10.
- The "no shared measure" standing is defensible. The paper gives no envelope number in text or tables, does not state its split or subject counts, and does not cite its "Auditory EEG Decoding Dataset". The 0.1895/0.0976 and 0.1992/0.1301 values match Bollens et al. word for word.
- The first-public month of 2024-12 is right. Crossref gives issued/published-print 2024-12-03 (the conference ran 3-6 Dec 2024 in Lisbon), the Xplore record was created 2025-01-10, and arXiv v1 is dated 2025-01-15. With this date the labels of the cited works are right: Wu (arXiv 2024-03-24) is prior; Bollens (Research Square 2024-10-04) and Niu (Interspeech, 2024-09) are concurrent; VLAAI (bioRxiv 2022-09) is prior.
- The Wu et al. precedent holds in substance. Wu's §2.4 has the identity module trained, then frozen, then MI estimators trained with vCLUB (§2.3, citing Cheng et al. 2020). The target uses CLUB [14] the same way with a frozen pre-trained classifier and does not cite Wu.
- Format: English only; no pipeline words before the Appendix; the body is about 6,700 characters with citation links collapsed; `short` has no slot codes.

## Findings

1. **Major — the M06 population leaves out known earlier network envelope decoders, so the stated "usual approach" is wrong.**
   Text at fault: "All 4 earlier neural-network envelope decoders are convolutional [7], [8]; none down-samples and up-samples in an encoder-decoder (Appendix)." The table cell "Convolutional, no encoder-decoder (of 4) (4)" and the Verdict's "the plain convolutional stacks of all 4 earlier network envelope decoders" say the same.
   Evidence: the review uses the ICASSP 2023 challenge winners (0.1895 / 0.0976) as its prior best, yet that winning envelope regressor is not among the 4. The ADT-network paper (Trends in Hearing 2024, in the wiki) names it: "Happyquokka ... the winner of the Auditory EEG Challenge 2023 ... preconvolution techniques alongside a series of stacked transformers". That is a transformer, not a plain convolutional stack (Piao et al., ICASSP 2023). Three more known priors are missing:
   - Thornton et al. 2022, cited by the target as [2]: fully connected and convolutional deep envelope decoders.
   - Xu et al. 2022 ADD-transformer, which the target uses as an envelope baseline ([15]).
   - de Taillez et al. 2017: a fully connected envelope network.
   The lessons say known studies are not dropped for lack of source text. The Appendix lists Thornton, Xu and Monesi as "absent from the collection" but leaves them out of the denominator.
   Fix:
   - Recount the M06 prior population. Include the 2023 challenge regression entries (at least HappyQuokka) and the target-cited decoders, counted as having no source text where needed.
   - Restate the usual approach with the new denominator, for example "convolutional or transformer regressors (n of N)".
   - Re-check "0 of N encoder-decoder with pooling and up-sampling" against the enlarged set before keeping it.
   - Make the Verdict sentence agree with the new counts.

2. **Major — the M03 inclusion rule contradicts the M03 count, and the Verdict's "5 of 12" reads as a field-wide rate.**
   Text at fault: "Of 12 earlier non-acoustic speech decoders, 7 pool speakers without removing identity and 5 remove it". The table has "No identity removal (of 12) (7)", and the Verdict has "5 of 12 earlier non-acoustic speech decoders remove identity (Appendix)".
   Evidence: the Appendix and plan define the population as decoders "whose signal encoder is trained against a speaker, subject or session classifier, including a mutual-information penalty or a variational identity split". Under that rule every included study removes identity, so 7 of 12 cannot be "no removal". The 12 are really studies selected by identity-related keywords (18 keyword matches). Presenting them as "12 earlier non-acoustic speech decoders" suggests that about 40% of the field removes identity<!--calc-->, which these keyword matches cannot support.
   Fix: rewrite the inclusion rule to describe the real population, for example "non-acoustic speech decoders that train on several speakers and address speaker or subject identity (keyword-selected)". Name that population in the text: "Of 12 earlier non-acoustic decoders that address speaker identity, 5 remove it ...". Alternatively, drop the share and keep "one earlier study (Wu et al.) uses the same freeze-then-vCLUB scheme".

3. **Major — the M03 state-of-the-art cell and line use a different task.**
   Text at fault: the table cell "10.21% WER GRID unseen speakers, 2024 [[3]]" and "**State of the art:** In 2024, the MI penalty lowered word error rate on GRID unseen speakers from 11.13% to 10.21%".
   Evidence: rule 4 and the SKILL frequent-errors list say a state-of-the-art cell is a result on the same task and condition, otherwise "–". GRID lip-reading WER is not EEG envelope regression.
   Fix: set the M03 `sota` to "–". In the prose, present Wu et al.'s ablation as the closest precedent, not as the state of the art. If a state-of-the-art line is kept, use an envelope-regression result on unseen subjects (for example 0.1301 [2], as in M12).

4. **Major — the authors of reference [6] are wrong.**
   Text at fault: "Niu, Z., Chen, J., Wu, X. 'Auditory Spatial Attention Detection Based on Feature Disentanglement and Brain Connectivity-Informed Graph Neural Networks.' Interspeech 2024" (the same in the .bib `niu2024` and refs.json).
   Evidence: the paper's first page and Crossref for 10.21437/Interspeech.2024-1940 both give Yixiang Niu, Ning Chen, Hongqing Zhu, Zhiying Zhu, Guangqiang Li and Yibo Chen (East China University of Science and Technology), pp. 887-891.
   Fix: correct the authors in refs.json and regenerate the .bib, .md and JSON.

5. **Minor — Wu et al.'s ablation and recipe are slightly over-attributed.**
   Text at fault: "the MI penalty lowered word error rate on GRID unseen speakers from 11.13% to 10.21%"; "a frozen, pre-trained identity classifier plus a vCLUB mutual-information penalty is the recipe Wu et al. used ... nine months earlier".
   Evidence:
   - Wu's Table 3 row "w/o MI" removes both MI terms: the vCLUB minimisation and the JSD maximisation (§2.3, Eq. 12, "L_MI = L_minMI + L_maxMI").
   - Wu's Stage I trains the identity module jointly with the VSR module ("multi-task learning manner"); it is not pre-trained separately.
   - Wu penalises MI between latent content and identity features. SDN-Net penalises the reconstructed envelope against a separately pre-trained EEG classifier (§II-C).
   - arXiv 2024-03-24 to 2024-12-03 is about eight months, not nine.
   Fix: write "removing both MI terms (vCLUB minimisation and JSD maximisation) raised unseen-speaker WER from 10.21% to 11.13%". Write "the same freeze-then-vCLUB scheme" rather than "the recipe", add one clause on where the penalty is applied, and change "nine months" to "eight months".

6. **Minor — the window boundary matters for an unnamed work.**
   Text at fault: the Appendix line "Prior = before 2024-06; [concurrent] 2024-06 to 2025-06".
   Evidence: the date is right (see above), but the boundary decides a relevant design. FESDE (arXiv 2406.08644, 2024-06-12) pairs an EEG encoder with a HiFi-GAN up-sampling speech decoder. It is [concurrent] under 2024-12-03 and would be prior under the Xplore date of 2025-01-10. DMF2Mel (2507.07526, 2025-07-10) flips between [later] and [concurrent] in the same way.
   Fix: add the basis of the date to the Appendix: "BIBM 2024, presented 3-6 December 2024; Xplore 2025-01-10; arXiv 2025-01-15". Name FESDE as a [concurrent] EEG encoder-decoder with up-sampling, so the M06 design claim does not depend on the boundary.

7. **Minor — the author line does not match the cited version.**
   Text at fault: "Zhang L, Liu J. 2024 IEEE International Conference on Bioinformatics and Biomedicine (BIBM) ... doi:10.1109/BIBM62325.2024.10821973". linkedin.txt has "SDN-Net (Zhang and Liu, BIBM 2024)".
   Evidence: Crossref for the BIBM DOI lists Li Zhang, Jiyao Liu and Lei Xie. Reference 1 notes this, but the header and LinkedIn text credit the BIBM paper to two authors.
   Fix: write "Zhang L, Liu J, Xie L (BIBM 2024; arXiv v1 lists Zhang and Liu)". In LinkedIn, write "Zhang et al., BIBM 2024".

8. **Minor — the prior best is cited through a concurrent paper, and the in-paper anchor is unused.**
   Text at fault: "while the 2023 challenge winners scored 0.1895 for seen and 0.0976 for unseen subjects on the official test sets ... [[2]]"; verdict.json `prior_best` "as reported by [@bollens2025]".
   Evidence: [2] is [concurrent] (preprint 2024-10). The prior result belongs to the winning system (HappyQuokka, Piao et al., ICASSP 2023; ADT paper) or to the challenge overview. The standing also leaves out the only matched comparison the paper offers. On the authors' own split, MLA-Codec cross-subject is ≈0.106 against ≈0.084 for their VLAAI run (Fig. 3, +26%<!--calc-->). The dataset name and the Fig. 4 caption ("Cross-subject Challenge") match the 2023 challenge data, which makes the missing official test-set scores a finding about the paper.
   Fix: cite the winning system or the challenge overview as the prior source and keep [2] for "today". Add one clause: the only matched anchor is the authors' VLAAI re-run, which is itself far below the 0.19 VLAAI reports on its own data [8]. Optionally add the inference, marked as such, that the data appear to be the challenge corpus.

9. **Minor — "re-implemented VLAAI" is an unmarked inference, and the weak-baseline point is missing.**
   Text at fault: "for a plotted 9% gain over a re-implemented VLAAI".
   Evidence: the target never says it re-implemented or retrained VLAAI (§III-A only "compared ... against ... VLAAI [12]"). The point that matters is that this VLAAI scores a mean of ≈0.142, against the median 0.19 VLAAI reports [8] (notes p1). A baseline weaker than its own source is exactly what lets M12 undo the "consistently outperformed" claim. The conditions differ, so state it as a gap, not a like-for-like comparison.
   Fix: write "over the authors' VLAAI run (mean ≈0.142; VLAAI reports a median of 0.19 on its own data [8], under different conditions)".

10. **Minor — the M06 verdict gives no reason, and the rules point the other way.**
    Text at fault: "Verdict: standard." at the end of the M06 section.
    Evidence: the section's own count is "encoder-decoder with pooling and up-sampling 0 of 4", which under rule (a) would give `ahead` by design. M03 explains its `standard`; M06 does not.
    Fix: after recounting (finding 1), either give the reason for `standard` (for example, a generic U-Net-style design, shown once with no ablation against a matched-capacity VLAAI) or apply rule (a).

11. **Minor — the reference note contains a banned phrase.**
    Text at fault: reference 6 note in the .md and <slug>.json: "Concurrent; EEG attention detection, outside the counted population."
    Evidence: the string contains "outside the count", which the lessons ban and the post-publish check flags.
    Fix: write "excluded from the count (EEG attention detection)".

12. **Minor — the Fig. 3/4 argument can be made stronger.**
    Text at fault: "The cross-subject claim is unsupported (Figs. 3-4): in Fig. 4 MLA-Codec spans 0.100 to 0.200 ...".
    Evidence: the claim is correct (see above). Two further points:
    - In Fig. 4 the DAT, DAN and WGAN lower whiskers also sit exactly at 0.100. That is the same floor as every inner-subject distribution in Figs. 2-3, so the 0.10 floor marks the whole of Fig. 4, not only MLA-Codec (notes t7).
    - Fig. 4 is a box plot with medians, while Fig. 3 shows means, so the match rests on range and floor, not on a single statistic.
    Fix: add the DAT/DAN/WGAN floor as supporting evidence and say "range and floor" rather than "distribution".

Count: 12 findings (4 major, 8 minor).
