Evaluator: a language model separate from the writer

# Evaluation: Speech Recognition Using EMG; Mime Speech Recognition (Manabe et al., Eurospeech 2003)

Sources checked: target text (wiki isca-manabe03_eurospeech/source/text.txt), Watanabe et al. 2018 (ieej_text.txt), Chan et al. 2001 (dtic-ada410037), Denby et al. 2010 (doi-10.1016-j.specom.2009.08.002), Schultz and Wand 2010 (doi-10.1016-j.specom.2009.12.002), the s41528-021-00119-7 review, the M06 audit, extra.json, and Crossref for all 12 DOIs.

## Findings

### 1. (major) The M06 `ahead` on result does not meet the matched-result rule
Text at fault: "On the same vowel set and site count, the step from 64% [[2]] to above 95% is about 31 points<!--calc-->, far beyond any repetition spread ... Verdict: ahead." Also the slots.json note "Above 95% on five vowels against the 64% reported for the 1985 vowel system" and `standing.at_publication: "new best"`.
Evidence:
- The deciding prior, Sugie and Tsunoda 1985, is unread. Its only description is the target's own Sec. 3 sentence. The rules say "ahead" needs "the deciding priors read" and "Do not rest a verdict on a paper you have not read".
- Secondary sources disagree on the prior's value. The target gives "64% (average)" (Sec. 3). Denby et al. 2010 (Sec. II) give "5 Japanese vowels with 71% accuracy, and output them to a loudspeaker in real-time". The review does not mention the 71%.
- The conditions do not match. Sugie and Tsunoda ran a real-time pilot system that drove a synthesizer (Denby et al. 2010; Schultz and Wand 2010, Sec. 2: "demonstrated a pilot system which performed this task in realtime"). The target's figure is offline. It classifies frames from 12-second static postures, and its frame length was picked on the held-out sets (Fig. 4). Speakers, production mode and chance for the prior are unknown. The review itself calls the prior's mode unresolved in M04 and in extra.json verification_status. So M04 treats the same prior as unresolved, while M06 treats it as a matched condition.
- "far beyond any repetition spread": the target reports no spread. It gives only per-subject averages over the 10 folds ("The average value of recognition was taken as the final recognition result", Sec. 5.2), and the prior's spread is unknown.
Fix: drop the result route for M06. Change `at_publication` to a qualified statement, for example: "highest five-vowel EMG accuracy reported to that date; the earlier five-vowel system is known only through secondary reports of 64% (target, Sec. 3) and 71% real-time (Denby et al. 2010), so this is not a matched comparison." Cite Denby et al. 2010 in the M06 section.

### 2. (major) The M06 `ahead` by design has a counterexample in the same prior
Text at fault: "The recognizer (M06) is ahead: frame-wise classification of short RMS windows needs neither the acoustic trigger nor the segmented word records of the best read prior [4]" and "A frame needs no word boundary, so silent input needs no audio, unlike the acoustic segmentation of Chan et al. [4]."
Evidence:
- The design argument is measured only against Chan et al. 2001, a voiced-digit study. Sugie and Tsunoda 1985 already recognised vowels from continuous three-site facial EMG in real time, with no acoustic trigger. They coded binary muscle states and used an automaton (target Sec. 3; Denby et al. 2010; Schultz and Wand 2010). The design advantage the review claims (no audio needed, no segmented word records) is therefore present in the earliest prior.
- The review's own M06 audit labels Sugie and Tsunoda "binary muscle-state coding with an automaton", not an utterance-record classifier. So the "3 of 6" usual design is not the design the target departs from on the vowel task.
- Jorgensen et al. 2003 (sub-auditory EMG, July 2003) is concurrent and cannot support or defeat an ahead claim. Morse and O'Brien 1986 (97% on two words, as the s41528-021-00119-7 review reports it) and Chan et al. 2001 (Sec. III: error 2.68% for S2, that is 97.32% on ten voiced digits<!--calc-->) show that EMG recognition above 95% on small isolated-unit sets predates the target. The Verdict's "stood far above the 64%" holds only within five-vowel recognition and should say so.
- A first demonstration of mimed (voiceless) vowel recognition is also not established. The review argues this itself in M04: Sugie and Tsunoda's prosthesis was built for patients without voice, and its mode is unresolved.
Fix: set M06 to `standard`, in slots.json, the table, the Verdict sentence and verdict.json `position`. Reword it, for example: "The frame-wise RMS network is standard: classifying short EMG windows without audio was already done by Sugie and Tsunoda's real-time vowel system, and the 31-point gap to its reported 64% compares an offline static-posture test with a real-time system." Restrict the Verdict's comparison explicitly to five-vowel EMG recognition. If the writer keeps any `ahead`, it needs Sugie and Tsunoda 1985 read, and a legal copy is not in the wiki.

### 3. (major) The "today" standing and the state-of-the-art cells name a weaker later result and miss matching ones
Text at fault:
- Verdict: "later vowel studies have not beaten it: Watanabe et al. reach about 84%"
- `short`: "unbeaten by later vowel studies"
- M04: "this paper's level still stands"
- The M04 and M06 table cells: "About 84% on five silent Japanese vowels ..."
- M05: "four suprahyoid channels give about 84% on the same vowel task"
Evidence:
- Watanabe et al. 2018 (Sec. 5 [1]) state that the five vowels are recognised at 95% or more in refs (6) and (7). These are Murakami et al. 2016, IEEJ Trans. EIS 136(12), and the target group's 2005 IEICE journal version. Watanabe et al. also say their own result is "10%以上低い" (more than 10 points lower). The writer knows this (extra.json verification_status; audit later_matched).
- An 84% result that its own authors place more than 10 points below two named studies is not the state of the art. Murakami et al. 2016 matches the target's level on Japanese vowels, as Watanabe et al. report it. Dobrucki et al. 2016 report 97.67% on six Polish vowels, one speaker, one session.
- "Unbeaten" is defensible only as "not clearly exceeded on five Japanese vowels".
- The Watanabe setup also differs: neck (suprahyoid) sites, a CNN, and 10-fold splits. It is a reduced-site variant, not the same condition.
Fix:
- today: "matched, not exceeded, on five Japanese vowels: Murakami et al. 2016 reach 95% or more (as Watanabe et al. 2018 report it) [later]; neck-only EMG gives about 84% (Watanabe et al. 2018)".
- State-of-the-art cells: cite Murakami et al. 2016 with its conditions as reported, or "–".
- M05 state of the art: "–", or call Watanabe a site-count contrast, not the state of the art.
- Add Murakami et al. 2016 to the references, labelled [later], and describe it through Watanabe et al.'s report.

### 4. (minor) The real-time setting is misattributed to a Fig. 4 point
Text at fault: "The real-time setting of 400 ms gives about 94% for Subject C (Fig. 4), so selection moves the result by about one point".
Evidence: Fig. 4 is at "frame period is fixed at 20ms" (Sec. 5.2). The real-time system uses "frame length of 400ms and frame period of 200ms", and no accuracy is reported for it (Sec. 5.2). The 94% is read off the figure (extra.json), which the sentence does not say.
Fix: "At a 400 ms frame length (20 ms period, Fig. 4), Subject C falls to about 94% as read from the figure; the real-time system's accuracy is not reported." Rule 10 also applies: this bullet concedes that the selection issue "does not undo" the result. Either cut it to one clause or move it to Questions.

### 5. (minor) The first-public date and window are inconsistent with merging the CHI 2003 version
Text at fault: plan.json `first_public: "2003-09"` and window "[concurrent] 2003-03 to 2004-03". In the body and references: "the group's CHI 2003 extended abstract [[6]] [concurrent]". In verdict.json `standing.basis`: "the same standing dates from April 2003".
Evidence: the rules use the earliest version as first public. The review treats CHI 2003 (April 2003) as an earlier report of the same experiment, so the first public date is 2003-04 and the window is 2002-10 to 2003-10. No other label changes: Jorgensen, July 2003, stays concurrent, and Tatara, September 2002, stays prior. But labelling the paper's own earlier version [concurrent] is wrong.
Fix: label [6] "earlier version", not [concurrent], and restate the window from 2003-04.

### 6. (minor) The M04 usual approach uses a different population and a keyword count as a design count
Text at fault: "the 2 earlier unvoiced-speech recognizers in the collection both decode whispered audio [[8]]", the table cell "Whispered speech (2)", and slots.json `matched: 2, matched_tier: "pattern"`.
Evidence: M05, M06 and M12 use the six-study EMG population. M04 switches to whispered acoustic ASR found by keyword match, which breaks the "ONE setting definition" rule. Whispered audio is a different signal, not the field's usual approach to EMG recognition.
Fix: use the EMG population for M04. Write "vocalized 1 of 6, unresolved 5" in the text and the table, set `matched: 1, n: 6`, or set matched to null. Mention whispered ASR only as context.

### 7. (minor) An unbounded absence claim in M05
Text at fault: "Finger-held electrodes (Sec. 5.1, Fig. 2) have no precedent among the 6 priors".
Evidence: the review's own Appendix says the attachment of 3 of the 6 priors is unresolved.
Fix: "no precedent among the 3 priors whose attachment is stated".

### 8. (minor) Incomplete reference details
Text at fault: references 5 and 8.
Evidence: Crossref gives pages 3128-3133 for Jorgensen et al., IJCNN 2003, and 653-656 for Tatara et al., ICSLP 2002. All 12 DOIs resolve to the stated titles, venues and years.
Fix: add the pages.

## Checks passed
- Numbers and quotes against the target are correct: three sites, 3-6-5 network, 1000 back-propagation passes, 10 sets of 12 s, 9/1 split, more than 95% at 200 ms, 2000 Hz, and the authors' own caveats (Secs. 4.3, 7) credited to them.
- Watanabe et al. 2018: about 84%, 4 channels, 5 speakers, 10 combinations.
- Chan et al. 2001: 1024 ms records, acoustic trigger, five channels.
- The body from Verdict to Appendix is 6,976 characters.
- No pipeline vocabulary before the Appendix, and `short` has no slot codes.
- No M12 section.

Total: 8 findings (3 major, 5 minor).
