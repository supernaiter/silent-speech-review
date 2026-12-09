# Evaluator: a language model separate from the writer

Target: Chen, Hu, Zhang, Zou, Zhu, Chng, "Leveraging Modality-specific Representations for Audio-visual Speech Recognition via Reinforcement Learning" (MSRL), AAAI 2023 37(11):12607-12615, doi:10.1609/aaai.v37i11.26484, arXiv:2212.05301 (v1 2022-12; source text v2, 2 Feb 2023, carries the AAAI copyright line, so it is the camera-ready version).
Date: 2026-12-09. Inputs checked: review .md, slots, extra.json, verdict.json, row, refs, notes.json, three audits; target source text; source texts of arxiv-2402.05457 (UADF), arxiv-2407.03563 (Kim et al.), arxiv-2104.09482 (Yu et al.), isca-shi22_interspeech, arxiv-2201.02184, isca-miyajima00_icslp, isca-potamianos00c_icslp, oa-W3099202502; published topic tables at silent-speech-review origin/main 63b95f0; Crossref records for all six DOIs.
Gate rerun (read-only): check_review.py 0 FAIL, 1 WARN (papers read in full, caused by reused tables), body 6,994 characters.

Counts: 2 major, 4 medium, 9 minor (15 findings).

## Findings

### 1. Major: M03 misses a deciding prior, and the usual-approach label is wrong
- Location: M03 "Usual approach" line; 13-components row M03 ("Cross-entropy or CTC only (115 of 117 prior)"); slots.json M03 `field`; extra.json M03 `usual_approach.design`; Appendix M03; audit `usual_approach_<slug>`.
- Evidence: The 117 prior AVSR decoders include HMM systems trained by maximum likelihood and by discriminative error criteria, not by "token-level cross-entropy or CTC". isca-miyajima00_icslp (Miyajima, Tokuda, Kitamura, ICSLP 2000, doi:10.21437/ICSLP.2000-446), which is in the prior list, optimises the audio and visual HMMs and the fusion stream weights with minimum-classification-error GPD training: "Audio/visual HMM parameters are optimized with the generalized probabilistic descent (GPD) method, and their likelihoods are combined using model-dependent stream weights which are also estimated with the GPD method" (Abstract). Its introduction says MCE "has been successfully applied to the stream weight estimation". isca-potamianos00c_icslp (also prior) defines stream exponents through a misclassification-error measure, and oa-W3099202502 (JSALT 2000) names GPD and MMI training of stream weights. The `mwer` regex and inclusion rule (b) list MWER, MBR, sMBR and MPE but not MCE or GPD, so the count of "2 expected-error uses" leaves these out. Miyajima et al. trained an audio-visual fusion module against a recognition-error criterion. That is the closest prior to MSRL's reward-trained fusion policy, and the review does not name it.
- Fix: Relabel the usual approach as "no sequence-level or error-criterion objective named (pattern match)", recount with MCE/GPD added to (b), and update the 115 and 2 everywhere. In M03 add one clause naming Miyajima et al. 2000 (MCE/GPD-trained stream weights) as a prior that trains fusion weights against a classification-error criterion, and add it to refs. The verdict stays standard and is stronger for it. To stay within the length limit, shorten "2 HMM-era systems use MPE or fMPE training and 115 use token-level cross-entropy or CTC only" to "n HMM-era systems train streams or stream weights by MPE, fMPE or MCE, e.g. [n]".

### 2. Major: banned wording "term search" in published text and JSON values
- Location: .md M03 usual approach ("term search, upper bound, Appendix") and the Appendix (four times: "by term search" ×3, "Term search of every source text"); slots.json `matched_tier` for M03, M06 and M12 ("regex term search (...)"); extra.json and <slug>.json topic `tier` ("term search, upper bound") and the key `term_search_unique_published`; audit additions for this review (M03 `inclusion_rule_<slug>` "a whole-collection term search", `usual_approach_<slug>.tier` "term search" in all three audits).
- Evidence: "term search" is on this review's banned list. "Upper bound" is acceptable only as the glossary qualifier of the pattern-match tier, not as a process note.
- Fix: Use the glossary tier "pattern match (unique studies)" or "pattern match, mention count". The Appendix sentence becomes "published table 1,178 unique studies, pattern match". Rename the extra.json key to `pattern_match_unique_published`. Net length change in the body is about −10 characters.

### 3. Medium: the "21%" matched gain does not state its SNR range, and the 30 h case is missing
- Location: Verdict ("against their own matched baseline it is 21% (Table 3, inference)"); M12 paragraph; verdict.short; row `key_result`.
- Evidence: Table 3's own avg column covers -15 to +5 dB, where the matched gain is 30.2% (18.9 to 13.2). The 21% comes only from re-averaging -10 to +5 dB to match Table 4: own modality-invariant 12.8 against MSRL 10.1 = 21.1%, the same figure UADF Table 6 prints. A reader who checks "Table 3" will get 30.2%. The 30 h case shows the same effect: own run (32.3/16.4/7.37/4.87, mean 15.2) against MSRL (24.9/13.0/6.36/3.97, mean 12.1) gives 20.9%, against the claimed 27.5%. So both of the paper's figures (32.5% and 27.5%) fall to about 21% like-for-like, and the confound holds at both data sizes.
- Fix: Verdict: "...against their own run over the same -10 to +5 dB it is 21% at 433 h and 21% at 30 h (Tables 3-4, inference)". This costs about 35 characters; recover them by cutting "The target cites neither." in M06 (see the length note).

### 4. Medium: M12 state of the art compares copied cells across papers and is off the slot's step
- Location: M12 "State of the art" line; 13-components row M12; extra.json M12 `state_of_the_art`.
- Evidence: (a) The 7.2% for MSRL in Kim et al. Table 1 is copied from MSRL's Table 4 ("MSRL [10] noisy 22.4 11.3 ..."). Kim's 5.4% comes from Kim's own mixtures. This is the same copied-cell comparison the review criticises in MSRL's Table 4. (b) Speech noise in both papers is drawn from LRS3 utterances, not MUSAN (Kim Sec. 4.1: "MUSAN (babble, music, and natural) and LRS3 (speech)"), so "(..., MUSAN noise)" is wrong for the cited cell. (c) M12 is the evaluation-protocol slot. The published topic table records Whisper-Flamingo 0.76% clean (2024, 1,759 h) as its state of the art. The published review of the robust AV-HuBERT paper, on the same topic, cites mean ± SD over three seeds (arxiv-2602.19316, 2026) as the protocol state of the art. (d) "MSRL is not dominated" holds only inside Kim's table at 433 h: MSRL is better there at babble -10 dB (22.4 against 25.8 or 22.7) and clean (1.3 against 1.5).
- Fix: "In 2024 Kim et al. (AV-HuBERT Large, 433 h, own LRS3 speech-noise mixtures) report 5.4% at -10 dB against 7.2% copied from MSRL, and 1.5% against 1.3% clean [7] [later], a cross-paper comparison. A three-seed mean ± SD protocol exists only later (2026)." Also scope "not dominated" to 433 h, or drop it. Keep the table cell short.

### 5. Medium: M06 novelty sentence without an Appendix count
- Location: M06 ("New is the pairing of an audio-visual stream with a visual-only one, motivated by ...").
- Evidence: SKILL writing rules require novelty wording to refer to the Appendix in the same sentence. The M06 audit has a `sep_vsr_model` count (prior 5 pattern matches; 2 checked and excluded; the rest are not reported in the Appendix). No read prior supports the absence.
- Fix: "None of the 5 prior pattern matches for a separately trained lip reader pairs it with an audio-visual stream (Appendix)", after checking the remaining three. Otherwise drop "New is" and keep only the motivation clause, which saves about 60 characters.

### 6. Medium: the missing-appendix finding overstates what is missing
- Location: "Where the claims outrun the evidence", bullet 4 ("The noise-mixing recipe is deferred to an appendix the paper lacks (Sec. 4.1)").
- Evidence: Sec. 4.1 states "For the noisy test set, we follow the categories and mixing strategy from prior work (Shi, Hsu, and Mohamed 2022)" and names the MUSAN, LRS3 and DEMAND sources. What it defers is "The detailed data pre-processing strategy". The source text (arXiv v2, the AAAI camera-ready) has no appendix. Whether the AAAI supplementary material had one is not established.
- Fix: "Seen-noise mixing follows [2], but the pre-processing and the DEMAND mixing for Table 5 are deferred to an appendix absent from the published text (Sec. 4.1)". The length is similar.

### 7. Minor: "up to 17.6%" is an understatement, not an overclaim
- Location: "Where the claims outrun the evidence", bullet 2.
- Evidence: The figures are correct: 17.6% is 30 h Small (4.10 to 3.38), and 433 h Small gives 21.7% (1.84 to 1.44, Table 2). The paper understates its own clean gain, so this belongs with the internal inconsistencies, not with overreach.
- Fix: Merge it into the "Tables disagree" bullet: "Sec. 5.1's 'up to 17.6%' clean reduction is below Table 2's 21.7% (433 h Small, inference)".

### 8. Minor: "and decoding" is unsupported for RNN-T and TM-seq2seq
- Location: "Where the claims outrun the evidence", bullet 1.
- Evidence: Table 4 gives only labelled hours (34K, 595). No notes entry records their decoding or LM.
- Fix: "values trained on 34k and 595 h (Table 4)". This also notes that the authors disclose the copied and re-run cells themselves (Sec. 5.3).

### 9. Minor: imprecise descriptions of the M06 priors
- Location: Verdict ("per-stream token posteriors ... [3], [4]"); M06 ("published for end-to-end AVSR on LRS2 and LRS3 in 2021 [4]").
- Evidence: Heckmann 2002 fuses frame-level ANN/HMM a-posteriori probabilities, not token posteriors. Yu et al. 2021 pre-train on the LRS2 and LRS3 pretrain sets, fine-tune on LRS2 and test on LRS2 only (Sec. 4.1, 4.3; Table 1 lists the LRS2 test set only).
- Fix: Verdict: "per-stream posteriors". M06: "for end-to-end AVSR on LRS2 in 2021".

### 10. Minor: the unseen-noise range applies to 433 h only
- Location: M12 ("12.5% to 27.1% relative").
- Evidence: Sec. 5.4 gives 12.5/17.2/12.5/27.1% for 433 h and 20.7/16.4/17.9/25.7% for 30 h.
- Fix: "(12.5% to 27.1% relative at 433 h)".

### 11. Minor: table counts against slots.json rules
- Location: 13-components rows M03, M06, M12; slots.json `matched` = null with `n` = null.
- Evidence: The rendered table shows "115 of 117", "80 of 117" and "71 of 117" while `matched` is null. The M06 and M12 figures are mention counts but are not labelled as such in the table (writer brief, "Component table counts").
- Fix: Either set `matched` to the integer with n = 117 and tier "pattern match (mention count)", or label each cell "(mention count, 80 of 117 prior)". M03 changes with finding 1.

### 12. Minor: same-group [concurrent] AVSR work not named
- Location: Appendix, dating paragraph ("Same-group work: ...").
- Evidence: Three AVSR decoders by Hu, Chen, Chng et al. sit in the [concurrent] 23: arxiv-2305.09212 (2023-05), acl-2023-848-univpm (arXiv 2306.10563) and arxiv-2306.10567 (2023-06). The group has no earlier AVSR decoder in the collection. The cited prior is Chen et al. 2022c (SCST for ASR), which is correctly described through the target's Sec. 2.
- Fix: Add "same-group [concurrent]: three AVSR decoders (2023-05, 2023-06), none with RL fusion; no earlier same-group AVSR decoder". About 100 characters, in the Appendix, so outside the body limit.

### 13. Minor: the known-item miss is explained as a process note
- Location: Appendix ("the miss, AV-HuBERT, is summarised as lip reading").
- Evidence: arxiv-2201.02184 reports lip reading and ASR, and no AVSR decoding (no AVSR results in the text). It is correctly outside the population, so it is not a real miss.
- Fix: "Known-item recall over the AVSR decoders the target cites: 6 of 6 (AV-HuBERT [2201.02184] reports lip reading and ASR only)". Apply the same change in the audit known_item_recall notes.

### 14. Minor: verdict.json has no "position"
- Location: verdict.json and <slug>.verdict.json.
- Evidence: SKILL step 5 and every published verdict.json checked (naturall2s, robust AV-HuBERT, PCPG) have `{"short", "position"}`.
- Fix: Add "position" with the Verdict text.

### 15. Minor: M12 does not state what the missing spread costs
- Location: M12 paragraph.
- Evidence: "standard" is correct under the typical-of-the-field yardstick: 107 of 117 prior decoders mention no variability (Appendix), and the published robust AV-HuBERT review rates the same gap standard. But Sec. 5.3 claims "the best performances in all kinds of noises and SNR levels" on margins of 0.1 to 0.3 points (clean 1.4 against 1.33; natural +5 dB 1.9 against 1.6; music +5 dB 1.8 against 1.7; Table 4), which no spread supports.
- Fix: Add one clause: "the 'best in all ... SNR levels' claim (Sec. 5.3) rests on 0.1 to 0.3-point margins with no spread".

## Checked and correct
- All six DOIs match their publication records (title, authors, pages): 10.1609/aaai.v37i11.26484 (12607-12615), 10.21437/Interspeech.2022-99, 10.21437/ICSLP.2002-434, 10.1109/ICASSP39728.2021.9414553, 10.1109/FG47880.2020.00010, 10.1109/SLT61566.2024.10832305. [6] (ICLR 2024) has the arXiv locator only.
- Labels: [6] and [7] are [later]; [2], [3], [4] and [5] are prior.
- Window: first public 2022-12, prior before 2022-06, [concurrent] 2022-06 to 2023-06. Population 117 + 23 + 122 + 11 = 273, with no duplicates and the target excluded.
- M03: no prior AVSR decoder uses metric-reward policy gradient. PCPG is the only error-rate-reward speech decoder in the collection (whole-collection title check agrees). Same-group SCST (ICASSP 2022) is cited in the target's Sec. 2.
- UADF Table 6: 9.9 against 10.1 babble average (-10 to +5 dB), 12.8 for the audio-visual model, 21.1% WERR, 1.36 against 1.33 clean. The static weights really are set per SNR: App. A.4, "w of AV-HuBERT is {0.5, 0.65, 0.7, 0.75, 0.85} for SNR {-10, -5, 0, 5, clean}". So 10.6% and "2.2 of 2.7 points" hold. This is like-for-like, because the AV-HuBERT column equals MSRL's own modality-invariant run.
- Table 4 copied babble cells: 34.9/16.6/5.8/2.6 match Shi et al. Table 2. 34.9 − 30.3 = 4.6. Cross-table disagreements are confirmed: 3.97 against 4.1 (30 h, +5 dB) and 22.3 against 22.4 (433 h, -10 dB).
- M06 counts 80/67/42 and M12 counts 71/46/10 match the audits.
- M07 not_reported is correct: the paper mentions language-model rescoring only as inspiration (Sec. 1) and nowhere states LM use. M09 and M10 not_applicable are correct.
- Reused published tables are append-only: every origin/main entry is kept, `tally` is unchanged, `read_fulltext` grows 17→20, 108→111 and 148→151, and new keys are review-suffixed.
- No Japanese and no model names found. Apart from finding 2, the other banned terms do not occur in published text or JSON values.

## Length note
Body is 6,994 of 7,000. Findings 3, 6, 10 and 15 add about 120 characters. Findings 2, 5 (drop "New is ..." if not supported), 7 (merge bullets), 8 and 9, plus deleting "The target cites neither." (M06), remove about 170. Net change is within the limit.
