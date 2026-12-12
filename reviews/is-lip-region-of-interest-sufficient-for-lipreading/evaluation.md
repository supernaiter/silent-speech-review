Evaluator: a language model separate from the writer

# Evaluation: Is Lip Region-of-Interest Sufficient for Lipreading? (arxiv-2205.14295)

Sources checked: target text (arXiv v2; v1 28 May 2022 and v2 2 Jun 2022 per the arXiv listing), and the comparators in the collection: Ma 2021 (arxiv-2102.06657), AV-HuBERT (arxiv-2201.02184), Ma 2022 (arxiv-2202.13084), Serdyuk 2021 and 2022 (arxiv-2109.09536, arxiv-2201.10439), VATLM (arxiv-2211.11275), Zhang 2020 (arxiv-2003.03206), VTP (arxiv-2110.07603), AV2vec (arxiv-2212.02782), USR (arxiv-2411.02256), Zhang 2025 (arxiv-2502.05766), SyncVSR (arxiv-2406.12233), Chang (arxiv-2302.10915). I also checked the AV-HuBERT checkpoint page and the DOIs against Crossref.

What holds:
- Table 1 numbers are correct: 47.7→42.5→39.9 (30 h) and 40.3→34.6→33.8 (433 h). The 16.4%/16.1% headline and the 10.9%/14.1% input-only reductions are right. So are the EERs (2.03/1.70, 1.03/0.76), the from-scratch 57.8/57.1, the cumulative masking row 42.5/42.7/44.1/47.6 and the 224/96 mouth-density ratio.
- Standing at publication holds. Ma 2021 reports 46.9% at LRS3v0.4 438 h with no LRW. AV-HuBERT LRS3-only Large 433/433 is 41.6% (Base 44.0%). VATLM (21 Nov 2022, concurrent) has no LRS3-only 433 h VSR row; its only LRS3-only row is Base at 30 h (48.0%). AV-HuBERT's self-training rows use 1,759 h. RAVEn (Dec 2022, later) has LRS3-only Base 39.1%. No pre-May-2022 LRS3-only system beats 33.8%.
- The "today" figures are as stated: USR Base LRS3-only 36.0/34.3, Zhang 2025 37.2/34.3 (Base) and 31.5 (Large), and Chang 12.8% at 100k h. No lower LRS3 VSR WER turned up.
- The comparator numbers are right: AV2vec 45.1→39.4 and 39.9→34.3, VTP 40.6% at 698 h, Serdyuk 2021 25.9%, and Zhang 2020's 83.10/83.30 and 41.71/38.64.
- DOIs, titles, venues and years match Crossref. Ref 7's title "Conformer is All You Need…" matches the ICASSP 2024 record; the arXiv title is "Conformers are…". Body is about 6,800 characters.

## Findings

1. **Major.** Text at fault: "At Base size the paper's 33.8% is still below the later 34.3% [[5]], [[6]]" (M05 State of the art). The same claim appears in verdict.json `standing.basis`: "Base-size later results are not lower than the paper's 33.8%". The Verdict also says "Today later LRS3-only Base models reach 34.3%".
   - Evidence: SyncVSR (Ahn et al., Interspeech 2024, arXiv 2406.12233, in the collection) is a Base-size model trained on LRS3 video only (438 h). It reports 33.3% WER without an LM and 31.2% with an LM on LRS3 (its Table 3, "Less than 500h"). Its no-LM result beats the target's 33.8% at Base size. Its LM result is below the 31.5% Large figure used as the M05 state of the art. AutoAVSR at 438 h (36.3%) and BRAVEn Base LRS3-only (36.0%) are also later, but higher.
   - Fix: State that a later Base model reached 33.3% (31.2% with an external LM) on LRS3 video alone [SyncVSR], using pretrained audio-codec tokens as training targets. Drop "still below". Fix `standing.today` and `basis` the same way. In the M05 state-of-the-art cell, either name SyncVSR 31.2% (with LM) or say the 31.5% is the best without an external LM.

2. **Minor.** Text at fault: "later LRS3-only Base models reach 34.3% [[5]], [[6]], a Large one 31.5% [[6]]". verdict.json `standing.task` reads "LRS3 data only (433 h labelled, no external audio or video)".
   - Evidence: Zhang 2025 distils from external speech foundation models (its §3–4 use a WavLM-Large teacher trained on far more audio). The M05 section says so ("distillation from external speech models"), but the Verdict and the standing task do not.
   - Fix: Write "LRS3 video with distillation from external speech models" for [[6]] in the Verdict and standing. Keep USR as the clean LRS3-only Base comparator.

3. **Minor.** Text at fault: "and 41.6% for the [concurrent] AV-HuBERT Large under the same data [[3]]".
   - Evidence: Ma, Petridis and Pantic 2022 (arXiv 2202.13084, Feb 2022, concurrent) report 38.6±0.4% (best 37.9%) on LRS3 with LRS3 438 h only (Table 3, row "Ours – LRS3 438"). That is the strongest concurrent same-data result and is stronger than the 41.6% cited. The headline survives (33.8% vs 37.9%), but the margin is overstated.
   - Fix: Name Ma 2022's 37.9% (38.6±0.4 over runs) as the best concurrent LRS3-only result, alongside or instead of AV-HuBERT Large.

4. **Minor.** Text at fault: "with about 90k h of video the prior best was 25.9% [[4]]".
   - Evidence: Serdyuk, Braga and Siohan, "Transformer-Based Video Front-Ends…" (arXiv 2201.10439, Jan 2022, concurrent, in the collection), reaches 17.0% on LRS3 with the same 90k h YouTube data (Table 1, Conformer encoder, ViT 3D). "Prior" for 25.9% is correctly dated (Sep 2021), but the reader is left with the wrong picture of what large-data systems achieved at the time.
   - Fix: Add "([concurrent] 17.0% with the same data)" with that citation.

5. **Minor.** The data condition depends on a checkpoint the paper does not name, and the review does not question it. The review asserts "LRS3 data alone".
   - Evidence: §4.1 says the experiments "started from the 4th iteration and the pretrained model checkpoint publicly released by the author was used". The AV-HuBERT release has two iteration-4 Base checkpoints: base_lrs3_iter4.pt (LRS3) and base_vox_iter4.pt (LRS3 plus VoxCeleb2). The authors' lip reproduction (47.7%/40.3%) is clearly better than the published LRS3-only Base results (51.8%/44.0%). Those reproductions sit between the published LRS3-only and LRS3-plus-VoxCeleb2 results (46.1%/34.8%).
   - Fix: Add a question for the authors: "Which iteration-4 checkpoint (LRS3 or LRS3+VoxCeleb2) seeded the 5th iteration?" In the standing, write "pretrained on LRS3 (§4.1)" rather than asserting no other data entered through the checkpoint. Alternatively, note that the reproduction gap is unexplained.

6. **Minor.** Text at fault: "with CNNs, aligned faces lost to the mouth on LRW (83.10% against 83.30%) and won on LRW-1000 (41.71% against 38.64%) [[10]]".
   - Evidence: In the same Table I, the unaligned nose-centred face scores 83.46% against the mouth's 83.30%, and the face with Cutout scores 85.02%. Table II gives 45.24% for face with Cutout against 38.64%. The target feeds an unaligned face, so the unaligned row is the closer analogue. The closest prior had therefore already shown whole-face input beating the mouth on both LRW sets with supervised CNNs. Picking the aligned row understates that prior.
   - Fix: "unaligned faces matched or beat the mouth on LRW (83.46%, 85.02% with Cutout, against 83.30%) and on LRW-1000 (41.71%, 45.24% against 38.64%)". The `ahead` by design then rests, correctly, only on the self-supervised setting.

7. **Minor.** Text at fault: "none of the 6 earlier self-supervised decoders used the face (Appendix)" and "a design no prior decoder had used".
   - Evidence: The audit's 6 is a keyword match on "self-?supervis" over main text (a mention count). The whole-face count comes from "(whole|full|entire|complete)[- ]face" only. Synonyms are not covered: "unsupervised pre-training", "contrastive", "cross-modal distillation", "masked prediction", "face images", "facial region", "face crop". No recall sample is reported for the absence claim. I found no counterexample: LiRA, AV-HuBERT, Ma 2022 and Pan 2022 all use mouth crops. Still, the sentence presents a mention count as a design count.
   - Fix: Write "none of the 6 earlier decoders whose text names self-supervised pretraining (keyword matches) used the face". Add the synonym bound and a recall sample in the Appendix.

8. **Minor.** Text at fault: "the cumulative masking ablation does not rank regions" (Verdict), then "so the gain sits in the masked jaw, neck and side band, not the upper face".
   - Evidence: The review criticises the ablation for not ranking regions and then ranks them from it. The conclusion that neck and sides matter most is the authors' own (§4.2: "the neck and two side areas of the face image contribute the most for lipreading except the lip ROI"). Also, "face-eye-neck-side" (47.6%) is still unaligned and lower-resolution than the lip RoI, so "level with the lip RoI" does not isolate region.
   - Fix: Credit the inference to the authors (§4.2). Say that the order dependence leaves it unsupported, rather than restating it as the review's finding.

9. **Minor.** Text at fault: "the authors concede it is not significant (§4.3), the Abstract does not".
   - Evidence: The Abstract already says "a slightly lower WER", which claims no significance. There is no overclaim in the Abstract to contrast with §4.3.
   - Fix: Drop "the Abstract does not". The point is the missing run spread, already made.

10. **Minor.** Banned or pipeline wording in the Appendix: "(published topic reused, counts appended)", "309 prior with text plus 3 prior decoders cited by the target without text in the collection", "classified on reading into". The JSON key "reused_published_table" and the verification_status entry "from the comparison tables of arxiv-2411.02256 (Table 4) … which do not list the target" read as process notes.
    - Fix: "topic table extended"; "309 prior with source text plus 3 prior decoders cited by the target and absent from the collection"; "of which 4 feed the whole face". Rephrase the verification_status entry as a plain source statement.

11. **Minor.** The `ahead` justification does not say how the repetition requirement is met. Text at fault: "Verdict: ahead, by design and by matched result at two label budgets".
    - Evidence: Both budgets fine-tune the same single pretraining run, and Table 1 gives no run spread. Repetition comes from two budgets plus the same group's [later] AV2vec replication. The gains (5.2 and 5.7 points at the 5th iteration) are far larger than the LRS3 run spread Ma 2022 reports (±0.2–0.5).
    - Fix: Add one clause: "the gain (5.2 and 5.7 points) exceeds reported LRS3 run spread (±0.2–0.5 [Ma 2022]) and was repeated by [[12]]; both budgets share one pretraining run."

Count: 11 findings (1 major, 10 minor).
