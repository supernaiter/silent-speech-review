Evaluator: a language model separate from the writer

Target: doi-10.1038-s42003-019-0707-9 (Heelan et al., Communications Biology 2019; bioRxiv 10.1101/614248 v1 posted 2019-04-20, which I checked against the bioRxiv API). I checked the review against the target text (PMC version in the wiki), Pasley 2012, Akbari 2019, Li 2024, the Smith 2013 abstract quoted in the notes, Mesgarani et al. 2009 (PMC2804432, read at the speech-reconstruction passages), Crossref and arXiv. check_review.py gives 0 FAIL, 1 WARN (read budget), body 6,937 characters.

## Findings

1. **major. The standing prior and the M05 count leave out an earlier spike-based reconstruction of heard speech.**
   Text at fault: "all 5 earlier heard-speech reconstructions decoded human intracranial field potentials" (Verdict, M05 usual approach); "intracortical spiking 0 of 5, non-human 0 of 5" (Appendix M05); "Intelligible reconstructions from all three arrays here (Fig. 6) are a capability no earlier system showed"; the M05 audit decides "exclude: not a heard-speech decoder study in the stated sense" for Mesgarani et al. 2009; standing.prior_best is Pasley r 0.28.
   Evidence: Mesgarani, David, Fritz and Shamma 2009 (J Neurophysiol 102:3329, [9] in the review) "reconstructed the spectrograms of speech from the responses of 250 AI neurons" in awake ferrets. The stimuli were TIMIT continuous speech, single units were spike-sorted from tungsten microelectrodes, and a linear decoder reached a mean spectrogram correlation of 0.75 over 30 sentences with the optimal prior, against 0.45 with a flat prior. By the review's own inclusion rule ("heard speech ... from neural recordings of any kind and species"), this study belongs in the population. It is spike-based and non-human, and its correlation measure is the same kind of measure the target uses. The review cites it only as "neurons in mammalian primary auditory cortex" and leaves it out of the count, and the M05 audit's exclusion reason is wrong.
   Fix: Add Mesgarani 2009 to the population. That gives 6 prior studies, with intracortical spiking 1 of 6 and non-human 1 of 6, and the M06 and M12 denominators change to match. As far as the text shows, the 2009 speech filters were fit on responses to the same sentences, so record its M12 design as not held out or not stated. Narrow the first-of-its-kind claim to "first in a primate, and first from simultaneously recorded multiunit arrays" (state the second part only if you have checked it; the 2009 page does not say whether its neurons were recorded together). Rewrite the M05 sentence "a capability no earlier system showed" to name the ferret precedent, which has no intelligibility test. Make prior_best the nearest spike-based result: ferret A1 single units, r 0.75 on 30 TIMIT sentences, linear decoder, test sentences apparently not held out. Keep Pasley as the human ECoG comparison. M05 can stay "ahead" only as a primate and secondary-cortex first demonstration, and the text should say so.

2. **major. The r 0.79 / ESTOI 0.54 against Pasley r 0.28 contrast is framed as "scored the same way". The scoring differs.**
   Text at fault: "against a mean correlation of 0.28 (0.43 with dense grids) for the earlier human ECoG reconstruction scored the same way on out-of-sample words [2]".
   Evidence: Pasley's 0.28 is averaged "over all participants and stimulus sets (including different word sets and continuous sentences from different speakers)". It is scored on a different auditory-spectrogram representation, with leave-one-out out-of-sample words. The target uses Pearson correlation averaged over 128 mel bands at 40 ms bins, on the same 5 tokens seen in training. Only the type of statistic is shared. verdict.json's basis field correctly says "conditions not matched", but the Verdict line contradicts it.
   Fix: Replace "scored the same way on out-of-sample words" with "on a related spectrogram-correlation measure, over out-of-sample words and sentences in 15 patients (conditions not matched)". Also give the ferret spike result from finding 1 as the closer reference point.

3. **minor. The standing uses version-of-record numbers, and the first public version is unchecked.**
   Text at fault: the dating line in the Appendix and verdict.standing ("test correlation 0.79 and ESTOI 0.54"). verification_status records that the bioRxiv version "was not obtainable".
   Evidence: bioRxiv v1 (2019-04-20) has a different title ("Decoding Complex Sounds Using Broadband Population Recordings..."). Its abstract makes the same headline claim, but its numbers are unchecked: the full text is behind a bot check. The rules ask for first-public numbers when the standing is set at first public.
   Fix: Get v1 from a legal mirror (for example the bioRxiv full-text XML through Europe PMC's preprint records) and confirm 0.79/0.54. Otherwise say in the standing that the values come from the version of record.

4. **minor. The M12 sentence marked as own arithmetic is an inference, not arithmetic.**
   Text at fault: "With one fixed waveform per word, a decoder that only identifies which of five words played, and when, can output a near-perfect spectrogram<!--calc-->."
   Evidence: There is no calculation. This is a reasoned upper-bound argument, and as written it reads as an established fact.
   Fix: Write "could in principle output ... (our inference)" and drop the calc marker, or add the arithmetic (for example the correlation that a template lookup with ideal timing would reach).

5. **minor. "today" and the state-of-the-art cells call Li 2024's split "unseen sentences" without support.**
   Text at fault: "on unseen sentences, reaches ESTOI 0.377 and 71.6% word recognition" (Verdict, M05, M06, M12 cells).
   Evidence: Li et al. split "70%, 20%, and 10% of the recorded neural activities" into training, validation and test, from TIMIT listening sessions. I found no sentence saying the test sentences were absent from training. The numbers themselves are correct (0.377±0.013 ESTOI; "recognized 71.6% of all the words").
   Fix: Write "on a held-out 10% of recordings (TIMIT sentences)" unless a passage in Li et al. states that the test sentences are disjoint. Also say what set "best heard-speech reconstruction today" is the best in: the 2019-2026 heard-speech ECoG decoders in this review's population.

6. **minor. The state-of-the-art cells for M05, M06 and M12 cite a result under a different condition.**
   Text at fault: table cells "[3] (2024): ECoG, ESTOI 0.377", "[3] (2024): 71.6% words recognized", "[3] (2024): 71.6%, unseen sentences".
   Evidence: The format reserves these cells for the same task and condition. Li 2024 is human ECoG on sentences, not spike-based reconstruction of a small word set. The M05 cell is also used for the signal slot, but Li's figure measures system output, not the recording.
   Fix: Use "–" in M05 (no later spike-based heard-speech reconstruction). In M06 and M12, keep [3] only if the cell names the conditions (ECoG, sentences, listener transcription); otherwise use "–".

7. **minor. The inclusion rule and the population are inconsistent about attention decoders.**
   Text at fault: the rule excludes "talker-selection attention decoders", but Mesgarani and Chang 2012 ([7], an attended-speaker study) is counted as a prior, and Han et al. 2019 (the audit note says "spectrogram reconstruction for attention decoding") is listed as concurrent.
   Evidence: Both studies reconstruct spectrograms as part of attention decoding. The rule as worded would exclude both, or neither.
   Fix: Reword the rule to "attention decoders that do not reconstruct a spectrogram are excluded", or drop both studies consistently. Han et al. 2019 also needs a reference entry with its DOI, since it is named in the Appendix.

8. **major. The Yang et al. 2015 DOI points to a different paper.**
   Text at fault: reference 5, "doi:10.21437/Interspeech.2015-478", in the .md, .bib and .json.
   Evidence: Crossref resolves 10.21437/Interspeech.2015-478 to "Modeling phonetic context with non-random forests for speech recognition". The correct DOI for "Speech reconstruction from human auditory cortex with deep neural networks" is 10.21437/interspeech.2015-294. The other eight DOIs and arXiv:1708.00909 match their titles, venues and years.
   Fix: Change the DOI to 10.21437/Interspeech.2015-294 in all three files.

9. **minor. The 17-word figure is attributed to training words only.**
   Text at fault: "a 17-word model scores 0.90 on its training words but 0.88, 0.65 and 0.56 on three unseen words (Table 2)".
   Evidence: Table 2 labels 0.90 "Mean validation correlation (all 20 words)". The Results text says "successfully reconstructed the 17 training words (MVC of 0.90)", and the mean training correlation is 0.98. The two passages disagree with each other.
   Fix: Write "0.90 mean validation correlation (Table 2: all 20 words; Results: the 17 training words)". Also note that the three unseen words were single presentations.

10. **minor. M13 "Chronic wireless implant" overstates the device.**
    Text at fault: the M13 cell "Chronic wireless implant".
    Evidence: The arrays are chronic 96-channel MEAs. Signals "were streamed wirelessly ... using a CerePlex W wireless recording device", which is a head-mounted transmitter. The fully implantable wireless device in ref. 27 is cited as background, not as the device used.
    Fix: Write "Chronic 96-channel arrays, wireless headstage".

11. **minor. Process notes in the JSON.**
    Text at fault: verification_status.open_items: "The bioRxiv version (2019-04) was not obtainable ... The collection folder doi-10.1152-jn.91128.2008 holds a different article (Nourski et al. 2009), so it is not linked."
    Evidence: The writer lessons ban process notes and the word "folders" in JSON values. The wiki-folder mismatch is pipeline information.
    Fix: Reduce it to the reader-facing items: "Standing values are from the version of record; Mesgarani et al. 2009 is characterised from its published text." (Update the second clause after finding 1 is fixed.) Report the wiki mismatch separately, outside the published JSON.

## Points checked and found correct

- M12 "behind": the rule is met (5 earlier comparable studies, with the best one, Akbari et al. 2019, read). Every word is replayed 40–60 times, and the split is a sequential 80/10/10 over trials, so the test tokens are training tokens. The "undoes the Discussion's claim" link is justified, because the Discussion claims "higher mean Pearson correlation and ESTOI values" than human ECoG. With Mesgarani 2009 added, the denominator becomes 6, and the verdict still holds.
- The Smith 2013 wording "did not deviate >15% from chance" in parabelt matches its abstract. "Barely above chance" is a fair paraphrase.
- The target's numbers match its text: validation 0.88 / test 0.79 correlation, validation 0.59 / test 0.54 ESTOI; Kalman 0.57, Wiener 0.60, GRU 0.85, LSTM 0.88; macaque call 0.88→0.95 and ESTOI 0.59→0.56; 12,779 models; 3 arrays in 2 animals; no significant LSTM–GRU difference.
- Akbari's "67% higher than the baseline" matches its text.
- The dating window (prior before 2018-10-20) is correct for the 2019-04-20 first-public date. Akbari's bioRxiv (2018-06) correctly counts as prior.
- English only. No banned wording in the body. The `short` field has no slot codes and is under 200 characters.

Count: 11 findings (3 major, 8 minor).
