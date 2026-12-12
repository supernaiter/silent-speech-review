Evaluator: a language model separate from the writer

# Evaluation: medium-vocabulary-continuous-audio-visual-speech-recognition (isca-wiggers02_icslp)

Sources checked: target source text (ICSLP 2002, doi 10.21437/ICSLP.2002-433, matches the DOI line in the text), Wojdeł 2003 thesis (oa-W1607796654, Sec. 7.3), Potamianos et al. Eurospeech 2001 (isca-potamianos01_eurospeech), Heckmann et al. AVSP 2001 (isca-heckmann01_avsp), JHU 2000 workshop report (oa-W3099202502), the concurrent corpus paper (isca-wojdel02_icslp), Chitu and Rothkrantz (doi-10.5772-36466), population.json in the aux dir, slots.json, extra.json, verdict.json. DOIs checked against Crossref.

## Points the caller asked about

- **"No shared measure"**: fair. The concurrent corpus paper (isca-wojdel02_icslp) reports no recognition result; the thesis repeats Tables 2 and 4 exactly (Tables 7.3 and 7.4: 84.43/79.41, 85.92/82.09); the later Delft work by Chitu and Rothkrantz uses a new corpus (NDUTAVSC), not this one. No other result on this corpus was found.
- **IBM comparison**: quoted correctly. Potamianos et al. 2001: "from 12.4% audio-only to a 11.3% audio-visual WER", "degrades to 13.3%, when concatenative feature fusion is employed", 19.5 dB SNR office audio, 10,400-word vocabulary, speaker-independent. Eurospeech 2001-09 against ICSLP 2002-09 is 12 months: prior is right.
- **Clean loss and 5 dB gain**: correct. Table 4 best row 85.92 / 82.09 against Table 1 audio 84.24 / 83.82. §6: "At a signal to noise ratio of 5 dB the difference is 12%"; reading this as 12 points of word recognition fits Fig. 1, whose axis is word recognition (%).
- **M06 counts**: population.json gives task_scale 27 small / 3 large / 8 unclassified and visual_units 3 viseme / 24 other / 11 unclassified of 38; the text's "3 of 30" and "3 of 27" match. "Standard" is defensible (the viseme-unit lip stream has 3 earlier designs, so rule (a) for `ahead` fails), but the stated reason is wrong (finding 3) and a near counterexample is missing (finding 4).
- **M03 "behind"**: counts match (15 automatic or trained, 5 manual, 4 none or fixed, 6 not stated, 8 unclassified; 15 of 24). Heckmann 2001 has been read, and the quote "averaged over the whole test set" is exact. The rule (at least 3 earlier works with the best one read) is met and stated. The authors' concession in §7 ("set in an ad hoc manner depending on outside knowledge of the noise levels") is quoted exactly and credited to them.
- **linkedin.txt**: there is none in the work dir or the aux dir. That is correct: this is an ICSLP paper with no arXiv version.

## Findings

1. **major. Verdict, last sentence: "Under noise the gain is real and small: 12 points of word recognition at 5 dB (§6), an average effective noise reduction of 1.4 dB below 8 dB in the later thesis [2], against about 6 dB for IBM's fusion on its own corpus [3]."**
   Evidence: IBM's "approximately 6 dB" is the matched-training figure. Its HMMs were retrained at each SNR, the gain is measured against the audio-only WER at 10 dB, and the noise is speech babble. For HMMs trained at 19.5 dB and tested in noise (mismatched), IBM reports "about 4 dB for HiLDA and 4.5 dB for concatenative". The thesis figure is a different measure (perceptual noise reduction averaged over SNRs below 8 dB, white noise). The thesis also gives 2.5 dB for the consonant-weight system ("more than 1dB better than the noise reduction of the fixed weight system"). The review itself asks whether the noisy-condition systems were trained on clean audio only, which makes the mismatched IBM figure the closer anchor. Calling a 12-point gain "small" rests on this unmatched pair, and the word conflicts with the authors' "up to 16%".
   Fix: state the conditions on both sides, for example: "...1.4 dB (2.5 dB with the noise-dependent consonant weights) in the later thesis [2]; IBM reports about 4 dB for clean-trained HiLDA models on babble noise, measured differently [3]". Drop "small", or rest it on a matched argument.

2. **minor. Claims section: "its accuracy is 80.28% against 83.82% (Tables 1 and 4). Only words recognized rise, 84.24% to 85.92%."**
   Evidence: the bullet is about equal weights (audio weight 1.0). In Table 4 that row's word recognition is 85.56%; 85.92% belongs to audio weight 1.1.
   Fix: "Only words recognized rise, 84.24% to 85.56%."

3. **minor. M06: "Verdict: standard. Both halves exist earlier, and the combination does not beat audio alone in clean accuracy."** Same reasoning in the slot note.
   Evidence: the rules say to judge the protocol, not results. The combination does beat audio alone in noise (§6, Fig. 1), so the second clause is both off-rule and one-sided. The section also says "a combination that none of the 27 earlier recognizers with known units has", which reads as an `ahead` (a) case unless the review explains why vocabulary scale is not part of the decoder design.
   Fix: rest `standard` on the three earlier viseme-unit designs [5][6][7]. Say that task scale is a property of the task, not of the decoder, so the 0-of-27 combination does not make the design new. Delete the clean-accuracy clause from the verdict reason (it can stay as a finding elsewhere).

4. **minor. M06: "large-vocabulary systems keep phone units [8]"**
   Evidence: the JHU 2000 report [8] (Sec. 5.5.2, Table 5.5) combines "43 phonemic-acoustic + 13 visemic weights" in discriminative model combination on the 10,400-word task, and it clusters visual triphone states with 13 viseme-based context questions (Sec. 4.1). The design differs (N-best rescoring and clustering questions, not a viseme-tied stream inside the decoder), but it is the closest large-vocabulary precedent for viseme-level treatment of the lip stream. The review mentions it only in the reference annotation.
   Fix: "large-vocabulary systems keep phone units for the lips, with viseme-level stream weights only in N-best rescoring [8]".

5. **minor. M06 and M03 "State of the art" lines: "at publication (2001), ..."**
   Evidence: the target was published in 2002-09. "At publication (2001)" reads as if the target dates from 2001.
   Fix: "at the target's publication, the best earlier result (2001) ...".

6. **minor. Claims section: "§1 frames earlier work as isolated words or digits"**
   Evidence: §1 says "But most results presented so far are limited to isolated word recognition or recognition of simple utterances like strings of digits", and it cites the JHU report as ref. 1. The authors hedge with "most".
   Fix: "§1 says 'most results presented so far are limited to isolated word recognition' or digits, yet its own ref. 1 [8] and [3] ran 10,400-word continuous recognition earlier, and the paper makes no comparison with them."

7. **minor. Population: Verma et al. 1999 (target ref. 2) is left unclassified for task scale. IBM ICASSP 2001 large-vocabulary audio-visual papers are absent.**
   Evidence: the target's own citation names it "Late integration in audio-visual continuous speech recognition" (IBM, ASRU 1999), and the JHU report describes the IBM large-vocabulary setting. The IBM ICASSP 2001 papers (hierarchical discriminant features, asynchronous stream modelling, weighting schemes by Glotin et al.) are prior large-vocabulary recognizers and are not in the population. Adding them would raise the large-vocabulary count (3 of 30) and the automatic-weight count (15 of 24). Neither change alters a verdict.
   Fix: label Verma 1999 as large-vocabulary continuous from the citing description. Either add the ICASSP 2001 IBM papers as known studies with no source text, or state in the Appendix that they are excluded from the count.

8. **minor. Table M06 "Usual approach (count)": "Below 1,000-word continuous recognition, among 30 earlier with known task (27)"**
   Evidence: M06 is the decoding slot. The design attribute is the unit of the lip stream (24 of 27 use audio units or whole words); task scale belongs to the task.
   Fix: make the table cell the units count ("Lip stream in audio units or whole words, among 27 with known units (24)"), with matched=24 and n=27, and keep task scale in the prose.

9. **minor. extra.json verification_status.open_items: "Verma et al. 1999 (target ref. 2) has no source text in the collection; ...", and "Fig. 1 values ... are not used."**
   Evidence: these are process notes in JSON, which writer_lessons.txt bans.
   Fix: remove them, or rephrase them as paper-side gaps.

No other number, quote or citation problems were found. The quotes "on the test set" (§5.2), "Improvements up to 16%" (§7) and "pure chance" (thesis §7.3.1) are exact. The arithmetic is correct: 2.68 (82.09 − 79.41), 0.42 and 3.83, with the last carrying <!--calc-->. The body before the Appendix is 6,834 characters. There is no pipeline vocabulary before the Appendix, and `short` has no slot codes. The DOIs 10.21437/ICSLP.2002-433, 10.21437/Eurospeech.2001-294 and 10.21437/ICSLP.1994-139 resolve to the right titles and venues.

Count: 9 findings (1 major, 8 minor).
