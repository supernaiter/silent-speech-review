Evaluator: a language model separate from the writer

Target: arxiv-1407.1165 (arXiv v1, 4 July 2014; IJST 18(2):167-175, online 21 Oct 2014, DOI 10.1007/s10772-014-9257-1 confirmed against the DOI record). Source checked: wiki papers/arxiv-1407.1165/source/text.txt, which is arXiv v1 according to manifest.json. Priors checked at the passages the review cites: Luettin 1996, Czap 2000, Potamianos 1997, Lan 2010, Cappelletta 2012 and Rudregowda 2023, all in the wiki. Checked outside the wiki: Yau et al. 2006 (VISAPP, scitepress PDF), Sukale et al. 2016 (ADBU-JET PDF), and the DOI records for every DOI.

Overall: the numbers, quotes and split arithmetic are correct, and the "no shared measure" standing holds. There are two substantive problems. The review misses the Yau et al. line of Zernike lip-reading work, which is the most direct precedent for both M06 and M12. It also misses an internal inconsistency in the paper's own confusion matrix, which bears on the headline 63.88%.

## Findings

1. **Major. The M06 precedent set misses the direct Zernike lip-reading precedent, which is also the best M12 evidence.**
   - Text at fault: "Zernike moments had already classified visemes [6]" (Verdict); "Zernike moments 0 of 104 … Outside the collection: Zernike moments of motion-history images [6]" (Appendix).
   - Evidence: Yau, Kumar, Arjunan and Kumar, "Visual speech recognition using wavelet transform and moment based features", VISAPP 2006 (scitepress.org/Papers/2006/12099). It computes Zernike, geometric and Hu moments from motion-history images, feeds each to one MLP, and compares them. Its abstract says: "The paper reports on the testing of the classification accuracy of three different moment-based features, namely Zernike moments, geometric moments and Hu moments". The results are Zernike 100%, geometric 100% and Hu 96.67% on 3 consonants, so Zernike had no edge over geometric moments.
   - The same group followed up in Yau, Kumar and Arjunan, "Visual recognition of speech consonants using facial movement features", Integrated Computer-Aided Engineering 14(1):49-61, 2007, DOI 10.3233/ICA-2007-14105 (title confirmed against the DOI record). I located it through a web search summary; I did not read it.
   - Effect: the M06 `standard` verdict stands and gets stronger. However, Shaikh 2012 is not the only Zernike precedent: Zernike lip features were at least 6 years old. The best evidence against the Sec. 5 "more reliable and accurate" claim is a same-recogniser comparison of Zernike against other moments, and that evidence is absent.
   - Fix: cite Yau et al. 2006 as a prior in the M06 paragraph and in the Appendix (outside the collection, read at Table 1 and the abstract). In M12, add one sentence: in the one earlier same-recogniser comparison of Zernike moments against other moments, Zernike moments were level with geometric moments (100% each on 3 consonants).

2. **Major. The review misses an internal inconsistency that undermines the headline 63.88%.**
   - Evidence: in Table 3.a (p. 11), the Latur and Solapur rows contain only zeros. Each shows "0 3 0%", so the 3 test samples for each word are assigned to no class.
   - A Euclidean nearest-match classifier (Sec. 4.1) must assign every test vector to some training class. The 6 "missed" samples therefore appear nowhere in the matrix, and the 12 rows sum to 30 assignments, not 36.
   - The text repeats the gap: "Samples of 'Latur' and 'Solapur' were not recognized" (Sec. 4.1). It also names a word, "Jalna", that is not in the 12-word vocabulary (Sec. 4.1 against the list in Sec. 2).
   - Fix: add a bullet to "Where the claims outrun the evidence": "Table 3.a assigns the six Latur and Solapur test utterances to no class, which a nearest-match classifier cannot do (Sec. 4.1), so 23 of 36 does not follow from the stated classifier." Add a matching question for the authors.

3. **Minor. The Verdict's earlier anchor does not give a reason why Luettin et al. is the "nearest".**
   - Text at fault: "the nearest earlier closed-vocabulary result, 90.6% on four Tulips1 digits … [2]".
   - Evidence: the review's own population includes earlier recognisers that are closer in class count and speaker regime, though without source text. Zhao et al. 2009 (OuluVS) has 10 phrases and 20 speakers, with a speaker-independent result near 62%. CUAVE has 10 digits. A 4-class task (chance 25%) set against a 12-class task (chance 8.3%) makes 90.6% look like a larger gap than the setting supports.
   - The 90.6% value and the leave-one-speaker-out protocol are quoted correctly (Luettin Sec. 7: "best overall recognition accuracy of 90.6 %"; 12 speakers, leave-one-out).
   - Fix: either say on what basis Luettin is "nearest" (a read prior with a word-level HMM and a feature comparison), or describe it as "an earlier small-vocabulary result" and name its chance level next to the target's.

4. **Minor. The "no shared measure" claim should be bounded by the later work on the same corpus.**
   - Text at fault: "a measure no earlier or later study shares (Appendix)". The Appendix lists only mentions found in the collection.
   - Evidence: Sukale, Borde, Gornale and Yannawar, ADBU-J. Eng. Technol. 5 (2016), report results on vVISWa: side pose, 11 other Marathi words, SWT plus LPC fusion, KNN, 90% / 92.50%. So the same group did report later vVISWa results, on another vocabulary and pose.
   - The standing claim holds, because no other result exists for frontal-pose visual-only city names. The Kannada 91.90% figure is correct (Rudregowda Sec. 4).
   - Fix: add to the Appendix: "a [later] same-group study on vVISWa uses another vocabulary and the side pose". You may keep the Verdict sentence.

5. **Minor. The M12 "usual approach" count is a minority design labelled as usual, over a denominator that does not match the stated condition.**
   - Text at fault: "A paper crediting accuracy to a feature ran competing features inside one recogniser on one split; at least 4 of the 104 earlier recognisers did so". The table cell reads "(4)".
   - The denominator is all 104 recognisers, not the papers that credit accuracy to a feature. Four of 104 is not a usual approach.
   - The `behind` verdict itself meets the rule: at least 3 comparable earlier works, with the best one (Luettin) read and named as "best comparable work". It also names the conclusion it undoes (Sec. 5).
   - Fix: change the bold line to say what the best comparable works did ("Best comparable practice: …"), or restrict the denominator to the papers that claim a feature advantage. In the table, write the field cell so that it is not read as the majority design.

6. **Minor. The split sentence states an inference as fact.**
   - Text at fault: "yet 72 training utterances (Sec. 3.3) and 36 test make 67/33 of 108 utterances, 9% of the corpus".
   - Check against the paper: Sec. 2 and Sec. 4 do state 70/30. Sec. 3.3 gives "468x72 size matrix" as the Training Set. Table 3.a gives 36 test utterances, 3 per word. 72/108 = 66.7% and 108/1,200 = 9.0%. The arithmetic is right.
   - The paper never says that only 108 of the 1,200 utterances were used. That is the reviewer's reading of the 72 and 36 figures, and the 70/30 might also refer to the full corpus with only a subset reported.
   - Fix: "the 72 training (Sec. 3.3) and 36 test utterances (Table 3.a) imply that only 108 of the 1,200 utterances, 9%<!--calc-->, entered the experiment, split 67/33 rather than the stated 70/30."

7. **Minor. The question about duration is built on a slightly wrong premise.**
   - Text at fault: "How are words of different duration fitted to 52 frames before the Euclidean match?" and "the whole-word vector assumes every word fills the same 52 frames".
   - Evidence: Sec. 3.3 says every clip is a fixed 2-second recording ("Each visual utterance is recorde d for 2 second", Sec. 2). The 52 frames are the clip, not the word, so no fitting takes place. The real problem is that the word's onset and duration vary inside a fixed window that is matched frame by frame. Also, 2 s at the usual 25 fps gives 50 frames, not 52.
   - Fix: "Every clip is a fixed 2 s window of 52 frames (Secs. 2, 3.3), so the frame-by-frame Euclidean match compares words at different onsets and speeds; how is the word aligned within the window?"

8. **Minor. "No added noise" goes slightly beyond what the paper says.**
   - Text at fault: "the 100% audio result uses 36 recorded utterances with no added noise (Sec. 4.2)".
   - The paper reports no noise condition at all. Sec. 3.4 mentions only a high-pass pre-filter "to remove noise".
   - Fix: "no noisy-audio condition is reported (Sec. 4.2)".

## Checks that passed
- **Numbers:** 63.88% (23/36), 100% audio, 1,200 = 10×10×12, 4 male and 6 female speakers, 720x576, three views, 9th order, 468 = 9×52, 72 training. The 95% interval of 48-78% matches the Wilson interval (47.6-77.5). Chance 8.3% and the gap of about 28 points are correct.
- **Quotes:** "new technique" and "more reliable and accurate" (Sec. 5) are exact.
- **Priors:**
  - Czap: geometric moments, intensity factor, 81% on vowels.
  - Potamianos: central moments in the geometric front end; DWT superior.
  - Lan: DCT against AAM.
  - Cappelletta: PCA, DCT and optical flow.
- **Moment tally:** my own main-text search over the 104 prior pids for moment/Zernike/Legendre/Krawtchouk/Tchebichef found substantive use only in Czap and Potamianos; all other hits were "momentarily", "product-moment" and similar. So "2 of 104" and "0 of 104 Zernike" hold within the collection.
- **Chronology:** the labels are right (Shaikh online 13 Sep 2012, prior; Rudregowda 2023, later).
- **Identifiers:** all DOIs match their titles, venues and years (target 18(2) 167-175; Luettin ICSLP 1996 58-61; Czap ICSLP 2000; Shaikh Vis. Comput. 29(10) 969-982; Rudregowda Acoustics 5(1) 343-353; Cappelletta ICPRAM 2012 322-329).
- **Language:** English only.
- **Pipeline vocabulary:** none before the Appendix.
- **Length:** the body is about 7,150 raw characters. That falls to roughly 6,900 after the gate collapses links, which is within the limit but close to it, so any additions should replace text rather than lengthen it.
- **Summary line:** `short` contains no slot codes.
- **M12 scope:** the M12 section names the conclusion it undoes.

Count: 8 findings (2 major, 6 minor).
