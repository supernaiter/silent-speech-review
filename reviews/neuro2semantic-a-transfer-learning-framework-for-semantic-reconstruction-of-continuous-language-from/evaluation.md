Evaluator: a language model separate from the writer

# Evaluation: Neuro2Semantic (Interspeech 2025) review

Version: the source text in the paper's wiki folder is the ISCA published version (pages 2920-2924, DOI 10.21437/Interspeech.2025-1010); arXiv v1 2506.00381 is dated 2025-05-31. Target version is correct. check_review.py run read-only: 0 FAIL, 0 WARN, body 6,974 characters.

Checked and correct: Table 1 values (0.195/0.079, 0.032/0.064, 0.056/0.068, random -0.245, SDs 0.062 and 0.053); the quotes "16+ hours", "low-data settings", "past sentences within the same conversation"; the 7.5 h plateau in Tang et al. (Fig. on training data: "plateaued after 7 scanning sessions (7.5 h)"); MapGuide MSE plus infoNCE masking (its Sec. 3); Semantic Bottleneck ADA target, SigLIP loss (Sec. 3.3) and "black-box components" (Sec. 5); BrainMosaic ZuCo-SR BERT-F1 0.4296 ± 0.0230 (Neuro2Semantic) and 0.4640 ± 0.0116 (BrainMosaic); all DOIs and arXiv ids match their titles, venues, years and pages (Crossref and arXiv API); prior/concurrent/later labels (window 2024-11 to 2025-11) are right for every cited work. Tang 2023 (LM candidates scored by an encoding model), Défossez 2022 (segment retrieval) and MindGPT (2309.15729, end-to-end visual fMRI-to-GPT cross-attention) do not invert a predicted sentence embedding, so they are not counterexamples to M07.

## Findings

1. **Major — M07 `ahead` by design misses a prior inside the review's own population.**
   Text at fault: "none inverts a predicted sentence embedding (Appendix)"; "absent from the 15 earlier decoders (Appendix) and ahead"; "Verdict: ahead by design".
   Evidence: BP-GPT, Chen et al., "Open-vocabulary Auditory Neural Decoding Using fMRI-prompted LLM", arXiv 2405.07840 (2024-05-13; ACM MM 2024), is one of the 15 included studies, binned as "neural features fed to a text generator". Its design is the same two-step idea: a text-to-text stage first trains GPT-2 to reconstruct a sentence from a text-derived representation (BERT last hidden state through a mapping network, "the prompt", its Sec. 3.2.1); an fMRI encoder of listened stories is then aligned to that text prompt with a contrastive loss (τ = 0.1, its Sec. 3.2.2, Eq. 10), and GPT-2 decodes the predicted prompt, with fine-tuning of GPT-2 on brain prompts compared as an option ("fine-tuning the GPT-2 may bring performance improvements"). That is a predicted text representation inverted by a decoder trained to invert it, with the generator optionally fine-tuned on brain-derived inputs, a year before the target. It was not among the papers read. What remains new in Neuro2Semantic is narrower: an off-the-shelf single-vector sentence embedding (ada-002) and an off-the-shelf iterative inverter (Vec2Text corrector), fine-tuned after a frozen alignment stage, a component swap, not a new route. Repetition is also thin (one dataset, no per-subject results, ablation in-domain only; see 2). By the rule that a novel component shown once is `standard`, and given BP-GPT, `ahead` does not hold.
   Fix: read BP-GPT (Sec. 3.2-3.4) as the deciding prior, move it to its own bin ("predicted text-derived representation decoded by a generator trained to invert it": 1 of 15) and change M07 to `standard`, rewriting the Verdict sentence, the M07 section, the table cell, `short` ("is new" goes) and the LinkedIn bullet ("The new part is the generator"). If the writer keeps `ahead`, it must state the narrower design (off-the-shelf sentence embedding plus pretrained iterative inverter fine-tuned on frozen-adapter outputs), name BP-GPT as the closest prior and state the repetition that supports it.

2. **Major — the repetition basis for M07 is overstated.**
   Text at fault: "Here the fine-tuned corrector raises BERTScore from 0.056 (adapter only) to 0.195 and BLEU from 0.068 to 0.079 (Table 1), across six story folds and a held-out-story test (Sec. 3.3)."
   Evidence: the ablation rows exist only in Table 1 (in-domain, Sec. 3.2). The out-of-domain test (Sec. 3.3, Fig. 2B) compares Neuro2Semantic, baseline and random only; it has no adapter-only or corrector-only rows, and its values are plotted, not given. The sentence reads as if the ablation gain were repeated on held-out stories.
   Fix: "Here the fine-tuned corrector raises BERTScore from 0.056 (adapter only) to 0.195 and BLEU from 0.068 to 0.079 on the in-domain folds (Table 1); the held-out-story test (Sec. 3.3, Fig. 2B) has no ablation."

3. **Major — the strongest confound is stated without the authors' own answer to it and without the corrector-only row.**
   Text at fault: "The strongest confound: the corrector is fine-tuned on earlier sentences of the test conversation, and no run gives it shuffled or brain-free input." and the third bullet of "Where the claims outrun the evidence".
   Evidence: the authors address this directly: "Our ablation studies confirm that the initial alignment phase is crucial for performance, rather than merely relying on language model capabilities" (Sec. 4). Table 1 also has "Neuro2Semantic - Corrector Only (Phase 2)" at BERTScore 0.100 ± 0.099 and BLEU 0.035 ± 0.045: the corrector without the alignment phase already scores about three times the re-run baseline's BERTScore (0.032)<!--calc-->. The paper never says what this row feeds the corrector, so it may or may not be the brain-light run the review says is missing. The review neither credits the authors' claim nor uses the row.
   Fix: quote the Sec. 4 sentence as the authors' position, then argue against it: the ablation shows alignment adds to the corrector (0.100 to 0.195) but does not separate brain information from conversation-topic learning, because the corrector-only input is unstated and no shuffled-input run exists. Add a question: "What is the input of the corrector-only model in Table 1?"

4. **Minor — BrainMosaic comparison: subset unnamed and task mismatch understated.**
   Text at fault: "on scalp-EEG reading data in 2026 the same decoder trails BrainMosaic, BERT-F1 0.4296 against 0.4640" (Verdict, `standing.today`, M07 State of the art).
   Evidence: 0.4296 against 0.4640 is ZuCo-SR only (BrainMosaic Table 3); on ZuCo-NR it is 0.3865 against 0.4423 and on ZuCo-TSR 0.4158 against 0.4431. These are BrainMosaic's re-runs of the released English model on reading EEG, a different task and signal from the target's.
   Fix: "on ZuCo-SR reading EEG, re-run by BrainMosaic's authors, it trails BrainMosaic, BERT-F1 0.4296 against 0.4640, and trails on the NR and TSR subsets too [3]"; in `standing.today` say it is another task, not a value on the target's task.

5. **Minor — M02 `standard` rests on one regression prior while the table shows the paper departing from a 14-of-15 usual design.**
   Text at fault: "The training target (M02) ... is standard: MapGuide regressed fMRI onto text embeddings a year earlier"; table "Tokens, phones, word features or speech latents, of 15 earlier decoders (14) ... standard".
   Evidence: MapGuide (its Sec. 3) is correct but is a regression design. The paper's actual design, contrastive alignment of listened-speech recordings to a frozen pretrained representation, has closer listened-speech priors: Défossez et al. 2022 (the target's own ref. [7]; CLIP loss toward frozen wav2vec 2.0 latents) and BP-GPT 2024 (contrastive alignment to a text-derived prompt, finding 1). The M07 inclusion rule (open text output) drops Défossez, which is irrelevant to the training target, so the M02 boundary is narrower than the slot needs.
   Fix: name Défossez 2022 and BP-GPT next to MapGuide as the priors that make the contrastive target `standard`, and say in the Appendix that M02 counts the M07 population and why Défossez is cited outside it.

6. **Minor — the significance point slightly overreaches.**
   Text at fault: "the BLEU lead, 0.079 against 0.064, sits inside sentence-level standard deviations of 0.062 and 0.053, and the stars in Table 1 test each model against the random control only".
   Evidence: the Table 1 caption is correct, but Fig. 2A's caption ("Significance is indicated with a star based on a paired t-test") does not say which pairs are tested, and overlap of per-sentence SDs does not decide a paired test.
   Fix: "no test of Neuro2Semantic against the baseline is reported: the Table 1 stars compare each model with random, and Fig. 2A does not name its pairs; the BLEU lead, 0.079 against 0.064, is small beside per-sentence SDs of 0.062 and 0.053."

7. **Minor — M12 `standard` sits uneasily with the review's own strongest confound.**
   Text at fault: table row M12 "standard", note "No brain-free or shuffled-input run".
   Evidence: the re-run baseline's own source, Tang et al. 2023, compares decoder output against a null distribution of language-model sequences generated without brain data. The control the review asks for is therefore present in the baseline lineage, and its absence here bears on the M07 conclusion.
   Fix: either state in the M07 section that Tang et al. used an LM-only null that Neuro2Semantic dropped, or, if at least three earlier listened-speech decoders with such controls can be named with the best one read, judge M12 `behind`.

8. **Minor — an inference stated as fact.**
   Text at fault: "fine-tuning lifts BERTScore from 0.056 to 0.195 (Table 1)" (Verdict), "0.056 (adapter only)".
   Evidence: Table 1 labels the row "Adapter Only (Phase 1)" and does not say that it decodes with the un-fine-tuned Vec2Text corrector.
   Fix: "the full model scores 0.195 against 0.056 for the adapter-only row, which presumably decodes with the pretrained corrector (Table 1)" or ask the authors.

9. **Minor — LinkedIn text inherits findings 1 and 3.**
   Text at fault: linkedin.txt "The new part is the generator: none of the 15 earlier decoders inverts a predicted sentence embedding" and "with no brain-free or shuffled-input run".
   Fix: mirror the changes from findings 1 and 3 (BP-GPT as the 2024 precedent; corrector-only row as the partial control with unstated input).

Count: 9 findings (3 major, 6 minor).
