# Evaluator: a language model separate from the writer

Review: MLCA-AVSR: Multi-Layer Cross Attention Fusion based Audio-Visual Speech Recognition (Wang, Guo, Zhou, Xie; ICASSP 2024; arXiv:2401.03424, first public 2024-01).
Evaluation date: 2026-12-05. Sources checked against the target text (arXiv v3), the named papers' text (Wu et al. 2021, VE-KWS, SLCA, CMFE, Hourglass-AVSR, Dai et al. 2024, AVEC), the topic tables, the slot and verdict JSON, the claim table and Crossref records.

Severity: High = a factual error or an unsupported absence/novelty claim that changes a position; Medium = wording stronger than the evidence, a mislabelled count or a missing condition; Low = precision, fairness or hygiene.

Findings: 22 in total (2 High, 10 Medium, 10 Low).

Length: the body is at 6,975 of 7,000 characters. Each fix below is worded to replace text, not add to it; suggested cuts are listed at the end.

---

## H1. "Symmetric two-encoder form, published concurrently by two groups" misdescribes both concurrent works

- Severity: High
- Location: M06 section, paragraph after State of the art ("New is the symmetric two-encoder form, published concurrently by two groups [7], [8] ..."); also "What the field needs next", bullet 2.
- Evidence: Hourglass-AVSR [8] Sec. 2.4: "we introduce a visual-audio cross-attention after each visual encoder layer, which takes the visual hidden representations as the query vector and the audio encoder output as the key and value vectors". That is one direction, in the visual encoder only, against the audio encoder's output. CMFE [7] Sec. II-B calls itself an "audio-dominated cross-modal fusion Encoder", inserts the cross-attention "into the conformer of the audio branch", and contrasts it explicitly with "conventional symmetric dual-branch structures". Neither is symmetric. The review contradicts itself: the next-experiments bullet treats [8] as "one-directional in-encoder cross-attention". VE-KWS [4] is symmetric (both modalities), but with a single layer.
- Fix: "New is cross-attention in both directions at several encoder depths; the [concurrent] in-encoder designs are audio-dominated [7] or visual-only against the audio output [8], the latter lowering dev22sd cpCER from 29.7% to 28.2%." The rewrite is about the same length.

## H2. "None of the 134 prior AVSR decoders uses it" rests on dropping an audio-visual recogniser from the population

- Severity: High
- Location: Verdict, sentence 2; M06 Usual approach ("with no in-encoder cross-attention design on reading"); Appendix M06 ("Outside the subset, read: [3], [4]"; known-item recall 0.5); verdict.json and the row's summary ("prior in-layer designs exist").
- Evidence: Wu et al. 2021 [3] is titled "Audio-Visual Multi-Talker Speech Recognition in a Cocktail Party". Its ledger labels it an "audio-visual speech recognition study", and the published M06 AVSR topic table lists it as a candidate. The Appendix population rule removes surveys, datasets, perception, neuroimaging, enhancement or separation without recognition, synthesis and keyword spotting. None of these covers a multi-talker AVSR decoder. The rule therefore puts Query Vision inside the prior AVSR subset, and Query Vision places visual cross-attention inside every layer of the speech encoder (Sec. 3.1, "it only modifies the inner structure of each layer"). The known-item recall of 0.5 comes from this exclusion. The rule applies only to VE-KWS (keyword spotting).
- Fix: put [3] in the prior subset (135 prior). In the Verdict, write: "In-encoder cross-attention predates it in AVSR, one of 135 prior decoders (Query Vision [3], Appendix), and in keyword spotting [4]". Update the Appendix line ("in-encoder fusion ... 1 design on reading ([3])"), the M06 known-item recall, slots.json n, and the audit's per-review tally. The verdict stays standard.

## M1. State-of-the-art gap: 1.07 points is measured against a value the line does not name, and the relative base is reversed

- Severity: Medium
- Location: M06 State of the art ("MLCA's 30.57% and 29.13% are 2.02 and 1.07 points higher (6.6% and 3.7% relative)").
- Evidence: the only reference value named in that line is 28.55% (Dai et al., single system). 29.13 − 28.55 = 0.58, not 1.07. The claim table shows that 1.07 is 29.13 − 28.06, which is ROVER against ROVER. Both percentages divide by MLCA's own value (2.02/30.57, 1.07/29.13). Measured against the state-of-the-art reference they are 7.1% (2.02/28.55) and 3.8% (1.07/28.06).
- Fix: "MLCA's single system (30.57%) trails it by 2.02 points (7.1% relative), and after ROVER (29.13% vs 28.06% [5]) by 1.07 points (3.8%), under a different diarization (inference)."

## M2. "Now" and "no [later] MISP2022 result" are absence claims that the Appendix does not support

- Severity: Medium
- Location: Verdict ("The best MISP2022 single system now scores 28.55%"); M12 State of the art ("no [later] MISP2022 result (Appendix)"); verdict.json position ("now reaches"); the per-review SoA metric strings in the M02/M06/M12 appended audit entries.
- Evidence: Appendix M12 gives "[Later] (86): MISP 9, cpCER 0". Nine [later] AVSR decoders name MISP, and none of them is classified. The audit's per-review dated counts list no ids for the [later] bin, so the nine cannot be traced. A cpCER count of zero does not rule out [later] MISP2022 results reported as oracle-segment CER, the target's own Tables 1-3 metric, or cpCER under another spelling.
- Fix: classify the nine and name any MISP2022 result. If that is not done, replace the phrase with "no [later] cpCER match among 86 [later] decoders (pattern match, Appendix)" and drop "now" from the Verdict and verdict.json.

## M3. Rank-1 training hours: the conflict between the two sources is stated only in JSON

- Severity: Medium
- Location: M07 paragraph ("The rank-1 entry [11] used 3300 training hours against 1300 [5]").
- Evidence: Dai et al. Table 4 gives "NIO ... 3300 hours", while Hourglass-AVSR Table 3 gives "MCC-AVSR [14] 2022 1st 3,498" (its ref. [14] is the NIO paper) and 1,272 h for SLCA. The review is built on Hourglass, yet the body states 3,300 h as fact. The conflict appears only in verification_status.
- Fix: "used 3,300 h [5] (3,498 h in [8]) against about 1,300 h". This adds about 20 characters; take them from the cuts at the end.

## M4. The Usual approach generalises beyond its counts

- Severity: Medium
- Location: M06 Usual approach ("The 134 prior AVSR decoders fuse encoder outputs: concatenation is named in 89 and cross-attention in 11 (pattern match)").
- Evidence: 89 and 11 are overlapping mention counts, and the remaining decoders are not assigned a design. The target itself (Sec. 1) notes prior work that concatenates the raw audio and video sequences into a shared self-attention encoder (its refs [2, 12]). AV-HuBERT, a prior decoder in the wiki, concatenates audio and visual features channel-wise before a shared Transformer. These are fusion during representation learning, which bears on the second half of the "first attempt" claim.
- Fix: "Of 134 prior AVSR decoders, 89 name concatenation and 11 cross-attention (pattern match, overlapping; the rest not assigned a design); early fusion into a shared encoder also exists (target Sec. 1)." This is about the same length.

## M5. Complement counts are labelled as classified designs

- Severity: Medium
- Location: M02 Usual approach ("133 of 134 prior AVSR decoders put losses on the final output only ... (pattern match, read, Appendix)"); slots.json M02 matched 133 with tier "pattern match then read"; Appendix M07 ("so 131 report single systems"); slots.json M07 matched 131.
- Evidence: the M02 pattern matched one study, and that study was read. The other 133 are studies with no intermediate-CTC match, never opened, and the pattern cannot detect other intermediate losses: the published M02 table itself records one prior study with a different intermediate-layer loss. The same applies to M07, where 131 are studies with no ROVER match. Other use-time combination (n-best fusion, ensembling) is not searched. Neither number is a design count.
- Fix: in the text, write "133 of 134 have no intermediate-CTC match" and "ROVER is named in 3 of 134". In slots.json set the tier to "no pattern match (complement)", or set matched to null as the count rule requires. M12 "at least 107" is a correctly stated lower bound and stays.

## M6. "Which no baseline receives" states as fact what the paper leaves unstated

- Severity: Medium
- Location: Verdict, sentence 3 ("their Inter-CTC losses, which no baseline receives (Sec. 2.3, 3.3.2)").
- Evidence: notes entry t64 and the M02 section ("Add and MLP carry no stated intermediate loss") both say the paper does not state whether the enlarged Add and MLP baselines carry Inter-CTC. Sec. 3.3.2 is silent. The Verdict turns that silence into a fact.
- Fix: "... with their Inter-CTC losses, which no baseline is stated to receive". This adds 9 characters.

## M7. Authors' own disclosures and hedge are not credited, and the "first attempt" quote is cut

- Severity: Medium
- Location: Verdict ("The 'new SOTA' needs ROVER"); "Where the claims outrun the evidence", bullets 1-2; M06 quote of the "first attempt" claim.
- Evidence: the authors themselves tie the SOTA to fusion in the Abstract ("Following the fusion of multiple systems, our proposed approach surpasses the first-place system"), in Sec. 3.3.4 ("After applying ROVER ...") and in Sec. 4 ("after multi-system fusion"). Only Sec. 1 ("surpasses the first-place system ..., achieving a new SOTA result") omits it. The full claim reads: "To the best of our knowledge, this is the first attempt to integrate the cross-attention module into the intermediate layer of modality encoders and simultaneously conduct modality fusion during representation learning." The review cuts it before "and simultaneously ...".
- Fix: replace "needs ROVER over unnamed systems" with "rests on ROVER, as the Abstract and Sec. 3.3.4 state, over unnamed systems; Sec. 1 omits this". Quote the claim in full in the M06 section, or end the quote with an ellipsis that keeps "To the best of our knowledge".

## M8. "The paper cites both" hides the substantive point: the paper misdescribes the prior it cites

- Severity: Medium
- Location: M06 paragraph ("the paper cites both (Appendix)") and its "same group" phrasing.
- Evidence: the target cites Wu et al. [10] and VE-KWS [11] in Sec. 1 among works that "adopted a cross-attention module to capture inherent alignments and complementary information between fully encoded audio-visual representations [9, 10, 11]". Query Vision is not encoder-output fusion. "The same group's VE-KWS" reads as Wu et al.'s group (Qian et al.). VE-KWS is in fact from the target's own group: Zhang, Wang, Guo, Fu, Xie et al. VE-KWS's cross-attention sits in a single Transformer layer on the ResNet3D output (VE-KWS Sec. 2.3), which is close to the target's own SLCA output fusion. It is a weak precedent for fusion at several depths.
- Fix: "...and the authors' own VE-KWS paired self- and cross-attention in a single layer per modality [4]; the paper cites both as fusion of fully encoded representations (Sec. 1)." This is about the same length.

## M9. Table 4 rank comparisons mix diarization and challenge conditions; the caveat appears only for Dai et al.

- Severity: Medium
- Location: Verdict sentence 4; M07 paragraph; "Where the claims outrun the evidence", bullet 2.
- Evidence: MLCA's Devsd/Evalsd scores use the SD model of its ref. [28] (9.43% DER on Dev), shared with SLCA, so MLCA against SLCA is like-for-like on segmentation. The rank-1 (NIO) and rank-3 (XMU) entries are challenge submissions with their own diarization. MLCA was evaluated after the challenge (Sec. 3.1: "In order to compare the performance of our system with the participants' of MISP2022"). The 0.45-point margin over rank 1 therefore compares across diarization systems, and the combination state of the rank-1 entry is not stated, as verification_status records.
- Fix: in the M07 paragraph, change "(inference)" to "(inference; diarization and the rank-1 combination state differ or are not stated)".

## M10. The state of the art's ROVER also includes an audio-only member; the review notes this only for SLCA

- Severity: Medium
- Location: M07 Usual approach and State of the art.
- Evidence: Dai et al. Sec. 7.4: "we rescore the output transcripts of A0, AV0, and A6", and A0 is their audio-only baseline (appendix figure legend: "Baseline (A0) with audio-only input"). The review faults SLCA for fusing "five systems, three audio-only" but gives 28.06% for Dai et al. as "ROVER over three named systems" without the same note.
- Fix: write "after ROVER over three named systems, one audio-only [5]". This adds about 15 characters.

## L1. The state-of-the-art conditions are missing outside M06

- Severity: Low
- Location: Verdict sentence 5; M02 and M12 State of the art lines; verdict.json position.
- Evidence: the M06 line states 1,000 h, Dai et al.'s own diarization and "under a different diarization". The Verdict, M02 and M12 give 28.55% bare. Dai et al. also evaluate on far-field data only (Sec. 6), while the target does not state which channel its Eval/Evalsd scoring uses.
- Fix: add "(own diarization, 1,000 h)" in the Verdict, and add the Eval channel to Questions for the authors.

## L2. "Repeats the authors' cross-attention fusion block"

- Severity: Low
- Location: Verdict sentence 1; verdict.json position ("moves its single-layer cross-attention fusion").
- Evidence: Sec. 2.2 describes an "improved cross-attention module": self-attention plus modal attention per stream, with the two streams summed. SLCA instead uses two cross-attention layers whose outputs are concatenated (Sec. 2.1, Fig. 1).
- Fix: "places an improved version of the authors' cross-attention block [2] inside both encoders".

## L3. Absolute-as-relative wording occurs in more places than the review cites

- Severity: Low
- Location: M12 paragraph; Verdict, last sentence.
- Evidence: the arithmetic checks out: 2.4/26.5 = 9.1%, 3.81/29.73 = 12.8%, 3.17/33.74 = 9.4%. The same mislabel recurs in the Abstract ("3.17% relative"), Sec. 3.3.1 (0.8, 2.2, 1.3, 3.8 = absolute Eval CER differences in Table 1), Sec. 3.3.2 (2.4, 2.5) and Sec. 3.3.3 (0.6 = 25.5 − 24.9; 2.3 = 26.4 − 24.1), as well as Sec. 3.3.4.
- Fix: "every 'relative' gain in the paper (Abstract, Secs. 3.3.1-3.3.4) is an absolute difference" replaces the Verdict's last sentence at about the same length.

## L4. The Add/MLP comparison gives no relative change and no parameter difference

- Severity: Low
- Location: M06 ("Against Add and MLP the Evalsd gain is moderate (30.6% vs 32.5% and 32.8%, Table 2)").
- Evidence: the rule asks for absolute and relative change. These are 1.9/32.5 = 5.8% and 2.2/32.8 = 6.7% (inference), with MLCA 4.65M and 6.23M parameters smaller (Table 2). The output-only cross-attention row in Table 3 also uses 24/9 layers (99.09M), not 27/12. The Verdict's "matches Add" therefore holds at about 11M fewer parameters, which favours cross-attention.
- Fix: either add the relative values or cut the sentence; see the cuts at the end.

## L5. "Also with cross-attention inside the encoder" for Dai et al. is reached through a chain of sources

- Severity: Low
- Location: Verdict sentence 5; M06 State of the art.
- Evidence: Dai et al. state "We strictly adhere to the approaches outlined in [16]" and set "N = 3, M = 9 and K = 6" (Sec. 6). Their [16] is CMFE. Their own text names only a "modality fusion cross-attention module" (Sec. 5).
- Fix: mark it "(inference, via [7])" or cite "Sec. 6, N = 3 fusion layers".

## L6. Dating holds; state which first-public date governs

- Severity: Low
- Location: Appendix, Dating.
- Evidence: the target's first public date is 2024-01 (arXiv v1, before ICASSP in April 2024), and the review applies it correctly. CMFE's earliest date is 2023-07 (ICME proceedings, Crossref), before arXiv 2023-08. It sits at the edge of the window and is [concurrent] on either date. Hourglass-AVSR (2023-12) and Dai et al. (2024-03) are [concurrent]. AVEC (2023-01), VE-KWS (2023-02), Wu et al. (2021-08), XMU and NIO (ICASSP 2023) are prior. All labels are correct.
- Fix: write "month from the earlier of arXiv id and venue".

## L7. Priors from the target's reference list that are absent from the wiki are not named

- Severity: Low
- Location: Appendix M06 ("Named by citation: [10]").
- Evidence: the target's refs [9] (Wei et al., APSIPA 2020, attentive fusion), [12] (Li et al., ICASSP 2023, unified cross-modal attention over concatenated sequences in a shared encoder) and [13] (DKU, ICASSP 2022, multi-layer features for wake-word spotting) are fusion priors with no wiki page. Ref. [12] bears on fusion during representation learning (M4).
- Fix: add them to "Named by citation", described as the target describes them (Appendix only; outside the body budget).

## L8. notes.json entry t69 attributes the multi-layer-fusion sentence to VE-KWS

- Severity: Low
- Location: notes.json t69.
- Evidence: the quoted sentence follows "In [13, 14], hidden features from different layers ...". It refers to DKU [13] and XMU [14], not VE-KWS, which is the target's ref. [11]. The entry is not used in the body.
- Fix: correct the entry's text to refer to the target's refs [13, 14].

## L9. Wording hygiene in published JSON and Appendix text

- Severity: Low
- Location: the plan JSON M06 "pattern" field; the Appendix Population line and the appended per-review "cutoffs" strings in the M02/M06/M07/M12 audits ("removed by title or on reading"); refs note for [5] ("best ... cpCER found").
- Evidence: the plan's pattern field names a local script path instead of a pattern. "Removed by title" reads as a title-only filter of the kind the house style excludes. "Found" is wording about our own process.
- Fix: replace the pattern field with a plain description of the AVSR subset rule. Write "removed when the title or text shows ..." and "best reported MISP2022 session-level cpCER".

## L10. Verdict and short summary carry the High findings

- Severity: Low (follow-on)
- Location: verdict.json short and position; the row's expert_take fields.
- Evidence: "prior in-layer designs exist" and "appeared concurrently [7; 8]" are correct as written. "Now reaches 28.55%" (M2) and the implied symmetric novelty (H1) need the same corrections as the body.
- Fix: regenerate verdict.json and the row after H1, H2 and M2.

---

## Checks that hold

- Tables 1-4 values quoted in the review match the target text. 26.4 (Table 3, output-only cross-attention) against 26.5 (Table 2, Add) Eval CER, both at 32.5 Evalsd, is correct. Removing cross-attention 1 or 2 removes its Inter-CTC loss by construction (Sec. 2.3).
- 30.57 − 29.58 = 0.99; 29.58 − 29.13 = 0.45; 33.9 − 33.3 = 0.6; 33.3 − 32.5 = 0.8; 33.3 − 30.6 = 2.7. All correct.
- Dai et al.: 28.55% best single system and 28.06% after ROVER, 1,000 h, own diarization, intermediate CTC at layers 3, 6, 9, 12, and Table 4 listing XMU with InterCTC at 2,100 h. All verified.
- AVEC: the quote "the first work to apply intermediate CTC losses between blocks [27, 33] to improve visual speech recognition" is exact. WACV 2023 (2023-01) is prior.
- SLCA ROVER over M1, M3, M4 (audio-only), M5 and M6: verified.
- VE-KWS quote "Our Transformer layer consists of a self-attention module and a cross-attention module." is exact (Sec. 2.3).
- All 11 DOIs resolve to the correct titles and authors. The target's pages are 8150-8154. The 6th author of Dai et al. is Jiefeng Ma on the paper's first page, which Crossref omits; the review follows the paper.
- Reused M06, M02 and M12 topic tables are append-only against the published versions: no published key or value changed; read_fulltext, used_by and per-review keys were added.
- No Chinese, Japanese or Korean characters, no model or tool names, and none of the listed process phrases appear in the review, claim table, notes, slots, verdict, refs, extra or appended entries, apart from L9.

## Suggested cuts to keep the body under 7,000 characters

- M06: drop "Against Add and MLP the Evalsd gain is moderate (30.6% vs 32.5% and 32.8%, Table 2)." (about 85 characters); the point survives in the Verdict.
- M07 Usual approach: shorten "but on MISP2022 the rank-2 and rank-3 entries report it (Table 4)" to "but MISP2022 ranks 2-3 use it (Table 4)" (about 25 characters).
- Verdict sentence 1: "(M06), with Inter-CTC on the inner outputs (M02)" is restated in the M02 section; shorten it to "(M06) with Inter-CTC (M02)" (about 20 characters).
