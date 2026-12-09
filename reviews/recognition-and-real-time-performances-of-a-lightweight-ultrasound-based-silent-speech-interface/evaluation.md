# Evaluator: a language model separate from the writer

Review: recognition-and-real-time-performances-of-a-lightweight-ultrasound-based-silent-speech-interface (Cai, Denby, Roussel, Dreyfus, Crevier-Buchman, Interspeech 2011, doi:10.21437/Interspeech.2011-410). Date: 2026-12-09.

Sources checked: target text (both copies, identical content), Ji et al. 2018 (Tables 2-3, Secs. 1.2, 4.2), Li et al. 2019 (Sec. 3.3, Table 2), Wand and Schultz 2011 (Secs. 3-5.4, Table 1), Janke et al. 2010 (Table 1), Janke et al. BIOSIGNALS 2010, Wand et al. 2009, Hueber et al. 2010 (Sec. 4), Florescu et al. 2010, Denby et al. ISSP 2011, Cai et al. ICPhS 2011, Wang et al. 2014, Lucey et al. 2005, Heracleous and Hagita 2010 (NAM), Potamianos et al. 2001, Willett et al. 2023; the three audits; the published M06 table and the published reviews of Hueber 2010, Ji 2018 and Wand 2011.

Gates rerun on a copy: check_review.py 0 FAIL, 1 WARN (read budget, caused by the reused M06 table), body 6,851 characters; verify_quotes.py 112 found, 0 missing; audit_tally.py no FAIL/WARN. All nine DOIs resolve to the stated titles, authors and pages. No Japanese, no model names, no banned wording in the .md, verdict/slots/row/extra/refs/plan JSON or the new audit keys. `short` is 192 characters, no slot codes, standing first. Five `<!--calc-->` marks; all five calculations are correct (35.6 = 79.08-43.50; 5.1/8.5; 7.86/8.54; 46 = 5,000/108; 82.6 = (1,023-17-23-138)/1,023). Ji Table 2 confirms 17 insertions, 23 deletions, 138 substitutions, 862 of 1,023 correct, 84.26%, 17.4% WER; 84.16% equals 861/1,023, so the discrepancy is one word. All audit candidates have non-null pids; the M06 audit keeps every published key (only `read_fulltext` and `used_by` were appended, plus three slug-suffixed keys). Speaking mode: TIMIT training and the WSJ0 test were articulated silently (Sec. 3: "silently and in the non-verbalized punctuation (NVP) manner"; WSJ0 "read by the Speaker BD in the same way"), confirmed by Ji Sec. 2 ("recorded silently, i.e., without any vocalization").

Counts: 1 high, 5 medium, 12 low.

## Findings

### 1. High: the standing label "new best" is not supported on a matched condition
- Location: Verdict sentence 1; verdict.json `standing.at_publication` and `basis`; extra.json `standing`; `short` ("Best silent-speech word result of 2011").
- Evidence: the review itself states in the M07 section that "Sensors and speakers differ, so the ranking is not matched". The 19.04% prior differs on more than sensor and vocabulary. (a) It is a mean over the 13 silent test sessions of two speakers, from multi-session systems whose test session is part of the training set (Wand and Schultz 2011, Sec. 5.1: "The session on which such a system is tested is always part of the training sessions"; Sec. 5.3). (b) The test set is the same 10 BASE sentences in every session (Sec. 3), and the trigram's test perplexity is 24.24 (Sec. 4). (c) The target reports no WER and no perplexity, so the at-publication comparison only works through a 2018 rescoring. Rule (b) of SKILL step 4 needs a matched task and condition. The text supports `first of its kind` instead: the first silent-articulation sentence recognizer decoding with a 5k or 20k vocabulary. The prior silent maximum was 108 words.
- Fix: set `standing.at_publication` to "first of its kind". Rewrite Verdict sentence 1 along these lines: "At publication this was the first recognizer of silently articulated sentences with a 5,000-word vocabulary: 84.16% of words correct (17.4% WER in the later rescoring [2]). The best earlier silent sentence result, 19.04% WER, was averaged over two EMG speakers whose test sessions were in training, and decoded 108 words with a trigram of test perplexity 24.24 [3]. On the same archived test the WER is now 6.17% [4]." Rewrite `short` to match, for example: "First silent-speech recognizer with a 5,000-word vocabulary (17.4% WER; earlier silent best 108 words); now 6.17% on the same data. ...". The M07 `ahead` verdict still stands under rule (c).

### 2. Medium: the standing and M07 "first" claims leave the murmur and lip-video boundary unstated
- Location: Verdict sentence 1 ("best word-level result for silently articulated continuous speech"); M07 section.
- Evidence: before 2011, non-audible-murmur recognition reached 93.9% word accuracy on a 20k-word Japanese dictation task. Heracleous and Hagita 2010 (isca-heracleous10-nam, Sec. 1) cite Heracleous et al. 2004 for this, and the collection also holds Nakajima et al. 2003 (20K 3-gram, "above 90%"). Visual-only large-vocabulary recognition of voiced video (Potamianos et al. 2001, 10,400 words) also predates the target. The Appendix excludes both, correctly under its rule. The Verdict sentence, though, does not say "non-acoustic", and a reader who counts murmur as silent speech (Denby et al. 2010 does) will read the claim as false.
- Fix: qualify Verdict sentence 1 and the M07 Usual-approach line with "from articulator signals without any acoustic input". In the M07 section, add one sentence naming the two boundary cases with their numbers and the reason they fall outside.

### 3. Medium: Ji et al. 2018 Table 3 is described with the language models reversed
- Location: M07 section ("another 5k bigram moves a later system from 17.40% to 12.71% WER [2]"); claim table row for this sentence.
- Evidence: Ji Sec. 4.2 says the SSC benchmark, and so the target, used lm_wsj_5k_nvp_2gram, and that the alternative, lm_csr_5k_nvp_2gram, is "less task-specific". In Table 3 the Triphone2b DCT system gives 17.40% with the CSR LM and 12.71% with the WSJ LM; the DNN gives 11.44% and 6.45%. The 12.71% therefore comes from the target's own bigram, and "another" bigram makes results worse, not better. The published review of Ji 2018 reads Table 3 the same way: "with the same WSJ bigram the paper's own GMM gives 12.71%".
- Fix: "a less task-specific 5k bigram raises a later triphone system from 12.71% to 17.40% WER and its DNN from 6.45% to 11.44% (Table 3 of [2])". This version supports "the language model does most of the work" more directly.

### 4. Medium: the M13 state of the art is not like-for-like, and the boundary that drops neural recognizers is not justified
- Location: M13 "State of the art" line; slots.json M13 `sota`; extra.json M13 `state_of_the_art`.
- Evidence: Wang et al. 2014 is a DTW classifier over a closed set of 60 phrases, with latencies of 1.403-3.086 s. The target's claim concerns continuous decoding at 5k-20k words. The M13 audit leaves all 218 later candidates with `speed_reported` null, so the state of the art was not picked from a classified later population. A later online large-vocabulary silent recognizer is in the collection: Willett et al. 2023 (doi-10.1038-s41586-023-06377-x), which decodes in real time with a 125,000-word vocabulary and reaches 24.7% WER online for silent attempted speech (Table 1, "125,000-word, silent"). The M07/M13 inclusion rule lists EEG but leaves out intracortical signals without saying why. The published review of Hueber et al. 2010 counts neural signals in its articulatory-recognizer population. rules.txt: apply one setting definition and justify a narrower boundary explicitly.
- Fix: either name Willett et al. 2023 as the M13 state of the art (online, 125k words, 24.7% WER silent) and keep Wang 2014 as the closest articulatory-sensor example, or state in the Appendix why neural recognizers are outside the setting and pick the best later online continuous articulatory-sensor recognizer. Classify the later candidates for speed, or set the SOTA tier accordingly.

### 5. Medium: the M13 `standard` verdict contradicts its own count without the reason being stated
- Location: M13 section and table row ("Of 28 prior: no speed reported (28)", verdict standard).
- Evidence: none of 28 earlier recognizers reports a speed, and the target does, so by the Appendix count the target departs from the usual approach. Under SKILL step 4, `standard` means "matches the usual approach". A defensible reason for `standard` exists but is not given: real-time large-vocabulary decoding with Julius on acoustic speech was established in 2001 (Lee et al. 2001, the target's ref. 8), and precedents from any signal count when judging novelty (rules.txt). "A decoder timing, not a real-time interface" is a judgement about scope. It is not the verdict rule.
- Fix: one sentence. "Faster-than-real-time decoding of a 5k-20k n-gram with the same engine was routine in acoustic recognition (Julius, Lee et al. 2001, the target's ref. 8), and the target times only that step." Otherwise, consider `ahead` under rule (c) with the caveat.

### 6. Medium: the M06 state-of-the-art comparison pairs different feature dimensions, and the gap is a few words
- Location: M06 "State of the art" line ("autoencoder features gave 6.17% against 6.45% for this paper's DCT"); slots.json M06 `sota`.
- Evidence: Li et al. 2019 Table 2 gives DCT 6.58 / 6.45 and Denoising CAE 6.17 / 6.24 at lengths 60 / 30. The 6.45% DCT figure at length 30 matches Ji's 30-per-modality setting, which is the target's. At matched length the comparison is 6.24% against 6.45%; at length 60 it is 6.17% against 6.58%. A 0.21-point gap on 1,023 words is about two words, from one run.
- Fix: "denoising convolutional autoencoder features gave 6.24% against 6.45% for DCT at the target's 30 coefficients per stream (6.17% at 60) [4], a gap of about two words of 1,023<!--calc-->". Keep 6.17% as the best value in the table.

### 7. Low: the target-cited 2009 thesis is left out of the population while a sentence in the text contradicts it
- Location: M07 Usual approach ("the 9 scoring sentences by words are all surface EMG"); Appendix M07 ("ref. 7, the 2009 thesis, reports 56.9% word accuracy with a word loop").
- Evidence: the Appendix itself says the prior thesis scored words, at 56.9% with an ARCTIC word loop on ultrasound and lip video (ICPhS 2011 Sec. 4.3). writer_lessons: do not drop known studies; count them as having no source text.
- Fix: count the thesis as a prior study with no source text (29 prior), and change the sentence to "of the 10 that score words, 9 are surface EMG sentence recognizers over 101-108 test words; the group's 2009 thesis scored ultrasound words under a word loop (56.9%)".

### 8. Low: "decode only the 101 to 108 words of their test sets" overlooks the 2,102-word run in [3]
- Location: M07 Usual approach sentence 1.
- Evidence: Wand and Schultz 2011 Sec. 5.4: "we extended our recognition vocabulary to 2102 words". The review mentions this run only in the Appendix.
- Fix: "... decode the 101-108 words of their test sets (one also a 2,102-word list on audible speech [3])".

### 9. Low: the audible-test reading of the 2,102-word run rests on inference, not a quote
- Location: Appendix M07 ("2,102 (EMG, audible test)"); audit recall note.
- Evidence: Sec. 5.4 says the models were tested "on the same test set as before", directly after the silent experiment of Sec. 5.3. The audible reading follows from the systems used: "best speaker-dependent and speaker-independent systems with 280 training sentences", which are the Sec. 5.1 audible systems (11.28% and 21.94%, against 33% and 50.48% at 2,102 words). No quote states it.
- Fix: add that reasoning to the audit note, or write "2,102 (EMG, the audible-test systems of Sec. 5.1)".

### 10. Low: a duplicate report is counted as a separate prior study
- Location: Appendix M07 and M13 populations (28 prior); plan.json `setting`.
- Evidence: the M07 audit includes icphs2007-hueber-ouisper with the reason "same group report of the 2007 recognizer", next to isca-hueber07-uscont. rules.txt: "dedupe multiple reports of the same experiment". plan.json and extra.json state the opposite policy ("a different paper reporting the same experiment counted as a separate same-group study").
- Fix: merge the two (27 prior), or show that the Ouisper paper reports a different recognizer experiment. Adjust "28" wherever it appears.

### 11. Low: the M06 population has no decision on the group's 2004 and 2006 ultrasound mapping papers
- Location: Appendix M06 ("8 unique studies, all by the target group, all PCA"); M06 slug-suffixed decisions.
- Evidence: the M07 audit lists Denby and Stone, ICASSP 2004 and Denby et al., ICASSP 2006 as ultrasound-image-to-vocoder mappings. The M06 inclusion rule covers feature vectors "for recognition, synthesis or articulatory mapping", yet neither paper appears in the M06 decisions. Both are prior same-group designs. The design conclusion (no DCT before 2011) is unlikely to change.
- Fix: add include or exclude decisions for both, as studies with no source text, and update the count if they are included.

### 12. Low: the M06 audit gives a concurrent paper the role "prior"
- Location: M06 audit `read_fulltext`, entry with pid conf-icphs2011-cai-visual-speech-recognition, by this slug.
- Evidence: ICPhS 2011 is dated 2011-08 and labelled [concurrent] in the review and in the decisions list.
- Fix: role "concurrent".

### 13. Low: the M13 absence claim has no recall check in its audit
- Location: M13 audit (no `known_item_recall`); M13 Usual approach ("None of the 28 earlier recognizers reports a decoding time or latency").
- Evidence: rules.txt and writer_lessons require a recall sample recorded in the audit for absence claims. The M13 audit reuses the M07 population, but the speed classification has no recall sample of its own. Possible earlier counterexamples outside the collection, unverified: Jorgensen and Binsted 2005 (web-browser control by subvocal EMG, online) and Manabe et al. 2003 (EMG mime speech, real-time demonstration).
- Fix: record a known-item recall for the speed pattern, for example over the 8 prior studies that mention real time, latency or online. Check the two named papers if they can be found, and bound the claim to the 28 if they cannot.

### 14. Low: the Gigaword test speaking mode is not stated in the target, yet the review treats it as silent
- Location: M07 ("It repeats on both test corpora ..."); slots.json M04 note ("Training and test both silent").
- Evidence: Sec. 3 says the WSJ0 test was read "in the same way" as training. For the 200 Gigaword sentences it says only how they were selected, not how they were spoken.
- Fix: M04 note "Training and WSJ0 test silent; Gigaword test mode not stated". Add a question for the authors.

### 15. Low: [7] carries a number with no supporting quote
- Location: M07 Usual approach sentence 1 (cites [7] Jou et al. 2006 and [8]); claims.md row 6.
- Evidence: the claim-table quotes come from Wand 2011 and Janke 2010. None is from Jou 2006.
- Fix: add the Jou 2006 vocabulary quote to notes.json, or cite [3] and [8] for the range.

### 16. Low: "the lip-reading default" is worded more strongly than its source
- Location: Verdict sentence 3; M06 Usual approach.
- Evidence: Lucey et al. 2005 Sec. 1 says "The DCT has gained its popularity in AVSR ...", with no count. Potamianos et al. 2001 (in the collection, Sec. 2) uses a DCT visual front end for 10,400-word recognition and would support the claim directly.
- Fix: "a common lip-reading front end [5]" or add the Potamianos et al. 2001 citation.

### 17. Low: two points the review could credit or note
- Location: Where the claims outrun the evidence; What the field needs next (M07).
- Evidence: (a) The caption of Table 4 says "on the Visual WSJ0 5k test set", yet the table also holds the two Gigaword rows, an internal inconsistency in the target. (b) Ji et al. 2018 Sec. 4.2 state themselves that a closed vocabulary "tends towards underestimation of attainable WER". An end-to-end system with a 65,000-word language model has already been run on the same archived test (20.5% WER, Kimura et al. 2020, isca-kimura20-sschallenge [later]). The "open-vocabulary test" request is therefore partly met.
- Fix: add (a) as one bullet. In the M07 next-step bullet, credit Ji's caveat and cite the 2020 result.

### 18. Low: the M12 table row reads as a contradiction, and plan.json carries a process note
- Location: M12 row ("Words correct, one speaker" | usual "WER" | standard); plan.json M07 `inclusion_rule: "see audit"`.
- Evidence: the row shows a metric that differs from the stated usual approach, with no note. Under rule 10 `standard` is acceptable here, because the omitted insertions do not undo the standing (17.4% WER including insertions). The cell should say so. "see audit" is a pipeline note.
- Fix: M12 note "words correct omits 17 insertions (82.6% accuracy); does not change the comparison". Replace "see audit" with the rule text.

## Checks that passed
- Verdict has 5 sentences; the first sentence states the standing at publication and today, with numbers and citations. No pipeline vocabulary appears before the Appendix.
- Numbers matched against sources: 84.16, 79.08, 43.50, 12.06, 69.05, 77.53, 76.91, 86.07; Julius 0.42-0.66; HTK 0.56-26.22; 500 random frames; 2,342 TIMIT sentences; Wand 19.04% and 108 words; Janke 54.52%; Hueber 2010's 2,569 items and its "universal language model" quote; Florescu "too heavy for long sessions" and 60 fps at 320x240 / 640x480; ISSP "a few seconds"; ICPhS 83% at 0.90t on a stated PC; ICPhS phonetically balanced PCA subset; Wang 2014 96.67-100% at 1.403-3.086 s; Li 6.17%; Ji 17.4%, 862/1,023, 84.26% and the GMM-HMM 17.4%.
- Chronology: Wand and Schultz 2011 (BIOSIGNALS, January 2011) is prior; ISSP 2011 (June) and ICPhS 2011 (August) are [concurrent]; Ji 2018, Li 2019 and Wang 2014 are [later]. No later work is treated as prior.
- Today's best on the archived test: no result below 6.17% was found among the papers in the collection whose text mentions the Silent Speech Challenge. Kimura et al. 2020 reports 20.5% and Ji et al. 2018 reports 6.45%.
- M07 `ahead` under rule (c) holds once findings 1 and 2 are applied. Repetition is stated: two test corpora, two feature sets, and the later GMM-HMM rerun. The deciding priors (Wand 2011, Janke 2010, Hueber 2010) were read.
