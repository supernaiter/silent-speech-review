Evaluator: a language model separate from the writer

Date: 2026-12-11. Review evaluated: mitigating-attention-sinks-and-massive-activations-in-audio-visual-speech-recognition-with-llms.md, verdict.json, slots.json, <slug>.json, audit, claims.md, notes.json, plan.json, linkedin.txt.
Sources checked: target text arxiv-2510-22603-atsink (v1) and arxiv-2510.22603 (v3); Llama-MTSK arxiv-2503.06362 (v2 in the collection, and v1 from arXiv for the Whisper-medium/Llama 3.1-8B table); MoME arxiv-2510.04136 Tables 1 and 6; Omni-AVSR arxiv-2511.07253 Table I; USR 2.0 arxiv-2602.19316; Llama-AVSR arxiv-2409.12319 Sec. II; Personalized Lip Reading arxiv-2409.00986; arXiv submission histories; DOI records for all ten DOIs.

What holds: every Table 1/2 number of the target (2.62/2.61 ... 45.19/34.08, 4.15/4.08/3.72, 12.92/12.81/11.50) is correct; the standing values 6.4% (Llama-MTSK SS, LRS2 (16,5), Whisper Small, Table I), 2.9% (Llama-MTSK SS, Whisper medium + Llama 3.1-8B, Table IV; already in v1 as Table 5, so prior) and 2.2% (MoME Table 6) are correct; Omni-AVSR 29.5% (Llama-AVSR, LRS3 VSR rate 5, Llama 3.2-1B) is correct; own arithmetic (11%, 10%, 25%, 15.69 points) is correct; chronology labels are correct (MTSK, MMS-LLaMA, Zero-AVSR, VALLR prior; Llama-SMoP 2025-05, MoME 2025-10, Omni-AVSR 2025-11, USR 2.0 2026-02 concurrent); all ten DOIs resolve to the stated titles, venues and years; body 6,667 characters; no banned or pipeline words before the Appendix; `short` has no slot codes. The `ahead` for M03 survives the counterexample hunt: no prior LLM-decoder VSR/AVSR system found with a loss on LLM hidden states or attention.

## Findings

1. **Major — the prior population of LLM-decoder recognisers misses one study, so "seven" is wrong everywhere.**
   Text at fault: "none of the seven earlier LLM-decoder VSR/AVSR recognisers has a loss on LLM hidden states (Appendix)" (Verdict); "in all seven earlier LLM-decoder VSR/AVSR recognisers" (M03); "none of the seven earlier LLM-decoder recognisers reports a spread over runs" (M12); table cells "(7)" and "7 of 7"; Appendix "23 prior studies name an LLM ... 7 LLM-decoder recognisers"; linkedin.txt "None of the seven earlier ...".
   Evidence: Personalized Lip Reading (Yeo et al., arXiv:2409.00986, Sep 2024; collection record arxiv-2409.00986) is an LLM-decoder sentence-level VSR system: "an LLM as a decoder for predicting the sentence by taking visual features", trained with "the cross entropy loss L = CE(ŷi, yi)" on both the visual encoder and input prompts (method section). It is in the audit's candidate list with an empty year, so it fell into "date unresolved" although its arXiv id dates it to 2024-09 (prior). The writer lessons require candidates with an empty index year to be dated. It names an LLM in its main text but is absent from the 23 labelled studies.
   Fix: add it as a prior LLM-decoder recogniser (cross-entropy only; no hidden-state loss; no run spread), change 7 to 8 and 23 to 24 in Verdict, M03, M12, table (`matched` 8), Appendix, extra/JSON tallies and linkedin.txt; recheck the other empty-year candidates with arXiv ids (I found no further LLM-decoder recogniser among them). Verdicts are unchanged (8 of 8 still lack the design).

2. **Minor — MoME Whisper-small value is not the best one at that condition.**
   Text: "and 4.3% with Whisper-small and Llama 3.2-3B (Table 1)".
   Evidence: MoME Table 1, LRS2 (16,5): MoME-23/4-MHSA 4.3, MoME-23/4-LAYER 4.2.
   Fix: "and 4.2% with Whisper-small and Llama 3.2-3B (Table 1)" (add the LAYER row to notes.json).

3. **Minor — "softens" misdescribes the v3 change.**
   Text: "The v3 text itself softens the mechanism to 'potentially contributing to degraded performance' (Sec. 3.1, v3)."
   Evidence: v3 adds that hedged sentence in Sec. 3.1 but keeps, unchanged, "These results demonstrate that intermediate attention sinks are detrimental to model robustness under compression" in Sec. 5.1.
   Fix: "v3 adds a hedged mechanism, 'potentially contributing to degraded performance' (Sec. 3.1), yet keeps 'demonstrate ... detrimental' in Sec. 5.1."

4. **Minor — the analysis is not shown for one model only.**
   Text: "The analysis is shown for one model, Llama-AVSR (16,5) at layer 5 (Figs. 1d, 3b)".
   Evidence: Fig. 1(a–c) shows attention-sink maps for ASR (32), VSR (5) and AVSR (16,5); only the massive-activation, origin, cosine and rotation analyses (Figs. 1d, 2, 3, 4) are restricted to Llama-AVSR (16,5).
   Fix: "Attention maps cover three settings (Fig. 1a–c), but the massive-activation, cosine and rotation analyses that carry the causal account are shown only for Llama-AVSR (16,5) (Figs. 1d, 2–4)".

5. **Minor — the overreaching claim is quoted in part and the authors' own restriction is not credited where it is used.**
   Text: "do not support 'improves WER across ASR, VSR, and AVSR' (Sec. 1)" (Verdict and M12).
   Evidence: the full sentence is "...incurs no inference-time cost, and improves WER across ASR, VSR, and AVSR, even under high compression." The abstract says "improves word error rate (WER) under high audio-visual feature downsampling while remaining stable at lower downsampling rates", and contribution (3) says "improving WER at high compression rates". The M12 section credits Sec. 5.1 but the Verdict does not.
   Fix: quote the sentence in full and add that the abstract and contribution (3) limit the gain to high compression; the overreach is the Sec. 1 and Sec. 6 wording ("consistent WER improvements").

6. **Minor — the standing hides an inference the review's own notes support.**
   Text: "and the paper does not state its Whisper size" (Verdict; verdict.json `basis`).
   Evidence: Sec. 5: "All our experiments follow the training details and the code provided in [8]"; [8] uses Whisper-medium (notes p2). The target's own base at (16,5), 4.15%, is far from the Whisper-small Llama-AVSR value 8.1% (MTSK Table I) and close to Whisper-medium values (3.3% with Llama 3.1-8B, MTSK Table IV; 4.6% with Llama 3.2-1B, Omni-AVSR Table I). linkedin.txt already says "6.4% with a smaller audio encoder", which contradicts "does not state".
   Fix: keep "does not state", add as an inference with <!--calc-->: "following [8] implies Whisper medium, so the nearest prior is 2.9% with an 8B LLM; 6.4% uses a smaller encoder". Make linkedin.txt say the same thing.

7. **Minor — chronology boundary is coarser than ±6 months.**
   Text: "prior before 2025-04, [concurrent] 2025-04 to 2026-04" (Appendix, plan.json, extra.json).
   Evidence: first public 26 Oct 2025, so the window opens on 26 Apr 2025; studies first public 1–25 Apr 2025 are prior, not concurrent.
   Fix: state the window by day (26 Apr 2025 to 26 Apr 2026) and re-label any April 2025 study affected.

8. **Minor — "free fix" is wrong for ACT.**
   Text: "a free fix against a retrained, tuned model."
   Evidence: the target says ACT "adjusts attention during inference but adds overhead" (Sec. 1).
   Fix: "a training-free fix (with inference overhead, Sec. 1) against a retrained, tuned model".

9. **Minor — an inference stated as a fact.**
   Text: "Gains of 0.01 points on ASR at rate 4 and 0.04 and 0.02 on AVSR at (1,1) and (4,2) (Table 1) are what such a selection yields with no effect<!--calc-->".
   Evidence: no run spread is known for this setup; the claim is a plausibility argument, not a measured null.
   Fix: "are within what picking the best of three trained models could yield with no effect at all<!--calc-->".

10. **Minor — linkedin.txt against the review.**
   Text: "None of the seven earlier LLM-based lip-reading or AVSR recognisers ..."; "the same group reported 6.4% with a smaller audio encoder"; "gains of 0.01 to 0.04 points at low compression show nothing".
   Evidence: count error (finding 1); the encoder claim is not in the review (finding 6); "show nothing" is stronger than the review's "do not support".
   Fix: "eight"; align the encoder sentence with the revised Verdict; "are too small to count as evidence". Otherwise the numbers (3.72, 6.4, 2.9, 11.11, 45.19, 29.5) and attributions match the review and sources.

Count: 10 findings (1 major, 9 minor).
