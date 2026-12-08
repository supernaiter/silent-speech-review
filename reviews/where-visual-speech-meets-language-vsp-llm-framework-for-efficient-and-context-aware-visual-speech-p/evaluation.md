# Evaluator: a language model separate from the writer

Review: where-visual-speech-meets-language-vsp-llm-framework-for-efficient-and-context-aware-visual-speech-p (VSP-LLM, Yeo et al., Findings of EMNLP 2024; first public arXiv:2402.15151, 2024-02). Date: 2026-12-08.
Checked against: the target text (EMNLP version and arXiv v2), RAVEn (arXiv:2212.06246), MixSpeech, MuAViC, DLLM-VSR (arXiv:2605.28456), Jain and Harte (arXiv:2509.14880), MTC-AVSR, AV2AV (arXiv:2312.02512), Kim et al. (arXiv:2401.09802), the two topic audits, slots.json, verdict.json, extra.json, and the published reviews of Llama-AVSR, VALLR, Whisper-Flamingo and Zero-AVSR.

Counts: 2 high, 6 medium, 6 low (14 findings).

Body is 6,994 of 7,000 characters. Each fix below says what to cut; the cuts listed in finding 15 (end) more than cover the additions.

---

## 1. High: the [concurrent] same-group unit deduplication from lip video (AV2AV) is missing, and the Appendix search result is incomplete

- Location: M06 body ("The new step is keying the merge on 200 k-means units of AV-HuBERT features (Sec. 4.2)"); Appendix M06 ("[Concurrent]: ... unit input 1 [17] [concurrent] (same group)"; "Deduplication term search over the whole collection ... 0 prior with unit-keyed merging"); audit `recall_sample_check` ("the visual-speech hits are VSP-LLM, later works that cite it, and cued-speech frame grouping").
- Evidence: AV2AV (Choi, Park, Kim, Ro; arXiv:2312.02512, 2023-12; same KAIST group; in the collection and in the audit's same-group [concurrent] list) turns lip and audio input into AV-HuBERT units and states: "Following [9–11, 43, 56], we reduce the length of AV speech units by removing adjacent repeating units." (Sec. 3.1). This is unit-keyed shortening of a lip-video-derived input sequence, two months before VSP-LLM. Its text has no "dedup*" term, so the term search missed it. It is [concurrent] and outside the VSR/AVSR population (speech-to-speech output), so it does not change the 0-of-401 prior count or the M06 verdict. It does narrow what is new: VSP-LLM averages continuous features inside each unit run and feeds them to an LLM, where AV2AV drops repeated discrete units. Kim et al. [17] uses units as input but does not merge them (no removal or merging step in its text), so the existing [concurrent] entry is correct but incomplete.
- Fix: Appendix M06 [Concurrent] list: "unit input 2: [17] (no merging) and AV2AV (repeated units removed, speech-to-speech output), both same group". M06 body: "The new step is averaging AV-HuBERT features within runs of the same unit (200 k-means units, Sec. 4.2); the same group's [concurrent] AV2AV drops repeated units instead." Add AV2AV to refs as [concurrent]. Correct the audit `recall_sample_check` result text.

## 2. High: "matched hours" against self-trained RAVEn hides the pseudo-labels, and the LM and model-size conditions are missing

- Location: Verdict ("which on the same 1,759 h unlabelled and 433 h labelled data reaches 24.4% WER against 25.4% for VSP-LLM(FT)"); M06 body ("Self-trained RAVEn ... beats both at matched hours"); verdict.json `short` ("self-trained RAVEn beats it on LRS3"); slots M06 note ("beats it at matched hours").
- Evidence: RAVEn's self-training first fine-tunes its audio encoder on the labelled data, uses it "for pseudo-labelling the unlabelled data", and then fine-tunes the video model "using both the labels and pseudo-labels" (RAVEn Sec. 3, "Self-training"). The 24.4% model therefore trains its VSR decoder on about 1,759 h of transcribed video (433 h human, the rest ASR pseudo-labels), against 433 h for VSP-LLM. The human-labelled hours match; the transcribed hours do not. Other conditions: RAVEn Large is a 328M-parameter encoder with a joint CTC/attention decoder and no LM for the 24.4% row (23.1% with an LM, RAVEn Table 2); VSP-LLM decodes with a 7B LLM. The point that the Sec. 1 "state-of-the-art" claim leaves out a better same-data result still holds (the quote "we do not require extra data for the self-training phase" is accurate). But "matched hours" overstates like-for-like, and nothing shows that VSP-LLM could not use the same self-training.
- Fix: Verdict: "... leaves out self-trained RAVEn [4], which with the same 433 h of labels plus ASR pseudo-labels on its 1,759 h pre-training set reaches 24.4% WER (no LM) against 25.4% for VSP-LLM(FT)." M06 body: replace "beats both at matched hours" with "beats both with the same human labels plus pseudo-labels". Slots M06 note: "with the same labels plus pseudo-labels". Optionally add "(23.1% with an LM)" to the State of the art line, since VSP-LLM itself decodes with a language model.

## 3. Medium: Table 3 is the 10 h model, so the deduplication evidence exists only at 10 h; the Table 4 bullet and question can be sharpened

- Location: "Where the claims outrun the evidence", bullet "Table 4 prints a 10 h average of 12.8 BLEU for values whose mean is 14.5 (inference)"; Questions ("Which labelled hours and test set do Tables 3 and 4 use, and which Table 4 average is correct?"); slots M12 note ("Table 4 averages misprinted").
- Evidence: Table 3's 200-cluster row (BLEU 12.1 / 15.4 / 13.6 / 16.8, average 14.5) is identical to Table 4's 10 h VSP-LLM row (12.1 / 15.4 / 13.6 / 16 8, printed average 12.8). So Table 3, and the En-Fr z-test in App. C (15.8 against 15.4), most likely come from the 10 h MuAViC model (inference). The "no drop" claim is then tested only in a 10 h low-resource setting, on BLEU, never at 433 h or on WER. This strengthens the review's deduplication point. A second averaging error: Table 4 prints 0.5 for AV-HuBERT at 1 h, but its values 0.0 / 0.0 / 0.1 / 0.1 average 0.05. The slot note says "averages" (plural) and the body names one error.
- Fix: Replace the bullet (about the same length): "Table 3's 200-cluster row repeats Table 4's 10 h row, so deduplication is tested only at 10 h on BLEU (inference); Table 4 prints that row's mean, 14.5, as 12.8, and AV-HuBERT's 1 h mean, 0.05, as 0.5." Shorten the question to "Is Table 3 the 10 h model, and which test set gives Table 4's WER?"

## 4. Medium: the 46.62% / 53% / 0.53 bullet implies three conflicting figures, but only one conflicts

- Location: "Where the claims outrun the evidence", bullet "The length reduction is 'about 46.62%' (Sec. 3.2), 'by 53%' (Sec. 4.3.3) and a relative length of 0.53 (Table 3)."
- Evidence: A 46.62% reduction (Sec. 3.2) and a relative length of 0.53 (Table 3, a 47% cut) agree. Only Sec. 4.3.3's "cuts the sequence length by 53%" contradicts Table 3: it reads the relative length as the reduction. Sec. 1 says "approximately 50%". As written, a reader cannot tell which number is wrong.
- Fix: "Sec. 4.3.3 says 200 units cut the length 'by 53%', but Table 3's relative length of 0.53 is a 47% cut, matching Sec. 3.2's 'about 46.62%'." This is about the same length.

## 5. Medium: the authors' own hedges are not credited before the criticism

- Location: Verdict ("its 'no drop' rests on one z-test on one language pair"); M06 body (App. C sentence); first bullet of "Where the claims outrun the evidence" (30 h comparison with AKVSR, MixSpeech and RAVEn).
- Evidence:
  - Sec. 1 itself says the length "can be reduced by approximately 50% ... with minimal performance degradation", and the Table 3 caption says "comparable performances". Only Sec. 3.2 ("does not result in any drop in performance") and App. C ("without degrading performance") make the stronger claim. The paper is inconsistent; it does not hide the drop.
  - For 30 h, Sec. 4.3.1 claims only that the approach "achieves performance on par with others by employing just 30 hours of labeled data". The state-of-the-art wording is tied to 433 h and VSP-LLM(FT) ("surpassing other self-supervised approaches"). The Sec. 1 sentence the bullet quotes is unqualified, so the criticism stands, but the review should say that the results section claims only parity at 30 h.
  - Also, "rests on one z-test" ignores Table 3's four language pairs (14.5 against 14.6 average). The weakness is a single setting and no spread, not a single pair.
  - Faulting the claim with AKVSR [concurrent] is fair: the authors list AKVSR at 29.1% in their own Table 1.
- Fix: Verdict: "... but its 'no drop' (Sec. 3.2; 'minimal performance degradation' in Sec. 1) rests on four BLEU pairs in one setting and a z-test on En-Fr." Bullet 1: add "(Sec. 4.3.1 claims only parity at 30 h)".

## 6. Medium: slots.json gives no count, and the wrong tier, for the two audited slots

- Location: `<slug>.slots.json` M06 and M08: `"matched": null`, `"n": null`, `"matched_tier": "slot-filled (unique studies)"`.
- Evidence: Both slots have their own audit, and the table cells state pattern-match design counts: M08 "Transcription only, 387 of 401 prior (lower bound)"; M06 usual approach `n: 122`, tier "pattern match", population 401. The writer brief (component table counts, 2026-11-25) requires `matched` to be an integer when the slot is audited, with the Appendix denominator. The tier label "slot-filled" contradicts the Appendix, which gives these as pattern-match counts.
- Fix: M08 `matched: 387, n: 401, matched_tier: "pattern match (unique studies)"`. M06 `matched: 122, n: 401, matched_tier: "pattern match (unique studies)"` (or the 0-of-401 count, if the cell's design is "LLM decoder"; then make the field text name that design). Rerun fill_row.py.

## 7. Medium: the M06 state of the art leaves out the same table's better and closer rows and states no gap

- Location: M06 "**State of the art:**" ("DLLM-VSR [5] [later] (2026), same encoder and hours with a 7B diffusion LLM, reaches 21.9% LRS3 WER (Table 1)"); slots M06 `sota`.
- Evidence: DLLM-VSR Table 1 also reports:
  - 19.4% WER with a USR 2.0 encoder (3,305 h pre-training, the same 433 h of labels), the best 433 h-label LRS3 VSR result in that table.
  - An autoregressive LLM decoder, Yuan et al. (ICCV 2025, AV-HuBERT plus Llama3-8B, 1,759 h / 433 h), at 22.0%. At equal encoder and hours, the diffusion decoder therefore adds 0.1 points over an autoregressive LLM.
  - Further conditions: DLLM-VSR keeps the encoder frozen, and its reranking weights are grid-searched on the validation set (Sec. 5.1). It is by the same group (stated only in the reference note).
  - The gap to VSP-LLM(FT), 25.4 against 21.9 (3.5 points, 14% relative; inference), is not stated, although the skill asks for the size of each gap.
- Fix: "DLLM-VSR [5] [later] (2026, same group), with the same frozen encoder and 433 h, reaches 21.9% LRS3 WER, 3.5 points below VSP-LLM(FT) (inference), and 19.4% with a 3,305 h-pretrained encoder (Table 1)." Mention the 22.0% autoregressive row only if space allows.

## 8. Medium: the Verdict says "neither change is tested against task-specific models", but Tables 1 and 2 have task-specific baselines

- Location: Verdict, third sentence.
- Evidence: Table 2 compares VSP-LLM with a task-specific cascade (AV-HuBERT VSR plus NMT, 19.2 against 20.4 average BLEU). Table 1 compares it with the same encoder and a conventional decoder (AV-HuBERT 28.6% against 26.7% at 433 h), which is a same-encoder test of the M06 decoder change. What is missing, as the M08 body correctly says ("Tables 1-2 hold no single-task VSP-LLM"), is a single-task model with the same encoder and LLM, plus any spread.
- Fix: "... and neither change is tested against a single-task VSP-LLM or with spread, so both are standard." This is about the same length.

## 9. Low: the M06 usual approach skips the most-mentioned decoder

- Location: M06 "**Usual approach:**" ("Prior decoders run CTC, attention or a transducer ... (attention named in 122 of 401 prior studies, a mention count)").
- Evidence: The audit lists HMM 186, attention 122, CTC 120, transducer 73 and hybrid 40 over 401 prior studies. The usual-approach sentence omits the highest count without saying why. The likely reason is that the HMM mentions are older isolated-word systems or related-work mentions, but the review does not say so.
- Fix: Either "(mentions: HMM 186, attention 122, CTC 120; HMMs mostly in pre-2017 systems)" or keep the current wording with "(... the most-named sentence-level decoder)". The Appendix already lists every count.

## 10. Low: the Auto-AVSR speed comparison lacks its condition

- Location: last bullet of "Where the claims outrun the evidence" ("Auto-AVSR [15] takes 0.54 s at 20.4% WER (Table 9)").
- Evidence: Auto-AVSR is trained on 3,448 h of labelled data (target Table 1, Ma et al. 2023). The speed-matched row for VSP-LLM is greedy decoding: 0.85 s at 27.1% (App. G). The juxtaposition omits both.
- Fix: Drop the Auto-AVSR clause (it saves about 60 characters and a reference), or add "(3,448 h of labels)".

## 11. Low: the Appendix wording on same-group works is ambiguous

- Location: Appendix M06, "Same-group priors 9, none with an LLM decoder or unit merging; 7 [concurrent]."
- Evidence: As written, it reads as if 7 of the 9 priors are [concurrent]. The audit has 9 prior and 7 [concurrent] same-group works, and AV2AV, which removes repeated units (finding 1), is among the [concurrent] ones.
- Fix: "Same group: 9 prior, none with an LLM decoder or unit merging; 7 [concurrent], one removing repeated units (AV2AV)."

## 12. Low: LipGER is counted as date unresolved but has a datable preprint

- Location: Appendix M06, "Date unresolved: LLM with lip features 1"; audit `dated_counts.date_unresolved.llm_pids` = in24-lipger.
- Evidence: LipGER (Ghosh et al., Interspeech 2024; wiki also holds isca-ghosh24b-lipger) was first public as arXiv:2406.04432 (2024-06), which is [concurrent]. Its design (LLM correction of audio N-best lists with lip conditioning) falls under the exclusion rule anyway, so no count of designs changes.
- Fix: Move it to [concurrent] in the audit and the Appendix: "[Concurrent]: ... LLM correction with lip features 1 (excluded design)".

## 13. Low: a banned word in a JSON value

- Location: extra.json and `<slug>.json`, `component_review.topics` M08 `inclusion_rule` (also the audit key `inclusion_rule_<slug>`): "The published table's wider 1,049-study pattern population is kept unchanged."
- Evidence: "pattern" is on this review's banned list outside the fixed tier label "pattern match".
- Fix: "The published table's wider 1,049-study term-search population is kept unchanged."

## 14. Low: the M08 state of the art leads a [concurrent] model by 0.1 BLEU

- Location: M08 "**State of the art:**"; slots M08 `sota`.
- Evidence: MTC-AVSR Table 2, clean audio, En-Es: MTC-AVSR 28.1, Whisper-Flamingo (Middle) [concurrent] 28.0, Large 27.9. The input is audio-visual, while VSP-LLM is video-only (the review correctly labels this and makes no gap claim). Citing the 2026 result is correct under the later-work rule, but its lead is within 0.1 BLEU of a [concurrent] model, from one run.
- Fix (optional, only if space allows): "... 28.1 BLEU En-Es on clean MuAViC, 0.1 above [concurrent] Whisper-Flamingo (Table 2)".

---

## 15. Length budget (supports fixes 1, 2, 5, 7)

The additions above total about 300 characters. Candidate cuts in the body:
- Drop "Table 1 lists only its 27.8% without self-training." (about 50 characters; the Verdict already says the claim leaves RAVEn ST out).
- Drop the Auto-AVSR clause (finding 10, about 60 characters).
- Shorten the Jain and Harte sentence to "Jain and Harte [7] [later], without deduplication, get 25.7% (13B) against 28.7% for AV-HuBERT (433 h, Table 2) and conclude that LLM decoders 'primarily enhance contextual reasoning rather than visual representations' (Sec. 4.1)." (about 40 characters).
- Merge M06's "and deduplication to speech translation (Sec. 1)" into the Verdict's credit, which already cites [3] (about 50 characters).
- Shorten the question rewrite in finding 3 (about 50 characters).

## Checked and found correct (no finding)

- **M06 absence before 2023-08.** No VSR/AVSR LLM decoder or unit-keyed merging among the 401 prior studies. The excluded cases fall outside the rule as stated:
  - GPT-3-small N-best rescoring (Burchi 2023) and GPT-2 rescoring for cued speech (Sankar 2023).
  - Whisper prompted for AVSR (arXiv:2305.11095), which is not an LLM decoder.
  - Lip-to-speech with units as outputs (arXiv:2305.19603, same group).
  - AV-TranSpeech (arXiv:2305.15403), which uses units only as speech-to-speech targets.
  - I found no "LipGPT"-style prior in the collection.
  - The EEG-to-text BART precedent [6] is presented as context outside the VSR/AVSR setting, with the boundary stated in the Appendix. This matches the published Llama-AVSR and VALLR reviews, which treat VSP-LLM as the first LLM decoder in the VSR/AVSR setting.
- **M08 absence.** MuAViC's Whisper quote ("For speech recognition and X-En speech translation", Sec. 4.1) is exact, and MuAViC's AVST models are bilingual or multilingual translation-only. MixSpeech evaluates lip reading as a separate task (Sec. 4.4). Whisper-Flamingo (2024-06) and SynesLM (2024-08) fall in the [concurrent] window. MTC-AVSR is labelled audio-visual, not set against video-only BLEU.
- **Numbers.** AKVSR 29.1 against 29.8, MixSpeech 28.6 (30 h, LRS3, Table 3), RAVEn 24.4 / 24.8, Makino 33.6 with 31k h, 1.51 s / 0.15 s, Table 3 FLOPs 62.4 / 45.6 (26.9%), Table 5 19.2 / 14.0, z = -0.001 and p = 0.9992 on En-Fr, Table 2 averages 20.4 / 19.2 / 18.8 / 18.2 / 16.6, Jain and Harte 27.8 / 25.7 / 28.7 (LRS3 column of its Table 2), and DLLM-VSR 21.9 (main Table 1 row, not the oracle-length ablation) all match their sources. All other Table 3 and Table 4 averages recompute correctly.
- **Quotes.** All quoted strings checked are exact. AKVSR (2023-08) is correctly [concurrent], and faulting the claim with it is fair because the authors list AKVSR in their own Table 1.
- **DOIs.** All 15 resolve, and the 9 checked by metadata match title, pages and year: findings-emnlp.666, ICASSP48485.2024.10447605, 2022.acl-long.235, aaai.v36i5.20472, ICASSP55912.2026.11464703, Interspeech.2023-2279, ICCV51070.2023.01442, Interspeech.2026-266, SynData4GenAI.2024-7, Interspeech.2024-322, TMM.2024.3352388, ASRU46091.2019.9004036, ICASSP49357.2023.10096889, Interspeech.2020-3003, 10.1145/3664647.3681221. Ref [3] (arXiv:2107.05604, ACL 2022) is the target's "Lee et al., 2021".
- **Window and counts.** The window is 2024-02, so prior means before 2023-08 and [later] means after 2024-08. The population adds up: 401 + 51 + 218 + 69 + 1 = 740.
- **Language and wording.** There is no Japanese, no model or tool name, and no process disclaimer in the review body. "pattern match" appears only as the fixed tier term, and the `[wiki: …]` labels and `wiki_commit` are generated. The `verification_status` open items are where the skill puts such items.
