Evaluator: a language model separate from the writer

Date: 2026-12-11. Wiki pid: isca-papadimitriou25_interspeech. Work dir: /home/user/lw/a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/

Sources checked: the target text (papers/isca-papadimitriou25_interspeech/source/sc_text.txt, Interspeech 2025 pp. 4543-4547); Sankar 2023 (arxiv-2306.08290), Sankar 2022 (arxiv-2204.04965), Wang 2021 (arxiv-2106.13686-cmkdcs), CMML (arxiv-2212.01083-cmlcsr), EcoCued (arxiv-2401.17604), FedCSR (arxiv-2308.03432), Lend a Hand / STF-ACSR (arxiv-2503.21785), Cued-Agent (arxiv-2508.00391); the concurrent EUSIPCO 2025 paper (open proceedings PDF kept by the writer); Crossref for all ten DOIs; a web search for later CSF22 results.

## What holds

- Standing. The French CSF22 lead holds. Sankar 2023 Table 1 "Baseline phonetic decoder [8] Phone 81.3 ± 1.6 77.5 ± 1.8" is the best earlier CSF22 phone-level result with no lexicon, LM or oracle selection, on the same 108 test sentences. That gives 22.5% PER against 8.35%, a lead far outside Sankar's ±1.8 Wilson interval. Its accuracy includes insertions, so it is equivalent to PER. I found no later CSF22 result. Cued-Agent and STF-ACSR report on CSF18 (238 sentences) and MCCSD, not on CSF22. The concurrent label for the EUSIPCO paper is correct: it was presented 2025-09-08 and the target 2025-08-17. Its 11.25% figure, the 18.60% skeletal figure and the 22.94% to 12.40% ablation all match the PDF.
- Arithmetic. 22.5 − 8.35 = 14.15; 19.25 − 22.5 = −3.25; (19.25 − 8.35)/19.25 = 57%; 28.63/3.50 = 8.2; 32.6/14.8 = 2.2; 14.8 − 3.50 = 11.3. All correct.
- Table 2 provenance (British). In Wang 2021 Table 2, the single-speaker British row is Student CTC 68.6%, and 71.4% (= 28.6 PER) is cos+CTC. The split is 80/10/10 (Sec. 3.2). The review is correct.
- EcoCued multi-cuer: 22.2% CER (EcoCued Sec. B). Correct.
- FedCSR held-out cuers: an average of 32.6% CER (FedCSR Table 5). Correct.
- Citations. All nine DOIs resolve to the stated titles, venues, pages and years (Crossref). The target DOI 10.21437/Interspeech.2025-2195 matches the paper's own page footer. Note for the operator, not a review error: the wiki manifest of the target gives 10.21437/Interspeech.2025-1287, which Crossref resolves to "Dog2vec: Self-Supervised Pre-Training for Canine Vocal Representation".
- Format. English only. No pipeline words before the Appendix. The body before the Appendix is about 6,950 characters with link markup and calc markers removed, so it is inside the limit but close to the cap. `short` has no slot codes. The Verdict is five sentences.

## Findings

1. **Major. The M12 "behind" verdict and the FedCSR framing leave out the one roughly matched Mandarin comparison, and the target wins it.**
   - Text at fault: "Verdict: behind the best comparable work, FedCSR; this undoes the Mandarin lead and the "first" claim" (M12 section). Also the State of the art cell "14.8% CER multi-cuer, 32.6% held-out cuers".
   - Evidence, held-out cuers: the target reports 28.63% PER with one cuer held out (Table 3). FedCSR reports 32.6% CER averaged over the four held-out cuers (Table 5). Both are phoneme-level error rates on the same four-cuer corpus, 1,000 sentences per cuer.
   - Evidence, sentence overlap: in both setups every test sentence is also cued by the three training cuers, so the held-out-cuer conditions share the same sentence overlap.
   - Evidence, other differences: FedCSR is trained federated (its Sec. 5.8), which is a constraint the target does not have. The review must state this, but it does not make FedCSR the better system.
   - Evidence, multi-cuer split: the leakage argument is conditional ("if not, test phoneme strings occur in training"). The 8× versus 2.2× ratio is an inference and is not marked as one.
   - What the evidence supports: the "first" claim is false, which is a valid finding. The multi-cuer split is undisclosed. On held-out cuers the target is 4 points lower than FedCSR<!--calc-->. It does not support "behind FedCSR".
   - Fix:
     - State the held-out-cuer comparison 28.63 vs 32.6, with the federated caveat.
     - Word the leakage point as an open question, not as a result.
     - Change M12 to `not_reported` (split disjointness not stated), or justify "behind" only on the false "first" claim.
     - Rewrite the Verdict clause and `short` ("its 'first' held-out-cuer result was not the first" can stay; "leads rest on mismatched splits" should say "on splits not shown to be sentence-disjoint").

2. **Major. "Sentence-disjoint split stated 3 of 3" overstates CMML.**
   - Text at fault: "All 3 earlier systems on the Mandarin four-cuer corpus split by sentence [5], [6], [7] (Appendix)". Also the Appendix line "sentence-disjoint split stated 3 of 3" and the M12 audit member "sentences split 4:1".
   - Evidence: CMML says only "The training and test sentences are randomly split as 4 : 1". Its own Table 1 counts the four-cuer set as 4,000 "sentence"s, with 3,200 for training and 800 for test. That is a split over videos with no statement about repeated sentences.
   - Evidence: EcoCued ("randomly split as 4 : 1 without repeated sentences") and FedCSR ("There is no sentence level overlapping between training and testing sets") do state it.
   - Fix: change the count to 2 of 3 stated, with CMML unstated. Note that the target's comparator row "CB + VLA [23] 24.5" comes from that CMML split. Recheck whether the rule "≥3 comparable earlier works" for a `behind` is still met.

3. **Major. The M03 absence claim misses CMML and FedCSR, and the M03 audit does not support the objective classification.**
   - Text at fault: "none puts a loss on intermediate posteriors (Appendix)" and "none of the 15 earlier recognisers uses such a loss (Appendix)".
   - Evidence, CMML: Eq. 6, "we utilize a hybrid CTC architecture to force prediction consistency between visual and linguistic representations: Lhyb = −ln p(y | zfsn) − ln p(y | vfsn)". Here vfsn is the codebook-linguistic representation, taken one layer before the cross-attention output zfsn. That is a second CTC on a non-output representation, added for consistency.
   - Evidence, FedCSR: Eq. 10 adds three CTC terms on different outputs plus "the knowledge distillation loss on the hidden feature of two models". The paper says the auxiliary supervision helps "to assist the visual model to capture class-specific features in an earlier stage".
   - These designs are close to the target's short-term CTC plus KL consistency term. The audit files them under "final-layer CTC plus distillation or mutual learning".
   - Evidence, read entries: the M03 audit's `read_fulltext` does not include CMML. Its entries for Wang 2021 (a Table 2 accuracy row) and FedCSR (the split sentence) do not quote any training objective.
   - Evidence, candidate reasons: every candidate `reason` in the M03 audit is copied verbatim from the M06 audits and describes fusion or input region, for example "stream features concatenated into a BiLSTM". None describes the loss. The per-design classification exists only in `filtered_population`, with no quotes behind it.
   - Fix:
     - Narrow the claim to "no earlier cued-speech recogniser puts CTC on short-term temporal-convolution posteriors with a KL consistency term to the long-term posteriors".
     - Name CMML's hybrid CTC and FedCSR's multi-CTC plus hidden-feature distillation as the nearest designs.
     - Add their objective quotes (CMML Eq. 6; FedCSR Eq. 10) as `read_fulltext` prior entries in the M03 audit.
     - Write M03-specific candidate reasons.
   - The M03 "ahead on result" can stand. It rests on 19.25→8.35 and the 14.15-point matched lead, not on design novelty.

4. **Minor. The provenance of the 25.8% row is more likely Wang 2021 than Sankar 2023.**
   - Text at fault: "25.8% for its ref. 16 is near its lexicon-constrained 74.1% accuracy".
   - Evidence: Wang 2021 Table 1, JLF3 French = 74.2%, which is exactly 25.8 PER on CSF18. CMML Table 3 reprints it as "JLF3 [10] 25.8" in the French column. Sankar's 74.1% gives 25.9.
   - Fix: "25.8% equals Wang et al.'s CSF18 JLF3 result (74.2% accuracy) [9]; no CSF22 row of [2] gives 25.8%". The conclusion that it is not a CSF22 number is unchanged.

5. **Minor. "Its best CSF22 row is 77.5%" is not literally true.**
   - Evidence: Sankar 2023 Table 1 also has "Phonetic decoder + Lexicon + Dict + 5-gram LM + 30-best Phone … 80.4". That row uses oracle selection over the 30-best list, which Sec. 4.1 says "cannot be used in practice".
   - Fix: "its best row without lexicon, language model or oracle selection is 77.5%".

6. **Minor. The 20.7% row can be traced more precisely.**
   - Evidence: no value in Sankar 2022 gives 20.7. The nearest is 79.2% for "CSF18 V2 3-Streams Bi-GRUs (unconstrained), Shuffling: Yes". Sankar warns that shuffling inflates accuracy by "more than 8%" (Sec. 3.4).
   - Fix: add that the nearest source row is a shuffled CSF18 split that its own authors call biased. This strengthens the point.

7. **Minor. The pose gain is attributed to rotations alone.**
   - Text at fault: "Rotations help the pose stream: 18.60% with positions alone, 12.80% with all features (Table 1)". The Verdict also says "joint rotations ... ahead by design".
   - Evidence: the 12.80% row (JP/JR/F) adds both PIXIE joint rotations and 50 PIXIE facial-expression parameters. Table 1 has no JP+JR row without F, so the rotation effect is not isolated.
   - Fix: "rotations together with facial-expression parameters". Add the missing JP+JR row to the questions for the authors.

8. **Minor. The concurrent replication is described without its scope.**
   - Text at fault: "The [concurrent] companion paper repeats this with a Conformer, 22.94% to 12.40%".
   - Evidence: EUSIPCO 2025 Table II is titled "...REGARDING THE RGB STREAM ALONE". The target's 19.25→8.35 is the fused system.
   - Fix: add "on the RGB stream alone".

9. **Minor. The repetition behind the M03 "ahead" is not stated.**
   - Evidence: the rules require repetition for `ahead`. The loss ablation is French-only, with one cuer and runs not stated. The British and Mandarin leads use unmatched splits.
   - Fix: say explicitly what serves as repetition. That is the concurrent same-group RGB-stream replication (with its label) and the Wilson interval of the comparator. Alternatively, state that the `ahead` rests on one ablation.

10. **Minor. The excluded same-group UAHCI 2021 paper has an open author copy.**
    - Text at fault: Appendix, "References of the target without source text, excluded from the count: ... the authors' own 2021 EUSIPCO and UAHCI systems".
    - Evidence: an author-hosted PDF is listed at sl-redu.e-ce.uth.gr/papers/HCII_2_2021.pdf. It returned 503 at check time. The slides are at /presentations/HCII_2_21_presentation.pdf.
    - Evidence: search descriptions say it lifts OpenPose 2D hand keypoints to 3D hand skeletons, with a TDS encoder and CTC. That is consistent with "coordinates, no rotations", so the zero counts likely stand.
    - Evidence: a search snippet attributes a French CS PER of 20.25% to a 2021 paper. I could not confirm that the number comes from this paper.
    - Fix: retry the open copy. If it is obtained, include the paper in the 15 (16) and check whether it reports a French result that the target's Table 2 omits. The Table 2 French cell for TDS-CTC is "-".

11. **Minor. The denominators mix systems that recognise phonemes from hands and lips with narrower classifiers.**
    - Evidence: the "15 earlier recognisers" include three lip-contour-only vowel or CV studies (Aboutabit 2006/2007/2008), a hand-shape-only model (arxiv-2106.14016), a gesture-onset classifier (OSF 2023) and a segment-level vowel classifier (Gao 2023). The inclusion rule admits them. In M06 ("segmented regions 15 of 15") they inflate the count with studies that could not have used a whole-upper-body crop. The 2011 Heracleous chapter (doi-10.5772-16622) was excluded as a "review chapter"; check whether it reports recognition experiments.
    - Fix: give the subcount of hand-plus-lip phoneme or sentence recognisers (about 9) beside the 15 for M03 and M06.

12. **Minor. Some row and header fields are wrong or empty.**
    - Evidence: in `<slug>.json` `en`, `speaker`/`session`/`mode` = "Not stated" and `task`/`key_result`/`limitations` are empty. The paper does state these: one cuer for French and British, four cuers in multi-cuer and held-out-cuer setups, offline video, and PER.
    - Evidence: the bibliographic line reads "Interspeech 2025, 2025."
    - Fix: fill the `en` fields from the paper and drop the duplicated year.

Count: 12 findings (3 major, 9 minor).
