Evaluator: a language model separate from the writer

# Evaluation: Wearable intelligent throat enables natural speech in stroke patients with dysarthria

Checked: review .md, verdict.json, slots.json, <slug>.json, the three topic audits, claims.md, notes.json and plan.json. Sources: the target (Nature Communications text in the collection, doi-10.1038-s41467-025-68228-9; arXiv v3 in the collection; arXiv v1 PDF from arxiv.org). The v1 abstract and Results give the same headline numbers (4.2% WER, 2.9% SER, five patients, 47 words / 20 sentences, 92.2%, 55%, 83.2%), so the standing uses first-public numbers correctly. Deng 2009, Meltzner 2017, Cao 2022, Chen 2023 and Willett 2023 were checked in the collection. Yang 2023 (NMI) and Che 2024 were checked on the publisher, PMC and Tsinghua pages. The DOIs and arXiv ids were checked against Crossref and arXiv.

What holds: no body-worn decoder of mouthed sentences by dysarthric speakers turned up before or after the target. The search covered the 64-decoder population, the target's own citations 13–21 (Kim 2022, Tang 2024, Yang 2023, Xu 2023, Che 2024, Liu 2020, Wang 2021, Tian 2022, Wand 2014), a web search and the 2026 sensing review. Deng 2009 checks out: 4 cerebral palsy and 1 stroke speaker, 41 words, mouthed speaker-dependent sEMG mean 62% (Table 2 row 4), and all participants reported difficulty mouthing. The Meltzner 10.3%, Chen 97.17% / 3.11% / 33 phrases / 15 subjects / 256 channels, and MONA LISA 12.2% figures match their sources. All seven references have correct DOI, title, venue and year.

## Findings

1. **Major: `short` and the Verdict overstate the first-of-its-kind claim because implanted interfaces are left out.**
   - Text: `short`: "First silent-sentence decoder for people with dysarthria". Verdict: "where the only earlier dysarthric silent-speech decoder reached a mean 62%…".
   - Evidence: Willett et al. 2023 (Nature; bioRxiv January 2023, so prior work; the target cites it as ref. 12; collection doi-10.1038-s41586-023-06377-x) decoded silently attempted sentences from a person with ALS and dysarthria. Table 1 gives "50-word, silent … 11.2" WER and 24.7% on a 125,000-word vocabulary. Metzger et al. 2023 (the target's ref. 11) decoded silently attempted sentences from a brainstem-stroke patient with anarthria.
   - The Appendix excludes "implanted neural interfaces" without saying why. The owner's scope makes brain-to-text a primary target, so a sentence-level silent decoder in dysarthria existed before the target. It is implanted, not body-worn.
   - The `short` line has no "body-worn" or "wearable" qualifier and is false as written. "The only earlier dysarthric silent-speech decoder" is true only for body-worn sensors.
   - Fix:
     - Write "First wearable (non-invasive) silent-sentence decoder for people with dysarthria" in `short`.
     - In the Verdict, add a clause naming Willett 2023 (11.2% WER, 50 words, silent, one ALS participant, implanted) as the closest prior on the same task with a different signal.
     - Write "the only earlier body-worn dysarthric decoder".
     - Add one Appendix sentence justifying the body-worn boundary.
     - M01 can stay `ahead` (first non-invasive demonstration).

2. **Major: the M06 count of 32 is a keyword upper bound but is used as a design count and drives a Verdict reason.**
   - Text: table "Sentence, phrase or continuous decoding (32)". Body: "Sentence, phrase or continuous decoding is named in 32 of 60". Verdict: "since continuous decoding was common".
   - Evidence: the M06 audit sets usual_approach.design = "sentence, phrase or continuous decoding named", tier "pattern match", and notes "upper bound; Deng 2009 matches on HMM but decodes isolated words". Deng 2009 is in continuous_prior even though it decodes isolated words only.
   - A keyword count of 32 out of 60 (53%), with known false positives, cannot show that continuous decoding was the usual design. It may be a minority. The table cell breaks the rule that counts must be design counts.
   - Fix: classify each of the 32 by design (continuous or sentence vs isolated unit) and report the design count. Otherwise set M06 `matched` to null and soften "common" in the Verdict to the supported claim: frame-wise or continuous decoding existed (Meltzner 2017 HMM running speech, Chen 2023 CTC).

3. **Major: the claim table maps most claims to the wrong notes entries or to none.**
   - Text: claims.md rows 3, 5, 10, 15, 16, 17, 18, 20 and 21, plus unmapped rows 2, 4, 6, 8, 9, 13 and 19.
   - Evidence:
     - Row 5 (Meltzner 10.3%, 2,500 words, 8 laryngectomees) maps to t32, the viseme-pair 96.3% quote. It should be p8/p9.
     - Rows 3, 15, 16, 17, 18, 20 and 21 all carry the abstract quote (t1). They should map as follows:
       - row 3 → t35/t20
       - row 15 → t20/t18/t19/t36
       - row 16 → t21/t22/t37/t24
       - row 17 → t25
       - row 18 → t27/t28
       - row 20 → t35/t39
       - row 21 → t36
     - Row 10's Chen numbers need p14–p16.
     - Row 6 → p6/p7. Row 4 → p1/p8/p13 plus the M01 audit. Row 8 → p11/t9. Row 13 → p12. Row 2 → p12/p10.
     - The Location column is empty for nearly every row.
     - "the released code holds no LLM component" (row 15) has no notes.json entry. It appears only in extra.json "code".
   - Fix: redo the mapping from notes.json ids with locations, and add a code_condition entry for the missing LLM in the released code.

4. **Minor: the impaired-speaker count (6) misses public cohorts, and one later paper is mislabelled.**
   - Text: "six tested impaired speakers, four after laryngectomy".
   - Evidence:
     - Yang et al. 2023 (Nat. Mach. Intell. 5:169, doi:10.1038/s42256-023-00616-6) is the target's ref. 15 and is in the audit as "no source text". It reported recognising "everyday words uttered vaguely by a laryngectomy patient with more than 90 percent accuracy" (Tsinghua release; abstract). So it is an impaired-speaker prior: vocalized words, not silent sentences.
     - The target's own v1 introduction cites refs 13–15 for "limited success in patient trials".
     - The later pmc-13537912-larysemg (2026) is labelled "unimpaired only" but enrolled "one post-laryngectomy patient". It also names an earlier sEMG laryngectomy study, Rameau and colleagues (binary utterance classification, 86.4%), which is absent from the population.
   - Fix: count Yang 2023 as impaired (laryngectomy, vocalized words) using its public abstract (≥7 of 61). Correct the larysemg label. Mention Rameau through the citing paper. None of this changes the dysarthria verdict.

5. **Minor: the same group's earlier throat-sensor papers are not named as priors.**
   - Text: M05 note "Same group's sensor."; M01 section.
   - Evidence: Tang et al. 2024 (npj Flex. Electron. 8:27; arXiv 2311.15683, 2023-11, in the population) has the same first author and textile strain choker. Ravenscroft et al. 2021 (Sensors 22:299; Occhipinti, senior author of the target) used a graphene throat strain sensor. Both are healthy-speaker, isolated-word decoders.
   - Fix: name both in M01/M06 as same-group priors (healthy, isolated words). This makes the move to patients and continuous tokens explicit within the lineage.

6. **Minor: the M06 state-of-the-art line compares across protocols.**
   - Text: "the target's 2.9% SER (97.1% sentence accuracy) is level with it on fewer sentences and one channel."
   - Evidence: Chen 2023 is healthy subjects, 33 phrases, phrase classification with reported spread, and no LLM. The target's SER comes after LLM correction tuned on the reported condition, with no defined test set (t35), from dysarthric patients. These are not matched conditions.
   - Fix: drop "is level with it". Say the numbers are not comparable, naming the deciding differences: LLM correction, test definition, cohort, and set size.

7. **Minor: the M07 expansion verdict rests on the wrong reason and misses prior LLM expansion for impaired users.**
   - Text: "expansion of decoded words into longer sentences appears in none of 59 earlier decoders"; "Verdict: standard; the expansion's benefit is not supported well enough to call."
   - Evidence: LLM or neural generation of full sentences from a few keywords for AAC users existed before the target:
     - KWickChat (Shen et al., IUI 2022, doi:10.1145/3490099.3511145), bag-of-keywords sentence generation.
     - SpeakFaster (Cai et al., arXiv 2312.01532, December 2023; Nat. Commun. 2024, doi:10.1038/s41467-024-53873-3), LLM expansion of abbreviated input for users with ALS.
   - Under the rule, "no prior decoder has it" would argue for `ahead` by design. The real reason for `standard` is that the component existed in AAC and is reused here.
   - Fix: name these as the deciding priors for expansion and keep `standard` on that basis. Keep the questionnaire point (no respondent counts, mean ± s.d. only, Fig. 5 legend) as a separate claims-outrun finding.

8. **Minor: the `ahead` for M01 does not say how the repetition requirement is met.**
   - Text: "Verdict: ahead, as a first demonstration, within the authors' caveat…".
   - Evidence: the rules require the form of repetition to be stated. The paper gives no per-patient values (as the review notes), but it does have five patients and a six-month follow-up with re-fine-tuning (Table S5; notes t31). The review never uses t31.
   - Fix: add one clause, e.g. "five patients pooled, with no per-patient values; one six-month follow-up (Table S5)". Credit the follow-up to the authors.

9. **Minor: the "1–3 s windows" rebuttal misdescribes what the target cites.**
   - Text: "The claim that current systems use fixed 1–3 s windows (§ Results) fits the cited strain-sensor works, not the field."
   - Evidence: the claim cites refs 13–21. These include EMG systems, among them Wand et al. 2014 (the target's ref. 18), a continuous EMG speech recognizer. So the target's own citation list contains a counterexample, and the cited works are not all strain sensors.
   - Fix: "…is contradicted by one of its own citations, Wand et al. 2014, a continuous EMG recognizer", and cite it.

10. **Minor: an internal inconsistency is missed.**
    - Evidence: Results, Token-level decoding reports 96.3% per-word accuracy on "five viseme-similar pairs (increase/decrease, ship/sheep, book/look, metal/medal, and dessert/desert)". These are English words. The corpus is 47 Chinese words (Methods, Study design), and nothing says who recorded these pairs or how.
    - Fix: add one bullet to "Where the claims outrun the evidence" and one question for the authors.

Notes with no finding:
- Format: English, no pipeline words before the Appendix, `short` has no slot codes, no M12 section, and state-of-the-art cells are "–" except M07.
- Body length before the Appendix is about 6,950 characters, within the limit but at the cap. Fixes 1–10 should replace text rather than add to it.
- The prior / concurrent / later labels on the cited works are correct (MONA LISA 2024-03 is prior; the target is 2024-11).

Count: 10 findings (3 major, 7 minor).
