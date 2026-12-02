# Evaluator: a language model separate from the writer

Review: learn-an-effective-lip-reading-model-without-pains (target arXiv:2011.07557v1, 15 Nov 2020). Checked against the target text and rendered tables, the released code copy in the work folder (scripts/prepare_lrw1000.py, README.md, main_visual.py; commit be10b20, 2025-09-12), the source texts of the cited papers in the wiki, tools/pop_all.json and tools/lrw_win.json, the five audits, slots.json, verdict.json, extra.json, the row and the bib. Gate run on the current files: 0 FAIL, 1 WARN (read budget), body 7,000 characters.

Confirmed as written: the first-public date (2020-11) and the window (prior before 2020-05, [concurrent] 2020-05 to 2021-05); Ma et al. 2020 [7] (arXiv v1 13 Jul 2020) as [concurrent] and Martinez et al. 2020 [2] (arXiv 2001.08702) as prior; the abstract arithmetic (55.7 - 46.5 = 9.2; 55.7 - 38.2 = 17.5); the M03 sums (single gains 0.3 + 0.5 + 0.5 + SE 0.4 + alignment 0.5 = 2.2 against 85.0 - 83.7 = 1.3 combined); 85.0% against 85.3% and 87.9%; 88.4% against 88.08% (100 - 11.92, [4] Table 6, V15) and Table 5's 88.8%; Ma 2022 90.4% / 92.1% (Table 3, "w/o S.D., Scratch"); SyncVSR 93.2 ± 0.1 (three random seeds); the code facts (window centred on annotated start and end, line 100-106; words over 40 frames filtered, line 35; trn / val / tst, line 130); the same-group status and single authorship of [12]; every quoted phrase ("always performs better", "exactly the same conditions", "our particular setting on LRW-1000 and the learning rate schedule", "For the ﬁrst time"); all twelve journal and conference DOIs (Crossref titles match); no Japanese, model names, process notes or banned wording in the md, JSON, row, refs, bib, verdict or slots.

Severity counts: high 2, medium 5, low 9 (16 findings).

---

## 1. High: label smoothing is not absent from the 25 prior LRW decoders

- Location: Verdict sentence 2; M03 Usual approach ("0 of 25 prior LRW / LRW-1000 decoders name mixup or label smoothing"); M03 paragraph ("label smoothing in 3 of 212 prior sentence-level decoders"); Appendix M03 ("label smoothing 0", "label smoothing 3"); slots.json M03 (`field`, `matched` 25, `note`); verdict.json `position`; M03 audit `usual_approach_<slug>` note.
- Evidence: WAS, arxiv-1611.05358 (cited as [13]), is in the prior LRW subset of 25 (tools/lrw_win.json `ids.prior`, first entry) and states in Sec. 3.5: "The network is trained using stochastic gradient descent with a batch size of 64 and with dropout and la-bel smoothing." The regex `label[- ]smooth` missed it because the line break splits "la-/bel". A whitespace- and hyphen-normalised rerun over the 212 prior IDs gives label smoothing in 4 (arxiv-1611.05358, arxiv-1809.02108, arxiv-1810.00108, arxiv-1811.05250), mixup in 0, cosine in 1 (arxiv-2001.08702). The M03 sentence also reads as if 212 were the count of sentence-level decoders, but 212 is the whole prior lip-reading population. WAS reports an LRW result (76.2%), which this review itself cites, so the LRW-subset count changes as well as the whole-population count.
- Fix (word count about the same): Verdict: "mixup and SE were absent from the 25 prior LRW / LRW-1000 decoders and label smoothing appears once [13] (Appendix), but each adds under a point" (drop "in single runs" here; see finding 12). M03 Usual: "0 of 25 prior LRW / LRW-1000 decoders name mixup, 1 label smoothing [13], 1 a cosine schedule [2] ...". M03 paragraph: "label smoothing in 4 of 212 prior decoders, all trained on sentences ([13], [8], [9]; Appendix)". Appendix M03: "label smoothing 1 ([13], used)"; "Whole population prior 212: mixup 0, label smoothing 4 (all sentence-trained, used)". slots M03 `matched` 24, `note` amended. Add a notes entry for the WAS quote. Verdict stays standard.

## 2. High: M05 calls a 5-of-25 minority design the usual approach

- Location: M05 Usual approach; slots.json M05 (`field` "Aligned mouth crop, prior n=25", `matched` 5); 13-components table row M05; M05 audit `usual_approach_<slug>`.
- Evidence: the audit note says alignment is "used before the crop in 5 on reading, other sense or reference only 3 ... the remaining 17 crop the mouth without naming alignment". So 20 of 25 crop without alignment. The target says the same in §4.2: "In most existing methods, the lip region is cropped by a ﬁxed-size rectangle". A design in 5 of 25 cannot be the usual approach under the verdict rule, and the table cell "(pattern match 5)" next to "Usual approach" says otherwise.
- Fix: "**Usual approach:** a mouth crop without alignment in 20 of 25 prior LRW / LRW-1000 decoders; 5 align first, among them [2] and [10] (pattern match, read; Appendix)." About the same length. slots M05 `field` "Mouth crop without alignment, prior n=25", `matched` 20; keep standard and say why in one clause: the target follows the strongest prior recipe [2], not the majority.

## 3. Medium: the LRW-1000 window is framed as test-time timing unique to the target, and inferred for every row from a 2025 commit

- Location: M05 last sentences ("every LRW-1000 row uses test-time word timing on a reduced test set (inference). Verdict: standard; no comparator shares this protocol."); Verdict sentence 4; slots M05 `note`; row `limitations`.
- Evidence: the code facts hold: prepare_lrw1000.py line 35 keeps `data[2]-data[1] <= self.padding` (40), lines 100-106 centre the window on `(op + ed) / 2`, line 130 loops over trn / val / tst. But every LRW-1000 system uses the annotated word times at test, because the public release defines each sample by them. [7] evaluates on "the publicly available version of the database (which provides the cropped mouth regions)" (notes c1d), and LRW itself is a fixed window centred on the word, which is the target's stated model for the setting (§3: "to make it similar to the data in LRW"). What is specific to the target is (a) extra context frames beyond the official extents and (b) the removal of words over 40 frames from the test set. Also, the code is a 2025-09-12 commit whose README numbers differ from Table 5 (86.2 / 48.3 against 85.0 / 48.0, k4), so it may not be the code behind the paper's rows. The size of the reduced test set has not been computed (extra.json open item).
- Fix (same length): "The released code (2025 commit) places the window from the annotated times on all three splits and drops words over 40 frames (scripts/prepare_lrw1000.py), while words last up to 2.25 s [7]: the LRW-1000 rows add context beyond the official extents on a smaller test set than the public crops of [7] (inference). Verdict: standard."

## 4. Medium: the Verdict credits the LRW-1000 baseline to the window alone and leaves out that word boundaries carry most of both headline gains

- Location: Verdict sentence 4 ("The window ... lifts that baseline above Table 5."); verdict.json `short` ("LRW-1000 gain rests on the window"); row `en.summary`.
- Evidence: the paper has no LRW-1000 run without the window. The authors attribute the ResNet-18 gain to "our particular setting on LRW-1000 and the learning rate schedule" (§4.1, t17), which the review quotes in M05. From the authors' own baselines, word boundaries alone give 86.5 - 83.7 = 2.8 of the 4.7 LRW points and 53.6 - 46.5 = 7.1 of the 9.2 LRW-1000 points (Table 3, t10). These are the decisive numbers against the abstract's "easy-to-get reﬁnements" framing, and the review does not state them.
- Fix: replace Verdict sentence 4 (about 115 characters) with "Word boundaries alone give 2.8 of the 4.7 LRW points and 7.1 of the 9.2 LRW-1000 points (Table 3, inference)." (about 110). verdict.short: "...; LRW-1000 baseline rests on the window and schedule, most headline gain on word boundaries." (keep it at 200 characters or fewer).

## 5. Medium: Transformer row = WAS stated as a fact on a single value match

- Location: M06 paragraph 2 ("its 76.2% is the LRW figure of WAS, pre-trained on extra BBC data [13], [14] (inference)").
- Evidence: the paper does not name the source of the Transformer∗ row (u3). WAS is an LSTM attention encoder-decoder, not a Transformer. The row's LRW-1000 value, 44.5%, cannot come from WAS, which predates LRW-1000 (2018-10). Only the LRW value matches (p1d, p9). extra.json already records "matched to WAS by value only", but the text does not say so. The failure of "exactly the same conditions" follows from the Table 2 caption asterisk (t8) alone.
- Fix (saves about 40 characters): "... fails on Table 2, whose Transformer row is existing work; its 76.2% matches WAS on LRW [13] (inference)." Drop "pre-trained on extra BBC data" and [14] here, or keep [14] for the pre-training only if the characters allow.

## 6. Medium: [2] does not show back-end rankings flipping, and its row is "TCN"

- Location: M06 paragraph 2 ("[2] showed back-end rankings flip with length augmentation (BGRU 84.60% fixed, 82.40% variable; MS-TCN 85.30% variable)").
- Evidence: [2] Table 2 rows are "ResNet18 + BGRU Fixed Length Training 84.60", "... BGRU Variable Length Training 82.40" and "ResNet18 + TCN Variable Length Training 85.30". The TCN beats the BGRU under both regimes, so nothing flips. What [2] shows is that the BGRU loses 2.2 points under the variable-length training that the TCN recipe relies on. The row label is "TCN", not "MS-TCN".
- Fix (same length or shorter): "In [2] the BGRU lost 2.2 points under the variable-length training its TCN used (84.60% vs 82.40%; TCN 85.30%); the regime of the 83.4% MS-TCN is not stated."

## 7. Medium: Table 5 understates the [concurrent] comparator [7], and the review misses it

- Location: M12 paragraph; Questions for the authors.
- Evidence: target Table 5 lists Ma et al. [13] at 87.7% LRW and 43.2% LRW-1000. In [7] these are the Student 4 and Teacher rows. Its best single models are 87.9% (Student 3, c1c) and 45.3% (Student 1, c1d), with ensembles of 88.5% / 46.6%, and the same values appear in arXiv v1 (13 Jul 2020; abstract ensemble 88.6%), so the gap is not a version effect. This matters for the abstract's "comparable and even surpass" claim. On LRW without boundaries the target's 85.0% trails [7]'s best single model by 2.9 points, not 2.7. On LRW-1000 the 48.0% exceeds 45.3% only under the target's own window protocol (finding 3).
- Fix (about +85 characters; offset by finding 5): add to M12 "Table 5 lists [7] at 87.7% and 43.2%, below its best single models (87.9%, 45.3%)." Add a notes entry for the Table 5 Ma row (the t14 quote covers only the Zhang row).

## 8. Low: Appendix M06 says SENet appears only in the reference list of [12]

- Location: Appendix M06 front end ("SENet-inspired attention mask 1 on reading ([12], same group, SENet only in its reference list)").
- Evidence: arxiv-1810.06178 names SENet in its body four times, for example Sec. II-B, "inspired by the chanel-wise mask of SENet [10]" (the review's own notes p12), and "This method is inspired by FPN [9] and SENet [10]." Only the phrase "squeeze-and-excitation" is confined to the reference list. The M06 body sentence on [12] is accurate.
- Fix: "(… same group; the squeeze-and-excitation phrase only in its reference list)".

## 9. Low: [concurrent] label smoothing and SE are left out of the Appendix

- Location: Appendix M03 ("[Concurrent] 10: mixup 1 ([7]), cosine 3"); Appendix M06 ("[concurrent] SE in a back end 1").
- Evidence: tools/lrw_win.json counts label smoothing 3 hits among the [concurrent] 10 (SpotFast, arxiv-2005.10903, "label smoothed cross entropy loss with the smoothing parameter of 0.1" on LRW, notes c3). MobiLipNetV3 (isca-koumparoulis20-resource, Interspeech 2020, TCD-TIMIT) adds "a squeeze-and-excitation unit" to a VSR front end (Sec. 2.3) and is missing from the 610-study population altogether. Both are [concurrent], so no verdict changes.
- Fix: Appendix M03 "[Concurrent] 10: mixup 1 ([7]), label smoothing 3 hits, cosine 3"; Appendix M06 "[concurrent] SE in a back end 1; SE in a front end 1 outside the LRW subset (MobiLipNetV3, TCD-TIMIT)". The Appendix does not count toward the body limit.

## 10. Low: "none compares training tweaks" is too broad for [4]

- Location: Appendix M03 ("Design comparisons on LRW before 2020-05: [14], [4], [15]; none compares training tweaks"); the "For the ﬁrst time" bullet ("new is the training-tweak axis").
- Evidence: [4] compares dropout, batch normalisation and temporal pooling (V11-V15, Table 5 of [4]). Table 2 of the target makes the same kind of comparison ("GRU w/o droppout"). What is new is mixup, label smoothing and learning-rate schedules. For fairness, [6] [later] describes the target as "the only similar study that exists" (Sec. 1, notes l1e).
- Fix: "none compares mixup, label smoothing or learning-rate schedules". In the bullet: "new is the comparison of mixup, label smoothing and schedules". Similar length.

## 11. Low: the SOTA lines leave out a deciding training condition of SyncVSR

- Location: M06 and M12 State of the art ([11]).
- Evidence: SyncVSR's targets are "tokens from vq-wav2vec [49]", a quantiser pre-trained on external audio. So the result is not from LRW data alone, although no extra video is used. The M06 line says only "trained with audio-token targets"; the M12 line gives no training condition. Under the like-for-like rule this condition decides the comparison with a target that uses no audio and no pre-training.
- Fix: M06 "... a Transformer with targets from a pre-trained audio tokenizer (vq-wav2vec)"; M12 replace "mean of three seeds (inference)" with "three seeds, pre-trained audio-token targets" (the chance figure stays as inference).

## 12. Low: "single runs" is asserted where the paper only reports no run count

- Location: Verdict, M03 ("single runs"), M06 ("single runs"), 13-components table M12 "Top-1, single runs", slots M03 / M06 / M12 notes, row `key_result` and `limitations`.
- Evidence: the paper gives no seed, run count or spread (u1), and the code sets no seed (u6). Neither says each row is a single run. The M12 Usual approach uses the correct form ("no run count").
- Fix: "no run count" (the same length) throughout, or mark it once "(inference)".

## 13. Low: "the gains do not add up" holds on LRW only

- Location: slots M03 `note`; row `en.limitations` ("per-trick gains of 0.3 to 0.8 points do not add up").
- Evidence: on LRW-1000, SE 0.3 + mixup 0.8 + label smoothing 0.5 + cosine 0.1 = 1.7 against a combined 48.0 - 46.5 = 1.5 (Tables 1, 4, 5). That is nearly additive. The 2.2 against 1.3 gap is LRW only, and the body already scopes it correctly.
- Fix: "do not add up on LRW (2.2 against 1.3 points)".

## 14. Low: the attribution of the 38.2% skips the paper's own Table 5 attribution

- Location: Where the claims outrun the evidence, bullet 1 ("38.2% is the BiGRU model of [3]").
- Evidence: Table 1 marks the row only as existing work (u3). Table 5 attributes 38.2% to Stafylakis et al. 2017 [11 in the target] ("ResNet-34 BiLSTM ... 83.5% 38.2%"). [3] reports 38.19% (p5). The review's attribution is reasonable but stated more firmly than the paper allows.
- Fix: "38.2% is a literature value (Table 1; 38.19% in [3]), not the authors' 46.5% baseline (Tables 1, 3)." About the same length.

## 15. Low: the M05 state of the art gives no LRW-1000 value

- Location: M05 State of the art.
- Evidence: the M05 argument is about LRW-1000, but the line cites only [6] on LRW. [11] reports 58.2 ± 0.0 on CAS-VSR-W1K (LRW-1000), mean of three seeds (l2), which the review already uses elsewhere.
- Fix: "[11] [later] (2024): 58.2% on LRW-1000 (three seeds); [6] 90.4% on LRW from aligned crops." Offset by trimming "[later] (2022)" wording.

## 16. Low: reference [4] prints the volume in the page position

- Location: References 4; bib `stafylakis2018pushing`.
- Evidence: Crossref for 10.1016/j.cviu.2018.10.003 gives volume 176-177, pages 22-32. The reference reads "2018, 176-177" with no pages, the bib has no `pages` field, and the target cites "vol. 176, pp. 22–32".
- Fix: refs.json volume "176-177", pages "22-32".

---

Character balance for the body fixes (findings 1-7, 11, 12, 14, 15): finding 5 saves about 40 characters and finding 6 about 15; finding 4 is neutral; findings 1 and 7 add about 35 and 85. To stay within 7,000, also shorten the M12 State of the art line (finding 11 replaces "mean of three seeds (inference)") and cut "(8 mention hits, 0 unclassified; Appendix)", which finding 2's rewrite replaces. Findings 8-10, 13 and 16 are outside the counted body.
