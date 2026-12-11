Evaluator: a language model separate from the writer

# Evaluation: nam-to-speech-conversion-with-multitask-enhanced-autoregressive-models

Target: wiki pid isca-shah25-nammultitask (its source text is the Interspeech 2025 paper itself, pp. 5608-5612). Comparators checked: arXiv 2412.18839 v1 and v2 (Table II), arXiv 2407.18541 (Sec. 3.5), Toda 2005 (Sec. 4.3.1), the Lian 2019 abstract (Semantic Scholar), the Parrotron abstract (arXiv 1904.04169), and the concurrent and later whisper converters in the wiki (2511.01056, 2603.04296, 2603.08046). All DOIs and arXiv ids were checked against Crossref and arXiv.

Checked and correct: every target number quoted (Tables 1-4, 83.52 h, about 60 h, weight 8.0, layers 8/10/3, 100 units, 59.19%, 234.21% unused). The [3] comparators: 26.38/32.61 pooled and 56.65/69.45 per speaker are in Table II of both v1 (25 Dec 2024) and v2, and [3] ref. [14] is StethoSpeech, so "whose per-speaker rows equal Table 1" holds. The calc items: 75.89/26.38 = 2.88 and 135.30/32.61 = 4.15; reductions 18.3%, 31.6%, 32.3% and -23.0%. The 0.001/1 CTC weights in [8]. Ten listeners and dictation in [7]. The §4.4 range of 27.72-33.70 against the 34.81 "all male" row, and the cross-gender test. The prior/concurrent/later labels: the target has no arXiv version, so it is first public 2025-08, and [3] v1 from 2024-12 is prior. The population sums (18+7+3+1+1 = 30; 18+1+4+3+1+3+0 = 30). No later study on StethoText or MultiNAM was found; the only other wiki hit is a 2026 survey.

DOI: 10.21437/Interspeech.2025-1537 is correct. It is printed on the paper's first page, and Crossref returns this exact title, Interspeech 2025, pp. 5608-5612. 10.21437/Interspeech.2025-2610 has no Crossref record and doi.org returns 404. It appears only in the manifest of the duplicate wiki folder isca-shah25_interspeech, which reference [1] also links. The review and bib use 1537 throughout. The 2610 value appears only in the JSON bibliographic correction note, where that is appropriate. The other DOIs and arXiv ids (10.1145/3678515, 10.1109/ICASSP49660.2025.10890101, 10.18653/v1/2022.naacl-main.63, 10.1109/ACCESS.2019.2940700, 10.21437/Interspeech.2005-611, 10.21437/Interspeech.2024-672, 2004.09347, 2111.01342, 2407.18541, 2412.18839) all match their titles, venues and years.

Format: the body is English only and runs 6,959 characters from the Verdict to the Appendix (7,187 counting from the title). The Verdict has 5 sentences. No banned wording was found apart from items 9 and 10.

## Findings

1. **Major. M06 "ahead" and the decoder attribution are not supported by a matched result.**
   - Text at fault: "The gain comes from the decoder (M06), autoregressive translation of murmur into speech units with no time alignment" (Verdict). Also "Verdict: ahead on result (rule b), on three of four speakers against the best earlier numbers." (M06).
   - Evidence: No run isolates the decoder.
     - The comparison with the best earlier numbers is not matched on training data. The target trains on 83.52 h pooled across both corpora, including about 60 h of synthetic pairs (§4.2). The MultiNAM comparator in [3] Table II (MFA-TTS all speaker) is trained "on NAM vibrations and text from both speakers" of MultiNAM only, 7.96 h. The StethoText comparator (Table 1) is per-speaker training on 4.38/4.18 h.
     - The only matched comparison is Table 2. It uses the StethoSpeech configuration that the review itself says is weakened (M12 section).
     - The review's own M02 paragraph says the auxiliary heads carry "the largest single effect". Table 3 puts the decoder without heads at 39.48% WER on all speakers, worse than the pooled aligned baseline of [3] on MultiNAM (26.38/32.61). The test sets differ, but this is the only decoder-alone number.
     - With no repeated runs, "beyond run spread" cannot be shown, although the 3.8-8.5 point margins are large.
   - Fix: Change the Verdict clause to say the gain comes from the combination of the alignment-free decoder, the character heads and about 60 h of synthetic pairs, and that no run isolates the decoder. In M06, keep `ahead` on the stated basis that the system was the best of its time, and name the conditions: more training data, no repeated runs. Add one sentence saying that the decoder alone (39.48%, Table 3) does not beat the pooled aligned decoder of [3].

2. **Minor. The standing ("new best") and `short` overstate the result.**
   - Text at fault: `short` "Lowest murmur-to-speech error on two public corpora when published (16.97% vs 20.78% WER)". Also standing.at_publication "new best".
   - Evidence: The target is worse on MultiNAM S2 (40.10% against 32.61% [3]). The conditions also differ:
     - Training data is unmatched (see item 1).
     - The StethoText comparators (20.78/26.85) are the target's own reruns in Table 1. They are not a pooled StethoText number, and they are not numbers from the StethoSpeech paper itself, which has no source text.
     - [3] names only "OpenAI's Whisper speech recognizer [16]" with no size, so the matched scorer and the split identity are not established. The review asks about the splits in its Questions but treats them as matched in the standing.
   - Fix: Change `short` to "Lowest murmur-to-speech error on three of four speakers of two public corpora when published (16.97% vs 20.78% WER on StethoText S01), with more training data than the comparators…". In `standing.basis`, add that training data differ, that the StethoText comparator is the Table 1 rerun, and that the [3] recognizer size is unstated. "New best" can stay, qualified as "on three of four speakers".

3. **Minor. Lian 2019 is credited with autoregressive decoding on the basis of its abstract only.**
   - Text at fault: "autoregressive translation of murmur into speech units with no time alignment, … and shown for whisper in 2019 [[5]]" (Verdict). Also the audit label "autoregressive decoding without input-output time correspondence" for Lian.
   - Evidence: The abstract supports "sequence-to-sequence framework combined with an auditory attention mechanism", "does not require time aligning before conversion training" and an output length "determined adaptively". It does not say autoregressive. The M06 body ("decodes whisper with attention and no time alignment") is worded correctly; the Verdict is not. The paper is gold open access (CC BY).
   - Fix: Read the paper. Otherwise, reword the Verdict to "an attention sequence-to-sequence whisper converter without time alignment appeared in 2019 [[5]]". The `ahead` verdict does not rest on [5], so it is unaffected.

4. **Minor. A close prior design is missing.**
   - Text at fault: "taken from speech-to-speech translation [[4]]" (Verdict). Also "none on a synthesized target without alignment" (M02 usual approach).
   - Evidence: Parrotron (Biadsy et al., Interspeech 2019, arXiv:1904.04169; first public 2019-04) is an end-to-end attention encoder-decoder with spectrogram and phoneme decoders. It converts atypical (deaf) speech into a single canonical TTS voice without time-aligned pairs and is evaluated by ASR and listeners. This is the target's recipe (unaligned single-voice target plus an auxiliary text/phone decoder) on non-standard speech input. WESPER (target ref. [24]) cites it. It falls outside the murmur/whisper population, so the counts stand, but it undercuts the novelty framing that the transfer comes from speech translation, and it supports M02 `standard`.
   - Fix: Name it once in M06 or M02 as a precedent outside the population. Use the M02 count as is, bounded to murmur/whisper.

5. **Minor. The M06 state-of-the-art line omits a case where the earlier result is still best.**
   - Text at fault: "The paper (2025) is the latest result on StethoText and MultiNAM".
   - Evidence: On MultiNAM S2 the best result is still 32.61% for pooled StethoSpeech [3] (Table II). The target scores 40.10%.
   - Fix: Add "except MultiNAM S2, where the pooled aligned decoder of [[3]] (32.61%) remains best".

6. **Minor. The low-data inference uses the wrong comparison.**
   - Text at fault: "For a patient with little data, the paper's own motivation (§4.2), the aligned baseline is the better choice."
   - Evidence: The paper's scenario (§4.2) pools other speakers' data. The sentence before it in the review cites a per-speaker comparison (105.84 vs 69.45, Table 1), which is not that scenario. The point is supported for the pooled case: the smallest speaker (MultiNAM S2, 2.30 h) scores 40.10% against 32.61% for the pooled aligned decoder [3].
   - Fix: Base the sentence on the S2 pooled comparison and word it as an inference.

7. **Minor. Held-out speakers are credited to the wrong paper.**
   - Text at fault: "this paper adds held-out speakers (Table 4)" (M12 state of the art).
   - Evidence: §4 says StethoText already "provides 7 hours of data from ten other speakers (S03 to S12), primarily intended for evaluating method performance in a zero-shot setting". The corpus and that intent come from StethoSpeech [2].
   - Fix: Drop the clause, or write "as the StethoText design intends [[2]]".

8. **Minor. Two state-of-the-art entries do not state a result on the same task and condition.**
   - Text at fault: The M12 table cell "Listener dictation [[7]]". Also the M02 line "The group's CTC head (2024) was weighted 0.001 against 1 [[8]]; here three heads of weight 8.0 each".
   - Evidence: [7] is a 2005 protocol on Japanese GMM conversion, not a result on this task. The M02 line compares loss weights across different main losses (MSE in [8], cross-entropy here), which are not on a common scale, and it names no best work.
   - Fix: Set the M12 cell to "–" and keep the listener point in the prose. For M02, state the best text-supervised converter as its state of the art, or write that no stronger matched result exists. Drop the weight comparison or mark it as not like-for-like.

9. **Minor. An internal rule tag appears before the Appendix.**
   - Text at fault: "Verdict: ahead on result (rule b)".
   - Evidence: Rule letters are internal procedure labels.
   - Fix: Delete "(rule b)".

10. **Minor. The Appendix wording is contradictory and uses a restricted phrase.**
    - Text at fault: "(pattern match, labelled per study)" and "matching the whisper-conversion keyword pattern" (Appendix, M06).
    - Evidence: The writer rules allow "pattern match" only as the rendered tier label. "Labelled per study" contradicts it.
    - Fix: Write "(keyword matches, each study labelled at its passage)".

Count: 10 findings (1 major, 9 minor).
