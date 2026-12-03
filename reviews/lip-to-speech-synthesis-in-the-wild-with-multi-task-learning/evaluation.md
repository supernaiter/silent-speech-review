# Evaluator: a language model separate from the writer

Review: lip-to-speech-synthesis-in-the-wild-with-multi-task-learning.md (body 6,955 characters; gate 0 FAIL, 1 WARN for read budget). Checked on 2026-12-03 against: the target text (arXiv 2302.08841 v1, wiki copy), the released code at commit c9911a9, and the source texts of Michelsanti et al. 2020, Vougioukas et al. 2019, Mira et al. 2021, Facetron (v3 in the wiki, v1 from arXiv), SVTS, VCA-GAN, Oneata et al. 2021, Ma et al. 2021, the speech-unit paper [5], LipVoicer [6] and V2SFlow [8]. All nine DOIs were checked on Crossref and resolve to the stated works.

Count: 4 high, 9 medium, 7 low (20 findings).

---

## 1. High: the LRS3 "shrink" in the Verdict goes the wrong way
- **Location:** Verdict, sentence 3. The same sentence is in verdict.json `position`.
- **Evidence:** The authors' own LRS3 gap is 79.83 − 66.78 = 13.05 points (Table 3, notes r11/r12). Under one recognizer, [5] Table 1 gives 78.0 − 65.8 = 12.2. LipVoicer [6] Table 4 gives 82.4 − 57.4 = 25.0. So on LRS3 the lead holds in [5] and roughly doubles in [6]. It does not shrink. The sentence also sets an LRS3 figure (25.0) against an LRS2 starting point (33.37). On LRS2, part of the drop from 33.37 to 13.6 comes from a different SVTS model, not only from the recognizer: in [5] Table 2, SVTS has STOI 0.530 and ESTOI 0.331, against 0.491 and 0.291 in the target's Table 2.
- **Fix:** Rewrite as: "Under one named recognizer [5], the LRS2 lead over SVTS falls from 33.37 to 13.6 points against a stronger SVTS model; on LRS3 it stays at 12.2 [5] and is 25.0 in LipVoicer's re-test [6] (inference)." This is about the same length as the current sentence.

## 2. High: listener tests that show no gain over SVTS are left out
- **Location:** M12 State of the art; Where the claims outrun the evidence.
- **Evidence:**
  - [5] Table 4 (LRS3 MOS, 15 participants, Sec. 4): Multi-Task vs SVTS is naturalness 1.65 vs 1.98, intelligibility 2.29 vs 2.35, clearness 1.64 vs 1.95. The target is lower on all three.
  - [6] Table 2 (LRS3 MOS, 16 annotators per sample): intelligibility 2.21±0.08 vs SVTS 2.17±0.08, naturalness 2.20 vs 2.15, quality 2.01 vs 1.99. That is a tie.
  - The review cites only [6]'s LRS2 score against ground truth (2.07 vs 4.33). That number says nothing about the claimed advantage.
  - This is the strongest confound for the central claim: the WER lead, measured with an unnamed recognizer, does not show up in perceived intelligibility in either independent listener test.
- **Fix:** Replace the LRS2 MOS clause in M12 State of the art with: "listeners rate it no better than SVTS on LRS3: intelligibility 2.29 vs 2.35 [5], 2.21 vs 2.17 [6]." Add one clause to the Baseline strength bullet. Cut the LRS2-vs-ground-truth figure to stay within the character limit.

## 3. High: calling Sec. 3.1 "wrong" overstates the case
- **Location:** Verdict, sentence 2; first bullet of Where the claims outrun the evidence ("Attribution").
- **Evidence:**
  - Sec. 3.1 reads "most previous works [15, 2, 5, 16, 4] depend on the reconstruction loss (e.g., L1 and L2 loss)". The review's quote is exact.
  - Ref 2 (Vougioukas 2019) uses an L1 waveform reconstruction loss with λL1 = 150 (Sec. 2.4, Eq. 5).
  - Ref 5 (Mira 2021) uses an L1 power loss and an L1 MFCC loss (Sec. III, Eqs. 6–7).
  - Both therefore do depend on reconstruction losses. What the paper leaves out is that both add a perceptual loss through a pretrained speech encoder.
  - Neither encoder is an ASR model. Vougioukas uses a speech encoder "taken from the pretrained model proposed in [15], which performs speech-driven facial animation … trained in a self-supervised manner". Mira uses PASE, "trained in a self-supervised manner".
  - Neither source says the encoder is frozen.
  - Mira's ASR extractors are a reported negative result ("we experimented with multiple ASR models as feature extractors, but we found that they also did not improve results", Sec. III; quote verified). They are not a published design.
  - So "Both losses predate it" holds for the family (a feature loss through a pretrained speech network). It does not hold for the specific frozen-ASR variant.
- **Fix:**
  - Verdict: "…so Sec. 3.1, which lists refs 2 and 5 only as depending on the reconstruction loss, omits their perceptual loss through a pretrained self-supervised speech encoder."
  - Attribution bullet: replace "frozen speech-encoder feature loss" with "a perceptual loss through a pretrained self-supervised speech encoder".
  - M02 Usual approach: replace "frozen pretrained speech network" with "pretrained self-supervised speech encoder (none an ASR)".

## 4. High: "not video-only" needs the paper's own disclosure and a like-for-like check
- **Location:** Verdict, sentence 4; M07 section.
- **Evidence:**
  - test.py:151 is `sp_feat = sp_layer(mel[:, :, :, :50].cuda())`. The batch's own test mel is encoded, and the loader's `sp_mel` is discarded. Confirmed at c9911a9.
  - train.py:385 uses the same call in validation, and train.py:308 keeps the best validation STOI checkpoint. So checkpoint selection also uses the scored utterance's own audio.
  - The paper already says the system takes audio at test: "the speaker embedding [16, 18] is obtained by encoding random short audio clip of the same speaker" (Sec. 4.2.2). What it does not disclose is that the clip comes from the scored utterance.
  - The paper links no code. The repository was first committed on 2023-05-01, after the paper, and test.py has not changed since.
  - The practice has precedent, so this is not like-for-like across comparators:
    - SVTS uses "the corresponding clip's audio" on LRW (notes s2).
    - Oneata et al. 2021 (arxiv-2105.09652, prior, read in the M07 audit) state that Lip2Wav's multi-speaker setting extracts "the speaker embeddings … from test utterances".
    - So in Table 4, Lip2Wav and SVTS are also conditioned on test audio. VCA-GAN, which works "without the prior knowledge of speaker information such as speaker embeddings" (VCA-GAN Sec. 1), and End-to-end GAN are video-only.
    - In LipVoicer's re-test, the comparator (LipVoicer) uses no audio.
- **Fix:** Verdict: "At test the speaker embedding, disclosed as a same-speaker clip (Sec. 4.2.2), comes from the scored utterance's own first 0.5 s (released test.py), as in Lip2Wav [Oneata et al.] and SVTS on LRW. The comparisons with VCA-GAN and LipVoicer are therefore not like-for-like." In M07, state why the verdict is "standard" (see finding 9).

## 5. Medium: the table states a run count the paper does not give
- **Location:** slots.json M03 `choice` "One run per setting…" and `field` "Single training run"; the 13-components table, row M03.
- **Evidence:** The paper reports no seeds, runs or spread (notes u4). The code default `--seed 1` (c3) is a default, not a run count.
- **Fix:** Change the choice to "Runs not stated; ASR loss switched on late" and set `field` to the usual design without a count.

## 6. Medium: known-item recall leaves out the target's ref 17
- **Location:** Appendix, population paragraph ("7 of 7") and M02/M12 "Known-item recall 1.0"; audits `known_item_recall_<slug>`.
- **Evidence:** The target cites eight video-to-speech systems: refs 2, 3, 4, 5, 15, 16, 17 and 18 (Sec. 2: "[16, 5, 4, 17]"). The seed list drops 17 (Hong et al. 2021), which is not in the population.
- **Fix:** "Known-item recall 0.875 (7 of 8; missed: the target's ref 17 [11])."

## 7. Medium: the exclusion reasons add up to 111, not 109
- **Location:** Appendix, population paragraph.
- **Evidence:** The text gives 42 + 25 + 17 + 12 + 7 + 7 + 1 = 111. population.json `excluded_by_reason` gives 6 for "recognition or lip-reading application" and 6 for "dataset, review or perception study", which sums to 109.
- **Fix:** Change both 7s to 6.

## 8. Medium: the two same-group priors can be classified
- **Location:** Appendix ("Two same-group earlier systems are unclassified"); M02/M07/M12 denominators; audits (the reason given there is "without a folder").
- **Evidence:**
  - The only reason recorded is that neither paper has a folder in the corpus. That does not justify leaving out same-group priors, which the rule requires to be counted.
  - VisageSynTalk is openly available (arXiv 2206.07458), and its published review (REVIEWS/reviews/visagesyntalk-…/README.md) reports a MOS study with "20 GRID samples rated by 16 participants" and speaker identity taken from video ("visage") features, with no reference audio.
  - Classifying it changes M12 to 14 listener tests of 24 and M07 to 2 face- or video-derived embeddings. Hong et al. 2021 (TASLP) also needs a classification, or an explicit statement that the base is 23 of 25 known priors.
  - The phrase "Two same-group earlier systems without a folder" in the audit JSON is process wording.
- **Fix:** Classify both from their open texts, then update the counts in M07, M12, slots.json and the Appendix. If Hong 2021 stays open, state "23 of 25 prior systems classified" and drop the folder wording.

## 9. Medium: the M07 verdict has no stated reason, and the slot name differs from the table
- **Location:** M07 section ("Verdict: standard."); slots M07.
- **Evidence:**
  - The usual approach given is "no use-time speaker input" (18 of 23). The target departs from it, yet the section says "standard" without explaining why.
  - The section heading reads "Lexicon and auxiliary information", while the table reads "Lexicon and LM".
- **Fix:** Add a short reason: "standard: an audio reference has 4 prior uses, and taking it from the test utterance has precedent in Lip2Wav and SVTS on LRW." Use one slot name in both places.

## 10. Medium: the ablation does not isolate the multi-task gain, and one gain is credited to the wrong change
- **Location:** M02 evidence paragraph; M07 paragraph ("the 6.52-point WER gain credited to the new embedding").
- **Evidence:**
  - Table 1's "− Feature-level C.S." row (84.27) is the full model minus the CTC loss, so it still contains the Conv1D and speaker-embedding changes. In the cumulative path, those changes alone are worth 76.40 → 68.80 = 7.60 points.
  - The authors credit "about 10%" (93.91 → 84.27, Sec. 4.3) to output-level supervision. Of that gain, the architectural changes cannot be separated out (inference).
  - The SVTS baseline was retrained by the authors (Sec. 4.4), and nothing says it got the same training budget or tuning.
  - Sec. 4.3 credits the 75.32 → 68.80 step to changing "the injection location of speaker embedding". The baseline already has a speaker embedding, so "the new embedding" is the wrong description.
- **Fix:** Add one clause to the M02 paragraph: "the text-free row (84.27%) also carries the synthesizer and embedding changes, so the 'about 10%' credited to output-level supervision (Sec. 4.3) is not isolated (inference)." In M07, say "credited to moving the embedding".

## 11. Medium: the lip-reading rebuttal relies on concurrent work when a prior is available
- **Location:** Where the claims outrun the evidence, third bullet ("Lip reading").
- **Evidence:** The 14.6% LRS2 lip reader (Ma et al. 2023, used by [6]) is concurrent with the target. The target's own ref 9, Ma et al. 2021 (arxiv-2102.06657, Feb 2021, prior), reports LRS2 visual-only WER of 37.9% with a Transformer LM ("we achieve a WER of 37.9 %", Results on LRS2 / Table 2). This judges the "comparable" claim at the target's own date.
- **Fix:** "…rests on a 2018 system at about 65% WER; its own ref 9 had reached 37.9% on LRS2 (Ma et al. 2021)." Drop the concurrent figure, or keep it labelled as current.

## 12. Medium: the "lowest WER" quote is in Sec. 1, not the Abstract
- **Location:** Fourth bullet ("Abstract versus Table 4"); notes t27 loc.
- **Evidence:** "contains correct contents with the lowest Word Error Rates (WERs) compared to the previous state-of-the-art methods" is in Sec. 1, last paragraph. The abstract does not contain it. The authors themselves describe LRW as "comparable performances with the state-of-the-art methods" (Sec. 4.4), and that should be credited. In addition, the target's LRW WERs for VCA-GAN (32.07), End-to-end GAN (41.31) and SVTS (12.53) differ from SVTS's own table (37.07, 42.60, 13.40) even though STOI, ESTOI and PESQ are identical. The recognizer behind the target's Table 4 rows is therefore unexplained, and Lip2Wav's row uses the Google API.
- **Fix:** Rename the bullet "Introduction versus Table 4", cite Sec. 1, and add "which Sec. 4.4 itself calls comparable". Optionally add a question on why the Table 4 WERs differ from those reported by SVTS.

## 13. Medium: the state-of-the-art lines in M02 and M12 do not compare like with like
- **Location:** M02 and M12 State of the art; table cells M02 and M12.
- **Evidence:**
  - V2SFlow-A's 28.5% (Table I; same Ma et al. 2021 recognizer, same 2.5% ground truth, SVTS unseen split; verified) comes with a frozen AV-HuBERT Large encoder, HuBERT-unit targets, a flow decoder and HiFi-GAN, while the target uses Griffin–Lim. The gap is therefore not an M02 gap.
  - The closest training-supervision comparison under the same recognizer is the speech-unit model of [5]: 50.2% vs 65.8% on LRS3 (Table 1) and 44.8% vs 57.8% on LRS2 (Table 2).
  - V2SFlow-V, which uses video-derived speaker information, also reaches 28.5%.
  - The M12 state-of-the-art line is a re-test of the target, not the best evaluation protocol.
  - The M12 cell "re-test LRS3 WER 57.4%, MOS 2.07" mixes an LRS3 WER with an LRS2 MOS.
- **Fix:**
  - M02: add "with an AV-HuBERT encoder and HiFi-GAN vocoder; with text replaced by speech units alone, [5] reaches 50.2%."
  - M12: name the best protocol (for example, [6]'s 16-annotator MOS with screened annotators and a public recognizer) and label the datasets in the cell ("LRS3 WER 57.4%; LRS2 MOS 2.07").

---

## 14. Low: Facetron's text loss is a separate pretraining stage
- **Location:** M02 Usual approach ("2 add a text loss on the visual features [2], [7]"); Reference 7 note.
- **Evidence:** Facetron v3, Sec. IV-A: "the lip encoder is trained beforehand because the lip-reading task requires too much time for training". arXiv v1 (2021-07) also describes "the pre-trained LipNet" lip encoder trained with CTC. Only vid2voc trains the text loss jointly with synthesis.
- **Fix:** "2 add a text loss on the visual encoder, jointly in vid2voc [2] and as CTC pretraining of the lip encoder in Facetron [7]." The count under the inclusion rule stands.

## 15. Low: the vid2voc comparison lacks its condition and mixes metrics
- **Location:** M02 evidence paragraph.
- **Evidence:** 0.448 → 0.455 is GRID speaker-dependent ESTOI (Table 3; speaker-independent is 0.214 → 0.227). The target is then quoted in WER. On the same metric, the target's step is ESTOI 0.291 → 0.312 (Table 1).
- **Fix:** "raised speaker-dependent GRID ESTOI only from 0.448 to 0.455 [2]; here ESTOI rose from 0.291 to 0.312 and WER fell from 93.91% to 76.40% on LRS2 (Table 1)."

## 16. Low: process wording in published text and JSON
- **Location:**
  - Body: "hits checked" (M02, M07 and M12 Usual approach).
  - Appendix: "prior hits are checked in text" and "checked passage [7]".
  - Reference 7 note: "(checked passage)".
  - extra.json `verification_status.open_items`: "every prior hit checked in text", "left unclassified".
  - Audits: "without a folder".
- **Evidence:** These are notes on our own process, which are banned in every published field.
- **Fix:** Delete them. The tier "pattern match (unique studies)" is enough. In the Appendix, say "[later] and [concurrent] counts include mentions". Removing "hits checked" three times saves about 50 characters toward fixes 1–4.

## 17. Low: neither source says the speech encoder is frozen
- **Location:** M02 Usual approach; Reference 3 note ("frozen speech-encoder perceptual loss"); notes v1/e1 wording.
- **Evidence:** Vougioukas writes "taken from the pretrained model"; Mira writes "the pre-trained PASE model". Neither uses "frozen".
- **Fix:** Use "pretrained".

## 18. Low: the baselines were retrained on LRS2 only
- **Location:** M12 paragraph ("The authors retrained both baselines (Sec. 4.4)").
- **Evidence:** Sec. 4.4: "we train VCA-GAN [4] and SVTS [18] on the LRS2". It is not stated whether the LRS3 rows in Table 3 were retrained (notes r10, r11).
- **Fix:** "The authors retrained both baselines on LRS2 (Sec. 4.4); the source of the LRS3 baseline rows is not stated."

## 19. Low: LipVoicer's year and missing page ranges
- **Location:** M12 State of the art "(2023)" and the table cell "(2023)", against Reference 6 "ICLR 2024"; References 9 and 7.
- **Evidence:** The first public version is June 2023 (concurrent; correctly labelled), and the venue is ICLR 2024. Crossref gives SVTS pp. 1836–1840 and Facetron pp. 281–285, and both are missing from the references. All nine DOIs resolve correctly: ICASSP target, Interspeech 2020-1026, 2019-1445, TCYB 53(6) 3454–3466, Interspeech 2023-194, EUSIPCO 2023, Interspeech 2022-10770, TASLP 29 3654–3667, and LNCS 452–468.
- **Fix:** Write "2023 preprint, ICLR 2024" once in the references, or keep the year consistent everywhere. Add the two page ranges.

## 20. Low: what is confirmed (no change needed)
- Dating window: target 2023-02; prior before 2022-08; [concurrent] 2022-08 to 2023-08.
  - Correct: [5] (2023-05) and [6] (2023-06) are [concurrent]; [8] (2024-11) is [later]; SVTS (2022-05) and VisageSynTalk (2022-06) are prior.
- Re-scored numbers are exact:
  - [5]: LRS2 57.8 vs 71.4 and LRS3 65.8 vs 78.0, with the recognizer of Ma et al. 2021 (ground truth 4.2% LRS2, 2.5% LRS3).
  - [6]: LRS3 57.4 vs 82.4 with Ma et al. 2023 (ground truth 1.0%), on SVTS's LRS3 test files; SVTS outputs were supplied by its authors and the target was retrained by LipVoicer.
  - V2SFlow-A: 28.5%, the same recognizer as [5].
- Quotes are exact apart from line breaks and an initial capital: Sec. 3.1 "depend on the reconstruction loss", Sec. 4.2.2 "random short audio clip of the same speaker", the Mira Sec. III quote, and "comparable performance with the visual speech recognition tasks".
- M12 "behind": 13 of 23 priors ran a listener test, VCA-GAN was read, and the ≥3 rule is met. But VCA-GAN's MOS was on constrained GRID, with 20 samples per method and 12 participants. Name the yardstick as "best comparable" only if a prior listener test on unconstrained speech exists among the 13; otherwise say the 13 are mostly constrained-corpus tests. Finding 8 raises the count to 14 of 24. The review stated no run count elsewhere.
