# Evaluator: a language model separate from the writer

Review: silent-speech-recognition-as-an-alternative-communication-device-for-persons-with-laryngectomy (Meltzner et al., IEEE/ACM TASLP 25(12), 2017, doi:10.1109/TASLP.2017.2740000). Date of evaluation: 2026-12-02.
Sources checked: wiki `papers/doi-10.1109-taslp.2017.2740000/source/{paper.xml,text.txt}` (PMC5851476 author manuscript, the target article itself), the three topic audits, notes.json, slots.json, verdict.json, extra.json, the row and refs JSON, the .bib, and the source text of the named priors (Deng 2014, Wand 2014, Kaushal 2026, Benster 2024, Kim 2017, Gilbert 2017), plus the PubMed abstract of Fagan 2008 and Crossref metadata for all 24 DOIs.

Counts: 2 high, 7 medium, 8 low (17 findings).

## Checked and correct (no action)

- First public date 2017-11: the PMC XML gives `pub-date epub 28-11-2017`, and Crossref gives created 2017-11-28 and issue 2017-12. The prior cutoff 2017-05 and the [concurrent] window are therefore right. Gilbert 2017 JASA-EL (online 2017-03-21) is prior, and Kim et al. TASLP 2017 (created 2017-11-23) is [concurrent].
- The following numbers match Table 1, Table 2 or the text:
  - 10.27% (Table 1, Best/Mean); 10.3% (Abstract, Sec. III.A, Sec. IV, Sec. V).
  - 11.39% at 30 ms/20 ms (Table 1 Mean); nine window settings.
  - 13.59% for {2,5,6,8} and 12.15% per-subject best (Table 2).
  - 3.3% (Sec. III.B), 3 points (Sec. IV.B), 5.4 vs 4 points (Sec. IV).
  - {2,5,6,7} in Sec. IV.B against {2,5,6,8} in Table 2.
  - 2,500 words (Abstract, Sec. II.A, Sec. IV) against 2000 (Sec. V).
  - "one third" (Sec. IV) against 50% (Sec. IV.A.1); the actual change, 550 to 830 sentences, is +51%.
  - 430 test sentences (980 minus 550).
  - 8 recorded and 7 analysed (Sec. II.A).
- Quotes are exact: "the text of all the sentences in the test corpus" (Sec. II.B.3), "11% and 15%" (Sec. V) and "8 individuals" (Abstract). For "Surpasses …" see L6.
- Kim et al. 2017: twelve healthy speakers plus "two male laryngectomy patients", tested with models trained on the healthy speakers. Correct.
- Gilbert et al. 2017: "four non-impaired subjects". Correct.
- Benster 2024: 12.2% WER on silent EMG with an ensemble of 10 models plus LLM rescoring, on the Gaddy single-speaker open-vocabulary benchmark (Table 3). The conditions are stated correctly.
- Deng 2014: 11.2% (Table 6 mean); 15.2% with "only a 4% absolute drop"; 199-sentence validation set used for the window choice. Correct (but see L4).
- All 24 DOIs and locators resolve to the stated titles; pages and volumes agree with Crossref. Colby 2009 is doi:10.1109/ICASSP.2009.4959623, pp. 473-476. Interspeech and arXiv DOIs resolve through doi.org.
- There is no Japanese text in any md, json or bib file. The body is 6,946 characters with citations counted as [n] (limit 7,000). verdict.short is 176 characters.

## Findings

### H1 (high): M07, the "best comparable prior" is Wand and Schultz 2014's worst condition
- **Location:** M07 body ("The best comparable prior, a trigram model over a 2,102-word list, reports 67.1% and 62.3% WER for 7- and 15-session systems on audible EMG [11]"); slots.json M07 note; Verdict sentence 3 (by implication).
- **Evidence:** In Wand 2014 Sec. 6, 67.1% and 62.3% come from *session-independent* systems with *no adaptation*, decoded on the 2,102-word Full vocabulary. Unsupervised MLLR brings them to 61.1% and 56.3%. The same section reports that "The session-dependent systems, trained on the 40 SPEC sentences of the target session, achieve 20.5% WER on average". This figure is in the writer's own M07 audit `read_fulltext`, but on the 108-word Base vocabulary. Wand 2014 also states that "Several session combinations achieve WERs of 5% to 7% on the 2102-word vocabulary even without adaptation." The target is speaker- and session-dependent (one session, Sec. II.A), and the target itself cites this paper as "20% on a 2100 word vocabulary" (Sec. V, ref. [57]). Setting a cross-session, unadapted 62–67% against the target's single-session 10.3% makes the grammar look like the only difference, when the session condition also differs. This breaks the like-for-like rule.
- **Fix:** Replace the sentence (about the same length): "The closest prior, a trigram BN model in Wand and Schultz 2014, gives 20.5% WER session-dependent on the 108 test words and 56–67% session-independent on its 2,102-word list [11]; the target's single-session 10.3% sits under a far tighter constraint." Update the slots.json M07 note to match.

### H2 (high): M12, the population of "14 laryngectomy-targeted decoders" is incomplete
- **Location:** Verdict sentence 1 ("none of 14 earlier non-acoustic decoders built for laryngectomy"); M12 Usual approach ("All 14 earlier …"); the 13-components table M12 row (n=14, matched=14); Appendix M12; verdict.json short and position; extra.json.
- **Evidence:** Several wiki papers that state laryngectomy as their target are missing from the 14 and are not listed under excluded either:
  - Hueber et al. 2010, *Speech Communication* 52(4) (`doi-10.1016-j.specom.2009.11.004`). Its abstract says the system is "usable either by a laryngectomized patient or for silent communication", and it tests two healthy speakers. **It is the target's own reference [47]**, and the rules require such priors to be named.
  - Gonzalez et al. 2014 Interspeech (`isca-gonzalez14_interspeech`). This is DiSArM, whose stated aim is "to restore the ability to communicate to patients who have undergone laryngectomy".
  - Hofe et al. 2013 Interspeech (`isca-hofe13_interspeech`), MVOCA PMA tested on "three male native English speakers".
  - Hueber et al. 2008, 2011 and 2012 Interspeech (laryngectomized patients named as the target application).
- In addition, several pre-2017 decoders in the audit's own candidate list were neither counted nor dispositioned:
  - `isca-bocquelet15-dnnsynth`
  - `isca-wang14g-crossspeaker` / `isca-wang15g` (Wang and Hahm 2015 is the target's reference [49])
  - `doi-10.1044-2015_jslhr-s-14-0112`
  - `isca-freitas14-featselect`
  - `isca-diener15_interspeech`

  As far as I can see, none of these tested a laryngectomy participant, so the direction of the M12 verdict holds. The count does not: "All 14" and "0 of 14" give a denominator that is a subset of the population, presented as the whole population. The inclusion rule ("target laryngectomy") is also applied unevenly. Hueber 2009, which names laryngectomized patients only as one further application, is included, while Hueber 2010, whose motivation is stronger, is left out.
- **Fix:** Recount under one written boundary, for example "names laryngectomy as the intended user". Add Hueber 2010 (cited as target [47]), Gonzalez 2014, Hofe 2013 and the Hueber 2008/2011/2012 papers, and disposition the remaining candidates. Then update n in the Verdict, M12 body, table, Appendix, verdict.json, slots.json and extra.json. If the recount is not done, change "All 14 earlier laryngectomy-targeted decoders" to "None of the 14 laryngectomy-targeted decoders read" and state in the Appendix that this is the set read, not the whole population. That edit costs about 10 characters.

### M1 (medium): M12, Fagan et al. 2008 is classified from an abstract that does not give the participant's status
- **Location:** Appendix M12 ([12] "participants from its abstract"); audit member note ("one volunteer"); slots.json M12 tier "confirmed (read …)"; reference 12.
- **Evidence:** The PubMed abstract (PMID 17600751) says only "Magnets were placed on the lips, teeth and tongue of a volunteer". It does not say whether the volunteer was unimpaired. The closing sentence ("we plan to develop a speech system for patients") makes it likely but does not state it. Fagan 2008 is the earliest and most-cited laryngectomy-targeted decoder in the population, so it is a deciding prior, and it was not read. The tier "confirmed (read …)" for 14 of 14 is therefore overstated.
- **Fix:** Either read the full text, or count Fagan as "participant status not stated (abstract)". In that case report 13 read and 1 unresolved, set the tier text to match, and keep the verdict, which rests on 13 read priors plus repetition.

### M2 (medium): M12 state-of-the-art line, Kaushal 2026 conditions are misstated and the gap is not given
- **Location:** M12 State of the art ("on a closed set of 499 dates and times … 20.2% listener WER"); the 13-components table M12 ("1 patient, 499 closed items"); extra.json metric.
- **Evidence:** Kaushal (JATS, Methods): "Of the 499 utterances, 461 were used for training, 19 for validation, and 19 were held out as a fixed test set". The 20.2% is the mean of five human listeners on 19 held-out phrases, with a 95% CI of 11.0–31.5%. The healthy reference speaker scored 14.9% under the same conditions. The decoder maps sEMG to speaker-independent speech tokens, followed by token-to-speech synthesis. The metric (listener WER of synthesized speech) and the task (closed date/time phrases) differ from the target's recognition WER on 430 sentences. The line gives no gap and no statement that the two cannot be compared, which the rules require for every state-of-the-art line.
- **Fix:** "Kaushal et al. (2026, [later]) test one patient: five listeners score synthesized speech at 20.2% WER on 19 held-out date and time phrases (reference speaker 14.9%) [5], a different metric and task from the target's recognition WER." Table: "20.2% listener WER, 1 patient, 19 test phrases". This adds about 60 characters; recover them under L3.

### M3 (medium): M07, "None compiles the test sentences into a grammar" overstates
- **Location:** M07 Usual approach, sentence 2; Appendix M07 ("grammar compiled from test sentences 0").
- **Evidence:** The same audit classifies Deng 2014 [3], from the target's own group, as "constraint not stated". Its text contains no "grammar", "language model" or "FST", and Meltzner et al. EMBC 2011 (target reference [34]) is listed as same-group and outside the wiki, not read. The target says it "modified and enhanced our previously reported subvocal speech recognition algorithms … [25][34]" (Sec. II.B). The test-sentence grammar may therefore come from the group's own earlier pipeline, and the absence claim is not supported. The sentence also carries no Appendix reference of its own, which the rules require for "none" wording.
- **Fix:** "None of the 16 that state their constraint compiles the test sentences into a grammar; this group's 2014 paper does not state its constraint (Appendix)." Add one open item to verification_status for Meltzner 2011.

### M4 (medium): M07 population, inconsistent boundary and single-lab "usual approach"
- **Location:** M07 Usual approach; Appendix M07; Verdict sentence 3 ("13 of 17 earlier WER-scored sEMG decoders").
- **Evidence:** The inclusion rule is "scored with WER or CER". The 17 nevertheless include one isolated-word classification study (Freitas et al. BIOSIGNALS 2012, "isolated-word classification, no LM"). Meltzner 2008 and Deng 2009 are excluded as "isolated-word accuracy, not WER-scored". In addition, all 13 trigram-LM studies come from the Karlsruhe group (Jou, Wand, Schultz, Janke, Telaar), reusing the same BN LM on the same 101- or 108-word EMG-UKA test vocabulary. What the review calls the field's usual approach is in practice one laboratory's protocol, and this bears on how strongly "behind" can be stated.
- **Fix:** Drop Freitas 2012 (16 prior: 13 / 2 / 1), or keep the isolated-word studies on both sides. Add five words to the Usual approach line: "13 of 17 (12 from one laboratory)", or whatever the corrected figure is.

### M5 (medium): M05 state-of-the-art line, a signal-coverage result is used when a WER-based subset result exists
- **Location:** M05 State of the art; the 13-components table M05.
- **Evidence:** The rules require a state-of-the-art line to cite a result on that slot's own step. Kaushal's "9 of 20 electrodes keep 95% of the signal" is a PCA/SFS reconstruction threshold with no recognition accuracy for the subset. The same audit file's top-level `state_of_the_art` is `arxiv-2602.06460` (2026), which ranks all 70 four-channel subsets of the Gaddy array by WER (best 47.2%). That is a WER-based subset search, the same design as the target's. The review and the audit disagree, and the choice is not justified.
- **Fix:** Either cite arxiv-2602.06460 for the WER-ranked subset search, or keep Kaushal (same population) and say in one clause why it was chosen over the WER-based ranking. Make extra.json and the audit agree.

### M6 (medium): "The Abstract reports '8 individuals'; Table 1 and Table 2 list seven" presents a disclosed exclusion as an inconsistency
- **Location:** Where the claims outrun the evidence, bullet 3.
- **Evidence:** The same Abstract reports the 4-sensor result with "(n=7)". Sec. II.A explains that one subject "was a clear outlier … and the data from his trials were excluded". The authors report the exclusion; the rules require crediting what the authors say before criticising it. The remaining point, that the Abstract's 10.3% sentence follows "8 individuals" without n=7, is minor.
- **Fix:** Delete the bullet (saves about 85 characters). Use the space for M2 or L3.

### M7 (medium): M12, the fixed-setting result is still selected on test WER
- **Location:** M12 body ("does not rest on per-subject tuning: one fixed 30 ms/20 ms setting gives 11.39% …"); verdict.json position ("the result holds with a fixed analysis setting").
- **Evidence:** 30/20 is the column with the lowest mean in Table 1 (11.39 against 12.23 to 20.17 for the other eight settings), so it too was chosen on the test set. The authors use exactly this selection argument (Sec. III.A, "the window/overlap pair of 30ms/20ms was the most effective"). The fixed setting removes per-subject tuning but not test-set selection.
- **Fix:** "… one fixed 30 ms/20 ms setting, the best of nine on the test mean, gives 11.39% against 10.27% (Table 1)." This adds about 30 characters.

### L1 (low): "inherited" wording in JSON
- **Location:** slots.json notes for M02 ("No audio; inherited."), M08 ("Inherited.") and M11 ("Inherited."). These are copied into `<slug>.json`.
- **Fix:** Replace with content, for example M02 "Same as Deng et al. 2014", M08 "Text output", M11 "Prompt text".

### L2 (low): process notes in the published reference list and JSON
- **Location:** Reference 12 and the .bib `note = {Abstract read (PubMed 17600751)}`; extra.json / `<slug>.json` open_items ("… the full text is not in the wiki").
- **Fix:** Remove "Abstract read" from the reference and the .bib (PMID may stay as a locator: "PMID 17600751"). Reword the open item as "Fagan et al. 2008: participant status from the abstract only", or settle it as in M1.

### L3 (low): an internal inconsistency is missed, and it can replace the dropped bullet
- **Location:** Where the claims outrun the evidence, internal inconsistencies.
- **Evidence:** Sec. IV.B gives the cost of the common subset against per-subject subsets as "1.1%", while Sec. IV gives "only a 1.4%-point drop" (Table 2: 13.59 − 12.15 = 1.44; {2,5,6,7} would give 2.10). The target also describes its healthy comparison study [25] as "reported on n=8 subjects" (Sec. I), but Deng 2014 analyses six subjects ("2 of the 6 subjects", Sec. 3.1; Tables 5–6 list subjects 1–6). The second point affects the parity claim in bullet 2.
- **Fix:** Add "the common-subset cost is 1.1% (Sec. IV.B) and 1.4 points (Sec. IV)" to the inconsistency list. Optionally add "healthy comparison n=8 (Sec. I) against six subjects in [3]" to bullet 2.

### L4 (low): M05, the healthy comparison has imprecise conditions and no relative change
- **Location:** M05 body ("lost 4 points, 11.2% to 15.2%, on other test sets").
- **Evidence:** Deng 2014's 15.2% is in Table 7, "Cross validation of sensor subset performance". Its 11.2% is the Table 6 mean over four task-disjoint test sets for six healthy speakers, so the two numbers may not come from the same data. The rules also ask for relative change: +32% here (3.3/10.27) against +36% (4/11.2) (inference).
- **Fix:** "… lost 4 points (11.2% to 15.2%, +36%; Tables 6–7) against 3.3 points (+32%) here, on different corpora."

### L5 (low): M12, a boundary case not named
- **Location:** Appendix M12, excluded list.
- **Evidence:** Cao, Kim, Mau and Wang, SLPAT 2016 (doi:10.21437/SLPAT.2016-14, PMC5800526), recognise whispered speech from EMA in one speaker "whose larynx was damaged in an accident and then took a larynx reconstruction surgery in 2014". The articulatory-only condition is included. This is a prior non-acoustic decoder tested on a surgically altered larynx, but not a laryngectomy. It is outside the wiki, and it is the closest prior to the M12 claim from the group behind Kim 2017.
- **Fix:** Add it to the M12 exclusions in the audit and Appendix: "laryngeal reconstruction after trauma, not laryngectomy".

### L6 (low): the quote's capitalisation is altered
- **Location:** Where the claims outrun the evidence, bullet 1: "Surpasses that reported by previous investigations of subvocal speech".
- **Evidence:** The source reads "While the performance of our system surpasses that reported by previous investigations of subvocal speech" (Sec. IV.A).
- **Fix:** Lower-case "surpasses".

### L7 (low): notes.json mislabels the first author of the JASA letter
- **Location:** notes.json entry p1: "Gonzalez 2017 JASA (PMA, laryngectomy-targeted)".
- **Evidence:** The first author of doi:10.1121/1.4978364 is Gilbert, as reference 4 correctly states.
- **Fix:** Change to "Gilbert 2017 JASA-EL".

### L8 (low): the M07 body does not state the yardstick
- **Location:** M07 verdict sentence ("Verdict: behind: 13 priors use a statistical language model, and the best of them was read (Appendix).").
- **Evidence:** The rules require stating whether the yardstick is "best comparable work" or "typical of the field". The audit says "best comparable work" but the text does not.
- **Fix:** "Verdict: behind (best comparable work): …" (adds about 22 characters).

## Net length

Changes that add text: H1 (+40), M2 (+60), M3 (+60), M4 (+25), M7 (+30), L3 (+70), L4 (+40), L8 (+22).
Changes that remove text: M6 (−85). Tightening the M12 Kim sentence and the M05 "Sites 3 and 4" sentence would remove about 60 more.
Estimated net: about +200 characters on 6,946. The remaining text should be cut by shortening the M12 Usual-approach example ("for example four non-impaired subjects [4]" can go if H2 adds a fuller list in the Appendix) and by trimming the Verdict's last sentence.
