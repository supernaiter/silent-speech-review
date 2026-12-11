Evaluator: a language model separate from the writer

Review evaluated: synthesizing-speech-from-electromyography-using-voice-transformation-techniques.md (Toth, Wand, Schultz, Interspeech 2009; isca-toth09_interspeech), with verdict.json, slots.json, the review JSON, the three topic audits, notes.json and plan.json. Sources checked: the target's own text (Interspeech 2009, pp. 652-655), the Janke 2016 KIT dissertation (the source behind the wiki page doi-10.1109-taslp-2017-2738568), GETS (isca-lee26r_interspeech), Diener 2015 (isca-diener15_interspeech), Kuratate 1999 and Hirayama 1994 (the two exclusions), Manabe 2003 (for Sugie 1985), Crossref records for all 12 DOIs, and the abstract records for Sugie and Tsunoda 1985 and Lee 2010.

## Findings

1. **Major. The `ahead` verdict (first demonstration, M08) rests on deciding priors that were never read.**
   Text at fault: "The two that output sound, as described by Janke [2], are a frame mapping trained on seven phonemes that generated eight words, 70% correctly [6], and a phoneme classifier driving a synthesizer [7]", together with the M08 verdict "ahead, first demonstration".
   Evidence: notes.json has Lam 2006 and Tsuji 2008 only as entries p1 and p2, both taken from Janke's related-work chapter (dissertation pp. 37-38). verification_status says so itself: "Lam 2006 and Tsuji 2008 are characterized from the later dissertation and the publisher abstract". SKILL.md step 4 and rules.txt require the deciding priors behind an `ahead` or a novelty claim to be read ("Do not rest a verdict on a paper you have not read"). Janke also says of Lam that "It remains unclear how this performance is evaluated", so the secondhand description is weak.
   Fix: read Lam 2006 (MWSCAS, doi:10.1109/MWSCAS.2006.382042) and Tsuji 2008 (IJCIA 7(1), doi:10.1142/S1469026808002119), or at least their abstracts and the passages that give the experimental units and speaking mode, and add `read_fulltext` role `prior` entries. Also read Bu, Tsuji, Arita and Ohga 2005 (EMBC, "Phoneme classification for speech synthesiser using differential EMG signals between muscles"), the earlier paper from the Tsuji group. If none of them can be read, write `ahead` only for the sentence-level capability, and support it with priors that were read.

2. **Major. The prior EMG speech-output population is undercounted, and the claim about the silent condition is unsupported.**
   Text at fault: "10 of 12 EMG speech decoders first public before 2009-03 output text or class labels (Appendix)… The two that output sound…". Also, in the Verdict and in the M08 slot note: "ahead as a first demonstration, for sentences and for speech from silently mouthed EMG" / "First sentence-level and first silent-EMG speech output".
   Evidence: Sugie and Tsunoda 1985 (IEEE Trans. Biomed. Eng. BME-32(7):485-490) is titled "A Speech Prosthesis Employing a Speech Synthesizer: Vowel Discrimination from Perioral Muscle Activities and Vowel Production". It is a surface-EMG system that drives a speech synthesizer. It is meant for people who cannot voice, such as laryngectomees. The source the review did read (Janke 2016, p. 35) names it ("Sugie and Tsunoda [ST85] … five Japanese vowels … three surface electrodes"), and Manabe 2003 (isca-manabe03_eurospeech, Sec. 3) cites it too. Janke's same paragraph also names Morse 1986, Chan 2001 and Jorgensen 2003 (non-audible words), so the population of 12 is the collection's set and not the field's. Sugie 1985 is a third prior that "outputs sound". Its target users mouth speech without voice, so "first speech from silently mouthed EMG" is not established without reading Sugie 1985 and Tsuji 2008 for the speaking mode. The sentence-level claim still stands: Sugie covers vowels, Lam covers eight words, Tsuji covers phonemes. The concurrent or later Lee 2010 (TBME 57(7)) is at word level.
   Fix: add Sugie 1985 as a prior synthesizer, giving "11 of 13" or "three that output sound", and state in the main text that the count covers the studies in the collection plus those cited by Janke. Restrict the `ahead` to "first sentence-level speech from surface EMG". Drop "and for speech from silently mouthed EMG" from the Verdict and the slot note unless the reading under finding 1 shows that Sugie and Tsuji used voiced articulation only.

3. **Major. The "today" standing compares unmatched conditions, and the M08 state-of-the-art cell breaks the same-condition rule.**
   Text at fault (Verdict, first sentence): "…15.7% ASR word error rate (WER) on one speaker's audible test [1] … today the best EMG-to-speech system reaches 11.89% WER on silent EMG of the Gaddy corpus with text guidance [3], and the group's later DNN mapping 5.21 MCD on audible EMG [2]". Also the M08 table cell "11.89% WER, silent Gaddy test, text-guided, 2026".
   Evidence: the two WERs share no condition. The paper's 15.7% is on audible EMG, with F0 and power copied from the reference audio, a 108-word decoding vocabulary, a trigram Broadcast News language model, and a per-session HMM recognizer (Secs. 4.1.1-4.1.2). GETS reports 11.89% on silent EMG of a different single-speaker corpus with an 8-channel setup, open vocabulary and a Whisper-medium evaluator (GETS Sec. 4.1, Table 1). Its "text guidance" is the MONA-LISA EMG-to-text recognizer refined by a GPT-4 language model, which reaches 8.93% WER on its own, plus an ASR guidance network pre-trained on LRS2/LRS3 (GETS Sec. 3). The M08 section notes that "corpus, vocabulary and evaluator differ", but the Verdict sets the two numbers side by side as a standing. The MCD pair is not matched either: 6.37 on the 100.007 corpus against 5.21 on Janke's sessions with different speakers, and the MCD feature set is not shown to be the same. verdict.json's own `basis` says the comparison is "by capability rather than one shared number".
   Fix: in the first Verdict sentence, state that no later work reports a number under the paper's condition. Give the GETS figure with its conditions (silent EMG, open vocabulary, Whisper-medium, guidance from an EMG-to-text recognizer with a large language model and external audio-visual pre-training). Compare it, if at all, with the paper's own silent result of 79.8-94.90% (Sec. 4.4), not with 15.7%. In slots.json, either change the M08 `sota` to "–" or tie it to the silent condition.

4. **Major. The case against "synthesized speech beats direct EMG recognition" leans on a confound the paper's own table weakens, and it misses the stronger field evidence.**
   Text at fault: "the best of seven mixture sizes is picked on the test set" (Verdict), and "The best of seven mixture sizes is chosen on the test set, ranging from 15.7% to 19.2% (Table 3); the median, 17.2%, is 0.8 points below 18.0%" (claims section).
   Evidence: in Table 3, five of seven mixture sizes (17.2, 15.7, 17.7, 16.1, 16.1) are below 18.0%<!--calc-->, so selection does not create the advantage. The comparator is itself a best-of figure: "The best result on this data set, using an optimal EMG recognizer based on bundled phonetic features, was 18.0% WER" (Sec. 4.1.3). Selection therefore applies on both sides, and the review presents it only against the synthesis side. The language-model weight is set "in the testing process" by lattice rescoring (Sec. 4.1.2), which points to test-data tuning rather than "unstated data". The confounds that do matter are three. F0 and power are copied from the audio (the authors' own caveat, Sec. 4.1.3). No significance test is given for a 2.3-point gap on 12 distinct sentences. Nothing shows that the 18.0% recognizer shares the test split and language-model settings. Later field evidence supports the review's position better than selection does: on the Gaddy silent test, the EMG-to-text recognizer used inside GETS reaches 8.93% WER while GETS's synthesized speech reaches 11.89% (GETS Sec. 3, Table 1), so direct recognition still beats synthesis.
   Fix: drop "best of seven mixture sizes" as a reason in the Verdict, or say that the selection applies to both systems and that most mixture sizes beat 18.0%. Keep F0/power copying, credited to the authors, plus the missing significance test, the unverified matching of test conditions, and the tuning of the language-model weight within the test process. Add the GETS 8.93% against 11.89% comparison (later) as the field's answer.

5. **Minor. The Verdict presents an author caveat as the review's own finding.**
   Text at fault: "is not supported as stated: F0 and power are copied from the test audio…".
   Evidence: the authors write "This additional information is not used in the ASR system built directly from the E4 data, so it could make a difference" (Sec. 4.1.3) and "This approach will not work for silent speech" (Sec. 4).
   Fix: "…not supported as stated; the authors note that F0 and power are copied from the test audio (Sec. 4.1.3) but argue the effect is small without testing it."

6. **Minor. The Verdict's "lasting finding" contradicts the review's own reservation.**
   Text at fault: "The lasting finding is the silent test … audible-only training fails on silent EMG" (Verdict), against "The audible-silent gap … rests on two unpaired session ranges" (claims section).
   Evidence: the ranges overlap (audible-generated output 33.3-91.90%, silent-generated 79.8-94.90%; Sec. 4.4). The authors also blame the small EMG-PIT training set ("the number of sentences per speaker in the EMG-PIT corpus was much smaller … this may have also been a factor"; Sec. 4.4). Both modes also use whisper excitation and power predicted from EMG.
   Fix: state the finding as "audible-trained whisper synthesis was near-unusable on EMG-PIT in both modes and worse on silent EMG", and credit the data-size caveat to the authors.

7. **Minor. The M06 state of the art is not the best audible-EMG MCD in the topic's own candidates, and the comparison is not matched.**
   Text at fault: "**State of the art:** Janke (2016) [2], audible EMG, 5.21 mean MCD for a DNN and 5.69 for Gaussian mapping." Also the M06 cell "DNN 5.21 MCD on audible EMG, 2016".
   Evidence: the M08 audit's `sota_candidates` include Diener et al. 2015 (isca-diener15_interspeech), who report "an average MCD of 4.71" on four audible sessions from two speakers with codebook unit selection (Sec. 5). Janke's best single session is 4.56 (notes l1). MCD values from different corpora and sessions do not rank systems.
   Fix: either set the cell to "–" with the statement that no later work reports MCD on 100.007, or state that 4.71 [Diener 2015] and 5.21 [Janke 2016] come from other sessions and are not comparable with 6.37.

8. **Minor. The M04 state-of-the-art cell uses a different condition and is out of date.**
   Text at fault: "Target transfer 3.6% WER, closed vocabulary, 2020 [4]".
   Evidence: Gaddy and Klein's 3.6% is human transcription of date and time expressions (closed vocabulary; Table 4). The paper's silent test uses ASR on a 108-word Broadcast News vocabulary. On open-vocabulary silent EMG the review's own M08 state of the art (11.89%, 2026) is far below Gaddy and Klein's 68.0%.
   Fix: set the cell to "–", or name the open-vocabulary silent figure with its conditions. In the text, label 3.6% as closed vocabulary with human transcription (already done) and say it is not the current best.

9. **Minor. Wrong range for mixture size.**
   Text at fault: "Mixture size barely matters, 6.37 to 6.77 MCD (Table 2)".
   Evidence: that is the 10 ms column only. The "5ms Double Shift" column reaches 6.83 (N=4), and N=64 did not converge (Table 2).
   Fix: "6.37 to 6.77 MCD in the 10 ms column (6.50 to 6.83 with a 5 ms shift; Table 2)".

10. **Minor. The source of the language-model weight is misstated, and the question about it is already partly answered.**
    Text at fault: "The language-model weight is tuned on unstated data (Sec. 4.1.2)" and the question "Which data selected the language-model weight (Sec. 4.1.2)?"
    Evidence: "The testing process used lattice rescoring to determine the optimal weighting of the language model compared to the acoustic model." (Sec. 4.1.2).
    Fix: "The language-model weight is set within the testing process by lattice rescoring (Sec. 4.1.2)". Rephrase the question as "Was the language-model weight tuned on the 120 test utterances, and was the 18.0% recognizer tuned the same way?"

11. **Minor. Missing question about overlap between training and test sentences.**
    Evidence: "each sentence is repeated 10 times, so there are only 38 distinct sentences in the training set and 12 distinct sentences in the test set" (Sec. 4). The paper does not say whether the 12 test sentences are disjoint from the 38 training sentences. If they overlap, the result is closer to recall of seen utterances than to sentence-level synthesis.
    Fix: add the question "Are the 12 distinct test sentences of 100.007 disjoint from the 38 training sentences?"

12. **Minor. Lee 2010 may be labelled with the wrong chronology.**
    Text at fault: "Later EMG synthesis begins with [14] [later]", and reference 14 labelled "[later]".
    Evidence: Crossref gives only the July 2010 print issue (TBME 57(7):1587-1595). IEEE TBME papers normally appear in early access months before print. If it appeared before 2010-03, it is [concurrent] under the review's own window (2009-03 to 2010-03). Its abstract reports word-level identification (65.5%), so it is not a sentence-level prior either way.
    Fix: check the early-access date and relabel if needed. You may also note that it is at word level.

13. **Minor. The body slightly exceeds the length cap.**
    Evidence: the text before "## Appendix" is about 7,095 characters once citation links are reduced to [n] and the calc markers are removed (<!--calc--> own count, including the title and bibliographic line and the table). The cap is 7,000.
    Fix: trim, for example the M04 section's restatement of the Gaddy numbers or the second sentence of the M06 section.

14. **Minor. Process note in the Appendix.**
    Text at fault: "Every EMG decoder in the collection before 2009-03 was checked."
    Evidence: rules.txt and writer_lessons.txt forbid process notes in published text.
    Fix: replace it with the plain count, for example "Population: all EMG speech decoders in the collection first public before 2009-03, plus priors cited by Janke 2016" (see finding 2).

## Checks with no finding
- Numbers checked against the target: 6.37 MCD; 15.7% and 18.0% WER; 4.46 against 4.59 MCD; the 1.91 difference; Table 3 range 15.7-19.2% and median 17.2%; 79.8-94.90% and 33.3-91.90%; 27 sessions and 14 speakers; 12 distinct test sentences; 108-word vocabulary. All are correct.
- Notes entries checked: Gaddy and Klein 88.8, 3.6, 91.2 and 68.0; Janke 5.54 to 6.81; Jou 2006 86.8 to 32.0. All match their quotes.
- Exclusions: Hirayama 1994 (surface EMG to lip shape) and Kuratate 1999 (EMG to face motion; acoustics only as a face-animation input) are correctly excluded. Jorgensen 2003 and 2005 are recognition only.
- DOIs: all 12 match their titles, venues and years (Crossref). Reference 2 is correctly given as the KIT dissertation, the text the values come from; the TASLP 2017 article is by Janke and Diener.
- No Japanese, no pipeline words before the Appendix, and no internal tag names. `short` has no slot codes. M12 has no section of its own and appears only as a "next" item.

Count: 14 findings (4 major, 10 minor).
