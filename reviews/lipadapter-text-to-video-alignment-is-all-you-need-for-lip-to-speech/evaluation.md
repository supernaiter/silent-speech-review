Evaluator: a language model separate from the writer

Target: isca-ghosh26b-lipadapt (version isca-ghosh26b_interspeech), Interspeech 2026, doi 10.21437/Interspeech.2026-518 (Crossref: Interspeech 2026, issued 2026-09-27). The wiki source text is the target article (pp. 3548-3552). No arXiv preprint of LipAdapter was found, so 27 Sep 2026 is the first-public date used below.

## Findings

### 1. (major) Standing: a lower prior LRS3 number under the nearest scorer is dismissed without a matched reason
Text at fault: Verdict, "was level with the best lip-to-speech system on LRS3, not ahead … no later study reports a lower matched number"; M06, "LipVoicer (2024) remains the LRS3 reference … no matched gap exists"; M06 table SOTA cell "[[3]]: LipVoicer, LRS3 WER 20.62% (AUTO-AVSR)"; verdict.json `standing.prior_best`.
Evidence: AlignDiT (arXiv 2504.20629, Apr 2025, prior; MM '25) Table 6 reports lip-to-speech LRS3 WER 19.513% against LipVoicer 21.164%, both scored with Whisper-large-v3 (Sec. 4.2), with Auto-AVSR lip-reader text (Sec. 5.4). LipAdapter scores with "Whisper-Large" (Sec. 4.5). That is the closest scorer to LipAdapter's of any published result, and AlignDiT is 1.7 points below LipAdapter's 21.2%<!--calc-->. The review sets AlignDiT aside because it uses "same-speaker reference speech". But LipAdapter also feeds a "Speaker Embedding" into ZMM-TTS (Fig. 2) and never says where it comes from. ZMM-TTS conditions on speaker embeddings taken from reference speech, so the two systems may share this advantage (an inference; the paper is silent). The review does not test the distinction it relies on. Watch also for the test split: AlignDiT's main experiments use its LRS3 cross-speaker test set.
Fix: Say that LipAdapter is level with LipVoicer and 1.7 points behind AlignDiT (2025) under the nearest scorer (Whisper-large-v3 against the unversioned Whisper-Large), and give the conditions that differ (speaker reference, split, Whisper version). Do not write "no matched gap exists". Move the standing to "behind the best prior, level with LipVoicer", or state the speaker-embedding question as the open condition. Add a question for the authors about where the speaker embedding comes from, and update `standing`, `short` and the M06 SOTA cell to match.

### 2. (major) DiFlowDubber is prior, not concurrent
Text at fault: M06, "The [concurrent] DiFlowDubber [[10]]"; Appendix, "Dated against 27 Sep 2026 (month window) … 2 [concurrent] (DiFlowDubber, arXiv v1 15 Mar 2026 …)"; ref 10, "Concurrent (arXiv v1, 15 Mar 2026) … [concurrent]"; slots M06 note, "the concurrent DiFlowDubber"; the audit gives "month difference 6".
Evidence: The gap from 15 Mar 2026 to 27 Sep 2026 is 6 months and 12 days<!--calc-->, which is outside the ±6-month window. A rounded "month window" is not the rule.
Fix: Label DiFlowDubber prior everywhere. The Appendix counts become 16 prior, 7 with source text and 1 concurrent (Watch Your Speech), and the M06 "Usual approach" denominator becomes 7.

### 3. (major) M06 "ahead by design" does not survive the prior set
Text at fault: Verdict, "The changed component, synthesis (M06), is ahead by design: of the 6 earlier text-and-video synthesizers with source text, none drives a pre-trained TTS with lip-reader text"; M06, "Verdict: ahead by design."; table "ahead".
Evidence: Every element of the design already exists in prior work:
- The alignment mechanism has a direct prior in DiFlowDubber (prior per finding 2). It computes temperature-scaled lip–phoneme attention, turns it into phoneme durations with MAS, and duplicates phoneme embeddings into a pre-trained, partly frozen TTS (Sec. 3.4.2; wiki source). That is LipAdapter's Eqs. 1-4.
- Lip-reader text with video-aligned phoneme durations feeding a TTS comes from Hegde et al. 2023 [4], from the same group: video-query-to-text attention sets the durations (audit population_decisions).
- Lip-reader text guidance at inference is LipVoicer's (2023).
- Adapting a pre-trained TTS to lip timing appears in Speaker2Dubber (2024), ProDubber and VoiceCraft-Dub (2025), and VSpeechLM (2025).
What is left is swapping a script for lip-reader text in a frozen-TTS route. That is a combination of prior parts, shown in one run with no seeds, and its frozen variant (23.6%) trails the prior Hegde et al. 2023 row (23.1%), as the review itself notes.
Fix: Move M06 to standard and name DiFlowDubber and Hegde et al. 2023 as the deciding priors. If the writer keeps a positive verdict, it has to be a narrowly worded first demonstration ("first lip-to-speech system on in-the-wild LRS3 that keeps a pre-trained TTS frozen and takes lip-reader text"), with every other element credited to the priors named here. Rewrite the Verdict sentence and `short` to match.

### 4. (major) M12 copied-rows point: holds, but leaves out the authors' own statement and two stronger facts
Text at fault: M12, "The paper says LipVoicer was re-run (Sec. 4.1) and names Whisper-Large as scorer (Sec. 4.5); three metrics equal to the last digit indicate that those six rows keep their source papers' recognizers"; Verdict, "six of eight LRS3 rows in Table 1 repeat scores …".
Evidence:
(a) Sec. 4.1 also says: "For evaluating V2SFlow [1], DiffV2S [2], and Intelligible L2S [3], we directly use the generated samples available in the V2SFlow GitHub repository." The review credits only the LipVoicer re-run. Because the authors say they evaluated these samples themselves, a WER identical to V2SFlow's Table I (29.8/39.2/28.5) is an internal inconsistency, not just reuse.
(b) V2SFlow scores its own unseen-speaker split taken from SVTS (V2SFlow Sec. III-A), with the Ma et al. 2021 recognizer [40]. LipAdapter scores the standard 1,321-sample LRS3 test set (Sec. 4.1). So those three rows differ in test split as well as scorer.
(c) The Accurate L2S row, which the paper says was re-run, carries LSE-C 7.886 and LSE-D 6.850. Both equal Hegde et al. 2023's own LRS3 row in its Table 1, so 7 of 8 LRS3 rows carry at least one value from a source paper<!--calc-->.
(d) "Three metrics equal" is true only of the three LipVoicer-sourced rows (WER, STOI-Net, DNSMOS). V2SFlow's Table I has no STOI-Net or DNSMOS, and its LSE-C values differ (8.04/7.28/8.09 against 7.732/7.019/7.752). For the V2SFlow-sourced rows only WER matches.
Keeping M12 is justified: it undoes the named state-of-the-art WER claim in Sec. 4.2.
Fix: Quote the Sec. 4.1 sentence and credit it to the authors, then call the WER identity an inconsistency with it. Add the split mismatch and the Accurate L2S LSE identity. Correct "three metrics … six rows" to "three metrics for the LipVoicer-sourced rows, WER alone for the V2SFlow-sourced rows". Add a question for the authors on the split used for the V2SFlow samples.

### 5. (minor) `short` attaches the headline number to the frozen route
Text at fault: verdict.json `short`, "Level with the best on LRS3 (21.2% word error …) … Drives a frozen off-the-shelf TTS with lip-timed text."
Evidence: 21.2% comes from the Aligner+Text2Vec variant, which has a fine-tuned Text2Vec (Table 5, Sec. 2, "lightly fine-tuned the Text2Vec module"). The frozen route gives 23.6%.
Fix: For example: "Drives a pre-trained TTS with lip-timed lip-reader text (21.2% with a lightly fine-tuned TTS, 23.6% frozen)", with the standing adjusted per finding 1.

### 6. (minor) The M06 "Usual approach" count leaves out the prior that shares the mechanism
Text at fault: "All 6 earlier text-and-video synthesizers with source text train or jointly fine-tune their speech generator".
Evidence: DiFlowDubber, which is prior and has source text, adapts a pre-trained TTS and freezes parts of it (audit: "parts of the TTS frozen").
Fix: Use 7 earlier systems with source text, one of which (DiFlowDubber) adapts a partly frozen pre-trained TTS with MAS durations from a script. The usual design is then 6 of 7.

### 7. (minor) The Appendix dating note states a non-rule
Text at fault: "Dated against 27 Sep 2026 (month window)".
Evidence: The window is ±6 months by date from first public. "(month window)" is a process parenthetical, and finding 2 shows the rule was misapplied.
Fix: Write "Dated against 27 Sep 2026 (±6 months)" and recount.

### 8. (minor) Hegde et al. 2023's WER needs a source note in the frozen-variant comparison
Text at fault: Verdict, "behind the 23.1% the paper measures for the same group's 2023 system [4] (Table 1)".
Evidence: Hegde et al. 2023 reports no WER, so 23.1% is the target's own measurement, which is consistent with "the paper measures". But the same row's LSE values are copied (finding 4c), so the row mixes the paper's own measurements with values from the source paper.
Fix: Keep the comparison and add "(WER measured by the target; the row's LSE values repeat [4])" in the M12 section.

## Checks that passed
- Numbers checked against the target and found correct: Tables 1-7, 30 h and 430 h, 50 s and 6 s, 50 samples and 20 annotators, the MultiVSR 500 samples, the French 62.09/23.6/25.72 and LipVoicer 108.4, 2.4 points / 11% relative (23.6 against 21.2), and "comparable to end-to-end training" (Sec. 4.4).
- Comparator values checked and found correct: LipVoicer Table 4 (21.4/0.92/3.11/6.239; VCA-GAN 90.6/0.63/2.27; Lip2Speech 57.4/0.67/2.36), LipVoicer Table 7 (19.1% leading to 21.4%, GT 5.4%), "variability in the choice of the ASRs" (LipVoicer Sec. 5), SLD-L2S 20.62% with AUTO-AVSR on the official split, Watch Your Speech 23.7349% against 22.2423%, VSpeechLM Table 3 (829 against 12.5), and the Hegde et al. 2022 cascade LRS2 LSE-D 19.012.
- Body before the Appendix, from "## Verdict" with comments stripped: 6,941 characters. That is within 2,500-7,000 but close to the cap.
- No banned pipeline words appear before the Appendix. "wiki" occurs only in the reference links.
- DOIs checked and matching: 10.21437/Interspeech.2026-518, 10.1145/3581783.3611787, 10.1145/3503161.3548081, 10.1109/ICASSP49660.2025.10889780, 10.1145/3743093.3771012.

Count: 8 findings (4 major, 4 minor).
