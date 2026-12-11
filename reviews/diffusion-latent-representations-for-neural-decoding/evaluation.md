Evaluator: a language model separate from the writer

# Evaluation: diffusion-latent-representations-for-neural-decoding

Target: Wong and Laschowski, bioRxiv v1, posted 2026-07-13 (doi:10.64898/2026.07.08.737343). Version check: the wiki source (JATS XML of v1, sc_text.txt) is the target. Tables I and II are images in the XML, so I checked them against the v1 PDF (biorxiv.org/content/10.64898/2026.07.08.737343v1.full.pdf, fetched 2026-12-11). Table I: conditioning factor model 3.5%, latent models 1-3 at 44.7%, 7.5% and 3.5%. Table II: "Previous research [10]" 6.3% autoregressive and N/A teacher-forced; proposed framework 125.3% autoregressive and 4.6% teacher-forced. All numbers the review quotes from the target match. Body length before the Appendix without the table is about 5,770 characters (within range). English only. I found no banned pipeline words before the Appendix apart from finding 15.

## Findings

1. **major: the standing is not like-for-like, and "same split" is wrong.**
   - Text at fault (Verdict sentence 1): "free-running output scores 125.3% WER under Whisper (Table II), against the 6.3% the paper lists for the earlier decoder of Card et al. on the same split". `verdict.json` standing: `task` = "... Brain-to-Text '25 validation split, 1,409 sentences, WER", `prior_best` = 6.3%, `today` = 5.24% listener WER on the Wairagkar benchmark.
   - Evidence, (a) different systems and scoring. The 6.3% is text output from a CTC phoneme RNN decoded with n-gram/LLM language models. The 125.3% is Whisper transcription of synthesized audio from a decoder with no language model.
   - Evidence, (b) different validation set. The target uses 7,879/1,409 training/validation pairs (Sec. II-D). The official Brain-to-Text '25 partition is 8,072 training and 1,426 validation trials (LightBeam arXiv 2603.14002, App. A.2; Zamora Vera and Gonzalez-Lopez arXiv 2607.26751, Sec. 2). So the target scores on a 1,409-trial subset, and nothing shows that the 6.3% was computed on that subset.
   - Evidence, (c) 6.3% is not the best prior result. The 6.3% is the paper's chosen baseline and sits close to the organisers' RNN baseline: 6.7% on the competition split in BrainWhisperer (arXiv 2603.13321, Table 1), and 6.31±0.12 / 6.67 for the WFST baseline in LightBeam (Table 1). It is not the best earlier result on the task. BIT (Zhang et al., ICLR 2026, cited in BrainWhisperer Table 1) reports 5.2% (Card data only) and 4.1% (cross-dataset). Check its first-public date and add it if it is prior.
   - Evidence, (d) the standing switches tasks. `today` uses a different task, benchmark and scorer (listener WER of voice on the Wairagkar sentences) from `task` and `prior_best`.
   - The direction ("below the best") is not in doubt at 125.3%. The wording and the anchors are.
   - Fix: pick one task.
     - Option A: Brain-to-Text '25 sentence decoding. Name the conditions: the target is audio, then Whisper, no language model, on a 1,409-trial subset; Card et al. is a CTC decoder with LMs, as listed by the target. Hunt the best prior value (BIT if prior) and give the best value today on the same split.
     - Option B: voice synthesis from T15. Then at_publication = "no shared measure" against Wairagkar 43.75% (listeners, other sentences), with brain2voice 2.0 as [concurrent].
   - Delete "on the same split" or replace it with "on a 1,409-trial subset of the same validation partition".

2. **major: the M12 `behind` count does not support the verdict.**
   - Text at fault: "7 of 16 earlier autoregressive brain-signal decoders in the classified population state free-running test output; the rest are teacher-forced, unstated or undetermined (Appendix)". Also "Verdict: behind, against Jo et al. as best comparable work", and the table cell "Free-running test output (7)".
   - Evidence, (a) the population is stale. 13 of the 16 are "studies first public before 2024-08" from the reused topic table, plus three 2019-2020 decoders (`inclusion_rule_diffusion-latent-...`). No decoder first public between 2024-08 and 2025-12 was classified, although the window runs to 2026-01. This is not a design count at the target's time.
   - Evidence, (b) Jo et al. is not a decoder. It is an evaluation study that reruns other groups' EEG-to-text models (`prior_time_tally` lists "jo" among the 7), so it fails the decoders-only population rule.
   - Evidence, (c) the "usual approach" is a minority. Free-running is 7 of 16 (5 teacher-forced or unstated, 4 undetermined), so calling it "usual" overstates it.
   - Evidence, (d) the counted design does not separate the target. The target does report free-running output (Table II, 125.3%, Sec. III).
   - Evidence, (e) the real gap is a different condition. The section's actual criticism is that the component-wise ranking is teacher-forced with an oracle Mel and has no noise-latent control. The review shows no 3 earlier works that run that control. Makin 2020 (Gaussian-noise retest) and Jo et al. are two, and Jo is not a decoder.
   - Fix: either recount on the condition the target lacks, with at least 3 earlier decoders and the best one read and named, or set M12 to `standard` (or `not_reported` for the missing reference/oracle WER). Keep the oracle-Mel confound under "Where the claims outrun the evidence", where it stands without a count. Replace "Usual approach: 7 of 16" with the real split (7 free-running / 5 teacher-forced or unstated / 4 undetermined) and do not call it usual.

3. **major: factual error about the target.**
   - Text at fault: "The 125.3% is attributed to sequence generation ... but no latent model was run free-running."
   - Evidence: Sec. II-F says "both encoder models autoregressively generate the intermediate representations ... from a single beginning-of-sequence (BOS) token". The complete framework, which combines the conditioning factor model with latent model 3 (Sec. III), was run fully autoregressively for the 125.3%. So latent model 3 was run free-running.
   - What is missing is a free-running run of each component on its own: latent model with the true Mel, and Mel model alone. That run would locate the failure.
   - Fix: "but no component was run free-running in isolation, so the failure cannot be assigned to sequence generation rather than to either representation."

4. **major: "none of the 218 studies in the neural speech-synthesis population" mislabels a keyword population as a decoder population.**
   - Text at fault: Verdict sentence 2, and the Appendix "218 pattern match (unique studies ...)".
   - Evidence: the M06 audit candidates behind the 218 include:
     - reviews and surveys, for example doi-10.1186-s12911-026-03552-8, pmc-12460843, doi-10.1109-msp.2024.3484629 and arxiv-2603.11877, 16 candidate records with review/survey in the title;
     - non-neural systems, for example LipVoicer, DiffV2S and EMA tongue-model synthesis ("counted in the population denominator only");
     - 65 undated records and 92 records from 2026, including [concurrent] and [later] work.
   - The rules require populations of decoders, deduplicated, at the target's time.
   - The absence itself (no earlier injection of a predicted latent at an intermediate reverse step for speech) is plausible. I found no counterexample: the 20 diffusion-term records are decided correctly, and Sato 2024 is the only prior diffusion generator.
   - Fix: state the absence against "N earlier neural speech-synthesis decoders" after removing reviews, non-neural input, non-acoustic output, undated records left unresolved, and works after 2026-01. Or write it without a denominator: "no earlier neural speech synthesizer injects ... (Appendix)", with the keyword tier given in the Appendix.

5. **minor: the M06 `standard` verdict is right, but the stated reason relies on vetoes the rules forbid.**
   - Text at fault: "Verdict: standard. The transfer to speech is new by the Appendix count, but it rests on one participant without repeated runs, and its free-running result exceeds 100% WER."
   - Evidence: SKILL.md says that a single participant, a missing ablation or unrepeated runs never withhold `ahead` by design. The rules also count precedents from any signal. Takagi and Nishimoto (fMRI) has the same design: a decoded latent is noised to an intermediate step and denoised by a frozen diffusion model under a decoded conditioning. The target cites it as [4] for exactly this ("mapping neural activity into the latent space of a pretrained diffusion model", Sec. I).
   - Rule (c), first demonstration, fails because the transfer did not work free-running (125.3%).
   - Fix: "Verdict: standard. The design is Takagi and Nishimoto's image method [5] applied to speech, and its first speech instance gives no usable free-running output (125.3%, Table II), so it is not a first demonstration." Drop the single-participant and run arguments here, or move them to a separate sentence.

6. **minor: the M06 usual-approach denominator is narrower than the setting used for novelty.**
   - Text at fault: "3 of 3 earlier intracortical speech synthesizers ...".
   - Evidence: novelty is judged over all neural signals, but the usual approach only over intracortical work. Earlier ECoG and sEEG synthesizers have the same design (features or units into a vocoder or synthesizer): Anumanchipalli 2019 (cited by the target as [8]), Angrick 2019/2021 and Metzger 2023 [9]. Using one definition across slots would give a larger, more robust count.
   - Fix: count the usual design over the earlier neural speech-synthesis decoders of finding 4, or justify the intracortical boundary in the Appendix.

7. **minor: the review misses the paper's own evidence and states an inference as fact.**
   - Text at fault: "so latent model 3 matching the Mel model at 3.5% (Table I) shows what the oracle conditioning repairs, not what the neural data teach."
   - Evidence: Table I and II show the predicted Mel alone (conditioning factor model, no decoded latent) at 3.5% teacher-forced. Adding the decoded latent 3 in the complete framework gives 4.6% (Table II), which is worse. This is direct internal evidence that the decoded latent adds nothing measurable, and it is stronger than the inference in the text.
   - Fix: "the predicted Mel alone already reaches 3.5%, and adding the decoded latent raises the error to 4.6% (Tables I-II), so nothing shows that the latent carries neural information beyond the Mel."

8. **minor: an authors' own statement is presented as the review's point.**
   - Text at fault: "all share the oracle Mel, whose weight grows with the step index."
   - Evidence: Sec. II-C says larger timesteps reduce "the contribution of the latent representation while placing greater emphasis on the conditioning factor."
   - Fix: credit it: "as the authors note, later steps place 'greater emphasis on the conditioning factor' (Sec. II-C)", then give the review's consequence.

9. **minor: the ratio comparison is not like-for-like.**
   - Text at fault: "Here the ratio is about 27 (125.3% against 4.6%)<!--calc-->."
   - Evidence: Jo et al.'s "at least three times higher" compares performance scores (BLEU/ROUGE-type, higher is better). The review's 27 is a ratio of error rates, and an error rate above 100% is dominated by insertions.
   - Fix: give the absolute gap (125.3% vs 4.6% WER) and keep Jo et al. as qualitative support. Do not set the two ratios side by side.

10. **minor: state-of-the-art cells are not for the same task and condition.**
    - Text at fault: the M12 cell "0.472 WER beside a 0.025 reference, 2026 [10]" and "the [concurrent] Brain2Speech-Net (2026) reports free-running Whisper WER (0.472)".
    - Evidence: Brain2Speech-Net is trained with a CTC phoneme interface (arXiv 2609.04455, Sec. 3). It is not an autoregressive token decoder, so "free-running" does not apply. It also uses T12 Brain-to-Text '24 data, so it is an example of practice, not a result on this slot's task.
    - Fix: set the M12 table cell to "–" and keep Brain2Speech-Net in the prose as an example of reporting a reference WER. Drop "free-running".
    - Similarly, M06 "5.24% listener WER" is on other sentences with another scorer. brain2voice 2.0 also reports Whisper-ASR WER (its Table 1, which also covers the video set). That is a closer scorer to the target's, so use it if it is legible. The 5.24% is a mean over trials of per-trial median listener WER, while the 43.75% is a median; say so or keep both labelled.

11. **minor: an internal inconsistency in the table.**
    - Text at fault: M07 "No language model | Language model in text decoders | – | standard".
    - Evidence: the cell's own usual approach differs from the target's choice, yet the verdict is `standard`. For voice synthesis (Wairagkar 2025, brain2voice 2.0) no language model is the norm.
    - Fix: set `field` to "No language model in voice synthesizers", or set the verdict to `not_applicable`.

12. **minor: the review misses an overreach in the target.**
    - Evidence: Table II places Card et al. [10] under "Autoregressive generation". Sec. IV says "Similar to previous neural decoding research [9], [10], our proof-of-concept implementation relied on autoregressive sequence generation." Card et al. is a CTC decoder, and the review's own Appendix places it among the non-autoregressive decoders.
    - Fix: add a bullet under "Where the claims outrun the evidence": the comparison column and the Sec. IV sentence mislabel [10] as autoregressive, which makes Table II look like a matched comparison.

13. **minor: the Whisper bullet gets the asymmetry wrong.**
    - Text at fault: "Table II sets Whisper transcripts of audio against the text output of Card et al. (p. 4); Whisper's language prior acts on one side."
    - Evidence: Card et al.'s decoder uses explicit n-gram/LLM language models, so both sides carry language priors of different kinds. The real asymmetry is an ASR transcription of synthesized audio against direct text decoding with an explicit LM.
    - Fix: reword to that.

14. **minor: the M12 known-item recall is circular.**
    - Text at fault (Appendix): "Known-item recall: 1.0 (10 of 10) for the decoders classified here".
    - Evidence: the seeds are the classified studies themselves (`known_item_recall_diffusion-latent-...` basis), so recall is 1.0 by construction.
    - Fix: drop this figure and keep the topic's 0.89 (8 of 9), or seed with decoders found independently, for example from the target's reference list ([9] Défossez 2023, [10] Card 2024).

15. **minor: process wording before the Appendix.**
    - Text at fault: "in the classified population".
    - Fix: "among earlier autoregressive brain-signal decoders (Appendix)".

Citations: the DOIs for refs 1-7, 9, 11 and 12 resolve to the stated titles, venues and pages (Crossref). arXiv 2407.07595 (Sato) and 2609.04455 (Brain2Speech-Net) match their titles. Jo et al. was online on 2025-12-01, Sci. Rep. 16:350; year 2025 is acceptable. The [concurrent] labels are right: brain2voice 2.0 posted 2026-07-06, one week before the target, and Brain2Speech-Net first appeared 2026-09.

Count: 15 findings (4 major, 11 minor).
