Evaluator: a language model separate from the writer

# Evaluation: Automatic Lips Reading for Audio-Visual Speech Processing and Recognition (isca-chaloupka04-interspeech)

Version check: the source text in papers/isca-chaloupka04-interspeech/source/text.txt is the 4-page ISCA Archive version of record of the target (single author, Josef Chaloupka; footer prints 10.21437/Interspeech.2004-428). Target numbers checked: 53.8% (10 words, 10 training speakers, 5 other test speakers, 6-state HMM, 4 parameters per frame, 320 x 240 at 30 fps), 91.4% lip-pixel score on 50 pictures, 50 pictures for the skin model, "bright" skin only, one speaker per picture, closed lips in the first frames, Barton 3000+ "hundreds of milliseconds". All match §2-§4. Arithmetic checked: 79 - 53.8 = 25.2; 20/10 = 2; 25/10 = 2.5; chance 1/10 = 10%. Body (Verdict to before Appendix) is 6,928 characters, so every fix below must be roughly length-neutral.

## Findings

1. **Major: standing misses a nearer, stronger matched prior; Luettin is not the "nearest comparable" and not the best Tulips1 result.**
   Text at fault: Verdict "sits below 90.6% for the nearest earlier speaker-independent lip reader, on the four Tulips1 digits with shape and intensity features [2]"; verdict.json `standing.prior_best` "nearest earlier speaker-independent results: 90.6% on the four Tulips1 digits ...".
   Evidence: Vanegas, Tokuda and Kitamura, "Lip Location Normalized Training for Visual Speech Recognition", IEICE Trans. Inf. & Syst. E83-D(11):1969, 2000 (doi:10.1093/ietisy/e83-d.11.1969; wiki w1502046690-nitech, included as a prior in this review's own population): visual-only isolated-word recognition of the ten M2VTS digits, leave-one-speaker-out over 37 speakers (1,480 test utterances), "a recognition rate of 74.5%" (Summary; Sec. 4.2). That matches the target on vocabulary size (10 words, chance 10%) and on unseen test speakers; Tulips1 has 4 words (chance 25%), mouth-only cropped images and 12 speakers, so it is the weaker anchor. Even on Tulips1, 90.6% is not the best earlier machine result: Movellan and Mineiro, AVSP 1999 (isca-movellan99_avsp, Table 1) report 91.7% for diffusion networks with shape and intensity under the same leave-one-speaker-out protocol.
   Fix: name Vanegas et al. 2000 (74.5%, ten M2VTS digits, 37 speakers, leave-one-speaker-out, pixel-block features) as the nearest earlier result in the Verdict, `short`, `standing.prior_best` and Appendix "Papers read"; if Tulips1 is kept, cite 91.7% [Movellan and Mineiro 1999] as its best machine result, with 90.6% as the shape-plus-intensity HMM. Keep "no shared measure"; the gap to 74.5% is 20.7 points <!--calc--> on a different corpus.

2. **Major: the deciding prior for M06 `behind` is misreported.**
   Text at fault: "intensity parameters gave considerably higher accuracy than shape parameters, and both together 90.6% (Sec. 7) [2]"; "Luettin et al. show under speaker-independent testing that shape alone is the weaker input [2]"; also "with intensity added, Luettin et al. reached 90.6% on unseen speakers".
   Evidence: Luettin et al. 1996, Table 1: single model intensity 82.29%, shape 83.33%, both 86.46%; double model intensity 89.58%, shape 81.25%, both 90.62%. "Considerably higher" is said of Model 2 only (Sec. 7); for Model 1 shape alone beats intensity alone, and the authors conclude "Recognition performance was slightly higher for intensity features than for shape features and their combined use outperformed both feature sets" (Sec. 8). So Luettin supports "shape plus intensity beats shape alone", not "shape alone is the weaker input".
   Is `behind` still justified for 2004? Yes, but on corrected grounds. The ≥3 rule is met (43 classified priors, 33 with appearance information) and matched comparisons favour adding appearance: Luettin (86.5/90.6 vs 83.3/81.3 shape only), Movellan and Mineiro 1999 (shape-only HMM 82.3%, diffusion 85.4%, vs 90.6% and 91.7% with intensity), Potamianos et al. AVSP 1997 (DWT 67.7 vs geometric 62.3 visual-only word accuracy, single-speaker connected digits). Geometry-only designs were a minority at the target's time (9 of 43, three of them from one laboratory's Heckmann papers), so "still common" does not overturn `behind`. The note on label reliability: Wojdel and Rothkrantz 2001 ("aerial" teeth and cavity areas), Czap 2000 (ellipse axes plus one intensity factor) and Wiggers et al. 2002 (6 intensity parameters with geometry) sit on the boundary; counting them as geometry gives about 30 of 43 <!--calc-->, still a clear majority, so the count stands but the Appendix should say the appearance class includes scalar intensity measures.
   Fix: replace the two Luettin sentences with the exact Table 1 numbers and the authors' "slightly higher" conclusion; restate the verdict line as "behind: shape plus intensity beat shape alone in every matched comparison read (Luettin et al. 1996; Movellan and Mineiro 1999; Potamianos et al. 1997), and the target keeps 4 height and width values, fewer than any of those shape sets". Add the Movellan and Potamianos references.

3. **Major: a stray social-media file is present in the work dir.**
   Text at fault: linkedin.txt (1,232 bytes; "Our review rates the visual front end behind the field ..." plus a link and hashtags). No linkedin.txt should exist for this review, and it repeats findings 1 and 2's errors ("well below the 90.6% an earlier shape-and-intensity lip reader reached").
   Fix: delete linkedin.txt from the work dir (or move it out of anything that is published).

4. **Minor: M06 state-of-the-art cell and `standing.today` use a different task.**
   Text at fault: table cell "Same lab with DCT features: 79% on 20 words, 5 unseen speakers (2008) [4]"; slots.json M06 `sota`; verdict.json `today`.
   Evidence: Chaloupka, Nouza and Zdansky 2008 use another corpus (35 speakers, 20 Czech commands, 25 training speakers, 640 x 460 video; Sec. 6). The format rule allows state-of-the-art cells only for the same task and condition. The body text already says the gap "is not a clean front-end effect".
   Fix: set the M06 cell and `sota` to "–"; keep the 2008 result in prose labelled [later] and "nearest later result, different corpus"; in `today` write "No later result on this corpus" and keep the 2008 sentence as the nearest later same-laboratory result.

5. **Minor: Lee and Kim 2001 is filed under "speaker-independent".**
   Text at fault: verdict.json `standing.prior_best` "nearest earlier speaker-independent results: ... 53.5% on 22 words ... tested on re-recorded training speakers".
   Evidence: Lee and Kim trained on 52 speakers and tested on 18 of them "captured again" (Sec. 5), though the abstract calls the task speaker independent. The Verdict text already says "tested on re-recorded training speakers"; the JSON contradicts itself.
   Fix: "nearest earlier results" and add "(called speaker-independent by the authors)".

6. **Minor: plural "authors" for a single-author paper.**
   Text at fault: "which the authors themselves call unsatisfactory (§4)" (Verdict, `position`); "which the authors concede are not satisfactory (§4)" (claims section).
   Fix: "the author himself" / "the author concedes".

7. **Minor: the "very poor carrier" quote is cut and its citation dropped.**
   Text at fault: "The conclusion that visual speech alone is \"a very poor carrier of information\" (§3)".
   Evidence: full sentence: "This test has shown that the single visual part of speech is a very poor carrier of information for robust speech recognition [6]." The author qualifies it ("for robust speech recognition") and leans on Wiggers et al. [6]; §4 adds "The single visual part of speech isn't good for robust continuous speech recognition or speech recognition with the large vocabulary."
   Fix: quote through "for robust speech recognition [6]" and say the author draws it from his own test and from the cited work.

8. **Minor: the lip-detection metric is interpreted as fact.**
   Text at fault: "The score is the share of manually marked lip pixels also marked by the method ... false lip pixels are not counted"; M12 row "by the share of manual lip pixels found".
   Evidence: §3 reads "91.4 % of automatically selected pixels of lips were found compared to manually selected pixels", which can also be read as precision; only §4 ("has found 91.4 % of pixels of the lips") points to recall. The paper gives no false-positive count either way.
   Fix: "The score appears to be the share of manually marked lip pixels the method found (§3, §4); no count of falsely marked pixels is given, so an over-wide mask could score well."

9. **Minor: "common practice" for the localisation is not counted.**
   Text at fault: "its colour-based face and lip localisation was common practice" (Verdict); "Its localisation is standard" (M06).
   Evidence: the only support is one prior (Meier et al. 1997) and the target's own statement that two-mixture skin models "are used most frequently [2]" (§2); the population was labelled by features, not localisation.
   Fix: "had precedent (Meier et al. 1997; the target's own §2 citation of Jebara et al.)", or give a count.

10. **Minor: Heckmann et al. 2002 is quoted selectively.**
    Text at fault: "Heckmann et al. warn that with natural, uncoloured lips 'the extraction of geometric features is quite delicate' (Sec. 5) [8]".
    Evidence: the same passage reports geometric features on coloured lips at 22.1% WER against 28.1% for DCT coefficients on a comparable set, before the caveat. Omitting it overstates the case against geometry.
    Fix: add "although chroma-keyed geometric features beat DCT (22.1 vs 28.1% WER) on coloured lips".

Checked with no fault: the DOI. The review's 10.21437/Interspeech.2004-428 is correct: Crossref returns "Automatic lips reading for audio-visual speech processing and recognition" (Chaloupka) and the PDF footer prints it. The manifest's 10.21437/Interspeech.2004-53 belongs to Zhang et al., "Improved spoken language translation using n-best speech recognition hypotheses", so the wiki manifest needs the correction, not the review. The DOIs for Luettin 1996, Lee 2001, Wiggers 2002, Gurbuz 2001 and Heckmann 2002 all match their titles. Prior/later labels are right (2008 AVSP is later; the window is 2004-04 to 2005-04). Gurbuz 89.4% is speaker-dependent with one speaker (Sec. 4). Same-author earlier recognisers = 0 was not contradicted.

Count: 10 findings (3 major, 7 minor).
