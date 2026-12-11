Evaluator: a language model separate from the writer

# Evaluation: toward-a-silent-speech-interface-based-on-unspoken-speech

Target: wiki doi-10.5220-0003769603700373 (source/bios_text.txt, SciTePress PDF, the published BIOSIGNALS 2012 version, pp. 370-373; version check passes). Comparators checked: Porbadnigk et al. 2009 full PDF (work-aux porb.pdf, all pages, incl. Table 1), BCI Competition 2020 review (pmc-9354666-bcicomp), Adedotun 2026 (emsi-15979-lightweight), Alsaleh 2019 thesis (oa-W2975100131, Ch. 3.5.1), Moctezuma and Molinas 2018 (arxiv-1809.06697). Fig. 2 bars were re-read from the PDF image: Bagging-RF mean 40.4%, RF mean 32.9% (the reviewer's reading, close to the review's "about 40%" and "about 7 points"). Exact binomial threshold for n = 165, p = 0.2, one-sided 5%: 43/165 = 26.1% (confirmed). All DOIs of refs 2, 3, 5, 6, 7, 9, 10, 11 match their titles, venues and years on Crossref; ref 4 arXiv id matches its title.

## Findings

1. **Major. Wrong subject count and wrong figure for the standing anchor.**
   Text: "sat below the 45.50% Porbadnigk et al. reported for five imagined words in 21 subjects under block presentation" (Verdict; same in verdict.json `prior_best` "45.50% for five words, 21 subjects" and `basis` "the same subject number as Porbadnigk et al.").
   Evidence: Porbadnigk et al. 2009, Table 1 (p. 378): 21 subjects is the whole study across all orders; block presentation had 7 subjects / 11 sessions (Blocks, 45.95%) and 11 subjects / 11 sessions (BlocksReordered, 45.05%); "Rblocks includes both alphabetical and reordered blocks and had a value of 45.50%" (Sec. 3.1). The target itself compares against "45.95% for five words" from "EEG signals from seven subjects" (Sec. 1, Sec. 3.2), i.e. the Blocks row only. The error comes from reading the deciding prior at the abstract only (Appendix: "[[2]] (abstract)") although the full PDF is in the work-aux folder.
   Fix: "the 45.50% Porbadnigk et al. reported for five imagined words under block presentation (22 block sessions; 45.95% for the 7 subjects with alphabetical blocks, the figure the target quotes)"; delete "same subject number" from `basis`; mark [2] as read in full and add its `read_fulltext` entry with the Table 1 passage.

2. **Major. "Below the best" needs its basis stated; as written it compares against an acknowledged artefact while hiding that the target's own data were likely recorded the same way.**
   Text: "sat below the 45.50% ... a figure that fell to chance with interleaved words" and `basis`: "their block-order figure ... does not survive interleaved order, and the target does not state its order"; Verdict also: "the presentation order that decided Porbadnigk et al.'s result is not stated".
   Evidence: the review itself quotes the later description of this corpus, "the trials for each word were recorded in blocks, with 33 trials for each word" [8] (Alsaleh 2019, Ch. 3.5.1, describing the extended corpus of the same group). If the target is block-recorded, block-vs-block (about 40% vs 45.50%) is the matched comparison and "below the best" stands, but both figures are then open to the temporal artefact Porbadnigk et al. demonstrated; if the target were interleaved, the matched prior is chance (19.48% random, 18.09% sequential, Table 1) and the target would be above it. The protocols also differ (HMM with 20-round leave-one-per-word-out vs 10-fold CV; 16 wired channels vs 4 headset channels), so a 5-point gap is not a like-for-like deficit. The target's own claim that its results are "relatively comparable to state of the art similar works, like those reported in (Porbadnigk, 2008) ... 45.95% for five words" (Sec. 3.2) is not credited.
   Fix: state the condition in the first Verdict sentence and `basis`, e.g. "below the 45.50% Porbadnigk et al. obtained with block presentation [2], the order a later description gives for this corpus [8]; their interleaved orders gave chance, so neither block figure isolates imagery"; credit the authors' own "relatively comparable" claim (Sec. 3.2). Consider making block order, not the click window, the strongest confound, since it has direct field evidence ([2]) and corpus-specific evidence ([8]); keep the click window as the second.

3. **Major. The "today" anchor misses a matched later result on the same corpus.**
   Text: "today five imagined words or phrases reach 82.6% on held-out trials with randomised cues [[3]]" (Verdict, `today`).
   Evidence: the review's own ref [8] (Alsaleh 2019, Ch. 3.5.1, same passage as the 70% it cites) reports, on this group's five-Spanish-word Emotiv corpus, "The average accuracy using the original EEG signals was 58.41%, while the rates for the sonified and textified EEG signals were 63.82% and 83.34%" (González-Castañeda et al. 2017, Biomedical Signal Processing and Control), and 70% with all 14 channels (Torres-García et al. 2016). Same words, same headset, same recording order: closer to the target's task and data than a 64-channel BrainAmp dataset with different words.
   Fix: make the same-corpus figure the primary `today` (83.34%, textified EEG, 14 channels, González-Castañeda et al. 2017, via [8] or add the paper as a reference), and keep 82.6% as the best on a different, randomised-cue dataset. Name the evaluation protocol of the 2017 result if it can be checked; if it cannot, give the 70% (14 channels) as the conservative same-corpus value.

4. **Major. The 82.6% comparison omits a protocol feature that matters for the review's own argument.**
   Text: "82.6% on held-out trials with randomised cues [[3]]" (Verdict), "randomised cues" in `today` and the M05/M06 state-of-the-art lines.
   Evidence: BCI Competition 2020 Track 3 (pmc-9354666-bcicomp, Sec. 2.3.3): "Four cross mark (0.8–1.2 s) and imagined speech (2 s) phases were sequentially performed per random cue": each random cue is followed by four consecutive imagery trials of the same word, all from one session, 64 channels. These are short blocks of four, the condition Porbadnigk's shortBlocks probed. 82.6% is also the first-place entry only ("a classification accuracy of 82.6% represented the best performance", Sec. 2.3.5).
   Fix: "82.6% for the best competition entry on held-out trials, random cue order with four consecutive repetitions per cue, 15 subjects, 64 channels [3]".

5. **Major. The consumer-headset state of the art is not the same task.**
   Text: "on a consumer headset, 98.10% for five imagined commands with a 14-channel Emotiv Epoc X (2026) [[7]]" (M05 State of the art, table cell, `today`).
   Evidence: Adedotun 2026 (emsi-15979-lightweight): five classes are "four actions and a neutral state" (Sec. 1, item 5); for each command "participants are instructed to engage in motor imagery by vividly visualizing the sensation and muscular tension associated with performing the target action" (Sec. 2.5); the 2,132 rows are "temporal segment[s] or epoch[s]" (Sec. 2.3) from 15 × 5 × 10 trials, randomly split 80/20, so segments of one trial can sit in both train and test. This is motor-imagery-style command decoding with a rest class and a segment-level split, not five-word imagined speech.
   Fix: replace the cell with "–" or with a five-word imagined-speech result on a consumer headset (the same-corpus 70% / 83.34% of finding 3 qualifies); drop 98.10% from `today` or describe it exactly ("four imagined movement commands plus rest, segment-level random split").

6. **Major. "Ahead" for M05 does not meet the stated rule as written.**
   Text: "Verdict: ahead, by design: imagined words separate above chance on group average with a headset a user could own (Appendix)"; Appendix "consumer or wireless headset 0 of 7, unclassified 4".
   Evidence: rule (a) requires that none of the N earlier studies has the design and that the deciding priors were read in full. Four of seven priors are unclassified, so "0 of 7" overstates what was checked (it is 0 of 3 classified); one deciding prior ([2]) was read at the abstract only. The justification also leans on a result the review itself calls unsupported ("that it reflects imagined pronunciation is unsupported", Verdict last sentence), an internal contradiction. The four unclassified priors are very likely classifiable from public descriptions (evaluator's recollection, to be verified against each abstract): D'Zmura et al. 2009 and Brigham and Kumar 2010 come from or reuse the D'Zmura laboratory's 128-channel Geodesic recordings (the setup of Deng 2010 [6]); Wester 2006 is the Karlsruhe cap setup that Porbadnigk et al. 2009 continue; DaSalla et al. 2009 used a laboratory amplifier. No counterexample (an imagined-speech decoder on Emotiv, NeuroSky or similar before 2011-08) was found in the collection's pre-2013 records or in a Crossref search of the group's own earlier output, so the verdict likely survives once evidence is in place.
   Fix: classify the four from their abstracts or the cited descriptions (or keep them unclassified and write "0 of 3 classified, 4 unclassified" everywhere); read [2] in full; reword the justification to the design alone: "ahead, by design: the first imagined-word decoder recorded on a consumer wireless headset; whether the headset captures imagery is untested (no amplifier or 14-channel comparison)".

7. **Minor. The figure reading is not marked as the reviewer's.**
   Text: "a mean of about 40% for bagged random forests over 21 subjects ... (Fig. 2)" and `paper` "about 40% mean Bagging-RF accuracy".
   Evidence: the paper reports no mean; the value is the reviewer's average of 21 bar heights (re-read here: 40.4%). The `<!--calc-->` sits at the end of a sentence that also carries the 82.6% figure, so the reader cannot tell which part is computed.
   Fix: "a mean of about 40% read from the bars of Fig. 2<!--calc-->" with the marker inside that clause.

8. **Minor. Binomial finding overstates the contradiction.**
   Text: "so 'for all subjects both RF and Bagging-RF are kept above chance' does not hold<!--calc-->".
   Evidence: against the authors' stated criterion (nominal 20%, Sec. 3.2) the sentence does hold: RF for S20 (about 22%) and Bagging-RF for S15 (about 24%) are above 20%. They fail only a significance criterion the authors did not use. Arithmetic is right (26.1%; fewer instances after the 256-sample cut only raise the threshold). RF for S13 and S19 sit at about 26%, at the threshold.
   Fix: "so RF for S20 and Bagging-RF for S15 are not significantly above chance, although the paper counts them as above chance (Sec. 3.2)<!--calc-->".

9. **Minor. Inferences worded as facts in the click/duration confound.**
   Text: "bounded by the subject's mouse clicks ... so clicks and word duration enter every feature vector"; "so padding encodes each word's duration"; "Bagging-RF ranks it first by F-measure".
   Evidence: Sec. 2.1 says only "a mouse is used to send markers ... to delimit the start and end of imagining"; who clicks is not stated. Duration leakage through zero-padding is a plausible mechanism, not shown. RF ranks "seleccionar" third (Sec. 3.2), which weakens the syllable-count argument and is omitted.
   Fix: "bounded by mouse markers (Sec. 2.1), apparently placed by the subject, ... so window length can enter the features"; add "RF ranks it third".

10. **Minor. "The group's later corpus" is attributed to a paper from another group.**
   Text: "and the group's later 27-subject corpus kept the design [[4]]".
   Evidence: Moctezuma and Molinas 2018 are at NTNU (Trondheim); they reuse the extended INAOE corpus.
   Fix: "the corpus, later extended to 27 subjects on the same headset, was reused by others [4] [8]".

11. **Minor. Body length over the cap.**
   Text: the section from "## Verdict" to the line before "## Appendix" is 7,088 characters by my count (cap 7,000).
   Fix: trim; the fixes above can replace longer sentences (e.g. shorten the M06 band-residue sentence).

12. **Minor. Population completeness for M05/M06 not bounded by synonyms or same-group search.**
   Text: Appendix "Known-item recall 0.33 ... 167 unique studies ... 1 prior".
   Evidence: the keyword population found 1 of 7 priors; the rest came from the target's references. Earlier Karlsruhe work cited by Porbadnigk et al. 2009 (Calliess 2006 thesis, a distinct design study of block order) is missing from the prior list, and no search for this group's own earlier papers is recorded.
   Fix: add Calliess 2006 (as reported in Porbadnigk et al. 2009; classify its hardware from that account) and record the same-group search (none found before 2012-02).

13. **Minor. Remaining checks passed.** English only; no banned phrases found before the Appendix ("ledger", "wiki", "slot-filled", "pattern match", "single run", "not read", "inherited" absent); `short` has no slot codes; no M12 section; labels prior/[later] correct (target first public 2012-02; refs 3, 4, 7, 8 later; 2, 5, 6, 9, 10, 11 prior); the 560 vs 540 feature inconsistency, S1–S3 reuse for classifier choice, and the Sec. 3.2/Sec. 4 F-measure contradiction are correct against the paper. No action.

Count: 12 findings (6 major, 6 minor), plus one note of passed checks.
