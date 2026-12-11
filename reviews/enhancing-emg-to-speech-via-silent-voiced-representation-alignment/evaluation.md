Evaluator: a language model separate from the writer

# Evaluation: Enhancing EMG-to-Speech via Silent-Voiced Representation Alignment (isca-lee26v_interspeech)

Sources checked: target text (wiki `source/sc_text.txt`, ISCA proceedings pp. 5419-5423); MONA (arxiv-2403.05583, Sec. 4.3, Sec. 5, App. A.5 Table 7); SU-E2S reprint (doi-10.26092-elib.5498, Table 1); Diff-ETS (arxiv-2405.08021, Table I); GETS (isca-lee26r_interspeech, Tables 1 and 4); TAP-ETS (isca-han26f-tapets, Table 1); Lee, Oh, Lee 2025 (arxiv-2602.01879, Table I, Sec. IV); Hwang et al. 2026 (arxiv-2602.06460); Chen et al. 2025 (arxiv-2506.11862, Table IV); DiffMV-ETS (isca-scheck25_interspeech); Kashiwagi et al. 2023 (arxiv-2305.14203, Sec. 3.2); Mohapatra et al. 2025 (doi-10.18653-v1-2025.acl-short.56, Table 1); the GETS review draft in /home/user/lw/gets-guiding-emg-to-speech-synthesis-via-silent-speech-recognition/. DOIs checked against Crossref: all 10 DOIs and arXiv 2403.05583 resolve to the stated titles, venues, years and pages. No arXiv preprint exists for the target, GETS or TAP-ETS, so 2026-09 first public and the [concurrent] labels for GETS and TAP-ETS are right.

What holds: the target's numbers (25.14 ± 0.90, 26.75 ± 0.99, 27.78, 26.55, p=0.002, p=0.009, Table 2 rows, 98 utterances, 1,289 pairs, Whisper medium) match the paper. Every `<!--calc-->` value is right (0.60, 1.61, 1.01, 0.08, 0.03, 0.32, 0.45, 0.06). The counts 2 of 19 (23 labelled minus 4 unclassified; 10+4+2+1+2 = 19) and 7 of 8 (11 minus 3 unclassified) agree with the audit tables. No earlier unguided silent-EMG synthesis value on the Gaddy silent test is below 25.14%: SU-E2S 27.88% (and 25.74% for the released Gaddy model), Diff-ETS 30.0-35.2%, Lee et al. 2025 38.91-40.12%, Hwang et al. 2026 (channel subsets, 4-channel at 47% or more), DiffMV-ETS (EMG-VCTK corpus, CER), Chen et al. 2025 (voiced test, DeepSpeech). MONA/LISA's 12.2% and 21.66% are text recognition, a different task, and the review keeps them out of the standing as it should. "Level with the best" at publication is right. The numbers agree with the GETS review: 11.89%, 25.74%, 19.77%, unguided GETS 32.78%, and both reviews use the target as the source for the "about 1%" seed spread.

## Findings

1. **Major. The "today" standing is contradicted by a concurrent value for the unchanged baseline.**
   Text at fault: Verdict, "and no system without such guidance reports a lower value"; verdict.json `standing.today`, "no lower value without such guidance"; Appendix M12, "25.12% [[10]]" (given only as a list item).
   Evidence: TAP-ETS (same group, Interspeech 2026, [concurrent]) Table 1 gives "Gaddy [2] ... 25.12" WER with Whisper-medium on the same silent test set. That is one run of the unchanged Gaddy and Klein model with no guidance, and it is 0.02 points below the target's best 25.14%. Same-scorer values for that one baseline therefore run from 25.12% (TAP-ETS) to 26.75% (the target's 10-seed rerun). That 1.63-point range<!--calc--> is wider than the target's 1.61-point gain. The review's own headline point (gains inside run spread) gets stronger, but the current sentence is false.
   Fix: "today the [concurrent] GETS reaches 11.89% with use-time text guidance [3]; without guidance, the [concurrent] TAP-ETS scores the unchanged Gaddy and Klein model at 25.12% with the same scorer [10], so the best SVA system is level with, not ahead of, the baseline as scored elsewhere." Add the 25.12-26.75 range to the sentence on the rerun gain. Update `standing.today` and `basis` to match.

2. **Major. MONA's seed protocol is misreported.**
   Text at fault: M12, "MONA (2024) averaged 5 seeds on validation only [[4]]"; Appendix M12, "mean over training seeds 1 ([[4]], 5 seeds, validation)"; slots.json M12 note, "Seed averaging on this corpus dates from 2024".
   Evidence: MONA App. A.5 Table 7, "Validation and Test WER of crossCon+DTW 256k models", lists 10 training runs "differing only by initial seed", with test WER 20.72-22.54% (average 21.66%) and a validation-test Spearman correlation (rho 0.22, p=0.56). The 5-seed validation average (Sec. 5) is only one of MONA's two protocols. So in 2024 MONA already reported test-set spread over 10 seeds on this split, with validation-selected models. That is the target's protocol except for the paired test. The target's claim that the protocol "has not been investigated in previous studies" (Sec. 4.2) is weaker than the review says. Note that MONA is a recognizer, not a synthesizer.
   Fix: "MONA (2024) reported test WER for 10 seeds of one recognizer on this split (20.72-22.54%, App. A.5, Table 7) [4]". Change the audit basis and Appendix label to "10 seeds, test (5 seeds, validation, for ablations)". Keep M12 `standard`.

3. **Minor. The MONA precedent is described loosely.**
   Text at fault: Verdict, "MONA aligned silent-EMG latents with the parallel vocalized recording by DTW on the same corpus in 2024"; M03, "2 add an explicit silent-overt distance".
   Evidence: in MONA Sec. 4.3, DTW is computed between the silent-EMG latent and the parallel vocalized-EMG latent from the same encoder. That alignment then warps the vocalized audio latents and phoneme labels, and crossCon and supTcon (contrastive losses) are applied to them. MONA has no direct regression of silent onto voiced-EMG representations. The SVA loss is a direct L2 and cosine distance to voiced-EMG outputs and hidden states. The closest precedent for the output-level term is Kashiwagi et al. 2023 (KL between one model's silent and normal-speech predictions, Sec. 3.2.1).
   Fix: "MONA already aligned silent-EMG latents to the parallel vocalized-EMG latents by DTW and trained them contrastively against the warped audio latents (§4.3) [4]; a direct distance between one model's silent and normal-speech outputs dates from Kashiwagi et al. 2023 [9]." The verdict stays `standard`.

4. **Minor. The M12 population misses a study that reports spread over runs.**
   Text at fault: Appendix M12, "decoders ... evaluated on silent EMG of the Gaddy and Klein corpus"; "7 of 8 classified".
   Evidence: Mohapatra et al., ACL 2025 short (doi:10.18653/v1/2025.acl-short.56), decode unvoiced EMG from the Gaddy and Klein closed-vocabulary set and report WER mean ± SD over three folds (Table 1, e.g. 0.52 ± 0.05). plan.json limits the rule to the open-vocabulary corpus, but the published rule does not.
   Fix: either write "open-vocabulary" into the Appendix inclusion rule, or add the study as "spread over folds" (then 7 of 9 classified).

5. **Minor. Decoders the target cites are left out of both populations with no exclusion recorded.**
   Text at fault: Appendix M03 and M12 population lists.
   Evidence: the target cites Kanagachalam and Kim 2026 [20] (BSPC 112, 108700) and Chen et al. 2025 [8] (arXiv 2506.11862) as EMG decoders. Neither appears as included, excluded or unclassified. Chen et al. train and test on voiced EMG and score with DeepSpeech, so it can be excluded on that basis. Kanagachalam and Kim are cited by the target as having "considerably higher" WER.
   Fix: add an include or exclude decision for each, with its reason, to both audits.

6. **Minor. The body is over the length cap.**
   Text at fault: the body from `## Verdict` up to `## Appendix` is 7,144 characters without the calc markers (7,221 with them). The cap is 7,000.
   Fix: trim, for example the duplicated counts in the table (finding 7) and the last "What the field needs next" bullet.

7. **Minor. The table repeats its counts.**
   Text at fault: "Target transfer by time alignment only (10 of 19 classified) (10)"; "One value per system (7 of 8 classified) (7)".
   Fix: drop the parenthetical from slots.json `field` (for example "Target transfer by time alignment only"), or change it to "of 19 classified" so that the cell reads "(10 of 19)".

8. **Minor. The state-of-the-art cells use a different condition.**
   Text at fault: M03 cell "11.89% WER, text-guided, no cross-mode loss"; M12 cell "11.89% WER, text-guided".
   Evidence: GETS conditions synthesis on recognizer text refined by GPT-4 at use time. The target has no guidance (M07 differs). The rule is: same task and condition, else "–".
   Fix: use the best unguided value (25.12% for the Gaddy model, TAP-ETS [concurrent], Whisper-medium; earlier 25.74%, medium.en) or "–", and keep GETS in the prose.

9. **Minor. JSON and references contain process notes.**
   Text at fault: extra.json and <slug>.json `first_public`, "No preprint found; the ISCA DOI record dates the paper to the conference, 2026-09-27, so 2026-09 is used."; `outside_collection`, "... is labelled from its reprint in the 2026 Scheck dissertation ..."; Reference 2, "text reprinted in Scheck's 2026 dissertation".
   Fix: state data only, for example "First public 2026-09-27 (Interspeech 2026)". Drop the reprint provenance from Reference 2 and the JSON.

10. **Minor. The same group's earlier paper is not credited on the protocol claim.**
    Text at fault: M12, "Its statement about the works it cites (Sec. 2) is correct".
    Evidence: the target's own [10] (Lee, Oh, Lee, ICASSP 2025) "repeated 10 times" every experiment and used paired t-tests (Sec. IV-A3, IV-C). It repeated over sampled output voices, not over training seeds, and gave no variance. That makes the Sec. 2 statement literally true but makes the Sec. 1 claim ("an aspect that has not been previously addressed in ETS research") overbroad within the group's own work as well.
    Fix: add one clause: "its own earlier [Lee et al. 2025] already repeated runs and used paired t-tests, but over sampled voices, not seeds".

Count: 10 findings (2 major, 8 minor).
