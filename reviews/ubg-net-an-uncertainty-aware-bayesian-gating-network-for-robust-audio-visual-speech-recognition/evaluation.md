Evaluator: a language model separate from the writer

# Evaluation: UBG-Net (arXiv:2607.06892), review in this work dir

Sources checked: target v1 PDF and text (wiki `arxiv-2607-06892-ubgnet`, sha256 84550927…, arXiv v1 first public 2026-07-08). The PDF was rendered to check Table 1 and Fig. 2. Also checked: the baseline paper (arxiv-2506.02178 v1, Tables 1-2), Liu 2019, Yu/Zeiler/Kolossa 2022 (pmc-9370936-reliability-avsr), NPU-ASLP 2023, USTC MCoRec 2026, the M06 audits, notes.json, slots.json, verdict.json, extra.json and linkedin.txt. Every DOI and arXiv id was checked against Crossref and the arXiv API.

## Checks the caller asked for

**(2) Table 1, clean values in the ∞-SNR column: the writer is right.** Word boxes in the PDF put 2.1, 4.0, 4.2 and 2.2 at x ≈ 246.6–257.8, directly under "∞" (x 247.6–256.8). The Avg column (x ≈ 270–285) holds one value per model (4.1, 33.8, 32.8, 3.9), printed on the Int. = 1 row and spanning the model's block. The rendered image confirms this. The baseline paper's Table 1 has the same layout. notes.json entries t-series ("infinity-SNR column (PDF layout)", "Avg is one value per model") are correct. The review's "better in 6 of 9 cells, level in 1, worse in 2" is right under this layout: clean is 2.1 vs 2.2 (worse), Int 2 at 10 dB is 2.8 vs 3.0 (worse), Int 2 at 5 dB is 3.2 vs 3.2 (level), and the other six cells are better. No finding.

**(1) M06 "ahead on result": not justified as worded.** See findings 1 and 2.

## Findings

1. **Major. The gate gets "ahead on result", but the paper's own Fig. 2 puts the deterministic UBG-Net at baseline level.**
   - Text at fault (M06 Processing): "Verdict: ahead on result in all three segmentations and the LRS2 average; the attribution to uncertainty is not shown." The M06 Decoding section adds: "the same-model comparison (K = 0 against K = 5, Fig. 2) is only plotted." The Verdict says "as a system this is ahead".
   - Evidence, Fig. 2 values at K = 0 (deterministic beam search with the trained gate and DoRA adapters), read off the rendered figure: ASD ≈ 22.7–22.8, Fix ≈ 39.1, Gold ≈ 18.1. The baseline is 22.6 / 39.2 / 18.2 (Table 2). So without sampling, UBG-Net is level with the baseline, slightly worse on ASD. At K = 1 (one stochastic sample) the values are ≈ 22.6 / 38.3 / 17.9. The whole AVCocktail gain appears only as K grows to 5. The gain therefore goes with five-pass stochastic decoding plus voting, not with the fusion gate under matched decoding.
   - Rule (b) needs a margin "by more than the run spread known for that benchmark". The review states no spread. The paper's ten runs are decoding repeats of one trained model ("Due to the stochastic nature of our inference strategy…", footnote 3), not training repeats, and they come with no spread. The ASD margin is 0.7 points.
   - The LRS2 part of the claim is an average gap of 0.2 points, with 2 of 9 cells worse. AVCocktail has only one prior system on it.
   - Counterexamples to a design-based (a) for the gate: Liu 2019 (Bayesian posterior over an AV gate) [3]; Papandreou 2009 (feature-uncertainty-driven fusion) [4]; Yu, Zeiler, Kolossa 2022 (see finding 2); UADF 2024 [5]. The only design novelty left is the narrow combination: learned per-frame feature variance fed into a Bayesian gate.
   - Fix: keep a single M06 `ahead`, but base it explicitly on (b) for the whole package (gate plus five-sample voting) at the system level. State the 0.7 / 3.1 / 0.8-point margins and that no training-run spread exists. Add the Fig. 2 reading with values, e.g. "Decoded once (K = 0, Fig. 2), UBG-Net is at about 22.7%, 39.1% and 18.1%, level with the baseline; the gain appears only with sampled decoding." Change the Processing section's closing verdict from "ahead on result" to: the gate is not shown to carry the gain, and as a design it extends Liu 2019 [3] with learned feature variance. Make the same change in the Verdict sentence ("as a system this is ahead"), in slots.json M06 `note`, and in linkedin.txt. Strike "is only plotted" in the Decoding section, since the plot is readable and decides the question. Fix the Questions too: the useful question is now whether K = 0 applied to the baseline-plus-adapters model gives the same numbers.

2. **Major. The usual-approach count calls 53 undecided reliability-weight studies "no uncertainty estimate" and misses a direct prior.**
   - Text at fault: "226 of 231 earlier AVSR decoders fuse the two streams deterministically, with no uncertainty estimate" (M06 Processing), and the table cell "Deterministic fusion, no uncertainty estimate, of 231 (226)".
   - Evidence: the Appendix itself says "reliability or dynamic stream weights (53 mentions) and gated fusion (19 mentions) counted, not decided". audit `usual_approach.note` gives "226 = 231 minus the 5 uncertainty-driven designs". So the 53 were never classified but are counted as having no uncertainty estimate.
   - At least one of them is a counterexample. Yu, Zeiler, Kolossa, "Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition", Sensors 22:5501 (2022) is in the population as candidate `doi-10.3390-s22155501` / `pmc-9370936-reliability-avsr`. Its text says: "To obtain the model uncertainty information, a number of model-based measures are extracted, i.e., entropy, dispersion, …". These per-frame measures, together with signal-quality measures (DeepXi frame-wise SNR and others), feed a learned network that sets dynamic stream weights. That is learned fusion weighting driven by per-frame uncertainty and signal quality, which is the idea UBG-Net presents as new ("signal-level aleatoric uncertainty serves as a contextual cue"). Abdelaziz & Kolossa 2014 (`isca-abdelaziz14-streamw`, MLP-estimated dynamic stream weights from reliability measures) belongs to the same line. The audit excludes it only for its "uncertainty wording in the reference list".
   - Fix: decide the 53 reliability-weight studies, or at least those with learned weights from posterior-entropy or SNR measures. Report the usual approach as "deterministic fusion, or stream weights from reliability measures" with the decided split. Add Yu et al. 2022 as a read deciding prior and cite it in M06 Processing and the Verdict sentence on uncited precedents. The narrow absence claim, "none … feeds learned feature variance into a gate", can stay, because Yu 2022 uses hand-defined measures, not learned feature variance.

3. **Minor. The silent-face share is attached to the wrong denominator.**
   - Text at fault: "silent faces, 53.7% of fixed-chunk time (§3.1)".
   - Evidence: §3.1 says the dataset has "up to 53.7% silent face segments". That is not a share of fixed-chunk time.
   - Fix: "… no gate statistic on silent faces, up to 53.7% of AVCocktail segments (§3.1)".

4. **Minor. The baseline row is the published one, not a re-evaluated Stage-1 model.**
   - Text at fault: "Training data are matched (Stage 1 repeats the baseline protocol, §3.2)".
   - Evidence: the Baseline rows in Tables 1-2 match [2] to the decimal (22.6/39.2/18.2; LRS2 2.1, 6.4 3.5 3.4 2.8, 9.0 4.4 3.2 2.8, Avg 4.1). The authors' own Stage-1 checkpoint is never scored, so reproduction variance is unknown. That bears on the 0.7-point margin in finding 1.
   - Fix: add one clause: "the baseline numbers are copied from [2]; the Stage-1 re-run is not scored".

5. **Minor. LRS2 standing leaves out the clean condition, where earlier systems are better.**
   - Text at fault: "on LRS2 with up to two interferers its average is 3.9% against 4.1%" (Verdict and standing.basis).
   - Evidence: in [2] Table 1, the same protocol and test set give Auto-AVSR (AV3) 1.7% clean and audio-only Auto-AVSR 1.5%. UBG-Net has 2.2% clean, which is also worse than its own baseline (2.1%). The average is the best in [2]'s table, so the standing claim holds only for the average.
   - Fix: add "(clean: 2.2%, behind Auto-AVSR's 1.7% in [2]'s table)" to the "Where the claims outrun the evidence" LRS2 bullet, or to standing.basis.

6. **Minor. Two included priors have no reference entries.**
   - Text at fault (Appendix): "5 include [[4]], Kolossa et al. 2009 and 2010 (missing-data likelihoods), [[3]], [[5]]".
   - Evidence: these are counted designs but are not in References or the .bib. extra.json open_items says they were decided on method passages only.
   - Fix: add both as references with DOI or ISCA links, or say why they are named without one.

7. **Minor. The body is at the length cap, and the fixes above add text.**
   - Evidence: from "## Verdict" to "## Appendix" the body runs about 6,990 characters without the calc markers (7,055 with them).
   - Fix: when applying 1, 2 and 4, trim elsewhere. For example, the DUHV numeric restatement in M06 Decoding can shrink to the 0.3–0.5-point gap alone.

8. **Minor. linkedin.txt must follow findings 1 and 2.**
   - Evidence: its numbers match the review and the paper (21.9/22.6, 36.1/39.2, 17.4/18.2, 3.9/4.1, "about half of the fixed-chunk gain", 0.2–0.5). Its framing ("credits the system result but not its explanation") is consistent. But it presents the open question as adapter training versus uncertainty. It should also say that, decoded once, the model is level with the baseline (Fig. 2). If finding 2 is applied, the precedent sentence should name Yu et al. 2022 next to Liu 2019 and Papandreou 2009.
   - Fix: replace "Needed: an adapter-only control and equal-compute decoding for the baseline." with: "Decoded once, the model matches the baseline (paper's Fig. 2); the gain arrives with five sampled passes. Needed: an adapter-only control and equal-compute decoding for the baseline."

## Verified without finding

- Relative gains 3.1% / 7.9% / 4.4%, the "about half" ablation retention (1.4 and 1.6 of 3.1 points), the 0.2–0.5 and 0.3–0.5 gaps, and MCoRec 32.44→31.40 (3.2%) are all correct and marked calc.
- The DUHV row mapping is right: w/o Majority is best-score selection, w/o Confidence is plain voting.
- The NPU-ASLP 31.21% eval cpCER comes from fusing M1, M3, M4, M5 and M6 (five systems), as stated.
- Labels are right: VIB-AVSR (v1 2026-06-28) and USTC MCoRec (v1 2026-03-02) are [concurrent]; the baseline (v1 2025-06-02) is prior. No later AVCocktail result was found in the wiki or by a web search.
- All DOIs and arXiv ids match their titles, venues and years: Interspeech.2019-1536, TASL.2008.2011515 (17(3) 423-435), ICASSP49357.2023.10097011, Interspeech.2025-676 (1828-1832); arXiv 2402.05457, 2606.29632, 2603.01415, 2303.06341, 2506.02178, 2607.06892.
- No Japanese text. No banned or pipeline words before the Appendix or in JSON values; "wiki" occurs only as the `wiki_commit` key. `short` has no slot codes. M12 is raised only against the "complementary nature" conclusion. The state-of-the-art column is "–" except M06, which uses the same task and condition.

Count: 8 findings (2 major, 6 minor).
