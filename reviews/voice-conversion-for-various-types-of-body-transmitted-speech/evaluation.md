Evaluator: a language model separate from the writer

# Evaluation: Voice Conversion for Various Types of Body Transmitted Speech (Toda et al., ICASSP 2009)

Checked against: the target source text in papers/doi-10.1109-icassp.2009.4960405/source/text.txt; the read priors Vu et al. 2007 (isca-tat07_interspeech, sc_text.txt) and Rama Murty et al. 2008; the quoted passages of Medabalimi 2010, Turan 2013, Nakagiri 2006 and Joubaud 2025; Crossref records for every DOI; the ISCA Archive page of Tamiya and Shimamura 2004; web searches for earlier soft-voice and body-conducted conversion.

Verified without fault:
- Authors. Crossref for 10.1109/ICASSP.2009.4960405 gives Tomoki Toda, Keigo Nakamura, Hidehiko Sekimoto, Kiyohiro Shikano, pp. 3601-3604, ICASSP 2009, matching the paper's first page. The writer is right; the collection's manifest (Toda, Nakagiri, Shikano) is wrong.
- DOIs of refs [2]-[9] match their titles, authors, pages and years in Crossref (ISCA page for [8]; the ISCA author list, with Kashioka, is used in place of the target's citation, which gives Saruwatari).
- Labels: Rama Murty et al. (Interspeech, Sept 2008) is 7 months before April 2009 and so a prior; Anand et al. (Sept 2009) is [concurrent]; Medabalimi 2010, Turan 2013 and Joubaud 2025 are [later].
- Quotes checked in the sources: "was only applied for unvoiced speech" (Vu 2007 Sec. 1), "limited by the methods used to generate the excitation signal" (Medabalimi 2010 abstract), "roughly 20 % on average", "below fair (<40)", 21 listeners (Joubaud 2025 Secs. 3.1-3.2), "avoid the F0 estimation" (Nakagiri 2006), "one of main factors" (target Sec. 5.2), 8 kHz, 64/4 mixtures, ±4 frames and tuning on the evaluation set (target Sec. 5.1), "very significant improvements" (Sec. 6). The target cites neither Vu 2007 nor Rama Murty 2008; its only cited enhancement work is the air-and-bone method of Subramanya et al.
- Arithmetic: 3.70-2.40 = 1.30 and 1.30/2.40 = 54%; 1.30/1.80 = 72%; 3.15-2.05 = 1.10 and 1.10/2.05 = 54%; 3.65-3.15 = 0.50. All correct and marked <!--calc-->.
- 8 kHz claim: correct. At 8 kHz sampling nothing lies above 4 kHz, so the bands 4-6 and 6-8 kHz (Sec. 5.1) cannot be measured; one of the two statements must be wrong. The question to the authors is well placed.
- M04 counterexample hunt: no converter of soft (low-effort) voiced speech before April 2009 was found. The nearest items are all excluded for a stated reason: Jou et al. 2004, soft whisper with a throat microphone (a recognizer, and unvoiced); Tran et al. 2008, NAM-captured whisper-to-speech (whisper input); Nakagiri et al. 2006, NAM and body-transmitted whisper to whisper; Toda and Shikano 2005, NAM to speech; Nakamura et al. 2006, artificial speech. Normal-to-Lombard style conversion takes normal-level input. The `ahead` (first demonstration) holds.

## Findings

1. **Major. The prior population of body-to-air converters of voiced speech is not 2. The review also contradicts itself on this.**
   Text at fault: "shared no measure with the two earlier converters of body-conducted voiced speech" (Verdict and verdict.json `standing.basis`); "Both earlier converters of body-conducted voiced speech learned a frame-wise mapping ... (2 of 2; Appendix)" (M06); "Prior population: 2 converters ... (2 of 2, confirmed)" (Appendix, M06 and M04); table cells "of 2 prior converters (2)" for M04 and M06; extra.json `setting` "prior before 2008-10: 2 unique studies".
   Evidence: Vu et al. 2007 [2], which the review read in full, cites three earlier restorers of bone-conducted voiced speech in its introduction and reference list:
   - Tamiya and Shimamura, "Reconstruction filter design for bone-conducted speech", ICSLP/Interspeech 2004, pp. 1085-1088, doi:10.21437/Interspeech.2004-378. This is an inverse or reconstruction filter (cross-spectrum and long-term Fourier methods).
   - Vu (Thang) et al., "A study on restoration of bone-conducted speech with MTF-based and LP-based models", J. Signal Processing 10(6), 407-417, 2006.
   - Vu (Thang) et al., "A study on an LP-based model for restoring bone-conducted speech", ICCE 2006, 294-299.

   Shimamura and Tamiya (MWSCAS 2005) also designed a linear-phase reconstruction filter from paired bone and normal speech. In addition, the review names a third prior itself, Shahina and Yegnanarayana 2007 [5], yet still writes "2 of 2". The earlier set is therefore at least 6 to 7 converters, and the usual approach is split: fixed or long-term reconstruction and equalization filters (Tamiya 2004, Shimamura 2005, Vu 2006) against learned frame-wise mappings (Shahina 2007, Vu 2007, Rama Murty 2008).
   Fix: Restate the prior population with these works, labelled as named in Vu et al. 2007 and Rama Murty et al. 2008. Change "the two earlier converters" to "earlier converters" in the Verdict and in `standing.basis`. Restate the usual approach as split between fixed reconstruction filters and learned mappings, with the counts. Change "the paper cites neither" to "the paper cites none of them". Use the same denominator in the table, the Appendix and extra.json. The verdicts do not change: M06 stays `standard`, and M04 stays `ahead` because every one of these works takes normal-level voiced input. The "no fixed equalizer is run" criticism becomes stronger and can cite Tamiya 2004.

2. **Minor. The M04 denominator leaves out the group's own earlier converters, although the topic is the input speaking style.**
   Text at fault: "Prior population: 2 converters, both normal-level input (2 of 2, confirmed)" (Appendix, M04); "none of the 2 earlier converters" (M04).
   Evidence: The M04 rule reuses the M06 population, which excludes murmur, whisper and artificial-source input. For a topic about which speaking style the input uses, the group's own earlier converters belong in the count as same-group priors: NAM to speech (Toda and Shikano 2005), NAM and body-transmitted whisper to whisper (Nakagiri et al. 2006 [8]), and body-transmitted artificial speech (Nakamura et al. 2006). None of them takes soft voiced input.
   Fix: Count them, together with the works from finding 1, so that M04 reads "none of N earlier body-conducted converters (normal voiced, whisper, murmur or artificial input) takes soft voiced input", with N in the Appendix.

3. **Minor. The absence claim after 2009 is not covered by the search.**
   Text at fault: "No converter outside the group has reported soft voiced input since 2009 (Appendix)" (M04, State of the art).
   Evidence: The Appendix any-signal check covers only "records first public up to 2010 or without a year". Records from 2011 to 2026 were not searched for this claim.
   Fix: Run the same main-text keyword search over all years and report the count, or bound the sentence to what was searched.

4. **Minor. The Verdict states as shown what the M04 section calls a hypothesis.**
   Text at fault: "the paper shows that a soft target is what makes it work, 3.15 against 2.15 with a normal-speech target" (Verdict) against "The 3.15 against 2.15 contrast changes target and F0 transform together, so the voicing explanation stays a hypothesis" (M04).
   Evidence: The target applies a global linear F0 transform only in SBTOS2Sp (Sec. 4.1), so the two arms differ in both target and F0 handling.
   Fix: In the Verdict, write "with a soft target it improves (3.15), with a normal-speech target it does not (2.15); the two arms also differ in F0 handling."

5. **Minor. The Fig. 2 values cannot be checked against the text, and the derived percentages are too precise.**
   Text at fault: "The gain is 1.30 points, 54% over the unprocessed input, closing 72% of the distance ..." and "lifts the score by 1.10 points, 54%".
   Evidence: The scores appear only as bars in Fig. 2; the text prints no numbers. The manifest's repository PDF link now returns 404, so the plot could not be re-read for this evaluation. The values agree with every statement in the text: SBTOS2Sp shows no gain over SBTOS, and BTOS2Sp and SBTOS2SSp show significant gains. The Verdict correctly says "about", but the component sections give values read off a plot to two decimals and derive percentages from them.
   Fix: Write "about 1.3 points, about 54%" and "about 1.1 points", and say once that the values are read from Fig. 2.

6. **Minor. Reference 6 has a duplicate link.**
   Text at fault: Reference 6 carries two collection links (isca-medabalimi10_interspeech and isca-medabalimi10) for the same paper.
   Fix: Keep one link.

Count: 6 findings (1 major, 5 minor).
