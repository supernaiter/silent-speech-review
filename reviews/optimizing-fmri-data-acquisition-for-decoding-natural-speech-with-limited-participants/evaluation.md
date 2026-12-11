Evaluator: a language model separate from the writer

# Evaluation: optimizing-fmri-data-acquisition-for-decoding-natural-speech-with-limited-participants (arxiv-2505.21304)

Sources checked: target text (wiki `papers/arxiv-2505.21304/source/sc_text.txt`, arXiv v1, manifest sha256 bcd565b3...); Tang et al. 2023 (`pmc-11304553-fmri-semrec`); BrainLLM (`arxiv-2311.09889`); BP-GPT (`arxiv-2405.07840`); Tang and Huth 2025 (`pmc-11903136-crosssemdec`) and its CCN 2024 paper (2024.ccneuro.org/pdf/327_Paper_authored_ccn_authored.pdf); Défossez et al. (`arxiv-2208.12266-natmi`); Wang et al., arXiv 2403.11517; Antonello et al., arXiv 2305.11863; both audit files; Crossref for the seven DOIs; arXiv API for 2405.07840, 2403.17516, 2311.09889, 2610.03558. No linkedin.txt in the work dir.

Verified correct: 27% mean top-10 for subjects 1-3 with 13.5 h each, max 36% (Sec. 3.1); BrainLLM 1.15/1.66/2.01/1.43%, mean 1.6%, subjects 1-4, one split of about 1.7k chunks, "has not been trained for retrieval" (Sec. 3 Baseline); first-use quote (Sec. 3.1); hyperparameter quote (Sec. 2.1); 255 combinations (Fig. 4); Fig. 5 design (subjects 1-3, about 4.5 h, two hidden sizes); "may not be for larger cohorts" (Sec. 5); "the current data regime" (Sec. 1); BP-GPT quotes (Sec. 1, Sec. 4.6.1) and LeBel data (Sec. 4.1); Tang ED Fig. 7 quote. Counts: M03 26 + 4 + 1 + 3 + 0 = 34 and M06 5 + 3 + 2 + 2 + 1 = 13 add up against the audit design tallies. DOIs for refs 2, 3, 4, 6, 7, 8, 10 match their titles, volumes and pages. No banned words before the Appendix. Body length is at the cap (7,177 characters raw, 6,996 with link targets and comments removed).

## Findings

1. **Major: "no shared measure" overstates the standing; Tang et al. 2023 report a ranking measure on the same LeBel test data.**
   Text at fault: Verdict "None of the 13 earlier fMRI language decoders scores chunk retrieval on the LeBel data (Appendix), so the headline ... had no matched predecessor"; Appendix "Chunk retrieval on the LeBel stories: 0 of 13"; verdict.json `at_publication: "no shared measure"`.
   Evidence: Tang et al. (Results; Fig. 1f; Extended Data Fig. 7b) identify each decoded time-point among the other time-points of the held-out perceived-speech story: "could be identified from other time-points (mean percentile rank = 0.85–0.91)". ED Fig. 7b reports the same identification rank against training amount: "The mean identification percentile rank increased with the amount of training data ... but plateaued after 7 scanning sessions (7.5 h)". This is a retrieval-type score on the same participants and stories. It is not the same metric or candidate set, but it is an earlier same-data identification result, so "no matched predecessor" holds only for top-10 among about 2000 chunks.
   Fix: Keep "no like-for-like prior". Name Tang et al.'s identification percentile rank (0.85–0.91 within the test story, generative decoder) as the nearest earlier same-data ranking score, beside the authors' 1.6% BrainLLM rescoring. Say that neither converts to top-10@2000. Reword the Appendix line to "top-k chunk retrieval: 0 of 13; time-point identification rank: 1 (Tang et al.)". In verdict.json, change `at_publication` to something like "no like-for-like prior; nearest same-data ranking score is Tang et al.'s identification percentile rank".

2. **Major: Tang and Huth is prior, not concurrent, and the review states its result from the target's paraphrase rather than from the paper.**
   Text at fault: M03 "the [concurrent] Tang and Huth report slight pooled gains [[10]]"; ref 10 "Concurrent; cited by the target. [concurrent]"; Appendix "[Concurrent]: ... Tang and Huth 2025-02".
   Evidence: The same work appeared as "Semantic decoding across participants and stimulus modalities" (Tang and Huth, CCN 2024, August 2024). That is before the 2024-11-27 window start, so it is prior. "Slight improvements in multi-subject setups" is the target's own wording (Sec. 4). The paper itself trains decoders on reference participants and transfers them through functional alignment. It reports that "cross-participant decoders outperformed within-participant decoders trained on the same amount of data" (CCN abstract; Current Biology Results) and that alignment "was high regardless of whether functional alignment was performed using story or movie stimuli". No pooled training is involved. This is a fixed-budget comparison on LeBel participants that runs against the target's deep-phenotyping advice, and it bears on the shared-stimulus question in item 3.
   Fix: Relabel ref 10 as prior, citing the CCN 2024 version (first public 2024-08). Replace "report slight pooled gains" with what the paper reports and credit the "slight improvements" wording to the target (Sec. 4). In the Verdict sentence on the missing fixed-budget test, add that Tang and Huth had already run one, in which cross-participant transfer beat within-participant decoders at equal goal-participant data. Move the paper into the M03 prior population (34 becomes 35; design "transfer across participants via functional alignment, alignment stimuli varied"). Recount.

3. **Major: the M03 `ahead` does not hunt the nearest counterexamples, and the same-group priors are missing.**
   Text at fault: Verdict "none of 34 earlier non-invasive speech or language decoders varies it"; M03 "The overlap test ... is the new design. Verdict: ahead by design"; Appendix "Same group: [later] [[9]]".
   Evidence: (a) Tang and Huth 2024 (item 2) compared alignment trained on shared stories with alignment trained on non-linguistic movies before transferring language decoders. This is the closest earlier test of whether participants must share linguistic stimuli. (b) Wang et al., "Inter-individual and inter-site neural code conversion without shared stimuli" (arXiv 2403.11517, March 2024; Nat. Comput. Sci. 2025) trains cross-subject converters with no shared stimuli and reports accuracy comparable to shared-stimulus methods. It is visual, so it is an out-of-setting precedent of the same kind as the Défossez precedent the review names for M06. (c) The target cites same-group earlier work on multi-subject fMRI decoding: Thual et al. 2022 (FUGW alignment), Thual et al. 2023 (alignment for decoding in novel subjects) and Aggarwal et al. 2024 (across-subject ensembles). The Appendix names only the later Cephalonauts paper as same-group. (d) The overlap keyword run has no known-item recall; only the training-amount keywords have one (0.67). The exact design (overlap proportion varied at a fixed training size inside one pooled decoder) still appears to have no prior, so `ahead` can stand.
   Fix: In the M03 section, add one sentence naming (a) and (b) as the nearest priors: they test shared and non-shared alignment stimuli, not the proportion of shared training stories. Bound the claim explicitly to speech or language decoders. List the same-group priors in the Appendix with include/exclude reasons (visual or non-language: excluded). Record a known-item recall for the overlap keywords, using Tang and Huth as the known item.

4. **Minor: an inference is stated as fact and tagged as arithmetic.**
   Text at fault: "so that plateau belongs to their decoder and metric, not to the data <!--calc-->".
   Evidence: No arithmetic is involved. The claim is an inference from two different decoders and metrics. The supporting evidence exists but is not cited: Antonello et al. (NeurIPS 2023, arXiv 2305.11863) found encoding performance on the same LeBel participants scaling log-linearly with fMRI training-set size, "Similar logarithmic behavior was observed when scaling the size of the fMRI training set".
   Fix: Remove `<!--calc-->`. Word it as an inference ("which suggests the plateau reflects their decoder and metric"). Cite Antonello et al. 2023 as prior evidence that these data had not saturated. Note that this also makes the target's no-plateau result (contribution 2) an expected finding.

5. **Minor: wrong participant count for BrainLLM's Narratives analysis.**
   Text at fault: "BrainLLM had already found win rates on Huth's 8 participants and on 345 Narratives participants with 21 minutes each".
   Evidence: 345 is the size of the Narratives dataset (BrainLLM Appendix A.4). BrainLLM's analyses use 28 Narratives participants (Fig. 2 caption: "the Narratives dataset (28 participants)").
   Fix: Write "on 28 Narratives participants (from a 345-participant dataset averaging 21 minutes each)".

6. **Minor: one of the three cited works is missing.**
   Text at fault: "three vary the number of training participants [[4]], [[8]]".
   Evidence: The audit lists Défossez et al., Accou et al. and Wang and Ji (arxiv-2112.02690). The third is neither cited nor in References.
   Fix: Add Wang and Ji 2021/2022 (EEG-to-text, ZuCo) as a reference, or write "including".

7. **Minor: an author caveat is presented as the reviewer's finding.**
   Text at fault: Verdict "the null pooling result runs against MEG pooling gains [[4]]".
   Evidence: The authors write that the result "contrasts with some findings in other neuroimaging domains (Défossez et al., 2023; d'Ascoli et al., 2024 ...)" (Sec. 4).
   Fix: Credit it to them: "as the authors note (Sec. 4), the null pooling result runs against MEG pooling gains".

8. **Minor: reference venues.**
   Text at fault: ref 5 "*ACM Multimedia 2024 (arXiv preprint)*"; ref 11 "*arXiv preprint*, 2024".
   Evidence: The arXiv record for 2405.07840 has no comment or journal reference, and DBLP lists it as CoRR only. The later version is arXiv 2502.15172 ("BP-GPT: ..."). No ACM MM publication was found. arXiv 2403.17516 carries "Accepted to NAACL 2024 main conference". Ref 5's third author is "Che Liu" on arXiv, not "Che, L.".
   Fix: Ref 5: "*arXiv preprint*, 2024", author "Liu, C.". Ref 11: "*Proceedings of NAACL 2024*" (keep the arXiv id).

9. **Minor: a location is misplaced and a quantity is loose.**
   Text at fault: M03 "The overlap test (subjects 1-3, about 4.5 h each, 0% to 100% shared stories, Sec. 2.2)"; "about 6 h per participant" for the pooling test.
   Evidence: 4.5 h appears only in the Fig. 5 caption. The 6 h in Fig. 4 is stimulus time before the training, validation and test splits; about 4 h of training data per participant, per Sec. 3.1, for the five standard-data subjects.
   Fix: Cite "Sec. 2.2; Fig. 5". Write "about 6 h of recordings (about 4 h for training) per participant".

10. **Minor: body length is at the cap.**
    Text at fault: the body from Verdict to Appendix (7,177 characters raw).
    Evidence: The rule sets 2,500-7,000 characters. The fixes above add text.
    Fix: Trim while applying them, for example the M06 "Usual approach" sentence listing all five design counts, which the Appendix repeats.

Findings: 10 (3 major, 7 minor).
