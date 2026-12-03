# Evaluator: a language model separate from the writer

Review evaluated: `phoneme-to-viseme-mapping-for-visual-speech-recognition.md` with slots.json, verdict.json, extra.json, refs.json, notes.json, claims.md and both topic audits. The checks were run against the target (wiki `doi-10.5220-0003731903220329/source/sc_text.txt`, publisher PDF, sha256 04f486b0...), the EUSIPCO 2011 text in `ext-eusipco2011/` (sha256 198d423d... matches extra.json), and the wiki texts of arxiv-1805.02924, arxiv-1710.01093, arxiv-1805.02934, isca-xue05_avsp, arxiv-2602.19316, arxiv-1704.08035, rs-19574628-saenko and isca-hilder10_avsp. Date: 2026-12-03.

Count: 3 high, 7 medium, 7 low (17 findings).

## Checks that passed (no action)

- Dates: target first public 2012-02 (ICPRAM 2012, 6-8 Feb 2012). Window prior < 2011-08, [concurrent] 2011-08 to 2012-08, [later] > 2012-08. EUSIPCO 2011: DataCite 10.5281/zenodo.42653 gives Issued 2011-08-29, and the PDF header gives "Barcelona, Spain, August 29 - September 2, 2011". The date is correct.
- EUSIPCO 2011 content: Table 2 PCA row Jeffers 60.1, Hazen 46.1, Neti 46.3, Bozkurt 41.8 (metric "Viseme recognition rate [%]"). It uses the same tracker, forced-aligned visemic labels, HTK, per-class mixture tracking "between 1 to 60", and a 295/135 split. The guessing rate is "8.33% for Jeffers map to 6.25% for Bozkurt map". The phoneme counts are 50/42/43/54 (Jeffers/Hazen/Neti/Bozkurt). All of these match the review.
- Recomputed: Jeffers (3523-420-955)/3523 = 60.97%, Neti (3662-531-1262)/3662 = 51.04%. 31.46 + 21.10 = 52.56. 1/12 = 8.33%, 1/16 = 6.25%. 12- to 16-class including silence is correct.
- Thangthai et al. 2017: 42.97 (Table 4, CD-DNN Eigenlips, SI word accuracy, phonemes) and 19.15 (Table 3, same model, viseme word accuracy). 44.61 (Table 3, CD-GMM+SAT Eigenlips, SI viseme accuracy). 34.77 (Sec. 4.1, TCD-TIMIT release baseline with Neti visemes). 39 training and 17 test talkers. All exact.
- Bear et al. 2014 quote "not a fair test since each viseme set has a different number of visemes" is exact (Sec. 4). AVLetters2 is talker-dependent with four talkers.
- Quotes "to monitor system performance" (Sec. 4.2) and "linguistically motivated viseme set" (Abstract) are exact. The "significant" wording is in Sec. 5.1. The phrase "little better than a guess rate" is in Sec. 5.2.
- DOIs: 10.5220/0003731903220329, 10.1007/978-3-319-14364-4_22, 10.1016/j.specom.2017.07.001 (vol. 95, pp. 40-67) and 10.5220/0006102100520063 all resolve on Crossref with matching titles and pages. 10.5281/zenodo.42653 resolves on DataCite with matching title and authors.
- M08 prior counts reproduce from the audit: 14 + 14 - 6 = 22, so 73 neither. M12: 41 + 23 - 13 = 51, so 44 neither.
- The published M12 table (`silent-speech-review/components/M12/lipreading-speaker-dependence-protocol.json`) is kept append-only. Its 36 earlier read_fulltext entries are unchanged and prefix the local 42, and all 1,359 candidates and their decisions are unchanged. Only `tally` and `used_by` are recomputed or appended.
- The phrase "Every other slot is inherited" appears in no file of the work directory. "inherited" occurs only in plan.json, which is not published. No banned process phrase appears in the review .md, slots.json, verdict.json, row.json, refs.json or bib. The review has no model names, no Japanese and no unstated run count ("one split" is what Sec. 4.1 gives).
- M03 verdict value: `not_reported` is a permitted verdict (SKILL.md step 4; rendered "not reported", glossary term). Its use is discussed in F10.

## Findings

### F1 (high): the "tuned on Jeffers alone" charge omits the authors' own statement, and Question 3 is answered by the paper
- Location: Verdict sentence 3 ("settings were tuned on Jeffers alone (Sec. 4.2)"); M03 body ("DCT and HMM parameters were tuned on Jeffers only (Sec. 4.2)"; "the tuning favours the winning map"); Questions item 3.
- Evidence: Sec. 4.2 states "It should be noted that similar results were achieved using the other maps but space limits the presentation of these results to a single map." This sentence is in notes.json (line 835) but not in the review. Sec. 4.2 also states that in the map comparison "The optimal number of mixtures for each individual viseme class was tracked", so mixture counts were chosen per map, not on Jeffers. Only N = 20 DCT (target) and N = 15 PCA / 2x4 optical flow (2011 paper, Figs. 2-3, Jeffers) were searched on Jeffers. The fairness rule requires reporting what the authors say before criticising it.
- Fix: Verdict: replace "and settings were tuned on Jeffers alone (Sec. 4.2)" with "and feature settings were searched on Jeffers, with other maps only asserted to give "similar results" (Sec. 4.2)". M03: "Feature parameters were searched on Jeffers; the authors assert similar results on other maps without showing them (Sec. 4.2), and per-class mixture counts were chosen on unnamed data." Replace Question 3 with "Can the other maps' parameter searches, asserted in Sec. 4.2, be shown?" The net change in length is about zero.

### F2 (high): "linguistic map wins is not supported" misstates the claim and presents the authors' own analysis as the reviewer's finding
- Location: Verdict sentences 3-4; M08 closing verdict ("class count, not linguistic origin, explains the ranking"); first bullet of "Where the claims outrun the evidence".
- Evidence: The abstract states a fact that holds: "The best visual-only recognition on the VidTIMIT database is achieved using a linguistically motivated viseme set." Jeffers is linguistic and is best in Figs. 3-4. The overreach is only the implied link to linguistic origin. The class-count explanation is the authors' own: Sec. 5.2 says "The lower the viseme and vowel class number, the better the recognition figure. Whilst this is fully expected in a pattern recognition task...", and Sec. 6 attributes the gain to "better clustering in some consonant classes and less vowel visemes". The 2011 paper says the same ("probably because its vowel class configuration", Sec. 6). The non-comparability across class counts is also conceded: Sec. 2 says "It is not a simple task to compare these maps because the total viseme number and the total phoneme number are different", and the Fig. 4 caption says the guessing rate is "different for each map".
- Fix: Verdict: "The abstract credits a linguistically motivated set, but the authors' own analysis attributes Jeffers' lead to fewer, larger classes (Sec. 5.2, Sec. 6), and they concede that the maps differ in class count (Sec. 2); the reported correctness therefore cannot separate map origin from class count." M08 closing: "Verdict: standard; as the authors note (Sec. 5.2), class count explains the ranking." Keep the bullet but open it with "The authors themselves attribute..." This cuts about 40 characters.

### F3 (high): EUSIPCO 2011 is labelled [concurrent] but used as prior work, and the M08 verdict rests on it
- Location: Verdict sentence 2; M08 body; Appendix M08 ("counted as a prior because the target builds on it"); References [2] ("counted as a same-group prior. [concurrent]"); M12 audit read_fulltext (role "prior", timing "concurrent") and tally.read_prior. The M12 audit is a published table after publish.
- Evidence: First public 2011-08-29 falls inside the 2011-08 to 2012-08 window. SKILL.md step 4: "Neither [concurrent] nor [later] counts as prior work". rules.txt asks for the authors' own *earlier* papers to be counted as same-group priors. The target cites the 2011 paper as earlier work (p. 2: "taken from previous work by the authors"; Sec. 3; Sec. 4.2), so it is earlier in fact but [concurrent] by the window rule. The review now carries both labels at once. Under the verdict table, "not ahead" does not need this paper: `ahead` requires repetition, and the target has one corpus, one split and no spread (Sec. 4.1, Figs. 3-4). The read prior Xue et al. is also available, subject to F4.
- Fix: Choose one framing and state it once. Recommended: keep the [concurrent] label (window rule) and describe [2] as "the authors' own predecessor, cited by the target (Sec. 3, 4.2)". Rest "standard, not ahead" on the ahead rule ("one corpus, one split, no spread: the repetition `ahead` requires is absent") and use [2] only to show that the five-map result repeats the authors' 2011 four-map ranking (a disclosure point). In References and the Appendix, replace "counted as a same-group prior" with "cited by the target as earlier work". In the M12 audit, set the EUSIPCO entries' role to "concurrent" or drop them from read_prior. Rewording the Verdict sentence keeps the length roughly equal.

### F4 (medium): the only prior "inventory comparison" (Xue et al. 2005) is a marker-based consonant classification for synthesis, outside the stated population
- Location: Verdict sentence 2 ("compared viseme and phoneme inventories on one talker"); M08 usual approach ("1 compares inventories [3]"); Appendix M08 ("comparison of viseme sets 1 [3]").
- Evidence: Xue et al. Sec. 2.1: "The optic data were from 3D recordings of 17 markers placed on the talker's cheeks, lips, and chin". Features are static, "extracted at the mid-phoneme position" (Sec. 2.2). The task is consonant-only GMM/MAP classification. The stated goal is "to synthesize highly intelligible 3D talking faces" (Sec. 1). The units are Phoneme, Kricos-viseme and Jiang-viseme. The Appendix population is "camera input with lip reading", so this is not a camera-based continuous recognizer.
- Fix: State the conditions where it is cited: "Xue et al. [3] compared phoneme and two viseme units for mid-phoneme consonant classification from facial markers (one talker)". In the Appendix, note that it enters the pattern count although its input is markers. Do not let it carry "not ahead" alone (see F3). To keep the length, drop "Harte and Gillen's later TCD-TIMIT baseline uses Neti visemes [6]", which repeats the M12 SOTA line.

### F5 (medium): priors from the target's reference list that compare unit inventories are not named
- Location: M08 body and Appendix M08 (only [2] is added from the reference list).
- Evidence: rules.txt says to "check the target's own reference list for priors missing from the ledger and name them". The target cites Saenko 2004 (Sec. 2, "despite a lack of evidence that it is better than the first definition (Saenko, 2004)"). Its journal form, Saenko et al. 2009 TPAMI (`rs-19574628-saenko`, prior, inside the 95-decoder population and tagged viseme_units), compares "AF-based versus viseme-based observation models" as recognition units. That is a prior unit-inventory comparison the pattern missed. Hilder, Theobald and Harvey 2010 (`isca-hilder10_avsp`, cited in Sec. 6) compares data-driven gesture visemes with a "typical phoneme-to-viseme mapping". It is not a recognizer and is absent from pop.json. Bozkurt et al. 2007 (cited, Sec. 2) compares phoneme and viseme units for speech-driven lip animation. Hazen et al. 2004, Neti et al. 2000 and Goldschen et al. 1994 each use one inventory, and Lee and Yook 2002 is audio-to-visual conversion, so none of these is a comparison. Bear et al. 2014 is [later] and correctly labelled.
- Fix: In the Appendix add "Priors in the target's reference list: Saenko (2004; TPAMI 2009 [n]) compares articulatory-feature with viseme units; Hilder et al. (2010) and Bozkurt et al. (2007) compare viseme definitions outside recognition", and change the prior comparison count to 2 (Xue, Saenko 2009) or explain why Saenko is excluded. The Appendix does not count toward the 7,000-character body.

### F6 (medium): the later comparisons are summarised selectively; Jeffers does recur
- Location: Verdict sentence 5 ("do not put Jeffers first"); M08 body ("On word-level yardsticks Jeffers does not recur: on AVLetters2 ... Lee is best [4]; on RMAV ... Woodward with Disney visemes is best and coarser sets do better [5]").
- Evidence: Bear et al. 2014 Sec. 4: "The best performance in terms of correctness is of a combination of vowels from Lee and consonants from Jeffers". Bear and Harvey 2017: in the continuous-speech (RMAV, speaker-independent, Fig. 4) critical-difference plot, the vowel ranking is Disney 1.0, then Jeffers 2.07. Their text also says "a few coarsely defined visemes are better than a greater number of finely defined ones", which agrees with the target's class-count explanation rather than refuting it. Both studies pair vowel and consonant maps rather than scoring whole maps.
- Fix: "Later word-level comparisons that pair vowel and consonant maps do not rank whole Jeffers first, though Jeffers consonants are in the best AVLetters2 pairing [4] and Jeffers vowels rank second on RMAV, where coarser sets do better [5]." Delete "Jeffers does not recur". The added length is offset by the F4 cut.

### F7 (medium): the M08 table count does not match the design it is attached to
- Location: 13-components table, M08 row ("One fixed inventory, 95 prior decoders (pattern match 14)"); slots.json M08 `field`/`matched`; M08 usual-approach line ("before 2011-08 a recognizer fixed one unit inventory: ... 14 name viseme units").
- Evidence: `matched` = 14 is the viseme-units count. "One fixed inventory" would be the 94 of 95 not tagged as comparisons (inference), and a mention count cannot establish that an inventory was fixed. The brief requires a table count to be a design count for the named design.
- Fix: In slots.json M08 set `field` to "Viseme units named, 95 prior decoders" (matched 14, tier pattern match). Alternatively, keep "One fixed inventory" with matched null. The body line can stay as it is.

### F8 (medium): state-of-the-art conditions are incomplete, and the M12 gain is not like-for-like
- Location: M08 SOTA line ("CD-DNN, Eigenlips, lexicon"); M12 SOTA line ("44.61% ... against the corpus baseline of 34.77%"); table M12 SOTA cell.
- Evidence: Thangthai et al. Sec. 2.4: decoding uses a WFST with "the pronunciation dictionary and the word bi-gram language model", and Sec. 5.3 adds "we have not optimised the scaling factor used in our language models". The 34.77% baseline is mono-viseme, "44-coefficient DCT feature with 4-state HMMs and 20 Gaussian mixtures per state" (Sec. 4.1). 44.61% is CD-GMM + SAT on Eigenlips (Table 3). Features, context dependence and adaptation all differ, and the baseline is as reported by [6]. The rules require the LM and the deciding conditions to be named.
- Fix: M08: "(CD-DNN, Eigenlips, lexicon and word bigram LM)". M12: "44.61% ... (CD-GMM + SAT, Eigenlips), against 34.77% for the corpus's mono-viseme DCT HMM baseline as reported there". To keep the length, drop the M03 SOTA count line (F10).

### F9 (medium): the Appendix "read in full" contradicts verification_status
- Location: Appendix M08 ("Read in full: [2], [3] (deciding priors); [4], [5], [6] ([later], state of the art)"); extra.json `verification_status.reading` ("Deciding prior Xue et al. 2005 and the later comparators read in the passages that hold the design or value").
- Evidence: The two statements cannot both be true. SKILL.md requires that deciding priors for "not ahead" or absence claims are read, and that the Appendix states what was read.
- Fix: Make them agree. Either "Read: [2] in full; [3], [4], [5], [6] in the passages holding the design or value", or record full reads in the audit read_fulltext entries and update verification_status.

### F10 (medium): the M03 slot mixes rule and content
- Location: M03 section and table row; slots.json M03.
- Evidence: (a) The "This paper" cell is filled ("Tuned on Jeffers; 1-60 mixtures per class") next to `not_reported`. The frequent-errors list says "no `not_reported` with a filled cell", and what is not reported is the selection data. (b) The usual-approach line gives the minority design (7 of 95 name a selection set), not the usual one: no named selection set, 88 of 95 (inference, pattern match). (c) The table field "Selection set named in 7 of 95" shows a count although M03 has no audit and `matched` is null, which the brief forbids. (d) The SOTA line ("240 of 768 [later] decoders ...") is a count, not a result on this slot's step.
- Fix: slots.json M03 `choice` = "Selection data not stated"; `field` = "No named selection set" with no count. Body usual-approach: "most prior decoders name no selection set (7 of 95 do; pattern match, M12 audit)". SOTA: "TCD-TIMIT fixed train/test lists [6]" and delete the 240/768 clause. This is a net cut of about 60 characters.

### F11 (low): Jeffers' phoneme count is inconsistent inside the target, not only between papers
- Location: second bullet of "Where the claims outrun the evidence"; Question 4.
- Evidence: Target Table 1 lists 50 distinct TIMIT phonemes for Jeffers (inference: 2+9+4+1+2+4+2+2+13+8+4 entries with /ao/ in both /G and /I), but Sec. 2 and Table 6 say 43. Neti is 43 in Sec. 2 and 42 in Table 6, and Table 2 lists 42. The 2011 Table 1 has 50 with no duplicate /ao/. The inconsistency is therefore internal to the target, and Table 1 makes Jeffers many-to-many.
- Fix: Shorten the bullet to "Table 6 says Jeffers clusters 43 phonemes, but Table 1 lists 50 with /ao/ in two classes (inference); Sec. 2 and Table 6 give Neti 43 and 42." Drop the 2011 comparison of counts (EUSIPCO stays cited elsewhere). The length is about the same.

### F12 (low): Table 1 occurrence rates are for spoken English, and Sec. 5.2's big classes are /B and /I
- Location: M12 body ("Class priors are skewed: Jeffers /I and /J carry 31.46% and 21.10% of occurrences (Table 1) ... two large classes (Sec. 5.2)").
- Evidence: The Table 1 caption gives "occurrence rate in spoken English (Jeffers and Barley, 1971)", not VidTIMIT label priors. Sec. 5.2 names "/B and /I" as Jeffers' two big vowel classes, and /J is a consonant class.
- Fix: "Jeffers /I and /J cover 31.46% and 21.10% of spoken English (Table 1), 52.56% together (inference)". Cite Sec. 5.2 only for "/B and /I" if it is kept.

### F13 (low): reviewer position attributed to the paper
- Location: M12 closing ("Verdict: standard; this yardstick does not rank maps (Sec. 5.2)").
- Evidence: Sec. 5.2 does not say this. The point comes from the review and from Bear et al. 2014 [4].
- Fix: "Verdict: standard; with class counts differing, this yardstick does not rank maps [4]."

### F14 (low): where the 2011 paper is cited in the target
- Location: second bullet of "Where the claims outrun the evidence" ("cited only for feature settings (Sec. 3)").
- Evidence: It is cited on p. 2 (Sec. 1, "taken from previous work by the authors"), in Sec. 3 and in Sec. 4.2, always for settings. The point stands, but the location is incomplete.
- Fix: "(Sec. 1, 3, 4.2)".

### F15 (low): guessing-rate bullet
- Location: third bullet of "Where the claims outrun the evidence" ("'little better than a guess rate' (Sec. 5.2) with no rate stated"); Question 2.
- Evidence: The Fig. 4 caption points to Table 6 ("different for each map, see Table 6"), so the rate is implied as 1/classes but never given numerically.
- Fix: "with the rate only implied by class counts (Fig. 4 caption)".

### F16 (low): today's state of the art lacks conditions and the attribution is indirect
- Location: M08 SOTA ("Today's units are sub-word tokens: USR 2.0 (2026), 17.6% WER on LRS3 with 1,000 SentencePiece tokens [7]"); M08 body ("Harte and Gillen's later TCD-TIMIT baseline uses Neti visemes [6]").
- Evidence: USR 2.0 reaches 17.6% with the Huge model "trained on ~2500 hours of unlabelled data", with joint CTC-attention decoding at beam size 40. "Today's units are sub-word tokens" rests on one paper. Harte and Gillen is not in the reference list, and its content comes through [6].
- Fix: "USR 2.0 Huge (2026; about 2,500 h unlabelled data) reaches 17.6% WER on LRS3 with 1,000 SentencePiece tokens [7]". Delete the Harte and Gillen sentence (see F4), which saves more than it adds.

### F17 (low): wording in the published audit notes and an unlabelled Appendix tuple
- Location: M08 and M12 audit `usual_approach.note` ("neither unit pattern 73 (unclassified)", "neither partition named 44 (unclassified)", "reference-list residue"); Appendix M12 "[Concurrent] (6): 2, 1, 2, 0, 0".
- Evidence: The audits become published topic tables, and "left unclassified"-type wording is on the banned list. The concurrent tuple has 5 numbers against the 7 categories listed for prior, so the reader cannot map them.
- Fix: Replace "(unclassified)" with "(neither pattern)" and "reference-list residue" with "map names in reference lists only". Label the tuple: "[Concurrent] (6): speaker-independent 2, speaker-dependent 1, spread 2, selection set 0, chance 0" (same for [later]).

## Length

The body is 6,986 of 7,000 characters. Applying F1, F2, F3, F6 and F8 adds about 250 characters. Deleting the Harte and Gillen sentence (about 75), the M03 SOTA count (about 110) and the 2011 count comparison in the bullet (about 60), and shortening the Verdict sentence in F2 (about 40), cuts about 285. The total stays under 7,000.
