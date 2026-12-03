# Evaluator: a language model separate from the writer

Date: 2026-12-03. Review: Serdyuk, Braga, Siohan, "Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video" (Interspeech 2022; arXiv 2201.10439). Checked against the wiki source texts of the target (proceedings and arXiv v3), arxiv-2109.09536, arxiv-2302.10915, arxiv-2406.10082, arxiv-1911.04890, arxiv-2004.08250, arxiv-2201.02184, arxiv-2312.10088, the work-folder audits and count files, the published topic tables, and Crossref.

Severity counts: 6 major, 13 minor (19 findings in all). The body is 6,968 of 7,000 characters, so each fix below either cuts as much as it adds or says where to cut.

---

## 1. Major: M06 verdict rests on [concurrent] work as precedent
- **Location:** Verdict sentence 1; `verdict.json` short and position; slots.json M06 note ("Same design as the workshop paper"); M06 section ("The workshop paper [[2]] is the first such front end").
- **Evidence:** arxiv-2109.09536 v1 is dated 20 Sep 2021 (`arXiv:2109.09536v1 [cs.CV] 20 Sep 2021`), which falls inside the 2021-07 to 2022-07 window. The review labels it [concurrent] in References. The rule says concurrent work never counts as prior. "Standard, because the authors' workshop paper introduced it" uses it as prior anyway. The workshop paper is a distinct earlier design report with its own title and venue (ASRU 2021), not a true version of the target, so it cannot be merged either. The prior usual design is 3D convolution (94 of 600). The target departs from that, so `standard` can only come from the clause "difference not supported well enough to call". The review does supply that reason (front-end type and size are not separated), and it is enough on its own.
- **Fix:** Verdict sentence 1 → "…replacing a VGG (2+1)D with a transformer over 32×32×8 tubelets, first reported in the authors' own [concurrent] workshop paper [2]; it departs from the prior 3D-convolution default but stays standard because neither paper separates front-end type from front-end size." `verdict.short` → "ViT front end (M06) departs from 3D convolution but is standard: size is unmatched. Video-only gains are real; AV gains are tenths of a point with no interval (M12)." M06 section: "The [concurrent] workshop paper [2], which the target extends (§1), is the earliest such front end (Appendix)…". Slots note → "Departs from 3D convolution; size not matched." Net length change is about zero.

## 2. Major: M12 `behind` does not meet the rule of 3 comparable earlier works
- **Location:** Verdict sentence 4; M12 section ("Behind, against the best comparable work: four earlier AVSR systems…"); slots.json M12 verdict `behind`; extra.json verdicts.
- **Evidence:** The four prior AVSR matches in m12noise_counts.json are as follows. (a) Makino 2019 (arxiv-1911.04890) gives test-set 95% CIs ("CI denotes the half width of the 95% confidence intervals based on [31]", where [31] is Vilar 2008, *Efficient computation of confidence intervals for word error rates*). That is a sampling interval, not run spread. (b) Sterpu 2020 (arxiv-2004.08250) repeats each experiment 5 times, on LRS2 and TCD-TIMIT. (c) openaccess_avsp_talle99 is "a new word recognition system for monosyllabic words" (AVSP 1999). (d) oa-W2257285929 is a 2007 MASc thesis (Makkook, Waterloo) with word recognition rates and CIs. (c) and (d) are small-vocabulary systems and are not like-for-like with large-vocabulary YouTube or LRS3 AVSR. That leaves 2 comparable works, below the required 3. Against the field (no spread in 101 or 102 of 106 studies) the target is typical, and the skill forbids `behind` beside "typical of the field".
- **Fix:** Set M12 to `standard` (matches the usual approach: stated-SNR noise without an interval). Keep the lineage point as a weakness: the authors reuse Makino's NoiseX 20/10/0 dB plus overlap protocol (§4.2, "following [4]") but drop its CI. Move that to "Where the claims outrun the evidence" (see finding 4 for text). Verdict sentence 4 → "Evaluation (M12) is standard for the field but drops the 95% confidence intervals its own protocol source reported [4]." The new sentence is about 30 characters longer; delete "Behind, against the best comparable work:" (−42) to cover it. If the writer keeps `behind`, it must name 3 large-vocabulary prior works with an interval or run spread and say plainly that Makino's is a test-set CI.

## 3. Major: M12 state of the art is attributed to the wrong paper, system and year
- **Location:** M12 "State of the art" ("the group's later Conformer system (2023) gives 0.9% clean and 1.9% noisy…, as tabulated by [10]"); slots.json M12 sota "(LP Conformer)"; audit `state_of_the_art_<slug>` metric "LP Conformer row".
- **Evidence:** Whisper-Flamingo Table 3 labels the row "LP Conformer [28]", but its [28] is "O. Chang, O. Braga, H. Liao, D. Serdyuk, and O. Siohan, 'On robustness to missing video for audiovisual speech recognition,' Transactions on Machine Learning Research, 2022". That paper is in the wiki as arxiv-2312.10088 ("Published in Transactions on Machine Learning Research (08/2022)"). It is a Conformer with a VGG front end on 32×32 crops ("cropping them to 32x32, and encoding them using a VGG"). Its Appendix F, Table 28 gives "Conformer CAT clean 0.92 ± 0.26" and "Conformer CAT 0db 1.9 ± 0.36" on LRS3 with NoiseX babble, and the paper reports 95% confidence intervals (§4, "calculating confidence intervals for the test WER"). arxiv-2302.10915 (the LP Conformer, 2023) gives no noisy result. Its Table 2 credits AV 0.9 to both "VGG CONFORMER [1]" and the LP Conformer.
- **Fix:** Cite the primary source as a new reference (Chang et al., TMLR 2022, arXiv:2312.10088, [later], 2022-08). Replacement text: "**State of the art:** On LRS3 with NoiseX babble at 0 dB, the group's later VGG-front-end Conformer (2022, 100k h) gives 0.92% clean and 1.9% ± 0.36 (95% CI) noisy audio-visual WER [n] against 1.6% and 2.9% here (90k h); the best clean value is 0.76% [10] with other noise files (Table 3 caption)." This is about the same length as the current text. Update the slots.json sota, the audit `state_of_the_art`, and the reader notes (quote: "Conformer CAT 0db 1.9 ± 0.36"). Two consequences follow, both marked (inference). First, an interval of that width (±0.36 at 1.9%) makes the target's 2.9% vs 3.1% front-end gap uninterpretable. Second, the lineage's best AV result came with a VGG front end, which supports the M06 position.

## 4. Major: a run count the paper never gives ("one run per cell", "one run")
- **Location:** M12 "Usual approach" ("…one run per cell"); slots.json M12 choice "Babble 20/10/0 dB and overlap; one run"; the 13-components table.
- **Evidence:** The paper never states how many runs it trained. notes.json t72 records this: "Random seeds, number of independent training runs, variance, confidence intervals, and significance tests are not reported."
- **Fix:** "…babble at 20/10/0 dB plus overlap, with no interval or run count." Slots choice → "Babble 20/10/0 dB and overlap; no interval". Add a bullet under "Where the claims outrun the evidence": "§5 says the ViT 'outperforms' VGG on noisy LRS3-TED on 2.9% vs 3.1% (Table 3), without the CI the protocol source [4] reported." That is about 150 characters; cover it with the Verdict cut in finding 7.

## 5. Major: "a capacity and data result" and "Later evidence assigns the gain to capacity and training time" outrun [3]
- **Location:** Verdict sentence 2; M06 paragraph 2 (last sentence); M06 "State of the art" ("The like-for-like best").
- **Evidence:** ViT and VGG in Table 1 share the same 90k h training data, so data cannot explain the gap between them. Chang et al. 2023 compare a linear projection with ViT, not ViT with VGG. They attribute the LP gain to training efficiency: "We hypothesize that the performance gains come primarily from the increased training efficiency of the LP Conformer". The LP system is larger overall (0.57B vs 0.31B, Table 1), trained on 100k h, and uses 64×64 input (§4), so it is not like-for-like. Their "are not necessary" sentence covers "residual networks, 3D convolutional neural networks, or vision transformers", which includes the VGG baseline too.
- **Fix:** Verdict sentence 2 → "…was the best LRS3 lip-reading figure of its time, but the ViT carries 5.3 times the VGG's parameters (inference) and the same group later reached 12.8% with a linear-projection front end and 13.2% with a longer-trained ViT Conformer [3]." M06 last sentence → "The same group later found that sophisticated front ends, 3D convolution and vision transformers alike, 'are not necessary', attributing a 12.8% result to training efficiency with a larger encoder [3]." Replace "The like-for-like best (2023)" with "The best (2023, same lineage, 100k h)". The edits are length-neutral.

## 6. Major: English-only breach in a topic table this review publishes
- **Location:** `<slug>.audit/M12-lrs3-visual-only-wer.audit.json`, which is a reuse of the published `/home/user/silent-speech-review/components/M12/lrs3-visual-only-wer.json`.
- **Evidence:** Two candidate entries carry Japanese `snippet` text. arxiv-2412.18839 reads "ual_check=Whisper ASRモデルの版・サイズ未報告, …未検証…". arxiv-2609.20839 reads "abstract=PECTはNLLBによる…". The second includes process wording (未検証 = unverified). The table is part of what this review publishes. Step 10 rewrites `components/M12/lrs3-visual-only-wer.json` and adds this slug to `used_by`, and docs/STRUCTURE.md shows the topic tables a review used on that review's page ("Materials … the topic tables it used"). STRUCTURE.md's candidate schema (`pid, title, year, via, decision, reason, loc, quote`) has no `snippet` field and says "Full-text snippets are never written". All 368 candidates in the table carry `snippet`.
- **Fix:** When publishing this review, write the table without the `snippet` field. At minimum, remove or translate the two Japanese snippets. Keep every decision and earlier entry, since removing snippets is a schema fix and not a changed decision. Record the change in triage.md.

## 7. Minor: version claim takes Verdict space and omits the §4.1 error that remains
- **Location:** Verdict sentence 5 (first half); claims bullet 1.
- **Evidence:** The proceedings abstract reads "34.9% WER on YTDEV18 and 19.3% on LRS3-TED, a 10% and 9% relative improvements". arXiv v3 (31 Oct 2022) reads "31.4% WER on YTDEV18 and 17.0% on LRS3-TED, a 10% and 15% relative improvements". This is the authors' own correction and should be credited, not presented as something the paper hides. Both versions of §4.1 still say "(10% improvement on YTDEV18 and 9% on LRS3-TED)" for the conformer, while Table 1 gives (20.0−17.0)/20.0 = 15% (inference).
- **Fix:** Delete "The proceedings abstract states video-only numbers (34.9%, 19.3%) found in no ViT row of Table 1, and" from the Verdict (about −105 characters) and keep the AV-HuBERT clause (see finding 8). Bullet → "…arXiv v3 corrects the abstract to 31.4%, 17.0%, 10% and 15%; §4.1 still gives 9% for LRS3-TED where Table 1 implies 15%." This adds about 60 characters.

## 8. Minor: AV-HuBERT comparison leaves out the paper's own qualifier
- **Location:** Verdict, last clause ("its 1.6% 'state of the art' trails the 1.3% of [concurrent] AV-HuBERT in its own Table 3").
- **Evidence:** Table 3 marks AV-Hubert [33] with "† denotes self-supervised pre-training", and §4.4 frames state of the art "for supervised models". The abstract claim, however, is unqualified: "We achieve the state of the art performance of the audio-visual recognition on the LRS3-TED after fine-tuning our model (1.6% WER)".
- **Fix:** "…its unqualified 1.6% 'state of the art' trails the 1.3% of self-supervised [concurrent] AV-HuBERT, which its own Table 3 lists [5]." This adds about 20 characters.

## 9. Minor: Fig. 3 misread
- **Location:** Claims bullet 4 ("§4.3 names 2, 4 or 8 distractors, the plot 2, 4, 6 and 8 speakers").
- **Evidence:** On the proceedings PDF, page 2836, 6 is only an x-axis tick. The curves bend at 4 and run straight from 4 to 8, which is consistent with points at 2, 4 and 8. The real mismatch is that the text counts "video distractors" while the axis counts "Number of speakers". The legend also gives identical labels to each solid and dashed pair, so only §4.3 says which line is ViT.
- **Fix:** "…rests on Fig. 3 alone, whose axis counts speakers while §4.3 counts 2, 4 or 8 distractors, and whose legend does not name the front ends." This is length-neutral.

## 10. Minor: workshop statement on TED misdescribed
- **Location:** Claims bullet 5 ("unlike the workshop paper, omit its overlap with LRS3-TED").
- **Evidence:** The workshop paper (§4.2) says "we additionally ensure that the TED videos are excluded from our train set". It states that there is no overlap, not an overlap.
- **Fix:** "…but, unlike the workshop paper, do not state that TED videos were excluded from training."

## 11. Minor: one quantity, two values (ViT parameters)
- **Location:** M06 ("37.2 M parameters") vs M13 ("the 37.3 M-parameter ViT").
- **Evidence:** The workshop Table 4 gives "ViT 520.7 37.2". arxiv-2302.10915 §3.1 gives "six-layer ViT network in [5] (37.3M params)".
- **Fix:** In M13 write "the ViT (37.2 M in [2], 37.3 M in [3])", or use 37.2 M throughout and cite [2].

## 12. Minor: M13 "usual approach" rests on one [concurrent] paper
- **Location:** M13 "Usual approach" ("In this lineage front-end comparisons report size: the workshop version gave GFLOPS…"); slots.json M13 field "Size and latency reported".
- **Evidence:** No audit or field count backs this, and [2] is concurrent.
- **Fix:** "**Usual approach:** No field count; the authors' own [concurrent] workshop paper gave GFLOPS, parameters and latency for both front ends [2]; this paper drops them." Slots field → "Not audited". The `not_reported` verdict itself is justified, because the front-end claim needs the size.

## 13. Minor: M06 counts. The (2+1)D figure includes non-mouth matches, and the remainder is unclassified
- **Location:** M06 "Usual approach" ("…and 6 a factorized (2+1)D front end"); Appendix M06.
- **Evidence:** Of the 6 prior (2+1)D hits in m06_counts.json, three are not mouth-video front ends. arxiv-2012.07657 is a model table with R(2+1)D-18 in a non-speech video task. arxiv-2104.05418 is generic contrastive video representation learning. arxiv-2011.07557 matched only reference text ("Learning spatio-temporal representation with pseudo-3d residual networks"). The 94 conv3d hits are also mentions, including related-work text. About 500 of the 600 match none of the four patterns, and no count is given for 2D-CNN front ends.
- **Fix:** In the Appendix, state that the counts are mention counts and that the remainder is unclassified ("… 94 mention 3D convolution, 6 mention (2+1)D (3 of them mouth or ultrasound front ends), about 500 match none of the four patterns"). In the body, drop "and 6 a factorized (2+1)D front end" (−40 characters), or write "(2+1)D 3".

## 14. Minor: M12 run-spread count includes a perception study
- **Location:** M12 "Usual approach" ("rarely report run spread (5 of 106…)").
- **Evidence:** The fifth match (doi-10.31234-osf.io-gcxwp) is a perception study with a Bayesian CI, as the writer's own audit note says. The population is decoders only.
- **Fix:** "…and rarely report a confidence interval or run spread (4 of 106; pattern match, Appendix)". The Appendix already says "4 AVSR systems".

## 15. Minor: meaningless usual design in the Appendix for M12 lrs3-visual-only-wer
- **Location:** Appendix bullet 3 ("usual design 18 slot-filled of 141").
- **Evidence:** The design behind it is `supervision_kind=text_prompt` (audit `usual_approach`), the key=value prep defect named in the writer brief, and it says nothing about LRS3 visual-only WER. The topic is used only for the M06 state of the art.
- **Fix:** Drop "usual design 18 slot-filled of 141" (−36 characters) and write "used for the state of the art only".

## 16. Minor: audit role "prior" for a concurrent paper
- **Location:** `<slug>.audit/M06-articulator-video-spatiotemporal-front-end.audit.json`, `read_fulltext` entry `{pid: arxiv-2109.09536, role: "prior"}` (from build_audits.py); Appendix M06 "(same group, the version the target extends)".
- **Evidence:** The paper is first public 2021-09 and labelled [concurrent] in References. The audit role contradicts the label, and the error will carry into the published topic table.
- **Fix:** Set the role to "concurrent" (or "same_group_concurrent"). Appendix → "[2] (same group, [concurrent], the workshop paper the target extends)".

## 17. Minor: banned wording in JSON fields
- **Location:** extra.json and `<slug>.json` `verification_status.open_items[1]`: "M04 speaker selection is inherited from Braga et al. 2020/2021…". `<slug>.plan.json` line 15: "…the inherited training recipe" (and an "inherited" key).
- **Fix:** "M04 speaker selection is taken from Braga et al. 2020/2021 (target refs. 30, 31)." Replace "inherited training recipe" with "training recipe carried over". In plan.json, rename the key to "lineage" or "from_baseline" if the plan is published in process/.

## 18. Minor: published versions and DOIs missing from references
- **Location:** References [2], [3], [6], [7], [8], [9], [10] (all given as "arXiv preprint").
- **Evidence (Crossref):**
  - [2] ASRU 2021, pp. 796–802, doi:10.1109/ASRU51503.2021.9688191.
  - [3] ICASSP 2024, doi:10.1109/ICASSP48485.2024.10446532. The published title is "Conformer is All You Need for Visual Speech Recognition".
  - [6] Interspeech 2019, doi:10.21437/Interspeech.2019-1669.
  - [7] ICASSP 2021, doi:10.1109/ICASSP39728.2021.9414567.
  - [8] CVPR 2023, doi:10.1109/CVPR52729.2023.01803.
  - [9] CVPR 2022, doi:10.1109/CVPR52688.2022.00510.
  - [10] Interspeech 2024, doi:10.21437/Interspeech.2024-322.
  - The existing DOIs are correct: the target (doi:10.21437/Interspeech.2022-10920, pp. 2833–2837), Makino (doi:10.1109/ASRU46091.2019.9004036; Crossref gives pp. 905–912) and Sterpu (doi:10.1109/TASLP.2020.2980436, vol. 28, pp. 1052–1064).
- **Fix:** Add the venue and DOI to refs.json and rebuild. The year labels stay by first public date.

## 19. Minor: the M12 lineage caveat comes only from the workshop paper
- **Location:** M12 section ("the workshop paper warned that the LRS3-TED eval set is small and gives higher variance [[2]]").
- **Evidence:** The caveat is correct and properly credited (workshop §4.2: "The LRS3-TED eval set is smaller than YTDEV18, which usually leads to a higher variance in the results"). The target itself drops it, while its §5 claims a ViT advantage on noisy LRS3-TED.
- **Fix:** Add "…and this paper drops that caveat while claiming a noisy LRS3-TED advantage (§5)" only if the finding 4 bullet is not added. Do not say it twice.

---

### Verified as correct (no change needed)
- Dating: the target's first public date is 2022-01 (arXiv v1), with a concurrent window of 2021-07 to 2022-07. The labels for [2], [5] and [9] as [concurrent] and [3], [8] and [10] as [later] are correct.
- M06 counts match m06_counts.json: 600 prior unique studies; 94 conv3d, 6 (2+1)D, 5 transformer and 1 tubelet (pattern match); 55 concurrent. The 5 transformer matches are as described (arxiv-2005.09297 and arxiv-2012.07467 AV transformers on CNN features, arxiv-2007.10629 a ViT-like fusion module, plus an author-name match and an OCR match). A wiki-wide search for TimeSformer, ViViT, spatio-temporal, visual or video transformer and tubelet in pre-2021-07 texts finds no pixel-patch transformer front end for mouth video.
- Workshop Table 4: VGG (2+1)D 299.3 GFLOPS, 7.0 M parameters, 120.7 ms; ViT 520.7, 37.2 M, 162.3 ms. The 5.3-fold figure holds.
- arxiv-2302.10915: 12.8% (25% improvement over 17.0%), 13.2% after 18 days vs 12.8% after 8 days, no external LM, 100k h, and the "not necessary" wording.
- Target tables: Table 1 (31.4/17.0 vs 34.9/20.0); Table 2 ranges (ViT minus VGG from −0.3 to +0.7); Table 3 (1.6% for audio-only, VGG and ViT; 2.9% vs 3.1% at 0 dB; audio-only 6.1%; AV-HuBERT 1.3% †); "nearly saturated" (§4.4). The workshop's LRS3 AV rows of 3.9 and 3.6 change to 3.3 and 3.3 in the target. The Table 1 and 2 transformer-encoder rows are identical to the workshop's.
- Whisper-Flamingo Table 3: ViT 3D NoiseX 90k with 1.6/6.1 (ASR) and 1.6/2.9 (AVSR); 0.76% clean AVSR (LRS3+VoxCeleb2 1,759 h) with LRS3-derived babble; and the caption "Noisy WER from methods using different noise datasets are not directly comparable". These are correct except for the attribution problem in finding 3.
- No model names, process narration or banned terms appear in the review body, the claims, notes.json, refs or verdict.json. The only banned term found is in finding 17.
