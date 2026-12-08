# Evaluator: a language model separate from the writer

Review: multi-grained-spatio-temporal-modeling-for-lip-reading (Wang, BMVC 2019, arXiv:1908.11618, first public 2019-08). Evaluated 2026-12-08 against the target text (arXiv v2), the named papers' source texts, the three topic audits, notes.json, slots.json, extra.json, verdict.json and the reference list.

Counts: 2 major, 3 moderate, 6 minor (11 findings).

The body is near the 7,000-character limit. Each fix below is worded to cut as much as it adds. Finding 6 frees about 90 characters, and findings 1 and 2 use them.

---

## 1. Major: the LRW-1000 "reversal" of the fusion compares against a copied baseline

- **Location:** Verdict, sentence 2 ("both lose accuracy on LRW-1000 (Table 1)"); M06, paragraph 3 ("on LRW-1000 the two-branch model (36.48%) is 1.71 points below the ResNet-34 row (38.19%), a value copied from [3], Table 1 (inference)"); M06 verdict line ("small gains on one benchmark, reversed on the other"); verdict.json `short` ("reversed on LRW-1000") and `position` ("both lose accuracy on LRW-1000 against their reference rows").
- **Evidence:**
  - In the target's Table 1, both single-branch LRW-1000 cells carry the citation "[23]" ("ResNet-34 + Bi-GRU 81.70% 38.19% [23]"). The authors did not run them.
  - [3] trained those models under another protocol: 122×122 images cropped to 112×112 against the target's 88×88, and "All the networks are pretrained on LRW" (Sec. V-B).
  - The authors' own run of the same 3D+2D (ResNet-34 + Bi-GRU) model gives 33.78% (Table 2(b), "3D+2D (reproduced) 33.78%"). §4.4 says why it falls short: "we do not use the fully-connected layers in the model, and we also do not use three-stage training."
  - Against that same-protocol baseline, the two-branch + Bi-GRU row (36.48%) gains 2.70 points and the full model (36.91%) gains 3.13 points (inference).
  - Only the Bi-ConvLSTM loss (36.48 to 36.12, −0.36) compares two of the authors' own runs. So "both lose accuracy on LRW-1000" holds for one part, not two.
  - The review itself says Table 1 mixes baselines (M12 row, "mixed baselines") but still treats the mixed cell as like-for-like. Rule: "Don't compare numbers across different metrics or protocols as if like-for-like."
- **Fix (same length or shorter):**
  - Verdict: replace "both lose accuracy on LRW-1000 (Table 1)" with "on LRW-1000 the Bi-ConvLSTM loses 0.36 points and the fusion trails only a copied baseline (Table 1)".
  - M06: replace the LRW-1000 clause with "on LRW-1000 it is 1.71 points below the 38.19% copied from [3] (112-pixel input, LRW pre-training) but 2.70 above the authors' own 33.78% (Table 2(b); inference)".
  - M06 verdict line: replace "small gains on one benchmark, reversed on the other" with "small LRW gains, one LRW-1000 loss".
  - verdict.json `short`: replace "reversed on LRW-1000" with "LRW-1000 baseline copied". Change `position` to match.
  - Keep the 3.7-point DenseNet-3D point in M12. It shows the same mixing on LRW.

## 2. Major: the two benchmarks get state-of-the-art values under different conditions, and the same paper's LRW-1000 value is left out

- **Location:** Verdict, last sentence; M12 `**State of the art:**`; slots.json M12 `sota`; verdict.json `position`, last sentence; reference 5 annotation ("State of the art on LRW-1000").
- **Evidence:**
  - On LRW the review names SyncVSR [4]: 93.2%, trained with audio-token targets from vq-wav2vec (notes s1, s3).
  - On LRW-1000 it names SwinLip [5]: 48.09%, which uses no audio. The text then joins the two as "both without word boundaries", which hides the condition that decides the comparison.
  - The SyncVSR row the review already quotes (notes s1, "SyncVSR Transformer 157 93.2 ± 0.1 95.0 ± 0.0 58.2 ± 0.0") gives 58.2% on CAS-VSR-W1K, which is LRW-1000.
  - SwinLip's own Table 10 lists that 58.2% under "with Auxiliary Techniques … audio data was used", not under "with Word Boundary". It lists its own 48.09% only under "without Word Boundary" with no audio.
  - Under SyncVSR's condition, the gap on LRW-1000 is 21.29 points, not 11.18 (inference).
  - extra.json `open_items` records this choice, but the published text does not state the condition that differs.
- **Fix:** Use one condition for both benchmarks.
  - (a) Same paper, audio-token training: "Today [4] [later] reaches 93.2% on LRW and 58.2% on LRW-1000, trained with audio-token targets and without word boundaries." In M12, give the gaps as 9.86 and 21.29 points (inference) and keep SwinLip as the audio-free LRW-1000 value: "without audio, [5] [later] 48.09%".
  - (b) Or name an audio-free pair from SwinLip itself: 90.67% on LRW (Table 9, "SwinLip + DC-TCN (Ours) 90.67", no word boundary) and 48.09% on LRW-1000.
  - Either way, state the audio condition. Change "State of the art on LRW-1000" in reference 5 to "Best LRW-1000 result without word boundaries or audio".

## 3. Moderate: "both parts were new in lip reading" goes beyond the parallel-branch evidence

- **Location:** M06, last sentence ("Verdict: standard; both parts were new in lip reading"); Appendix, M06 visual-front-end entry ("All 179 prior decoders: parallel 2D/3D branch terms 3 …").
- **Evidence:**
  - Prior lip-reading decoders already fused parallel visual streams of one mouth video. Petridis et al., ICASSP 2017 (arXiv:1701.05847, Fig. 1 caption): "Two streams are used for feature extraction directly from the raw images. The first stream extracts features from the raw mouth ROI and the second stream from the diff mouth ROI … A BLSTM is used to fuse the information from both streams." Multi-view stream designs also exist (arXiv:1709.00443, 1710.07168).
  - All three are among the 69 prior hits of the broad parallel-branch term search over the 179 prior decoders (audit `whole_population.counts.prior.parallel_branches` = 69). The Appendix reports only the narrower 2D/3D search (3 hits).
  - Chung & Zisserman's LRW models MT and MT-3 ("Multiple Towers", w2594690981-lrw, Sec. 3) run one tower per frame. That is a boundary case the inclusion rule does not name.
  - The 2D/3D absence (0 of 179) survives: none of these streams pairs a 2D with a 3D trunk.
  - The target's own analogy is two-stream action recognition (§2, "similar to the popular two-stream architecture for action recognition [17]"), and the review does not credit it.
- **Fix:**
  - M06: replace "both parts were new in lip reading" with "the 2D/3D pairing and the ConvLSTM were new in lip reading".
  - Appendix: add one clause: "broader parallel-stream terms 69 prior (raw and difference-image or multi-view streams, none 2D with 3D; per-frame towers excluded)".

## 4. Moderate: the architecture is misdescribed against the usual approach

- **Location:** M06 `**Usual approach:**`, last sentence ("The paper runs both side by side with a sigmoid mask (Eq. 1)…").
- **Evidence:**
  - "Both" refers to the shallow 3D convolution and the 2D ResNet. The target does not run them side by side. It keeps the 3D stem shared in front of both branches: Fig. 1 caption, "a spatio-temporal convolution module followed by a two-branch structure"; §4.2, "The first convolutional layer has kernel of size 64 × 5 × 7 × 7 … In our model, the two branches are constructed by a 34-layer ResNet and a 52-layer 3D-DenseNet".
  - So the "2D" branch is the usual 3D+2D path ("the 34-layer ResNet frontend proposed in [12]", Table 1 caption), and the change is a DenseNet-3D trunk added beside it.
  - This also bears on the "parallel 2D and 3D branches" wording: the 2D branch is not purely 2D.
- **Fix (same length):** "The paper keeps that 3D stem, adds a DenseNet-3D trunk beside the ResNet-34, mixes them with a sigmoid mask (Eq. 1) and keeps spatial maps through the Bi-ConvLSTM."

## 5. Moderate: the M03 slot note states as fact what §4.2 does not say

- **Location:** slots.json M03 `note` ("The single-branch rows get no matching extra training (Sec. 4.2)."), shown in the 13-components table.
- **Evidence:** §4.2 says only: "For the two-branch models, we first train each individual branch to convergence, and then fine-tune the model end-to-end." It says nothing about how long the single-branch rows were trained. That they got no matching extra training is the reviewer's inference. No notes entry supports it, and it is not marked.
- **Fix:** "Two-branch rows add end-to-end fine-tuning to converged branches (Sec. 4.2); no matched-schedule single-branch row."

## 6. Minor: the standard-error argument uses the wrong test for a paired difference

- **Location:** M06, paragraph 4 ("On 25,000 LRW test clips 0.17 points is about 42 clips, under one standard error of 0.24 points at 83% accuracy (inference), yet §4.3 calls it significant.").
- **Evidence:**
  - The arithmetic is correct: 500 × 50 = 25,000 clips (§4.1); √(0.83·0.17/25,000) = 0.24 points.
  - But both models are scored on the same clips. Whether 0.17 points is significant depends on the paired disagreements (McNemar), not on the standard error of one proportion. The sentence implies a significance result it cannot show.
- **Fix (shorter, about 90 characters freed):** "On 25,000 LRW test clips 0.17 points is about 42 clips, with no test or spread (inference), yet §4.3 calls it significant."

## 7. Minor: two locations in [3] are wrong or ambiguous

- **Location:** M06, paragraph 3: "[3] (Sec. IV-C)" and "a value copied from [3], Table 1". Notes p3 and p4, and claims.md rows 5, 10 and 37.
- **Evidence:**
  - In arXiv:1810.06990, Sec. IV is "Dataset Statistics". The quoted sentence ("…extracting fine-grained features in the spatial domain…") is in Sec. V-C, "Recognition Results". The Bi-GRU sentence (p4) is in Sec. V-A.
  - The 38.19% is in [3]'s Table IV. "[3], Table 1" reads as [3]'s Table 1, which is the dataset comparison table.
- **Fix:** Change to "(Sec. V-C)" and "copied from [3], Table IV". Correct the notes locations.

## 8. Minor: a prior LRW decoder in the target's reference list is not named

- **Location:** Appendix, shared-population entry (prior LRW / LRW-1000 subset of 12).
- **Evidence:**
  - The target's Table 2(a) lists "Chung18 [6] 71.50%", citing Chung & Zisserman, "Learning to lip read words by watching videos", CVIU 2018.
  - That paper is not in the collection: the only article matching that title is a 2025 study citing it. The Appendix does not name it.
  - It is a journal extension of the LRW paper with its own results (71.5% against the conference paper's 61.1%), so it is not a version to merge silently.
  - Rule: "check the target's own reference list for priors missing from the ledger and name them (described through the target's citation, labelled)".
- **Fix:** Add one clause to the Appendix: "Missing from the collection and described through the target's Table 2(a): Chung and Zisserman (CVIU 2018), 71.50% on LRW, single path."

## 9. Minor: a banned word appears in JSON values

- **Location:** extra.json and multi-grained-spatio-temporal-modeling-for-lip-reading.json, `component_review.topics.{M06/word-lipreading-temporal-backend, M06/word-lipreading-visual-frontend, M12/lrw-word-accuracy}.usual_approach.tier` = "pattern-based term search (mention count)" (3 values in each file).
- **Evidence:** "pattern" is on the banned list for published text and JSON values. The review body and slots.json are clean.
- **Fix:** Change the value to "term search (mention count)" and regenerate the row.

## 10. Minor: the authors' own concession and their analogy are not credited

- **Location:** M06, paragraph 3 ("The motivation is the same group's…"); M12, paragraph 1.
- **Evidence:** §4.4 concedes "the mixed 3D-2D architecture still shows very strong performance" (notes t36). §2 names two-stream action recognition as the model for the design (t26). The review credits the §4.3 "marginally better" and §4.4 reproduction caveats but not these.
- **Fix:** Optional, if length allows. Change "The motivation is the same group's" to "The motivation (§2: two-stream action recognition) follows the same group's". If space is short, leave the §4.4 concession out.

## 11. Minor: the 3D+2D LRW value of [3] may not be independent

- **Location:** Appendix, M12 entry ("83.0% for 3D+2D [3]").
- **Evidence:** [3]'s Table I gives the LRW state of the art as "83.0% [20]", citing Stafylakis and Tzimiropoulos. Its Table III gives the same 83.0% for 3D+2D without saying whether the authors re-ran it. Listing it as a separate prior result alongside [6] may count one number twice.
- **Fix:** "83.0% [6] (also listed for 3D+2D by [3])".

---

## Checked and found correct

- **Stafylakis et al. 2018 [2]:** arXiv:1811.01194, first public 2018-11, so prior. Table 6 gives "V16 Not used 15.67". The network is V6's frame front end with the BiLSTM back end retrained without word boundaries, LRW only (Sec. 6.4–6.5), so 84.33% is like-for-like with the target. Its optical-flow runs (V9 and V10, Table 4) stack flow and frames as input channels (early fusion), not parallel branches, so they are not a counterexample.
- **Gaps and arithmetic:** 0.99 points over 83.34%. 1.28 points and 7.0% relative error reduction (18.30 to 17.02). The "1.6%" is 83.34 − 81.70 against the authors' own Petridis reproduction (Table 2(a): 82.00 published, 81.70 reproduced). The 0.34 margin over 83.0%. DenseNet-3D 81.70% against 78.0% in [3]'s Table III, a 3.7-point gap. 9.86 and 11.18 points. 42 clips.
- **Koumparoulis et al. 2017:** Stafylakis et al. name it as using convolutional LSTMs (Sec. 2). Its own Sec. 3.2 says "for this reason we didn't consider it". The quotes are exact. The collection-wide ConvLSTM search found nothing earlier in lip reading. Courtney's own related work lists only precipitation, gesture and violence-detection uses.
- **Concurrent works:**
  - Courtney & Sreenivas: preprint dated 10 April 2019 (arXiv:1904.04817), so concurrent and 4 months earlier. Table 1 gives "ResNet BiConvLSTM no 83.4%" and "yes 85.2%", without and with LRS2 pre-training; word boundaries unknown (Sec. 4.1).
  - Weng & Kitani: 2019-05, 84.07% with Kinetics pre-training, concurrent. Weng's earlier preprint (arXiv:1903.09616) is a two-stream I3D, concurrent.
  - Martinez et al.: 2020-01, 85.3% and 41.4% (also listed in SwinLip Tables 9–10), concurrent.
- **Target quotes:** "for the first time" (§1), "marginally better" (§4.3), "significantly improve" (§4.3), the error-rate wording (§4.3), Table 2 credited for the forward attention (§4.3), and the §5 state-of-the-art claim all match the text.
- **38.19% on LRW-1000:** Table 2(b), "3D+2D [23] 38.19%", is the same group's model, so the LRW-1000 state-of-the-art failure stands.
- **DOIs:** all 8 DOIs resolve to the correct landing pages: CVIU S1077314218303904, IEEE 8756582, ISCA ahn24, Elsevier S0925231225009610, ISCA stafylakis17, IEEE 9053841, ISCA koumparoulis17_avsp, IEEE 8461326.
- **Window:** prior before 2019-02, [concurrent] 2019-02 to 2020-02, [later] after, applied consistently.
- **Language and wording:** no Japanese, no process notes, no model names and no banned words in the body. The `[wiki: …]` labels and `wiki_commit` are allowed.
