Evaluator: a language model separate from the writer

# Evaluation: BrainStratify (arxiv-2505.20480)

Sources checked: the target arXiv v1 (2025-05-26, the wiki's sc_text.txt, sha256 7a774a9e...), Du-IN arXiv 2405.11459 (wiki), NeuroSketch arXiv 2512.09524 (wiki, v1 2025-12-10), MDM-Tent arXiv 2509.24700 (wiki, v1), the Du-IN-v2 bioRxiv v1 PDF text the writer kept outside the work dir, the bioRxiv API record for 10.1101/2024.10.16.618686 (v1 only, posted 2024-10-18, not published elsewhere), the arXiv API for 2505.20480 / 2406.03044 / 2512.09524, and Crossref for 10.52202/079017-2542. check_review.py on the final .md: 0 FAIL, 0 WARN, body 6,971 characters.

## What holds

- **Standing figures.** 66.35% (Table 3, BrainStratify-Fine MC) and 64.53% (Du-IN-v2 Table 2, "Du-IN-v2 (mae)"; abstract/Sec. 1 also give 74.72% syllables) are correct. Du-IN-v2 is bioRxiv v1, posted 18 Oct 2024. That is 7 months before 26 May 2025, so "prior" is right and the window boundary 2024-11-26 is right. Du-IN-v2 is not in the target's reference list (checked: no "Unleashing", no 618686).
- **Paired arithmetic reproduced.** Per-subject BrainStratify-Fine MC (Tables 22-24) against Du-IN-v2 (mae) (Du-IN-v2 App. I Tables 9-11): mean difference +1.83, paired SE 0.94, 8 of 12 subjects positive (subject 4 is +0.01), subject 3 −3.35. Syllables: +0.81, 10 of 12 subjects. 3.65 = 66.35 − 62.70 and 1.83 = 64.53 − 62.70 are both right. The means of the two papers' tables recover 66.35 and 64.53.
- **Same protocol.** Du-IN-v2 states the top-10 channels "selected according to train-set", an 80/10/10 split and six seeds. BrainStratify's per-subject Du-IN rows are identical to the Du-IN paper's own (e.g. 78.60/83.61/38.80/70.98), which supports a shared protocol.
- **M06 basis.** Du-IN-v2 introduces "Decoupling Product Quantization" with "4 parallel neural codexes (each consisting of 128 discrete codes)". A search of the Du-IN-v2 text finds no partial-correlation term, so calling it "the one new part" is right. The App. I quotes ("only minor performance drops", "reduces BrainStratify-Fine to Du-IN") are verbatim.
- **M05 quotes and numbers.** 57.79 / 58.24 / 53.51 are right (Table 2). "based on their performance in specific downstream tasks" is verbatim (Sec. 3.2). Fig. 1 varies labels for MC only, so "tested only with all labels" holds.
- **Other priors on the task.** A search for other 61-word Du-IN decoders turned up only Du-IN, Du-IN-v2, MDM-Tent (concurrent) and NeuroSketch (later). The web search found no other prior number. NeuroSketch's strongest re-run baseline is 39.4%. 2 of 2 prior decoders for M06 on this task appears complete.
- **NeuroSketch** 65.2% is verbatim (Sec. 3.2). It uses seed 42 (Table 7) and a 20% held-out test set (App. B). It came out more than 6 months after the target, so the [later] label is right.
- **Citations.** Every DOI and arXiv id matches its title. Du-IN NeurIPS 37, 79996–80033 is confirmed.

## Findings

1. **Major — M05 usual approach and count are built on the wrong population.** Text at fault: "**Usual approach:** Both prior decoders on the task (2 of 2, Appendix) rank channels by learned spatial weights on labelled training trials and keep the top 10", the table cell "Top 10 channels ranked on labelled training trials (2)", and in the Appendix "PopT [[5]] ... is outside this population."
   - **Evidence.** The design question for M05 is how an intracranial channel subset is chosen, and that question is not specific to the 61-word task. Limiting it to the two same-group papers that share one channel file gives a count of 2 that says nothing about the field. The target's own Sec. 1 names three channel-identification practices: BrainBERT's single-channel ranking [42], Mentzelopoulos et al. [25] and Du-IN [55].
   - **Unsupervised prior art the target compares against.** Its Table 2 runs prior unsupervised grouping methods: CCM [6], DUET [35] and PopT connectivity [5], which the authors credit in App. C.1. These are the deciding priors for the "label-free grouping" design, and all are earlier than the target. The rules ask for a single setting definition and for precedents counted from any signal when novelty is at stake.
   - **Fix.** Widen the M05 population to intracranial (sEEG/ECoG) decoders that select or group channels, with the target's cited [25], [42], [5], [6], [35] taken as candidates. Report the usual design with its denominator at the target's date, and name PopT/DUET as the prior label-free grouping designs. The verdict "standard" will probably stand, but on precedent ("label-free connectivity grouping existed in PopT/DUET; here it only matches supervised selection") rather than on 2 of 2. Otherwise set `matched` to null and drop "(2)" from the table.

2. **Minor — the M06 verdict reason ignores the syllable task, where the gain is beyond the paired spread.** Text at fault: "Verdict: standard: the design is the group's earlier one, and the gain over it is under twice its paired spread".
   - **Evidence.** Recomputed from target Tables 25-27 against Du-IN-v2 Tables 12-14: +0.81 points, paired SE 0.23 (about 3.5 SE), 10 of 12 subjects. The review gives the 0.8-point gain but not its spread, so a reader sees the word-task argument applied to both tasks.
   - **Fix.** Add the syllable paired SE<!--calc--> and say why it does not earn `ahead` under rule (b). For example, 0.8 points is below the per-subject seed standard deviations both papers report (about 0.3–3.8). Alternatively, restrict the sentence to the 61-word task.

3. **Minor — "same ... split and six seeds" states as fact what the papers only state as a shared protocol.** Text at fault: "64.53% for the same group's Du-IN-v2 under the same channels, split and six seeds" (Verdict; also `standing.basis`, "Same task, channels, labels, split and seeds on both sides").
   - **Evidence.** Du-IN-v2 is not re-run in BrainStratify. Both papers describe top-10 training-set channels, an 80/10/10 split and six seeds, and the target says splits and seeds are shared "across different models" only within its own experiments. That the seeds and split files are identical across the two papers is an inference, though a likely one given the identical Du-IN rows.
   - **Fix.** Write "under the same reported protocol (top-10 training-set channels, 80/10/10 split, six seeds)".

4. **Minor — the NeuroSketch comparison in the Verdict reads as like-for-like.** Text at fault: "it is still the highest reported value, above the [later] NeuroSketch at 65.2% [[3]]".
   - **Evidence.** NeuroSketch uses a 20% held-out test set, seed 42 and 2.5 s inputs (App. B, Table 7), not the 80/10/10 six-seed protocol. The M06 state-of-the-art line says this, but the Verdict's first sentence does not.
   - **Fix.** Write "above the [later] NeuroSketch's 65.2% on a different split and one seed".

5. **Minor — the concurrent decoder on the same task is never named, and the open item about it is wrong.** Text at fault: the Appendix "1 [concurrent]" (unnamed), and the verification_status entry "The concurrent MDM-Tent study reports per-subject results only, so it gives no pooled 61-word mean for the standing."
   - **Evidence.** MDM-Tent (Wang et al., arXiv 2509.24700, Sept 2025) gives all 12 per-subject means in Table 1. Their mean is 59.1%<!--calc-->, against its own Du-IN re-run of about 52.0%, so its conditions do not match Du-IN's 62.70%. It does not threaten the standing, but it is a 61-word sEEG decoder on the Du-IN data inside the ±6-month window.
   - **Fix.** Name it in the Appendix as [concurrent] with its mean and the note that its Du-IN baseline is not reproduced. Correct or delete the open item.

6. **Minor — ECoG task wording is attributed inaccurately.** Text at fault: "App. A has the participant speak aloud; App. B.3 describes attempted speech."
   - **Evidence.** App. A itself says both "the subject attempts to speak individual words from a 62-word set" and "instructed to speak the word aloud". B.3 says "attempts to speak".
   - **Fix.** Write "App. A says both 'attempts to speak' and 'speak the word aloud'; App. B.3 says 'attempts to speak'."

7. **Minor — the Brain Treebank window change is presented as PopT-specific.** Text at fault: "PopT is re-run with a 4 s window instead of its 5 s (App. B.2)".
   - **Evidence.** App. B.2: "we narrowed the analysis window to [-2.0,2.0]s around word onset (vs. PopT's [-2.5,2.5]s)". The window is narrowed for every model, which is why no number in Table 4 is comparable with PopT's published values.
   - **Fix.** Write "The analysis window is narrowed from PopT's 5 s to 4 s for all models (App. B.2)".

8. **Minor — the authors' own explanation of the small partial-correlation ablation is left out.** Text at fault: "the one new part, the partial-correlation term, causes 'only minor performance drops' when removed, by their account."
   - **Evidence.** App. I attributes the small drop to separate initialization of each sub-quantizer's projection, "which mimics the regularization effect of Lpc". The review should credit that caveat to the authors.
   - **Fix.** Append "which they attribute to separate initialization of the sub-quantizer projections mimicking the term (App. I)". In "What the field needs next", ask for the ablation with shared initialization.

9. **Minor — PopT venue.** Text at fault: reference 5, "*arXiv preprint*, 2024."
   - **Evidence.** PopT (arXiv 2406.03044, v1 2024-06-05) appeared at ICLR 2025.
   - **Fix.** Cite it as ICLR 2025, keeping the arXiv id, or keep the preprint with "(ICLR 2025)".

Count: 9 findings (1 major, 8 minor).
