Evaluator: a language model separate from the writer

# Evaluation: Sub-Word Unit based Non-Audible Speech Recognition using Surface Electromyography (isca-walliczek06_interspeech)

Scope checked: the review .md, verdict.json, slots.json, the main JSON and extra.json, both audits, the plan, the target's own text (wiki source text.txt, Interspeech 2006 pp. 1487-1490, which is the target article itself), the comparators Jou et al. 2006, Deng et al. 2014, Maier-Hein et al. 2005, Wrench and Richmond 2000, Frankel et al. 2000, NAM and visual-only recognizers in the wiki, and the published M06 topic tables at silent-speech-review origin/main 2cb90ff (articulatory-signal-speech-recognizer, articulatory-recognizer-unit-and-context-modeling, articulatory-signal-continuous-phone-recognition, emg-speech-encoder-input-and-sequence-model, emg-isolated-unit-recognizer-features-and-classifier, subword-unit-text-decoding-with-lexicon).

## Main question: does M06 "ahead (first demonstration)" hold?

Yes, on the narrow capability the review names: word-level recognition of words absent from training, from silently mouthed articulation. No pre-2006-03 entry in any published M06 table contradicts it. The pre-2006 sEMG recognizers listed there are whole-word classifiers (Morse 1986/1991, Chan 2001, Jorgensen 2003, Manabe and Zhang 2004, Maier-Hein 2005, Betts and Jorgensen 2005) or isolated vowel/phoneme classifiers (Sugie and Tsunoda 1985, Manabe 2003, Kumar et al. 2004, Jorgensen and Binsted 2005). The cross-signal priors (Wrench and Richmond 2000, Suppes 1997 EEG) score phones or whole words. The same group's ICASSP 2006 articulatory-feature paper (2006-05) and the Interspeech 2006 continuous-EMG paper are [concurrent] and use audible speech. Pre-2006 work that did recognize unseen words with phone HMMs comes from body-conducted NAM microphones (20k-word dictation; Nakajima/Heracleous 2003-2004) and from visual-only LVCSR of voiced speech (Potamianos et al. 2001-2003). Neither is silent mouthing, and both are outside the stated inclusion rule. So the verdict survives. The prose overstates its scope, though (finding 3), and the population behind it is incomplete (finding 2). The 7 / 9 denominators cannot be defended as they stand.

## Findings

1. **Major. The [concurrent] comparator is described wrongly.**
   - Text at fault (M06 sub-word section): "The same group's [concurrent] paper [[8]] uses phones on audible EMG with seen test words, so it does not take the capability away."
   - Evidence: Jou et al. 2006, Sec. 2.3, says "the decoding vocabulary contains 108 words in total. Note that the training vocabulary contains 415 words, 35 of which also exist in the decoding vocabulary." So 73 of its 108 test words are absent from training<!--calc-->. It recognizes unseen words at word level with phone HMMs (32.0% WER, abstract), on audible-speech EMG.
   - Effect: the verdict still stands. That paper is concurrent (same conference, 2006-09), so it cannot remove `ahead`, and it uses audible rather than mouthed speech. But the sentence as written is false, and it hides the closest concurrent work on the same capability.
   - Fix: "The same group's [concurrent] paper [[8]] decodes 108 words, 73 of them absent from its 415-word training vocabulary, with phone HMMs and a trigram model on audible-speech EMG (32.0% WER); it is concurrent and audible, so it does not take the silent-speech capability away." Correct the matching audit `concurrent` entry and the notes the same way.

2. **Major. The dated population omits sEMG recognizers already listed in a published topic table, so the denominators "7" and "9" are wrong.**
   - Text at fault: "Of the 7 surface-EMG decoders first public before 2006-03, 5 train one model per word ... and 2 classify isolated phonemes". Also the Appendix line "7 prior surface-EMG decoders ... 9 prior recognizers across signals", and slots.json M06 `n: 7, matched: 5`.
   - Evidence: published components/M06/articulatory-signal-speech-recognizer.json, key `filtered_population_speech-recognition-for-vocalized-and-subvocal-modes-...`, lists as prior members, besides the writer's 7: sugie-tsunoda-1985-tbme (vowel discrimination), morse-obrien-1986-cbm (words, maximum likelihood), morse-1989-embs (unresolved), morse-1991-embs (words, neural network), chan-2002-bmes (EMG and acoustic fusion), and doi-10.1109-issnip.2004.1417528 (Kumar et al. 2004, vowels). All are before 2006-03. Morse 1986/1991 also appear in emg-isolated-unit-recognizer-features-and-classifier.
   - Writer lesson: "Do not drop known studies listed in published tables just because no source text exists".
   - None of these six tests unseen words, so "first" stands. The counts do change: about 12-13 sEMG priors (whole-word about 7, isolated phonemes 4, unresolved 1, with Chan 2002 included or excluded as EMG-plus-audio, stated either way). The cross-signal total rises to about 14-15.
   - Fix: add the six with include/exclude decisions under the slug-suffixed key. Recompute the usual-approach count and denominator in the text, the table cell, slots.json (`n`, `matched`) and the Appendix. Rerun the feature-topic count too, where "resolved" rises (Sugie, Morse 1991 and Kumar have stated features in the Betts and Jorgensen description).

3. **Minor. The scope of the absence claim is wider than the inclusion rule.**
   - Text at fault: "Across every non-acoustic signal, none of the 9 earlier recognizers tests words absent from training (Appendix)."
   - Evidence: the rule excludes lip-video-only recognizers. Pre-2006 visual-only large-vocabulary recognition with phone/viseme HMMs exists in the collection (isca-potamianos01_eurospeech, isca-potamianos03_avsp). Body-conducted NAM dictation with a 20k vocabulary also exists (asru2003-heracleous-iterative-mllr-nam, isca-heracleous04_interspeech), and the target's own title says "non-audible speech". Wrench and Richmond's phone recognizer also decodes held-out TIMIT sentences, so it is not word-scored.
   - Fix: "Among earlier recognizers from speech-production signals measured on the speaker other than lip video, none scores words absent from training from silent articulation (Appendix); unseen-word recognition existed only for voiced speech, from lip video and body-conducted murmur microphones." Name one of each in the Appendix as the boundary.

4. **Minor. The standing sentence sets numbers from different metrics side by side.**
   - Text at fault (Verdict, sentence 1): "at 62.4% word accuracy on 16 unseen words ... where the closest priors reached 50% on isolated subvocal phonemes [[2]] and 55% phone accuracy from audible articulatory data [[3]]".
   - Evidence: word accuracy on a 16-way choice, isolated-phoneme classification and continuous phone accuracy are three different tasks and metrics. Rules.txt: "Don't compare numbers across different metrics or protocols as if like-for-like."
   - Fix: keep the closest priors, but say plainly that neither reports a word score on unseen words, and drop the "reached" juxtaposition. For example: "no earlier system scored unseen words; the closest scored isolated subvocal phonemes [2] or phones from audible articulation [3]".

5. **Minor. "Per-speaker" is not supported by Table 2.**
   - Text at fault: "systems whose per-speaker results span 30 to 35 points (Table 2)". Also "with per-speaker ranges of 58.4% to 93.3% and 62.2% to 92.2% (Table 2) and no session-level spread", and the M12 note "No session-level spread".
   - Evidence: Table 2 gives "avg. (min / max)". With two speakers the average would be the midpoint, but 82.9 is not the midpoint of 63.0 and 95.0 (79.0), and 79.8 is not the midpoint of 58.4 and 93.3 (75.85)<!--calc-->. So min/max are most likely over speaker-sessions or test folds, not over the two speakers. The paper does not say which.
   - The spans themselves (34.9 and 30.0 points) are correct.
   - Fix: write "min/max ranges of ... (Table 2; the unit of the range is not stated)". Turn "no session-level spread" into the existing question to the authors.

6. **Minor. The authors' feature-gain range is repeated without checking it against Table 1.**
   - Text at fault: "It adds 6.5 to 9.6 points (Sec. 5.1.1)".
   - Evidence from Table 1: the time-domain context term adds 6.4 (words, 54 ms), 4.8 (words, 27 ms) and 9.7 (CD phones, 27 ms) points. The full range is 4.8 to 9.7<!--calc-->.
   - Fix: "Table 1 shows gains of 4.8 to 9.7 points (the authors state 6.5 to 9.6, Sec. 5.1.1)<!--calc-->". Optionally add this to "Where the claims outrun the evidence" next to the "significant in all cases" item.

7. **Minor. A deciding prior was taken from secondary reports only.**
   - Text at fault: Jorgensen and Binsted 2005 [[2]] is named as a closest prior in the Verdict, the M06 section and verdict.json `basis`. The Appendix says "[2] as reported in the target's Sec. 2 and in Sec. 2 of [5]".
   - Evidence: rules.txt says "Do not rest a verdict on a paper you have not read". The published table holds Betts and Jorgensen 2005 (NASA TM-2005-213471, ntrs-20050242013) as read, and it describes the same programme.
   - Fix: get the HICSS paper from a legal open copy, such as the NASA technical report server, and add a read entry. Otherwise, make the read ntrs-20050242013 the cited closest EMG prior.

8. **Minor. Process notes remain in JSON.**
   - Text at fault (extra.json `verification_status.open_items`): "its own text is not in the collection". Audit `tier_note`: "3 read here; 4 from the earlier published populations and citations".
   - Evidence: writer lessons ban process notes in JSON fields.
   - Fix: keep only the paper gap ("Whether Table 4 combines both vocabulary halves is not stated in the paper"). Reword tier_note as "unique studies; 3 with source text, 4 from citations".

9. **Minor. "Train one model per word" does not fit the neural-network priors.**
   - Text at fault: "5 train one model per word".
   - Evidence: Jorgensen 2003 and Betts and Jorgensen 2005 are neural-network classifiers over word classes, not per-word models.
   - Fix: "classify whole words (word HMMs or word classes)".

## Checked and correct

Every other number was checked against the paper and is correct:
- Table 1: 64.8→82.9, and CD phones 64.0→62.9.
- Table 2: 79.8 / 79.3 / 82.9.
- Table 3: 62.4 (51.3 / 70.6).
- Table 4: "always" 15.3% of hypotheses, 38.0 and 39.0; navy→envy 35.5 and envy→navy 7.0. The navy/envy reversal finding is right.
- Chance 6.25%, and "about a quarter" of errors on "always" (9.1 of 37.6 points)<!--calc-->.
- 21 syllables, 7 electrode pairs, 600 Hz.
- Maier-Hein 97.3% and 76.2%; Deng's "37.6% for unseen words on a 32 word task"; Wrench 55% and about 5500 triphones; Benster 12.2%.

Prior / [concurrent] / [later] labels are right. All DOIs match their titles, venues and years. The body is within 2,500-7,000 characters from the first heading. No banned or pipeline words appear before the Appendix. The text is English only. State-of-the-art cells are "–".

Count: 9 findings (2 major, 7 minor).
