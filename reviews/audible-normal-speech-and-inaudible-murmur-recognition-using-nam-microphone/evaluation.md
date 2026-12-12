Evaluator: a language model separate from the writer

Review: audible-normal-speech-and-inaudible-murmur-recognition-using-nam-microphone (wiki naist-4544, EUSIPCO 2004, pp. 329-332).
Source checked: papers/naist-4544/source/sc_text.txt (published version, institutional repository, 4 pages; the target article itself, not another version).

## Points checked and found correct

- Standing "first of its kind" and M04 `ahead` as a first demonstration hold. I checked the group's earlier and concurrent work in the collection for an earlier system that recognizes both modes:
  - Nakajima et al. ICASSP 2003 and Nakajima et al. Eurospeech 2003 (isca-nakajima03_eurospeech) are murmur only. Eurospeech 2003 Sec. 4.6 covers NAM models only, tested in quiet, music and TV news.
  - Heracleous et al. ASRU 2003 is murmur only.
  - Nakajima et al. IEICE D-II J87 No. 9 (September 2004, concurrent) records normal speech, whisper and NAM through the NAM microphone, but only compares waveforms and spectra (Sec. 3.4, Figs. 8-9). It recognizes murmur only.
  - Heracleous et al. Interspeech 2004 (both collection records) is murmur only, with 24 NAM test utterances.
  - The later papers from 2005 to 2010 (sOc-EUSAI 2005, Interspeech 2005 a/b, SPECOM 2005, Interspeech 2010) mention integration only by citing the target. None runs a new integration experiment.
  - Toda's NAM work comes later and converts NAM to speech rather than recognizing it.
  - I found no earlier counterexample.
- The figures 92.1% and 54 utterances (24 murmur and 30 audible) match Sec. 3.1, Sec. 3.2 and Table 3. The 20k vocabulary, Julius and speaker-dependent HMMs (Sec. 4) also match.
- The adaptation figures match Sec. 2: NAM uses 350 utterances, a 128-class tree and 4 iterations; close-talking uses 100 utterances, a 32-class tree and a single iteration. So 3.5x and 4x are correct. Table 2 values are 94.4/91.7/91.9 for close-talking and 93.8/93.2/92.9 for NAM. The leads of 1.5 and 1.0 points and the -0.6-point gap are correct, and so are the error rates (5.6 to 8.3 is +48% relative; 6.2 to 6.8 is +10% relative).
- The EURASIP article (doi:10.1155/2007/94068) is a separate later paper, not a version of the target:
  - It has a different title and author list (Kaino added, Nakajima and Lee dropped). It was received 22 September 2005 and published online 27 September 2006 (Crossref).
  - It adds new experiments: a silicon NAM microphone, Lombard and noise tests, and the combined HMM set (Sec. 6.3, 91.4%).
  - Its Secs. 6.1-6.2 reprint the target's integration results verbatim (92.1%) and add 90.4% and 4.7% (Sec. 6.1).
  - The review correctly treats it as a later paper from the same group that repeats the result, not as independent confirmation.
- Later comparators match their sources: DualVoice reaches 96.7% normal/whisper classification (Sec. 5.2), and Tatara 2002 reports 27% against 74% (Table 3).
- Citations are correct:
  - The DOIs for [2]-[8] match their titles, venues and years (Crossref).
  - arXiv 2208.10499 and 2407.21211 match their titles.
  - hdl:10061/7976 resolves to naist record 4544.
- Format is correct:
  - The body is 6,968 characters by the checker's count.
  - I found no banned or pipeline words before the Appendix or in the JSON.
  - `short` has no slot codes.
  - No M12 section is raised.
  - State-of-the-art cells are "–" except M04.

## Findings

1. **major**: The M05 verdict rests on two papers that were not read.
   - Text at fault: "throat-microphone and earplug recognizers already targeted audible speech in noise [[4]], [[5]]" (Verdict), and "of the 4 earlier recognizers with a body-conducted sensor, 2 recognized audible speech in noise with a throat microphone [4] or an earplug [5] combined with a standard microphone" (M05 Usual approach).
   - Evidence: The Appendix itself says Graciarena 2003 and Strand 2003 "have no record in the collection and are decided on the citing papers' descriptions". The only source is one sentence in SPECOM 2005 Sec. 1: "in those studies a non-conventional acoustic sensor combined with a standard microphone was used". rules.txt says: "Do not rest a verdict on a paper you have not read". The earplug description is unverified. The PARAT terminal's in-ear microphone may have been tested alone rather than combined with an outer microphone. The M05 prior population is only 4 papers, and 2 of those are unread.
   - Fix:
     - Read Graciarena et al., Interspeech 2004 (isca-graciarena04_interspeech, in the collection). Sec. 1 states that its "Preliminary results were published in" the 2003 letter. Cite it as [concurrent] evidence for the throat-microphone design.
     - Obtain and read the 2003 letter and Strand 2003, or drop the claim that [5] combined the earplug with a standard microphone.
     - Recheck the exclusion of Zheng et al. 2003 (air- and bone-conductive integrated microphones), which the audit excludes as "no recognizer". If it reports recognition accuracy, it is a third prior design that combines a body-conducted sensor with a standard microphone.

2. **minor**: The M05 confound is stated as a fact, and its direction is not shown.
   - Text at fault: "the claimed advantage over a close-talking microphone rests on 1.0-1.5-point leads from models adapted with 3.5 times as many utterances…" (Verdict), and "adaptation favours the NAM side on every count (Sec. 2)" (M05).
   - Evidence: The close-talking models adapt JNAS close-talking PTM models to a matched channel (Sec. 2, Table 1). The NAM models must bridge a large channel mismatch, and the paper says the close-talking models "cannot be used" for NAM input (Sec. 2). More adaptation data on the NAM side is a confound, but it does not show that the NAM lead comes from adaptation.
   - Fix: Write "the leads cannot be separated from unequal adaptation (350 against 100 utterances, 4 against 1 iterations, 128 against 32 classes; Sec. 2)" in both places. Drop "favours … on every count".

3. **minor**: The repetition behind M04 `ahead` is overstated.
   - Text at fault: "The verdict's repetition is two independent selectors without error on the same 54 utterances".
   - Evidence: Two selectors scored on the same utterances do not repeat the result across speakers or test sets. The number of speakers is not stated, and all models are speaker-dependent (Sec. 4). The later journal's description of its experiments points to one male speaker (EURASIP Sec. 3).
   - Fix: State plainly that `ahead` rests on first demonstration, with no repetition across speakers or test sets. Describe the two selectors as two methods tested on one test set.

4. **minor**: The Verdict sentence on selection cites the wrong location for the GMM selector.
   - Text at fault: "the GMM selector and the parallel recognizers each pick the right model set for all 54 utterances (Table 3)".
   - Evidence: Table 3 covers the parallel recognizers only. The GMM result is in Sec. 3.1 and Figs. 9-10.
   - Fix: Change the citation to "(Sec. 3.1, Figs. 9-10; Table 3)".

5. **minor**: The headline uses imprecise words.
   - Text at fault: "the paper was the first recognizer to accept both audible speech and non-audible murmur" (Verdict), and "still unmatched" (`short`).
   - Evidence: The system is two recognizers with a selector (Sec. 3.2). No other group has attempted the task, so "unmatched" suggests a comparison that never took place.
   - Fix: Write "the first system to recognize both…". In `short`, write "never re-tested by another group".

6. **minor**: The date of [2] is inconsistent.
   - Text at fault: "the authors' 2006 journal" (Verdict, M04, M05) against reference [2] "… 2007, 94068".
   - Evidence: Crossref gives publication online on 2006-09-27; the volume year is 2007.
   - Fix: Add "published online September 2006" to reference [2], or say "2007 journal (online 2006)" in the text.

7. **minor**: The statement about the audible test set goes beyond the text.
   - Text at fault: "the words of the group's 2003 murmur test (Sec. 3 there) [7]; the paper never states that these are audible utterances."
   - Evidence: The target places the "72 NAM utterances" under Sec. 2, "Audible (normal) speech recognition using NAM microphone". Table 2 is titled "Recognition rates for audible speech", and the comparison uses a close-talking microphone. The real problem is that the audible test set is described in exactly the same words as the 2003 murmur test set and as the murmur test in Sec. 1. "The words of" can also be read as the spoken content.
   - Fix: "The audible test set is described in the same words as the murmur test sets of Sec. 1 and of [7] ('72 NAM utterances, recorded under several conditions (quiet, background music, TV-news)'), so it is unclear whether these are new audible recordings."

8. **minor**: The per-mode accuracy could be given, not only flagged as missing.
   - Text at fault: "no per-mode accuracy is given (Sec. 3.1-3.2)".
   - Evidence: The target indeed gives none. The later journal gives 90.4% on the same 24 murmur utterances with the murmur models (EURASIP Sec. 6.1). If the 92.1% is an average by utterance, audible accuracy in the integration test is about 93.5% <!--calc--> ((92.1×54 − 90.4×24)/30). If it is weighted by words, the figure is not determinable.
   - Fix: Optionally add that the later journal gives 90.4% for murmur, which puts the audible part at about 93.5% if the average is taken by utterance. Mark this as the reviewer's arithmetic.

9. **minor**: Two separate papers are merged as one.
   - Text at fault: Reference [6] links both doi-10.1109-icassp.2003.1200069 and isca-nakajima03_eurospeech. The audit gives the reason "ICASSP and Eurospeech 2003 report one experiment".
   - Evidence: Eurospeech 2003 (DOI 10.21437/Eurospeech.2003-717) is a separate paper. It adds the search for the sensing position (Sec. 4.4) and the prosody index (LEI, Sec. 5). rules.txt says "only true versions of the same paper are merged".
   - Fix: Count the Eurospeech paper as its own prior. This gives 7 earlier recognizers, all single-mode, and the verdict does not change. Cite it separately and update the M04 count in the table, the Usual approach and the Appendix.

10. **minor**: The audit reasons cite the wrong reference numbers.
    - Text at fault: The M04 audit reasons give "target ref. [2]" for Zheng 2003, "target ref. [5]" for Strand 2003 and "target ref. [4]" for Graciarena 2003.
    - Evidence: In the target, ref. [2] is Heracleous ASRU 2003, [4] is Woodland 1996 and [5] is JNAS. These numbers follow the SPECOM 2005 reference list instead.
    - Fix: Change them to "SPECOM 2005 ref. [x]" or "Graciarena 2004 Sec. 1".

11. **minor**: The statistical bound is approximate.
    - Text at fault: "zero errors in 54 trials still allows a selection error rate of up to 5.6% at 95% confidence".
    - Evidence: 5.6% is the rule-of-three approximation (3/54). The exact one-sided 95% bound is 1 − 0.05^(1/54) ≈ 5.4%.
    - Fix: Write "about 5.5%" or "5.4%".

Findings: 11 (1 major, 10 minor).
