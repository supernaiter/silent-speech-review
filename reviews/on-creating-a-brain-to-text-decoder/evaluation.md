Evaluator: a language model separate from the writer

# Evaluation: on-creating-a-brain-to-text-decoder (arxiv-2501.06326)

Sources checked: target v2 (wiki source) and v1 (arXiv 2501.06326v1, 2025-01-10; Table 2, Secs. 1, 4.1.2, 5, 6 identical in substance); DeWave arXiv 2309.14030v1 (2023-09-25, fetched from arXiv) and v4; Jo et al. arXiv 2405.06459v1 (fetched) and the Sci Rep version (wiki); Benster 2024, Brain-to-Text '24 report, Feng 2024, LightBeam, SemKey, EEG2Text (wiki sources); Crossref for 6 DOIs. Gates rerun: check_review 0 FAIL / 1 WARN (read budget, 14), body 6,899 characters; verify_quotes 43 found / 0 missing.

No linkedin.txt exists for this slug (neither in the work dir nor in work-aux/on-creating-a-brain-to-text-decoder). The RUNBOOK limits LinkedIn posts to arXiv-new reviews; this target (January 2025) is not one, so there is nothing to check.

## Checked and correct

- Standing `no shared measure`: correct. The paper reports only BLEU/ROUGE of unstated order, variant and scale; every earlier T12 decoder reports WER. Benster et al. 8.9% (arXiv v1, 2024-03, "reaching a record 8.9% WER on the held-out competition data") is prior; the Brain-to-Text '24 report (arXiv 2024-12-23, 5.77%) is correctly [concurrent]; LightBeam 5.01% ("The mean WER across seeds with the noncausal Transformer was 5.01%", n = 10 seeds) is correctly [later] and no lower B2T '24 value was found in the published reviews.
- DeWave refutation holds at DeWave's first public version: v1 (2023-09-25) already has the raw-wave rows of Table 1 (Wave2Vec 18.15, BENDR 18.48, DeWave 20.51 BLEU-1), "For raw EEG waves without event markers, DeWave achieves 20.5 BLEU-1 and 29.5", and "DeWave is the first work to realize the raw EEG wave-to-text". 2023-09 to 2025-01 = 16 months. The target's "first attempt" sentence is in v1 and v2 (Sec. 1). Only the teacher-forcing sentence in the Table 1 caption is new in v4 (2024-01-03); still prior, so no change is required.
- M12 `behind` count: 3 of 3 earlier T12 decoders (Willett 2023, Benster 2024-03, Feng 2024-06) report WER on held-out sentences; a search of the collection found no other T12 text decoder first public before 2024-07 (Plug-and-Play Stability is correctly excluded). The rule's count and its read best work are met.
- Target numbers and quotes: Table 2 values (0.07/0.001 IMA CTC+Character; 0.13/0.0 EEG Bendr+Character; Data2Vec/Wav2Vec2 rows present despite "we couldn't generate results for these two modalities"), "reading natural text" (Sec. 4.1.2), the Abstract's Librispeech and microelectrode sentences, the discarded teacher-forced results, the asterisk, and Fig. 1 caption all match v1 and v2.
- Citations: the DOIs for LightBeam (Interspeech 2026, 861-865), EEG2Text (BigData 2024, 1824-1833), Feng (Interspeech 2024, 1495-1499), Wang and Ji (AAAI 36(5), 5350-5358) and Willett (Nature 620, 1031-1036) match Crossref. Jo et al. (Sci Rep 16, 350) matches the PMC record. The arXiv ids match their titles.

## Findings

1. **Major — Verdict sentence 1 and M12: the Jo et al. random-input comparison is not like-for-like.**
   Text: "on ZuCo reading EEG its best value, 0.13 BLEU of unstated n-gram order, cannot be told apart from the 14.2 to 15.5 BLEU-1 that free-running BART and T5 reach from random input [5]" (also in M12: "while free-running ZuCo decoders score 14.2 to 15.5 BLEU-1 from random numbers").
   Evidence: Jo et al. v1 Table 2 (BART Random/Random 14.22, T5 15.54 BLEU-1 %) measures pretrained seq2seq decoders on word-level features. Jo attribute these scores to the language model: "the pretrained seq2seq models primarily rely on the label tokens provided during training, not the actual content of the input data". The target's 0.13 row is BENDR + character CTC with no language model (Secs. 4.3-4.5). Such a decoder would not produce 14 BLEU-1 from noise, so Jo's floor is not its reference. The sentence also treats 0.13 as comparable to a percentage BLEU-1, although the order and scale are unknown. If the value is BLEU-1 on a 0-1 scale, it equals 13%, which is below the LM decoders' noise floor. If it is on a 0-100 scale, it is about 100 times lower. In neither case is it "indistinguishable".
   Fix: "on ZuCo its best value, 0.13 BLEU of unstated order and scale, has no random-input run of its own; for comparison, pretrained BART and T5 decoders reach 14.2 to 15.5 BLEU-1 (%) from random input through their language-model priors [5], a floor that a character CTC decoder without a language model does not share." Keep the missing random-input control as the finding.

2. **Major — M12 section: the missing measure does not undo the named conclusions as stated; the element that does is left unused.**
   Text: "Table 2 gives BLEU and ROUGE of unstated order and variant, with no split, test size or repeated runs (Sec. 5); this undoes both conclusions of Sec. 6." The Verdict also says: "Both conclusions of Sec. 6 ... rest on results discarded for teacher forcing and on runs with negative CTC loss (Sec. 5)."
   Evidence:
   (a) The LLM conclusion is undone because the authors discarded the results it rests on ("we decided to discard our results, as they were invalid", Sec. 5). That is an internal inconsistency, not an M12 measure or split issue, and it belongs in "claims outrun".
   (b) The encoder conclusion ("lacks the sophistication necessary for accurately translating EEG data", Sec. 6) rests on the BENDR and EEG-Conformer runs, which did produce values, and on the exploding losses (Sec. 5, last paragraph). The negative-CTC runs were Data2Vec and Wav2Vec2. So "rest on ... runs with negative CTC loss" misattributes the evidence.
   (c) A missing WER or random-input reference cannot overturn a negative result. What undoes the encoder conclusion is that the paper's baseline is weaker than its own source. On the same T12 recordings, the source pipeline reaches 9.1% and 23.8% WER, which the paper itself quotes in Sec. 4.1.2, while the paper's CTC decoder gets 0.07 BLEU. The failure is therefore located in this pipeline, not in "the inherent variability and complexity of EEG signals" (Sec. 6). This is exactly the "baseline weaker than its own source" case that SKILL.md allows for an M12 section. The review currently has it only under "What the field needs next".
   Fix: rebuild the M12 paragraph around (c). Move (a) to "Where the claims outrun the evidence". Correct the Verdict's last sentence to "the encoder conclusion rests on BENDR and EEG-Conformer runs whose losses diverged, on recordings where the source decoder reaches 23.8% WER". Keep `behind` (3 of 3).

3. **Major — M06 state of the art (section and table): SemKey is not the best BLEU-1 in its own table.**
   Text: "On ZuCo, the [later] SemKey (2026): 8.98 BLEU-1 free-running on a sentence-disjoint split" and table cell "SemKey, 8.98 BLEU-1 free-running, sentence-disjoint ZuCo, 2026".
   Evidence: in SemKey's Table 2, under standard scoring (without MTV references), the BLEU-1 values are: "PRIOR MODEL (W/O TF) [41, 5, 26] ... 11.90%", GLIM 7.84% and SemKey 8.98%. With MTV references, GLIM reaches 26.30% against SemKey's 21.30%. SemKey's advantage is signal grounding (content recall 2.71% from EEG against 0.04% from noise; the prior models get 2.04% from both), not BLEU-1. The sentence-disjoint split itself is correct ("no sentence appears in more than one subset").
   Fix: name the measure on which SemKey leads. For example: "SemKey (2026) is the only decoder whose content recall drops from 2.71% on EEG to 0.04% on noise (sentence-disjoint ZuCo, no teacher forcing); its 8.98 BLEU-1 is below the 11.90 that template-producing baselines reach on the same split [11]." In the table, use the same wording or put "–" in the BLEU cell.

4. **Minor — "best prior" on T12 ignores the public leaderboard.**
   Text: "where the best prior decoder reached 8.9% word error rate on the competition holdout [2]".
   Evidence: the Brain-to-Text '24 report states that the competition "officially ended on June 1, 2024" and that "the top entrant achieved a 5.8% word error rate". That leaderboard value was public before the 2024-07 prior cutoff. It was published as a paper only in [concurrent] work, so 8.9% is the best prior paper, not the best public value.
   Fix: "8.9%, the best published prior result (the competition leaderboard stood at 5.8% from June 2024, written up in the [concurrent] report [3])".

5. **Minor — a Jo et al. quote comes from the later journal version, not the prior one.**
   Text: "with 'no significant differences between EEG and Random conditions across all metrics and models' [5]". Reference [5] is labelled Prior via "arXiv v1 2024-05".
   Evidence: the sentence comes from the bootstrap testing that the Sci Rep version added; it does not occur in arXiv 2405.06459v1. The v1 numbers (14.22 and 15.54) are the same.
   Fix: quote v1 instead ("We observed consistent evaluation results across models trained on either EEG or random input data, regardless of the evaluation data type"), or label the quote as coming from the 2025 journal version.

6. **Minor — the negative-CTC inference does not credit the authors' own diagnosis and is tagged as arithmetic.**
   Text: "CTC loss is the negative logarithm of a probability and cannot fall below zero whatever the encoder learns, so the fault lies in the loss computation<!--calc-->."
   Evidence: Sec. 5 itself says "A negative CTC indicates that some probabilities at each time step, computed using log softmax, are positive". The authors identify a computation symptom and then attribute it to the encoder. The `<!--calc-->` marker is meant for arithmetic, and this sentence is an inference.
   Fix: "By the authors' own account, log-softmax outputs above zero (Sec. 5), the fault lies in the loss computation, not the encoder."

7. **Minor — the review misses an internal inconsistency in Table 2.**
   Evidence: Bendr+Character has EEG BLEU 0.13 with ROUGE 0.0, and CTC+Character has 0.09 with 0.0. If BLEU-1 and ROUGE-1 are computed on the same outputs, any unigram overlap that gives a nonzero BLEU-1 also gives a nonzero ROUGE-1. The two columns cannot both be right under the usual variants.
   Fix: add one bullet to "Where the claims outrun the evidence" or extend the first question ("How can BLEU be 0.13 while ROUGE is 0.0 on the same outputs?").

8. **Minor — the M13 verdict should be `not applicable`, not `not reported`.**
   Text: M13 "Offline; real-time motivation" with verdict not reported; note "No latency for the real-time claim."
   Evidence: the only real-time wording describes EEG as a recording technique ("EEG is a real-time, less expensive, and easier-to-use technique compared to fMRI", Sec. 1). The paper makes no claim of a real-time decoder, so it had nothing to report.
   Fix: change the verdict to not applicable and the note to "Offline; no device claim".

9. **Minor — process wording in the JSON.**
   Text: `verification_status.reading`: "Target v2 read in full, v1 compared sentence by sentence. DeWave read at Sec. 1 and Table 1 (arXiv v4) ..."; `open_items`: "... has no copy in the collection."
   Evidence: writer_lessons bans process notes in JSON values ("full text" and reading notes).
   Fix: reduce `reading` to the sources and locations without "read in full" or "compared", or move it to the hand-off. Drop "has no copy in the collection".

10. **Minor — empty `en` fields.**
    Text: `en.task`, `en.vocabulary`, `en.key_result` and `en.limitations` are "".
    Fix: fill them from the slots. For example: task "sentence text from silent reading (ZuCo) and attempted speech (T12)"; key_result "best BLEU 0.13 EEG, 0.07 T12, order unstated"; limitations "no WER, split, test size or repeated runs; LLM results discarded".

11. **Minor — the Appendix population of 5 ZuCo decoders should be bounded.**
    Text: "pretrained BART-class decoder 5 of 13 (all 5 ZuCo studies)".
    Evidence: earlier ZuCo EEG-to-text decoders outside the collection exist, for example BELT (arXiv 2309.12056), which DeWave v4 cites. They use word-level features, so the raw-EEG verdict is unaffected, but the M06 text's "all 5 on ZuCo use a pretrained BART-class decoder" reads as a field-wide count.
    Fix: write "all 5 ZuCo studies in the searched collection" in the Appendix, and keep the main text tied to "(Appendix)".

Count: 11 findings (3 major, 8 minor).
