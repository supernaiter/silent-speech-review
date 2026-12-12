Evaluator: a language model separate from the writer

# Evaluation: DCIM-AVSR (arxiv-2409.00481)

Sources checked: wiki source text (arXiv v5, sha256 9f89eb27...); arXiv v1 downloaded and checked (sha256 428d84ec..., matches extra.json `sha256_v1`); wiki texts of Auto-AVSR (arxiv-2303.14307), Gimeno-Gómez Branchformers (arxiv-2407.06606), AV-HuBERT robust (arxiv-2201.01763), CMFE (arxiv-2308.08488), MLCA-AVSR (arxiv-2401.03424), Hourglass-AVSR (arxiv-2312.08850), GILA (arxiv-2305.09212), Ma 2021 (arxiv-2102.06657), DMF (arxiv-1810.03414), AVWhisper-LoRA (isca-yang25e-visadaptive); the M06 audit; Crossref for all ten DOIs.

What holds: the Table I/II numbers (2.31/1.82, 2.37/1.74, 2.15/1.70, 2.04/1.68, 1.95/1.62; Table II rows), the v1 values (v1 Table I has the same 1.95/1.62 and "+SLCA 2.35/1.78"), the quotes ("a 13% relative reduction in Word Error Rate", "comparable WER with only 53M parameters", "a slight gap in performance", "compared to the DICM", "significantly reduces training costs", "great robustness"), the 16%/11% and 16%-higher arithmetic, AVEC at 818 h = LRW+LRS2+LRS3 with an external LM, AV-HuBERT 1.4% with 433 labelled hours plus self-supervised pre-training, AVWhisper-LoRA 0.56%, the CMFE and MLCA training-section quotes, Hourglass-AVSR Sec. 2.4, all ten DOIs (titles and venues match), the body length under the gate's own measure, and no pipeline words before the Appendix or in the JSON.

## Findings

**1. Major. Standing: "level with the best" rests on a misused interval and leaves out an 818-hour result that beats the headline on LRS3.**
Text: "is level with the best earlier result at that scale, AVEC's 1.8% (2.3%) [2]: the 0.18-0.20-point gap<!--calc--> is half the ±0.4-point 95% interval reported for a 2.1% LRS3 audio-visual WER [3]" (Verdict; same in verdict.json `standing.basis`, `short` "inside the test-set interval", linkedin.txt).
Evidence:
(a) AVEC is the right audio-visual anchor. No earlier audio-visual LRS3 result below 1.62% exists at 818 h without pretrained speech models. AV-HuBERT Large (1.4%, 1,759 h unlabelled + 433 h labelled), BRAVEn (1,759 h, listed by the target at 1.4%) and Auto-AVSR (0.9%, 3,448 h) use more data. Whisper-Flamingo (arXiv June 2024, [concurrent]) starts from Whisper. The anchor itself is not the problem.
(b) The same 818 hours (LRW, LRS2, LRS3) already gave an audio-only LRS3 WER of 1.5% in Auto-AVSR (ICASSP 2023, prior; Table 4 "Ours 818 1.5", Table 2 "T 818 h, A 1.5"). Its LRS2 audio-only figure was 2.6% (Table 3). The writer's own concurrent source [3] reprints both numbers ("Ma et al. [15] A 250.4M 818 LRW 2.6 1.5"). So on LRS3 the paper's audio-visual 1.62% does not beat an audio-only recogniser trained on the same data. That bears directly on whether "at that scale" means anything, and the review never mentions it.
(c) The ±0.4 is a marginal bootstrap interval for one other system, at 2.1% WER, with 59.3M parameters ([3] Table, "Ours (Tailored) A V 59.3M 818 LRW 3.0±0.4 2.1±0.4"). Two systems scored on the same LRS3 utterances need a paired test, and a paired test gives a narrower interval for the difference than either marginal interval. A marginal interval at 2.1% also overstates the width at 1.6-1.8%. "Half the interval" therefore does not show the systems are level. It only shows that the paper gives no test.
(d) On LRS2 the gap is 0.36 points (2.31 vs 1.95)<!--calc-->, close to the ±0.4 that [3] reports at 3.0% WER. The Verdict quotes only the LRS3 gap.
Fix: Rewrite the first Verdict sentence and `standing` roughly as follows: "On clean LRS3 with 818 public training hours, the paper's 1.62% (1.95% on LRS2) is the lowest audio-visual WER reported at that scale before it, 0.2 points under AVEC's 1.8% (0.36 under 2.3% on LRS2)<!--calc-->. Each row is one run with no paired test, and an audio-only model trained on the same 818 hours already reached 1.5% on LRS3 (Auto-AVSR [n]). Today 0.56% [4]." Set `standing.at_publication` to something like "lowest reported audio-visual WER at 818 h, margin untested; behind a matched audio-only model on LRS3". Add Auto-AVSR (arXiv:2303.14307, doi:10.1109/ICASSP49357.2023.10096889) as a reference. If the interval argument stays, call it an inference and say it is unpaired. Change `short` and linkedin.txt to match.

**2. Major. The training-cost reversal is the reviewer's inference and does not follow from the schedules.**
Text: "the pre-training route runs 150 epochs against 80 for direct training<!--calc-->, the opposite of the stated saving" (Verdict); "contradicts the schedules: 100 ASR, 30 VSR and 20 audio-visual epochs against 80 direct" (claims section); "the pre-training route takes 150 epochs against 80" (linkedin.txt).
Evidence: Sec. III-B gives three different models: ASR 22M (100 epochs), VSR 29M (30 epochs) and AVSR 53M (20 epochs), against 53M for 80 epochs direct. Adding epochs across models of different size and input is not a cost measure. Parameters times epochs give 22×100 + 29×30 + 53×20 = 4,130 against 53×80 = 4,240<!--calc-->, so the two routes are about equal. The 100 ASR epochs also skip the video front-end, which is the expensive part per sample. Neither route is timed, so neither "significantly reduces" nor "the opposite" is shown.
Fix: Replace with "the claim that pre-training 'significantly reduces training costs' (Sec. III-B) is not measured: the route sums 100 ASR epochs (22M), 30 VSR epochs (29M) and 20 audio-visual epochs (53M) against 80 direct epochs (53M), with no GPU-hours or wall-clock time". Drop "the opposite of the stated saving" in the Verdict, the claims section and linkedin.txt.

**3. Major. "Matched swap" misdescribes the paper's control, and the "+SLCA"/"+CA" relabel is explained.**
Text: "shows no separable effect in the paper's own matched swap (1.70% against 1.74% on LRS3, Table I)" (Verdict); "the paper's own matched comparison gives 1.70% vs 1.74%" (linkedin.txt); "The comparison row changed between versions ... unexplained" and the matching author question.
Evidence: v1 names the comparison module "SLCA [25]" throughout (Sec. II-C: "with SLCA [25] being the most common"; Sec. IV-A: "we also added the SLCA [25] module to AVEC"). [25] is the NPU-ASLP MISP 2022 system (arXiv:2303.06341, in the population). MLCA-AVSR Sec. 2.1 describes that system's SLCA as cross-attention fusion after the two encoders, i.e. a single fusion level. DCIM exchanges features at five visual Conformer layers. The swap therefore changes the operator and the depth at once; it is not matched. v5 only renamed the same cited module from "SLCA" to "CA". What stays unexplained is the change in numbers (2.35/1.78 to 2.37/1.74).
Fix: Verdict: "...shows no separable effect: its only swap, against single-level cross-attention (SLCA in v1, from [25]) inside AVEC, changes operator and depth together and gives 1.70% against 1.74% on LRS3 (Table I)". Claims section and question: ask why the "+CA" numbers changed between v1 and v5 and why the swap was not made against multi-layer cross-attention. Drop "unexplained" for the label. Update linkedin.txt to match.

**4. Minor. CMFE's insertion point is overstated.**
Text: "and inserts it between the self-attention and convolution blocks of the audio Conformer (Sec. II-C), where the paper places its adapters."
Evidence: CMFE tests both inner insertion (between self-attention and convolution) and outer insertion (before the Conformer block). Outer is better: "Outer insertion (AV11-AV13) slightly outperforms inner insertion (AV14-AV16)" (Sec. III-B-2), and the best model is AV12. DCIM's adapters run in parallel with both the attention and the convolution modules (Eqs. 2-3), with no single insertion between them. The overlap in layout (audio-dominant, shortened visual branch, fusion at several layers, CMFE Sec. II-C "we reduce the depth of the visual branch") stands without this detail.
Fix: "...and tested cross-attention inserted between the self-attention and convolution blocks of the audio Conformer as one of two variants (Sec. II-C, Table 2); the paper adds adapters at both of those positions."

**5. Minor. The M06 multi-level count misses at least one earlier design.**
Text: "5 of 174 earlier AVSR decoders already exchanged information at several encoder depths"; "169 of 174 earlier AVSR decoders fuse audio and video at one point".
Evidence: GILA (Hu et al., "Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition", arXiv:2305.09212, IJCAI 2023, prior) is labelled single_fusion_stage in the audit. Its global-interaction model stacks three layers in which audio and visual features cross-attend (Sec. 3.2: "the input audio-visual features of i-th GI model layer (i ∈ {1,2,3})", followed by cross-attention between the streams). That meets the review's own rule of exchange at two or more depths. The labels come from keyword passages, and two other priors (AVATAR, Hourglass-AVSR) had to be relabelled after reading, so the 5 is a floor.
Fix: Relabel GILA, giving 6 of 174 and 168 single-stage. Say "at least" in the M06 section and the Appendix, or note that labels were checked at keyword passages. Verdicts are unchanged.

**6. Minor. The M03 usual approach has no count and leaves out the target's own lineage.**
Text: "**Usual approach:** CMFE fine-tunes ... MLCA-AVSR initialises both encoders ... The paper does the same (Sec. II-D)."
Evidence: Two examples, both Mandarin MISP systems, with no denominator. In the LRS2/LRS3 lineage the target builds on, only the visual front-end is pre-trained on LRW. Ma 2021: "The network is initialised randomly, with the exception of the front-end modules" (Sec. 3). AVEC and Auto-AVSR are the same. Initialising both branches from trained ASR and VSR models is therefore usual in the MISP line (CMFE, MLCA-AVSR, NPU-ASLP [25]) and a departure for LRS-trained systems. The verdict `standard` still holds, because the design was not new.
Fix: "**Usual approach:** LRS-trained systems pre-train only the visual front-end on LRW (Ma 2021, AVEC, Auto-AVSR); the MISP line initialises both encoders from trained unimodal recognisers (CMFE, MLCA-AVSR)". Keep `matched` null and state in the Appendix that no tally was made.

**7. Minor. The known-item recall denominator leaves out cited AVSR decoders.**
Text (Appendix): "Known-item recall: 0.75 (6 of the 8 AVSR decoders the target cites; the 2 missed were added)."
Evidence: The target also cites [25] NPU-ASLP (arXiv:2303.06341) and [29] Ma et al. 2021 (arXiv:2102.06657). Both are AVSR decoders and both are in the population, but neither is a recall seed. [11] (Burchi et al. 2024, multilingual Fast Conformer AVSR) is also cited.
Fix: Recompute over all cited AVSR decoders. With [25] and [29] that gives 8 of 10<!--calc-->, plus [11] if present, and the Appendix line and audit key should be updated.

**8. Minor. Rendering defect in the components table.**
Text: "One fusion stage, prior n=174 (169) (169)" (M06 row).
Evidence: slots.json `field` already contains "prior n=174 (169)", and the renderer appends the count again.
Fix: Set `field` to "One fusion stage" and re-render.

**9. Minor. The headline claim changed between versions and is not quite right in either.**
Text: "'a 13% relative reduction in Word Error Rate' (Sec. I) is 16% on LRS2 and 11% on LRS3 against AVEC".
Evidence: v1 Sec. I reads "a 13% relative reduction in parameters while an 11% relative reduction in WER compared to the baseline". v5 reads "14% relative reduction in parameters while a 13% relative reduction in Word Error Rate". The underlying numbers did not change. 61M to 53M is 13%<!--calc-->, so v5's 14% does not match the paper's own AVEC row. The review's standing correctly uses v1 numbers; this claim should do the same.
Fix: Add one clause: "v1 stated 11% WER and 13% parameters; v5 raises them to 13% and 14% on unchanged tables, and 61M to 53M is 13%<!--calc-->."

**10. Minor. The state-of-the-art description is incomplete.**
Text: "AVWhisper-LoRA (2025): 0.56% clean LRS3 WER with Whisper Large-V2 and 433 labelled hours [4]."
Evidence: AVWhisper-LoRA also uses the AV-HuBERT Large encoder fine-tuned for VSR (Sec. 2.1), which was pretrained on 1,759 h. Its own audio-only Whisper Large-V2 with LoRA reaches 0.54% clean (Table 1), so its clean audio-visual figure is not better than its audio-only one. That parallels finding 1(b) and matters for what "state of the art" in clean audio-visual recognition means.
Fix: "...0.56% with Whisper Large-V2 and an AV-HuBERT Large visual encoder (433 labelled hours), against 0.54% for its own audio-only model".

**11. Minor. Reference details.**
Text: ref. 2 "2258-2267"; ref. 5 with no pages; ref. 3 "[concurrent]" twice; ref. 4 "[later]" twice.
Evidence: Crossref gives AVEC (doi:10.1109/WACV56688.2023.00229) as pp. 2257-2266 and CMFE (doi:10.1109/ICME55011.2023.00447) as pp. 2627-2632. All ten DOIs resolve to the stated titles and venues.
Fix: Correct the AVEC pages, add the CMFE pages, and remove the duplicated labels in the .bib/.json and re-render.

**12. Minor. linkedin.txt.**
The link https://nao-ki-mura.com/r/linkedin/reviews/dcim-avsr-efficient-audio-visual-speech-recognition-via-dual-conformer-interaction-module matches the slug and the folder name. The text matches the Verdict, so it repeats findings 1-3: "about half of a 95% confidence interval of ±0.4 points reported for this test set", "the paper's own matched comparison gives 1.70% vs 1.74%", and "the pre-training route takes 150 epochs against 80". "Replacing cross-attention with a small adapter is new among 174 earlier AVSR decoders" is fine.
Fix: Regenerate after the Verdict fixes. Suggested standing line: "Standing: the lowest audio-visual WER reported at 818 public training hours (1.62% LRS3, 1.95% LRS2, against AVEC's 1.8% and 2.3%), from one run per row; an audio-only model trained on the same 818 hours already had 1.5% on LRS3."

12 findings: 3 major, 9 minor.
