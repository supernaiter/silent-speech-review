# Evaluator: a language model separate from the writer

Date: 2026-12-09. Target: Hueber, Chollet, Denby, Dreyfus, Stone, "Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips", Interspeech 2007, doi:10.21437/Interspeech.2007-283.
Inputs checked: the review .md, compact.md, claims.md, notes.json, slots.json, verdict.json, extra.json, refs.json, the M06 audit, the target source text, and the source texts of Wrench & Richmond 2000, Uraga & Hain 2006, Hueber et al. 2008, 2009 and 2012, Hueber & Bailly 2016, Tatulli & Hueber 2017, the ICPhS 2007 Ouisper paper, the 2010 review and Zhu et al. 2007. DOIs were checked against the DOI registry.

Totals: 2 high, 5 medium, 9 low.

## High

### E1. The standing ("level with" Wrench & Richmond) is wrong: the best earlier comparable phone recognizer is Uraga & Hain 2006, which the review leaves out
- Location: Verdict, sentence 1 ("level with the 55% ..."); M06 section, paragraph 4 ("The target matches that level ..."); verdict.json `short` ("level with older articulatory sensors") and `standing` (`prior_best: null`); extra.json `component_review.standing`.
- Evidence: Uraga, E., Hain, T., "Automatic Speech Recognition Experiments with Articulatory Data", Interspeech 2006, pp. 353-356, doi:10.21437/Interspeech.2006-120 (registry confirmed; first public 2006-09, so prior). The review's own M06 population lists it as one of the 8 prior recognizers and one of the 3 that score continuous sentences (audit `usual_approach.pids`, candidate "include prior 2006-09"), but the review never reads or names it. It uses the same MOCHA speaker (fsew0) and the same 460 TIMIT sentences as Wrench & Richmond. Table 2 (column layout checked in the PDF), row Art57 = EMA + EPG + EGG, with no acoustic energy and so purely articulatory: phone error rate 33.2% for monophones and 29.9% for triphones, with a MOCHA phone bigram (Sec. 3, Table 1). That gives 66.8% and 70.1% accuracy <!--calc-->. Table 7 uses "a word loop grammar and a vocabulary of 1817 words" with no statistical language model, which is the target's own decoding constraint (Sec. 5: word network over a 2,390-item dictionary, no LM). There Art57 gives a triphone phone error rate of 15.4%, so about 84.6% phone accuracy <!--calc-->. So in 2007 the target's 54.5% (monophones, word network) was 12.3 points below the best earlier monophone articulatory figure, and about 30 points below the best earlier figure under the same word-loop constraint <!--calc-->. It was not level with the best earlier result.
- Fix: Read Uraga & Hain 2006 (Table 2 Art57, Table 7) and add it as a deciding prior and reference. Rewrite Verdict sentence 1 along these lines: the first phone recognizer driven by ultrasound tongue images, at 54.5% (word network, no LM), below the 66.8% monophone figure that EMA, palatography and electroglottography had reached on one speaker with a phone bigram, and well below their 84.6% under a 1,817-word loop [Uraga 2006]. Keep Wrench as the earlier, weaker figure if wanted. Set `standing.prior_best` to the Uraga value and condition. `at_publication` can stay "first of its kind" only if `basis` states that the result was below the best non-ultrasound articulatory recognizer; otherwise use "below the best". Rewrite `short`, for example: "First phone recognizer driven by ultrasound tongue images: 54.5% for one speaker, below earlier coil-and-palate recognizers; the figure relies on a word list that includes the test words." Change "The target matches that level" in M06 paragraph 4 to match.

### E2. The "today" state of the art is not the best: Tatulli & Hueber 2017 reach 80.4% phone accuracy with no dictionary and no language model
- Location: Verdict, sentence 1 ("today the like-for-like best is the group's own 78.3%"); M06 **State of the art** line; 13-components table, M06 and M07 `sota` cells (the M07 cell's "68.4% free phone loop" is the weakest figure in this lineage); verdict.json `standing.today`; extra.json `topics...state_of_the_art`.
- Evidence: Tatulli, E., Hueber, T., "Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition", ICASSP 2017, pp. 2971-2975, doi:10.1109/ICASSP.2017.7952701 (registry confirmed). Sec. 3.1: ultrasound plus lip video at 60 fps, 488 sentences from one male French speaker. This is the same database and speaker as the review's [6]. Sec. 3.2: "recognition experiments were conducted without exploiting prior linguistic information", with 8-fold cross-validation. Sec. 4 and Table 1, system S4 (multimodal CNN features, 2-stream tied-triphone HMM-GMM): "80.4% accuracy", against 84% for audio. This beats 78.3% [3] even though [3] needs a 3k-word network, and it beats 77.6% [6] without merging voicing pairs. The review already admits the French speaker of [6] as state of the art, so the same boundary admits Tatulli 2017. The repository has a published review of this paper (reviews/feature-extraction-using-multimodal-convolutional-neural-networks-for-visual-speech-recognition). The M06 audit lists it as a "later" candidate but does not consider it for state of the art.
- Fix: Name Tatulli & Hueber 2017 as today's best ultrasound-plus-lip phone accuracy: 80.4%, no dictionary or LM, one French speaker, 60 fps, CNN features with triphone HMMs [later]. The gap becomes 25.9 points <!--calc-->, against a stronger decoding constraint on the target's side. Keep 78.3% [3] as the best word-network figure if that condition is wanted, but stop calling it "the like-for-like best". Update both table cells, `standing.today` and the audit `state_of_the_art`/`sota_candidates` (under slug-suffixed keys if the audit is merged into a published table). Word-level results on the Silent Speech Challenge (for example Ji et al. 2018, doi:10.1016/j.specom.2018.02.002, 6.4% WER with an LM) use a different metric and should not replace the phone-accuracy line.

## Medium

### E3. The parity claim with Wrench & Richmond is not like-for-like even on its own terms
- Location: Verdict, sentence 1; M06 paragraph 4.
- Evidence: Wrench & Richmond 2000, Sec. 2.2: free phone decoding with a phone bigram, decision-tree tied triphones, 57 phone models, and "Insertion penalty (1.0) and bigram weight (8.0) were optimised to maximise accuracy scores on the first jackknife test set". The laryngograph also supplies voicing (Sec. 2.1). The target scores phones out of a word network (Sec. 5), which is a stronger constraint than a phone bigram. By the review's own 9.9-point network effect [3], the target's free-phone figure would be well below 55% <!--calc-->. The review lists the differences but still concludes "level with" and "matches that level".
- Fix: Drop "level with" and "matches that level", or state that the decoding constraints differ (word network against phone bigram) so the two figures do not show parity. This becomes moot once E1 is applied, but the wording in M06 paragraph 4 must change either way.

### E4. The deciding ultrasound priors behind "first" were not read, and the claim rests on a later review by the same group
- Location: Verdict, sentence 2 ("earlier ultrasound work only mapped images to vocoder parameters [4] [later]"); M06 paragraph 3; Appendix ("its ref. 3 (Denby et al. 2006) and Denby and Stone 2004 excluded as image-to-vocoder mappings [4]").
- Evidence: The audit candidates for Denby & Stone 2004 and Denby et al. 2006 have no pid and were excluded "per the 2010 Speech Communication review". The rules require that a verdict not rest on a paper that was not read. The description is very likely right (a hunt for counterexamples found no ultrasound recognizer before 2007-08). Better support is available in the target itself, Sec. 1: [3] is listed among systems "using articulatory data to synthesize speech", and [4] is described as "a static neural network ... to learn the 'visuo-acoustic' mapping ... and a set of Line Spectrum Frequencies". The same-group review [4], Sec. 3.3, also calls these "the first such attempt to achieve this 'visuo-acoustic' mapping".
- Fix: Read Denby & Stone 2004 (ICASSP, contour-to-GSM-codec MLP) and Denby et al. 2006 (ICASSP, pp. I-365-I-368) and add them as deciding priors with references. If no legal copy can be obtained, cite the target's own Sec. 1 description next to [4] and move the open item to `verification_status`.

### E5. M05 "Usual approach" is a concurrent same-group paper, and the sensor novelty is booked under processing
- Location: 13-components table, M05 ("Same rig as [7]", standard); slots.json M05 `field`.
- Evidence: [7] is labelled [concurrent] (2007-04). A concurrent paper cannot define the field's usual approach, and here it only describes the same group's rig. What is new at the time is the sensor: 0 of 8 prior recognizers used ultrasound, while 4 used EMG and 2 used EMA/EPG (Appendix). Yet M05 is `standard` and the ultrasound novelty is credited to M06.
- Fix: Set M05 `field` to the field's sensors at the time, for example "Surface EMG (4 of 8) or EMA/EPG (2 of 8) prior recognizers", with `matched` null or the audit count. Then either move the first-demonstration credit to M05, or add one sentence explaining why the change is booked under M06: the whole-image Eigentongue/Eigenlip front end is what makes ultrasound usable by the HMM.

### E6. Process narration before the Appendix
- Location: M06 paragraph 3: "A main-text search of every paper dated up to 2008 and every undated paper found no earlier ultrasound recognizer (Appendix)."
- Evidence: review-format.md principle 3 and rule 8, and SKILL.md "No pipeline vocabulary before the Appendix": absence claims are stated as plain facts backed by the Appendix, not as narration of our search. "Main-text search" describes our own process.
- Fix: "No ultrasound recognizer predates the target among the 8 earlier recognizers or the papers dated up to 2008 (Appendix)." Also replace "Verdict: ahead, rule (c)," in paragraph 4 with plain wording ("ahead as a first demonstration"), because "rule (c)" is internal procedure that a reader cannot interpret.

### E7. Process notes in the audit JSON that will be published with the topic table
- Location: M06 audit, candidates[].decision_reason ("no source text in the collection; ... per the 2010 Speech Communication review", 3 entries; "first public after the window; earlier topic decision: ..." on the later entries) and `recall_sample_note` ("main-text scan ...").
- Evidence: writer_lessons forbid process notes anywhere, including JSON fields, and list "full text" / "term search" style wording. "No source text in the collection" is a process note of the same kind.
- Fix: Rewrite those values as content: "contour-to-GSM-codec mapping with a multilayer perceptron, no recognizer (described in the 2010 Speech Communication review, Sec. 3.3)"; "later"; "no ultrasound recognizer first public before the target among 782 papers dated up to 2008 and 883 undated papers".

## Low

### E8. "Repetition" is overstated
- Location: M06 paragraph 4 ("repetition comes from 72 held-out lists pooling 18,874 test phones").
- Evidence: The 72 lists come from one speaker and one recording campaign and are pooled into one figure with no per-list spread (Sec. 5, Table 1). That is a jackknife estimate, not repetition across subjects or datasets. The real repetition is later replication by the same group. The closest replication is Hueber et al. 2008 (Interspeech 2008, "Phone Recognition from Ultrasound and Optical Video Sequences for a Silent Speech Interface"): 60% on a new, larger database, with 56% for the 2007 setup on it.
- Fix: Write "one speaker, pooled jackknife; the capability was replicated on a new database in 2008 (60%) [Hueber 2008] and on another speaker and corpus in 2012 [3]", both [later].

### E9. "Test lists included" is an inference, but it is cited as if Sec. 5 said it
- Location: Verdict, sentence 3 ("built from all 720 sentences, test lists included (Sec. 5)"); short.
- Evidence: Sec. 5 says only "a pronunciation dictionary built from the IEEE/Harvard sentences, containing in our case 2390 items". Sec. 2 says "The 1889 words of the IEEE/Harvard base were transcribed". The dictionary therefore covers every word of every list, and nothing suggests it was rebuilt per fold. The conclusion is sound, but the paper does not state it.
- Fix: Cite "Secs. 2, 5", as the "claims outrun" bullet already does, and add `<!--calc-->` before the full stop of the Verdict sentence, or write "a dictionary of all 1,889 corpus words (Secs. 2, 5), so the test words are always in the network".

### E10. The audio reference is not matched in model size
- Location: Verdict, sentence 4 ("reported fairly").
- Evidence: Sec. 5 trains the visual HMMs up to "32" Gaussians per state and the acoustic HMMs with "16-mixture" monophones. The authors do say the acoustic system is deliberately unrefined ("no more sophisticated modeling methods have been employed"). The 16.5-point gap therefore compares models of unequal size.
- Fix: Add a short clause, "with half the Gaussians of the visual models (Sec. 5)", or drop "fairly".

### E11. Table 3 has a second inconsistency besides the sum
- Location: "Where the claims outrun the evidence", bullet 3; Questions.
- Evidence: Table 3 has 42 phone rows, while Sec. 5 trains "a set of 45" monophone HMMs. The sum check is correct: the 42 N values add to 21,725, which is 2,851 more than 18,874.
- Fix: Optional. Add the 42-versus-45 count to the bullet or to the question about Table 3.

### E12. A closer analogue exists for the size of the word-network effect
- Location: "Where the claims outrun the evidence", bullet 1 ("worth 9.9 points" from [3]).
- Evidence: The arithmetic is correct (78.3 - 68.4 = 9.9), but [3] uses tied triphones and tuned insertion penalties. The group's 2009 study (Hueber et al., Interspeech 2009, "Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models ...", Table 1, column A) has a context-independent baseline, as in the target: 57.7% unconstrained against 67.4% with a 2.5k-word dictionary, a 9.7-point effect <!--calc-->.
- Fix: Optional. Cite the 2009 context-independent pair, or both.

### E13. The Appendix does not name the earliest ultrasonic recognizer, which falls outside the boundary
- Location: Appendix, M06.
- Evidence: Concurrent [9] (Zhu et al. 2007, Sec. 1) cites "earlier ultrasonic ASR efforts [6]": Jennings & Ruck, "Enhancing automatic speech recognition with an ultrasonic lip motion detector", ICASSP 1995. That system ranges the lips with ultrasound and combines this with audio, so the inclusion rule excludes it and it does not contradict "first from ultrasound images of the tongue". The statement "ultrasound 0" reads more strongly than the boundary supports, though. Whether that paper reports an ultrasonic-only score is unverified.
- Fix: Add one Appendix clause: "earlier ultrasonic lip-motion recognition added to audio (Jennings and Ruck 1995) excluded by the boundary".

### E14. Body length is at the cap
- Location: whole body.
- Evidence: 6,971 characters before the Appendix (citations counted as [n], table included). Rule 11 says the cap is not a target. M06 paragraph 3's sentence on [9], or the last sentence of paragraph 4 (Eigentongue basis not compared in recognition), could go. Applying E1 and E2 will add text.
- Fix: Cut to leave room for E1 and E2 and stay under 7,000.

### E15. M03 is "not reported" with a filled cell
- Location: 13-components table, M03.
- Evidence: SKILL "Frequent errors": no `not_reported` with a filled cell. The cell states what the paper reports: speaker-dependent, per-phone-class basis frames. What is missing is fold-wise fitting, which is already a question and a "claims outrun" bullet.
- Fix: Either set M03 to `standard` and keep the fold-wise question, or reduce the cell to the unreported item ("Fold-wise basis fitting not stated").

### E16. Verdict-text and JSON inconsistency on the prior
- Location: verdict.json and extra.json `standing`.
- Evidence: `prior_best` is null, but Verdict sentence 1 states a prior value (55%) as the comparison.
- Fix: Covered by E1. Fill `prior_best` with the Uraga figure and condition.

## Checked and correct
- Target version: the source text is the Interspeech 2007 published version (DOI printed on p. 658). The three aliases are the same paper.
- Numbers: 54.5% and 71.0% (Table 1; recomputed from D, S and I as 54.56 and 71.07, so the printed values are kept); N 18,874; deletions 2,994 against 874; Table 2 rows (/dh/ 37.3% at 0.05 s, /t/ 19.3% at 0.09 s, /ax/ 17.7% at 0.05 s, /ey/ 1.6% at 0.16 s); the 30 Hz explanation is the authors' own (Sec. 2 and Sec. 6), correctly credited; the Table 3 sum of 21,725 and difference of 2,851; 16.5, 23.8 and 9.9 points (all marked `<!--calc-->`).
- Comparator values: Hueber 2012 at 78.3% (constrained) and 68.4% (phone loop), 3k-word network, no LM, 60 fps, female speaker, 1,132 ARCTIC sentences (Secs. 3.1, 4). Hueber & Bailly 2016 at 77.6% (no priors) and 77.9% (bigram) for speaker A, with voicing pairs not counted (Sec. 4.1.2, Table 1). Wrench & Richmond 2000 at 55% (30 EMA PCs plus EPG and laryngograph, Sec. 3.5), with the bigram trained on all 460 sentences (Sec. 2.2).
- Quotes: Ouisper ICPhS "over 50% correct recognition"; Eigentongue "Extracted visual features are input to a neural network"; Zhu "by augmenting acoustic information ..."; the Denby 2010 Sec. 3.3 passage. All are exact.
- DOIs, registry confirmed: 10.21437/Interspeech.2007-283, 10.21437/ICSLP.2000-772, 10.21437/Interspeech.2006-212, 10.21437/Interspeech.2012-225, 10.1016/j.specom.2009.08.002, 10.1109/ICASSP.2007.366140, 10.21437/Interspeech.2007-284. The fix for Hueber & Bailly 2016 is correct: 10.1016/j.csl.2015.03.005 resolves to Hueber and Bailly, Computer Speech & Language 36, 274-293, 2016. 10.1016/j.csl.2015.09.008 does not resolve and survives only as a collection page id in the link, not as a DOI (the bib carries 03.005).
- Chronology: ICPhS 2007, Eigentongue (2007-04) and Zhu 2007 are correctly [concurrent]; [3], [4] and [6] are correctly [later]. No concurrent or later work is treated as prior or as a missed citation.
- New rules: standing is first in the Verdict (content wrong, E1 and E2); no slot codes in `short`; `<!--calc-->` marks are present on the reviewer's arithmetic; no "slot-filled", "pattern match", "ledger", "wiki" or "(inference)" before the Appendix; the body is within 2,500-7,000. No Japanese, no model names, and no rules.txt or writer_lessons phrases in the .md or row/refs/verdict/extra JSON. The only hits are the ICPhS URL ending ".pdf" and the required `wiki_commit` key, which are acceptable.
- No counterexample was found to "first phone recognizer from ultrasound tongue images" before 2007-08. Under rule (c), `ahead` on that capability is defensible once E1 and E4 are fixed. The capability is new for the sensor; continuous phone recognition from articulatory signals was not new, and the Verdict must say so with the right prior (E1).
