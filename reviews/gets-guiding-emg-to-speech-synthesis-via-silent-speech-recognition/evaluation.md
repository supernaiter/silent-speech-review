Evaluator: a language model separate from the writer

Evaluation of the review of "GETS: Guiding EMG-to-Speech Synthesis via Silent Speech Recognition" (Interspeech 2026, doi:10.21437/Interspeech.2026-1938). Date: 2026-12-11. The target was checked against the wiki source (papers/isca-lee26r_interspeech/source/sc_text.txt; it is the Interspeech article itself, pp. 5414-5418, sha256 8bc55448...). The comparators were checked against the wiki sources for MONA-LISA (arxiv-2403.05583), TAP-ETS (isca-han26f-tapets), the silent-voiced alignment paper (isca-lee26v_interspeech), Diff-ETS (arxiv-2405.08021), Scheck's dissertation (doi-10.26092-elib.5498), and other EMG synthesis papers in the M06 population. DOIs were checked against Crossref.

## Standing check (requested)

No earlier silent-EMG synthesis result below 11.89% WER on the Gaddy test set was found, under Whisper or under any other scorer. I checked the following:
- The EMG synthesis papers in the population. The closest are Gaddy and Klein 2021, SU-ETS, Diff-ETS, Speaking Without Sound (silent 38.91%), Confidence-based self-training (voiced EMG only), Fewer Channels (voiced, 50% or more) and emg2speech (its own corpus, 62%).
- The later and concurrent work from the same group: TAP-ETS reports 19.77% and the silent-voiced alignment paper reports 25.14%.
- Web and arXiv searches through 2026-12 for LLM-based or text-guided EMG-to-speech. They returned only text-output systems: MONA-LISA, the dual-stage Transformer-LLM paper, PhonoBridge, and "Can LLMs understand unvoiced speech".

Every result below 12% on this test set is a text-recognition result. MONA-LISA reports 12.2%, 9.2%, 9.1% and 8.0% on silent EMG. None of these is speech synthesis, and none has been run through a TTS cascade. The "new best" standing holds at publication and holds today. The prior anchor of 25.74% is the target's own Table 1 figure. The review already flags that the source of this figure is not stated.

## Findings

1. **major — M07 provenance of the 8.93% guide WER is misattributed and incomplete.**
   Text at fault: "The paper's 8.93% (§3.3) matches no silent-EMG figure in MONA-LISA, whose other variants score 9.2%, 8.0% and 9.1% (App. A.3); 8.9% is its intracortical Brain-to-Text result."
   Evidence:
   - (a) In MONA-LISA, 8.9% is also the vocal-EMG test WER of MONA without LISA (Table 3, row "MONA 9.1% 7.7% 8.9% 22.2%"). It is not only the Brain-to-Text result.
   - (b) GETS describes its guide as ensembles refined by "GPT-4 [21] LLMs fine-tuned on the LibriSpeech datasets" (§3.3). The configuration MONA-LISA documents that matches this description is its LibriSpeech-fine-tuned ensemble: "we achieve a Test performance of 9.2% on silent EMG" (App. A.3), and "Fine-tuning an ensemble on audio predictions from Librispeech also resulted in <10% WER" (Sec. 5). The review lists 9.2% only as one of several "other variants".
   - (c) MONA-LISA's fine-tuning was done on GPT-3.5-turbo ("the benefit from fine-tuning on GPT-3.5-turbo generalized poorly on silent EMG data", Sec. 5). GPT-4 was used only in prompting. TAP-ETS likewise describes MONA-LISA as "GPT-3.5-based text-level correction" with 12.70% (Sec. 4.2). GETS's "GPT-4 ... fine-tuned" therefore contradicts the cited source. This inconsistency is a finding on the paper, and the review misses it.
   Fix: Rewrite the sentence along these lines: "The closest configuration MONA-LISA documents, its LibriSpeech-fine-tuned ensemble, scores 9.2% on silent EMG (App. A.3), and its fine-tuned LLM is GPT-3.5, not the GPT-4 that §3.3 names; TAP-ETS measured 12.70% for the GPT-3.5 version [3]." Drop the Brain-to-Text aside, or add the vocal-EMG 8.9% next to it. Add a question for the authors about GPT-4 versus GPT-3.5.

2. **major — The M06 population omits two EMG synthesis systems that the target cites, so the denominators "24 of 25" are wrong.**
   Text at fault: "24 of 25 earlier surface-EMG synthesis systems use no text at inference (Appendix)". The Appendix entry is "the target's reference 9 is excluded as date unresolved". The slots carry n = 25 and matched = 24.
   Evidence:
   - (a) SU-ETS (Scheck and Schultz, ICASSP 2023, doi:10.1109/ICASSP49357.2023.10097120, target ref. [5] and a Table 1 baseline at 26.29%) is missing from the candidates and from the population. The inclusion rule says that "EMG systems the target cites are added when absent from the collection".
   - (b) Kanagachalam and Kim, "Uncertainty-aware few-shot learning for silent speech decoding", BSPC 112:108700, doi:10.1016/j.bspc.2025.108700. Crossref records its creation on 2025-09-25, about 12 months before the target's first public date of 2026-09. It is therefore prior, not "date unresolved". It is an EMG-to-speech system scored at 31.4% (DeepSpeech) in the target's Table 1.
   - Both systems use no text at inference, so the verdict does not change. Every count in the Verdict, M06, the Appendix and the slots does change.
   Fix: Add both systems to the population. Restate the counts as "26 of 27 earlier systems use no text at inference; cascade 1; text-guided generator 0". Update slots M06 n = 27 and matched = 26, the component_review tally, and the Appendix breakdown.

3. **minor — The placeholder pids and the "no locator" status are false. All three references have DOIs.**
   Text at fault: the audit pids "cited-target-ref6-ullah-kim-bigcomp2024", "cited-target-ref10-ullah-kim-tim2024" and "cited-target-ref9-kanagachalam-kim-bspc2026", each with "no locator found". Also the Appendix phrase "two cited by the target as its references 6 and 10 with no source text", and extra.json verification_status.no_locator: "carry no DOI or arXiv id".
   Evidence: Crossref gives:
   - 10.1109/BigComp60711.2024.00041: "An Optimized EMG Encoder to Minimize Soft Speech Loss for Speech to EMG Conversions", BigComp 2024, pp. 215-218.
   - 10.1109/TIM.2024.3449948: "Multiaccent EMG-to-Speech Optimized Transduction With PerFL and MAML Adaptations", IEEE TIM 73, 2024, pp. 1-17.
   - 10.1016/j.bspc.2025.108700, as in finding 2.
   Separately, the audit candidate doi-10.1109-embc53108.2024.10781707 is labelled "(EMG-Vox, EMBC 2024)". That DOI resolves to Scheck et al., "Cross-Speaker Training and Adaptation for Electromyography-to-Speech Conversion", EMBC 2024.
   Fix: Replace the three placeholders with doi-style pids. Correct the EMBC label. Rewrite verification_status.no_locator to say that these three systems have no source text in the collection, and drop "no DOI".

4. **minor — The cascade exception is described too thinly. Bu et al. already combined recognized text with an EMG-derived prosodic cue.**
   Text at fault: "The exception cascaded EMG phoneme recognition into a synthesiser [7], [8]." Also the Appendix design label "recognition-then-synthesis cascade".
   Evidence: Scheck's dissertation, Sec. 3.1.1: "Speech synthesis occurred via a TTS system, however, the synthesis loudness was modulated via EMG-based force estimates". It adds: "In following work, Tsuji et al. (2008) evaluated the system on a laryngectomized patient". This is a 2005 precedent for fusing recognizer text with EMG-derived energy, which is GETS's own "synergistic fusion" claim (§1, §5.2.2). The M06 design verdict is unaffected, because no prior steers an EMG-conditioned generator. The contrast between GETS and TTS should still name this precedent. Tsuji et al. 2008, and the Lam et al. 2005 and 2006 sEMG-to-speech systems the dissertation cites, are also missing from the population.
   Fix: Write "The exception cascaded EMG phoneme recognition into a TTS synthesiser whose loudness followed EMG force estimates [7], [8]." In the claims section, add that the energy-from-EMG and text-from-recognizer split was prior art in 2005. Consider Tsuji 2008 and Lam 2005/2006 for the population.

5. **minor — "The same recognizer's text" overstates the match with TAP-ETS.**
   Text at fault: "the [concurrent] TAP-ETS [3] reaches 19.77% with the same recognizer's text" (Verdict and standing.today). Also "feeds the same text as time-aligned phonemes" (M06) and "TAP-ETS measured 12.70% for the same recognizer" (M07).
   Evidence: TAP-ETS reports MONA-LISA "coupled with GPT-3.5-based text-level correction (achieving a recognition WER of 12.70%)" (Sec. 4.2). GETS reports GPT-4 refinement and 8.93% (§3.3). The two guide texts differ by 3.77 WER points<!--calc-->, so they are not the same text. The comparison of 19.77% with 11.89% mixes guide quality with injection method.
   Fix: Write "with MONA-LISA text from a GPT-3.5 correction step that scores 12.70% as text, against 8.93% for the GETS guide".

6. **minor — M07 verdict and table cells are inconsistent.**
   Text at fault: the M07 row reads "No language model at inference" next to the verdict "standard". The SOTA cell reads "12.2% text WER, silent EMG, validation-selected [5]".
   Evidence: `standard` means matching the usual approach. The usual approach cell states the opposite of GETS's choice, and the prose instead justifies the verdict as "adopts MONA-LISA ... as is". The 12.2% figure is also not the best silent-EMG text result on this test set. MONA-LISA reports 8.0% for fine-tuned ensemble (b) (Sec. 5; App. A.3, Table 6), although that system was not chosen on validation.
   Fix: State the usual approach for the guide-text step as recognizer output with LLM correction, taken from MONA-LISA, or say explicitly that the slot is taken over unchanged and that this is why it is standard. In the SOTA cell, give "12.2% validation-selected; 8.0% best reported test variant [5]".

7. **minor — The test condition of Diff-ETS's 32.1% is taken from GETS, not from Diff-ETS.**
   Text at fault: "diffusion with no text input reached 32.1% in 2024 [6]", and "beside Diff-ETS".
   Evidence: Diff-ETS Table I gives 32.1% WER with Whisper "medium.en" next to a GT row of 2.9% WER and LSD/FAD columns. Its text never says that the test utterances are silent, and the GT row and spectral distances point to time-aligned voiced audio. The silent label comes from GETS's Table 1.
   Fix: Write "32.1% as listed in the GETS Table 1 [1], [6]", or qualify that Diff-ETS does not state the articulation mode of its test set.

8. **minor — The DeepSpeech half of the standing is missing, and so is an overclaim the authors make there.**
   Text at fault: the claims section has no entry for "Across both evaluation metrics, our method consistently outperforms existing models by a significant margin, often reducing the WER by more than half" (§5.1).
   Evidence: Under DeepSpeech, GETS scores 21.32% against 31.4% for Kanagachalam and Kim (prior, see finding 2) in Table 1. That is a 32% relative reduction<!--calc-->, not more than half. Under Whisper the reduction is 54%<!--calc-->.
   Fix: Add one bullet to "Where the claims outrun the evidence" with both reductions.

9. **minor — "A frozen recognizer" is ambiguous in M06.**
   Text at fault: "a gradient from a frozen recognizer that pulls its EMG-conditioned DiffWave output toward the predicted text (§3.2)".
   Evidence: The gradient comes from a frozen audio-only AVEC ASR fine-tuned on Gaddy training audio (§3.3). It does not come from the silent-speech recognizer, which the review elsewhere calls "the recognizer".
   Fix: Write "a gradient from a frozen audio speech recognizer (fine-tuned on the corpus's training audio, §3.3)".

10. **minor — The seed spread is borrowed from non-diffusion models.**
   Text at fault: "is over ten times the seed spread of about 1% the first author reports on this test set in a [concurrent] paper [9]".
   Evidence: The "approximately 1%" in [9] is measured over 10 seeds of the silent-voiced alignment models and the Gaddy and SU-ETS baselines (Sec. 4.2, 5.1). GETS adds stochastic diffusion sampling and guidance. The conclusion holds given the size of the lead, but the spread belongs to other models.
   Fix: Write "the about 1% seed spread reported for non-diffusion models on this test set [9]".

## Other checks (no finding)
- The arithmetic is correct. 25.74 − 11.89 = 13.85 and 11.89 − 8.93 = 2.96, and both are marked as the review's own calculation.
- The quotes match the paper: "conventional text-to-speech mapping" (§1), "the necessity of raw EMG signal conditioning" (§5.3), "high-fidelity, naturalistic" (Abstract), the values in Tables 2, 3 and 4, and "do not generalize well from ensemble-to-ensemble" (MONA-LISA App. A.3).
- The ω1 = 0 point is correct: with ω1 = 0, Eq. 5 reduces to the conditional prediction.
- The M06 `ahead` verdict holds by design for EMG. LipVoicer is credited as the cross-signal source. No prior EMG system steers an EMG-conditioned generator with recognizer text: the dissertation's mention of Guided-TTS is a reference only, and the cascade is a different design. The verdict also holds by result against the prior synthesis best. A recognize-then-TTS cascade on MONA-LISA text would be the natural matched baseline, but it was never published, so it removes no prior credit. The review already demands this baseline.
- The chronology labels are correct. TAP-ETS and [9] are concurrent (both 2026-09-27). The dissertation (2026-01), Diff-ETS (2024-05), MONA-LISA (2024-03) and LipVoicer (2023-06) are prior.
- Every DOI and arXiv id in the references matches its title. The dissertation DOI resolves to the Bremen repository.
- Format: the body is about 6,570 characters. There are no banned words before the Appendix. `short` has no slot codes. There is no M12 section.

Count: 10 findings (2 major, 8 minor).
