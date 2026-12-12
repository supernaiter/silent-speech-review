Evaluator: a language model separate from the writer

# Evaluation: how-many-bytes-can-you-take-out-of-brain-to-text-decoding (arxiv-2405.14055)

Sources checked: wiki `papers/arxiv-2405.14055/source/text.txt` (arXiv v1, 2024-05-22); Tang et al. 2023 (`doi-10.1038-s41593-023-01304-9/source/sc_text.txt`); MapGuide (`arxiv-2403.17516`, Table 1 and Sec. 4.3); BrainLLM (`arxiv-2311.09889`, Suppl. Table 15); LISA (`arxiv-2403.05583`); the published topic tables `components/M06/closed-loop-intracranial-speech-decoder-ensembling.json` and `components/M06/fmri-language-decoder-with-pretrained-language-model.csv` (origin/main); Pereira et al. 2018 (Nat Commun PDF, Methods "Decoding methodology"); Sun et al. 2019 (AAAI text); UniCoRN (arXiv 2307.05355 abstract); Crossref for the three DOIs.

Checked and correct: every Table 1 value and the arithmetic built on it (3.6 = 19.6 - 16.0; +3.0/+3.2/+4.8; 1.5 = 17.5 - 16.0; 5.3 = 22.8 - 17.5; 3.2 and 1.7); the Sec. 3.1 quote "the benefit of 20 runs of MBR is only 2.1σ for GPT-1 on average, whereas it is 5.3σ for Llama-2"; Llama-3 8B for Sec. 3.2 (Sec. 2.3.2); S1 omitted from Fig. 3; 11.1 vs 13.9 bits for S3; >140,000 distractors; ~500 A100-hours per 15-min scan; coordinate-descent context windows and floor-function regressors on the test data (Sec. 2.3.2); Tang et al. beam width 200, 200 null sequences, percentile rank 0.85-0.91, repeat averaging (Fig. 4c); MapGuide S3 BERTzs 16.57 vs Tang 15.21; BrainLLM S3 METEOR 0.2180; all three DOIs, titles, volumes and pages match Crossref; MapGuide (2024-03-26) correctly [concurrent].

## Findings

**1. major — standing: "own measure" is wrong, and the `today` slot is filled with a concurrent, single-subject value.**
Text at fault (Verdict sentence 1, verdict.json `position`/`today`/`basis`, `short`, linkedin.txt): "set a new best on its own measure ... today the nearest comparator is the [concurrent] MapGuide's 16.57 for S3"; `"today": "no matched value; nearest: 16.57 for S3 under MapGuide's own normalisation"`.
Evidence: the measure is not the paper's own. Sec. 2.2 takes it from Tang et al. ("quantified by comparing the decoder predictions ... [8]"; window BERTScore scored as SD above language-model-only null sequences), and MapGuide uses the same construct (BERTzs, 200 random sequences, Sec. 4.3). The comparison with 16.0 is like-for-like: same story, same three listeners, same scorer, same pipeline, and the earlier decoder re-run. So "new best" holds as a matched comparison, and calling it "its own measure" undercuts it without cause. What does not carry across papers is the absolute value: MapGuide's re-run of Tang gives 9.53 / 7.79 / 15.21 where this paper's gives 14.6 / 14.6 / 18.7. The `today` field names a concurrent paper (first public 2024-03-26, two months before the target), not a later one. It also quotes only S3, the subject where MapGuide's figure comes closest. MapGuide reports all three listeners (13.81, 12.36, 16.57). Against each paper's own Tang re-run, MapGuide gains about 31% on average (9% for S3), while this paper gains 44% (40% for S3)<!--calc-->. That supports the standing, and the review leaves it out. Tang & Huth 2025 (later, same lab, same scoring) is cross-participant, so it is not a matched value either.
Fix: Verdict sentence 1: "When it appeared, the decoder set a new best on the Tang et al. story-level measure for the three listeners: BERTScore 23.0 standard deviations above a brain-free null on average (21.4, 21.4, 26.1), against 16.0 (14.6, 14.6, 18.7) for the Tang et al. decoder re-run on the same story (Table 1). No later decoder reports a matched value; the [concurrent] MapGuide gains 31% over its own Tang re-run (13.81, 12.36, 16.57) where this paper gains 44%." Set `today` to "no later matched value", and move MapGuide into `basis` with all three subjects. Make the same change in `short` ("on the Tang et al. measure"), the row/JSON summaries and linkedin.txt ("on the paper's own measure").

**2. minor — M06 count: the 3 unclassified prior studies can be classified, and all three use one fitted decoder.**
Text at fault (Appendix M06): "one fitted decoder 3 of 3 prior studies with text, ensemble 0 of 3; 3 prior studies outside the collection are unclassified"; table "One fitted brain model (3)"; slots.json `n: 3, matched: 3`; Usual approach "None of the 3 earlier fMRI language decoders with available text".
Evidence:
- Pereira et al. 2018 (doi:10.1038/s41467-018-03068-4), Methods "Decoding methodology": "Each dimension is predicted using a separate ridge regression ... Each decoder was trained on images reduced to a subset of 5000 voxels". This is one ridge decoder per subject, with no model averaging.
- Sun et al. 2019 (AAAI 33:7047): one regression or similarity decoder per subject and sentence representation, under 5-fold cross-validation over passages. Their "averaging" refers to sentence-embedding models, not to combining decoders.
- UniCoRN 2023 (arXiv 2307.05355): a single fMRI encoder feeding a pretrained language-model decoder, with no test-time ensembling in the abstract or the method description.
Fix: "one fitted decoder 6 of 6 prior studies, ensemble 0 of 6". Set the table to "One fitted brain model (6)", slots.json `n: 6, matched: 6`, and change the Usual approach line to "None of the 6 earlier fMRI language decoders". Name the three in the Appendix with their designs.

**3. minor — M06 `ahead`: precedents in other signals are under-reported, and one concurrent sequence-level ensemble is missing.**
Text at fault: "An ECoG spelling decoder already averaged 10 independently initialised classifiers [5], but that is probability averaging over a closed word set".
Evidence: the published topic table closed-loop-intracranial-speech-decoder-ensembling lists 5 of 19 prior intracranial decoders as ensembles of closed-set classifiers, among them Moses et al. 2021 (NEJM) as well as Metzger 2022, and 0 open-vocabulary decoders with an ensemble. LISA (Benster et al., arXiv 2403.05583, 2024-03, [concurrent]) fuses the outputs of 10 independently trained decoders at the sequence level with an LLM, and applies this to the Brain-to-Text 2024 intracortical data. The `ahead` verdict survives, because the precedents are prior closed-set work and the sequence-level one is concurrent. However, the rule asks the review to justify the narrower fMRI boundary with these counts.
Fix: replace the sentence with: "Intracranial decoders had averaged closed-set classifiers before (5 of 19 prior online decoders, including Moses et al. 2021 and Metzger et al. 2022 [5]), and none had combined open-vocabulary sequence outputs; the [concurrent] LISA fuses ten decoders' sentence outputs with a language model." Add Moses 2021 and LISA to the references.

**4. minor — M12: overstated conclusion, and an inference tagged as arithmetic.**
Text at fault: "A consensus of brain-free generations ... may itself sit above that null because consensus text drifts towards generic story content<!--calc-->. Until an ensembled null is reported, "the majority of the contribution comes from MBR rather than scaling" (Sec. 3.1) is unsupported."
Evidence: the MBR-versus-scaling attribution compares raw score gains against one shared null, and those gains are what Table 1 shows. What an ensembled null would decide is how much of the MBR gain reflects brain information. The `<!--calc-->` marker is for the review's own arithmetic, and this sentence holds no arithmetic. The concern itself is well founded. Tang et al. built their null to be "as similar as possible to the actual decoder without using any brain data" (Methods, null sequences), and this paper's MBR step departs from that principle. The review does not cite this sentence.
Fix: "Tang et al. built the null to be 'as similar as possible to the actual decoder without using any brain data' [2]; the MBR step breaks that match, so how much of the MBR gain is brain information, and therefore what the MBR-over-scaling attribution (Sec. 3.1) means, is untested." Drop the calc marker.

**5. minor — the 2.1 discrepancy is real, but the explanation is stated as fact.**
Text at fault: "2.1 is 19.6 minus the Llama-2 value 17.5".
Evidence: Table 1 gives 19.6 - 16.0 = 3.6 for GPT-1 + 20 runs, and the per-subject gains average 3.67. Sec. 3.1 says 2.1. The figure 2.1 equals 19.6 - 17.5, but the paper never says so; no other single-cell difference gives 2.1 (18.6 - 16.0 = 2.6). The discrepancy and the 3.2 → 1.7 consequence are correct.
Fix: "2.1 equals 19.6 minus the Llama-2 single-model value 17.5, which suggests the wrong baseline was subtracted".

**6. minor — claims-outrun bullet presents the authors' own caveat as a finding.**
Text at fault: ""Feasible for online decoding" (Sec. 2.3.1) holds only in the causal sense; the authors themselves report about 500 A100-hours per 15-minute scan (Sec. 3.1)."
Evidence: Sec. 3.1 already says the cost "is largely impractical for virtually all non-research settings" and that "Further algorithmic work into reducing this cost to enable online decoding is essential". The paper does not claim more than its evidence here.
Fix: drop the bullet, or credit it as the authors' own limitation in one clause inside the M06 section.

**7. minor — timing label for BrainLLM.**
Text at fault: ref. 4 "[concurrent]"; Appendix "Window: prior before 2023-11; [concurrent] 2023-11 to 2024-11".
Evidence: the target's v1 is dated 2024-05-22, so the six-month window starts on 2023-11-22. BrainLLM v1 is dated 2023-11-16, which falls before the window, so it is prior. The S3 values the review cites first appear in later versions, which is where the confusion comes from.
Fix: state the window to the day ("prior before 2023-11-22"). Label BrainLLM "prior (v1 2023-11-16); full-story values [later], from later versions".

**8. minor — M13 verdict contradicts its own row.**
Text at fault: "| M13 Device and cost | About 500 A100-hours per scan | Not reported | – | standard |".
Evidence: if the usual approach is to report no cost, then reporting one is not "standard". No count is given either.
Fix: set the verdict to "not reported" for the field and give the usual approach as "Cost rarely reported". Alternatively, make it "not applicable" and leave out the "standard" claim.

**9. minor — audit JSON carries another review's target and window.**
Text at fault: in M06-fmri-language-decoder-ensembling.audit.json, the candidate reasons "the target paper" (for arxiv-2607.12079) and "first public 2026, within six months of 2026-07" (for arxiv-2606.20696 and cmcl-2026-akama-brain2text). In M12-...audit.json, the `inclusion_rule` says "first public before 2026-01 (prior) ... (target first public 2026-07)".
Evidence: this target's first public date is 2024-05. The labels came from the 2026 review that first built these tables. For M12 the reused published key must stay as it is, so this review's window has to go under a slug-suffixed key. For M06 the topic is new, so the wrong reasons are this review's own.
Fix: in the new M06 table, relabel those candidates as "[later], first public 2026". Add this review's M12 window under a slug-suffixed key.

**10. minor — length and `short` wording.**
Text at fault: the body from Verdict to Appendix is 7,010 characters including comments (6,922 without), which is at or over the 7,000 cap. The `short` text "23.0 vs 16.0 SD above a brain-free null for the earlier decoder on the same listeners" reads as if the null belonged to the earlier decoder.
Fix: trim about 200 characters. The M12 "Usual approach" sentence repeats what the Tang section already says, so it can go. Reword `short` as: "New best on the Tang et al. measure when it appeared: 23.0 standard deviations above a brain-free null against 16.0 for the earlier decoder re-run on the same listeners; whether the ensemble's gain is brain information is untested."

## Answers to the caller's specific points

1. Standing: "new best" is justified as a matched comparison: same story, listeners, metric and scorer, with the earlier decoder re-run. The phrase "its own measure" is wrong, because the measure is the Tang et al. measure. MapGuide's 16.57 is concurrent and S3-only, so it does not belong under `today` (finding 1).
2. M06 `ahead` holds. The 3 unclassified priors (Pereira 2018, Sun 2019, UniCoRN 2023) all use one fitted decoder, which gives 0 of 6 ensembles (finding 2). The cross-signal precedents need stating (finding 3).
3. The 2.1 vs 3.6 discrepancy is genuine; the explanation needs inference wording (finding 5).
4. The new topic fmri-language-decoder-ensembling is justified. No published topic labels test-time ensembling among fMRI language decoders: the existing fMRI M06 tables label pretrained-language-model use and training objective, and the ensembling table covers closed-loop intracranial decoders only. Its population agrees with fmri-language-decoder-with-pretrained-language-model. Its candidate reasons need cleaning (finding 9).
5. linkedin.txt links to https://nao-ki-mura.com/r/linkedin/reviews/how-many-bytes-can-you-take-out-of-brain-to-text-decoding (correct slug) and matches the body's numbers and positions. It repeats "the paper's own measure", which finding 1 corrects.

Count: 10 findings (1 major, 9 minor).
