Evaluator: a language model separate from the writer

# Evaluation: Satterlee et al., Sensors 25(19):6168, 2025 (doi:10.3390/s25196168)

Source checked: wiki `papers/doi-10.3390-s25196168/source/` (PMC12526642 JATS, publishedVersion, the target article itself; epub 5 October 2025). Comparators checked at source: Chen 2023 (tnsre-3266299-hdsemg), Moon 2024 (doi-10.3390-s24134125), Kang 2025 (pmc-12031478-emg-pzt-siltext), Inoue 2025 (arxiv-2506.13835), Li 2023 (isca-li23l_interspeech), Wadkins 2019 (oa-W2992647453), Alharbi 2024 (pmc-11595501-hybdl-imgspeech). DOIs checked through Crossref. check_review.py: 0 FAIL, 1 WARN (read budget), body 6,752 characters.

## Points the caller asked about

- **"No shared measure" standing and Chen 2023.** Chen 2023 is a fair closed-set comparator: silent ("read the phrase silently", Sec. II), subject-specific, phrase classification accuracy, 64 electrodes in four arrays (the "64 electrodes" in `standing.prior_best` is correct), 97.17 ± 1.53%, first public April 2023 (prior). It is actually closer than the review says, because its "LM" is a nearest-phrase match over the 33 corpus phrases, the same kind of closed-set constraint as the target's trigram (see finding 1). "No shared measure" with "did not exceed" is the right standing. I found no stronger matched prior on surface EMG. The 98.7% e-textile result (pmc-13396449, 2026) uses a different sensor, so it is out of scope.
- **Inoue 2025 [concurrent].** Correct. arXiv v1 is dated 16 June 2025, 3.6 months before 5 October 2025. The 95.3% (eight healthy participants, 64 silent words) matches Sec. 4.1. It is an isolated-word result (finding 6).
- **Kang 2025 [concurrent].** Correct (epub 21 April 2025, 5.5 months before the target).
- **M06 "behind".** The 25 = 20 HMM + 5 CTC split matches the audit's member list. But one member is outside the inclusion rule (finding 2), so the true figure is 25 of 33. The rule of at least 3 comparable earlier works with the best one read is met (Chen 2023 was read and is cited). The window labelling is quoted correctly ("the assumption of evenly spaced words", Sec. 2.5.2), and the authors' concession is credited to them. One supporting sentence misstates what the method needs (finding 3).
- **"Never says the speech was silent".** Literally true of the procedure, but the review leaves out three places where the paper does call the data silent (finding 4).
- **M05 prior (Moon 2024).** Real and correctly cited (Sensors 24(13):4125, 25 June 2024; Moon, Kang, Lee, Thompson, Satterlee). It is not in the target's 28 references, so "uncited" holds. Its sites match: "two EEG sensors ... just above the left ear, and two EMG sensors ... underneath the chin" (Sec. 5), with the same Intan front end and wireless link. It also says "phonemes must be segmented prior to classification" (Sec. 5), so "named segmentation as its open problem" holds. Whether that paper fused EEG with EMG is ambiguous (finding 5).

## Findings

1. **major — M07: Chen 2023's language model is misdescribed, and the gain comparison is not like-for-like.**
   Text at fault: "On a closed phrase set a language model adds 1.51 points, to 97.17% (2023) [2]" and "19.92 and 35.67 points, more than ten times the 1.51 points on 33 phrases<!--calc-->: with four admissible sentences the model does most of the classifying". The M07 audit also lists `tnsre-3266299-hdsemg` as "n-gram language model".
   Evidence: Chen Sec. II says "we adopted a LM using editing distance algorithm [41] to obtain the similarity of the decoded sequence with that of every true phrase, and the phrase with the minimum distance was determined as the final sequence". That is a snap to the closed list of test phrases, not an n-gram, so the n-gram count is 17 of 25. Chen's accuracy before the LM was 95.66%, which leaves at most 4.34 points of headroom. The target's EMG accuracy before the LM was 73.41%. So the "ten times" ratio mostly reflects the starting point. There are also earlier precedents for building the use-time constraint from the test sentences. Meltzner 2017 (doi-10.1109-taslp.2017.2740000, in the population) generated its grammar "using the text of all the sentences in the test corpus". Several Wand/Janke systems restrict decoding to the 108 test-set words.
   Fix: Describe Chen's LM as "nearest of the 33 phrases by edit distance". Change the M07 count to n-gram 17, and give closed-phrase-list matching 1 as its own category (in the table, the Appendix and the audit key with the slug suffix). Replace the "ten times" sentence with: "Correction raises EMG from 73.41% to 93.33% and EEG from 52.16% to 87.83% (Table 2). Like Chen's match to its 33 phrases [2], it snaps output to the known sentence list, here four, so the 25% chance level<!--calc--> sets the scale." Optionally note that test-sentence grammars have precedents (Meltzner 2017). That keeps M07 at "standard" and makes the criticism one of chance level, not of a unique flaw.

2. **minor — The M06 population includes a study outside its own inclusion rule, and one group dominates the HMM count.**
   Text at fault: "Of 34 earlier silent sentence-level decoders from surface EMG (Appendix)"; the Appendix gives "filtered population 34 prior studies (30 from the keyword set, 4 from the target's citations)"; the table shows "25 of 34".
   Evidence: `pmc-11595501-hybdl-imgspeech` is Alharbi & Alotaibi 2024, "Decoding Imagined Speech from EEG Data". It is EEG-only imagined speech with no surface EMG, but it was added from the target's citations as "whole-utterance classification". The rule reads "silent-speech decoders from surface EMG (alone or with EEG)". Separately, 17 of the 20 HMM members come from one group's EMG-UKA line (Jou, Wand, Janke, Schultz, Telaar, Herff, 2006–2018).
   Fix: Exclude Alharbi and give the reason in the audit's excluded list. Use "25 of 33" everywhere (body, table, slots `n`, Appendix, linkedin.txt). Add one Appendix clause: "17 of the 20 HMM studies come from one group's corpus line".

3. **minor — M06 misstates what the window method needs.**
   Text at fault: "The window needs the word count and order of every training sentence, which new sentences do not supply".
   Evidence: Sec. 2.5.2–2.5.3 show that the word sequence is needed only to label training windows. HMM and CTC training need the same transcript. At inference the window slides and classifies against the 55 word references, then repeated words are removed (Sec. 3), with no word count required. The real limits are labels from assumed even spacing, one fixed 700/380 window tuned to these words, and repeat removal, which would delete a legitimately repeated word.
   Fix: Replace with: "Training labels come from assumed even word spacing rather than a learned alignment, one fixed window is tuned to these ten words, and removing repeated predictions (Sec. 3) would also delete a word the speaker repeats."

4. **minor — The "Silent speech" bullet and M04 omit where the paper does claim silence.**
   Text at fault: "Sec. 2.2 does not say the words were mouthed and calls Corpus B 'natural speech'." The table has M04 "Not stated", with the slots note "Only Sec. 5 says non-vocalized." The row has `en.mode` "Not stated" and `en.speaker` "Not stated".
   Evidence: Sec. 2.2 says "To evaluate the effectiveness of silent sentence recognition, four representative command phrases were selected". Sec. 4 says "improved the model's ability to understand silent speech" and "capable of accurate, silent communication". Sec. 5 says "continuous, non-vocalized biosignals". What is missing is any instruction to the participant, any audio check, and any statement of how the words were produced. Separately, the speaker is stated: "a 21-year-old male participant" (Sec. 2.2).
   Fix: Bullet: "The paper calls the signals silent and non-vocalized (Secs. 2.2, 5), but never says how the participant was instructed or whether audio was checked, and it calls Corpus B 'natural speech' (Sec. 2.2)." M04 cell: "Called non-vocalized (Sec. 5); procedure not described", keeping the verdict not reported. Row: `en.speaker` "One participant (speaker-dependent)" and `en.mode` "Described as non-vocalized; procedure not reported".

5. **minor — M05: Moon 2024 counted as "fused for decoding" when its own text conflicts.**
   Text at fault: "EEG fused with EMG in 2 of 4 earlier EEG-plus-EMG decoders", with "fused 2 [10], [4]" in the Appendix.
   Evidence: Moon 2024's abstract says the few-shot network classified phonemes "from the EEG-EMG signals". But its Sec. 4 is titled "EEG-Based Phoneme Recognition", and Sec. 5 says "While this experiment only used EEG data, EMG data were also collected. In efforts to increase accuracy, these EMG data could be incorporated ...".
   Fix: Record Moon 2024 as "recorded both; decoding input stated inconsistently (EEG only in Sec. 5)". Either count fusion as 1–2 of 4 with that note, or keep 2 and add the clause to the Appendix. The sentence "repeats the same group's ... system and electrode sites" stays.

6. **minor — The standing "today" leans on an isolated-word result.**
   Text at fault: "the nearest EEG-plus-EMG figure today is the [concurrent] 95.3% on 64 silent words across eight participants [3]" (Verdict and `standing.today`).
   Evidence: Inoue's 95.3% is word classification (Sec. 4.1). Their sentence sessions are scored by PER/CER. It is a different task and metric from four-sentence accuracy, and it is concurrent, not today's state.
   Fix: `standing.today`: "No later matched result." In the Verdict, write "isolated-word" before "figure", or move the Inoue sentence to M05.

7. **minor — `short` overstates the standing.**
   Text at fault: "95.25% on four command sentences from one person, below earlier silent phrase results; ..."
   Evidence: The standing is "no shared measure", and the comparison rests on one cross-protocol result (Chen 2023, 33 phrases, 15 subjects).
   Fix (183 characters): "95.25% on four command sentences from one person, short of an earlier 97.17% on 33 silent phrases; the language model was built from the test sentences, and EEG has no muscle control."

8. **minor — The Meltzner overreach is framed partly unfairly.**
   Text at fault: "citing Meltzner as '91.1% accuracy in classifying English phrases' (Sec. 1), where the source reports an 8.9% word error rate on a 2,200-word vocabulary [6]".
   Evidence: Meltzner 2018 itself writes "a 8.9% word error rate (91.1% recognition rate)". The number is the source's. The overreach is presenting a word-level recognition rate on open phrases as phrase-classification accuracy.
   Fix: "... cites Meltzner's word-level 91.1% recognition rate (8.9% WER, 2,200-word vocabulary) [6] as 'accuracy in classifying English phrases' (Sec. 1), a harder task than choosing among four sentences."

9. **minor — The rebuttal of "prior studies have often relied on manual pauses" leaves out a supporting case in the target's own citations.**
   Text at fault: "yet its own references decode continuous EMG speech [5], including ..."
   Evidence: Wadkins 2019 (target ref. [26], in the M06 population) describes one of its two systems as "one that requires pauses between words". The rebuttal still holds on balance (Schultz 2010, Meltzner 2018, Wadkins' own CTC system).
   Fix: Add "one of the two AlterEgo systems the paper cites did require pauses" before the counter-evidence, or say "most of its own references".

10. **minor — M02 and M06 judge the same design differently.**
    Text at fault: M02 has "Window labels from assumed even word spacing" with verdict standard, while M06 is "behind" for the same labelling.
    Evidence: The position-based labels are the M06 design. Under M02 the supervision is ordinary sentence transcripts.
    Fix: M02 choice: "Sentence transcripts (alignment under M06)", kept as standard. Or move the spacing note to M06 only.

11. **minor — Reference [9] has a journal version.**
    Text at fault: "Sato, M., ... 'Delineating neural contributions to electroencephalogram-based speech decoding.' *bioRxiv*, 2024. doi:10.1101/2024.05.09.591996".
    Evidence: Crossref lists the same title in *Journal of Neural Engineering*, 2026, doi:10.1088/1741-2552/aeb68d.
    Fix: Cite the journal version and keep the bioRxiv DOI as the first-public date (2024-05, still prior).

Verified without findings: every number in the body against Table 2 and the text (95.25, 93.33, 93.30, 73.41, 52.16, 87.83, 91.24, 1,500/400, 10 words, 70/30 split). The arithmetic marked as own calculation is correct: 1.92 points; about 2.3 of 120 test sentences; 19.92 and 35.67 points; 25% chance; 33/4 ≈ 8. All quotes appear verbatim at the cited sections. The authors' future-work caveat is credited to them (Sec. 5). All 10 DOIs and the arXiv id resolve to the stated titles, venues and years (Meltzner 2018, not the target's "2019"). The body is English only, with no pipeline words before the Appendix, and is 6,752 characters. The cut-off "before 2025-04" is a slight rounding of 2025-04-05 and changes no label.

Count: 11 findings (1 major, 10 minor).
