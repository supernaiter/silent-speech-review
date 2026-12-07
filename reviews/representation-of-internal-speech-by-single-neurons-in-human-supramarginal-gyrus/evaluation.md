# Evaluator: a language model separate from the writer

Target: Wandelt et al., Nature Human Behaviour 8, 1136–1149 (2024), doi:10.1038/s41562-024-01867-y; medRxiv doi:10.1101/2022.11.02.22281775 (posted 2022-11-05). Source checked: papers/doi-10.1038-s41562-024-01867-y/source/text.txt (version of record), whitespace-normalised.

Summary: 5 major, 7 minor, 0 critical. Body is at 6,950 of 7,000 characters, so each fix below names what to cut.

Checked and correct (no finding): the 8-study prior population (Pei 2011, Leuthardt 2011, Martin 2014, Ikeda 2014, Martin 2016, Proix 2022/bioRxiv 2021-01, Angrick 2021, Ganesh/Kennedy 2022/Research Square 2022-01-03); exclusions (reviews, overt only, scalp EEG, MEG, listening only); Soroush 2022 dated and labelled [concurrent]; window (prior before 2022-05, concurrent 2022-05 to 2023-05). Ganesh/Kennedy is a decoder of covert speech: "speaking a phoneme in the participant's head", from an intact participant with neurotrophic electrodes, and Research Square posted it on 2022-01-03. Also correct: M05 6/8 surface ECoG; M04 6/8 offline, with Leuthardt and Angrick the 2 online studies; M12 5/8 within-participant CV, no held-out session, no EMG. The quotes "silent reading of the cue", "has not previously been decoded from SMG", "may be required to determine…" and "served as a control for synchronized face and lip movements" are exact. These also match the source: 55%/24% offline, 79%/23% online, 59% vs 79% (P = 0.029), 3 trials removed, 94% four-word task on one session day, and P2's arrays (S1 ×2, SMG, vPMC, M1). The Fig. 5a bar labels read in phase order (ITI 11, Cue 46, D1 31, Internal 55, D2 34, Speech 74%), so the 31%/34% delay values are correct. All 14 DOIs resolve to the stated works. Zhao 2026 29(12):3116–3129, online 2026-09-29, and Sereshkeh 16(1):016005 match publisher metadata. No banned wording, process notes, model names or Japanese appear in the .md or any JSON value. The only hits are the schema key `pattern_match_unique` and the generated [wiki: …] labels.

---

## 1. Major: the "24 s" bullet misreads the source

- Location: Where the claims outrun the evidence, bullet 4 ("24 s of training data per word" … "is the starting set").
- Evidence: The source says "only 24 s of training data per word, corresponding to 16 trials each with 1.5 s of data" (Discussion). The starting set was "eight repetitions of each word" (Results, High-accuracy online speech decoder), which is 12 s. 16 trials is the lower edge of the 16–20 bin that gives 79%. So the 24 s figure already includes the data added by refitting. It is not the starting set, and the authors' figure is accurate as stated.
- Fix: Delete the bullet (about −130 chars). Use the space for finding 2.

## 2. Major: the abstract's "averaged 79%" covers only 5 of 13 runs, and the review repeats it without the qualification

- Location: Verdict ("participant 1 carries it: 79% online over eight words"); the claims section has no bullet on this.
- Evidence: The Abstract says "during an online internal speech BMI task, we averaged 79% and 23% accuracy". The Results give 59% with 8–14 repetitions per word (n = 8 runs) and 79% with 16–20 (n = 5), "two-sample two-tailed t-test, n(8–14) = 8, n(16–20) = 5". Weighted by runs, participant 1's mean over all 13 online runs is about 67%. The M04 body gives both numbers but never says that the headline figure is the better-trained subset.
- Fix: In the Verdict, write "79% online in the 5 runs trained on 16–20 repetitions per word (59% in the 8 earlier runs; chance 12.5%)". Add a claims bullet: "'we averaged 79%' (§Abstract) is the last 5 of 13 online runs; the first 8 average 59% (Fig. 5b)." The space comes from finding 1.

## 3. Major: the Angrick quote is taken from a different condition

- Location: M04 Usual approach: "synthesise audio that "is not intelligible" [[7]]".
- Evidence: In Angrick 2021 the sentence "Currently, reconstructed speech is not intelligible." sits under "Decoding performance in the audible open-loop experiment". It describes the offline cross-validated reconstruction of audible speech, not the online imagined-speech synthesis. As placed, the quote describes Angrick's online imagined-speech output, a condition the sentence does not cover.
- Fix: Use the target's own description, credited: "or synthesise audio the target calls "not discernable" [[7]]" (the target's Discussion: "the reconstructed audio was not discernable and required audible speech to train the decoding model"). The length is about the same.

## 4. Major: the cue carry-over confound leaves out the authors' own counter-argument and the cue-phase figure

- Location: Verdict ("The strongest confound is cue carry-over …"); claims bullet 1.
- Evidence: The authors raise this possibility themselves and argue against it in the Results: "Classification accuracy and tuning during the internal speech phase were significantly higher than during the previous delay phase … This evidence suggests that we did not simply decode sustained activity from the cue phase". They also offer the silent-reading explanation that the review quotes. The review answers neither. Fig. 5a also prints 46% for the cue phase itself, which is stronger carry-over evidence than the 31% in D1. Rules: credit the authors' claims and caveats, and do not present them as the review's own findings. Minor style point: "Figure 5a" in the Verdict and "Fig. 5a" elsewhere.
- Fix: In claims bullet 1, add "the authors argue the internal phase exceeds D1, so it is not sustained cue activity (§Results); a higher internal-phase score does not show that the cue contributes nothing to it." Replace "31% in the first delay" with "46% in the cue phase, 31% and 34% in the delays". In the Verdict, write "Fig. 5a". To make room, shorten the Verdict's last sentence to "Overt leakage is argued from audio and S1 arm and hand arrays, without EMG (§Discussion)."

## 5. Major: the narrower setting boundary on attempted speech is unstated, and the target's own intracortical references are not named

- Location: Appendix (setting definition and the account of the target's reference list); Verdict and M05 ("single units had decoded … months earlier").
- Evidence: The audit's inclusion rule excludes "attempted speech by paralysed users". The published Appendix leaves this out, and it names only "one 2012 thesis on a locked-in participant". The target's own reference list includes Guenther et al. 2009, PLoS ONE 4:e8218 (ref. 19), which the target describes as "real-time speech synthesis from the motor cortex" with a neurotrophic electrode. That is an online intracortical speech decoder, held in the collection as doi-10.1371-journal.pone.0008218 and pmc-2784218-*. Brumberg et al. 2011 (Front. Neurosci., pmc-3096823-phoneme-intracortical) classified phonemes offline from single units of the same implant. Neither is among the 128 candidates. Both describe attempted speech ("asked to attempt to speak, rather than simply imagine speaking"), so the exclusion holds. Rules require stating a boundary narrower than the published reviews' and naming priors from the target's reference list. Without them, "single units … months earlier" suggests single-unit speech decoding began in 2022, when it dates from 2009–2011 under attempted speech.
- Fix: Add to the Appendix setting: "attempted speech by paralysed users excluded (e.g., Guenther 2009, the target's ref. 19, online intracortical synthesis; Brumberg 2011, single-unit phoneme classification)". About +150 chars. Take the space from the Appendix count line ("127 folders, 89 unique studies, 84 after merging versions by title" → "89 unique studies, 84 after merging versions").

## 6. Minor: M04 does not say why the paper is not ahead

- Location: M04 closing paragraph.
- Evidence: Within the stated intracranial setting, 0 of 8 priors classified item identity online. "Standard" rests on the fNIRS prior, which the Appendix says is "read as deciding priors, not counted". That matches the published convention: the Kunz 2025 review uses "speech decoders of any signal type" and cites this target as a deciding prior. The M04 paragraph does not tie these together, and it does not apply the rule that ahead requires repetition. Participant 2 (23%, P < 0.05, 7 runs) is weak repetition.
- Fix: Replace "This is the fNIRS design moved to single units and eight classes." with "Not ahead: online covert-word classification predates it in fNIRS [[4]], and participant 2 repeats it only weakly." The length is about the same.

## 7. Minor: the Kunz 2025 state-of-the-art lines leave out deciding conditions

- Location: M04 and M05 State of the art; table rows M04 and M05.
- Evidence: M04: Kunz trained the online inner-speech decoder by combining "up to 1 hour of cued inner speech data with previously collected attempted speech data". This condition decides the result and is not stated. M05: "In three participants, arrays in the inferior area 6v (i6v) decoded word representations above chance (14.3%) across all seven behaviors using a Gaussian Naive Bayes classifier", with ten-fold CV offline. T12, T15 and T16 were dysarthric. T17, who was anarthric, decoded from s6v arrays. So "three participants with dysarthria or anarthria" blurs which arrays and participants are meant, and "offline" is missing.
- Fix: M04: "(intracortical, language model, inner speech pooled with attempted-speech training data)". M05: "…above chance (14.3%, offline) from inferior 6v arrays in three participants with dysarthria [[8]]".

## 8. Minor: the session-count question treats "sessions" as "days"

- Location: claims bullet 5; Questions bullet 2 ("recorded on seven or nine days?").
- Evidence: The Results and Methods both say "nine sessions" (Results: "completed nine sessions"; Methods: "over nine sessions"). Only one Methods sentence says "seven individual session days". The statistics use nine (Fig. 3 "mean over nine sessions", d.f. 8; Supplementary Fig. 4b n = 9). Nine sessions on seven days would be consistent, so the question as worded rests on an assumption.
- Fix: "Were participant 2's nine written-cue sessions (§Results) recorded on seven days (§Methods), with more than one session on some days?" Or cut the claims bullet and keep only the question (about −90 chars).

## 9. Minor: participant 1's ventral premotor array is also unreported

- Location: What the field needs next (M05); Questions bullet 1.
- Evidence: Methods: participant 1 has "two 96-channel … arrays … in the SMG and in the ventral premotor cortex". The paper reports only SMG and S1 for both participants. The SMG-against-premotor comparison was therefore possible in participant 1 as well.
- Fix: Questions: "What do the ventral premotor arrays (both participants) and participant 2's primary motor array give for internal speech?" In needs-next, cut "participant 2 carries all three (§Methods)".

## 10. Minor: two quotes have no section location

- Location: M05 ("The authors write: "While, to our knowledge, …""); M12 ("…state that "Neural activity recorded from S1 served as a control…"").
- Evidence: The first quote is in the Discussion. The second opens the Results subsection "Neurons in S1 are modulated by vocalized but not internal speech". Rules require section locations for credited claims.
- Fix: Add "(§Discussion)" and "(§Results)". +26 chars, covered by findings 1 and 8.

## 11. Minor: the S1 critique leaves out that the control responds to vocalized speech

- Location: M12 closing paragraph ("Their S1 arrays lie in arm and hand regions (§Discussion), not face cortex.").
- Evidence: The authors report "generalized face and lip activity in a predominantly S1 arm region for participant 1 … and a predominantly S1 hand region for participant 2 during vocalized speech", and also that individual words were not decodable from S1. So the control can detect overt speech. What it cannot rule out is sub-audible articulation that only face cortex or EMG would pick up. As written, the sentence suggests the control has no sensitivity at all.
- Fix: "Their S1 arrays lie in arm and hand cortex; they respond to vocalized speech but cannot rule out sub-audible articulation (§Discussion)."

## 12. Minor: the M05 prior description says "intact participant" without mentioning the locked-in participant

- Location: M05 Usual approach ("…of an intact participant speaking phonemes silently [[2]]").
- Evidence: Ganesh et al. report single units "from an individual with locked-in syndrome and from an intact participant speaking silently". The covert-phoneme decoding that counts as a prior is from the intact participant (PK), so the description is correct for the design counted. It leaves out the locked-in data, which feed the same decoding analysis of slow-firing units.
- Fix: Optional. Leave as is, or write "of an intact participant (plus a locked-in one)". Lowest priority given the character budget.
