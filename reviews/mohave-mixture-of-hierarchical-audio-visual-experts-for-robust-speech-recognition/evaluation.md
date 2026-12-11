Evaluator: a language model separate from the writer

# Evaluation: MoHAVE (arxiv-2502.10447)

Sources checked: target text (v2, wiki) and arXiv v1 PDF (11 Feb 2025; Tables 2-5 have the same values as v2); CMA (arxiv-2407.03563 v3) text, plus its PDF Table 1 colour key read from the character colours; EVA, Llama-SMoP and XLAVS-R entries; later same-group work in the wiki (CAV2vec arxiv-2504.18539, DualHyp arxiv-2510-13281-twoheads, the dissertation arxiv-2512.14083); router-gated fusion arXiv 2508.18734 (later); DOIs checked on Crossref.

## Findings

1. **major. The claim that the CMA comparison mixes babble sets is wrong. The 4.6% CMA value is the MUSAN-babble value, so it matches MoHAVE's protocol.**
   Text at fault: "**The CMA comparison mixes babble sets.** ... Table 3 lists CMA at babble 8.1 and 4.6% beside UniVPM at 9.3 and 5.2%, naming neither babble set. The alone-lead is 0.1 or 0.4 point<!--calc-->, one run each; the combined 4.2% is the safer claim." Also in the Verdict: "and Table 3 does not state which babble set each row uses". The same point appears in verdict.json `position`, in the M12 note in slots.json, in Question 1 and in linkedin.txt ("the comparison table does not say which babble set each row uses").
   Evidence: the caption of CMA Table 1 reads "noise is sampled from the MUSAN dataset, while the results with babble noise from LRS3 are marked green". In the PDF, the coloured cells (CMYK 0,0,1,0.5) in the "Ours noisy" row are 25.8 … 9.3 (babble AVG) and N-WER 4.9 / 6.9. The black cells are 22.7 … 8.1 (babble AVG) and N-WER 4.6 / 6.4. So 4.6% is CMA's MUSAN-babble result and 4.9% is its LRS3-babble result. UniVPM's 9.3 / 5.2 has only one value, printed black, so it is MUSAN too. MoHAVE uses MUSAN babble (Table 2 caption; App. A.2). Its Table 3 therefore compares like with like. The open item in extra.json says the colour key decides this, and the colour key decides it in MoHAVE's favour.
   Fix: delete the "mixes babble sets" bullet and Question 1. Drop "and Table 3 does not state which babble set each row uses" from the Verdict, `position`, `short`, the M12 note and linkedin.txt. State the alone lead as 0.1 point (4.5 against 4.6, both MUSAN babble, one run each). The real caveat can stay: CMA fine-tunes for 60K steps with 0 dB noise always added (CMA Sec. 4.1), while MoHAVE fine-tunes for 120K steps with noise on 25% of samples at SNR ~N(0,5), so the encoder is matched but the recipe is not. In verdict.json `prior_best`, replace "CMA also reports 4.9% for the same encoder" with "4.6% CMA with MUSAN babble (its Table 1, black); 4.9% is its LRS3-babble value, a different test set". The caller asked about "4.2%/4.5% vs CMA 4.6%/4.9%": the 4.9% figure does not belong in the matched comparison.

2. **minor. Standing "today" is correct for the strict protocol, but the review misses a later same-group result on a related, harder protocol.**
   Text at fault: "still unbeaten under that protocol (Appendix)"; `today`: "no later study reports a lower value under this protocol".
   Evidence: no later study in the wiki, and none found on the web (for example arXiv 2508.18734, which uses three noise types and SNRs 10/5/0 with no speech noise), reports N-WER over the four noise types at {−10,…,10} dB with clean video. The claim stands. However, Kim's dissertation (arXiv 2512.14083, Dec 2025, Table 6.3) reports CAV-MoHAVE at 4.0% overall WER on LRS3, and 3.4% with DualHyp + RelPrompt. That setting uses babble, speech, music and natural noise at a random SNR in [−10, 10] dB, plus 50% object occlusion of the video. Table 6.1 of the same work gives MoHAVE 5.0 and CAV-MoHAVE 4.9 N-WER under occluded video.
   Fix: add one clause naming this [later] work as the closest successor on a different protocol (visual occlusion, continuous SNR). Do not count it as a lower result under the same protocol.

3. **minor. The M06 `ahead` cites an internal ablation as a result-based ground.**
   Text at fault: "Verdict: ahead, by design (Appendix) and by a matched 1.2-point gain over plain experts<!--calc-->."
   Evidence: rule (b) requires beating the best prior value on a matched condition. Plain AV-MoE is the authors' own baseline, not prior work. The design ground (a) holds: 0 of 173 prior AVSR decoders use sparse expert layers, EVA (2024-09) and Llama-SMoP (2025-05) are correctly labelled [concurrent], and the web search found no AVSR expert-layer decoder before 2024-08. The result against prior work is 4.5 against CMA's 4.6, a 0.1-point gap with no spread, so (b) is not met.
   Fix: write "ahead, by design (Appendix); the 1.2-point gain over plain experts at equal active parameters shows that the grouping, not the extra capacity, carries the gain."

4. **minor. The 56.1% baseline cell reproduces AV-HuBERT's published numbers.**
   Text at fault: Question "Why is AV-HuBERT Large worse than Base at speech noise -10 dB (11.4% against 8.6%)?" and the "56.1% headline" bullet.
   Evidence: MoHAVE Table 5 gives AV-HuBERT-LARGE speech noise as 11.4 4.6 2.9 2.2 1.8 / 4.6. These values are identical to AV-HuBERT's own published values as cited in CMA Table 1 ("noisy" row, speech block). The Base row has no published counterpart there and looks re-run.
   Fix: in the bullet, add that the Large speech-noise cells equal AV-HuBERT's published values. Rephrase the question as: "Is the AV-HuBERT-Large speech-noise row re-run with your noise files or copied from Shi et al.?"

5. **minor. Length.**
   Text at fault: everything before the Appendix.
   Evidence: 7,217 characters including the rendered 13-components table, or 5,565 without it. The limit is 2,500-7,000.
   Fix: deleting finding 1's bullet and question brings the body under 7,000.

6. **minor. LinkedIn text uses "N-WER" without defining it.**
   Text at fault: "4.2% N-WER combined with CMA".
   Fix: write "4.2% word error averaged over four noise types and five noise levels". Apply finding 1 to the Reservations paragraph.

Checked and correct: every Table 1, 2, 4 and 5 number quoted (5.7/5.7/4.8/4.5/5.6; Base 5.9/5.8; 38.9/39.3/37.4; 41.2; 45.5; 32.2/39.3 GFLOPs → 22%; 5.7→4.5 = 21%; 8.6 → 42%; 3.8 = 2.3 + 1.5); quotes from Sec. 3.2, 5.1, App. B and D.2; the v1 numbers equal v2; prior/concurrent labels (CMA 2024-07 prior, XLAVS-R 2024-03 prior, EVA 2024-09 and Llama-SMoP 2025-05 concurrent); all five DOIs and arXiv ids match their titles, venues and years; no banned words before the Appendix; `short` has no slot codes.

Count: 6 findings (1 major, 5 minor).
