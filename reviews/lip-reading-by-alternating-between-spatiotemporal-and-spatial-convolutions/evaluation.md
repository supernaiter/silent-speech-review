Evaluator: a language model separate from the writer

# Evaluation: Lip Reading by Alternating between Spatiotemporal and Spatial Convolutions (doi-10.3390-jimaging7050091 / pmc-8321361-altconv-lipread)

Files checked: lip-reading-by-alternating-between-spatiotemporal-and-spatial-convolutions.md, verdict.json (identical to the slug copy), .slots.json, .json, the M06 audit, claims.md, notes.json, plan.json. Source: wiki `pmc-8321361-altconv-lipread/source/text.txt` (JATS of the version of record, J Imaging 7(5):91, epub 20 May 2021, received 16 Apr 2021). Comparators were checked in their wiki source texts (arxiv-2009.14233, arxiv-2007.06504, cvf-xu20-aemsr, arxiv-2406.12233, arxiv-2209.01383, arxiv-2001.08702, arxiv-1904.04817, arxiv-1810.06990, arxiv-1810.06178, cvf-zhang19-stfcsl), and DOIs were checked against Crossref.

Version and preprint: there is no arXiv version. An arXiv title search and an author search for Tsourounis return no preprint of this paper. No linkedin.txt is in the work dir. The first-public date is therefore 2021-05 (20 May 2021), and the ±6-month window in the Appendix (prior before 2020-11-20) is right. Author order (Tsourounis, Kastaniotis, Fotopoulos), venue, volume, article number and DOI match the first page and Crossref. Note that the doi- manifest lists Kastaniotis first, which is wrong; the review correctly uses the paper's own order.

## Results of the four requested checks

1. **Standing ("below the best").** This holds. DC-TCN (arXiv 2009.14233, 28 Sep 2020) reports 88.36% top-1 on LRW without word boundaries, trained on LRW only. Its first public date is about 7.7 months before 20 May 2021, so it is prior. The self-distilled single student of arXiv 2007.06504 (Jul 2020) reaches 87.9% (Student 3, Table 1), also prior. Both use the same benchmark, test set, metric and no-boundary condition as the paper's 87.01%, and neither uses ImageNet or outside video. Even against the submission date (16 Apr 2021), DC-TCN is 6.5 months earlier. The "today" values are also confirmed. SyncVSR Table 1 gives 93.2 ± 0.1 over three seeds, with audio-token targets. Ma et al. 2022 (arXiv 2209.01383, Table 3) gives 90.4% for "w/o S.D., Scratch", a single model with no boundaries, and that is the matched video-only value. The best earlier ensemble value, 88.5% (2007.06504), is left out of the standing line without a stated reason (finding 6).
2. **Xu et al. 2020 P3D.** This is confirmed, with a caveat. Sec. 3 of cvf-xu20-aemsr says: "P3D ResNet is implemented by separating N × N × N convolutions into 1 × 3 × 3 convolution filters on spatial domain and 3 × 1 × 1 convolution filters on temporal domain … We implement a 50-layer P3D network by cyclically mixing the three blocks in the order of P3D-A, P3D-B, P3D-C." So every residual block has spatial and temporal filters, and the LRW result is 84.8% (Table 1). The caveat is that P3D factorises the convolution into 2D + 1D. It does not interleave full 3D convolutions with plain 2D stages. It refutes "time at all spatial scales unexplored in LR" (Sec. 2), but it is not the closest prior for "alternating spatiotemporal and spatial convolutions". A closer prior exists and was missed (finding 1). The 24-of-33 count is wrong by at least one study (finding 1).
3. **Table 5.** The values are confirmed exactly. The rows are: ALSOS (4 stacked) 86.8 / 97.3 / 98.3; ALSOS & ResNet-18 88.4 / 97.8 / 98.7; Alternating 88.7 / 98.0 / 99.3 (top-3 / top-5 / top-10). With top-1 at 87.01, 85.65 and 84.38, top-3 adds only 1.7 to 3.0 points and top-5 then adds about 9.3 to 10.5. The values are monotone, so they are not strictly contradictory, but they are implausible. The wording should change (finding 5).
4. **Not arXiv / no linkedin.txt.** Confirmed: no preprint, and no linkedin.txt in /home/user/lw/<slug>/. There is no mount work dir for this slug.

## Findings

1. **Major. A missed prior with the same design, so the count and the "0 studies" claim are wrong.**
   - Text at fault (Appendix): "input stage only 24 (confirmed per study) … 2D-only and 3D modules alternating between residual stages 0". The Verdict and the M06 section repeat "the 24 of 33 earlier LRW / LRW-1000 decoders that model time only at the input", and the audit has `alternating_2d_and_3d_modules_between_residual_stages: 0`.
   - Evidence: Xiao et al., "3D Feature Pyramid Attention Module for Robust Visual Speech Recognition" (arXiv:1810.06178; v1 15 Oct 2018, v4 11 Jan 2019, so prior by more than two years) is in the prior population, labelled `input_stage_only`. Its Fig. 8 caption reads: "The modified CRNL with FPA modules embedded prior to and inside the ResNet respectively", with the layout 3D-FPA, ResLayer 1, 3D-FPA, ResLayer 2, 3D-FPA, ResLayer 3, 3D-FPA, ResLayer 4. Each 3D-FPA is built from 3×3×3 convolutions over a spatiotemporal pyramid. On LRW (Table IV), CRNL scores 77.80%, CRNL + 3D-FPA*1 scores 78.95% and CRNL + 3D-FPA*4 scores 79.26%. So 3D (spatiotemporal) modules alternate with 2D residual stages on LRW, and one placement is compared with four. That is the paper's ALSOS-between-ResNet-stages idea and its placement ablation, about 2.5 years earlier. The modules are multiplicative attention rather than a feature path, which is the only difference.
   - Fix: relabel arxiv-1810.06178 in this review's candidate list (slug-suffixed key only) and change the counts to input stage only 23 of 33, with "3D modules alternating with 2D residual stages: 1 (Xiao et al. 2018)". Name it as the closest deciding prior in the Verdict and the M06 section, ahead of or beside P3D, with its numbers. Add it to the claims list, citing [[new ref]] arXiv:1810.06178: "'For the first time' (Abstract) and the claim that time at all spatial scales was unexplored (Sec. 2) fail against [Xiao 2018], which inserts 3D attention modules before and between all four ResNet-34 stages on LRW (+1.46 points, Table IV)<!--calc-->, against [5], and against [10]". The M06 verdict stays standard, on a stronger basis.

2. **Minor. The P3D description overstates how close it is to ALSOS.**
   - Text at fault: "but [[5]] had already put spatial and temporal filters in every block of a P3D ResNet-50 a year earlier" and "Interleaving 2D-only ResNet stages with 3D-2D-3D modules is a variant of these designs, not a new class."
   - Evidence: P3D factorises each block into 1×3×3 and 3×1×1 filters (quoted above). It has no full 3D convolutions and no 2D-only stages.
   - Fix: say "factorised spatial and temporal filters in every block (P3D)" and rest the "not a new class" sentence on finding 1's prior plus P3D and Courtney.

3. **Minor. The body enumeration does not add up to "Nine".**
   - Text at fault: "Nine of the 33 earlier decoders model time beyond the input stage (Appendix): six with deep 3D trunks … the P3D ResNet-50 … and the convolutional LSTMs" lists 6 + 1 + 1 = 8.
   - Evidence: the ninth is the lip-graph model (Liu et al. 2020, `graph_alternating`), which is only in the Appendix.
   - Fix: add "and the alternating spatial-temporal graph convolutions of Liu et al. 2020". After finding 1 the total becomes ten.

4. **Minor. "One run each" is asserted, but the paper gives no run count.**
   - Text at fault (Verdict and `position`): "alternating beats stacked placement by 1.36 points on the same recipe (Table 4)<!--calc-->, one run each."
   - Evidence: notes.json records the number of runs or seeds as unstated, and Question 2 asks for it.
   - Fix: write "with no run count reported".

5. **Minor. Table 5 is called "internally inconsistent", but the values are monotone.**
   - Text at fault: "Table 5 is internally inconsistent: for the best system, top-3 is 88.7% and top-5 is 98.0% …".
   - Evidence: the values do not contradict each other. They are implausible: on the same benchmark, Courtney et al. report 83.4% top-1 and 96.8% top-5 (arXiv:1904.04817, Table 1), so the top-3 column of the target sits far too close to its top-1.
   - Fix: write "Table 5 is implausible: top-3 exceeds top-1 by only 1.69 points while top-5 adds 9.3 more<!--calc-->, against 83.4% top-1 and 96.8% top-5 for [[10]]; the top-3 column may hold another value." Make the same change to verification_status ("inconsistent" becomes "implausible").

6. **Minor. The standing does not mention the earlier ensemble value.**
   - Text at fault: "the best earlier result under the same condition, 88.36%".
   - Evidence: arXiv 2007.06504 (Jul 2020) reports an 88.5% ensemble on LRW without boundaries. The review lists it only in reference [3].
   - Fix: add "(single models; an ensemble reached 88.5% [[3]])" to the Verdict or the Appendix standing line.

7. **Minor. The "today" video-only value is cited second-hand, although the source is available.**
   - Text at fault: "90.4% from LRW video alone as listed there (Table 1)" and "(Ma et al. 2022, as listed in Table 1 of [[4]])".
   - Evidence: Ma, Wang, Petridis, Shen, Pantic, "Training Strategies for Improved Lip-reading", ICASSP 2022, arXiv:2209.01383, is in the collection. Its Table 3 gives "Ours (w/o S.D., Scratch) 90.4" and "Ours (Ensemble, Scratch) 91.6".
   - Fix: cite it directly as a [later] reference and drop "as listed there". Also, the M06 state-of-the-art cell carries the audio-supervised 93.2%. Because the paper trains on video alone, the cell should give the matched value (90.4%, [later] Ma et al. 2022) with 93.2% (audio-token targets) as the second value, or keep 93.2% only with the condition stated first.

8. **Minor. The target cites the general mixed 2D/3D design but the review does not place the paper against it.**
   - Evidence: the target cites Tran et al. 2018, "A Closer Look at Spatiotemporal Convolutions" (its [36], Sec. 2), whose mixed-convolution (MC/rMC) and (2+1)D networks place 3D and 2D convolutions at different depths in action recognition. The rules require priors from the target's own reference list to be named.
   - Fix: add one clause in M06, for example: "the placement of 3D convolutions between 2D stages follows the mixed-convolution networks of Tran et al. 2018, which the paper cites (its [36])."

9. **Minor. The same word refers to two different systems.**
   - Text at fault: "alternating beats stacked placement by 1.36 points" and "The 0.35-point lead of stacked ALSOS over the published 85.30%" use "stacked" for the "ALSOS & ResNet-18" system (85.65%). "The four-stacked row (86.8% then 97.3%)" uses it for the paper's "ALSOS (4 stacked)" system (84.38%).
   - Fix: call the 85.65% system "ALSOS before ResNet-18" throughout and keep "four-stacked" for the ALSOS-only row.

10. **Minor. The authors' own link to Courtney is not credited.**
    - Text at fault: "The paper names only [[7]] as an earlier deep spatiotemporal stage (Sec. 2)" and "[[10]], cited".
    - Evidence: Sec. 4.4 says the result "is in line with the implementational structure of the LR system proposed by Courtney et al. [41] but without the complexity of alternating Bi-LSTM blocks", and Table 4 lists Courtney as "alternating ResidualNet Bi-LSTM".
    - Fix: credit this in the claims bullet: "the authors themselves relate the design to [[10]] (Sec. 4.4), which undercuts the Sec. 2 claim."

Items checked and found correct:
- Numbers: 87.01, 85.65, 84.38 and 85.30% (Table 4). 41.23M against 36.36M parameters and 14.49 against 10.31 GMACs (Table 1), giving 13% and 41%. LRGW-10: 50.2% (group's earlier system, pretrained on a 20-word LRW subset) against 54.3% (same pretraining) (Table 2). DC-TCN 88.36%. Xu 84.8%. D3D 78.0% against 3D+2D 83.0% (LRW-1000 Table III). Courtney 83.4% and 85.2%.
- Arithmetic: 1.71, 1.36, 2.63, 0.35, 6.19, 1.35 and 1.69 points; eight and ten months.
- Locations: ImageNet initialisation is in Sec. 4.1. Martinez trains from scratch (Sec. 1 and Sec. 4.2 there). "For the first time" is in the Abstract. "All spatial scales … not already explored in the LR task" is in Sec. 2. "It is obvious that 3D convolutional layers generalize better…" and the "fair comparison … very difficult" concession are in Sec. 4.4. Table 4's caption is "Summary of the state-of-the-art results", and the table omits DC-TCN and the distilled models.
- DOIs, titles, pages and years of refs 1–11 match Crossref.
- Labels: [11] (arXiv v1 28 Dec 2020) is concurrent and [4] is later.
- Format: English only. The body before the Appendix is about 5,300 characters without the generated table. No pipeline words appear before the Appendix. `short` is 194 characters, has no slot codes and leads with the standing. There is no M12 section. State-of-the-art cells are "–" except M06 (see finding 7).

Count: 10 findings (1 major, 9 minor).
