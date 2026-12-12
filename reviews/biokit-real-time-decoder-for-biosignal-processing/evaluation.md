Evaluator: a language model separate from the writer

# Evaluation: BioKIT - real-time decoder for biosignal processing (isca-telaar14_interspeech)

Sources checked: wiki source text `papers/isca-telaar14_interspeech/source/sc_text.txt` (the Interspeech 2014 article, pp. 2650-2654, matches the DOI); comparators in the wiki: EMG-UKA corpus paper (isca-wand14b_interspeech), Wand & Schmidhuber 2016 (isca-wand16_interspeech), Wand & Schultz 2011 (doi-10.5220-0003169702950300), Wand et al. 2013 array paper (doi-10.5220-0004252400890096, the target's ref. [12]), MUTE 2013 (isca-meltzner13-mute), plus the 22 other prior sEMG texts in the audit population (I searched them for timing terms). DOIs checked against Crossref; MUTE checked on the ISCA archive page.

## Findings

1. **Major: the 20.88% result is called a silent-speech result, though the review's own evidence shows it is audible EMG.**
   Text at fault: Verdict "At publication the paper's one silent-speech result [[1]]"; M04 row "Not stated"; claims bullet "Sec. 2.1 frames the EMG use as silent speech, but Sec. 4.1 gives no speaking mode; on this corpus silent EMG gives 48.29% WER where audible gives 26.90% [[7]]"; Question 1 "were they audible, whispered or silent?".
   Evidence: Sec. 4.1 gives only "EMG-UKA corpus, the data set contains 12 sessions on 4 speakers". EMG-UKA Table 1 ([7]) lists the trial subset as Audible (Small) 4 speakers / 12 sessions, while Whispered and Silent have only 6 sessions each. So no silent subset has 12 sessions. Wand & Schmidhuber 2016 ([3], Sec. 3) states "only EMG data from audible speech was used" and "the development data consists of 12 sessions", meaning the trial sessions. The review already uses this identity for its standing ("the same 12 sessions"), so it cannot also treat the speaking mode as open. The 108-word vocabulary and session-dependent 40-sentence setup also match the corpus paper's audible baseline recipe.
   Fix: Call it "the paper's one EMG result". In M04, keep "not reported" if you want, but write the choice as "Not stated; 12 sessions of 4 speakers match only the audible trial subset [[7]], so the result is audible EMG (inference)". Change the claims bullet to: "Sec. 2.1 frames the EMG use as silent speech, but the evaluated sessions are the corpus's audible trial sessions; the silent sessions, where the same recipe gives 48.29% against 26.90% audible [[7]], are not decoded". Drop the speaking-mode part of Question 1, or ask the authors to confirm it. Fix `short` and `expert_take_long` the same way.

2. **Major: "not reported for any biosignal" is wrong on the paper's own terms.**
   Text at fault: Verdict "The real-time claim of the title (M13) is not reported for any biosignal: only Vietnamese acoustic recognition is timed"; `short` "its real-time claim is never measured on any biosignal".
   Evidence: Sec. 2 defines biosignals to include "acoustic parameters (language, ...)" and puts "2.3 Acoustic speech" among the biosignals. The paper does time acoustic speech: real-time factor about 1, summed over 4 threads, on an i7-3770 (Sec. 4.3.2, Fig. 2).
   Fix: Write "not measured for EMG or airwriting, the two non-acoustic signals: only Vietnamese acoustic recognition is timed (Fig. 2)". In `short`, write "never measured on EMG". The M13 verdict "not reported" itself is fair. I found no EMG or airwriting timing, latency or memory figure anywhere in Secs. 4.1-4.2.

3. **Minor: the standing label "level with the best" is defensible, but the review does not say why the strongest earlier 108-word figure is excluded.**
   Text at fault: Verdict "was level with the best earlier comparable figure, 19.96% ... [[2]]"; `standing.basis`.
   Evidence: 20.88% (12 trial sessions, 4 speakers) against 19.96% (32 sessions of two speakers, 40 training sentences, [2] Abstract) is a 0.92-point gap<!--calc--> on different sessions. Per-speaker session-dependent WER on this corpus ranges from 11.10% to 64.60% ([7] Table 4), and neither paper gives a spread. So "below the best" would claim a difference that the data do not support, and "level" is the better choice. One alternative is "no shared measure", since no earlier figure exists on these sessions. However, the target's own ref. [12] (Wand et al. 2013, BIOSIGNALS) reports 10.9% WER "on a vocabulary of 108 words" (Abstract; setup B-2, Table 1). That result uses 35-channel array electrodes and 160 training sentences. With 40 sentences, the same paper gets 40.1-50.5% (setups A-1, B-1). Because the review leaves this out, a reader cannot see that a much lower 108-word figure existed and was excluded on a condition.
   Fix: Add to `basis` and one clause in the M06 section: "Wand et al. 2013 reach 10.9% on the same 108 words, but with electrode arrays and 160 training sentences; with 40 sentences their setups give 40-50%". Optionally, add that the 19.96% sessions overlap the trial speakers only partly. Change `short` "matched the group's earlier 19.96%" to "came within a point of the group's earlier 19.96% on other sessions", because "matched" overstates a cross-data comparison.

4. **Minor: the identity of the 12 sessions, and the "did not reproduce" sentence, are inferences stated as fact.**
   Text at fault: "today the best figure on the same 12 sessions is 19.5%"; "The group's later Gaussian-mixture system scores 22.5% on these 12 sessions [[3]], so its own successor recipe did not reproduce the 20.88%."
   Evidence: BioKIT never names the trial subset. The match rests on "12 sessions on 4 speakers" together with [7] Table 1 and [3] Sec. 3. Wand 2016's GMM-BDPF system also differs in tuning: its LDA cutoff and stream configuration were tuned on these development sessions (Figs. 2-3).
   Fix: Write "on what are, by session and speaker count, the same 12 trial sessions". Soften the second sentence to "the group's later Gaussian-mixture system, tuned on these sessions, scores 22.5% [[3]], above the 20.88%".

5. **Minor: the MUTE description and citation are slightly off.**
   Text at fault: "a year after a continuous EMG recognizer had run live on a phone [[5]]"; reference 5 "2013, 761-762".
   Evidence: MUTE is real, and the review describes it mostly correctly. It is an Interspeech 2013 Show & Tell paper by Meltzner, Heaton and Deng (BAE Systems / MGH). It describes a "portable, self-contained, Android based" system and an app running on a Samsung Galaxy S2 phone (Fig. 1) or an Acer tablet outdoors (Fig. 3), for "a continuous vocabulary of 210 words" of mouthed speech. However, it is a proposed demonstration with no accuracy, speed or latency figure, and the ISCA archive gives pp. 761-763. The M13 audit row ("live on an Android device, no speed figure") is accurate. Calling it "a continuous EMG recognizer had run live" is acceptable.
   Fix: Correct the pages to 761-763. Optionally write "had been shown running on a phone, without accuracy or speed figures [[5]]".

6. **Minor: the table counts lack denominators.**
   Text at fault: M06 row "word-sequence decoders all from this group (18)"; M13 row "No recognizer speed reported (23)".
   Evidence: The rules require design counts with denominators. The audit design counts are correct: 12 Karlsruhe HMM word-sequence decoders, 6 isolated HMMs, 4 other classifiers and 1 unstated (MUTE), giving 23 with source text and 18 unresolved. That makes 18 of 23 HMM, all 12 word-sequence decoders from this group, and speed timed in 0 of 23. I re-checked the 22 other texts with source for timing terms: only Deng et al. 2009 mentions an online speech-activity detector, and it gives no timing, as the audit says.
   Fix: Write "HMM, 18 of 23; word-sequence decoders 12 of 12 from this group" and "speed reported in 0 of 23".

7. **Minor: the M13 state-of-the-art line gives an error rate, not a speed measure.**
   Text at fault: "online sentence decoding at 24.7% WER with a 125,000-word vocabulary for silent attempted speech, intracortical arrays, one participant [[8]]".
   Evidence: M13 concerns recognizer speed and live operation. Willett et al. 2023 report online decoding at 62 words per minute, which is the operating-speed figure. The 24.7% is a WER on a different signal.
   Fix: Cite the online speed (62 words per minute, real-time, intracortical, one participant), or keep only "no EMG recognizer reports a real-time factor or latency".

8. **Minor: the JSON `en` fields contradict the paper.**
   Text at fault: `<slug>.json` `en.speaker: "Not stated"`, `en.session: "Not stated"`, with `vocabulary`, `task` and `key_result` left empty.
   Evidence: Sec. 4.1 states 4 speakers, 12 sessions, session-dependent systems, a 108-word vocabulary and 20.88% WER.
   Fix: Fill in speaker "4 speakers, session-dependent", session "12 sessions", vocabulary "108 words", task "continuous EMG speech recognition", key_result "20.88% WER", and mode "audible EMG (inferred from corpus)".

9. **Minor: the Kaldi significance wording is imprecise.**
   Text at fault: "differ significantly only for Bulgarian (12.50% against 12.84% WER)".
   Evidence: Only the small-LM Bulgarian system (BGs) is significant. BGb (11.76% vs 12.16%) is not (Sec. 4.3.2: "except for BGs and CH systems").
   Fix: Write "for the small-LM Bulgarian system (12.50% against 12.84% WER)".

## Checked and correct
- Numbers against the paper: 20.88% WER, 108 words, 12 sessions, 4 speakers, 8 streams with GMMs and bundled phonetic features (Sec. 4.1). Table 1 values and the significant pairs BGs and CH. Real-time factor about 1 summed over 4 threads on an i7-3770 (Sec. 4.3.2). Memory of 1.1/2.4 GB and 3.3/4.6 GB, and the 4.4/9.6 GB calculation, marked <!--calc-->. The Kaldi decoder script adapted for big LMs (Sec. 4.3.1). Partial results and lookahead (Sec. 3.4). Python chains (Sec. 3.1). Hierarchical HMMs (Secs. 1.1, 2.2). Chase error blaming (Secs. 1.1, 3.5). The Sec. 5 quote is exact.
- Comparator numbers: 19.96% ([2] Abstract, 32 sessions, two speakers); 22.82% and 26.90/48.29% ([7] Tables 3-4); 19.5% and 22.5% development ([3] Table 2); 12.2% silent EMG ([6]).
- Prior, concurrent and later labels are right: EMG-UKA, Interspeech 2014, concurrent; 2016, 2023 and 2024 later; MUTE prior (2013-08).
- DOIs match their titles and pages (Crossref): Interspeech.2014-567, 2014-379, 2016-340, and 10.5220/0003169702950300.
- M13 "not reported" is fair. The paper is a toolkit whose title claims real time, yet no EMG timing appears. Across the audited prior population, 0 of 23 time the recognizer, so this is the field norm rather than a lapse unique to this paper. The review frames it adequately.
- Format: English only. Body before the Appendix is 7,000 characters, exactly at the cap. There is no M12 section, and the state-of-the-art cells are "–" except M06, which is on the same condition.

9 findings (2 major, 7 minor).
