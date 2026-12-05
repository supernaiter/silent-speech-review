# Evaluator: a language model separate from the writer

Review: "Modality Attention for End-to-End Audio-visual Speech Recognition" (Zhou et al., ICASSP 2019, arXiv:1811.05250, first public 2018-11). Date of evaluation: 2026-12-05.

Findings: 17 (1 major, 7 medium, 9 minor). Body length 6,996 characters against a 7,000 limit: every fix below is paired with a cut of similar size.

## Findings

### 1. Major: "none of the 76 ... names learned weights over the modalities" is contradicted by the review's own prior [4] and by other stream-weight papers in the same 76
- Location: Verdict, sentence 2; M06 Usual approach; Appendix M06 "Prior (76)"; verdict JSON (short and position); M06 audit usual-approach note ("mostly fixed or per-condition HMM weights").
- Evidence: Abdelaziz and Kolossa 2014 [4] is one of the 76 prior AVSR decoders (it is in the stream-weight list of the dated counts). It learns frame-dependent stream weights with an MLP. That is a learned weight over the modalities, yet the Verdict sets it against the "0". The 0 comes from a lexical pattern ("modality attention", "multimodal attention", "attention over the streams"). It is not a design category. Other papers in the same 41 stream-weight hits also learn or adapt weights: Lee and Park, "Adaptive Decision Fusion for Audio-Visual Speech Recognition" (a neural network maps reliabilities to weights; the M06 audit's own reading note names it), Miyajima et al. 2000 (MCE-estimated model-dependent stream weights) and Potamianos and Neti 2000 (adaptive local weights from stream confidence). The audit note "mostly fixed or per-condition HMM weights" has no reading count behind it. As written, "0 of 76" will be read as "no learned modality weighting in AVSR before 2018". The review's own evidence says otherwise. The verdict (standard) still holds, and gets stronger.
- Fix: say what the 0 counts: "None of the 76 prior AVSR decoders names attention over the modalities (pattern match 0, Appendix); 41 name stream weights, and on reading two learn frame-dependent weights with a trained network [4]". Add Lee and Park in the Appendix with the read classification. Drop "mostly fixed or per-condition" from the audit note, or support it with a read count. Length: the Verdict clause is about the same length; cut "(Appendix)" duplicates elsewhere.

### 2. Medium: "0 unclassified" does not match the classification counts
- Location: Appendix, population line ("0 unclassified"); M06 and M12 Prior lines.
- Evidence: The inclusion rule says stream-weight hits are "classified on reading as fixed or dynamic". The Appendix assigns only [4] (the audit adds Lee and Park), which leaves 39 to 40 of the 41 hits with no fixed or dynamic class. For degraded video, 4 hits are given and only [10] is read as a design, which leaves 3 unassigned. The published MLCA-AVSR review uses the same population and the same M06 table, and it states this openly ("the rest not assigned a design").
- Fix: "stream weights 41 hits: 2 learned frame-dependent on reading ([4], Lee and Park), 39 not assigned fixed or dynamic"; "degraded video 4 hits, 1 design on reading [10], 3 not assigned". Then remove "0 unclassified" or limit it to the date bins ("0 date unresolved" is already there).

### 3. Medium: the target's own "most similar" priors are paraphrased but not named
- Location: M06 evidence paragraph ("the authors name multi-microphone attention as the closest design (Sec. 2.4)"); Appendix M06.
- Evidence: Sec. 2.4 of the target says its mechanism "is most similar to the works in [27, 28]". These are Kim and Lane, Interspeech 2017 (end-to-end ASR with attention over microphone channels; prior) and Braun et al., Interspeech 2018 (multi-channel attention; 2018-09, [concurrent]). Kim and Lane 2017 is a prior that weights input streams by learned attention in end-to-end speech recognition. It is closer in task than the video-description prior [3]. The rules require target-cited priors that are missing from the ledger to be named, described through the target's citation and labelled. The target itself notes the difference: the channels have equal length and are fused per frame (Sec. 2.4).
- Fix: add one Appendix clause, for example "Described through the target's citation (Sec. 2.4): Kim and Lane 2017 (attention over microphone channels, frame level, prior); Braun et al. 2018 [concurrent]". Optionally add five words in the M06 paragraph, for example "...the closest design (Sec. 2.4), a prior from 2017". Each needs a locator (DOI) in the references.

### 4. Medium: the M06 state of the art keeps 2.9% although the same table gives 1.9% under the same noise condition; conditions are missing on both sides
- Location: M06 State of the art; 13-components table, M06 SOTA cell; reference notes [5], [6].
- Evidence: Whisper-Flamingo Table 3 [6] lists Serdyuk et al.'s ViT system [5] at 2.9% and LP Conformer at 1.9% AVSR WER. Both are on LRS3 with NoiseX babble at 0 dB SNR (the starred rows are the ones not at 0 dB). The labelled training data are 90k h and 100k h of transcribed video. The caption warns only against comparing rows that use different noise datasets, and these two rows use the same one. The review gives no condition for the 1.9% ("for another system"). It does not give the 90k h YouTube training of [5] against the target's 150 h. It then asserts "the best noisy results use no learned modality weights". No read paper supports that for LP Conformer, whose fusion design no cited source gives. There is a legitimate reason to keep [5]: it is the only one with a same-recipe audio-only value (6.1%). The review does not state that reason.
- Fix: either make 1.9% the state of the art (LRS3, NoiseX babble 0 dB, 100k h, no audio-only value) and drop the "no learned modality weights" clause, or keep 2.9% and say why in a few words ("the best with a same-recipe audio-only value, 6.1%; 90k h"). In both cases delete "the best noisy results use no learned modality weights". Length: the deleted clause (about 55 characters) pays for the added conditions.

### 5. Medium: the M12 state of the art (USR 2.0, three seeds) is on clean data; its noise test has no spread and is more relevant to the matched-SNR point
- Location: M12 State of the art; 13-components table, M12 SOTA cell.
- Evidence: In [11], "Mean and standard deviation over three random seeds" appear only in App. Table 13, for clean LRS3 low-resource runs. The noise evaluation (Table 1: LRS3 with NOISEX babble from 10 to -5 dB) reports single values, and its caption says "None of the methods saw noise-augmented samples during training." The state-of-the-art line omits the condition the rules require (clean, low-resource, Base). It also misses the point that bears on this paper: [11] tests at SNRs never seen in training, the reverse of the target's matched-SNR models.
- Fix: "In 2026 USR 2.0 reports mean and SD over three seeds on clean low-resource LRS3 and tests babble from 10 to -5 dB with no noise in training [11] [later]". To make room, cut "(Sec. 3.2-3.3)" from "Each system is trained at its test SNR" and merge that sentence into the next.

### 6. Medium: the authors state the 36% baseline and report the 33.8% themselves, but the review lists this as an overreach
- Location: Verdict, sentence 3; "Where the claims outrun the evidence", bullet 2.
- Evidence: The Abstract says "relative improvements from 2% up to 36% over the auditory modality alone". Sec. 4 says "comparing to LAS in 0dB SNR". Sec. 3.3 gives "a relative 33.8% performance gain" for WLAS. The baseline is disclosed, so the text reports it honestly. What the review adds is the share of the gain: of the 36.0% relative gain over LAS at 0 dB, 33.8 points come with plain concatenation (WLAS), and modality attention adds 2.2 points (inference: 36.0 - 33.8). The arithmetic checks out: (18.65-11.93)/18.65 = 36.0% and (18.65-12.34)/18.65 = 33.8%.
- Fix: rewrite bullet 2 as, for example, "Of the 36% relative gain over LAS at 0 dB (Sec. 4), 33.8 points come with WLAS concatenation, as Sec. 3.3 reports; modality attention adds 2.2 points (inference)." In the Verdict, drop "the headline '36%' is measured against audio-only LAS" and keep the share. That is about the same length.

### 7. Medium: the multi-condition result is reported selectively, and the authors' own statement is not credited
- Location: Verdict, last sentence; M12 evidence paragraph; verdict JSON position.
- Evidence: Sec. 3.3 says "MDATTMC models continue to reduce CER in all SNR except 0dB". The authors therefore state the 0 dB regression themselves, and the review does not credit it. Table 2 also shows MDATT-MC beating both matched MDATT and matched WLAS at clean, 10 and 5 dB (6.85, 8.12, 9.74 against WLAS 7.00, 9.07, 10.23). The review cites only the 0 dB loss (13.65 against 12.34, which is correct). Matched-SNR training also applies to WLAS (Sec. 3.2), so it does not bias the MDATT-WLAS comparison. It limits external validity, because the test SNR must be known. Calling it "the strongest confound" overstates its effect on the fusion comparison.
- Fix: "Each system is trained at its test SNR (Sec. 3.2-3.3), which assumes a known SNR; the one multi-condition MDATT beats matched WLAS at clean, 10 and 5 dB but not at 0 dB (13.65% against 12.34%), as the authors note (Sec. 3.3)." Shorten the Verdict clause to match. The numbers are already in the text, so the net change is about +40 characters, covered by the cuts in findings 4 and 5.

### 8. Medium: process notes in verification_status (extra JSON, review JSON)
- Location: verification_status.quotes_checked ("... except the video-description prior, checked against its arXiv text"); open_items ("Hori et al. 2017 text from arXiv:1701.03126v2; ICCV author list from Crossref").
- Evidence: These are process narrative of the same kind as narration of where a text came from. The brief forbids such notes in all JSON fields, including verification_status. There is also no source URL, retrieval time or SHA-256 for the Hori text, so the provenance is recorded as narrative and not as metadata.
- Fix: record the Hori source as metadata in component_review (URL of arXiv:1701.03126v2, retrieval time, SHA-256), and reduce quotes_checked to a factual line such as "all notes quotes match their source text, including Hori et al. 2017 (arXiv:1701.03126v2, Sec. 4, Eqs. 25-28)". Drop the open item, or state it as an open bibliographic item without saying how it was obtained.

### 9. Minor: Hori et al. 2017 [3] is "the same" mechanism only up to the scorer, and its location is wrong
- Location: Verdict, sentence 2 ("the same decoder-step mechanism"); M06 evidence paragraph; notes entry c1 and claim-table rows 2 and 11 ("Sec. 3.3, Eq. 25").
- Evidence: In arXiv:1701.03126v2 the multimodal attention is in Sec. 4, Eqs. 25-28: beta_{k,i} = softmax_k(w_B^T tanh(W_B s_{i-1} + V_Bk c_{k,i} + b_Bk)), applied to per-modality context vectors at each decoder step. The mechanism and date are confirmed (arXiv 2017-01, ICCV 2017-10, DOI 10.1109/ICCV.2017.450, pp. 4203-4212, eight authors as in the bib). Its weights depend on the decoder state. The target's scorer is a per-modality LSTM over that modality's own history with a sigmoid output (Eq. 10) and uses no decoder state. On how [3] is cited: it has DOI and arXiv locators and no wiki link. That is acceptable for a deciding prior outside the subset, because the mechanism was verified against the arXiv text. But the gate cannot check its quote, and the quote in c1 (an Abstract sentence) does not contain the mechanism.
- Fix: "the same softmax weighting of per-modality context vectors at each decoder step exists in video description [3]" (about the same length). Set c1's location to "Sec. 4, Eqs. 25-28". Use a mechanism sentence as its quote, for example "based on the current decoder state, the decoder network can selectively attend to specific modalities of input".

### 10. Minor: process wording in the Appendix and appended audit notes
- Location: Appendix M06 ("over all scanned studies: 58 folders"; "[Concurrent] (7): learned modality weighting 1 hit, 0 designs (reference list)"); M06 audit read_outcome, appended entries ("reference list only", "not among the scanned studies", "later decoders by content"), which go into the published table.
- Evidence: "folders" and "scanned" describe storage and process, not the population. "(reference list)" contradicts the Appendix's own statement that counts are made "with reference lists removed",.
- Fix: "Full-text pattern for modality or multimodal attention across the wiki: 58 studies, 0 prior designs"; "[Concurrent] (7): learned modality weighting 1 hit, a citation, 0 designs". In the appended audit notes, use "a citation only", "not among the ledger studies" and "dated later from the text".

### 11. Minor: location of "video unchanged", and the verdict JSON does not match the Verdict text
- Location: Verdict, sentence 4 ("Sec. 3.1 adds ... and keeps the video unchanged"); verdict JSON position.
- Evidence: Sec. 3.1 adds the white Gaussian noise. "For all our AVSR systems, we keep video signal unchanged" is in Sec. 3.2 (Baselines). The verdict JSON position differs from the published Verdict in several clauses ("Within AVSR", "small and unrepeated", "never tested ... (Sec. 3.1-3.2)", "the single multi-condition MDATT"). The position field is meant to hold the Verdict text.
- Fix: "Sec. 3.1-3.2"; then copy the final Verdict into the position field.

### 12. Minor: M12 usual approach says "test" for a mention count
- Location: M12 Usual approach ("43 of 76 prior AVSR decoders test additive noise at stated SNRs").
- Evidence: The counts include related-work mentions (upper bounds) until read. M06 correctly uses "name". The table tier labels are also inconsistent: M06 has "pattern match (mention count, unique studies)" and M12 has "pattern match (unique studies)", although both are mention counts.
- Fix: "test" becomes "name"; give M12 the same tier label as M06.

### 13. Minor: "the MDATT schedule is not stated" overstates
- Location: "Where the claims outrun the evidence", bullet 4.
- Evidence: Sec. 3.2 gives one schedule for "All models": 15 epochs, curriculum learning, scheduled sampling and label smoothing, Adam, learning rate 0.0002 halved from epoch 11. What is not stated is whether MDATT got the three-stage WLAS training (Sec. 3.3 says only that encoders, decoder and attenders are the same). The Questions section already asks the right question.
- Fix: "WLAS is trained in three stages (Sec. 3.2); whether MDATT is (Sec. 3.3) is not stated, so optimisation is not separated from fusion." That is about the same length.

### 14. Minor: Table 3 weights are set against another model's CER
- Location: "Where the claims outrun the evidence", bullet 3.
- Evidence: Table 3 gives MDATT-MC weights (0.641 to 0.607; confirmed). The review pairs them with LAS CER (7.08% to 18.65%, 2.6 times; arithmetic correct). MDATT-MC's own CER goes from 6.85% to 13.65%, about 2.0 times (inference). The authors themselves state that the weights are averaged over all decoding steps (Sec. 3.3), so that part is their disclosure, not a finding.
- Fix: use MDATT-MC's CER, "while its CER doubles, 6.85% to 13.65% (inference)", which is shorter. Credit the averaging as stated in Sec. 3.3.

### 15. Minor: "private Mandarin corpus" is not stated in the paper
- Location: Verdict ("one private corpus"); M06 State of the art ("private Mandarin corpus").
- Evidence: Sec. 3.1 describes broadcast television news, about 100 speakers, about 150 h. The modelling units are Chinese characters plus 26 English letters (Sec. 3.2). No release is mentioned, and neither "private" nor "Mandarin" appears.
- Fix: "an unreleased Chinese broadcast-news corpus" (or mark it as inference).

### 16. Minor: a claim-table row maps the complexity numbers to the wrong notes entry
- Location: claim table row 25 (O(2Td) against O(TaTv)); notes entries t5 and t6.
- Evidence: The quote containing "O(2Td)" is in t5. Row 25 cites t6, whose quote is the AV Align sentence without the numbers. The text fields of t5 and t6 are swapped against their quotes.
- Fix: map row 25 to t5, and swap the text and quote between t5 and t6 so that each matches.

### 17. Minor: the Appendix read lists do not match the papers read
- Location: Appendix "Read in full" (M06) and "Read" (M12); component_review.papers_read_in_full.
- Evidence: The JSON lists 10 papers besides the target ([2], [3], [4], [5], [6], [8], [9], [10], [11], [12]). The Appendix names 8 of them; [2], [9] and [12] are cited with quoted locations but are missing from the lists. This exceeds the reading guide of about 8 papers, and no reason is given.
- Fix: add [2] under M06 (prior), [9] under M06 (later) and [12] under M12 ([concurrent]), or remove them from papers_read_in_full if only a passage was read. About 15 characters, in the Appendix, so the body limit is unaffected.

## Checked and confirmed (no finding)
- Window: target arXiv v1 2018-11, so prior is before 2018-05 and [concurrent] is 2018-05 to 2019-05. Wand 2018 (arXiv 2018-04) is correctly prior. AV Align (2018-09 to 10) and Petridis et al. SLT 2018 (2018-10) are correctly [concurrent]. Hori 2017 (2017-01) is prior. The wiki source is arXiv:1811.05250v2, the same paper as the ICASSP version.
- Arithmetic: MDATT against WLAS gives 0.05/0.53/0.36/0.41 CER points, so 0.05 to 0.53, and 0.7%/5.8%/3.5%/3.3% relative, so 0.7% to 5.8%. LAS against MDATT at 0 dB is 36.0%; LAS against WLAS is 33.8%. MDATT-MC at 0 dB is 14.4% above matched MDATT. AV Align is worse than LAS at all four SNRs. Unit count: 26 + 6,784 + 3 = 6,813 against the stated 6,812, so the question is warranted.
- Quotes in the review text ("sudden or unstable noise", "better recognition performance under both clean and noisy conditions", "36% relative improvement", "tends to automatically adjust to the level of input noise") are exact. Serdyuk 6.1/2.9 (Sec. 4.2) and Whisper-Flamingo Table 3 values are confirmed.
- DOIs and pages of all eleven references with DOIs resolve to the stated titles and pages.
- Published tables: the M06 and M12 tables are append-only on top of the current main. The 499 candidates and earlier read_fulltext entries are unchanged, the tally and ledger_tally keys are unchanged, new keys are slug-suffixed, and used_by is extended. The setting (one shared population, 257 AVSR studies, "concatenation named" usual approach, pattern-match tiers) is consistent with the published MLCA-AVSR review. The different prior counts (76 against 135) follow from the different cutoffs.
- No Japanese, Chinese or Korean text, no tooling model names, and none of the listed banned phrases appear in the review, slots, plan, verdict or reference notes, apart from the items in findings 8 and 10.
