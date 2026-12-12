Evaluator: a language model separate from the writer

# Evaluation: Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans (isca-potamianos01_eurospeech)

Source checked: wiki `papers/isca-potamianos01_eurospeech/source/text.txt` (the Eurospeech 2001 article itself, DOI 10.21437/Eurospeech.2001-294 printed on page 1). Comparators read at the passages used: the 2000 workshop report (oa-W3099202502, Secs. 2, 5.1.3, Table 5.6, abstract/conclusion), Potamianos et al. AVSP 2003 (Sec. 5.4, Fig. 8), Lin and Harte 2025 (arXiv 2412.17129, Sec. IV-A). Gate run: check_review.py 0 FAIL, 2 WARN (10 papers read besides the target; reference 2 labelled [concurrent]); body 6,874 characters.

Points checked and found sound:
- Standing "new best at publication" (25.6% vs 35.21% WER, treating the workshop's 10 dB condition as 8.5 dB) is supported. The paper itself makes the equation twice: Sec. 1 puts the workshop's 27% relative gain "at an 8.5 dB signal-to-noise ratio", and Sec. 3 calls 8.5 dB "the 8.5 dB SNR condition considered in [14]". Training set (17,111 utterances, 239 speakers) and 26 held-out test speakers match the workshop (Table 2.1, Sec. 2). The 9.6-point lead and the equal 9.6-point audio-only improvement (48.10 to 38.5) are correct arithmetic.
- The human-vs-machine criticism is supported by the paper: machine on 1,038 utterances of 26 speakers (Sec. 3); listeners on 50 utterances of one speaker at -0.5 dB and 30 elsewhere (Sec. 4); matched training used for the comparison (Sec. 3, last paragraph); clean-trained gain about 4 dB HiLDA / 4.5 dB concatenation (Sec. 3); same utterance transcribed audio-only then audio-visual at -0.5 dB (Sec. 4); rising-SNR order in the five-SNR study (Sec. 4, footnote 1); per-listener range 45.9-81.7% (Sec. 4); no machine figure on the listener material. All quotes checked verbatim.
- All five DOIs match their titles, venues and years (Crossref).

## Findings

1. **Major. M06 `ahead` rests on a causal claim the review itself says is not separable.**
   Text: "the decoder (M06) is ahead because full decoding lifts HiLDA's relative gain from 24% to 34%" (Verdict) and "Verdict: ahead, by result on a matched task, split and training set" (M06).
   Evidence: two sentences earlier the M06 section says "'better trained models and the use of full audio-visual decoding' (Sec. 3) are not separated", and the paper gives no ablation (notes t41). The 24% and 34% relative gains are taken over different audio-only baselines (48.10% HTK lattice rescoring vs 38.5% IBM full decoding) and different acoustic models, so the rise in relative gain cannot be assigned to full decoding; relative gains change with the baseline. The system-level lead on the matched test set (9.6 points on 1,038 utterances) is large enough to earn `ahead` under rule (b), but the audio-only side improved by the same 9.6 points, so the share that belongs to the audio-visual decoder is not known.
   Fix: keep `ahead` (rule b, system lead on the same test set), but replace "because full decoding lifts ..." with an inference that says what is open, e.g. "ahead by result: the audio-visual system beats the best earlier value on the same test set by 9.6 points, though the audio-only system improved by as much, so the paper does not show how much of the lead full decoding contributes." Drop "because" in the Verdict as well.

2. **Major. The "today" half of the standing mixes metrics and tasks and implies that the 2001 system outranks current systems.**
   Text: "today the best figure on this task is the group's own [later] hybrid fusion, about 8 dB effective SNR gain against 6 dB here [3], and three current LRS2/LRS3 systems stay below 6 dB at the same 10 dB reference [4]".
   Evidence: (a) The publication standing is in WER; "today" switches to effective SNR gain, which measures how much vision adds, not how good the system is. (b) Lin and Harte (Sec. IV-A) use LRS2/LRS3, a different corpus and noise set, and state that "Auto-AVSR performing best in WER has the lowest effective SNR gain, while AVEC, with the worst WER, has the highest SNR gain." On their own evidence a smaller gain does not mean a worse system, so "stay below 6 dB" placed in the standing sentence reads like a ranking the source rejects. (c) The 2003 figure is supported (AVSP 2003 Sec. 5.4: "approximately an 8 dB effective SNR gain over audio-only ASR at 10 dB", Fig. 8, matched training, same corpus). It is the only later result on this proprietary corpus in the population.
   Fix: "today: the only later result on this corpus is the group's own [later] hybrid fusion, reported as about 8 dB effective SNR gain against 6 dB here, with no WER given [3]". Move Lin and Harte out of the standing and into M12 as a different-corpus use of the metric, with their caveat that the gain runs opposite to WER. Change `verdict.json` `standing.today` to match.

3. **Minor. The M12 State-of-the-art cell and line are not on M12's own step.**
   Text (table): "Machine only: 8 dB, same task (2003) [3]"; M12 section: "the effective SNR gain survives as a machine metric, about 8 dB on this corpus (2003) [3] and below 6 dB for three current systems (2025) [4]".
   Evidence: M12 here is the listener benchmark. A machine-only gain is the M06/system result, already in the M06 row. Format rule: state-of-the-art cells only for the same task and condition, else "–". The only later same-design work is at syllable or consonant level, which is a different task.
   Fix: M12 table cell "–" (or "Same design only at syllable level (2024) [9]" if the writer labels it as a different task). Keep the M12 section line to [9] plus the consonant study, and move the machine figures to M06.

4. **Minor. The M12 design claim needs the authors' own scope, and the right denominator.**
   Text: "none of 26 earlier recognizers tested listeners with audio in noise on its own material (Appendix)".
   Evidence: (a) Ten of the 26 are visual-only recognizers, which cannot run an audio-in-noise listener test by design, so the meaningful count is 0 of 16 audio-visual recognizers. (b) The authors scope their own claim to word level: "there exist none for audio-visual word-level recognition [11], [13]" (Sec. 1). Their ref. 11 (Robert-Ribes et al. 1996) and ref. 2 (Teissier et al. 1999, noisy-vowel recognition) compare audio-visual fusion models in noise with human vowel identification on French vowel stimuli. These are earlier machine-human comparisons with audio in noise below word level, and they are not in the population. Ref. 11 is named in the Appendix; ref. 2 is not. `ahead` by design still holds at word level and above.
   Fix: "none of the 16 earlier audio-visual recognizers tested listeners with audio in noise on its own word-level material (Appendix); vowel-level model-human comparisons in noise existed (the paper's refs. 2 and 11)". Add ref. 2 to the Appendix's list of the target's own references.

5. **Minor. The paper's own direct comparator, ref. [14], is never named.**
   Text: "The paper decodes directly with the workshop's HiLDA features (Sec. 2.2)."
   Evidence: Sec. 2 says "we use the automatic speechreading system reported in [14]" (Potamianos, Luettin and Neti, "Hierarchical discriminant features for audio-visual LVCSR", ICASSP 2001), and Sec. 3 compares against [14], not the workshop: "These results outperform the ones reported in [14]". ICASSP 2001 (May 2001) falls inside ±6 months of September 2001, so it is [concurrent] and does not change the prior-only standing. It is still the paper's named yardstick, and the Appendix counts 5 concurrent audio-visual recognizers without naming it.
   Fix: name [14] as [concurrent] in M06 and note that its noisy-condition figures are the workshop's lattice-rescoring numbers. Say "the HiLDA system of the paper's ref. 14, introduced at the 2000 workshop".

6. **Minor. One of the authors' own caveats is presented as the review's finding.**
   Text: "Noise-matched machine, untrained listeners. Sec. 5 uses HMMs retrained at each SNR ..."
   Evidence: the authors flag this themselves in Sec. 5: "For noisy audio, human WER degrades more slowly than in ASR (notice the use of FMN and matched training for the latter)." Rules require crediting authors' caveats. The review's added value is the 4 dB clean-trained figure and what it does to the "approximately equal" claim, and that part stands.
   Fix: begin the bullet with "The authors note the machine's matched training (Sec. 5) but do not carry it into the comparison: ...".

7. **Minor. A relative-gain figure is marked as own arithmetic but is the workshop's rounding.**
   Text: "34% with full decoding against 24% for HiLDA lattice rescoring and 27% for the workshop's best [1]<!--calc-->".
   Evidence: (48.10 − 36.99)/48.10 = 23.1%. "24%" is the workshop's own stated figure (Sec. 5.1.3: "This amounts to a 24% WER relative reduction"). 27% (26.8%) and 34% (33.5%) do check.
   Fix: write "23%" (computed) or "24% as stated in [1]", and keep the calc marker only on computed values.

8. **Minor. Imprecise wording in the Verdict.**
   Text: "the listeners on 30 to 50 utterances of one speaker heard in rising-SNR order" and "(§3-4)".
   Evidence: rising-SNR order applies only to the five-SNR study (30 utterances). The -0.5 dB study (50-utterance pool) uses one SNR, with audio-only then audio-visual on the same utterance. The conclusions being undone are in Secs. 5-6, and the review uses "Sec." everywhere else.
   Fix: "the listeners on 50 utterances of one speaker at -0.5 dB and 30 elsewhere, heard in rising-SNR order (Secs. 3-5)". Use "Sec." consistently.

9. **Minor. The target's own reference entry carries a chronology label.**
   Text: reference 2, "Target. [concurrent]".
   Evidence: the target is not concurrent with itself, and check_review warns ("reference 2 is [concurrent] but no citing line says so").
   Fix: remove "[concurrent]" from reference 2.

10. **Minor. Read count exceeds the budget.**
   Evidence: check_review WARN "10 papers read in full besides the target (budget 8)". Several of these are reference-only reads (Czap, Luettin 1996) that could be logged as read at the matching passage.
   Fix: reclassify or trim so the gate shows only the accepted warning, if any.

Count: 10 findings (2 major, 8 minor).
