Evaluator: a language model separate from the writer

Evaluation of deep-neural-network-frontend-for-continuous-emg-based-speech-recognition (wiki pid isca-wand16_interspeech). Source checked: papers/isca-wand16_interspeech/source/text.txt, which is the ISCA Interspeech 2016 article itself (sha256 0591aade…). Comparators checked in their source text: Telaar 2014 (sc_text.txt), Wand 2014 EMG-UKA, Deng 2014, Wang/Hahm/Mau SLPAT 2015, Wang/Hahm Interspeech 2015, Wand 2018, Benster 2024. All eight DOIs were resolved and match title, pages and year.

## Findings

1. **major. The standing rests on a development-set number tuned on the comparison sessions, and the held-out comparison is not shown.**
   Text at fault: Verdict sentence 1 "19.5% WER on the 12 trial sessions against 20.88% …, and about 23.0% over all 61 sessions against 22.82%"; `short` "Level with the best earlier EMG-UKA results (19.5% vs 20.88% WER on the same sessions)"; `standing.basis` "the paper improves on the trial sessions by 1.4 points".
   Evidence: the 12 trial sessions are the target's development set. The LDA cutoff (64 for BDPF-DNN) and the network shape ("after initial experiments", Sec. 5) were chosen on them (Sec. 3, 6.1, 6.3: "we use the optimal LDA cutoff dimensionality as determined on the development data"). Wand 2014 [3] used a fixed recipe: 12 LDA dimensions, eight BDPF streams and 120 leaves (Sec. 5.1-5.2). Telaar 2014 [2] reports the same eight-stream GMM setup on the same 12 sessions, 4 speakers and 108 words. So 19.5% vs 20.88% favours the target. The 23.0% pooled figure is also partly made of that tuned number. The calculation itself is correct: (12×19.5 + 49×23.8)/61 = 22.95. The clean held-out comparison is on the 49 evaluation sessions. If [2] and [3] share one recipe, the prior system's mean there is (61×22.82 − 12×20.88)/49 ≈ 23.3%, against the target's 23.8% (Table 2). On held-out sessions the DNN frontend is therefore level or slightly behind the best earlier GMM recognizer, not ahead by 1.4 points. "Level" is still a defensible label. But the `short` and the `standing.basis` present a tuned improvement as the evidence, and the parenthetical "(19.5% vs 20.88%)" contradicts the word "level".
   Fix: lead with the held-out figure, marked as an inference, e.g. "on the 49 held-out sessions 23.8% against about 23.3% implied by the group's 2014 results<!--calc-->; on the 12 development sessions, where its settings were tuned, 19.5% against 20.88%". Change `short` to something like "Level with the best earlier EMG-UKA recognizer on held-out sessions (23.8% vs about 23.3% WER) …". Update `standing.basis` to match.

2. **minor. The "silent articulography" precedent cites the wrong paper.**
   Text at fault: Verdict "the same hybrid had already been applied to silent articulography [[5]](#ref-5)".
   Evidence: [5] (SLPAT 2015) uses MOCHA-TIMIT, which is EMA recorded during audible speech and decoded without audio. The silently articulated EMA data with DNN-HMM is [9] (Interspeech 2015-522: "while they were silently articulating phrases"). The component section treats this correctly ("silent EMA recognition … [9]", "speaker-dependent EMA recognition … [5]"). The Verdict and `verdict.json.position` ("Wang et al. 2015") do not.
   Fix: in the Verdict, cite [9] for silent articulography, or write "to articulography, including silent EMA [9] and EMA from audible speech [5]". Both are prior (September 2015, 12 months before the target), so the label is right.

3. **minor. The M06 `ahead` (first demonstration for EMG) holds, but the repetition it rests on should be stated.**
   Evidence: I found no counterexample. A source-text search of the collection for EMG papers with DNN-HMM / hybrid / neural-network+HMM / tandem terms found no EMG word recognizer with neural emissions dated before 2016-09. The hits from 2015 and earlier are the two EMA papers, a 2008 lip-EMG thesis, and the InTech chapter 10.5772/60467, which covers isolated words only. Deng 2014 [7] uses SGMMs and names neural modelling only as future work. The authors' own 2014 network study was frame-level (target Sec. 2). The first-demonstration basis is sound, and it is correctly limited to EMG, since the EMA hybrid already existed. Rule 7 requires prior work only, which is met. The strict rules also ask which repetition supports `ahead`. The text gives "49 evaluation sessions with paired tests" but never says it is 7 speakers and one corpus with no repeated trainings.
   Fix: add one clause in the M06 section: "repeated over 49 held-out sessions of 7 speakers on one corpus, with no repeated trainings".

4. **minor. The state-of-the-art line for "today" omits the conditions that decide the result.**
   Text at fault: "today's best EMG word recognition, 3.7% WER, comes from another corpus [[4]](#ref-4)"; M06 "end-to-end recognition reaches 3.7% WER on audible EMG [[4]]".
   Evidence: 3.7% is test-set WER on vocal EMG of the Gaddy (2020) benchmark (Benster Table 3, "MONA LISA"). That benchmark has one speaker and an open vocabulary. The system is an ensemble of 10 models whose output goes through a fine-tuned LLM, and audio is used in training through cross-modal alignment. The number is right and so is the [later] label. But calling it "today's best EMG word recognition" without these conditions invites a like-for-like reading against a 108-word, 40-sentence, session-dependent trigram task.
   Fix: "3.7% WER on audible EMG of a single-speaker, open-vocabulary corpus with about 20 h per speaker, an ensemble of 10 models and LLM rescoring [4]". Mirror this in `standing.today`.

5. **minor. The recipe-difference sentence cites the target for a number that is not in it.**
   Text at fault: "The recipes differ (42 against 45 phones, about 100 against 120 tree leaves; footnote 2, Sec. 5)".
   Evidence: footnote 2 gives TD5 vs TD10 and 42 vs 45 phones, and Sec. 5 gives "around 100 state models per BDPF stream". The 120 leaves comes from [3] Sec. 5.2. Two further recipe differences are omitted: the feature (TD5 vs TD10, footnote 2) and the GMM BDPF LDA cutoff (22 in the target, Fig. 2/Sec. 6.1, against 12 in [3] Sec. 5.1).
   Fix: "(TD5 against TD10 features, 42 against 45 phones, LDA cutoff 22 against 12, about 100 against 120 tree leaves; footnote 2, Sec. 5, 6.1; [3])".

6. **minor. The body is over the length cap.**
   Evidence: from "## Verdict" up to "## Appendix" the text is 7,135 characters, or 7,069 with the calc markers removed. The limit is 2,500-7,000.
   Fix: trim about 150 characters. For example, drop the M06 sentence "The paper's 12.5% relative BDPF gain on the evaluation set is of that size", or shorten the third "What the field needs next" bullet, which repeats the "Hardly any loss" finding.

7. **minor. The wording in `short` implies intent.**
   Text at fault: "most of its gain is over a weakened baseline".
   Evidence: nothing in the paper shows that the baseline was deliberately weakened. It is a changed recipe (finding 5), and the authors say they chose TD5 because it gave "insignificantly better results" (footnote 2).
   Fix: "over a baseline weaker than the group's own 2014 recognizer".

## Points checked and found correct

- The abstract claim (32% vs 21%) is correct. The abstract does say "evaluation set Word Error Rate improvements of more than 32% relative on context-independent phone models". Sec. 6.1 gives the 32% as the development figure: 29.5% → 20.0%, 32.2% relative. On the evaluation set (Table 2) the gain is 33.6% → 26.5%, 21.1% relative. The review's figure, its calc marker and its location are correct. The abstract's companion "13% relative" for BDPF is also the development figure (22.5 → 19.5, 13.3%); the evaluation figure is 12.5%, so that one barely differs and needs no finding.
- Other arithmetic is correct: about 7% relative (6.6%); 2.7 points / 11% relative for phone DNN vs BDPF DNN; "most" of the 3.0-point gain recovered (1.62 points). The significance statement (two one-tailed paired t-tests only, p = 7.02×10⁻⁸ and 1.17×10⁻²) is correct, and the phone-DNN vs BDPF-DNN pair is indeed untested.
- Quotes "It is proven" (Sec. 6.2), "hardly any loss of accuracy" (Sec. 7) and the silent-speech closing claim (Sec. 7) match the paper. The authors' own caveats (audible-only, Sec. 3; DNN run variability, Sec. 6.1) are credited to them.
- Wand 2014 numbers 22.82% (small, Table 3) and 48.29% / 26.90% (silent / audible, multi-mode sessions, Table 4) match. Wand 2018 18.8% vs 30.6% matches. Deng 2014 uses SGMM. No later session-dependent EMG-UKA WER was found among the 34 collection papers that name the corpus; Toussaint 2026 reports probing WER only.
- Every DOI matches its title, pages and year. Ref [8] lacks pages (3167-3171), which is cosmetic.
- No banned or pipeline vocabulary appears before the Appendix. The Verdict has 5 sentences. `matched` and `n` are integers for M06 and null elsewhere. State-of-the-art cells are "–" except M06. There is no M12 section. English only.

Count: 7 findings (1 major, 6 minor).
