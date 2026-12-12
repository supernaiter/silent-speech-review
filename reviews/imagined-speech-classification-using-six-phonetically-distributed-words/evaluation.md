Evaluator: a language model separate from the writer

# Evaluation: Imagined Speech Classification Using Six Phonetically Distributed Words (doi-10.3389-frsip.2022.760643)

Scope checked: the review .md, verdict.json, slots.json, the M07 audit (this review's keys), claims.md, and the target source text in the collection. Comparators: Lee et al. 2021 (TNSRE), Cooney et al. 2020 (Sensors, pmc-7472624-hyperopt), Van Dyck & Van Hulle 2026 (Research Square), Carvalho et al. 2024 (Front. Hum. Neurosci., pmc-11140152-delaydiff, Table 1), and the 2024 systematic review in Sensors (pmc-11679664-srcls, its table of UNL-CONICET results). check_review.py: 0 FAIL, 0 WARN, body 6,912 characters. DOIs for refs 3, 4, 5, 6 and 8 match their titles; ref 2 matches the TNSRE header in the source text.

Answers to the four points the caller raised:
- (1) Lee et al. 2021 (45.00 ± 3.13%, six UNL-CONICET words, per-subject 5-fold cross-validation) is a fair prior anchor. But the "no shared measure" standing is wrong, because the paper itself reports a result on those same words (Finding 1). Under per-subject k-fold, 45.00% is still the highest figure on these words in the 2024 summary tables: Carvalho 2024 Table 1 lists Lee 2020 at 31%, Biswas & Sinha 2022 at 41%, Lee 2021 at 45%, and the 2024 study's own result at 34%. Higher figures exist only under a subject-independent setting (Kamble et al. 2022: 60.42%; Kamble et al. 2023: 72.36%, as tabulated in pmc-11679664-srcls). The review needs to name these and give the reason for excluding them (Finding 1).
- (2) The "9 of 21" count is arithmetically consistent with the audit. However, it counts decoder papers rather than word-set designs, and one entry is counted without source text (Finding 5).
- (3) The numbers 25.02%, 18.14%, 28.61% (SVM mean over 15 subjects, Table 4) and the 6.88-point gap check out. The confound analysis is sound. The `short` line and the first Verdict sentence then make the same kind of cross-dataset ranking that the review rejects (Finding 2).
- (4) Confirmed. The paper's dataset is new: 15 Indian participants, 64-channel BioSemi, IIT Bombay, English words could/yard/give/him/there/toe. It is distinct from UNL-CONICET: six Spanish direction words, six channels (F3, F4, C3, C4, P3, P4). The review states this correctly.

## Findings

1. **major. The standing says there is no shared measure, but the paper has one.**
   - Text at fault: verdict.json `standing.at_publication`: "no shared measure"; `basis`: "The new recordings had no earlier result; the closest matched task and protocol is six imagined words on UNL-CONICET…"
   - Evidence: The paper ran its own pipeline (wavelet features, RBF SVM, per-subject 5-fold cross-validation) on the UNL-CONICET six words and got 18.14% (§ Comparison With Another Dataset). That is a like-for-like result on the same data, task, metric and protocol as Lee et al. 2021 (45.00%). Lee et al. 2020's Siamese network (arXiv 2008.12487, in the collection) also scored about 31% under 5-fold cross-validation. So at publication the paper's only shared-measure result was 26.86 points<!--calc--> below the prior best, and below at least two prior results. Today, 45.00% remains the top per-subject k-fold figure on these words (Carvalho et al. 2024, Table 1). Kamble et al. 2022 (60.42%) and 2023 (72.36%) report higher accuracy on the same six words, but under a subject-independent setting (Sensors 2024 systematic review, pmc-11679664-srcls).
   - Fix:
     - Set `at_publication` to "behind on the shared measure". Rewrite `basis`/`position` sentence 1 along these lines: "On the only shared measure, the six UNL-CONICET words under per-subject 5-fold cross-validation, the paper's pipeline scored 18.14% against 45.00% for Lee et al. [2] (and about 31% for Lee et al. 2020). 45.00% is still the best per-subject result today. The 28.61% on the new recordings has no comparator."
     - Add one clause: the higher Kamble et al. figures are excluded because they use a subject-independent protocol.

2. **major. The `short` line and Verdict sentence 1 rank results across datasets, which the review itself says is invalid.**
   - Text at fault:
     - `short`: "Six imagined words reach 28.61% on new recordings, below 45.00% for six other words".
     - Verdict sentence 1: "28.61% … on new recordings …, while the closest prior six-word figure … on the UNL-CONICET words, was already 45.00%".
   - Evidence: The review's central argument (Verdict sentences 3–4, M12) is that accuracies on these two recordings are not comparable: they differ in participants, language, laboratory, montage, paradigm and trial screening. Placing 28.61% "below 45.00%" makes exactly that comparison, and it also mixes 64 channels with 6. The rules forbid comparing numbers across different protocols or data as if like-for-like.
   - Fix: Make the `short` line lead with the shared measure. For example: "On the shared six-word benchmark the paper's decoder scores 18.14% against a prior 45.00%; its own 28.61% on new recordings has no comparator, and the claim that phonetic spread helps rests on a confounded cross-dataset comparison." Rewrite Verdict sentence 1 the same way.

3. **major. The M07 state-of-the-art line selects only part of Van Dyck & Van Hulle 2026 and reads it against that paper's own explanation.**
   - Text at fault:
     - M07 **State of the art:** "within-category word pairs reach at best 55.7% balanced accuracy on the KaraOne words and 60.3% on Nguyen et al.'s short words, but 50.1% on the UNL-CONICET words".
     - Table cell: "[later] one nested protocol, word pairs: 55.7% KaraOne vs 50.1% UNL-CONICET".
   - Evidence:
     - In Table 2 of [6], the best within-category result is BCI 2020 at 62.7% (FgMDM). BCI 2020 is a use-defined command/phrase set ("hello", "help me", "stop", …). Other use-defined or direction sets sit at chance: Nieto 2022 at best 51.2%, Rekrut 2022 at 50.7%.
     - The abstract of [6] says the highest result is "62.7% on the BCI 2020 dataset".
     - The Discussion of [6] attributes the "comparatively stronger within-category results in BCI 2020 and Nguyen 2018 (short word)" to "multiple consecutive imagined-speech repetitions within a trial", not to how the words were chosen.
     - As written, the line suggests that phonologically designed sets beat command sets. The benchmark shows a command set on top and gives a non-lexical cause.
   - Fix: Rewrite as: "[later] (2026): under one nested protocol, within-category word pairs are near chance on most sets. The best is 62.7% on the BCI 2020 command phrases, then 60.3% on Nguyen et al.'s short words, 55.7% on KaraOne and 50.1% on UNL-CONICET. The authors attribute the two highest to within-trial repetition, not to word choice [6]." Shorten the table cell to the same effect, e.g. "[later] one nested protocol, word pairs: best 62.7% (BCI 2020 commands); 55.7% KaraOne; 50.1% UNL-CONICET [6]". This supports the review's verdict of standard, and supports its doubt about the word-set claim, more strongly than the current line.

4. **minor. The 18.26% is misattributed.**
   - Text at fault: "its 18.14% matches Cooney et al.'s reproduction of the original wavelet SVM, 18.26% [5]"; ref 5 note: "reproduces the original wavelet SVM result".
   - Evidence: Cooney et al. 2020, Sec. 3.5: "comparable with those presented in the original paper (words: SVM: 18.26%, RdF: 18.58% …)". 18.26% is the original paper's figure as quoted by Cooney. Cooney's own reproduction is "18.71% (intra) and 18.36% (inter)" for the SVM. (The target's Introduction quotes 18.61% for the original.)
   - Fix: "its 18.14% matches the original wavelet SVM result on these words, 18.26%, and Cooney et al.'s reproduction of it, 18.36–18.71% [5]". Adjust the ref 5 note to match.

5. **minor. The M07 counts are paper counts inflated by dataset reuse, and one entry has no source text.**
   - Text at fault: "9 of 21 earlier imagined-word decoders already used sets built for a phonological or length contrast"; "12 of 21 … command- or use-defined"; Appendix: "21 with source text labelled per study".
   - Evidence:
     - Among the 9, four papers (arxiv-1904.04352, arxiv-1904.05746, arxiv-2003.10433, arxiv-2011.02195) use the KaraOne prompts. Three (arxiv-2003.09374, arxiv-2010.03360, the Nguyen paper) use the ASU short/long words. arxiv-2010.03360 is counted here under the "at least one set" rule even though it also uses UNL-CONICET.
     - The distinct designed sets behind the 9 are about four: KaraOne, ASU short/long, Chengaiyan's CVC words, and the same group's short/long pair in PLoS ONE 2019.
     - Likewise, three of the 12 reuse the UNL-CONICET words (arxiv-2008.12487, Cooney 2020, Lee 2021).
     - doi-10.1371-journal.pone.0212620 is listed with source_text true, but the collection holds only a summary record for it and no source text. Its "short and a long word" label cannot be checked there.
     - The standard verdict survives, but the claim as worded is about decoders rather than designs.
   - Fix:
     - Add the distinct-set count. For example: "9 of 21 earlier decoders, drawing on four distinct word sets, used sets built for a phonological or length contrast". Give the corresponding distinct-set count for the 12.
     - Either verify pone.0212620 from its source or move it to unclassified (8 of 20; 12 of 20), and update the Appendix and slots note to match.

6. **minor. "Same protocol" overstates how closely Lee et al. is matched.**
   - Text at fault: Verdict: "the closest prior six-word figure under the same protocol"; standing `prior_best`.
   - Evidence: Lee et al. used a class-balanced 40 trials per class (32 train / 8 test per fold) from UNL-CONICET (§ IV-A). The target used all retained trials (274–296 per subject over six words, Table 3) on different data.
   - Fix: Say "under the same cross-validation scheme (per-subject 5-fold)". This becomes moot once Finding 1 anchors the standing on the paper's own 18.14%.

7. **minor. The confound wording mixes participants with word language.**
   - Text at fault: "confounds the word set with participants (non-native English speakers in India versus Spanish words, § Subjects)".
   - Evidence: The left side of the comparison describes participants and the right side describes words. The confound is participants plus the language of the stimuli.
   - Fix: "confounds the word set with participants and stimulus language (Indian speakers of several native languages imagining English words versus a different cohort imagining Spanish words, § Subjects)".

Count: 7 findings (3 major, 4 minor).
