Evaluator: a language model separate from the writer

# Evaluation: phoneme-vs-character-level-targets-and-selective-state-space-models-for-intracortical-brain-to-text

Target checked: wiki `arxiv-2607-26751-phonchar`, arXiv 2607.26751 v1 (first public 2026-07-29; sha256 702128cf… in manifest). Every number and quote from the target in the body was checked against its text (Tables 1-6, Secs. 1-5). Comparators checked in their source text: LightBeam (arXiv 2603.14002, Tables 1-3, Sec. 3.4.2, App. J-K), Zhang et al. BIT (arXiv 2511.21740, v1 PDF of 2025-11-21 and wiki copy, Table 4 and Sec. 4), Willett 2024 B2T '24 lessons (Sec. 2.1), POSSM (Table 3), Lamprou 2025 (Table 2, Sec. 5), Khanday 2026 (Table 3, Sec. 3.4). Crossref and the arXiv API were checked for all DOIs and arXiv ids.

## Findings

1. **major. Standing: a stronger matched prior result was missed, so "prior_best" is not the best prior.**
   Text at fault: Verdict sentence 1 ("trails the benchmark's GRU baseline at 13.44 ± 0.28% against 12.96 ± 0.47% phoneme error rate") and verdict.json `standing.prior_best` ("benchmark GRU design [@card2024], retrained under the same protocol: 12.96 ± 0.47% PER").
   Evidence: Zhang et al. [14], already in the review's population, report validation PER on the same T15 Brain-to-Text '25 data in Table 4 ("Phoneme decoding benchmark. The metrics shown are the validation PER."): RNN baseline 9.64%, BIT-TFS (no pretraining) 8.87%, BIT-All 7.12%. The table is in arXiv v1 (2025-11-21), so it is prior. The split is the benchmark's labelled validation set (Sec. 4 and App. "uses the provided validation set for checkpoint selection"). The comparison the review uses is the authors' own retrained GRU. That GRU (12.96% mean, 12.62% best) is about 3.3 points worse than the published GRU/RNN baseline on the same split<!--calc-->. The proposed encoder (13.44%) is about 4.6 points behind the best prior encoder without extra data and about 6.3 points behind the best prior with pretraining<!--calc-->. This changes the standing from "slightly below its own baseline" to "well below the prior state of the art on this split, with a baseline that does not reproduce the published one". It is also a confound for the whole 2×2: every cell sits on an under-trained recipe.
   Fix: set `prior_best` to Zhang et al. 2025 [14], T15 validation PER 8.87% (BIT-TFS, no extra data) and 7.12% (BIT-All, cross-species pretraining), and name the RNN baseline at 9.64%. State the conditions: greedy/CTC PER, same 1,426-trial validation split, PER of the encoder before any LM. Rewrite Verdict sentence 1 to say so. Add a bullet under "Where the claims outrun the evidence": the retrained GRU is about 3 points worse than the published baseline on this split, so "the recurrent baseline remains strongest" is a claim about an under-performing recipe. Mirror the change in the M06 State-of-the-art line and in linkedin.txt.

2. **major. The "today" anchor (6.36% WER, LightBeam) is not a clean same-condition validation result.**
   Text at fault: Verdict ("the same GRU design reaches 6.36% on that split with an n-gram and LLM decoder"); verdict.json `standing.today`; the M06, M07 and M08 State-of-the-art lines; the table cells for M06/M07/M08 ("6.36% WER, B2T '25 validation"); linkedin.txt bullet 4.
   Evidence: LightBeam Sec. 3.4.2: "Prior to delayed fusion, Llama is fine-tuned on a next-word prediction task using the combined training and validation sentences across both datasets". App. K: "All hyperparameter tuning was done using the validation sets." So the 6.36% (Table 3) comes from an LLM that has seen the scored validation sentences. Without that fine-tuning the same table gives 7.26 ± 0.04%. The review faults the target's character branch for an α "weighted on the reported validation set", but then uses as its anchor a number with stronger leakage onto the same split. Also, 6.36% is not the lowest GRU validation figure in LightBeam: Table A8 gives 6.24 ± 0.16% with Llama 3.2 3B (not significantly different).
   Fix: anchor on 7.26% WER ("No NWP fine-tuning", LightBeam Table 3: same GRU, 4-gram plus Llama 3.2 1B delayed fusion, not fine-tuned on validation text, 10 seeds). Or keep 6.36% only with the explicit condition "LLM fine-tuned on the validation sentences". The 3.3× ratio becomes about 2.9×<!--calc-->. Update the Verdict, verdict.json `today`, the three SOTA lines and cells, and linkedin.txt.

3. **major. The M06 State-of-the-art line states the wrong encoder.**
   Text at fault: "the best result on this split (2026) keeps the GRU encoder, 6.36% word error rate [2]".
   Evidence: LightBeam reports validation WER only for the GRU, so "keeps the GRU" reflects what was reported, not what is best. With the same decoder on B2T '25 test, the time-masked Transformer beats the GRU: 4.44/4.59% against 5.77/6.47% public/private (Tables 1-2). With generative error correction it reaches 2.08/2.36%. On validation PER, Zhang et al.'s Transformer encoders beat their RNN (8.87% and 7.12% against 9.64%; finding 1). The best encoder today is a Transformer, not a GRU. This also weakens the review's own framing that the GRU is the field's ceiling.
   Fix: "State of the art: on this split, Transformer encoders lead: 7.12% validation PER with pretraining and 8.87% without, against 9.64% for the RNN (Zhang et al. 2025 [14]); with the same decoder on the hidden test set the time-masked Transformer beats the GRU by more than 1 WER point [2]." Keep the POSSM sentence.

4. **minor. "Selection explains about 1 point" misuses the authors' ratio.**
   Text at fault: "at the authors' ratio of about 3 word points per phoneme point, selection explains about 1 point<!--calc-->".
   Evidence: the authors say a "sub-1-point PER change" becomes a "∼3-point WER gap" (Sec. 4.2). Their own pair is 0.51 PER points → 2.92 WER points (Sec. 5), a ratio of about 5.7, not 3. Applied to the 0.34-point selection, that gives about 2 points<!--calc-->.
   Fix: "at the authors' observed ratio (0.51 phoneme points to 2.92 word points), selection could explain up to about 2 of the 5.09 points<!--calc-->".

5. **minor. The Welch p ≈ 0.09 is correct and marked, but the test is not named.**
   Text at fault: "a two-sample test on the runs gives about p = 0.09<!--calc-->".
   Evidence: recomputed from Table 2 (GRU 12.62, 13.15, 12.79, 12.55, 13.68; ConvMambaGRU 13.13, 13.16, 13.67, 13.68, 13.58). Means 12.96 and 13.44, SDs 0.47 and 0.28. Welch t = −2.01, df ≈ 6.5, two-sided p = 0.088. A Mann-Whitney test gives p = 0.17. The `<!--calc-->` marker is present and placed before the full stop. The mean-gap and SD statements are also right (0.48 against 0.47).
   Fix: write "Welch's t-test on the five run means gives p ≈ 0.09<!--calc-->" so readers can reproduce it.

6. **minor. M07 `behind` basis: the rule is met by count but not stated, and the best prior is not identified.**
   Text at fault: "Verdict: behind the best comparable work [6], [7], [3]; the paper gives no reason for the unigram."
   Evidence: 7 of 7 prior phoneme-to-word studies use more than a unigram, which meets the ≥3 condition. The text does not say how the rule is met or which of the 7 is the best. The best prior cascaded result on T15 is Zhang et al. [14] (5-gram plus OPT), which is not among the works read for M07. Also, "the paper gives no reason" is inaccurate. The paper's reason is that it is "the official baseline language model from the Brain-to-Text benchmark pipeline: a 1-gram OpenWebText language model" (Sec. 4.2). The reason is weak, but it is given.
   Fix: "Verdict: behind. All 7 prior phoneme-to-word studies on these recordings use a 3-gram or 5-gram word model, 6 with a further LLM, the strongest being [14] (5-gram plus OPT on T15). The authors justify the unigram only as the benchmark's official baseline LM (Sec. 4.2)."

7. **minor. "Its best system" is ambiguous.**
   Text at fault: Verdict sentence 1: "the proposed ConvMambaGRU encoder … trails …; its best system reaches 21.19% word error rate".
   Evidence: 21.19% is the phonetic GRU (Table 3). ConvMambaGRU's best WER is 24.11%. Grammatically, "its" points to ConvMambaGRU.
   Fix: "the paper's best system, the phonetic GRU, reaches 21.19%".

8. **minor. linkedin.txt says the earlier Mamba results were on "the same recordings".**
   Text at fault: "Two earlier studies on the same recordings had already found plain Mamba no better than the GRU".
   Evidence: Willett 2024 [3] and POSSM [4] used T12 (B2T '24) data. The target used T15 (B2T '25). The review body is correct ("Three groups and two participants").
   Fix: "Two earlier studies on the benchmark's other participant (T12) had already found…". Also apply findings 1-2 to bullets 1 and 4 of linkedin.txt (the 6.36% line and a missing prior-best standing). Otherwise linkedin.txt matches the review.

9. **minor. The concurrent window is rounded to months.**
   Text at fault: Appendix "Prior means first public before 2026-01; [concurrent] means 2026-01 to 2027-01"; plan.json `first_public: "2026-07"`.
   Evidence: arXiv v1 is dated 2026-07-29, so ±6 months is 2026-01-29 to 2027-01-29. No labelled reference changes: LightBeam 2026-03-14 and Khanday 2026-05-23 are concurrent, and Zhang 2025-11-21 is prior.
   Fix: state the window with exact dates. In the M08 audit, `read_fulltext` labels arxiv-2605.24313 `role: "prior"` while the body labels it [concurrent]. Change it to "concurrent".

10. **minor. The M08 State-of-the-art line could mislead about character decoding.**
    Text at fault: "the best character decoder on it (2026) … reaches 23.80% character error rate with greedy decoding".
    Evidence: the target's own textual GRU reaches 13.39% CER with GPT-2 XL rescoring (Table 3). Khanday's 23.80% is greedy with no LM (Sec. 3.4), so "best character decoder" holds only under the no-LM condition.
    Fix: "the best greedy, no-LM character decoder on it…".

11. **minor. Row JSON fields are wrong or empty.**
    Text at fault: `<slug>.json` `en`: "speaker": "Not stated", "session": "Not stated", "mode": "Not stated"; task, key_result and limitations are empty.
    Evidence: the target states a single participant (T15, Sec. 2.2), attempted speech, and the official 8,072/1,426/1,450 partitions.
    Fix: speaker "single participant (T15)"; mode "attempted speech"; task "sentence decoding, Brain-to-Text '25"; key_result "best 12.62% PER / 21.19% WER (phonetic GRU, unigram LM, validation)"; limitations "validation split only; unequal LMs across targets".

## Checks that passed

- Every quoted target phrase is verbatim: "an open question", "recurrent baselines remain hard to beat", "We speculate" (Sec. 4.2), "∼3-point WER gap", p = 0.023 on best runs over 1,426 trials (Sec. 5), "test trials are excluded" (Sec. 2.2), and the per-run values.
- Comparator figures match their sources. Willett 2024: Mamba "1.5% behind" in WER. POSSM Table 3: GRU 30.06, S4D 35.99, Mamba 32.19, POSSM-GRU 27.32 (T12). Lamprou IMA BLEU 0.01 and 0.07, results discarded (Sec. 5). Khanday 23.80% against 30.00% CER (greedy). Calculations 2.02 (16%), 2.13 (7%), 5.09, 0.34 and 3.3× are correct.
- Prior/concurrent labels are right for all 14 references. All DOIs (Crossref: LightBeam Interspeech 2026 pp. 861-865, Feng Interspeech 2024 pp. 1495-1499, NEJM, Nature) and arXiv ids match their titles.
- Format: English only. No pipeline wording before the Appendix. `short` has no slot codes and puts the standing first. There is no M12 section; the run-level significance point stands on its own. SOTA cells are "–" for slots without a matched condition. Body length is within limits once the gate's citation counting is applied.
- M06 and M08 `standard` verdicts are supported. No `ahead` is claimed, and none is warranted: ConvMambaGRU is a first-shown hybrid but does not beat the prior GRU.

11 findings: 3 major (1, 2, 3), 8 minor.
