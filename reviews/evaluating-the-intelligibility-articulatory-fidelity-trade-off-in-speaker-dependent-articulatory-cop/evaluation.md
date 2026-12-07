# Evaluator: a language model separate from the writer

Target: Grafé, Arora, Van hamme, arXiv:2612.07208v1 (4 Dec 2026). Checked against the target text and PDF (Table I, Figs. 2 and 3 read from page 6), the read priors (Sun 2022b, Wu 2023, Prom-on 2013, Richmond 2013, Huckvale 2005, Gao 2019), both audits, slots.json, verdict.json, en.json, extra.json, notes.json, and linkedin.txt. Date: 2026-12-07.

Counts: 4 major, 9 medium, 8 minor (21 findings).

## Verified without finding

- Table I values: WER 74.7 → 43.9 (Sun Conf. → λ=0.1), STOI 0.719 → 0.815, MCD 7.024 → 5.771, EMA r 0.289 → 0.260; λ=0 row 77.6 / 0.724 / 0.291; TT2 49.9 / 0.537 / 9.035 / 0.374; MixNet 0.156. All correct.
- Sweep arithmetic: 0.291 − 0.260 = 0.031 (10.7% relative); 77.6 − 43.9 = 33.7 points (43.4% relative). Correct.
- Sign test: 7 of 8, two-sided exact binomial p = 2 × 9/256 = 0.070. Correct.
- "One seed": the paper says so ("Our results use one seed per setting", §VI). Whisper-small 12.5% on original recordings (§IV-C); controls 0.006–0.011 and < 0.139 (§V-C). Correct.
- Sun 2022b Table 3: FIX-AM 0.28, UT-AM 0.34, SP-AM 0.32; Table 2 UT-AM MCD 4.70, STOI 0.82; split 10294/1292/1284 vs the target's 10292/1292/1284 ("two utterances apart" holds).
- Fig. 3 Upper Lip Z ≈ 0.31 → 0.13 and Lower Lip Z ≈ 0.22 → 0.37: correct (pixel read: 0.305 → 0.132; 0.215 → 0.373).
- Counts: M02 60 + 16 + 5 + 0 = 81; M12 71 + 6 + 4 = 81; 82 included = 81 prior + 1 [concurrent] (ArtBoost, 2026-06, inside the ±6-month window); 0 undecided; 301 = 85 + 207 + 9 candidate folders, 219 excluded.
- Quotes "Its integration", "our main evidence for the trade-off", Richmond 2013 "performed similarly in terms of EMA RMS error and correlation" / "synthetic acoustic error", Huckvale 2005 "to seek to minimise the acoustic error of the imitation": present in the sources.
- DOIs checked against Crossref/doi.org: Gao 2024 TASLP, Krug 2025 ICASSP, Prom-on 2013-98, Richmond 2013-179, Sun 2022-477 and 2022-659, Wu ICASSP 2023 (10.1109/ICASSP49357.2023.10096796), Gao 2019-1334, Huckvale 2005-848, McGhee 2024-1160. All resolve to the stated titles and authors.
- No Japanese, no tool model names, no banned process wording in the review, verdict.json, slots.json, en.json or extra.json.

## Findings

### 1. Major — Huckvale 2005 misattributed as a forward-plus-inverse proposal
- Location: M02, third paragraph ("Training forward and inverse networks together ... was proposed in 2005 [9]"); notes.json p18 (also loc "Sec. 5", actually Sec. 7 Conclusions).
- Evidence: Huckvale and Howard, Sec. 7: "a two phase strategy that first labels and then performs articulatory inversion ... Since similar networks are used to implement both pattern recognition tasks, it is possible to foresee a training strategy in which both networks are trained together, to seek to minimise the acoustic error of the imitation." The two networks are the place-labelling network and the inversion network; there is no forward network. The paper's own system is an inverse network trained on babble pairs, as the review's Appendix classifies it.
- Fix: delete the sentence (saves about 150 characters, which funds findings 3 and 4). Prom-on 2013 already carries the acoustic-error point. Correct p18 text and loc.

### 2. Major — Tongue Dorsum Z is not below zero for every system
- Location: Where the claims outrun the evidence, third bullet ("Tongue Dorsum Z is below zero for every system").
- Evidence: Fig. 3: TensorTract 2 ≈ +0.18 on Tongue Dorsum Z; only the Conformer baseline (≈ −0.06) and the λ=0.1 system (≈ −0.04) are negative.
- Fix: "Tongue Dorsum Z is negative for both VTL systems (Fig. 3) yet enters the signed mean (§IV-C)."

### 3. Major — The Fig. 3 point is mis-framed; the figure contradicts "concentrated" more directly, and the abstract quote is not exact
- Location: Where the claims outrun the evidence, third bullet.
- Evidence: (a) The abstract reads "EMA recording-site analysis further shows that this degradation is concentrated in specific tracking dimensions"; the review quotes "Degradation is concentrated in specific tracking dimensions" as the Abstract's words. (b) A pixel read of Fig. 3 (scale 750 px per unit; the read means reproduce Table I: 0.287 / 0.258 / 0.371) gives Upper Lip Z −0.17 and Lower Lip Z +0.16, which nearly cancel. The net drop of about 0.029 therefore comes from the other ten dimensions: 8 of 10 decline, four by 0.06–0.08 (Tongue Tip X 0.51 → 0.45, Lower Lip X 0.39 → 0.31, Tongue Body Z 0.25 → 0.19, Lower Incisor X 0.37 → 0.31). The 95% intervals are about ±0.01, so these declines are well outside them. This contradicts the abstract, §V-D ("Most dimensions remain close to the baseline") and the Fig. 3 caption more directly than the "redistribution" framing. The authors do report the Lower Lip Z gain (§V-D), so the gain is not hidden.
- Fix (same length): "The claim that the degradation 'is concentrated in specific tracking dimensions' (Abstract) does not match Fig. 3: the Upper Lip Z loss (about −0.17) is offset by the Lower Lip Z gain (+0.16, §V-D), and the net drop comes from 8 of the other 10 sites, e.g. Lower Lip X 0.39 to 0.31 (inference, Fig. 3)." Add a notes entry for the figure values.

### 4. Major — In-setting priors in the target's own reference list are not named, the known-item recall of 1.0 hides this, and a joint WER-plus-articulatory prior is missed
- Location: Appendix (search lines, "Known-item recall 1.0"); M12 ("ASR WER ... used by 0 of 81 but by [2], [10]"); Verdict ("has no published anchor").
- Evidence: Rules require naming the target's references that fall in the setting but are missing from the ledger. Under the review's own inclusion rule, the target cites 11 in-setting inversion systems. Only 2 are in the wiki population: Sivaraman 2017 [7] and Sun 2022b [18]. The 9 missing are [3] Gao 2024, [4] Parrot 2020, [8] McGhee 2023 (SLaTE), [11] Ghosh and Narayanan 2010 (JASA), [13] Richmond 2003 (CSL), [17] Sun 2022 (Interspeech 2022-659, the baseline source), [20] Krug 2025, [21] Krug 2023 (Interspeech 2023-2173) and [22] Shibata 2021 (SLT). That is a reference-list recall of 2/11. The 5 known items behind "1.0" were the papers the writer had already read. Shibata 2021 trains the inverse model through a learned critic of the acoustic outcome (deterministic policy gradient), which the target contrasts with its own decoder (§II). It is the closest cited prior for a "learned differentiable acoustic surrogate" and is absent from the M02 "0" line. Outside the reference list, Cho et al. 2024, "Coding Speech through Vocal Tract Kinematics" (SPARC; arXiv:2406.12998, first public 2024-06; IEEE JSTSP, doi:10.1109/JSTSP.2024.3497655), infers articulation from audio, reports HPRC PCC (its Table I) and scores the resynthesis with Whisper WER (5.43% on LibriTTS-R, 3.73% on VCTK, its Table II). This is a prior inversion system with both ASR WER and articulatory scoring, and it shows that low WER and high articulatory correlation can coexist in another framework.
- Fix: in the Appendix, add one line: "Cited by the target and in the setting but absent from the ledger: [3], [4], [8], [11], [13], [17], [20], [21], [22] (reference-list recall 2/11)". Name Shibata 2021 under M02 and SPARC under M12, labelled "not in the ledger". In M12, replace "used by 0 of 81 but by [2], [10]" with "0 of 81 in the ledger; Gao 2024 [2] and SPARC (2024) score WER of inversion resynthesis". In the Verdict, change "no published anchor" to "no published WER on HPRC". The verdicts do not change.

### 5. Medium — McGhee 2024 is outside the review's own setting yet is cited as an inversion-evaluation precedent
- Location: M12 Usual approach ("used by 0 of 81 but by [2], [10]"); Appendix M12 line.
- Evidence: McGhee, Knill, Gales 2024 is speaker-independent articulatory synthesis (articulation to speech). The review's rule excludes "forward articulatory-to-acoustic synthesis only". Gao 2024 is an inversion system and in the setting. Both are outside the 81 only because the wiki lacks them, which is consistent with the counts. Citing [10] as a WER precedent for inversion mixes two settings.
- Fix: replace [10] by SPARC (finding 4), or label it "(forward synthesis; WER as an intelligibility measure)".

### 6. Medium — 0.291 against the published 0.32 and 0.34 is a cross-pipeline comparison presented as like-for-like
- Location: Verdict sentence 3; M02 State of the art ("0.05 and 0.08 below"); verdict.short ("EMA r stays below the lineage's 0.34"); linkedin.txt.
- Evidence: In the target's own pipeline (denoised input and references, §IV-A; signed mean, §IV-C; 22-dimensional motor output, §IV-B), the reimplemented lineage scores 0.289 (Conformer) and 0.156 (MixNet) against 0.28–0.34 published in Sun 2022b Table 3. The 0.05 gap to 0.34 is therefore at least as consistent with the reimplementation as with the method. The like-for-like comparison is within the pipeline: 0.291 (λ=0) and 0.260 (λ=0.1) against 0.289 for the same lineage. In addition, the MixNet baseline "follow[s] [17]" (Sun 2022-659, not read), while the comparison uses the values of [18] (Sun 2022b).
- Fix: "the best correlation, 0.291, equals the reimplemented lineage (0.289, Table I), itself below the 0.34 published under a different pipeline [6]". Use the same wording in verdict.short and the M02 State of the art. This is close to the current length.

### 7. Medium — The State of the art ignores TensorTract 2's 0.374, the highest speech-only HPRC correlation in the record
- Location: M02 and M12 State of the art lines; table cells M02 and M12 (sota).
- Evidence: Table I: TT2 ref. r = 0.374, trained without EMA (pseudo-babble, §V-A; Krug 2025 is prior). It exceeds the 0.34 named as the best speech-only result. It is measured by the target, not speaker-dependent, and the authors caution about the comparison (§IV-D, §V-A).
- Fix: in the M02 State of the art, add "TensorTract 2 reaches 0.374 under the target's protocol (Table I; not speaker-dependent, §IV-D)".

### 8. Medium — Wu 2023's 0.784 is a tract-variable correlation, not a 12-site EMA correlation
- Location: M12 State of the art ("HPRC inversion reaches 0.784 [7]").
- Evidence: Wu et al. Sec. 3.1 derive 9 tract variables, scaled per speaker to [−1, 1]. Table 1 caption: "Pearson correlation coefficients (PCCs) for held-out-speaker AAI". The target averages raw simulated EMA sites, 12 dimensions, signed. The metrics differ (rules: do not compare across metrics).
- Fix: "0.784 on nine tract variables with two speakers held out [7] (a different target space)".

### 9. Medium — The iteration and noise "confound" is stated as fact and omits the authors' rationale
- Location: M02, last sentence ("The baseline comparison also changes iterations (60 against 30) and the noise schedule").
- Evidence: §IV-B: "We do this to compare systems trained for the same amount of optimizer steps." §III-B says only that the authors' schedule differs from Sun et al.'s. Whether the reimplemented baselines use it is not stated (notes t44), and the review itself asks this in Questions.
- Fix: "Baselines run 60 iterations against 30 to match optimizer steps (§IV-B); whether they share the shortened noise schedule is not stated (§III-B)."

### 10. Medium — The M02 "standard" verdict rests on unread papers and on a usual approach that is not like-for-like
- Location: M02 section and table row; slots.json M02 (field "Measured targets", matched 60).
- Evidence: The design is 0 of 81 in the ledger. "Standard" is justified by Gao 2024 and Krug 2025, which were not read; the only support is the target's own attribution (§III-C). The rules say: do not rest a verdict on a paper you have not read. The usual approach "measured targets 60" requires EMA in training, which the target excludes by design. The like-for-like comparator set for EMA-free training is the 21 synthesizer-based studies (16 acoustic cost, 5 synthesizer pairs). The table cell also gives no denominator.
- Fix: state the rule branch: "standard: the design is attributed by the authors to [2], [3] (§III-C), and VTL control learning on acoustic error is read in [4]". Either read Gao 2024 or rest the verdict on [4] and the authors' attribution. Change the slots M02 field to "Synthesizer with acoustic cost (16 of 21 without EMA; 60 of 81 use measured targets)" or keep it and add "/81".

### 11. Medium — WER has no acoustic reference; the M11 next step and one question are ill-posed
- Location: What the field needs next, M11 bullet ("score MCD, STOI and WER against original references too"); Questions ("Is WER scored on denoised or original audio?"); notes t45.
- Evidence: §IV-C: WER compares the Whisper transcript of the synthesized utterance "with the ground-truth transcription". The only audio-related WER is the 12.5% on the original recordings. The informative missing number is Whisper WER on the denoised originals, i.e. the ceiling for the system's actual input.
- Fix: M11: "score MCD and STOI against original references and report Whisper WER on the denoised inputs". Question: "What WER does Whisper-small give on the denoised test inputs?"

### 12. Medium — The "not a property of articulatory copy synthesis" conclusion argues against a scope the authors already set
- Location: Verdict sentence 5; Where the claims outrun the evidence, fourth bullet; linkedin.txt.
- Evidence: The authors scope the result: "In this setting, this work thus suggests a trade-off" (§I); "This indicates that, in this setting, moderate decoder guidance provides most of the acoustic benefit" (§V-B); and on TT2, "this comparison should be interpreted cautiously" (§V-A). The general wording is in the title ("The ... Trade-Off") and in the abstract's last sentence.
- Fix: credit the scoping first, then aim at the title and the abstract's general recommendation: "The authors limit the trade-off to this setting (§I, §V-B), but the title states it generally; TT2 ... shows it is not general." Add SPARC (finding 4) as further evidence.

### 13. Medium — linkedin.txt carries the errors above and one misstatement of its own
- Location: /mnt/project-files/automation/work-aux/evaluating-the-intelligibility-articulatory-fidelity-trade-off-in-speaker-dependent-articulatory-cop/linkedin.txt
- Evidence: (a) "the decoder loss credits earlier work" has the wrong subject: the authors credit the decoder loss to earlier work (§III-C). (b) "stays below the 0.32 to 0.34 of the anatomy-inferring system it builds on": cross-pipeline (finding 6); these are two variants, and the reimplemented lineage scores 0.289 in the same pipeline. (c) "the trade-off rests on one seed" presents the authors' own disclosure (§VI) as a critique without crediting it. (d) "rather than a property of articulatory copy synthesis" argues against a scope the authors do not claim (finding 12). (e) The rest (74.7% → 43.9%, 81 studies, Richmond 2013, 0.374 at 49.9%) is accurate; "drops slightly" for 0.289 → 0.260 matches the authors' "moderate". The tone is not promotional; #SilentSpeech is marginal but defensible (§I names silent-speech interfaces as an application).
- Fix: "the authors credit the decoder loss to earlier work"; "matches the reimplemented baseline (0.291 vs 0.289) and stays below the 0.34 published under another pipeline"; "with one seed, as the authors note"; after "within one training family", add "which the authors' own scoping already suggests, despite the general title".

### 14. Minor — The one-seed caveat is cited to the wrong section and presented as the reviewer's finding
- Location: Where the claims outrun the evidence, second bullet ("One seed and 7 of 8 speakers (§V-B)").
- Evidence: One seed is in §VI and is the authors' caveat; 7 of 8 is in §V-B. Rules: do not present authors' caveats as findings.
- Fix: "With one seed, as the authors note (§VI), and 7 of 8 speakers declining (§V-B), a two-sided sign test gives p = 0.07 ..."

### 15. Minor — "No spread" overlooks Fig. 3's 95% intervals
- Location: Verdict sentence 4 ("with no spread"); M12 last sentence ("Table I carries no spread, unlike the per-articulator deviations in [6]").
- Evidence: Fig. 3 caption: "Bars show the mean Pearson correlation for each EMA dimension, with 95% confidence intervals." These intervals are across utterances at one operating point, not across seeds, but they are per-articulator spread like Sun's.
- Fix: "Table I and Fig. 2 carry no spread; Fig. 3's intervals are across utterances, not seeds."

### 16. Minor — Restated results to cut
- Location: M02 ("Inside the sweep the effect is large: WER 77.6% to 43.9%, STOI 0.724 to 0.815 (Table I).")
- Evidence: This restates Table I, and the Verdict already gives the sweep deltas. Rules: no restated results table.
- Fix: delete (about 75 characters).

### 17. Minor — The 2013 origin claim lacks support
- Location: Verdict sentence 2 ("acoustic-error training of VTL controls goes back to 2013 [4]").
- Evidence: Only Prom-on 2013 was read. No Appendix line establishes that nothing earlier exists.
- Fix: "dates at least to 2013 [4]".

### 18. Minor — The M06 next step overreaches toward silent speech
- Location: What the field needs next, M06 ("it is the articulatory-to-acoustic step that EMA- and magnet-based silent speech interfaces need").
- Evidence: The decoder maps VTL motor parameters and anatomy to a mel-spectrogram (§III-A), not sensor signals. No source links it to EMA or permanent-magnet interfaces.
- Fix: delete the clause (about 85 characters).

### 19. Minor — "No published anchor" overlooks the TT2 anchor inside the paper
- Location: Verdict sentence 3.
- Evidence: Table I rescored TensorTract 2 (a published system) at 49.9% WER under the same Whisper protocol. Gao 2024 reports WER on another corpus (§II).
- Fix: covered by finding 4 ("no published WER on HPRC; TT2 scores 49.9% under the same protocol").

### 20. Minor — The M12 table cell repeats the speech-only value as state of the art without its condition
- Location: 13-components table, M12 sota ("EMA r 0.34, 2022 [6]").
- Evidence: The State of the art line must state the deciding conditions (speech-only training, speakers seen, own pipeline). The M02 cell gives STOI but not the condition either.
- Fix: "EMA r 0.34, speech-only, speakers seen, 2022 [6]; TT2 0.374 (Table I)".

### 21. Minor — Character budget
- Location: whole body (6,987 / 7,000).
- Evidence: Findings 3, 4, 6, 7 and 12 add about 450 characters.
- Fix: cuts from findings 1 (about 150), 16 (about 75) and 18 (about 85), plus shortening the MixNet bullet to "MixNet scores 0.156 (Table I) against 0.28–0.34 published [6] on a split two utterances apart (§IV-A)" (about 60), recover about 370. Keep the Appendix additions outside the body count.
