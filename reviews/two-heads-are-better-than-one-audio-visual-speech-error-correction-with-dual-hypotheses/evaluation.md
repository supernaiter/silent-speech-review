Evaluator: a language model separate from the writer

Evaluation of the review of Kim et al., "Two Heads Are Better Than One: Audio-Visual Speech Error Correction with Dual Hypotheses" (wiki pid arxiv-2510-13281-twoheads), 2026-12-11.
Checked against: target v1 text (wiki source, sha256 b71255a9...), Findings/v2 PDF (aclanthology.org/2026.findings-acl.26, Table 3a ROVER 22.0 and "RelPrompt (ours, w/o DualHyp)" A 24.5 confirmed), dissertation arXiv:2512.14083 (Sec. 6.2.2, Tables 6.2 and 6.3), UADF arXiv:2402.05457, both audits, notes.json, slots.json, verdict.json, linkedin.txt. Crossref checked for all five DOIs, and the arXiv API for six arXiv ids. All titles match. The first-public dates are: target 2025-10-15, dissertation 2025-12-16 ([concurrent], correct), CAV2vec 2025-01-23 (prior, correct), AVGER 2025-01-03, UADF 2024-02-08 and LISA 2024-03-02 (all prior, correct). check_review.py gives 0 FAIL, 0 WARN and body chars 6,948.

## Findings

1. **major. The gain from composing two lists on a strong head is credited wrongly.** Text (M07 section): "As the authors note (Limitations), accuracy is bounded by the recognisers: on a strong LRS3 head composition adds 15% [2]."
   Evidence: dissertation Table 6.3 compares DualHyp + RelPrompt (3.4) with CAV-MoHAVE alone (4.0); that is the −15.0% figure. The same table has a single-stream GER row on the same head: LRS3 3.7, and LRS2 Table 6.2 9.0. So composing the lists, as opposed to LLM correction as such, adds 3.7 → 3.4 (about 8%) on LRS3 and 9.0 → 7.9 (about 12%) on LRS2<!--calc-->. On LRS2, most of the LLM gain over the strong head (13.6 → 9.0, about 34%) comes from ordinary one-list GER. This is the most direct matched test of the paper's central claim, and it qualifies the review's "The gain belongs to the second stream". With a weak, zero-shot ASR head (Whisper), the second list carries the gain. With a robust audio-visual head, one-list correction carries most of it. notes.json has no entry for the GER rows of Tables 6.2 and 6.3.
   Fix: add notes entries for "GER AV 14.3 7.0 7.8 6.9 9.0(−33.8%)" (Table 6.2) and "GER AV 6.7 2.2 3.0 2.8 3.7(−7.5%)" (Table 6.3). Rewrite the sentence as: "on a robust end-to-end AVSR head, one-list LLM correction already cuts WER from 13.6% to 9.0% on LRS2, and composing the lists adds 9.0% to 7.9% (3.7% to 3.4% on LRS3) [2]<!--calc-->". Then limit "The gain belongs to the second stream" to the zero-shot Whisper setting.

2. **minor. The state-of-the-art comparison does not name the LLM on either side.** Text: "State of the art: 7.9% WER on LRS2 under the Table 3a protocol, DualHyp with reliability prompts on an end-to-end CAV-MoHAVE head, 2025 [concurrent] [2], against 13.2% here". The Verdict also has "the same framework on an end-to-end robust AVSR head".
   Evidence: the dissertation runs this with Llama-3.2-3B (Sec. 6.2.2: "we use Llama-3.2-3B in this case"). The target's 13.2% uses TinyLlama. With Llama-3.2-3B, the target scores 12.3% (Sec. 5.3, notes t31). verdict.json and the M07 audit record Llama-3.2-3B, but the text does not.
   Fix: "…with Llama-3.2-3B, against 12.3% here with the same LLM (13.2% with TinyLlama)". In the Verdict, add "with a larger LLM".

3. **minor. "Label-matched" is wrong.** Verdict: "against the label-matched audio-only corrector WER falls from 24.6% to 14.2%". M07: "With the same LLM and labels, the audio-only corrector reaches 24.6%".
   Evidence: App. B.3 (notes t17) says GER was trained only on audio with SNR ≥ 0 dB. The two sides have the same LLM and transcripts but different training data. The review discloses this later, in "claims outrun", but the Verdict sentence implies the two sides were matched. This is the writer-checklist item on label-matched baselines.
   Fix: "against the audio-only corrector with the same LLM (trained on SNR ≥ 0 dB audio only, App. B.3), WER falls from 24.6% to 14.2%".

4. **minor. UADF is described wrongly.** Text: "each from the N-best list of one recogniser with acoustic, lip or audio-visual features added in embedding space [3], [4], [5]".
   Evidence: UADF (arXiv:2402.05457, Sec. 3, Abstract) fuses the LLM's and the acoustic model's token distributions step by step at decision level ("late fusion solution termed Uncertainty-Aware Dynamic Fusion"). That is not fusion in embedding space. Its AVSR experiment late-fuses AV-HuBERT with a separate lip-reading model (notes p6). That is the closest earlier use of a separate VSR model next to an LLM, and the text should name it as such.
   Fix: "…with acoustic or visual information added in embedding space (LipGER, AVGER) or by token-level late fusion (UADF, whose AVSR experiment late-fuses a separate lip-reading model at token level, without LLM-read hypotheses)".

5. **minor. RobustGER, the closest earlier way to give an LLM a noise estimate, is not discussed.** Text (M06): "none of them passes it to an LLM as text (Appendix)".
   Evidence: RobustGER (Hu et al., ICLR 2024, arXiv:2401.10446) is in the target's own Table 3a, at 24.5%. It is the best audio-only corrector there, slightly better than GER's 24.6%. It conditions the LLM on a language-space noise embedding taken from the N-best list. It is audio-only, so it falls outside the AVSR population, but it is the closest earlier design for "an estimate of input degradation passed to the LLM". The M06 verdict (standard) does not change.
   Fix: add one sentence to M06 naming RobustGER as the audio-only precedent, which conditions on one utterance-level noise embedding and not on per-segment, per-stream reliability. Add it to refs.

6. **minor. The "usual approach" cells name minority designs.** Text: table cells "LLM corrects one N-best list (3 of 237) (3)" and "Reliability weighting inside the recogniser (12 of 237) (12)".
   Evidence: (a) The audit labels show that the usual approach among the 237 earlier AVSR studies is no LLM second pass (234 of 237) and no reliability estimate (217 of 237). The cells name designs found in 3 and 12 studies. (b) The count is printed twice, "(3 of 237) (3)".
   Fix: put "No LLM second pass (234 of 237); LLM correction of one list in 3" and "No time-resolved reliability estimate (217 of 237); 12 weight fusion by it" in `field`. Drop the denominator from `field`, or leave `n`/`matched` to render it, so the count does not print twice.

7. **minor. The M06 Appendix numbers do not add up to the audit labels.** Text: "All 21 prior keyword matches were read at the matching passage: 12 use-time reliability estimates, 7 mentions or fixed weights, 2 non-decoders".
   Evidence: in the M06 audit, `design_labels_by_bin.prior` has 10 + 1 + 1 = 12 use-time studies and 8 in the "related work, fixed or oracle weights, or false keyword match" label. The other 217 are labelled "no reliability estimate". That makes 237, which leaves no room for 2 non-decoders inside the 237. The Appendix's 7 does not match the audit's 8.
   Fix: give the split the audit holds (12 / 8 / 0, with non-decoders already excluded before the 237), or correct the audit labels so the two agree.

8. **minor. The recall check behind the M07 absence claim has low recall, and it is presented as support.** Text (Appendix): "Recall check over the whole collection: an LLM-near-N-best phrase search returned the target, its dissertation version and one unrelated VSR paper; LISA [8] is found through its own wording and read."
   Evidence: in `recall_check`, the phrase missed LISA, LipGER, UADF and AVGER, which are all known LLM-over-hypotheses systems. The absence claim behind M07 "ahead" therefore rests on the population labels and on known-item recall, not on this phrase. Both audits have an empty `recall_sample`, and `fulltext_pattern` is null. "Found through its own wording" also reads as a note on how the search was done.
   Fix: drop the phrase-search sentence, or report it as "0 of 4 known LLM-over-hypotheses systems matched". Base the absence on the 237 design labels and the 3-of-3 known-item recall. Remove "found through its own wording".

9. **minor. "Three discrete tokens" is unclear.** Text (M06): "RelPrompt sends three discrete tokens per 0.4 s segment".
   Evidence: Sec. 4.1 (notes t14): each segment gets one label, m_i ∈ {Clean, Noisy, Mixed}, for each stream.
   Fix: "one of three reliability tokens (Clean, Noisy, Mixed) per 0.4 s segment for each stream".

10. **minor. The standing rests on baselines the authors ran themselves, and the Verdict text does not say so.** Text: "a new best among LLM error correctors run under that protocol, against 23.3% for GER on Auto-AVSR hypotheses and 24.7% for LipGER".
   Evidence: there is no earlier published result under the Table 3a protocol. Both comparators were reimplemented by the authors (Table 3a footnote †; App. B.3). verdict.json `prior_best` says so, but the Verdict sentence does not. LipGER (24.7) is also not the best of the reimplemented LLM correctors: RobustGER reaches 24.5.
   Fix: "…against 23.3% for the strongest baseline the authors reimplemented (GER on Auto-AVSR hypotheses, Table 3a)". Drop LipGER from the standing sentence, or name RobustGER at 24.5%.

11. **minor. linkedin.txt carries finding 1 and drops the LLM change from finding 2.** Text: "Put DualHyp on top of that model and LRS2 falls to 7.9%."
   Evidence: that result uses Llama-3.2-3B, and one-list GER on the same model already reaches 9.0% (dissertation Table 6.2). Everything else in the post matches the review and the sources: 24.6% → 14.2% → 13.2%; 13.6% and 4.0% against 13.2% and 10.5%; 57.7% against zero-shot Whisper; "beats Whisper in three of eight languages" (Table 13: Es, It and Pt better; Ar, De, El, Fr and Ru worse).
   Fix: "Put DualHyp, with a larger LLM, on top of that model and LRS2 falls to 7.9%; plain one-list correction on the same model already gives 9.0%."

## Checked without finding
- Numbers checked against the source: 13.2, 14.2, 24.6, 24.7, 23.3, 25.8, 11.3, 23.9, 11.9, 12.9 → 12.3, 11.5 → 9.9, 10.5, 22.6, 13.6, 7.9, 4.0, 3.4. The calculations are right: 42% = (24.6−14.2)/24.6; 52.7% = (23.9−11.3)/23.9; about 35% = (22.0−14.2)/22.0; 11.5 points = 24.7−13.2; 2.6× = 10.5/4.0.
- v2 adds ROVER at 22.0% and RelPrompt on the audio stream alone at 24.5%. Both are confirmed in the Findings PDF.
- MuAViC: Sec. 5.4 claims wins in three of four languages. Table 13 shows DualHyp worse than Whisper in 5 of 8 languages. Both are correct.
- M07 `ahead`: the three earlier AVSR LLM correctors were read, and each reads hypotheses from one recogniser. LISA composes hypotheses from same-modality recognisers. The review gives the cross-modality distinction as its reason for the narrower boundary. On the matched protocol, the gain over the best reimplemented prior (about 10 points) is far larger than any plausible run spread. I found no earlier LLM composition of separate audio and visual hypotheses.
- Format: English only. No pipeline words appear before the Appendix. `short` has no slot codes. There is no M12 section. The state-of-the-art cells are filled only for M06 and M07, on the same protocol.
- Bibliographic data: all five DOIs and six arXiv ids match their titles, venues and years. The ACL Findings pages (544–564) could be added.

11 findings: 1 major, 10 minor.
