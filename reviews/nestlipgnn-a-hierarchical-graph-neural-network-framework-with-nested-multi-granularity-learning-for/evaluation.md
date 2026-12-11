Evaluator: a language model separate from the writer

Evaluation of the NestLipGNN review (cmc-nestlipgnn), 2026-12-11. Sources: target text in the wiki (pymupdf text, sha256 2b78...c897, version of record 8 May 2026), wiki texts of SyncVSR (arxiv-2406.12233), Auto-AVSR (arxiv-2303.14307), AV-HuBERT (arxiv-2201.02184), Ma et al. 2022 (arxiv-2202.13084), LP Conformer (arxiv-2302.10915), LipGen, SwinLip, InfoSyncNet, MVIB-Lip, Daou et al. (arxiv-2402.11520), Bear & Harvey (arxiv-1710.01169), and the author PDF of Chen et al., IEEE TMM 2024 (doi:10.1109/TMM.2024.3390148). Crossref checks on 11 DOIs. Gate run: check_review.py 0 FAIL, 1 WARN (read budget), body 6,995 characters.

## Findings

1. **major — LRS3 (and LRS2) standing uses comparators trained on far more video, and misses the matched one.**
   Text at fault (Verdict, verdict.json `standing`): "on LRS3 its 28.7% WER trails the earlier 19.1% of Auto-AVSR [3] and 12.8% of LP Conformer [4], both trained on more video"; `prior_best` "19.1% on LRS3 ... and 12.8% with 100k hours".
   Evidence: Auto-AVSR's 19.1% uses 3,448 h (Auto-AVSR Table 2/Sec. 4.3) and LP Conformer's 12.8% uses 100k h. NestLipGNN trains on the benchmark data only (Sec. 4.2: "50 epochs on LRS2/LRS3"; the paper mentions no external pretraining data). SyncVSR Table 3 groups systems by video hours. In the "Less than 500h" group the best prior LRS3 result is SyncVSR at 31.2% with an LM (33.3% without), against Auto-AVSR at 36.3% and RAVEn at 39.1% (all 438 h). The best prior LRS2 result is SyncVSR at 28.9% (223 h). Auto-AVSR's own 438 h row is 36.3%. On matched data, then, the printed 28.7% and 22.8% would *beat* the best prior by 2.5 and 6.1 points<!--calc-->. Yet the same model's own ResNet+LSTM baseline sits at 45.2% and 38.5% (Table 6). Saying it "trails" is the wrong standing. The real finding is an unexplained claimed lead on matched data, made with no training hours and no decoder or LM stated.
   Fix: in the first Verdict sentence and in `standing`, compare LRS3 with SyncVSR's 31.2% at 438 h [@ahn2024syncvsr] (with Auto-AVSR's 36.3% at 438 h as the second anchor). Set at_publication to "no shared measure" (training hours and LM unstated) or to "new best as printed, unverified". Move Auto-AVSR 19.1% and LP Conformer 12.8% to "today, with more data". Add a sentence to "claims outrun" on the 28.7% vs 31.2% gap given Table 6's 45.2% baseline.

2. **major — M02 "ahead by design": the closest prior multi-granularity word-level lip reader is missing from the population and the text.**
   Text at fault: "No earlier word-level LRW decoder trains phoneme and viseme targets together (Appendix)"; "viseme labels 1 [9]"; "The closest earlier designs use phoneme-sequence targets [10] or a viseme branch [9], not both."
   Evidence: Chen, Wang, Du et al., "Collaborative Viseme Subword and End-to-End Modeling for Word-Level Lip Reading", IEEE Trans. Multimedia 26:9358-9371, 2024 (doi:10.1109/TMM.2024.3390148, April 2024, prior). It is a word-level LRW / LRW-1000 decoder trained "through multitask learning" with frame-level context-dependent viseme-subword HMM-state targets, obtained by forced alignment, plus word targets. It reports 90.75% on LRW (abstract; Table with HP-ResNet18-TSM+DenseTCN+CVSEM). This is a sub-word visual-unit + word multitask design with alignment-derived frame targets, so it is the deciding prior for M02. It is older than LipGen and closer to NestLipGNN. It does not use phoneme targets as well, so the narrow "phoneme and viseme together: 0" still holds. But the design difference shrinks to one added phoneme head. The target's own Table 7 shows phoneme+word (90.5%) and viseme+word (90.8%) within 0.3 points of each other<!--calc-->. Outside LRW, Bear & Harvey's two-pass viseme-then-phoneme training (ICASSP 2016, arXiv 1710.01169) is the target's own ref. [20]. It already uses a viseme-phoneme hierarchy for lip reading.
   Fix: add Chen et al. 2024 to the M02 population (viseme labels 2, or a "viseme sub-word + word multitask" row) and name it in the M02 section as the closest prior. Either keep `ahead` explicitly scoped to "the phoneme level added to viseme+word multitask", stating that the gain over the closest prior design is unmeasured, or downgrade to `standard`. Also name Bear & Harvey [20] as the earlier viseme-to-phoneme hierarchy that the target cites while calling its hierarchy "novel to this work" (Sec. 2.4).

3. **major — M06 count "five earlier lip readers" misses an in-collection landmark-graph lip reader with GAT layers.**
   Text at fault: Verdict "five earlier lip readers fed a landmark graph to the recognizer ... and the paper cites none of them"; M06 "a minority design with five earlier instances (Appendix)"; Appendix "landmark graph 5".
   Evidence: Daou et al., "Cross-Attention Fusion of Visual and Geometric Features for Large Vocabulary Arabic Lipreading" (arXiv 2402.11520, Feb 2024, prior). It is in the collection: "each frame represents a graph, and each landmark is a node within the graph ... two Graph Attention Network (GAT) layers", fused with mouth-crop visual features, for LRW-AR word classification. Its main text satisfies the topic's own inclusion rule (graph term within 150 characters of "landmarks"). In design it is the closest prior: GAT over lip landmarks beside an appearance stream, the same pairing as NestLipGNN's GCN+GAT plus Patch CNN. Separately, Zhao, Kumar & Singh, "Leveraging 3D-CNN and graph neural network with attention mechanism for visual speech recognition", SIVP 19:245, 2025 (cited in doi-10.1038-s41598-026-62988-0), is a further candidate to classify.
   Fix: landmark graph 6 (or more after classifying Zhao et al.), cite Daou et al. [new ref], and say "six" in the Verdict and in M06. The verdict (standard) stands and gets stronger.

4. **minor — the M02 population contains non-members, and resolvable dates are left "unresolved".**
   Text at fault: Appendix M02 "Prior population 74: word labels only 63, audio-derived targets 8 ..."; "date unresolved 6".
   Evidence: several of the 18 newly labelled "LRW word-recognition decoders" are not LRW word decoders. SyncLipMAE (arxiv-2510.10069) has no LRW evaluation (0 mentions in either text), yet it is counted under audio-derived targets. Lip2Text (rs-3852300) has 0 LRW mentions. Branchformer AVSR (2407.06606), DCIM-AVSR (2409.00481) and "Uncovering the Visual Contribution" (2412.17129) are LRS3 sentence systems that use LRW only for pretraining. Dates: Sensors 25(8):2366 is April 2025 (prior), and MVIB-Lip, Entropy 27(11):1121, was published 31 Oct 2025 (prior, word labels only, 86.2% LRW). Malaysian J. Comput. Sci. 38(4) 2025 (LipCoordNet, a landmark dual-stream VSR) also needs a month and an M06 check.
   Fix: drop the non-members, re-date the issue-dated papers, and recount (also "63 of 74" in the M02 section and the slots `matched`/`n`).

5. **minor — the Ma et al. sentence-level "misreport" is within run spread.**
   Text at fault: "Ma et al. at 26.1% and 32.3% against 25.5% and 31.5% [12]".
   Evidence: 25.5/31.5 are best-of-ten values. The source's means are 25.8 ± 0.4 and 32.1 ± 0.3 (Ma et al. Tables 1-2, notes c11-c12), so Table 4 is within 0.2-0.3 of the means<!--calc-->.
   Fix: delete this clause, or say Table 4 matches Ma et al.'s mean values. Keep the Auto-AVSR and AV-HuBERT cases, which no row of their sources matches (Auto-AVSR rows 36.3/33.0/23.5/19.1; AV-HuBERT rows 41.6/34.8/28.6/26.9 etc.).

6. **minor — further baseline misstatements in Tables 3-4 that support the review's point but go unused.**
   Evidence: Table 3 gives LipNet 76.2% on LRW, but LipNet evaluates on GRID only. It gives Kim et al. [24] (MVM) 89.5%, but MVM reports 88.5% (SyncVSR Table 1). The row "DC-TCN [49]" cites Ma et al.'s conformer AVSR paper (ICASSP 2021), which reports no LRW accuracy and no GRID. AV-HuBERT is credited with 24.2% on LRS2, a set it never reports (the review's ref. note says so, but the bullet does not).
   Fix: add one sentence to the Table 3/4 bullets with these cases; this makes the Verdict's last sentence firmer.

7. **minor — quote clipped so that it drops the authors' qualifier.**
   Text at fault: Sec. 2.2 says the "use of GNNs for lip reading has received comparatively little attention".
   Evidence: the full sentence is "the targeted and systematic use of GNNs for lip reading has received comparatively little attention".
   Fix: quote it in full; the criticism still holds.

8. **minor — "single-level" mislabels the Table 7 rows.**
   Text at fault: "the gain over single-level targets (0.7 to 1.0 points, Table 7)".
   Evidence: the 90.5% and 90.8% rows are two-level (phoneme+word, viseme+word); word-only is 89.1%.
   Fix: "over two-level targets (0.7 to 1.0 points)".

9. **minor — the 2.1-point arithmetic note omits the obvious source.**
   Text at fault: "the lead over LP-Conformer is 1.8 points rather than the claimed 2.1".
   Evidence: 92.3 − 90.2 (Ma et al. row) = 2.1<!--calc-->, so the authors measured the gain against a row that is not the strongest in their own table.
   Fix: add "2.1 is the gap to the Ma et al. row, not to the strongest row". Also fix the grammar in the same bullet ("but uses" → "a paper that uses").

10. **minor — the 2021 adaptive graph network is cited only through SyncVSR.**
    Text at fault: "an adaptive graph network followed in 2021 (Table 2 of [2])".
    Evidence: it is Sheng et al., "Adaptive Semantic-Spatio-Temporal Graph Convolutional Network for Lip Reading", IEEE Trans. Multimedia, 2021. It is a counted prior and should carry its own reference with a locator.
    Fix: add it as a reference (DOI from Crossref) and cite it directly.

Checks that passed: LRW standing (92.3 ± 0.2 vs SyncVSR 93.2 ± 0.1, no word boundaries, LRW video + audio-derived targets) is the right matched comparator. CRO-TSM 92.4% uses word boundaries and is not matched. SwinLip (92.43% at most), LipGen 92.8%, InfoSyncNet 92.0% and MVIB-Lip 86.2% are all below 93.2%. No LRW result above 93.2% without word boundaries before or after the target appears in the collection or in SyncVSR's tables, so "still the best matched figure today" holds. Table 3/4 claims checked against sources: LP Conformer and AV-HuBERT texts have 0 LRW mentions; Auto-AVSR, AV-HuBERT, LP Conformer and Ma et al. have no GRID result; Auto-AVSR 14.6/19.1 and AV-HuBERT 26.9 are correct. The target cites none of Liu 2020, Sheng 2021, Pouthier 2023, Teng 2025 or LandVFE 2025 (reference list checked). Target numbers verified: Tables 3, 5, 6 and 7; 20 landmarks (12+8); 12 viseme classes; MFA alignment of the training audio; five runs; paired t-test. DOIs match titles, pages and years (Pouthier 2023 lacks pages 4089-4093). No banned or pipeline words before the Appendix or in the JSON; English only; `short` has no slot codes.

Count: 10 findings (3 major, 7 minor).
