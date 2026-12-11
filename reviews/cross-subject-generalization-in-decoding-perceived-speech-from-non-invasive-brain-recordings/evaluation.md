Evaluator: a language model separate from the writer

# Evaluation: cross-subject-generalization-in-decoding-perceived-speech-from-non-invasive-brain-recordings (arxiv-2608.22420)

Version check: the wiki source is arXiv 2608.22420v1 (2026-08-23), sha256 recorded in the source manifest, and it is the target article. All Table II, III, V numbers, the §IV-F4 percentages (7.5%, 15.6%), the zero-shot 21/47, the CL-CS margins (6.8, 15.4, 15.8), the PESA gains (11.0, 13.8, 4.6), the pooled gaps (8.6, 3.9, 0.7; 1.7, 2.5, 6.1) and the Défossez et al. ablation (17.7 to 15.4 on Broderick, Table 3; 1,842 Broderick test segments, Table 1) match their sources. The Bollens et al. quote ("the most realistic case would be finetuning the model with a completely new subject") and the Soman et al. subject-independent Broderick evaluation are confirmed at the passage. DOIs for [2], [4], [5], [6], [7], [9] resolve to the stated titles; arXiv 2309.16457, 2412.17829, 2609.30832 match their titles (2609.30832 v1 is 2026-09-25, so [concurrent] is right).

## Findings

1. **major** — M03 design count is wrong: VLAAI already pretrained on other listeners and fine-tuned on held-out listeners.
   Text at fault: "0 fine-tune a pretrained model on a held-out listener (Appendix)"; "Earlier heard-speech work fine-tuned only listeners seen in training"; Appendix "pretraining on other listeners plus fine-tuning on the held-out listener 0 of 16 (VLAAI and Bollens et al. fine-tune seen listeners only)"; Verdict "absent from 16 earlier heard-speech EEG and MEG decoders"; claims section "What is new is fine-tuning with the new listener's data"; slots.json M03 note "0 of 16 adapt to a new listener".
   Evidence: Accou et al. [6] (pmc-9842721-vlaai, abstract and "Finetuning" subsection): "the subject-independent VLAAI network was finetuned for 26 holdout subjects to obtain subject-specific VLAAI models. With 5 minutes of data or more, a significant performance improvement was found, up to 34% (from 0.18 to 0.25 median Pearson correlation)"; trained on 80 subjects, holdout set of 26 unseen during training; Fig. 7 sweeps 1 to 120 minutes of fine-tuning data. This is the target's two-stage protocol in heard-speech EEG, first public 2022 (bioRxiv), and the target cites VLAAI as a baseline. The main-text keyword expression missed it because it requires "fine-tun… on the … held-out subject" and VLAAI writes "finetuned for 26 holdout subjects".
   Fix: count VLAAI as 1 of 16 for pretraining-plus-fine-tuning on held-out listeners (it is also a held-out zero-shot design; say how double designs are counted); state that the scheme is prior within heard-speech EEG since VLAAI 2022 [6], not only in imagined speech [4]; drop "What is new is fine-tuning with the new listener's data" and "Earlier heard-speech work fine-tuned only listeners seen in training" (true of Bollens [9] only); correct the Appendix parenthesis, the slots note and the Verdict sentence. M03 stays standard, now on a within-population prior. Widen the keyword expression with "holdout", "finetuned for", "subject-specific" and rerun the recall sample.

2. **major** — Standing and "today" omit the same group's prior result on the only shared measure where CPSD has a number, and it is higher than CPSD.
   Text at fault: Verdict "the same group's [concurrent] SICMD scores CPSD at 71.9% Top-10 on another dataset [3]"; M03 State of the art "82.7% against 71.9% Top-10 for CPSD [3]"; verdict.json `standing.today`; "No earlier result shares CPSD's measure".
   Evidence: SICMD Table 1 (arxiv-2609.30832, same split protocol, 128 test samples, Top-10) lists fMMF 72.6 ± 16.1 and ConvConcatNet 68.9 ± 12.1 next to CPSD 71.9 ± 14.9. fMMF is Zhang et al., ICASSP 2025 (target ref [19]; first public by April 2025, prior), ConvConcatNet is Xu et al., ICASSPW 2024 (target ref [25], prior). So on the Wang et al. 2022 Chinese MEG set, the group's own earlier (MEG+fMRI, intra-subject) method beats CPSD and its earlier MEG-only encoder is 3 points behind; both are prior results scored under the same Top-10/128 measure. Separately, the audit drops Zhang 2025, Wang 2026 (TNSRE) and Xu 2024 from the prior population because they have no source text in the collection, against the rule to count same-group priors and to count known studies without source text.
   Fix: in the first Verdict sentence and `standing.today`, add that on the SICMD dataset CPSD (71.9%) sits below the group's prior fMMF (72.6%, adds fMRI, intra-subject) and above its prior ConvConcatNet (68.9%), labelled as a different-input comparison; add the three same-group decoders to the population (as having no source text, design from the citing passage where available) and restate denominators.

3. **minor** — The target's choice of the Défossez encoder is undercut by the same group's ConvConcatNet, not mentioned.
   Text at fault: none (missed point). Paper §IV-F1: "Brainmagic demonstrates superior performance compared to the other model architectures ... These results validate our choice of the Brain Encoder."
   Evidence: SICMD §3.3.1: "ConvConcatNet achieves a Top-10 accuracy that is 9.1% higher than Brainmagic" on MEG; ConvConcatNet is the target's own ref [25] and is absent from Table II.
   Fix: add one bullet under "Where the claims outrun the evidence" citing [3].

4. **minor** — "Needed next" asks for an experiment VLAAI already ran for envelope reconstruction.
   Text at fault: "accuracy against the new listener's labelled minutes, down to zero."
   Evidence: VLAAI Fig. 7, 0 to 120 minutes of fine-tuning on unseen listeners (finding 1).
   Fix: keep the request but tie it to [6] ("as VLAAI did for envelope reconstruction").

5. **minor** — The question on minutes of new-listener data is answerable from the paper and hides a practical point.
   Text at fault: "How many minutes of the new listener's data does personal specialization use?"
   Evidence: §IV-D 70/10/20 split by trials applied to target data; Table I durations: Armeni 30.0 h / 3 subjects, PKUEEG 68.1 h / 25, Broderick 19.2 h / 19. 70% gives about 7 h, 1.9 h and 42 min of labelled target data per listener<!--calc-->.
   Fix: state these figures (marked as own arithmetic, assuming equal duration per subject) as a finding that "personal specialization" on Armeni uses about seven hours of the new listener's labelled data; drop or narrow the question.

6. **minor** — The Base/Brainmagic Broderick value equals Défossez et al.'s published pooled value to the decimal, unremarked.
   Text at fault: "with target-only training PESA moves Broderick by 0.4 points (18.1 vs 17.7%)".
   Evidence: target Table II/III/V Brainmagic and Base on Broderick 17.7 ± 7.1 (target-only, 128 candidates); Défossez et al. Table 2/3 Broderick 17.7 ± 0.6 (pooled, 1,842 candidates, SD over 3 seeds). The protocols differ, so an identical mean is either a coincidence or a copied number.
   Fix: add to Questions: "Is the Broderick Brainmagic value (17.7%) your re-run under target-only training on 128 candidates, or taken from Défossez et al.?"

7. **minor** — "never mentions" overstates.
   Text at fault: "whose encoder the paper copies but whose spatial layer it never mentions."
   Evidence: §III-B1: "D is set to 270, consistent with [4]" — the paper takes the virtual-channel count from Défossez et al. without naming the spatial attention layer.
   Fix: "takes the 270 virtual channels from [2] but never names or compares its spatial attention layer."

8. **minor** — "emotion-recognition method" is right for CL-CS, but LinkedIn generalises it.
   Text at fault (linkedin.txt): "The abstract's large margins are against emotion-recognition baselines".
   Evidence: the 6.8/15.4/15.8 margins are CPSD minus CL-CS only (Table II); CL-CS is ref [43], an emotion-recognition paper.
   Fix: "against CL-CS, an emotion-recognition method".

9. **major** (LinkedIn) — The LinkedIn post repeats the error of finding 1.
   Text at fault (linkedin.txt): "New for this task is fine-tuning on the new listener, a recipe imagined-speech EEG used in 2021."
   Evidence: finding 1 (VLAAI 2022 fine-tuned on 26 held-out listeners).
   Fix: "Fine-tuning on the new listener is not new either: VLAAI did it for heard-speech EEG in 2022." The other LinkedIn numbers (39.9 vs 39.2; 61.3 vs 52.7; 17.7 among 1,842) match the review and the paper.

10. **minor** — Body length over the cap.
    Text at fault: whole body from "## Verdict" to "## Appendix".
    Evidence: 7,233 characters (7,167 without the calc markers) against the 7,000 maximum<!--calc-->.
    Fix: trim; the fixes above should replace, not add, text (e.g. shorten the M03 "Outside heard speech" paragraph once VLAAI carries the prior).

11. **minor** — Table cell renders the count twice.
    Text at fault: "Held-out listeners without their data (9 of 16) (9)" and "Fixed sensor vector (12 of 16) (12)".
    Evidence: the `field` value already holds "(9 of 16)" and the renderer appends `matched`.
    Fix: drop the parenthetical from `field` in slots.json.

12. **minor** — Process notes in JSON.
    Text at fault (extra.json verification_status.open_items): "cannot be settled from the paper", "are absent from the collection and are not in the population", "is from the arXiv v2 text".
    Evidence: writer lessons ban process notes in JSON values.
    Fix: rewrite as paper-facing open items (e.g. "Whether Base and Brainmagic keep the Fourier spatial attention is not stated.") and move population notes to the Appendix.

13. **minor** — Citation page range.
    Text at fault: ref 4 "IEEE Access, 2021, 9, 135370–135385".
    Evidence: DOI 10.1109/ACCESS.2021.3116196 gives pages 135371–135383.
    Fix: correct the pages in the .md and .bib.

Count: 13 findings (3 major: 1, 2, 9; 10 minor).
