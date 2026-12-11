Evaluator: a language model separate from the writer

# Evaluation: DiffV2S (arxiv-2308.07787-diffv2s)

Sources checked: target arXiv v1 text (`papers/arxiv-2308.07787-diffv2s/source/sc_text.txt`, sha256 matches `extra.json`) and the ICCV open-access text (`cvf23-choi_diffv2s`); ReVISE (arxiv-2212.11377), Intelligible (arxiv-2305.19603), V2SFlow (arxiv-2411.19486), Faces-to-Voices (arxiv-2503.16956), Facetron (arxiv-2107.12003), RobustL2S (arxiv-2307.01233); published topic tables on silent-speech-review origin/main (1c2bedc): `components/M06/video-to-speech-one-to-many-decoder.json`, `components/M06/video-to-speech-flow-matching-decoder.json`, `components/M06/video-to-speech-synthesis.json`, `components/M07/reference-speaker-conditioning-at-inference.json`; Crossref for all six DOIs; the arXiv API for all seven first-public dates. check_review.py on the work dir: 0 FAIL, 1 WARN (11 papers read besides the target), body 6,808 characters.

Verified as correct: all Table 1, 3 and 4 numbers quoted from the target (39.2%, 52.7% vs 52.3% in Sec. 5.1.1, 0.608/0.625/0.770, 40.7/39.2/38.4, 0.581/0.625 vs 0.623, 0.283 ESTOI, T = 1000 with DDIM, λ = 1000, 20 samples × 15 raters, one A6000); ReVISE 33.9% and SVTS-L 81.5% (Table 1); Intelligible 50.2% → 29.8% and 2.5% on real LRS3 audio; V2SFlow-V 28.5%, DiffV2S 39.2%/0.627, 0.664 and 0.587 (w/o cs); Faces-to-Voices 30.45% vs 41.07% and GE2E 0.650 vs 0.621; the <!--calc--> tenth-of-the-gap figure ((0.625−0.608)/(0.770−0.608) ≈ 0.105). Chronology labels are right: ReVISE 2022-12-21 is prior, Intelligible 2023-05-31 and LipVoicer 2023-06-05 are [concurrent], V2SFlow 2024-11-29 and Faces-to-Voices 2025-03-21 are [later] (target 2023-08-15).

**ICCV DOI correction: correct.** 10.1109/ICCV51070.2023.00718 resolves in Crossref to the DiffV2S title, authors Choi/Hong/Ro, pp. 7778-7787. The wiki manifest of `cvf23-choi_diffv2s` holds 10.1109/ICCV51070.2023.00618, which Crossref gives as "Representation Disparity-aware Distillation for 3D Object Detection" (pp. 6692-6701). The review is right to use 00718. The wiki manifest still needs the correction, but that is outside this review.

**M06 "ahead": the verdict holds.** None of the published M06 tables lists a diffusion video-to-speech or lip-to-speech decoder first public before the target. In `video-to-speech-one-to-many-decoder`, the diffusion keyword matches before 2023-08 are arxiv-1809.04966 (an encryption paper, where "diffusion" is the cipher term), arxiv-2306.01432 (audio-visual enhancement with noisy audio input, excluded), LipVoicer (2023-06, [concurrent]), RobustL2S (2023-07, where diffusion appears only as future work in its Sec. 6) and the target. The table's own LipDiffuser note already says "Diffusion video-to-speech before it: DiffV2S (2023-08)". I ran my own keyword screen over every `text.txt` and `sc_text.txt` in the collection (diffusion/score-based together with lip-to-speech/video-to-speech/silent video). Before 2023-02 it finds only reference-list or unrelated uses: ReVISE's reference list, a lip-reading paper mentioning "drug diffusion", and three fMRI papers citing diffusion tensor imaging. There is no counterexample. LipVoicer is [concurrent] and cannot remove the `ahead`.

## Findings

1. **Major. The separate M06 topic must be merged into the published table.** At fault: the Appendix line "M06, video-to-speech-diffusion-decoder (new topic; population counts from the topic table video-to-speech-one-to-many-decoder) … Counts: 7,345 unique studies slot-filled for M06; 165 unique studies pattern match (main text)" and the audit `M06-video-to-speech-diffusion-decoder.audit.json`.
   - *The design class already exists.* The published `components/M06/video-to-speech-one-to-many-decoder.json` has the same population (165 unique, 7,345 slot-filled) and the same slot. Its inclusion rule already names "diffusion decoders" as a design class ("diffusion_decoder 22" of 165, keyword matches, all years). Five earlier reviews have already appended dated, per-study labels to it under slug-suffixed keys (for example `dated_design_counts_lta-l2s-…`, `read_fulltext_lta-l2s-…`, `deciding_priors_note_lipdiffuser-…`, `population_hierarchical-codec-diffusion-…`). `video-to-speech-flow-matching-decoder.json` also labels the diffusion decoder per prior system (`prior_time_tally`: LipVoicer, RobustL2S, DiffV2S).
   - *A second topic splits one setting definition.* The new topic's counts and ledger tally are copied from the other file. A separately published topic would show counts it did not compute and would fork the diffusion class into two records. It also breaks the "one setting definition / reuse published tables append-only" rule.
   - *The stated reason does not hold.* The writer avoided the gate's read-budget WARN. Rules.txt accepts that WARN when it comes from reused append-only tables, and the review already carries it: check_review reports "11 papers read in full besides the target", triggered by the reused M07 table.
   - *Fix:* delete the new topic. Append the writer's values to `video-to-speech-one-to-many-decoder.json` under `_diffv2s-…` keys only (`inclusion_rule_`, `population_`, `dated_design_counts_`, `usual_approach_at_target_time_`, `deciding_priors_note_`, `read_fulltext_`, `known_item_recall_`, `state_of_the_art_`). Copy the table fresh from origin/main first and leave every published key untouched. In the Appendix and in `extra.json` `topics`, rename the topic to `video-to-speech-one-to-many-decoder` ("topic table, appended"). Add one sentence noting that the 0-of-26 prior count also agrees with that table's flow-matching labels once RobustL2S is dropped (future-work mention, Sec. 6). The verdict does not change.

2. **Minor. The basis given for the M06 `ahead` is wrong.** At fault: "Verdict: ahead, as a first demonstration repeated on LRS2 and LRS3."
   - Diffusion decoding is a design, not a capability that no prior system had shown at any accuracy. Every prior system already produced speech from LRS3 video.
   - The verdict is earned under rule (a): none of the 26 prior systems uses diffusion, and the deciding prior (ReVISE) was read and lacks it.
   - Fix: "Verdict: ahead by design (0 of 26 earlier systems, Appendix), repeated on LRS2 and LRS3."

3. **Minor. A date mismatch and pipeline wording in the M06 body.** At fault: "a keyword search of the whole collection finds none before 2023 (Appendix)".
   - The Appendix and audit say none first public before 2023-02, and in fact none before LipVoicer (2023-06). "Before 2023" understates the result.
   - "Keyword search of the whole collection" is process wording that rule 8 bars before the Appendix.
   - Fix: "and no video-to-speech study first public before LipVoicer (2023-06) uses diffusion (Appendix)."

4. **Minor. The "harsher recognizer" point on ReVISE presents an inference as fact; better evidence is available.** At fault (Verdict and `verdict.json` `standing.prior_best`/`basis`): "whose recognizer scores shared SVTS samples more harshly (81.5% against 78.0%)".
   - What is established: ReVISE scored "SVTS-L, LRS3" test samples obtained from the SVTS authors (its footnote 2). The 78.0% in the target's Table 1 is Intelligible's score for SVTS with an audio speaker embedding.
   - What is inferred: that these are the same sample set. The target's Table 1 also lists an SVTS row without a speaker embedding at 81.9%, so pairing 81.5% with 78.0% is an inference.
   - The direct evidence is the recognizers' WER on real audio: 5.6% for ReVISE's recognizer (its Sec. 4) against 2.5% for Intelligible's.
   - The standing itself is right: ReVISE is lower even under the stricter scorer, it is prior (2022-12), and I found no stronger matched prior result.
   - Fix: "whose recognizer is the stricter one (5.6% against 2.5% WER on real LRS3 audio; 81.5% against 78.0% on SVTS test samples that both obtained from the SVTS authors)". Make the same change in `standing.basis`.

5. **Minor. The V2SFlow decoder ablation is misattributed.** At fault: "and 0.6 points with concatenation in place of adaLN-Zero (29.1%, Table IV)".
   - V2SFlow's Sec. IV.B says the third row gives "further performance degradation" after the DDIM swap, so 29.1% is DDIM plus concatenation combined. Concatenation alone accounts for 0.2 points.
   - Fix: "and 0.6 points when concatenation, as in DiffV2S, also replaced adaLN-Zero (29.1%, Table IV)". Keep <!--calc-->.

6. **Minor. The SECS claim covers only one dataset.** At fault: "rests on a 0.002 SECS lead over SVTS with audio (Table 3)".
   - The 0.002 lead (0.625 against 0.623) is LRS3 only. On LRS2, Table 3 gives 0.581 against 0.558, a 0.023 lead.
   - The criticism (same encoder trains and scores, no repeated runs) still stands, but it should cover both datasets.
   - Fix: "rests on SECS leads of 0.002 on LRS3 and 0.023 on LRS2 over SVTS with audio (Table 3)<!--calc-->, …".

7. **Minor. The closest same-group prior for M07 is not named in the body.** At fault: the M07 section names only Facetron as the precedent ("standard after Facetron").
   - VisageSynTalk (Hong, Kim, Ro, ECCV 2022, arXiv 2206.07458) is cited by the target as [16]. It shares two authors with the target and already derived speaker ("visage") features from video for unseen-speaker video-to-speech.
   - It is one of the two face/video-derived priors in the Appendix count, but readers of the body never see it.
   - Fix: add to the Usual approach line "…and the authors' own VisageSynTalk (2022, the target's ref. 16) already drew speaker features from the video". Its source is outside the collection, so cite it through the target's reference list.

8. **Minor. The ReVISE reference title does not match its DOI.** At fault: reference 2, "ReVISE: … for Universal and Generalized Speech Enhancement." paired with doi:10.1109/CVPR52729.2023.01802 (with the bib note "Proceedings title ends in Speech Regeneration").
   - Crossref gives the DOI's title as "…Universal and Generalized Speech Regeneration", CVPR 2023, pp. 18796-18806.
   - Fix: use the proceedings title in the md, bib and refs.json, and drop the note.

9. **Minor. The `short` line does not lead with the standing.** At fault: "First diffusion video-to-speech model (2023): 39.2% LRS3 word error from video alone, behind ReVISE's 33.9%; …"
   - Rule 9 and SKILL step 5 require the standing first.
   - Fix: "39.2% LRS3 word error from silent video (2023), behind ReVISE's 33.9%; the first diffusion video-to-speech model, but no test credits diffusion and its video speaker embedding adds little." (179 characters).

10. **Minor. Process notes and a role label.**
    - Reference 1 and the bib note say "Read as arXiv v1 (15 Aug 2023); the ICCV open-access text is identical." This is a process note in published text. Fix: "arXiv v1, 15 Aug 2023."
    - In the M06 audit, `read_fulltext` gives LipVoicer (arxiv-2306.03258) `role: "prior"`. LipVoicer is [concurrent]. Fix: `role: "concurrent"`. The same applies to Intelligible (arxiv-2305.19603).

Count: 10 findings (1 major, 9 minor).
