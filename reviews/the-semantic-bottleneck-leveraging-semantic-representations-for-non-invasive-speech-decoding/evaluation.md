Evaluator: a language model separate from the writer

# Evaluation: The Semantic Bottleneck (arXiv:2609.10296)

Scope checked: review .md, verdict.json, slots.json, <slug>.json, M02 audit, claims.md, linkedin.txt; target text (wiki arxiv-2609.10296, v1 of 9 Sep 2026); arXiv v2 (7 Oct 2026) compared with v1: only two reference-list author names changed, no number changed. Every number in the Verdict, M02, M07, the claims section and the table was checked against Table 1-4, Fig. 3, Sec. 3.2, 3.4, 4.1, 5 and Appendix C, and the [3] numbers against Jayalath et al. 2025 Table 3. Those all match, and the <!--calc--> arithmetic is correct: 0.039/0.025 BLEU-1, 0.041/0.022 ROUGE-1, 0.011 vs 0.026, 4.7 and 2.6 absolute points, 0.0034, 0.014, 0.10. The body is 6,850 characters before the Appendix. No banned wording was found before the Appendix.

## Findings

1. **Major: a non-invasive prior with the same design is missing, so the novelty boundary is wrong.**
   Text at fault:
   - Verdict: "Neuro2Semantic used the same embedding space and corrector on intracranial recordings in 2025".
   - M02: "Two direct priors are not cited" and "New are the transfer to MEG and the selection tests".
   - Appendix: "Cross-signal design priors outside the population: Neuro2Semantic (intracranial, 2025) and Mind Captioning" and "Recall sample: 30 inversion-keyword records outside the population, none with the design".
   - Audit note: "Among brain decoders in the whole collection the inversion keywords match the target and Neuro2Semantic only".

   Evidence:
   - Feng & Nie, "Brain2Text Decoding Model Reveals the Neural Mechanisms of Visual Semantic Processing" (arXiv:2503.22697, v1 March 2025; wiki arxiv-2503.22697) maps fMRI (NSD, 4 subjects) to sentence-level text-embedding-ada-002 vectors and decodes them with Vec2Text. The text says "an nonlinear encoder that transforms fMRI signals into sentence-level embeddings, and a decoder called Vec2Text"; the ada-002 model is named at its line 167. This is the target's embedding space and inverter on a non-invasive signal, 18 months earlier. It is among the 39 inversion-keyword records, where it was excluded as "visual stimuli". The 30-record recall sample missed it, and the audit's absence note is false.
   - Li et al., "Assembling the Mind's Mosaic" (arXiv:2601.20447, Jan 2026, prior by the review's own window) runs Neuro2Semantic (ada-002 plus a fine-tuned Vec2Text corrector) on scalp EEG as a baseline (its App. C.3).

   The `standard` verdict stands and is stronger, but what the review says is new is overstated.

   Fix:
   - Add Feng & Nie 2025 [prior; fMRI, image viewing] to the Verdict sentence, M02 ("Three close priors are not cited") and the Appendix list of cross-signal design priors.
   - Reword the novelty: "the ada-002 plus Vec2Text route had already been run on fMRI (image viewing, 2025) and intracranial recordings of listened speech (2025); new here are MEG, listened speech and the selection tests".
   - Correct the audit recall note and record that the design was found among the 39 inversion-keyword records.

2. **Major: the word-aligned comparator is credited to the target's authors and never cited.**
   Text at fault:
   - Verdict: "its BLEU-1 of 0.100 trails their word-aligned decoder at 0.190".
   - Verdict: "the word-aligned decoder's 0.026".
   - verdict.json `prior_best`: "word-aligned decoder re-run, BLEU-1 0.190".

   Evidence: the 0.190 BLEU-1 and 0.820/0.794 BERTScore rows in Table 3 are "d'Ascoli et al.", the target's re-run of d'Ascoli et al. 2024, "Decoding individual words from non-invasive brain recordings across 723 participants" (arXiv:2412.17829). It is cited in target Sec. 2 and Sec. 4.1. "Their" reads as the target authors' own decoder, and the review has no reference for d'Ascoli. The review's own concurrent reference [12] also finds that this decoder's gains are "largely reproducible without any brain data": 22.0% balanced accuracy on synthetic signals against 22.3% on real recordings (abstract). That bears directly on using it as the bar.

   Fix:
   - Write "trails the authors' re-run of d'Ascoli et al.'s word-aligned decoder at 0.190 [n]" and add the reference, labelled prior.
   - In M02 or the claims section, add one sentence: concurrent work finds that this decoder exploits word-timing cues [12]. The target's own noise control (BLEU-1 0.190 to 0.072) suggests the re-run is less affected.

3. **Minor: state of the art "today" leaves out the strongest result on the same participant.**
   Text at fault:
   - M02: "**State of the art:** ... on LibriBrain the best text results are word-aligned, BLEU-1 0.25 and BERTScore 0.80 to 0.81 with a 250-word set (2025)".
   - verdict.json `"today": null`.
   - Verdict: "nothing later reports this split". By the Appendix window, [later] starts in 2027-03, so this is empty by construction.

   Evidence: [12] (arXiv v1 30 Sep 2026, concurrent) reports 65.6% WER (k=1) and 36.6% (k=5) on LibriBrain100 subject 0, the same participant, on a 100-sentence clinical core set, word-aligned, with LLM rescoring (its Table 2). [3]'s WER is 0.90 to 0.91. The review mentions [12] only in the Appendix.

   Fix:
   - Add [12] to the M02 state-of-the-art line with its conditions: concurrent, same participant, different test sentences, word timing given, LLM rescoring, WER only.
   - Fill `today`, for example: "no other result on this split; concurrent same-participant word-aligned decoding reaches 65.6% WER on another sentence set".
   - Change "nothing later" to "no prior, concurrent or later work".

4. **Minor: internal inconsistencies in the embedding-selection evidence go unremarked, while the review presents that evidence as the paper's novelty.**
   Text at fault: M02, "ADA has length bias 0.432 against 0.819 for SONAR (Table 1)".

   Evidence:
   - Length bias: Table 1 gives ADA 0.432, SONAR 0.819, T5 0.569. Figure 8 gives "Length Bias = 0.521" (ADA), "0.903" (SONAR) and "-0.550" (T5).
   - Expressivity: Table 1 gives ADA 0.888 ± 0.031, but Figure 2 marks 0.897.
   - Soft reversibility: Table 1 gives ADA 0.925, SONAR 0.902, T5 0.333. Figure 9 shows R² = 0.902, 0.993 and 0.333, so ADA's 0.925 does not appear there.

   Fix: add a bullet to "Where the claims outrun the evidence" saying that the selection criteria disagree between Table 1 and Figures 2, 8 and 9. Ask which values the choice of ADA used.

5. **Minor: the MapGuide loss analogy is overstated.**
   Text at fault: "mean-squared plus InfoNCE losses [5], the pairing of the invariance and contrastive terms here (Eqs. 1-2)".

   Evidence: the target's contrastive term is a sigmoid SigLIP loss (Eq. 1, Sec. 3.3), which "formulates predicted–target matching as independent pairwise classification rather than a batch-wise softmax objective". It is not InfoNCE, and the target adds variance, covariance and cosine terms.

   Fix: "a regression-plus-contrastive pairing that the target repeats with a sigmoid contrastive term (Eqs. 1-2)".

6. **Minor: several reference venues are out of date or wrong.**
   - [2] BrainECHO: arXiv journal_ref "Findings of the Association for Computational Linguistics: ACL 2025, pages 2762-2778".
   - [5] MapGuide: NAACL 2024 (Long Papers), doi:10.18653/v1/2024.naacl-long.211.
   - [6] BrainLLM: Communications Biology 2025, 8(1):346 (arXiv journal_ref).
   - [9] Wang et al.: ICASSP 2024, doi:10.1109/ICASSP48485.2024.10448281.
   - [11] Mind Captioning: Crossref lists the bioRxiv DOI as a preprint of Science Advances doi:10.1126/sciadv.adw1464 (2025).

   All arXiv ids and DOIs given do match their titles, including 2609.40359, 2505.13446, 2403.01748 and the Interspeech and EMNLP DOIs.

   Fix: give the published venues, keeping the first-public year for the prior/concurrent labels.

7. **Minor: the M07 usual-approach sentence misdescribes part of the population.**
   Text at fault: "the 16 earlier decoders generate text with a language model or recognizer conditioned on brain features".

   Evidence: by the Appendix's own split, 3 of the 16 score language-model candidates against brain-derived features, 1 steers toward a regressed embedding and 1 rescores word classifications. Those 5 are not generators conditioned on brain features.

   Fix: "all 16 generate or select text with a language model or recognizer guided by brain features; none inverts a predicted sentence embedding".

8. **Minor: the table cell is malformed.**
   Text at fault: M02 row, "Neural features fed to a text generator (of 16) (8)".

   Fix: set the `field` text to "Neural features fed to a text generator" so the count renders as "(8 of 16)", or the equivalent.

9. **Minor: the published JSON contains process notes.**
   Text at fault, in <slug>.json `verification_status`:
   - "BrainECHO has no source text in the collection; ..."
   - "The attribution finding rests on the cited title and arXiv number ..."
   - "DOIs of all references resolve at doi.org."

   Fix: drop these entries, or restate them as facts about the paper, for example "BrainECHO numbers are the target's re-run (Table 3)".

10. **Minor: linkedin.txt carries findings 1 and 4.**
   Text at fault:
   - "The same embedding-plus-inversion route was used on intracranial recordings (Neuro2Semantic, 2025) and MapGuide (2024) ...; neither is cited".
   - "What holds: a careful choice of embedding space".

   Evidence: Feng & Nie 2025 already ran ada-002 plus Vec2Text on fMRI (finding 1). The embedding-selection numbers disagree between Table 1 and Figures 2, 8 and 9 (finding 4). The other LinkedIn numbers match Table 3 and [3] Table 3: 0.830/0.828, 0.100/0.190/0.25, 0.002 within spread, BLEU-1 and ROUGE-1 surviving noise. The 0.190 is unattributed there, which is acceptable.

   Fix: add Feng & Nie (fMRI, 2025) to the priors sentence ("none is cited"). Replace "a careful choice of embedding space" with "an explicit test of candidate embedding spaces, though its numbers disagree between table and figures".

Count: 10 findings (2 major, 8 minor).
