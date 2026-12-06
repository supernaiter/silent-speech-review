# Evaluator: a language model separate from the writer

Review evaluated: "Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition" (Jeon, Elsharkawy, Kim, Sensors 22(1):72, doi:10.3390/s22010072, first public 2021-12). Date of evaluation: 2026-12-06.

Findings: 1 critical, 4 major, 10 minor (15 in total). Each entry gives severity, location, evidence and fix.

## Findings

### 1. Critical: state of the art on the same GRID split is wrong, and it contradicts a published review
- Location: Verdict (last sentence); M06 "State of the art"; M12 "State of the art"; 13-components table (M06 and M12 cells); "What the field needs next" (third bullet); verdict.json position; extra.json and the appended table entries for this review (state of the art).
- Evidence: The review says 5.059% unseen-speaker WER is "4.581 points (inference) below the best later result on the same split" (LipFormer, 9.64%) and "lower than any later unseen result read", and that the lowest GRID WER is 0.99%. Two later GRID decoders that the review's own M12 population includes contradict this. (a) SIFLip (Li et al., 2025, arXiv:2506.07572) uses "the same dataset division method for unseen and seen speakers as in [4]" (LipNet; Sec. 4.1.1) and reports 6.23 for unseen and 0.79 for seen speakers (Table 1; the column is labelled CER, the text says WER). (b) LSHUC (Luo et al., BMVC 2023, arXiv:2310.05058) uses the LipNet unseen split (speakers 1, 2, 20, 22; Sec. 4.1) and reports 9.59% WER without adaptation and 6.99% with unsupervised adaptation (Table 6). Its Table 6 also lists earlier unseen-split results of 7.3% (visual i-vectors, Interspeech 2019) and 7.8% (DVSR-Net, ICIP 2021). The published review of "Improving Speaker-Independent Lipreading with Domain-Adversarial Training" already gives LSHUC 6.99% and SIFLip 6.23 as the GRID unseen-speaker state of the art. Against SIFLip, the target's lead is 1.171 points, or 18.8% relative (inference), not 4.581 points. On overlapped speakers, the target's 1.011% is above SIFLip's 0.79 and level with LinProVSR's 0.99%, so that number is not exceptional.
- Fix: Use SIFLip (2025, [later]) as the same-split state of the art for both partitions, keeping the CER/WER label caveat as the published review does. Add LSHUC 9.59% (no adaptation) and 6.99% (untranscribed target data) with their conditions. Restate the gap as 1.171 points below the best later unseen result with no target data (inference). Say that the overlapped result sits within the later range (0.79 to 1.45). Keep "unreplicated", but base the doubt on the size of the unseen-speaker margin and the missing selection rule, not on a 4.6-point gap. Update the table cells, verdict.json, extra.json and the appended state-of-the-art entries the same way.

### 2. Major: the dropout confound is stated more strongly than the source supports, and a capacity confound is missing
- Location: Verdict ("with dropout and spatial dropout added only in the new head (Sec. 4.3)"); M06 body ("But Model E alone gets dropout and spatial dropout (Sec. 4.3)"); notes entry t95.
- Evidence: Sec. 4.3 says the proposed model "was trained utilizing channel-wise dropped pixels and the dropped channel using spatial dropout in the MLFF 3D CNN, where the proposed models included the baseline model trained on GRID until overfitting". The second clause is ambiguous, and nothing in Sec. 3 or 4 says that Models A to D have no dropout. The LipNet design the baseline reproduces trains "with channel-wise dropout (dropout rate p = 0.5)" (LipNet, Appendix; spatiotemporal blocks with "channel-wise dropout", Sec. 3). What the target shows is that its dropout description covers only Model E's head, and that no row isolates the head. Table 1 also shows that Model D to Model E adds 12.1 M parameters (22.4 M to 34.5 M; inference). The review does not mention this second confound.
- Fix: Write: "The paper describes dropout and spatial dropout only for Model E's head (Sec. 3.3, 4.3) and does not state Model D's regularisation. No row has a single-branch head, a head without dropout, or a parameter-matched Model D, and Model E is 12.1 M parameters larger (Table 1; inference). Fusion, regularisation and capacity are therefore not separated." Change the M06 "next" experiment to a matched single-branch head with the same dropout and parameter count.

### 3. Major: the novelty judgement contradicts the review's own finding, and the Verdict mischaracterises the head
- Location: M06 body ("The novelty claim (Sec. 5) holds only within GRID (Appendix)"); Verdict ("parallel fusion of a 3D DenseNet with another CNN dates from 2019"); verdict.json short and position.
- Evidence: The Sec. 5 claim is "the first time that a 3D CNN, 3D densely connected CNN, and MLFF 3D CNN have been used in combination". Neither deciding prior has the third part. D3D (LRW-1000 paper, Sec. IV, Fig. 5) has a 3D convolution then a 3D DenseNet with two Bi-GRU layers. Multi-grained lip reading (Sec. 3, Table 1) runs a 52-layer 3D-DenseNet and a 2D ResNet-34 in parallel. The review itself says "What is new is the fused head of three identical convolutions". So the claim as worded is not refuted outside GRID; only the 3D convolution plus 3D DenseNet stage has a precedent. The target's head is three identical 3D convolutions in parallel on the DenseNet output. It is not a 3D DenseNet fused in parallel with another CNN, so Multi-grained is a precedent for parallel visual CNN fusion in general, not for this head.
- Fix: Replace "holds only within GRID" with: "As worded, the triple combination has no precedent (Appendix), but its first two stages are D3D's front end [3], and parallel fusion of visual CNN branches precedes it [4]. The new part is the three-branch head, whose effect is confounded (see above)." In the Verdict, change "parallel fusion of a 3D DenseNet with another CNN dates from 2019" to "parallel fusion of visual CNN branches dates from 2019". The verdict stays standard (no repetition), and the text then agrees with the M06 section.

### 4. Major: closer priors in the target's own reference list are not named
- Location: M06 "Usual approach" ("none uses ... parallel visual CNN branches on GRID (0 and 0 on reading; Appendix)"); M06 body; Appendix M06.
- Evidence: (a) Xiao 2018, "3D Feature Pyramid Attention Module for Robust Visual Speech Recognition" (arXiv:1810.06178). It is one of the 29 prior GRID decoders in the review's own population and is cited by the target as [15] and as the "LipNet + 3D-FPA" row of Table 2. It builds spatiotemporal feature pyramids with "bottom-up and top-down branches" whose multi-scale 3D features are combined inside LipNet on GRID (Abstract; Sec. III). That is multi-level 3D feature fusion on GRID, the stated aim of the target's MLFF module, and it decides whether the "0 parallel visual CNN branches" count stands. (b) Chen, Du, Zhang 2020, "Lipreading with DenseNet and resBi-LSTM" (Signal Image Video Process. 14:981-989), is the target's reference [10]. It combines C3D and DenseNet features for sentence-level (Mandarin) lip reading: a 3D convolution plus DenseNet front end for sentences, cited by the target itself.
- Fix: Name both as prior work cited by the target, with their designs, and say why 3D-FPA does or does not count as parallel branches under the inclusion rule. If it counts, give the count as 1 (pattern match, on reading). Name Chen et al. 2020 next to D3D as a cited sentence-level DenseNet precedent, so that the "cites neither" sentence does not suggest that the authors ignored DenseNet precedents altogether.

### 5. Major: the retrained-baseline point is not fair on unseen speakers, and the word-clip contradiction has a likely reading
- Location: "Where the claims outrun the evidence", first and second bullets.
- Evidence: Other reproductions of LipNet on the same unseen split report 17.5% WER (LipFormer Table V; SIFLip Table 1) and 17.7% (Xiao 2018, Keras implementation, Sec. IV, with "higher than the result of 11.4% in the original paper"). The target's 16.341% is therefore typical of reproductions. Only the overlapped-speaker shortfall (14.779% against 4.8%, a figure LipFormer and SIFLip both list unchanged) is anomalous. The target's Sec. 4.3 sentence ("Due to these variations in outcomes, video clips of individual words were not used for additional training instances or other defective operations in the training phase") closely mirrors Xiao 2018's explanation of its own shortfall ("not introducing video clips of individual words as additional training instances or other deficient operations in the training"). This suggests that Sec. 4.3 is offering a reason for the baseline gap, not describing a separate setting.
- Fix: Split the first bullet. On unseen speakers, the retrained baseline matches other reproductions (17.5%, 17.7%). The overlapped-speaker baseline is three times LipNet's published figure (inference), and no other reproduction read shows this. Keep the request for a selection rule. In the second bullet, add that the Sec. 4.3 sentence follows the 3D-FPA paper's explanation of the same reproduction gap. The contradiction with Sec. 4.2 still stands.

### 6. Minor: the headline reduction in the Abstract is not tied to the weak baseline
- Location: "Where the claims outrun the evidence".
- Evidence: The Abstract's "reduced the character and word error rates of the baseline model by 5.681% and 11.282%" equals 8.534 − 2.853 and 16.341 − 5.059 in absolute points against the retrained baseline (Table 2). Against LipNet's published 11.4% unseen WER, the reduction is 6.341 points (inference).
- Fix: Add one sentence giving both numbers.

### 7. Minor: the "no significant differences" point misses what the sentence compares
- Location: "Where the claims outrun the evidence", fourth bullet.
- Evidence: Sec. 4.6 applies "no significant differences" to the 3D ResNet-50 and 3D DenseNet-121 models against the baseline. On unseen speakers, Model D is 6.055 points better than the baseline (16.341% to 10.286%; inference). By the authors' own yardstick, the 5.227-point gain from Model D to Model E is not shown to be significant either.
- Fix: Add that comparison, which the review currently leaves out.

### 8. Minor: Table 2 defects that bear on the state-of-the-art claim are not flagged
- Location: M12 body (Table 2 paragraph).
- Evidence: The "TVSR-Net + SC-Block" row gives 90.900% unseen WER, while LSHUC's Table 6 lists TVSR-Net at 9.1% on the same split. "LipNet + 3D-FPA" is attributed to [9], a survey, instead of [15]. The LipNet-NoLM row omits LipNet's unseen-speaker no-LM result (6.7% CER, 13.6% WER, LipNet Table 2). An earlier unseen-split result of 7.3% (visual i-vectors, Interspeech 2019, with speaker adaptation) is in the review's population but absent from Table 2.
- Fix: Add one sentence on the 90.900 entry and the missing no-LM unseen row. Both weaken the claim that Table 2 is complete and comparable.

### 9. Minor: the M06 usual-approach count lacks its tier and overstates "typically"
- Location: M06 "Usual approach".
- Evidence: "14 name 3D convolution" has no tier in the sentence ("pattern match" appears only in the table and Appendix). 14 of 29 is under half, and the count does not show that the hits are "typically LipNet's three-layer spatiotemporal stack". The regex also counts studies that only cite LipNet's 3D convolutions.
- Fix: Write "14 of 29 name 3D convolution (pattern match, mentions included; Appendix)" and either drop "typically" or support it.

### 10. Minor: D3D is not quite "Model D apart from the CTC output"
- Location: M06 body.
- Evidence: D3D has dense blocks of 6, 8, 12 and 8 layers on grayscale 112×112 crops (LRW-1000 paper, Fig. 5; Sec. IV-B). Model D uses DenseNet-121 (6, 12, 24 and 16 layers; Table A1) on RGB 100×50 crops.
- Fix: "the same design (3D convolution, 3D DenseNet, two Bi-GRU layers) at a shallower depth and with a word-level classifier instead of CTC".

### 11. Minor: the LinProVSR comparison crosses partitions without saying which
- Location: M06 "State of the art" ("The paper's 1.011% overlapped WER is 0.021 points (inference) from that figure").
- Evidence: LinProVSR's 24,750/8,250 split is 33 speakers × 750/250 utterances (inference), and its comparison rows are LipFormer's and Wu et al.'s overlapped-speaker numbers (1.45, 1.83). The split is therefore an overlapped-type split with 250 rather than 255 test sentences per speaker.
- Fix: Say this in the same sentence, or drop the 0.021-point gap and cite SIFLip's 0.79 on the LipNet division instead (Finding 1).

### 12. Minor: Wu et al. 2024 is listed as state of the art although LipFormer beats it on both partitions
- Location: M12 "State of the art"; table M12 cell.
- Evidence: Wu et al. report 1.83% overlapped and 10.21% unseen. LipFormer reports 1.45% and 9.64%, and SIFLip 0.79 and 6.23.
- Fix: Keep Wu et al. only as the best no-external-LM result with 255 test sentences per speaker, if that condition is the point, and say so.

### 13. Minor: process wording and internal names in published fields
- Location: extra.json and the row JSON (verification_status); Appendix; appended M06 table entry for this review.
- Evidence: verification_status names the bibliographic lookup service and a checking tool and gives quote-check tallies. Its open item describes how Zhang et al. 2021 was sourced rather than stating the fact. population_filters points to an internal key name. The Appendix describes the reading of pattern matches in process terms. The appended M06 table entry has a "subset" field holding a repository path and an internal key name.
- Fix: Rephrase as facts. For example, version check: "Sensors version of record, published online 2021-12-23 (article history)". DOIs: "DOIs of all references resolve". Open item: "Zhang et al. 2021 values are those of the target's Table 2". For the Appendix, "classified on reading". In the table entry, describe the subset in words ("the 29 prior GRID decoders of the M12 GRID protocol table").

### 14. Minor: the authors' own attribution of the fusion idea is not credited
- Location: Verdict and M06 body ("the paper cites neither").
- Evidence: Sec. 3.3 introduces MLFF as "An example is the fusing of multiple CNNs for feature aggregation ... [30]" (multi-level aggregation for salient-object detection). The authors present fusion as borrowed, not invented.
- Fix: Before the "cites neither" point, say that the authors attribute multi-CNN fusion to prior vision work (Sec. 3.3). The criticism then concerns missing lip-reading precedents.

### 15. Minor: M07 "not reported" is reasonable but could say what the decoder implies
- Location: M07 row; M12 body.
- Evidence: Sec. 3.5 describes LM-blended beam search in general terms. Sec. 4.3 and 4.4 name a TensorFlow CTC beam-search decoder, which takes no external language model (inference), so a no-LM condition is likely. The like-for-like LipNet rows would then be LipNet-NoLM (5.6% overlapped, 13.6% unseen).
- Fix: Keep not_reported. Add that, if no LM was used, the fair LipNet comparator is the no-LM row, which strengthens the point about mixed LM rows in Table 2.

## Checked and found correct
- Window: first public 2021-12 (online 23 December 2021); prior before 2021-06; [concurrent] 2021-06 to 2022-06.
- Population: 38 prior keys, minus 9 exclusions (2 surveys, 1 dataset, 2 enhancement, 1 statistics, 3 GRID-mention-only), gives 29 decoders. The mention counts match the appended audit: 3D convolution 14, overlapped 18, unseen 13, variability 8, seeds 0, deep 3D 1 (LRW experiment), parallel or multi-stream 9. All are labelled pattern match, with denominators, in the table and Appendix (see Finding 9 for the body).
- D3D (2018-10) and Multi-grained (2019-08): their designs and numbers are confirmed (78.0% against 83.0%; 82.98% against 81.70%). Neither appears among the target's 47 references.
- Model D to Model E: 10.286 to 5.059 (−5.227 points, −50.8%) and 8.529 to 1.011 (−7.518 points, −88.1%) are correct.
- Table 2 LM mixing (LipNet 4.800% with a character 5-gram LM against LipNet-NoLM 5.600%) is correct. Zhang et al. 2021 (Appl. Sci. 11(15):6975, doi:10.3390/app11156975, published July 2021) is correctly identified and labelled [concurrent]. The margins of 1.141 and 0.089 points are correct.
- The internal inconsistencies are real: word clips (Sec. 4.2 against 4.3); the train/validation gap (Sec. 4.5, larger than the baseline's and Models A and B's, smaller than Model D's, then "the lowest difference"); "no significant differences" with no test (Sec. 4.6); 10 M (Sec. 4.7) against 11.2 M (Sec. 4.7 conclusion and Table 1: 45.7 M − 34.5 M); and the retrained LipNet below its published result, with the authors' concession credited (Sec. 4.3).
- The quoted phrase "no significant differences" is exact. All DOIs are correct, as are the arXiv identifiers.
- The appended M06 and M12 topic tables are append-only relative to the published main branch: published keys and the leading entries of candidates and read_fulltext are unchanged, and only keys for this review were added.
- Body length is 6,852 characters. There is no Japanese, Chinese or Korean text and no tooling model name.
