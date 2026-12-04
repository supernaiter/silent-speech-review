# Evaluator: a language model separate from the writer

Review: mms-llama-efficient-llm-based-audio-visual-speech-recognition-with-minimal-multimodal-speech-tokens (MMS-LLaMA, Findings of ACL 2025, arXiv 2503.11315). Date: 2026-12-04.
Sources checked: target arXiv v2 text (wiki arxiv-2503.11315), Whisper-Flamingo v3 (arxiv-2406.10082), Llama-AVSR (arxiv-2409.12319), DoubleHelix (arxiv-2607.29112), MoME (arxiv-2510.04136), USR 2.0 (arxiv-2602.19316), SynesLM (arxiv-2408.00624), UADF (arxiv-2402.05457), SALMONN arXiv 2310.13289v2 (fetched from arXiv), Crossref for every DOI, the two topic audits, extra.json, slots.json, plan.json, verdict.json, row.json, refs.json, .bib. Gate check_review.py: 0 FAIL, 1 WARN (44 papers read, from reused published tables), body 6,993 characters.

Totals: 4 major, 6 medium, 6 minor.

## Major

### 1. M06 verdict rests on a paper not read, and the authors' credit is overstated
- Location: Verdict, sentence 2 ("duration-scaled Q-Former tokens come from SALMONN [2], which the authors credit (Sec. 3.2)"); M06 section, paragraph 3 ("Window-level Q-Formers already gave audio LLMs duration-proportional query counts [2] (prior, named by citation; Sec. 3.2)"); slots.json M06 note; verdict.json position.
- Evidence: The target's Sec. 3.2 credits SALMONN only for compression with a fixed-size window: "By employing a fixed-size window, Tang et al. (2023) demonstrates that the Q-Former effectively compresses audio-based speech tokens into text-level queries." It then calls the window a limitation and presents duration allocation as its own: "we employ the conventional Q-Former with a novel query allocation strategy" (Sec. 3.2), and "we propose a novel query allocation strategy that adjusts the number of multimodal speech tokens based on the duration" (Sec. 1). The authors do not credit duration scaling to SALMONN. SALMONN is not in read_fulltext, but the verdict rests on it (rule: do not rest a verdict on a paper you have not read). The claim itself is correct: SALMONN Sec. 3 says "H has ⌈T/L⌉ × N textual tokens. The window-level Q-Former uses a variable number of textual tokens", and Sec. 4 gives "N = 1 ... L = 17 which is approximately 0.33 seconds per window. This leads to 88 textual tokens output by Q-Former for a 30-second audio" (about 2.9 tokens per second, fewer than MMS-LLaMA's 3.5; inference).
- Fix: Read SALMONN (arXiv 2310.13289) and add a read_fulltext entry (role prior) and notes entries with the two quotes above. Rewrite: "SALMONN's window-level Q-Former [2] already gives a token count proportional to duration (⌈T/L⌉ × N tokens, 88 for 30 s, Sec. 3–4); the authors cite it only for fixed-window compression and call their duration allocation novel (Sec. 1, 3.2)." Remove "which the authors credit" from the Verdict and the M06 note.

### 2. "standard" for M06 does not state which clause of the rule applies; the usual-approach cell is not a usual approach
- Location: M06 "Usual approach" line; 13-components table M06 row ("LLM decoder with fixed-rate or deduplicated tokens; of 427 prior (pattern match 2)"); "Verdict: standard."
- Evidence: 2 of 427 prior studies is a minority design, not the field's default, so the target cannot "match the usual approach" on that count. The rate-conditioned count has no counterpart among 427 prior and 60 [concurrent] studies (pattern match), so "standard" can only come from the second clause ("the difference is not supported well enough to call"). The text implies the first clause ("standard against the field: ... come from SALMONN ... VSP-LLM"). Under the rules, `ahead` is blocked because the effect has no repetition: one benchmark (LRS3), no seeds, and no token-matched control (Table 2, Table 5). The review should say this.
- Fix: (a) Define the M06 population for the usual approach explicitly: either all VSR/AVSR (usual = encoder-decoder on full-rate features, LLM decoders 2 of 427) or LLM-decoded VSR/AVSR only (2 prior plus the [concurrent] LLM-decoder systems after reading), and write the table cell to match, with denominator. (b) End the M06 section with the reason: "Verdict: standard. The rate-conditioned count is new among 427 prior and 60 [concurrent] studies (pattern match, Appendix), but its gain is shown on one benchmark with one run and no token-matched control, so it does not meet the rule for ahead." Change verdict.json position to match.

### 3. DoubleHelix bibliography wrong, and an open item states a false fact
- Location: References [5] ("Cheng, Z."); .bib (`author = {Cheng, Ziwei}`); refs.json; extra.json verification_status open item "DoubleHelix is a single-author preprint (v1)."
- Evidence: The arXiv 2607.29112v1 first page (wiki arxiv-2607.29112 text.txt) lists three authors: Ziwei Cheng, Zhenhua Tan, Zhuomin Zhu (Software College of Northeastern University).
- Fix: Authors "Cheng, Z., Tan, Z., Zhu, Z." in refs.json and the .bib; delete the open item.

### 4. M06 state of the art is not a result on this slot's step, and its margin has the same weakness the review criticises
- Location: M06 "State of the art" line; slots.json M06 sota; extra.json state_of_the_art_this_review.
- Evidence: DoubleHelix changes fusion, not token compression ("We adopt the encoder-LLM paradigm from MMS-LLaMA [30] but introduce iterative fusion before the LLM", Sec. 2.3). It reports no token rate, as the review says, and no seeds (no "seed" or "run" in its text). Its margin, 0.68% against 0.72% (0.04 points, "a 5.6% relative improvement", Sec. 4.2), is the size the M12 section treats as within run noise for MMS-LLaMA's 0.72 against 0.76 or 0.77. The rules require the state-of-the-art line to cite a result on the slot's own step. MoME [later], which the review already read, reports WER against LLM token count under one set of weights (Fig. 6, Table 1, Table 5: 1,673 tokens to 184 tokens for a 23-second input, "by up to 8x" fewer TFLOPs, Sec. 4.5) with Llama 3.1-8B and Whisper-medium.
- Fix: Use a token-compression result for M06 state of the art (MoME [later], token count, LLM and WER conditions stated), or keep DoubleHelix and say in the same line that it changes fusion, reports no token rate, and its 0.04-point margin has no spread. Make the M06 and M12 text consistent about what size of margin counts as evidence.

## Medium

### 5. The novelty sentence on rate-conditioned tokens needs its boundary and two reference-list priors
- Location: M06 paragraph 3 ("The rate-conditioned allocation has no counterpart among 427 prior or 60 [concurrent] VSR/AVSR studies (pattern match, Appendix)"); Appendix M06.
- Evidence: Outside the VSR/AVSR population, speech LLMs already had content-dependent token counts. SALMONN Sec. 2 lists a "speech-recognition-based variable frame-rate reduction approach (Wu et al., 2023; Chen et al., 2023a)", in which the number of tokens follows the recognised content and therefore speaking rate (inference). The target also cites Yu et al. 2024, "Connecting speech encoder and large language model for ASR" (ICASSP 2024; reference list; Sec. 2.1 lists it among LLM-AVSR works). This is a prior Q-Former connector study for speech LLMs that the review does not name. The rule says reference-list priors missing from the ledger must be named and labelled.
- Fix: Keep the VSR/AVSR count. Add one sentence: "Among audio-only speech LLMs, speech-recognition-based variable frame-rate reduction already adapts the token count to content (named in [2], Sec. 2); Yu et al. [n] compared Q-Former connectors (prior, described through the target's citation)." Add both to refs.json with locators.

### 6. The key ablation comparison uses a Table 5 row that the paper's own text attributes to another frequency
- Location: M06 paragraph 3 ("frequency 4 without the predictor gives 0.91% clean (Table 5)"); "Where the claims outrun the evidence".
- Evidence: Table 5 lists frequency 3 with video at 0.95 (clean) and 7.44 (−5 dB), and frequency 4 at 0.91 and 7.42. Sec. 5.2.4 says "adding the visual modality with the same query frequency [3] reduces the WERs to 0.91% and 7.44%". The text therefore gives frequency 3 the clean value of the frequency-4 row. The review builds its "not separated from adding tokens" argument on the 0.91 value without noting the conflict.
- Fix: Add the conflict to the inconsistencies list. Qualify the comparison: "Table 5 gives 0.91% at frequency 4 without the predictor (Sec. 5.2.4 attributes 0.91% to frequency 3)." The argument still holds through the Table 2 numbers (0.95 to 0.90 for +0.7 tokens per second).

### 7. The "repeats" in M12 rest on unstated identities and an unstated SNR
- Location: M12 paragraph 2 ("Table 4 (frequency 5, no predictor, 433 hours; Sec. 5.2.3) gives 0.90% clean and 2.40% noisy, Table 5's frequency-5 row 0.92% clean and 2.91% at 0 dB"); inconsistencies bullet 4.
- Evidence: (a) Table 5 does not state the LLM, data or predictor. Its configuration is inferred because the frequency 1–3 rows (1.99, 1.10, 0.95) equal Table 2's Q-Former rows without the predictor. (b) The SNR of the "Noisy" column in Tables 3 and 4 is not stated; only the Table 1 caption says 0-SNR. The 2.40% against 2.91% comparison may therefore set different conditions side by side. (c) Tables 3 and 4 show the same run (1.50T FLOPs, 2.40, 0.90), not two repeats.
- Fix: Say that Table 5's configuration is inferred from rows 1–3 matching Table 2 (inference), that Tables 3–4 do not state the noisy SNR, and that the repeat is one pair (Table 4 against Table 5), not three tables. Add a question for the authors: "At which SNR is the Noisy column of Tables 3 and 4?"

### 8. The 1,759-hour comparison omits the conditions that differ
- Location: M12 paragraph 2 ("At 1,759 hours, 0.72% leads Whisper-Flamingo's 0.76% and Llama-AVSR's 0.77% (Table 1) by 5 to 7% relative"); Verdict sentence 4.
- Evidence: Llama-AVSR's own text reports "0.77% when using 433 and 1756 hours" with LLaMA 3.1-8B. Table 1 of the target lists it at 1759. Whisper-Flamingo's 0.76% is the Whisper-Large decoder, clean-trained, beam 1 (WF Table 3). MMS-LLaMA uses LLaMA 3.2-3B with beam 5 and temperature 0.3 (Sec. 4.2.3). The three numbers differ in decoder, decoder size and beam, as well as in run.
- Fix: Name these conditions in the sentence ("LLaMA 3.1-8B, 1,756 h by its own count; Whisper-Large, beam 1; LLaMA 3.2-3B, beam 5"), and say that the comparison is not like-for-like apart from the training-data hours.

### 9. Process notes and banned wording in publishable files
- Location and evidence:
  - Review heading `### M12 Evaluation: single-run SOTA claims and mismatched noisy rows` ("single-run" is banned wording); also in compact.md and draft files.
  - verdict.json and `<slug>.verdict.json` position, and row.json / `<slug>.json` expert_take_long: "M12 standard: single runs, ...".
  - extra.json verification_status.open_items: "its first-commit date could not be established" (process disclaimer); "hits were checked by snippet" (process note, a variant of "hits checked"); "SALMONN ... is outside the VSR/AVSR population and is described through the target citation" (process note; resolved once SALMONN is read, finding 1); "DoubleHelix is a single-author preprint (v1)" (false, finding 3).
  - plan.json inclusion_rule and the appended audit key `inclusion_rule_<slug>`: "(prior and [concurrent] hits read as snippets)".
  - Verified absent: "free model", "free-model", "GitHub API", "refus*", model names, and Japanese, Chinese or Korean characters in every work-folder file except notes.json.
- Fix: Heading "M12 Evaluation: no spread for SOTA claims and mismatched noisy rows". Position "M12 standard: no spread reported, mismatched noisy comparator rows." Remove or restate the four open items as facts about the paper (for example "Values from arXiv v2; the Findings text is wiki acl-2025-mms-llama"). Delete the parenthesis from the inclusion rule in plan.json and in this review's appended audit key only. Leave earlier reviews' entries unchanged.

### 10. M11 cell misstates the paper
- Location: 13-components table M11 ("LRS3 test; size not written"); Questions ("How many LRS3 test utterances are scored ...").
- Evidence: Sec. 4.1: LRS3 "includes 433 hours of audio-visual data for training and 1 hour for evaluation."
- Fix: "LRS3 test, 1 h (Sec. 4.1); utterance count not stated." Keep the question about utterance count and text normalisation.

## Minor

### 11. "mostly the fusion" is close to even; the authors' own credit for fusion and the padding evidence are missing
- Location: M06 paragraph 2; verdict.short ("mostly via fusion").
- Evidence: Of the 0.80T FLOPs saved (2.24T to 1.44T, Table 2), fusion gives 0.43T (54%) and the Q-Former with the predictor 0.37T (inference). The authors themselves say that the early fusion takes LLaVA-Mini's pre-fusion and existing audio-visual fusion strategies ("we incorporate their effective pre-fusion approach"; "we explore and integrate existing audio-visual speech fusion strategies", Sec. 1; Sec. 3.1). Sec. 4.2.1 states "the audio is padded to 30 seconds" before the Whisper encoder. This is direct evidence for the inference that most remaining compute lies outside the LLM's tokens.
- Fix: Write "slightly more than half (0.43 of 0.80T, inference)". Credit the authors' attribution of the fusion. Cite Sec. 4.2.1 padding next to the 1.35T observation.

### 12. 35.7% FLOPs claim compared against a re-implementation
- Location: M06 paragraph 2 (not raised).
- Evidence: The abstract and Sec. 6 compare the 35.7% FLOPs reduction with "the previous multimodal speech LLM framework" and "the previous LLM-based AVSR approach". The 2.24T baseline is the authors' 3B re-implementation ("we re-implemented baseline model* ... using Llama 3.2 3B instead of LLaMA 3.1 8B", Sec. 5.2.1), which they disclose.
- Fix: One clause: "the 35.7% is against the authors' 3B re-implementation (Sec. 5.2.1), which they disclose; the abstract wording is broader."

### 13. Missing DOIs (Crossref verified)
- Location: References [3], [9], [10].
- Evidence: VSP-LLM 10.18653/v1/2024.findings-emnlp.666; Whisper-Flamingo 10.21437/interspeech.2024-322; Auto-AVSR 10.1109/ICASSP49357.2023.10096889. Target DOI 10.18653/v1/2025.findings-acl.1065 and Llama-AVSR 10.1109/ICASSP49660.2025.10889251 resolve to the correct titles and authors. SALMONN was published at ICLR 2024; the reference gives it as an arXiv preprint.
- Fix: Add the three DOIs and the SALMONN venue in refs.json.

### 14. M13 state of the art left empty although a read paper supplies one
- Location: 13-components table M13 ("–").
- Evidence: MoME [later] reports inference time and tokens per second on an NVIDIA L40 for a 23-second input (Table 5: 12.75 s uncompressed, 6.74 s at (16,5)).
- Fix: Put MoME's latency report in the M13 sota cell, labelled [later], with its condition.

### 15. MoME paraphrase drops its condition
- Location: M06 paragraph 3 ("MoME [7] [later] adds that the model must be retrained for each token rate (Sec. 2)").
- Evidence: MoME Sec. 2: "both Llama-AVSR and MMS-Llama require retraining for each specific token rate to match the desired GPU memory usages". MoME also calls MMS-LLaMA concurrent work ("Concurrently, MMS-Llama [29] proposed ...").
- Fix: Add "to match a target GPU memory".

### 16. Unclear table wording
- Location: 13-components table M12 choice "No spread reported; copied rows".
- Evidence: "copied rows" does not say which rows. The issue the review shows is the Whisper-Flamingo noisy and clean cells taken from two different models (WF Table 3).
- Fix: "No spread reported; comparator rows mixed across models".

## Checked and correct
- Dating: VSP-LLM 2402 (prior), SynesLM 2408 (prior; OPT decoder, Sec. 3.2), Whisper-Flamingo 2406 (prior), SALMONN 2310 (prior), Auto-AVSR 2303 (prior), Llama-AVSR 2409 [concurrent], MoME 2510, USR 2.0 2602 and DoubleHelix 2607 [later].
- M06 counts: 427 / 60 / 105 / 147 bins; LLM decoder 8 hits reduced to 2 systems after reading. Of the 8 hits, UADF (2402.05457) is LLM late fusion of two AVSR models and 2312.06613 is a TTS paper, so both exclusions are right. Q-Former 0, rate-conditioned 0, FLOPs 14 (labelled as named / pattern match). These match the audit.
- M12 counts: 195 − 42 = 153; LRS3 61 − 12 = 49; labelled as pattern match lower bounds. USR 2.0 "2.9±0.1", "Mean and standard deviation over three random seeds" (App. Table 13, Base, low-resource, 50 epochs) is correct.
- DoubleHelix 0.68 against 0.72 at 1,759 h, 0.83 against 0.9 at 433 h, "identical encoders (Whisper-medium + AV-HuBERT large) and decoder (LLaMA-3.2-3B)", "a 5.6% relative improvement", no token rate: all correct (the encoder sizes are DoubleHelix's statement).
- Arithmetic: 25 to 12.5 tokens/s; 2.24T, 1.81T, 1.44T; 12.5 to 3.538 is −72%; 1.81T to 1.44T is −20%; 1 − 3.5/25 = 86%; 2.24T to 1.44T = 35.7%. All correct. Llama-AVSR stacking with K = 4 audio and K = 2 video, and NOISEX babble (Sec. III-C), are confirmed.
- Whisper-Flamingo: 5.6% is the noise-trained beam-15 model (clean 2.0), 0.76% the clean-trained beam-1 model (noisy 14.9). Babble from 30 LRS3 speakers (Sec. 3.3). The caption quote is exact.
- The 1.9% noisy result ties LP Conformer's 100K-hour row in Table 1. The Sec. 5.1 swap (0.77/0.76) is confirmed. The 433-hour Table 1 row (2.4/0.9) equals Tables 3–4 and the clean value of Table 2's 3.538-token row. The Table 2 WER column has no clean/noisy label. VSR 28.7% against VSP-LLM 26.7% (Table 7, Sec. 5.3.2) and the Sec. 7 limitation are credited to the authors.
