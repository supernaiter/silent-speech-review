Evaluator: a language model separate from the writer

# Evaluation: Not Only Vision (ICCV 2025), wiki pid cvf-yuan25-notonlyvision

Sources checked: target main text (wiki `papers/cvf-yuan25-notonlyvision/source/sc_text.txt`, identical to `iccv25-yuan-notonlyvision`), the CVF supplement held with the work files (Supp. Secs. 6-9, Tables 7, 12, 14), USR (arxiv-2411.02256, Sec. 5.2 and Table 5), USR 2.0 (arxiv-2602.19316, Table 4 and LRS3 state-of-the-art table), UASR-LLM (arxiv-2510.22961, Table II), DLLM-VSR (arxiv-2605.28456, Table 1), the published VALLR review (origin/main), the two topic audits, notes.json. All DOIs were checked against Crossref and all arXiv ids against the arXiv API; first-public dates from arXiv v1. No arXiv version of the target exists (title search); the Crossref date is 2025-10-19, so the 2025-04 / 2026-04 window is right.

What holds: every target number in the body matches Tables 1-6 and the supplement; the <!--calc--> values are right (1.89, 0.75, 0.53, 2.62, 0.28/0.37/0.34, 8% and 11% relative). USR 22.3% / 21.5% (LM) at 433 h labelled + 1,326 h unlabelled is confirmed (USR Sec. 5.2, Table 5) and is prior (arXiv 2024-11-04). USR 2.0 (2026-02-22) and UASR-LLM (2025-10-27) are correctly [concurrent]; DLLM-VSR (2026-05-27) is correctly [later]; Llama-SMoP (2025-05-20) is correctly [concurrent]; MoHAVE (2025-02-11), EVA (2024-09-19), Llama-MTSK (2025-03-09) are prior. "Below the best" is the right standing label: at matched hours no prior result beats USR + LM 21.5%, and the target's 22.03% needs test-time side text. The M07 first-demonstration claim survived my counterexample hunt (keyword search across the whole collection for contextual biasing, video titles, topic prompts and similar wording in lip-reading texts: only LCB-net, a cued-speech prompting paper with no utterance side text, and [later] works). The M03 "ahead by design" survives within VSR/AVSR: MoME and Omni-AVSR (the only lip/AVSR texts mentioning LoRA experts) are [concurrent]; Llama-SMoP routes projectors, not LoRA, and is [concurrent]; MoHAVE and EVA have no LLM. Citations: all 18 DOIs/arXiv ids match their titles; venues and years are right.

## Findings

1. **major — the state-of-the-art line for M07 (and the M07/M12 table cells and `short`) is contradicted by the review's own evidence.**
   Text at fault: "**State of the art:** without side text, the best result at the same hours is 21.5%: USR with a language model (2024) [[2]] and [concurrent] USR 2.0 Large without one (2026) [[3]]; with side text the paper is 0.53 points behind<!--calc-->." Also the M07 table cell "[[2]] 21.5% LRS3, language model, no side text", the M12 cell "[[3]] 21.5% LRS3, Large, no language model", and `short` "behind the matched best of 21.5%".
   Evidence: the review itself cites [concurrent] UASR-LLM-L at 21.4% at the same 1,759 h / 433 h with no side text (UASR-LLM Table II: "UASR-LLM-L (Ours) ✓ 21.4", 1759h/433h block), in the Verdict and in the M03 section. So the best result now at the same hours is 21.4%, not 21.5%, and the gap with side text is 0.63 points, not 0.53. The table has two different "state of the art" values (21.5 for M07/M12, 21.4 for M03) for the same task and condition.
   Fix: in the M07 line write "without side text, the best prior result at the same hours is USR with a language model, 21.5% (2024) [[2]]; today [concurrent] UASR-LLM-L reaches 21.4% [[4]] and USR 2.0 Large 21.5% without a language model [[3]]; with side text the paper is 0.53 points behind the prior best and 0.63 behind the best today<!--calc-->." Set the M07 and M12 `sota` cells to "[@zhang2025uasrllm] 21.4% LRS3, 1,759 h / 433 h, no side text" (or keep 21.5 but label it "best prior"). In `short`, replace "behind the matched best of 21.5%" with "behind the best prior 21.5% without side text".

2. **major — "The gain is not word copying" overstates the supplement and drops the authors' own split.**
   Text at fault: "The gain is not word copying: 8.1% of the context's content words occur in the transcripts (Supp. Table 12), and the same context helps text-only hypothesis rewriting by 0.4 points against 1.9 with visual features (Supp. Table 8)."
   Evidence: Supp. Sec. 9.1 says the word accuracy in the context-transcript overlap regions rises from 72% to 81% and "this improvement only contributes 0.7% to the total 1.9% error rate reduction" — so about a third of the gain does come from words shared with the context <!--calc: 0.7/1.9 = 37%-->. All of Table 12 is the early setup (26.6% to 24.7%, Llama 2-7B, vanilla LoRA, frozen encoder), not the 22.03% system. "Beyond direct word matching" is the authors' interpretation (Sec. 9.1), not something the review established. This matters because word leakage from talk descriptions into test transcripts is the main confound for the M07 claim, and the review's own Question 2 asks about it.
   Fix: "Not all of the gain is word copying: in an early Llama 2 setup the context lowers WER from 26.6% to 24.7%, of which the authors attribute 0.7 points to words that also occur in the context (Supp. Sec. 9.1, Table 12); with text-only rewriting the context gives 0.4 points against 1.9 with visual features (Supp. Table 8). Neither test uses the 22.03% system."

3. **minor — VALLR is a prior result and is dismissed without a stated reason.**
   Text at fault: "VALLR's 18.7% (2025) uses 30 labelled hours and another protocol [[10]]."
   Evidence: VALLR arXiv v1 is 2025-03-27, more than six months before 2025-10-19, so it is prior. It reports LRS3 test WER (the same test set and metric) with 30 labelled hours and no unlabelled video (published VALLR review, Verdict). It is not matched in training data, so it does not change "below the best" at matched hours, but it is a lower prior WER with far less lip-reading data, which bears directly on the paper's claim to outperform methods "trained on similar amounts of lip-reading data". "Another protocol" names no difference.
   Fix: "Prior VALLR reaches 18.7% on the same LRS3 test with 30 labelled hours, no unlabelled video and a phoneme-to-text LLM stage [[10]]; it is not matched in data, but it beats 22.03% with less lip-reading data." Add it to `standing.basis` as an unmatched prior.

4. **minor — M03 "ahead by design" does not name the routed-LoRA-expert priors outside lip reading or the undated studies.**
   Text at fault: "None of the 491 routes tokens among LoRA experts or gives visual tokens their own LoRA path inside an LLM (Appendix)."
   Evidence: routed LoRA experts were already used in multimodal LLMs (Octavius, arXiv 2311.02684, 2023-11; LLaVA-MoLE, arXiv 2401.16160, 2024-01) and in speech recognition (SAML, arXiv 2406.19706, 2024-06, mixture of LoRA experts in end-to-end ASR), besides HydraLoRA, which the review credits. 152 studies in the M03 population have unresolved dates and are outside the 491. The part that is specific to Synergy LoRA, the routed experts on top of a vision path, gives 0.75 points on LRS3 only (Table 2 c to e); AVSpeech (Table 6) compares only against vanilla LoRA.
   Fix: add one sentence: "Routed LoRA experts come from text and vision-language LLMs (HydraLoRA [[6]]; Octavius, LLaVA-MoLE) and audio recognition (SAML); new is their use with a vision-only path in a lip-reading LLM." Report the 152 undated studies in the Appendix line and say that the router's own gain is shown once.

5. **minor — the 8.1% figure is given a direction the paper does not state.**
   Text at fault: "8.1% of the context's content words occur in the transcripts".
   Evidence: Supp. Sec. 9.1 / Table 12 give a "CG-GT overlap rate ... w/o stopwords 8.1" without saying whether the denominator is context words or transcript words.
   Fix: "the content-word overlap between context and transcripts is 8.1% (Supp. Table 12)".

6. **minor — a further claim overreach is missed: the paper pairs numbers from different configurations.**
   Text at fault (paper, Sec. 4.3): "both with (22.03%) and without (24.92%) peripheral information".
   Evidence: 22.03% is design (e) and 24.92% is design (b) in Table 2; design (e) without side text gives 25.03%, and design (b) with side text gives 23.64%. The review lists "24.92-25.03%" but does not point out that the paper's with/without pair is not one system.
   Fix: add to "Where the claims outrun the evidence": "The with/without pair in Sec. 4.3 (22.03% and 24.92%) comes from two designs (Table 2 e and b); one system gives 22.03% and 25.03%."

7. **minor — a second misstatement in the target's Sec. 4.3 is missed.**
   Text at fault (paper): "Notably, our model surpasses even those approaches [14, 15, 39] that uses self-training on much more data."
   Evidence: [15] is USR, which Table 1 itself lists at the same 1,759 h / 433 h; the self-training rows of USR Table 5 use 433 + 1,326 h, the same data as the target.
   Fix: fold into the Table 1 bullet: "Sec. 4.3 says USR uses 'much more data'; Table 1 lists it at the same 1,759 and 433 hours."

8. **minor — length is at the cap when the components table is counted.**
   Evidence: Verdict through "Questions for the authors" is 7,064 characters with the generated table and 5,584 without it. If the gate counts the rendered body, it is 64 characters over.
   Fix: none needed if the gate excludes the table; otherwise shorten the M03 state-of-the-art sentence (the DLLM-VSR clause duplicates `standing.today`).

LinkedIn text: consistent with the review (22.03%, 22.3/21.5, 24.92-25.03, 3 earlier side-text designs, 0.28-0.37 points, no wrong-talk test; I found no test with another talk's information in the main text or supplement). Apply finding 1 there if "close to the best result" is kept: add that UASR-LLM-L reaches 21.4% at the same hours today without side text.

Count: 8 findings (2 major, 6 minor).
