Evaluator: a language model separate from the writer

# Evaluation: Impact of Different Speaking Modes on EMG-based Speech Recognition (Wand, Jou, Toth, Schultz, Interspeech 2009)

Date: 2026-12-12. Inputs: `impact-of-different-speaking-modes-on-emg-based-speech-recognition.md`, `verdict.json`, `.slots.json`, `.json`, both audits, `claims.md`, `notes.json`, `.plan.json`. Sources checked: the target text (`papers/isca-wand09_interspeech/source/text.txt`, published ISCA version, sha256 c9246351...); Wand et al. 2011 (Table 1, Sec. 2.1, 2.3); Janke et al. 2010 (Sec. 1, 3, 5); Maier-Hein et al. 2005 (Sec. 3.1); Benster et al. 2024 arXiv v1 (abstract, Table 3, Sec. 5, App. A.3); Lee et al. 2026 GETS (Sec. 3.3, Table 1); Wand et al. 2014 EMG-UKA (results tables); Tran et al. 2008 Speech Prosody (Sec. 2-3). DOIs for Lee et al. 2023, Maier-Hein et al. 2005 and Walliczek et al. 2006 checked against Crossref.

## Points checked and found correct

- Version: the source text is the target's published 4-page Interspeech paper (pp. 648-651, DOI 10.21437/Interspeech.2009-228).
- Numbers: 30.10% (speaker 15), "for the majority of speakers the word error rates (WER) exceed 80%", 30.19% audible mean, 14.69 ms, 0.77, 0.36, 190/60 vs 40/10 sentences, 3762 s vs 467 s, 108 words, "clearly suboptimal", "generally gives the best results" all match Sec. 3.1-4.2. 190/40 = 4.75 is correct and marked `<!--calc-->`.
- Wand et al. 2011: 47.13% is the "Average" row of Table 1; it equals the session-weighted mean over 24 sessions (recomputed from the per-speaker rows: 1131.01/24 = 47.13), so "per-session mean" is right. 16.79% is speaker 2 (11 sessions). The setup matches the target's (40 SPEC train / 10 BASE test, trigram BN LM, 108 test words), with joint 40+40 training and lattice rescoring, as stated. The corpus differs (EMG-UKA, 6 channels), which the review's `basis` field notes.
- Benster et al. 2024: 12.2% is the selected (validation-chosen) silent-EMG test WER of arXiv v1, trained with DTW-aligned parallel data. Lee et al. 2026 (GETS) reports 11.89%, but that is the Whisper WER of synthesized speech, not recognition, so choosing 12.2% as the recognition comparator is right. GETS also says "MONA-LISA obtains a WER of 8.93% on silent EMG recognition"; this matches no number in Benster v1 (8.9% there is the Brain-to-Text '24 result), so it is correctly ignored.
- "First of its kind" (Q1): no earlier sentence-level recognizer of silently mouthed EMG exists in the collection or the target's reference list. Jou et al. 2006 (target ref. [6]) and Jou et al. 2007 are audible-only. Schultz and Wand (Speech Communication, online 2009-12) is audible-only and [concurrent]. Wand and Schultz (Biosignals 2009) recorded mouthed speech but reports recognition only on audible EMG. Jorgensen's NASA work, Manabe et al. 2003 and Meltzner et al. 2008 classify isolated words or vowels. Lee (IEEE TBME 2008) is audible isolated Korean words. Janke et al. 2010 ([concurrent], same group) says of the target: "In [7] we performed first experiments on cross-modal recognition of continuous speech based on units which were smaller than words". The standing holds.
- Chronology: Janke et al. 2010 (B-Interface, January 2010), Deng et al. 2009 and Schultz and Wand 2010 are correctly labelled [concurrent]. Wand 2011, Janke and Diener 2017, Gaddy and Klein 2020/2021 and Benster 2024 are correctly labelled [later].
- Speaker-15 confound (Q3): correct and well placed. "drew it from three speakers" is correct: Maier-Hein et al. 2005 Sec. 3.1 has subjects S1-S3.
- Citations: all DOIs and arXiv ids match their titles. Venues, years and pages are right (Janke et al. 2010 is B-Interface 2010, pp. 22-31, as on its first page).
- Format: English only. No banned or pipeline words before the Appendix or in the JSON values. The body is 6,962 characters before the Appendix (within the limit, though close to the cap). `short` has no slot codes. There is no M12 section; the M12 point appears only where it undoes a named conclusion (the ranking of the initialization methods). State-of-the-art cells are "–" except M03, which is same-design.

## Findings

1. **Major. The M02 component mixes two designs, and the novelty claim rests on the one that lost.**
   - Text at fault: Verdict, "Its changed component, timing silent training labels from the paired audible recording, is ahead by design". M02 Usual approach: "The paper times silent phones from the parallel audible utterance, by aligning silent EMG with audible-EMG models (Cross-Modal Labeling) or by stretching the audible phone alignment linearly onto it (Mapped Labels)". Appendix: "[Concurrent]: [10] aligns silent EMG with audible-EMG models, no transfer."
   - Evidence: Cross-Modal Labeling does not use the paired audible utterance's timing. Sec. 4.1: "We use trained models from audible EMG to create a time-alignment for the silent EMG data." That is a forced alignment of the silent utterance itself, made with models from another mode. Only Mapped Labels transfers timing from the paired recording ("mapped the time-alignment from the audible utterance to the silent utterance").
   - The review classes the identical procedure as transfer in the target but as "no transfer" in Janke et al. 2010 ([10]). Its own audit does the same: the target's design is "transfer", while [10] is "silent alignment by audible-trained recognizer (cross-modal labeling), no targets from the paired vocalized recording". These are contradictory.
   - The review also reports that Cross-Modal Labeling "generally" beats Mapped Labels (Fig. 2). So the paper's best method does not carry the component that the Verdict calls ahead.
   - Fix: split the component.
     - (a) Mapped Labels: timing transferred from the paired audible utterance. This is ahead by design against prior work, but it lost to (b) in Fig. 2.
     - (b) Cross-Modal Labeling: silent alignments bootstrapped from audible-EMG models. Judge it on its own against priors (0 earlier EMG designs, as far as the Appendix population shows), and count [10] as the same design ([concurrent]).
     - Reword the Verdict's changed component as "silent sub-word labels bootstrapped from the audible mode (audible-EMG models or paired audible timing)". Make the Appendix line on [10] consistent.

2. **Major. A cross-signal precedent for label transfer from a paired vocalized utterance is found and then set aside, with no justification in the text.**
   - Text at fault: M02 Verdict line, "none of the 5 earlier silent-trained EMG recognizers ... takes labels from a paired vocalized recording". Appendix: "whisper or NAM acoustic conversion ... excluded"; "4 acoustic whisper or NAM studies; none earlier than the target with the design".
   - Evidence: Tran et al., Speech Prosody 2008 (prior, in the collection, found by the review's own keyword scan). It says: "The voiced/unvoiced label for each segment in the training whispered data was obtained from the voiced/unvoiced label of the corresponding speech utterance by aligning the two utterances", and "pairs of whisper and speech ... must be aligned because of different speaking rates" (Sec. 3). The same paper builds on Toda and Shikano's NAM-to-speech system, which trains on aligned parallel NAM and speech.
   - So transferring labels from a paired vocalized utterance onto a non-vocalized one existed before 2009 in another signal. The rules count precedents from any signal unless a narrower boundary is justified explicitly. The review states the boundary only as an Appendix exclusion.
   - Fix: in the M02 section, name Tran et al. 2008 as the closest earlier design in another signal. Justify the boundary in one sentence: whispered/NAM audio can be aligned acoustically to the paired speech, while silent EMG has no acoustic trace, so transfer needs a linear map or cross-mode models. Then keep `ahead` restricted to silent articulation. The alternative is to drop "by design" and argue `ahead` as a first demonstration on silent articulation.

3. **Major (counts; conclusion unchanged). The prior population of silent-trained EMG recognizers ("5 of 5") leaves out known members, including one the review's own M03 audit lists.**
   - Text at fault: Verdict, "all 5 earlier silent-EMG recognizers classify isolated words or vowels". M02, "The 5 earlier EMG recognizers trained on silent articulation". Table M02, "5 of 5 earlier (5)". Appendix list of 5.
   - Evidence:
     - Jorgensen, Lee and Agabon 2003, "Sub Auditory Speech Recognition Based on EMG/EPG Signals" (IJCNN 2003), is in the M03 audit as a prior "sub-auditory speech only" EMG recognizer (cited by Janke et al. 2010), but it is missing from the M02 population.
     - Other well-known pre-2009 silent or unvoiced EMG word/vowel recognizers are not decided: Manabe and Zhang 2004 (multi-stream HMM, EMBC 2004, mimed digits); Betts and Jorgensen 2006 (small-vocabulary surface EMG recognition); Kumar et al. 2004 (unvoiced vowels).
     - All of these are isolated-word or isolated-vowel recognizers with their own labels, so the standing and the M02 direction survive. The denominator does not.
   - Fix: add Jorgensen et al. 2003 at least, and decide the other three (counting them as having no source text where none is held). Restate the counts as "N of N" with the new N in the Verdict, M02, the table and the Appendix.

4. **Minor. The novelty claim is not credited to the authors.**
   - Text at fault: Verdict, "the paper is first of its kind, since all 5 earlier ...".
   - Evidence: Sec. 5 says: "In this paper we presented first results on training and testing continuous-speech EMG-based recognizers for silent speech". The [concurrent] same-group paper [10] repeats this.
   - Fix: credit the claim to the authors (Sec. 5), then say that the review's population confirms it.

5. **Minor. The M03 state of the art is a 2011 value, not today's.**
   - Text at fault: M03 "State of the art: On the same task design, joint training on 40 audible plus 40 silent sentences ... 47.13% ... (2011)".
   - Evidence: a later same-group result on the same design (Wand et al. 2014, EMG-UKA) gives 48.29% silent WER, which is worse. So 47.13% does remain the best same-design value in the collection, but the text does not say so.
   - Today's best result with joint vocalized+silent training (mode compensation through DTW-aligned parallel data) is Benster et al. 2024 at 12.2%, on another corpus and with an open vocabulary.
   - Fix: say "the best same-design value, unchanged by the 2014 EMG-UKA results (48.29%)", and add the 2024 line as today's best under a different corpus and vocabulary.

6. **Minor. The standing pairs comparators that are not like-for-like.**
   - Text at fault: Verdict, "it reaches 30.10% word error rate for one practised speaker ... against a 47.13% per-session mean (16.79% for an 11-session speaker)".
   - Evidence: speaker 15's 30.10% comes from 190 training and 60 test sentences per mode. The matching 2011 figure is the practised speaker's 16.79%, with 40+40 training and 10 test sentences. The pilot sessions' "above 80%" matches the 47.13% mean.
   - Fix: pair 30.10% with 16.79% and "above 80%" with 47.13%, and state the training-set sizes.

7. **Minor. The wording of the >80% figure goes beyond the source.**
   - Text at fault: "above 80% for most of the 14 pilot speakers".
   - Evidence: Sec. 4.1 says "for the majority of speakers the word error rates (WER) exceed 80%". It names neither the method nor the pilot subset, and the sentence also covers speaker 15. The construction "reaches ... and above 80%" also reads oddly.
   - Fix: "while most speakers stay above 80% WER (Sec. 4.1)".

8. **Minor. One reference does not serve the review.**
   - Text at fault: Appendix, "[11], all [later]". Lee et al. 2023 (EEG imagined-speech voice reconstruction) is cited only there, as a work read.
   - Evidence: it has no bearing on silent-EMG label transfer. It is not cited in the body or the table.
   - Fix: drop it, or cite it in the M02 State-of-the-art sentence as a cross-signal later use of DTW transfer.

Count: 8 findings (3 major, 5 minor).
