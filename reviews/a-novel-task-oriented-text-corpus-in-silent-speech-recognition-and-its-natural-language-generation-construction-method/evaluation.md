# Evaluator: a language model separate from the writer

Date: 2026-11-30. Target: arXiv 1905.01974 v1 / NLPIR 2019, doi:10.1145/3342827.3342838. Inputs checked: the review .md, slots.json, extra.json, notes.json, the M11 audit, fix_row.py and the row JSON, against the wiki source text and PDF of the target and of the named papers, Crossref and the arXiv API.

## Checks that pass

- Version: wiki `source/text.txt` and `paper.pdf` are arXiv v1 of the target itself (sha256 0b3619f3... matches extra.json). arXiv API: published 2019-04-19, comment "Accepted for publication in the 3rd International Conference on Natural Language Processing and Information Retrieval, 2019". Crossref: NLPIR 2019, pp. 30-33, published 2019-06-28, authors Cao, Zhang, Chen. Venue, year, pages and both links in the review are correct.
- Target facts: the SSR experiment has no test set, participants, signal, metric or value (Abstract; §4); no corpus size, sample beyond the seven examples, release or stated language; Fig. 1 does show Chinese items with English glosses (PDF p. 2 inspected); "linguistic quality and high diversity" is asserted, never measured; the step 7 concession "may not necessarily meet the requirements in some cases" is quoted exactly; §3.1 puts EEG collection in the future ("Such texts will be further applied to the EEG signal data collection process").
- Refs 7-11 behind "EEG is the most promising one": [7] Hueber ultrasound/optical, [8] Hofe magnetic sensing, [9] EMG review, [10] TongueBoard, [11] Akbari auditory cortex. None is an EEG recognizer. Correct.
- Prior descriptions match the sources: Wang 2014 (sixty daily-life/AAC phrases, three talkers, speaker-dependent, 96.67-100%); Mohanchandra and Saha 2016 (five basic-needs words, three subjects, 60-92%); Petridis 2018 (OuluVS2 phrases, 11 test speakers, 10 runs, silent-trained/silent-tested 64.4 (2.3), Table 2); Hueber 2010 ("must be phonetically balanced", CMU-Arctic 1132); Wadkins 2019 (submitted May 24, 2019, degree June 2019, so [concurrent]; 20-word basic-needs vocabulary, 200 sentences, 50 unseen test sentences, 14.8% / 10.7% WER, tested immediately after training-data collection); Moses 2021 (50 words, median WER 25.6% (95% CI 17.1-37.1) with LM, 60.5% without, chance 92.1% measured on randomly generated sentences).
- Chronology: target 2019-04, so prior < 2018-10 and [concurrent] 2018-10 to 2019-10; Appendix, extra.json and labels agree. Moses [later], Wadkins [concurrent], all others prior.
- DOIs of all six DOI references resolve on Crossref with matching title, venue, pages and year; the Wadkins handle resolves.
- M11 audit recount reproduces the stated figures exactly from `candidates`: prior 203 folders / 182 unique studies (closed set 46, read corpus 41, grammar/template 23, needs set 5), [concurrent] 22 (4/3/4/5), date unresolved 40; automatic generation 0. A grep of the whole wiki for randomly/automatically generated prompt sentences found no earlier generated prompt corpus.
- No Japanese, model names, disclaimers or process notes in the body, References, Appendix, verdict.json, `<slug>.json` or the row written by fix_row.py. check_review.py: 0 FAIL, 0 WARN, body 6,978 characters (22 under the limit: every fix below must be length-neutral or offset by cuts).
- Verdict values are valid enum values; M12 not_reported is justified (the paper asserts a result it needed to report).

## Findings

### 1. High - M11 population misses clear prior needs-oriented decoders, including the closest prior: a designed SSR text corpus
- Location: Verdict ("five ... priors" implied), M11 Usual approach ("5 a set chosen for daily use or users' needs"; "a step 5 priors had taken"), M11 body ("in use since 2014"), "Where the claims outrun the evidence" (consensus-corpus bullet), Appendix (prior designs, 182), extra.json `time_sliced_tally`, slots.json M11 note.
- Evidence: the screen excluded decoder studies with recognition metrics as "no recognition/decoding metric in body text" or "no ... term in the body text", among them:
  - Deng et al., Interspeech 2014 (`isca-deng14b_interspeech`, prior): "we designed a silent speech data corpus that covers commonly used English words (about 2000) and balances the frequency of phoneme combinations"; subsets Special Operations, "Common Phrases set contains 100 most commonly used English phrases", "Text Message set is of frequently used text messages"; six speakers, 1200 utterances each; per-subset sEMG WER in Table 4 (e.g. Common phrases 8.1% / 29.5%, subjects 1 / 2, KALDI). Excluded: "no recognition/decoding metric".
  - Meltzner et al., IEEE/ACM TASLP 2017 (`doi-10.1109-taslp.2017.2740000`, prior, laryngectomy): corpus from TIMIT, "Special Operation military commands [30], a Common Phrases set [31], a Text Message set [32], and a digits and date String set"; WER reported (e.g. 10.3%). Excluded: "no recognition/decoding metric".
  - Kim et al., Interspeech 2017 (`isca-kim17g_interspeech`, prior): 132 phrases "frequently used in daily life", seven participants, PER. Excluded.
  - Kim et al., TASLP 2017 (`doi-10.1109-taslp-2017-2758999`, prior): "designed using most widely used phrases in daily life for AAC users". Excluded as "no ... term".
  - Wang et al., Interspeech 2014 (`isca-wang14g_interspeech`) is included but has `designs: []`; Wang et al., Interspeech 2015 (`isca-wang15g_interspeech`) is excluded. The same pattern of false exclusion hits unrelated decoders (e.g. `doi-10.1109-icassp.2016.7472852` "Lipreading with Long Short-Term Memory", `isca-wand17_lipread`, `arxiv-1708.01565`, `arxiv-1710.07168`), so 182 is an undercount, not an upper bound.
  Wang 2014 itself cites Denby et al. 2011 for an online ultrasound phrase-reading test with sixty phrases, a further pre-2014 needs-oriented precedent.
- Consequence: the needs-oriented prior count is at least 9 unique studies, not 5, and starts before 2014 (Deng 2014 and Wang 2014 are both 2014; Denby 2011 via citation). Deng 2014 and Meltzner 2017 are the closest priors to the target: a purpose-designed silent-speech text corpus with task-oriented subsets, a stated vocabulary size and phoneme-combination balancing, evaluated per subset. They undercut the target's premise of "the lack of SSR text corpus" (Abstract) and "lack of a consensus text corpus" (§1) more directly than Petridis 2018. The M11 position (standard; no credit for neural expansion) survives, but the counts, the "since 2014" wording and the choice of deciding priors do not.
- Fix: re-screen the 2,926 excluded candidates whose reason is "no recognition/decoding metric" or "no ... term" for pre-2018-10 studies (at least those listed above), re-tally with audit_tally.py, and replace the 182/46/41/23/5 figures everywhere. Read Deng 2014 (and Meltzner 2017 if budget allows) as deciding priors, cite Deng 2014 in M11 and in the consensus-corpus bullet, and drop "in use since 2014" or change it to "since at least 2011 (Denby et al., cited in [2])". Stop describing the design counts as "pattern-match upper bounds" in extra.json `verification_status.design_counts`.

### 2. Medium - M11 verdict "standard" is not argued against the behind rule, and "standard" is used for a minority design
- Location: Verdict ("Choosing prompt text for a user's daily needs is standard"), M11 last sentence ("Verdict: standard"), slots.json M11.
- Evidence: the usual approach per the tally is a closed word or command set (46 of 182); needs-oriented sets are 5 of 182 (at least 9 after Finding 1). The target therefore does not "match the usual approach"; it repeats a minority design with precedent. The "standard" verdict can only rest on the second clause of the rule ("the difference is not supported well enough to call"), which the review never states. Meanwhile the behind rule (at least 3 earlier ledger papers meet a condition the target does not, best read and named) appears to be met on reporting the prompt set: Wang 2014, Mohanchandra 2016 and Petridis 2018 (all read) state set size and contents and report recognition on them; Hueber 2010 (read) and Deng 2014 apply a phonetic-coverage criterion. The target gives no size, contents beyond seven examples, coverage or language.
- Fix: either (a) keep standard and say in one sentence why behind is not applied (e.g. M11 is judged on design, the missing size and coverage are reporting gaps counted under M12), and reword the Verdict to "has precedent" rather than "is standard"; or (b) change M11 to behind, yardstick "best comparable work", naming Wang 2014, Mohanchandra 2016, Petridis 2018 (and Deng 2014 once read) as the at-least-3 priors that state prompt-set size and coverage and report recognition on it. Option (b) fits the evidence better. Update slots.json, verdict.json, extra.json and the row (`position_in_field`) consistently.

### 3. Medium - Usual-approach base hides 91 included studies with no design assigned
- Location: M11 Usual approach, Appendix, slots.json M11 (`n` 182, `matched` 46).
- Evidence: recount by unique study: 91 of the 182 included prior studies have no design assigned (`designs: []`, e.g. `isca-wang14g_interspeech`, which uses daily-life phrases); only 91 carry any design. "46 of 182" is presented as the field default without saying that half the population is unclassified; among classified studies closed sets are 46 of 91.
- Fix: report the number of included prior studies with no design detected in the Appendix, and state the usual approach as "46 of the 91 with a classified design (182 included)", or classify the remainder. Re-derive after Finding 1.

### 4. Low - "§4 is one sentence" is wrong
- Location: M12 body.
- Evidence: §4 has five sentences in three paragraphs (the hybrid combination, "can learn to express structured input", "exquisite and elegant seeds text corpus design", the two advantages, and the SSR claim). Only the SSR claim is one sentence.
- Fix: "§4 states the result in one sentence: ..." (length-neutral).

### 5. Low - Location of word-frequency selection
- Location: M11 body, "Here selection rests on word frequency in unnamed scenes and manual judgement (§3.2 step 4)".
- Evidence: word frequency over "the established scenes" is §3.3 step 2; manual judgement of the seed corpus is §3.2 step 4.
- Fix: "(§3.3 step 2; §3.2 step 4)".

### 6. Low - State-of-the-art table cells omit the deciding conditions; M12 state of the art is not an evaluation of a prompt-set construction method
- Location: 13-components table, M11 and M12 state-of-the-art cells; M12 State of the art line.
- Evidence: the cells give "median WER 25.6%, chance 92.1%" and "WER 25.6% (95% CI 17.1-37.1)" with no language model, vocabulary (50 words), participant count (one) or signal (ECoG, attempted speech). The rules require each state-of-the-art line to name these. For M12 the slot is the evaluation of a prompt-corpus method; Moses 2021 does not compare prompt sets. The closest evaluation design is Wadkins 2019 [concurrent] (unseen-sentence test from a generated sentence set, with and without LM), which cannot serve as state of the art only if later work exists; none is named.
- Fix: in slots.json write e.g. "[5] (2021): 50-word set, 1 participant, ECoG, with LM, median WER 25.6% (chance 92.1%)". For M12 either justify Moses as the best reporting standard (CI, chance, LM on/off) in one clause or name a later study that compares prompt sets on held-out sentences.

### 7. Low - Fairness on the EEG citation point
- Location: "Where the claims outrun the evidence", third bullet.
- Evidence: the next two sentences of §1 cite EEG work: [12] Krishna et al. (EEG with noisy ASR) and [13] Nguyen et al. (imagined speech from EEG). The overreach is that "most promising" is attributed to [7]-[11]; the paper does cite EEG decoders elsewhere.
- Fix: add "(EEG work appears only at [12]-[13])" or similar, offset by a cut elsewhere.

### 8. Low - Petridis 2018 described as a public needs-oriented set
- Location: "Where the claims outrun the evidence", fourth bullet; Verdict.
- Evidence: the OuluVS2 phrases are greetings ("Excuse me", "Goodbye", "Hello", "How are you" ...), not user needs; Petridis recorded a new dataset and only says participant splits are "on the database website". Calling it a public needs-oriented set with silent recordings stretches both "needs" and "public" without a quoted release statement. Deng 2014 / Meltzner 2017 (Finding 1) are the better counter-example to "no consensus corpus".
- Fix: replace with Deng 2014 after reading it, or say "an everyday-phrase set with silent recordings".

### 9. Low - Hueber criterion stated without its purpose
- Location: M11 body, Hueber sentence.
- Evidence: Hueber 2010 requires phonetic balance "for HMM-based recognition and diphone-based concatenative synthesis" (Sec. 2). The review presents it as a general prompt criterion. Still applicable, but the purpose decides whether it binds a closed-domain life-support recognizer.
- Fix: add "for continuous HMM recognition and synthesis" (short) or rely on Deng 2014, which balances phoneme combinations for recognition of unseen words.

### 10. Low - Bookkeeping inconsistencies in JSON and audit
- Location: M11 audit `read_fulltext` (5 entries, `tally.read` 5) vs Appendix and extra.json (6 read, including Wadkins `oa-W2992647453`); known-item recall 0.83 counts Moses 2021, a [later] work outside the prior/[concurrent] population, as a miss; extra.json `verification_status.open_items` is empty although the wiki ledger for the target gives venue "ICAET 2019; v1" (`ledger.json` field `f-pub-venue`), which is wrong (Crossref and arXiv: NLPIR 2019).
- Fix: add Wadkins to `read_fulltext` with role prior/[concurrent] and its quote, re-run audit_tally.py; state in the Appendix that the recall miss is the [later] seed, or compute recall on prior/[concurrent] seeds only; add an open item: "wiki ledger venue for arxiv-1905.01974 is ICAET 2019; correct value NLPIR 2019 (Crossref 10.1145/3342827.3342838)".

### 11. Low - Table cell and row tags
- Location: slots.json M04 (`choice` "Not stated", verdict not_applicable); row `tags` "modality:eeg".
- Evidence: "Not stated" reads as a reporting gap, which contradicts not_applicable; the paper records no EEG, so the modality tag describes intent only.
- Fix: M04 choice "No use-time task (no recording)"; keep the EEG tag only if the row schema treats tags as intended modality, otherwise use the row's `input_modality` wording.
