# Evaluator: a language model separate from the writer

Review evaluated: `av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ.md` with slots, verdict, row, extra, refs, bib, notes and the three topic audits. Date: 2026-12-08.
Checked against: the target text (arXiv v2, sha256 cb6dd178…, the ASRU paper, so the version check passes), AV2vec (arxiv-2212.02782), USR 2.0 (arxiv-2602.19316), RAVEn (arxiv-2212.06246), u-HuBERT (arxiv-2207.07036 v1), Ma et al. (arxiv-2202.13084), arxiv-2202.07428, DOI metadata for the four DOIs, and the published topic tables in `silent-speech-review/components/` (HEAD 6ac56a2).

Summary: 3 major, 7 moderate, 9 minor. These checks passed: the four DOIs (all resolve to the cited title, venue and pages), the window labels for RAVEn, AV2vec, u-HuBERT (prior, v1 dated 2022-07-14), BRAVEn and USR 2.0, append-only reuse of the three topic tables (no key was removed or changed; only target-suffixed keys were added), no Japanese, and no model names. The following values match the sources: AV2vec 45.1/39.9 lip VSR against 45.2/39.0, the AV2vec layer ablation (7.7 at k=12, 5.6 at k=8; clean AVSR, 30 h), Table 4's 39.0 against 40.2 and 1.2 against 1.3, RAVEn's own 32.5/2.7 against the target's 33.1/2.6, the best of five beam widths, u-HuBERT's five runs (App. B.4, Table 15), Ma et al.'s ten runs, the teacher input being audio-only (Sec. 4.2), and the 600K against 1000k/2000k updates.

---

## 1. Major: authors' own evidence for the audio-only teacher not credited (M02)

- **Location:** M02 body ("No run varies the teacher modality (Sec. 4.2, 5.5) ... so the choice here has no experiment behind it"); Verdict sentence 3; "What the field needs next" M02 ("the two papers disagree on both").
- **Evidence:** Sec. 3.3 (Loss) states: "Empirically we find that audio-only targets perform best (See supplemental materials) and in this setting we found it useful to predict audio targets when we have visual-only inputs even for unmasked time-steps." Sec. 5.5 gives a second reason: the teacher is set to audio "as video contains more ambiguous information as targets, as mentioned in [6]." The quotes in Sec. 4.2 are correct ("For teacher modality scheduler, we set the input as audio-only. We fixed these modality schedulers for all pretraining experiments."). However, the authors do claim an experiment; it sits in supplemental material that the arXiv v2 text (9 pages, ending with the references) does not contain. notes.json has no entry for the Sec. 3.3 sentence. AV2vec tests only audio-visual teacher variants (no dropout, same-modality dropout, opposite-modality dropout; Sec. 4.4, Table 2). It never tests an audio-only teacher, so the two papers make different choices but do not contradict each other's experiments.
- **Fix:** Replace "No run varies ... so the choice here has no experiment behind it" with: "The authors say audio-only targets 'perform best' (Sec. 3.3) but put that comparison in supplemental material outside the paper; every reported run uses an audio-only teacher (Sec. 4.2)." In Needs next, change "the two papers disagree on both" to "neither paper compares audio-only with audio-visual teachers in print". Add a question: "Where is the teacher-modality comparison cited in Sec. 3.3?" This is roughly length-neutral if the AV2vec sentence is shortened to "AV2vec's teacher is audio-visual [2]."

## 2. Major: the duplicated Table 4 row is more likely a mislabelled Large run than a second Base run (M12, Verdict)

- **Location:** Verdict sentence 4 ("two Table 4 rows with one configuration differ by 1.2 VSR points, far more than the Base margin over RAVEn"); M12 body; slots M12 note; verdict.json short ("a 1.2-point row gap undercut 'all settings'") and position; claims bullet; Questions.
- **Evidence:** Table 4 lists "433h 1280s 5e-4 BASE 45.5 4.3 4.1 40.2 2.2 2.0" directly above the three "433h 1280s {3e-4, 2e-4, 1e-4} LARGE" rows. Sec. 5.6 says: "For the Large model with 433h of unlabeled data, we found that smaller learning rates (<5e-4) improve performance". That sentence requires a Large 5e-4 run, and no other row of Table 4 can be one. The values also fit that reading: 45.5 VSR is worse than Large 3e-4 (43.7), which matches "smaller learning rates improve". The other row, "433h 1280s 5e-4 BASE 45.2 ... 39.0", is the one that matches Tables 1 and 2. A mislabelled row is an internal error. It is not evidence of run-to-run spread, so "twelve times the margin over RAVEn" holds only under a reading the paper's own text argues against. The Verdict uses it as one of two reasons the abstract claim "fails".
- **Fix:** Verdict: drop the row-gap clause and keep the ASR tie as the counter-example. Use the saved characters for finding 3. M12: "Table 4 lists '433h 1280s 5e-4 BASE' twice (39.0 and 40.2 VSR at 433 h labelled); Sec. 5.6 implies a Large 5e-4 run that no other row shows, so the second row is probably mislabelled (inference); if it is a repeat, its gap is twelve times the margin over RAVEn's 39.1%." verdict.json short: replace "a 1.2-point row gap" with "a tie with AV-HuBERT". Question: "Is the second '433h 1280s 5e-4 BASE' row a Large 5e-4 run?"

## 3. Major: same-group prior data2vec and the narrower M03 boundary not stated where the absence claim is made (M03, Verdict)

- **Location:** Verdict sentence 2 ("None of the 8 prior studies on the topic uses a momentum teacher (Appendix)"); M03 Usual approach; Appendix M03 ("Prior credited by the target: data2vec (Sec. 1)").
- **Evidence:** The EMA teacher with targets averaged over the top K blocks is data2vec (target refs [7] ICML 2022 and [19] data2vec 2.0). Three of the four target authors (Baevski, Hsu, Auli) wrote it. data2vec was first public in 2022-02, so it is a prior and a same-group design. The target says it is "extending data2vec [7] from the unimodal case" (Sec. 1), and Sec. 3.1 describes it as the background method. The M03 inclusion rule excludes audio-only self-supervised work, so data2vec falls outside the 8. The rules require that a boundary narrower than "any signal" be justified explicitly and that same-group priors be counted. Neither happens in the body, and the Appendix only names data2vec without its timing or its same-group status. In addition, all three masked-cluster priors that form the stated usual approach are by the same group: AV-HuBERT (arxiv-2201.02184), Robust AV-HuBERT (arxiv-2201.01763, the target's ref [4]) and u-HuBERT (arxiv-2207.07036). Read as written, "none uses a momentum teacher" suggests the objective is new. In fact it is the group's own speech/vision/text objective moved into an audio-visual encoder. The M02 (10 priors) and M12 (21) populations are defined by different tasks, so their sizes differ legitimately. The issue is the undeclared exclusion, not the difference in size.
- **Fix:** Verdict sentence 2: "The objective is the same group's data2vec (prior, 2022-02; Sec. 1) moved into one audio-visual encoder; none of the 8 prior audio-visual studies uses a momentum teacher (Appendix), and the [concurrent] AV2vec ..." M03 Usual approach: add "all three by the same group" after the masked-cluster examples. Appendix: "Same-group priors outside the audio-visual boundary: data2vec (2022-02, momentum teacher, top-K targets; target ref [7]); data2vec 2.0 [concurrent] (ref [19])." To pay for this, cut "Standard: new against prior studies, matched by concurrent work, unrepeated." from the end of M03 (≈75 characters), because the Verdict already says it.

---

## 4. Moderate: an in-scope M03 prior is missing, which changes the usual-approach cell

- **Location:** M03 Usual approach ("3 predict masked cluster labels ... 3 are contrastive and 2 regress audio targets"); 13-components row M03 ("Masked clusters, shared encoder (3 of 8 prior)"); Appendix M03; slots M03 field; extra.json tally.
- **Evidence:** arxiv-2202.07428 (Zhang et al., "Learning Contextually Fused Audio-Visual Representations for Audio-Visual Speech Recognition", first public 2022-02) pre-trains a transformer fusion module on audio-visual input with a contrastive loss ("It can be seen as a multi-modal extension of Wav2vec2.0"; "we employ contrastive learning in this paper") before fine-tuning for ASR, VSR and AVSR. It meets the M03 inclusion rule. It appears in the same M03 audit as a prior self-supervised study (`dated_pattern_counts_unified-speech-recognition-…/pids/prior/ssl`), but not in the 8 priors or in any exclusion list. With it there are 9 priors: contrastive 4, masked clusters 3, audio-target regression 2. The table cell then names the wrong design, and even now it hides a 3–3 tie that the audit itself notes ("as many as contrastive objectives").
- **Fix:** Add it to the in-scope priors, or record an exclusion reason in the audit. Change the cell to "Contrastive (4 of 9 prior)" or "No majority: contrastive 4, masked clusters 3 of 9". Update the body counts, Appendix, slots and extra.json together.

## 5. Moderate: the M02 population applies its own inclusion rule inconsistently

- **Location:** M02 Usual approach ("Of 10 prior studies ..."); Appendix M02; table row M02.
- **Evidence:** The M02 rule covers "video-only input at test, with paired audio or a speech model used in training to enrich the visual model". The concurrent set counts RAVEn and AV2vec (audio-visual self-supervised models whose VSR fine-tune is video-only) under this rule. The prior AV-HuBERT, Robust AV-HuBERT and u-HuBERT have exactly the same structure (audio-derived targets in pre-training, video-only VSR at test) and are left out of the 10 without a recorded reason. The same papers are in-scope priors for M03. One setting definition is not applied the same way across prior and concurrent works.
- **Fix:** Either include the three (13 prior; distillation 6 of 13, shared-encoder audio-visual pre-training 3) or state in the Appendix why shared-encoder audio-visual pre-training is excluded from M02, and then exclude RAVEn and AV2vec on the same grounds. The verdict is unaffected.

## 6. Moderate: "the gain shrinks with data" misreads the tables, and "begin to diminish" is attributed to the wrong subject (M03)

- **Location:** M03 paragraph 2 ("Against AV-HuBERT at equal hours and size the gain shrinks with data ... the authors say gains 'begin to diminish' (Sec. 5.1)").
- **Evidence:** At Base with 30 h labelled, the relative gain over AV-HuBERT grows with unlabelled data: 51.8 → 45.2 (12.7%) at 433 h and 46.1 → 37.8 (18.0%) at 1,759 h (Table 1). The authors say so: "AV-data2vec appears to benefit more from an increased amount of pretraining data (1759h vs. 433h) than other approaches" (Sec. 5.1). The gain shrinks only when model size and labelled hours increase (Large: 5% at 30 h, 0.3% at 433 h). Also, the "begin to diminish" sentence is about "the benefits of increased model capacity and more pretraining data" in general, not about the margin over AV-HuBERT.
- **Fix:** "Against AV-HuBERT at equal hours and size the gain grows with unlabelled data at Base (13% to 18% relative, 30 h) but shrinks at Large: 5% at 30 h and 0.3% at 433 h labelled (Tables 1, 2; inference); the authors note diminishing returns from size and data in the largest setting (Sec. 5.1)." This is about the same length.

## 7. Moderate: USR 2.0 parameter comparison is not like-for-like (M03 State of the art)

- **Location:** M03 State of the art ("USR 2.0 (2026) reaches 21.5% at 503M parameters against 325M here"); audit state-of-the-art metric strings.
- **Evidence:** USR 2.0 Table 5: "Parameter count includes encoder, decoder, and feature extractors" (Large 503M, 24 encoder and 9 decoder blocks, dimension 1024). The target's 325M is the "Encoder Size" column (Table 1) of a 24-block, 1024-dimensional encoder (Sec. 4.2), and it also adds a 9-block decoder. The two encoders have the same shape, so the 503M against 325M contrast exaggerates the size gap.
- **Fix:** "with EMA-teacher pseudo-labels USR 2.0 (2026) reaches 21.5% with an encoder of the same depth and width (USR 2.0 Table 5)". Alternatively, drop the size clause, which also shortens the sentence.

## 8. Moderate: the M12 state-of-the-art line attaches seeds and conditions that do not belong to the 17.6% result, and a lower public-data value sits in the same audit

- **Location:** M12 State of the art ("17.6% VSR WER on public data (Huge, no LM), three seeds for its 50-epoch runs"); table cell M12 "[4] 17.6%, three seeds"; slots M12 sota.
- **Evidence:** USR 2.0's three seeds cover only Table 13 (Base, LRS3 low-resource, USR against USR 2.0, 50-epoch runs). Its training seed is otherwise fixed ("We fix seed to 42", App. A.5), so the Huge 17.6% result is a single run. The Huge model is also trained on LRS2+LRS3 labelled data (Table 2 footnote), which the line does not say. USR 2.0 does not state "no LM" anywhere, and no notes quote supports it. The same M12 audit records SynthVSR (arxiv-2303.17200, 2023, [later]) as read with "a new state-of-the-art VSR WER of 16.9% using publicly available data only", which is lower than 17.6. Its published topic-table `state_of_the_art` is that entry.
- **Fix:** Either use SynthVSR 16.9% (public data plus synthetic video) as the best public-data value, or qualify 17.6% as "the best result reported with seeds stated", without "public data". Cell: "[4] 17.6% (Huge, LRS2+LRS3 labelled), seed fixed; three seeds only for Base ablations". Drop "no LM" unless a source quote supports it.

## 9. Moderate: "the same target design" for AV2vec contradicts the review's own M02 point, and the 45.1/45.2 tie compares different starting points

- **Location:** verdict.json position ("had the same target design"); verdict.json short and row `expert_take_short` ("had the design at equal WER"); slots M03 note ("AV2vec has the same target design"); Verdict sentence 2.
- **Evidence:** AV2vec's teacher "consumes both clean audio Ac and video V as input" and averages the last 8 of 12 layers (Sec. 3.3, 4.1). AV-data2vec's teacher is audio-only and averages all blocks. The review itself uses this difference in M02. In addition, AV2vec's own AV-HuBERT lip baseline at 30 h is 47.1 (AV2vec Table 1; built from the 4th-iteration checkpoint, with MUSAN noise added in pre-training and fine-tuning), while the target's Table 1 lists 51.8. The two papers start from baselines 4.7 points apart, so 45.1 against 45.2 is not a controlled tie: the relative gains over each paper's own baseline are 4% and 13% (inference).
- **Fix:** Use "a momentum teacher with layer-averaged targets" (the md Verdict wording) in verdict.json and slots. In M03, add "(noise-augmented pre-training; its own AV-HuBERT baseline 47.1 against 51.8 here)" after the AV2vec numbers. Cover the length by trimming the AV2vec ablation clause to "its ablation favours 8 of 12 blocks (5.6% against 7.7% clean AVSR, 30 h)".

## 10. Moderate: the "at matched data" BRAVEn comparison omits conditions that decide it (Verdict, M03)

- **Location:** Verdict sentence 5 ("At matched data BRAVEn now leads, 26.6% against 28.5% (Large, 433 h labelled)"); M03 State of the art ("Without pseudo-labels or LM, BRAVEn ...").
- **Evidence:** In USR 2.0 Table 2 the BRAVEn rows sit under "Large, LRS3+Vox2" (1,759 h unlabelled) and are marked "Shared params ✗": separate per-modality models, like RAVEn. The target counts RAVEn Large as 671M against its own 325M because of this (Sec. 5.3), so by the target's own accounting the comparison is not size-matched. BRAVEn is also fine-tuned with CTC+attention, not CE only. "No LM" for BRAVEn has no support in the USR 2.0 text. The BRAVEn paper itself is not cited or read, so the leading result rests on a secondary listing.
- **Fix:** "With the same 1,759 h unlabelled and 433 h labelled, BRAVEn (separate per-modality models) now reaches 26.6% against 28.5% (Large) [4] [later]." Remove "or LM" from the M03 line unless a quote supports it.

---

## 11. Minor: the condition behind the ASR tie is incomplete (Verdict)

- **Location:** Verdict sentence 4 ("ASR ties AV-HuBERT at Large with 433 h labelled (1.3%, Table 2)").
- **Evidence:** The tie is at 1,759 h unlabelled (AV-HuBERT 1.3, AV-data2vec 1.3, both 325M). At Large with 433 h unlabelled and 433 h labelled, AV-data2vec leads, 1.9 against 2.7.
- **Fix:** "at Large, 1,759 h unlabelled, 433 h labelled".

## 12. Minor: the abstract claim is quoted with its qualifier cut (Verdict)

- **Location:** Verdict: "The abstract's 'consistently outperforms ... under all settings' fails".
- **Evidence:** The full sentence is "Results on LRS3 show that AV-data2vec consistently outperforms existing methods under all settings with the same amount of data and model size." The qualifier carries the argument, because the AV-HuBERT tie is at equal data and size, and claims are to be quoted in full. The claims section quotes it nearly in full.
- **Fix:** Cite it as "the abstract's 'all settings with the same amount of data and model size' claim" and drop the ellipsis.

## 13. Minor: the Fig. 3 confound is understated (M02)

- **Location:** M02 ("The audio-only control runs 600K updates against 1000k or 2000k for AV-data2vec Base").
- **Evidence:** Large pre-training uses the same 1000k/2000k schedules ("we still use the same settings as Base model", Sec. 4.2), and Fig. 3 includes Large settings (Sec. 5.4). A-data2vec also drops modality dropout ("we do not use modality dropout"). The Fig. 3 caption says "in all ASR settings", while Sec. 5.4 says "almost all settings", which is a further internal inconsistency.
- **Fix:** Change "for AV-data2vec Base" to "for AV-data2vec". Optionally add "and without modality dropout". If space allows, add the "all" against "almost all" mismatch to the claims section.

## 14. Minor: the consequence of the RAVEn copy error is not drawn (claims section)

- **Location:** "Where the claims outrun the evidence", bullet 2.
- **Evidence:** With RAVEn's own 2.7 (RAVEn Table 1), AV-data2vec's 2.7 ASR at Large, 1,759 h, 30 h is a tie, not the loss that Sec. 5.1 explains by RAVEn's model size. The target's 33.1 for RAVEn Large at 30 h equals RAVEn's Base, 1,759 h, 433 h value ("1,759 433 33.1 1.9", RAVEn Table 1), which suggests a copy error (inference).
- **Fix:** Append "so the ASR result there is a tie that Sec. 5.1 explains away as a loss" (≈60 characters). Cut an equal amount elsewhere, for example the M12 sentence "Table 4 gives 1.2% AVSR ... Table 2 gives 1.3%", which the Questions and the slots note repeat.

## 15. Minor: "below the same group's prior practice" generalises from one paper (M12)

- **Location:** M12 closing ("Standard: typical of the field, below the same group's prior practice").
- **Evidence:** The same-group priors are AV-HuBERT (no spread; audit `same_group_priors`), Robust AV-HuBERT arxiv-2201.01763 (not among the 6 spread hits) and u-HuBERT (five runs). Only 1 of 3 reports spread.
- **Fix:** "below u-HuBERT's practice [6]".

## 16. Minor: VATLM named without a label or citation (claims section)

- **Location:** "The text concedes the AVSR exceptions (VATLM, u-HuBERT: extra data)".
- **Evidence:** VATLM is arxiv-2211.11275 (first public 2022-11), which is [concurrent]. It is also in the M03 concurrent set. Unlabelled concurrent works are a gate warning.
- **Fix:** Either "VATLM [concurrent]" through the target's citation ("VATLM (target ref [28], [concurrent])") or "a [concurrent] audio-text model".

## 17. Minor: a reference is missing its DOI

- **Location:** References [7] Afouras et al. 2020; bib `afouras2020asr`.
- **Evidence:** The paper has DOI 10.1109/ICASSP40776.2020.9054253, pp. 2143–2147. The target's own reference [27] gives the same pages. The other four DOIs were checked and resolve correctly (ASRU 2023 pp. 1–8; ICASSP 2023 pp. 1–5; NeurIPS 35 pp. 21157–21170; Nat. Mach. Intell. 4, 930–939).
- **Fix:** Add the DOI and pages to refs.json and regenerate the References and bib.

## 18. Minor: process wording in published text and JSON values

- **Location:** md Appendix M02 "(... 2 by title)". extra.json `verification_status.open_items[2]` "Two M02 prior studies are classified by title." and `[1]` "Fig. 2 and Fig. 3 values are not printed in the text; the review uses only the stated directions." slots.json `matched_tier` for M02/M03/M12 "pattern (term search, screened, prior; design count in the cell)". `component_review.topics.*.usual_approach_at_target_time.tier` "pattern (term search, screened)" and `counts_at_target_time.tier` "term search, screened (2 by title)".
- **Evidence:** "by title" and "classified by" describe our own screening, the same family as the banned "classified from" and "by hand". "pattern (…)" and "design count in the cell" are hand-written tier strings, not the rendered "pattern match" label or an audit machine value. The md body itself uses "term search, screened" consistently. (A plain substring check would also flag "prep" inside "preprocessing" in the slots M05 note; that is a false positive and needs no change.)
- **Fix:** In the md, remove "2 by title" (for example: "audio-target regression 2)"). In slots and the extra tiers, use "term search, screened, prior" without "pattern" and without "design count in the cell". Rephrase the open items as facts: "Two M02 prior designs rest on titles and abstracts." Or move these items to the hand-off only.

## 19. Minor: AV2vec's layer ablation is compared without its conditions (M03)

- **Location:** M03 ("its ablation finds 8 of 12 blocks best (5.6% clean AVSR WER, 7.7% with all 12), whereas this paper uses all blocks on the strength of Fig. 2").
- **Evidence:** AV2vec's ablation (Table 3) uses face input, an audio-visual teacher, noise-augmented pre-training and 30 h labelled AVSR. Fig. 2 here is a VSR/ASR/AVSR Base result with an audio-only teacher. Different teacher inputs can change the best K, so "disagree" (Needs next) overstates the conflict.
- **Fix:** Add "(audio-visual teacher, face input)" after "its ablation", and fold this into the Needs-next rewrite from finding 1.

---

## Length budget

The body is 6,934 of 7,000 characters. Net additions from findings 1, 3, 6, 9 and 10 are about +350 characters. Suggested cuts of similar size:
- the M03 closing "Standard: new against prior studies, matched by concurrent work, unrepeated." (−75);
- the Verdict row-gap clause (finding 2, about −90);
- the M12 "Table 4 gives 1.2% AVSR at Large, 1,759 h, 433 h; Table 2 gives 1.3%." (−70; it stays in Questions and the slots note);
- the size clause in the USR 2.0 sentence (finding 7, −35);
- the M02 AV2vec sentence shortened (finding 1, about −80).
