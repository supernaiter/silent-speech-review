Evaluator: a language model separate from the writer

# Evaluation: Yoshinaga et al., AVSP 2003 (isca-yoshinaga03_avsp)

Sources checked: target source text and PDF page 4 (Fig. 4) in the wiki; Lucey et al. 2007 (isca-lucey07-multipose) text, Table 1; Matthews 1996, Duchnowski 1994, Huang 2003 source text; Crossref records for all DOIs; arXiv API for 1709.00443 and 1807.00619; Semantic Scholar / Crossref record of Iwano, Yoshinaga, Tamura, Furui, EURASIP JASMP 2007, doi:10.1155/2007/64506; Google Patents US6185529B1; Caltech thesis record 6182 (Fain 2001).

Verified correct: all Table 1 numbers (99.3/99.4, 89.6/90.5, 71.8/75.4, 48.4/53.1, 26.4/32.3 with weights 0.80/0.60/0.55/0.60/0.45); 38 male speakers, 50 four-digit sequences, 19 test speakers, 37 training speakers per fold, 15 frames/s, 10 cm from the right cheek, two flow variances, 38 acoustic features; the "17%" onset figure (Table 2, §4.3); quotes "optimized at each condition", "over a wide range of stream weight", "indicate whether the speaker's mouth is moving or not", "precise boundary detection"; Lucey 2007 31.42% frontal / 37.60% profile visual-only WER (Table 1); calc 37.60-31.42 = 6.18, 99.4-99.3 = 0.1, 90.5-89.6 = 0.9; Matthews 1996 records "full face, mouth only and a side view"; Duchnowski 1994 "head-mounted cameras"; Huang 2003 camera "in the tip of the boom" (in front of the mouth), same AVSP 2003 meeting, so [concurrent] is right. All DOIs and both arXiv ids match their titles and years. Body before the Appendix is 6,956 characters (within limit).

## Findings

**1. (major) Standing "today" and the later-work claims miss the authors' own journal follow-up on side-face images.**
Text at fault: Verdict "no later work uses this corpus"; M05 State of the art "no later work reports a handset-distance side camera or this corpus"; verdict.json `standing.today` "No later result on this corpus or with a handset-distance side camera"; What the field needs next, M06 "give the side view lip-shape features (contour or appearance) instead of two motion variances".
Evidence: Iwano, K., Yoshinaga, T., Tamura, S., Furui, S. "Audio-Visual Speech Recognition Using Lip Information Extracted from Side-Face Images", EURASIP Journal on Audio, Speech, and Music Processing 2007, article 64506, doi:10.1155/2007/64506 (Crossref, 2007). Its abstract: the method "assumes that lip images can be captured using a small camera installed in a handset"; "lip-contour geometric features and lip-motion velocity features, are used individually or jointly"; Japanese connected digits with white noise at several SNRs; gains "in all SNR conditions" and also with MLLR-adapted audio HMMs. This is a later side-camera, handset-distance result from the same group on the same task (and, by all signs, the same recording setup), and it already adds lip-contour features, the "next step" the review proposes. The ISCA papers of the same group in 2004 on "new lip features extracted from side-face images" (Yoshinaga et al.) should also be checked.
Fix: name the EURASIP 2007 paper [later] as today's standing on this task (give its 5 dB numbers after reading it); delete "no later work uses this corpus / handset-distance side camera"; rewrite the M06 next-step as "already tried by the authors in 2007 [n]; what is still missing is ..."; update `standing.today` and `short` accordingly.

**2. (major) "Ahead by design" / "first of its kind" ignores an earlier lateral-profile mouth camera for speech recognition.**
Text at fault: Verdict "This was the first audio-visual recogniser to decode a side view of the lips"; "(M05), is ahead by design"; M05 "Verdict: ahead by design"; verdict.json `at_publication: "first of its kind"`; `short` "First recogniser to read the lips from a side camera".
Evidence: US Patent 6,185,529 B1 (IBM; Chen, Wu, Yeh), "Speech recognition aided by lateral profile image", filed 1998-09-14, granted 2001-02-06: a miniature infrared camera on one side of a headset, with a 45-degree mirror near the microphone, images the mouth profile to measure lip separation and shape "for use in assisting the speech recognition task". It reports measurements but no recognition accuracy, so it is not a decoder in the review's population, but it is the same design idea (a side view of the lips from a device worn or held near the microphone) more than four years before the target. Also, D. C. Fain, Caltech PhD thesis 2001, chapter "Side-View Lipreading Device and Algorithms", recovers lip motion from a side or head-mounted camera for ASR (its reported recognition gain uses X-ray microbeam data, not the camera). Under SKILL rule (a) "none of the N earlier studies has the same design" no longer holds once the design, not the decoded result, is the criterion.
Fix: keep `ahead` but move it to rule (c), first demonstration: "the first reported recognition result from a side view of the lips (closest priors: a 1998 IBM headset design that images the lip profile but reports no recognition [n], and Matthews et al. who recorded but did not decode a side view [5])". Change "first audio-visual recogniser to decode a side view" only if Fain 2001 turns out to decode the side-view video; cite the patent and thesis as prior. Drop "first of its kind" in favour of "first reported side-view recognition result".

**3. (major) The main overreach claim misreads Fig. 4 at 20 dB.**
Text at fault: Verdict "the clean and 20 dB gains of 0.1 and 0.9 points are what such a choice yields on its own<!--calc-->"; claims section "the clean (99.3% to 99.4%) and 20 dB (89.6% to 90.5%) gains are within what the selection alone yields".
Evidence: Fig. 4 (PDF p. 4), 20 dB panel: the audio-visual curve lies above the audio-only line (89.6%) for every audio weight from about 0.45 to 0.95, plateauing near 90.3-90.5%. So at 20 dB any weight in a broad band gives a gain of roughly 0.5-0.9 points; the gain is not produced by picking the best weight on test data. Only the clean condition (0.1 point, no Fig. 4 panel) is fully explained by selection. The review itself grants the "wide range" argument for 10 and 5 dB but not 20 dB, which the figure does not support. The test-set selection point still stands (the reported values are maxima; no held-out weight), but it undoes "in all the SNR conditions" only for the clean condition.
Fix: "The weights were chosen per test condition (§4.3). Fig. 4 shows gains over a broad weight range at 20, 15, 10 and 5 dB, so those gains survive; the clean-speech gain of 0.1 point<!--calc--> does not, and the reported values are best-case maxima." Also tone down the Verdict sentence accordingly; consider whether M12 still merits a section (rule: only when it undoes a named conclusion; here it undoes only the clean-speech part of "all SNR conditions").

**4. (minor) Later comparator: the first frontal-versus-profile measurement is 2006, not 2007.**
Text at fault: M05 "Side views returned from 2007 as profile and multi-view lip reading".
Evidence: Lucey 2007 [2] cites its own predecessor, P. Lucey and G. Potamianos, "Lipreading using profile versus frontal views", Proc. MMSP 2006, pp. 24-28, with 39.90% profile visual-only WER on the same IBM smart-room data (Lucey 2007 §4.2). Kumar, Chen and Stern, "Profile view lip reading" (ICASSP 2007), is another [later] profile decoder. The 37.60% vs 31.42% comparison from [2] is correctly quoted and is a fair same-speaker comparator, but note it is a room camera on a different language, vocabulary, metric (WER, visual-only) and feature set (DCT+LDA), so the "6-point cost of the side view" is a cost for that system, not one the target could be expected to pay.
Fix: "Side views returned from 2006 [Lucey and Potamianos, MMSP 2006, later]"; add "on a room camera with a different front end" to the 6-point sentence.

**5. (minor) "Group's earlier frontal system" is not stated in the paper.**
Text at fault: Verdict "Front end and recogniser come from the group's earlier frontal system (§1)".
Evidence: §1 says only "The proposed method uses a bimodal speech recognition method [9]" (Iwano et al., HSC 2001); it does not say [9] used frontal images.
Fix: "come from the group's earlier optical-flow system [9] (§1)", or cite where [9]'s frontal view is documented.

**6. (minor) M12 usual-approach cell is unsupported.**
Text at fault: table M12 "Speaker-independent test, fixed or held-out weights".
Evidence: no audit or count; in 2000-2003 per-SNR weights tuned on the test conditions were common (several of the cited priors report weights optimised per SNR). Asserting held-out weights as the usual approach makes the target look worse than its contemporaries.
Fix: "Speaker-independent test; stream weights often tuned per SNR" or leave the field generic; keep `n`/`matched` null.

**7. (minor) Pipeline-flavoured wording before the Appendix.**
Text at fault: M05 "A keyword check of 352 papers first public before 2005 found no earlier side-view decoder (Appendix)"; "6 known only by citation".
Evidence: review-format rule 8 bans keyword-match vocabulary before the Appendix.
Fix: "None of the 352 papers first public before 2005 describes an earlier side-view decoder (Appendix)"; "6 whose view is unknown".

**8. (minor) Onset-error description is an inference stated as fact.**
Text at fault: "is measured against each model's own alignment of the clean utterance".
Evidence: §4.3 says utterances "were segmented by either of these models" and errors are differences between noisy and clean onsets; it is implied, not stated, that each model's own clean alignment is the reference.
Fix: "appears to be measured against each model's own clean alignment (§4.3)".

**9. (minor) Body length at the cap.**
Evidence: 6,956 characters before the Appendix (limit 7,000; format note says the cap is not a target). Fixes 1-4 add text; trim the Later-works list in M05 (refs [9]-[11], [13] add little) to make room.

Count: 9 findings (3 major, 6 minor).
