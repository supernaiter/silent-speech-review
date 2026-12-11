# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | SyncVSR Table 3 (under 500 h): SyncVSR 28.9 LRS2 / 31.2 LRS3 with LM (30.7 / 33.3 without), Auto-AVSR 36.3 at 438 h; target Sec. 4.2 states no outside training data and Table 6 gives a 45.2% LRS3 baseline. | Verdict sentence 1; verdict.json `standing` (LRS3 compared within the same hours group; larger-data values moved to "today"); new claims bullet on the 2.5-point unexplained lead. `at_publication` stays "below the best" because the headline benchmark is LRW. |
| 2 | accept | Chen et al., IEEE TMM 26:9358-9371 (doi 10.1109/TMM.2024.3390148, author list and pages checked against the DOI record), title and citations in arxiv-2506.07572 / arxiv-2509.26409; Bear and Harvey (arxiv-1710.01169, target ref. 20) abstract: viseme-trained first pass for phoneme classifiers. | Added to M02 population and references; M02 downgraded to standard (only the phoneme head differs; 0.7 points in Table 7); Verdict, M02 section, slots, extra.json. |
| 3 | accept | arxiv-2402.11520 Sec. 3: each frame a graph, each landmark a node, two GAT layers, fused with visual features. The SIVP 2025 graph-network VSR paper is not in the collection and is cited with conflicting author lists; it is added as unclassified (date unresolved). Sheng et al. counted already. | M06 audit (6 landmark-graph priors), Verdict and M06 "six", references (Daou et al.). |
| 4 | accept | SyncLipMAE and Lip2Text have no LRW mention; Branchformer, DCIM-AVSR, the visual-contribution study and PV-ASR use LRW only for pre-training; Sensors 25(8) is April 2025 and MVIB-Lip (Entropy 27(11)) October 2025, both word-label LRW decoders. LipCoordNet stays date unresolved (issue month not given; landmark coordinates, no graph, added to M06 as such). | M02 recount: 70 prior, word labels 60, audio-derived 7, phoneme 1, viseme 2; 7 excluded; text, slots (n 70, matched 60), extra.json. |
| 5 | accept | Ma et al. Tables 1-2: means 25.8 ± 0.4 and 32.1 ± 0.3; Table 4 values 26.1 / 32.3 lie within the spread. | Clause removed. |
| 6 | accept in part | MVM 88.5 (SyncVSR Table 1) vs 89.5 in target Table 3: accepted. Conformer paper (ref. 49) uses LRW for pre-training only: accepted. AV-HuBERT has no LRS2 result (0 mentions): accepted. LipNet 76.2: rejected, because target ref. 1 is Kania et al. 2025, not the original LipNet, and that paper is not in the collection. | Claims bullets 1-2. |
| 7 | accept | Full sentence in Sec. 2.2. | M06 section quotes it in full. |
| 8 | accept | Table 7 rows 90.5 / 90.8 are two-level. | M02 section reworded (adding phonemes to viseme+word: 90.8 to 91.5). |
| 9 | accept | 92.3 - 90.2 = 2.1 (Ma et al. row). | Claims bullet 1; grammar fixed. |
| 10 | accept | Sheng et al., IEEE TMM 24:3545-3557, doi 10.1109/TMM.2021.3102433 (online August 2021). | Added as a reference and cited in M06. |

Counts: 9 accepted, 1 accepted in part, 0 rejected.
