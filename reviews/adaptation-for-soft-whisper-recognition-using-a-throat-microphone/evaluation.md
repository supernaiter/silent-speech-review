# Evaluator: a language model separate from the writer

Review: "Adaptation for Soft Whisper Recognition Using a Throat Microphone" (Jou, Schultz, Waibel, Interspeech 2004 - ICSLP).
Date of evaluation: 2026-12-05. Sources checked: the target text and PDF-derived text, the follow-up (ICASSP 2005), Graciarena et al. 2004, Suzuki et al. 2019, Farhadipour et al. 2024, Fukumoto 2025, Heracleous et al. 2007, Heracleous et al. ASRU 2003, Crossref and arXiv metadata, and the published M03, M04 and M12 topic tables.

## Confirmed without change

- DOI 10.21437/Interspeech.2004-565 resolves on Crossref to this paper (Jou, Schultz, Waibel; Interspeech 2004, pp. 1493-1496; published 2004-10-04). The first page carries the same DOI and "October 4-8, 2004". First public 2004-10 and the window (prior before 2004-04, [concurrent] 2004-04 to 2005-04, [later] after 2005-04) are correct. The text read is the target itself.
- DOIs of [3], [4], [5], [6], [7], [8], [12] resolve to the cited works; arXiv 2407.21211 and 2501.01636 match [9] and [11].
- M02 design: §3.4 fits one transform per phone ("for each phone ... The linear regression transformation P for the phone can be found by P = Yt Yr+") and applies it "to the BN data to simulate the throat microphone data for re-training". Correct as stated.
- Whole-error arithmetic: every soft-whisper cell (throat and close-talk) in Tables 2 and 4-10 is a multiple of 1/420 (e.g. 99.3 = 417, 60.0 = 252, 41.7 = 175, 41.4 = 174, 33.3 = 140, 32.9 = 138), and every Table 3 cell is a multiple of 1/105. FSA-SAT over FSA is one word; 40 to 50 iterations is two words. Correct.
- Per-speaker diagonal of Table 3: 46.7, 82.9, 41.9, 63.8, so 41.9-82.9 is correct.
- The follow-up quote is exact: "Note here we select the best model by its performance on the target test set without using a development set." (Sec. 5.2, footnote 5). So is "on such a small test set, some other smaller improvements are not" (Sec. 6).
- 32.9 vs 33.8: the follow-up's footnote 3 defines its senone baseline as "LMR-MFCC +FSA +FSA-SAT +Group FSA/MLLR +50-iter" citing this paper, and its Table 4 baseline is 33.8. Correct.
- Suzuki 2019: 14.3% to 12.9% CER, 11 male speakers about 6 hours of parallel data, 6 male test speakers about 30 minutes, Japanese voiced speech. Correct; throat versus voiced/whisper, language and metric are stated.
- Farhadipour 2024: 9.22% WER (beam search, Table III); Whisper Large-v2 untuned 18.8% whispered and 16.69% normal (Table II); texts identical across styles. Numbers correct.
- Heracleous 2007: 83.7% clean and 53.3% at 60 dBA word accuracy on average over four noise types. Correct.
- Reused M03, M04 and M12 tables: every published key is unchanged and every published list (candidates, read_fulltext, recall_sample, sota_candidates) is an unchanged prefix; only keys suffixed with this review's slug are added. The published tally and ledger_tally keys are unchanged.

## Findings

### 1. High - M02 absence claim misses two prior paired-channel designs
Location: Verdict, sentence 2 ("M02 appears in 0 of 3 prior recognizers"); M02 section, paragraph after State of the art; Appendix M02 ("prior 3 studies, paired channels 0, mapping 0"); extra.json M02 dated_counts.prior; slots M02 note.
Evidence: The M02 inclusion rule counts "a test-time mapping with both microphones" as paired data. Two such designs predate 2004-04. (a) Graciarena et al., IEEE Signal Processing Letters 10(3), March 2003 (doi:10.1109/LSP.2003.808549): the concurrent paper [8] says of its own LVCSR task "Preliminary results were published in [4]", and that the mapping needs "only a small untranscribed 'stereo' or parallel database" (Graciarena 2004, Sec. 1). This letter is already listed in the M12 dated counts as a prior. (b) Zheng et al. 2003 [7], the target's own reference [3], described by [8] Sec. 1 as "a combined microphone approach using a bone-conducting microphone ... The feature combination of the two microphone signals is done with the SPLICE algorithm, which is similar to the POF algorithm". The target's §1 says that in [7] "the air- and bone-conductive channels were combined for full speech recognition". The review lists [7] as "outside the population" and gives the stereo-trained mapping only as [concurrent] work.
Fix: State that none of the 3 ledger whisper and murmur recognizers uses paired channels, but that two prior throat or bone studies learned test-time mappings from stereo recordings: Graciarena 2003 (described through [8], labelled) and [7]. Keep "the target reverses the direction" as the real difference: it simulates throat-channel training data from an air-microphone corpus, and needs no second microphone at test. Count them in the Appendix (prior: paired channels 2, outside the ledger) and in extra.json. Wording: "Prior stereo-trained mappings [7] and Graciarena 2003 (cited in [8]) need both microphones at test; the target instead simulates throat training data." (about +150 characters; see finding 17 for cuts.)

### 2. High - M12 population omits prior conducted-sensor noise studies the writer already lists
Location: M12 section (Usual approach, "the 2 prior conducted-sensor studies"; closing sentence "Two earlier ledger studies are fewer than the behind rule needs"); Appendix M12; extra.json M12 dated_counts.prior_cited_elsewhere.
Evidence: The M12 dated counts list "Graciarena et al. IEEE SPL 2003" and "Strand et al. ASRU 2003" as prior, but the review names neither. [8] Sec. 1 says its first task used "speech with artificially added M1 tank noise and a second using speech recorded in an M1 tank cockpit", with preliminary results in the 2003 letter. That is noise physically present, and also noise added digitally. The target's §1 describes [7] as showing that "air-transmitted environmental noise affects the recording less". So at least three to four prior conducted-sensor studies tested in noise, while the review reports 2 of 2 and calls it standard because there are too few. The 2003 letter's digitally added noise also makes "noise physically present, 2 of 2" a fragile usual approach.
Fix: Name the outside-ledger priors (Graciarena 2003 through [8]; Strand 2003, doi:10.1109/ASRU.2003.1318460; [7]) in the Appendix with their designs where known. Say explicitly that the behind rule is not met because it counts ledger papers, which are 2, and that the outside-ledger studies would bring the count to 3 or more. Or read one of them and reconsider the verdict. Keep it to one sentence in the body.

### 3. High - The authors' own statement on pooling is not credited, and its scope is understated
Location: M02 section ("§3.4 does not say whose speech fitted the transforms, the only paired corpus described is the test speakers' (§2.2)"); M03 section ("a step pooled over its four speakers (§3.5-3.6)"; "Pooling over the test speakers (41.4% to 36.9%) yields a closed-set system"); Questions, item 1.
Evidence: §3 states: "Note that MLLR and FSA are speaker-dependent, i.e. the recognizer adapts and tests on the same speaker's data; the other adaptation methods make use of the adaptation data of all test speakers." The notes already hold this sentence. LMR re-training, FSA-SAT and the group steps are all "other adaptation methods". So the paper itself says the phone transforms and SAT use the four test speakers' data. Pooling starts at LMR (60.0% to 49.8%, Table 10), not at the group step. The review presents the closed set as its own finding and asks a question the paper largely answers.
Fix: Rewrite to credit §3: "§3 states that every step except MLLR and FSA uses all four test speakers' adaptation data, so from LMR on (60.0% to 32.9%, Table 10) the recognizer is fitted to its test speakers; no held-out speaker is tested." Narrow Question 1 to "Which of each speaker's 50 normal-speech sentences fitted the phone transforms?", or drop it. The net change in length is about zero.

### 4. Medium - Table 3 is internally inconsistent with Table 2, and the review cites it without noticing
Location: M03 section ("Per speaker, supervised MLLR leaves 41.9% to 82.9% (Table 3)"); Where the claims outrun the evidence.
Evidence: The Table 3 diagonal is 49 + 87 + 44 + 67 = 247 errors of 420 words, which is 58.8% (inference). Table 2 gives supervised MLLR on soft whisper and throat as 60.0% (252 errors). The 58.8% value is Table 2's supervised+unsupervised I column. Either Table 3 is not the supervised-only system, or the aggregation differs. Separately, the normal-speech cells in Table 2 (9.6, 8.5, 9.0, 23.7) are not multiples of 1/420, which suggests different normal-speech test texts or a different aggregation (inference).
Fix: Add one bullet: "Table 3's speaker-dependent diagonal pools to 58.8% (inference), not the 60.0% Table 2 gives for the same system." Shorten the M03 sentence to "Per speaker, supervised MLLR leaves 41.9% to 82.9% (Table 3)" and drop "a spread larger than any later aggregate gain (inference), and no later result is per speaker" to pay for it.

### 5. Medium - M04 state of the art is not the best matching value
Location: M04 State of the art; 13-components table, M04 row; extra.json M04 state_of_the_art.
Evidence: The review gives an untuned Whisper Large-v2 at 18.8% WER as the state of the art. The same paper reports 9.22% WER after fine-tuning (Table III). The published M04 table's state of the art is 93.9% word accuracy for 20k-word NAM dictation (naist-4824). The rule is to take the best matching entry, with conditions.
Fix: Use the best matching value, or state why an untuned value is the comparison point (for example "an untuned general recognizer, as a floor"). In either case add the deciding conditions: air microphone, Irish-English read speech, open vocabulary, 33 whispered utterances per speaker. State that it is not like-for-like with a throat microphone.

### 6. Medium - M03 state of the art hides whispered training data
Location: M03 State of the art ("a self-supervised normal-speech model fine-tuned on 17 plus 3 hours").
Evidence: Farhadipour 2024 Sec. IV: "The proposed system was fine-tuned using 17 hours of wTIMIT whispered and normal speech with a Singaporean dialect, along with 3 hours of normal speech with an Irish dialect from the CHAINS dataset." So the 17 hours include whispered speech. The comparison with the target's normal-speech-only transfer is not like-for-like.
Fix: "fine-tuned on 17 hours of whispered and normal speech plus 3 hours of normal speech" (about +30 characters).

### 7. Medium - M12 state of the art omits the deciding conditions; JSON timing is wrong
Location: M12 State of the art; 13-components table, M12 row; extra.json M12 state_of_the_art.timing.
Evidence: Fukumoto 2025 Sec. 2.2-2.3: "The experiment was conducted on a single subject, an adult male". There were "15 commonly used Japanese phrases", each "whispered three times". The sensor is an ear-canal microphone with active noise cancellation, and the recognizers are off the shelf with "No additional learning, personalized adaptation, or enrollment". The review says only "on fixed phrases". The Heracleous 2007 clause omits one female speaker and 24 utterances per noise level. extra.json gives the 2025 work timing "prior"; relative to this target it is [later].
Fix: "one speaker, 15 Japanese phrases, in-ear microphone". Drop the Heracleous 2007 clause to save about 75 characters, or add "one speaker". Set the timing to "later".

### 8. Medium - The authors' own caveats are presented as the reviewer's findings
Location: Verdict, last sentence; M12 section; verdict.json position.
Evidence: §3.1: "However, we chose to use the throat microphone in our research for its potential advantage of noise robustness." The review writes "chosen for noise robustness (§3.1), which is never tested". The authors also concede that "the amount of adaptation data is small" (Abstract) and label the group-MLLR explanation as speculation (§3.6). See finding 3 for §3's statement on pooling.
Fix: "chosen for its 'potential advantage of noise robustness' (§3.1), which the quiet-room data (§2.2) never test." Credit the §3 pooling statement as in finding 3.

### 9. Medium - Itoh et al. 2001 is unresolved and treated differently in M03 and M04
Location: Appendix M03 ("one unclassified prior (Itoh et al. 2001)"); Appendix M04 (counted among "the others"); extra.json M03 unclassified_prior; M03 and M04 dated counts.
Evidence: Itoh, Takeda, Itakura, "Acoustic analysis and recognition of whispered speech", ASRU 2001 (doi:10.1109/ASRU.2001.1034676) is a prior whisper recognizer. In M03 it is outside both the numerator and the denominator (2 of 3). In M04 it is in the denominator but outside the numerator (3 of 6), which counts an undetermined design against the usual approach.
Fix: Settle its design or report it the same way in both slots: M03 "2 of 3 with a known design; one prior whisper recognizer [Itoh 2001] does not state its transfer", and M04 "3 of 5 with a known design". Replace "unclassified" with "design not reported".

### 10. Medium - Process wording in the published Appendix and JSON
Location: Appendix M02 ("29 recall-sample snippets: none before 2004-04"; "29 more folders by full text"); Appendix M04 ("62 more folders by full text"); extra.json and the review JSON: "recall_sample_check": "29 full-text recall-sample snippets read: ...", "(transfer method not stated in the citing text)", "checked by reading" in three tier fields, and "Tatara 2002 added as a known item".
Evidence: "recall snippets" and "folders" describe the search tooling, not the literature. "citing text" and "checked by reading" are notes on the review process.
Fix: Appendix: "Full-text pattern sample: 29 studies, all first public after 2004-04, none with paired-channel training"; "29 more studies by full text". JSON: same wording; tier "pattern match, unique studies"; "Itoh et al. 2001: transfer method not reported"; "Tatara 2002 included as a known item" → "Tatara 2002 included by the inclusion rule".

### 11. Low - The Verdict widens the follow-up's concession
Location: Verdict, sentence 3 ("a practice the follow-up concedes [3]"); verdict.json position ("as the authors' follow-up concedes"); first bullet of Where the claims outrun ("the follow-up says smaller gains on this set are not significant").
Evidence: Footnote 5 of [3] concerns that paper's own model selection. The significance remark in its Sec. 6 concerns its own stream-decoding gains on the same test set. The findings bullet ("as the follow-up states for its own choice") is accurate; the Verdict is broader.
Fix: "...chosen on that test set, as the follow-up concedes for its own model choice [3]"; "the follow-up calls its own smaller gains on this set not significant [3]".

### 12. Low - M02 tier label
Location: M02 Usual approach and Appendix ("3 of 3 prior (pattern match, unique studies)").
Evidence: The usual-approach note says "2 matched by the ledger pattern, Tatara 2002 added as a known item".
Fix: "3 of 3 prior (2 pattern match, 1 known item; unique studies)".

### 13. Low - Suzuki 2019 has a slightly lower value
Location: M02 State of the art; table M02 row.
Evidence: Suzuki 2019 Table 2: front-end initialised from FM-LSTM with a random back-end reaches 12.8% CER (KD, soft labels). 12.9% is the abstract figure.
Fix: Keep 12.9% (the headline configuration) or use 12.8% with "Table 2". Optional.

### 14. Low - References lack existing DOIs
Location: References [1], [2], [10].
Evidence: Crossref gives doi:10.1109/ASRU.2003.1318406 for [2] and doi:10.1145/1107548.1107577 for [10] (published 2005-10-12). [1] has pages 1493-1496 on Crossref.
Fix: Add the DOIs to refs.json for [2] and [10], and the pages for [1].

### 15. Low - Audit role and read entries disagree with the Appendix
Location: M03 audit, appended read entry for [3] (role "prior", timing "concurrent"); Appendix M12 ("Read in full: ... [12] (state of the art)").
Evidence: A [concurrent] work cannot have role prior. The M12 audit has no read entry for [12]; its read entry sits in the M03 table.
Fix: Set the role to "concurrent" or "related". Either append a read entry for [12] under this review's key in the M12 table, or move [12] to the M03 Appendix line.

### 16. Low - The plan holds no inclusion rule for M02
Location: plan.json, M02 topic ("inclusion_rule": "see audit"; "pattern": "population of the M03 topic table").
Evidence: The procedure requires the inclusion rule in the plan before the tally.
Fix: Copy the audit's M02 inclusion rule and patterns into the plan.

### 17. Low - A results restatement and a mislabel spend characters
Location: M02 section ("Controls are sound: downsampling 60.5%, sigmoidal filtering 54.5%, LMR 49.8% (Tables 4-6).").
Evidence: These are alternative re-training recipes, not controls, and the sentence restates Tables 4-6. The body is at 6,988 of 7,000 characters.
Fix: Delete it (about -95 characters). Together with the cuts in findings 3, 4 and 7 (about -75 for the Heracleous 2007 clause, about -90 for the "spread larger" clause, and Question 1), this frees about 330 characters for findings 1, 2, 4, 6 and 7.

## Count

17 findings: 3 high, 7 medium, 7 low.
