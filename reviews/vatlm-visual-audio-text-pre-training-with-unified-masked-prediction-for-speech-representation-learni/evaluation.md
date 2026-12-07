# Evaluator: a language model separate from the writer

Date: 2026-12-07. Target: Zhu et al., VATLM, arXiv:2211.11275 (v2 text, 19 May 2023), IEEE TMM 26:1055-1064 (2024). The source checked is the target article (arXiv v2 = accepted version; title, authors and Tables I-IV match the TMM record).
Scope: the review .md, slots/verdict/extra JSON, notes.json, claims.md, the three topic audits, and the source passages of the target, USR 2.0 (arXiv:2602.19316), u-HuBERT (arXiv:2207.07036), Pan et al. (arXiv:2203.07996), Ma et al. (arXiv:2202.13084), DualLip (arXiv:2009.05784), LRS (arXiv:1611.05358), LipSound (isca-qu19-lipsound), Kalantari 2015 (isca-kalantari15-xdb), Zhang et al. 2022 (arXiv:2202.07428).

Counts: 5 major, 11 minor. Body is at the limit (6,994 of 7,000), so each fix lists what it can replace. Findings #11 and #10 free about 150 characters.

## Major

### 1. The state-of-the-art gap compares pseudo-labelling with VATLM's result without self-training, and leaves out model size and decoding
- Location: Verdict, sentence 5. M02 "State of the art" line. verdict.json `position`, last sentence. slots M02/M03 `sota`.
- Evidence: USR 2.0 is a pseudo-labelling (self-training) method. Table I of the target gives VATLM Large with self-training at 26.2% VSR and 1.2% AVSR (433 h labelled, 1,759 h AV), so 26.2 is the like-for-like row, not 28.4. USR 2.0 Large has 503M parameters (USR 2.0 Table 5, 24/9 enc/dec) against 332M for VATLM Large (target §IV-B). It also uses joint CTC-attention decoding with beam 40 (USR 2.0 §4.3) against VATLM's attention-only beam 50. USR 2.0 Table 2 itself prints VATLM at 28.4/1.2, which explains the choice, but the review's rules require stating the conditions that decide the result. The relative gap on the matched row is 18% VSR (21.5 against 26.2) and 17% AVSR (1.0 against 1.2) (inference), not 24% and 17%. A better-matched comparison exists at the target's own ablation budget. USR 2.0 Base is 86M parameters, smaller than VATLM Base (107M), and is trained on LRS3-only unlabelled data with 30 h labelled. It reaches 36.2% VSR and 2.9% AVSR (Table 2 left, Base, LRS3), against 48.0% and 3.6% for VATLM Base at 30 h labelled and 433 h AV (Table I). That comparison uses no extra audio or text and a smaller model.
- Fix: Verdict: "...now reaches 21.5% against VATLM's 26.2% VSR WER with its own self-training, at the same hours [4] [later] (503M against 332M parameters)." M02 SOTA line: replace "against 28.4% and 1.2% for VATLM Large, which adds 3,846 h of audio, 452 h of transcribed audio and 600M sentences (beam 50, no LM, Table I): 24% and 17% lower" with "against 26.2% and 1.2% for VATLM Large with self-training (332M, beam 50, no LM, Table I): 18% and 17% lower (inference)". The extra-data list already appears in the Verdict and M03, so this saves characters. Ask the reader for notes entries on USR 2.0 Table 5 and on the Base LRS3 row of Table 2. Optionally use the Base row (36.2 against 48.0) in the table cell.

### 2. The M03 Pan et al. comparison picks VATLM's weaker model and the one metric it loses on
- Location: M03, "Table II lists the prior Libri-Light design [12] at 2.6% LRS2 AVSR WER, VATLM Base at 2.9%."
- Evidence: Target Table II: Pan et al. 43.2 VSR / 2.6 AVSR; VATLM Base 30.6 / 2.9; VATLM Large 24.3 / 2.3. Pan et al. use a wav2vec 2.0 Large audio front end pre-trained on Libri-Light (Pan §1, notes p3), so their model size is closer to VATLM Large than to Base. The sentence gives no model size, leaves out the Large row (which beats Pan's 2.6 AVSR) and leaves out VSR, where VATLM Base is 12.6 points better. This is the review's only line comparing against the deciding prior, and it misleads.
- Fix: cut the sentence (saves about 95 characters). Alternatively: "On LRS2 the prior Libri-Light design [12] reaches 2.6% AVSR and 43.2% VSR WER, VATLM Large 2.3% and 24.3% (Table II)."

### 3. The label-confound sentence mixes two budgets and misses the strongest evidence in Table I
- Location: Verdict, sentence 4. First bullet of "Where the claims outrun the evidence".
- Evidence: The §I sentence quoted as "only 30h labeled LRS3 data" refers to the 1,759 h Base results (42.6 vs 46.1, 3.4 vs 3.8). The decomposition "2.6 of the 3.8 points" comes from Table III. Table III's row 1 (48.0/3.6) and row 5 (51.8) match Table I's 433 h Base rows (notes question 5), so it is a different budget. Stronger and unmentioned: Table I's column "Extra labeled (hrs)" shows "-" for every VATLM row, while it lists 157 h for comparators that use LRW labels. Only the footnote discloses the 452 h of audio-text. The confound also reaches L_p: the phoneme-to-unit model is trained on TED-LIUM3 speech-transcription pairs (§III-C; §IV-B "We train 40k updates for 433 hours of TED-LIUM3 data"). So the text route also rests on transcripts. The authors list this as limitation (1) in §VII, which the review puts in a separate bullet.
- Fix: Verdict: "...the "only 30h labeled LRS3 data" framing (Sec. I) and the "-" under "Extra labeled" in Table I omit 452 h of transcribed TED-LIUM3 audio, whose loss gives 2.6 of the 3.8-point VSR gain at 433 h (Table III, inference)." First bullet: append "; the text route also rests on these transcripts, a limitation the authors list (§VII)". Then delete the last bullet (see #11) to pay for it.

### 4. The M12 verdict reasoning contradicts the topic's own inclusion rule and Appendix count
- Location: M12 closing sentence ("One prior LRS3 study reports run spread (Appendix); the field norm is none: standard."). slots M12 `note` ("1 prior LRS3 study reports run spread, fewer than the 3 the behind rule needs"). M12 audit `usual_approach` pids.
- Evidence: The inclusion rule (Appendix) counts "a variability estimate ... (run spread or a test-set interval)", and the Appendix reports 3 of 21 prior studies that do. The audit decisions include arxiv-2201.02184 (AV-HuBERT, "mean ± over five sampled closed-speaker test sets (App. C)"), which is VATLM's own baseline. So the condition is met by at least 3 earlier papers under the topic's definition. The verdict is standard only because the stated yardstick is "typical of the field" (18 of 21), not because fewer than 3 exist. The audit's `usual_approach` lists arxiv-2201.02184 as an example of "one WER per condition", which contradicts its own include decision.
- Fix: "Three of the 21 prior LRS3 decoders report a variability estimate, AV-HuBERT [2] among them (Appendix); on the typical-of-the-field yardstick (18 of 21) M12 is standard." Slots note: "3 of 21 prior report a variability estimate (1 run spread); yardstick typical of the field: standard." Remove arxiv-2201.02184 from the audit's usual_approach pids.

### 5. The M12 state-of-the-art line mismatches model sizes, and a stronger finding in an already-read prior is missed
- Location: M12 "State of the art" line and the "(inference)" margin sentence.
- Evidence: USR 2.0's "Base" in Table 13 is the 86M model trained on LRS3-only unlabelled data (USR 2.0 Table 5: "Base+ corresponds to the Base model used in related works"). Writing "(Base, 30 h, Table 13)" invites readers to equate it with VATLM Base (107M). Judging VATLM's 0.2- to 0.3-point margins against another method's spread at 36% WER is weak when the prior already read gives the same quantity on the same benchmark. Ma et al. 2022, Table 2 (LRS3, ten runs) reports SD 0.2-0.5 and mean-to-best gaps of 0.2-0.7 points. The target's Table I lists Ma et al. [46] at 37.9 and 31.5, which are Ma's best-of-ten values; the means are 38.6±0.4 and 32.1±0.3 (Ma Table 2, "Best" column). VATLM therefore sets its single runs against a competitor's best of ten runs, a concrete M12 comparability defect the review does not mention.
- Fix: M12 body: "Ma et al. [13] report 0.2- to 0.5-point SDs on LRS3 (Table 2); Table I lists their best-of-ten values (37.9, 31.5), not the means (38.6, 32.1). VATLM's 0.2- to 0.3-point margins sit inside that spread (inference)." Keep USR 2.0 as SOTA but write "(86M Base, 30 h, Table 13)". Ask the reader for a notes entry on Ma Table 2 (rows "Ours - LRS3 438 38.6±0.4 37.9" and "Ours LRW+LRS2+AVSpeech LRS3 1 459 32.1±0.3 31.5").

## Minor

### 6. The M03 prior count misses a known include that is already in the published topic table
- Location: M03 Usual approach, slots M03, Appendix M03, extra.json M03 counts.
- Evidence: The published M03 table this review appends to lists isca-kalantari15-xdb (Kalantari et al., Interspeech 2015, "Cross database training of audio-visual HMMs for phone recognition") as an include. Its audio-stream models are trained on "extensive external audio-only databases". It is a prior AVSR decoder named in its title. The design regex `audio[- ]only (data|dataset|corpus|corpora|speech|training)` misses "databases". If the paper is in the 605 population, prior includes become 5 and the usual design 260 of 265. The verdict does not change.
- Fix: add `databases?` to the regex or decide the known include. Update "four"/"4"/"261" across text, slots, Appendix and extra.json.

### 7. The TED-overlap bullet says the text corpus comes from TED, but §IV-A does not say so
- Location: "Where the claims outrun the evidence", bullet 6.
- Evidence: §IV-A says LRS3 is "extracted from TED English talks" and TED-LIUM3 audio is "extracted from the TED website". Cantab-TEDLIUM is described only as an "English text dataset ... for training neural language models, which contains a total of about 600M English sentences". u-HuBERT §4.1 describes TED-LIUM3 as "collected from the same domain as LRS3".
- Fix: "Paired audio and LRS3 both come from TED talks (§IV-A); test-talk overlap is not addressed." This is shorter. Keep Cantab-TEDLIUM in the Questions only.

### 8. The "first work" claim is quoted without the authors' hedge, and "holds" is broader than the evidence
- Location: M02 body ("their claim "this is the first work ..." holds (Sec. VI)").
- Evidence: Source §VI: "To the best of our knowledge, this is the first work to integrate both visual information and textual information into speech representation learning in a unified framework." The rules require quoting claims in full and crediting the authors' own hedges. The check covers 265 lip-reading decoders, but the claim is about speech representation learning in general. The target's own ref. [50], VATT (NeurIPS 2021, prior), already learns jointly from video, audio and text, though not for speech recognition, as §II-B states.
- Fix: "Their hedged claim to be the first to join visual and textual information in speech representation learning (Sec. VI) holds for the 265 prior decoders (Appendix); VATT, their [50], joined video, audio and text outside speech recognition." This is about the same length as the current sentence plus the SpeechT5 clause; SpeechT5 can stay in the Appendix only.

### 9. The text-to-unit lineage names one of two concurrent sources, and a same-group prior decoder is not named
- Location: M02 Usual approach ("credited to SpeechLM [7]"). Appendix, dating line.
- Evidence: §III-C: "we employ a sequence-to-sequence phoneme2unit model ... like [21], [53]", where [53] is SpeechUT (arXiv:2210.03730, 2022-10, same group, [concurrent]). The rules require naming the authors' own earlier designs. Zhang, Zhang, ..., Dai, "Learning contextually fused audio-visual representations for AVSR" (arXiv:2202.07428, prior; Zi-Qiang Zhang, Jie Zhang and Li-Rong Dai are VATLM co-authors; target ref. [33], Table I row 9.1/67.8) is a same-group prior AVSR decoder with no audio-only corpus and no extra text. The Appendix does not mention it.
- Fix: Appendix: "...SpeechLM [7] and SpeechUT (arXiv:2210.03730) [concurrent], SpeechT5 [8] (prior); same-group prior decoder arXiv:2202.07428 uses neither extra audio nor text."

### 10. Wrong location for the 51.8%, and the "data gain" point restates the authors' own reading
- Location: "Where the claims outrun the evidence", bullet 2.
- Evidence: AV-HuBERT Base 51.8% (30 h labelled, 433 h AV) is in Table I, not in §V-A prose. §V-B already says "the use of visual irrelevant data in the pre-training stage can also improve the performance of the VSR task", so the authors attribute the gain to the extra data themselves. The bullet presents their reading as the review's finding.
- Fix: merge into bullet 1 as "(row 5 equals AV-HuBERT Base, Table I)" and drop the "data gain" clause. This frees about 70 characters.

### 11. An authors' caveat sits in the overreach list as if it were a finding
- Location: last bullet of "Where the claims outrun the evidence".
- Evidence: "The authors concede that the phoneme-to-unit model needs paired ASR data (§VII)" is credited, but a limitation the authors state is not a claim that outruns evidence.
- Fix: fold it into bullet 1 (see #3) and delete the bullet. This frees about 85 characters.

### 12. An internal inconsistency on TED-LIUM3 hours is missed
- Location: Questions for the authors.
- Evidence: §IV-A says TED-LIUM3 "contains 452 hours"; §IV-B says the phoneme2unit model is trained "for 433 hours of TED-LIUM3 data".
- Fix: replace "Which pre-training hours does Table III use?" with "Is the phoneme-to-unit model trained on 452 h or 433 h of TED-LIUM3 (§IV-A, §IV-B)?" Table III's budget is already settled by row matching (notes question 5) and can be stated with "(inference)".

### 13. The M03 state of the art attributes the whole VATLM gain to M03 and leaves out the concurrent comparator's result
- Location: M03 State of the art ("in 2022 VATLM Large led AV-HuBERT Large by 0.2 points ... and by 0.7 after self-training").
- Evidence: That margin bundles M02, M03 and the transcribed audio. The component-level comparator, u-HuBERT [concurrent], added the same 452 h of TED-LIUM3 audio without transcripts and reports 29.1% VSR (Large, 433 h labelled), against 28.6% for AV-HuBERT (u-HuBERT results table; also USR 2.0 Table 2). This is a direct sign that untranscribed TED-LIUM3 audio did not lower VSR WER, which also supports the label confound in #3.
- Fix: "in 2022 u-HuBERT [3] [concurrent], adding the same TED-LIUM3 audio without transcripts, reached 29.1% VSR WER against AV-HuBERT's 28.6% and VATLM's 28.4% (Large, 433 h)." Ask the reader for a notes entry on u-HuBERT's table.

### 14. The novelty claim for M02 lacks the full-collection step in its usual form
- Location: M02 audit (`fulltext_pattern: null`, no `recall_sample`). Verdict "0 of 265 prior".
- Evidence: The rules require a full-collection pattern search plus a recall sample for absence claims. Checked independently: a search of every source text for text-to-unit / phoneme-to-unit / "unpaired text" and for text-to-lip / text-to-video / text-to-viseme finds only DualLip (prior, already an include), the target, a 2022-09 attention-regularisation paper and later or synthesis-only works (speech-driven facial animation, avatar synthesis). No counterexample exists before 2022-05 in any signal, and DualLip remains the right deciding prior (the closest design: unpaired text entering lip-reader training through generated video). The claim stands, but the audit should record the step.
- Fix: run `--fulltext-pattern` for M02 and store its count and recall sample. No text change needed beyond the Appendix count.

### 15. A DualLip number omits its condition
- Location: M02 body ("GRID CER 10.9% to 2.66%").
- Evidence: DualLip Table 1: 2.66 is the "GRID (w/ duration)" setting; without duration it is 4.61. Notes p7 records "(with duration)", but the review text drops it.
- Fix: "GRID CER 10.9% to 2.66% with duration" (+14 characters), or drop the GRID figure.

### 16. Table cells drop the tier and the deciding conditions
- Location: 13-components table, M02/M03/M12 rows.
- Evidence: The Usual column reads "261 of 265 prior decoders" with no "upper bound", although the slots `matched_tier` says upper bound. The SOTA cells read "21.5% VSR WER at 433 h" with no model size, self-training comparator or decoding, and the M12 tier lacks "upper bound".
- Fix: "...; 261 of 265 prior (upper bound)". SOTA cell: "[4] 21.5% VSR WER, Large, 433 h (VATLM 26.2% with self-training)".

## Checked and correct
- 8.4% stated vs 7.6% computed ((46.1-42.6)/46.1); AVSR 3.8 in §I vs 4.0 in Table I (AV-HuBERT Base, 30 h, 1,759 h). Correct.
- Table III arithmetic: 48.0 → 48.3 (−L_p), 3.6 → 3.9 AVSR (−L_a), 49.2 (−L_p−L_a), 51.8 (−L_p−L_a−L_ap), so 2.6 of 3.8 points. Correct.
- "rises significantly" is quoted exactly (§V-D) and untested; no significance test or runs anywhere.
- Swapped labels: §V-C "the AVSR and VSR tasks are able to achieve WERs of 24.3 and 2.3, respectively" against Table II (VSR 24.3, AVSR 2.3). Correct.
- "only 30h labeled LRS3 data" (§I) is quoted exactly; Table I footnote matches.
- USR 2.0 values: 21.5 / 1.3 / 1.0 (Large, LRS3+Vox2, 433 h), beam 40 with CTC weight 0.1, 36.2±0.5 and 2.9±0.1 over three seeds (Table 13). Correct, apart from the condition issues in #1 and #5.
- u-HuBERT 452 h TED-LIUM3, same fourth-iteration targets (§4.1); Pan 2.6 vs VATLM Base 2.9 (Table II); Ma et al. ten runs (§1.3 "Our Approach"). Correct.
- M02 "0 of 265 prior, 0 of 37 concurrent": no counterexample found (see #14). SynthVSR (2303.17200) is correctly [concurrent] and is a synthesis route.
- DOIs and dates: SpeechLM 10.1109/TASLP.2024.3379877 (TASLP 32:2177-2187, 2024; arXiv 2209 = [concurrent]); SpeechT5 10.18653/v1/2022.acl-long.393 (ACL 2022, 5723-5738; arXiv 2110 = prior); VATLM 10.1109/TMM.2023.3275873 (26:1055-1064, 2024); u-HuBERT, DualLip and Peymanfard DOIs resolve to the stated records.
- Banned wording and language: no Japanese characters, tool or model names, or listed banned terms in the published .md or in JSON values. The only hit is "Pattern" inside the CVPR venue name, and generated link labels are allowed. The verification_status open item is acceptable there.
