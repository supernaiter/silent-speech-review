Evaluator: a language model separate from the writer

# Evaluation: Ozcan & Basturk 2019, "Lip Reading Using Convolutional Neural Networks with and without Pre-Trained Models" (wiki pid w2944749979-turkishcnn)

Work dir: /home/user/lw/lip-reading-using-convolutional-neural-networks-with-and-without-data-augmentation/. Checked against the wiki source text (papers/w2944749979-turkishcnn/source/text.txt, the publisher PDF of BAJECE 7(2):195-201), the source texts of Ngiam 2011, Bakry 2016, Tian & Ji 2017, Yang 2017, Petridis 2016, Petridis 2019 (v4, with v1 abstract checked on arXiv), Mesbah 2019, Jang 2019 and XFlow 2017, plus Crossref and arXiv for every DOI and arXiv id.

Points checked and found correct:
- Title: the review uses the real title, which matches the PDF title block (p. 195) and Crossref for 10.17694/bajece.479891 ("...with and without Pre-Trained Models"). The slug, the queue title and the wiki manifest/registration carry the wrong title ("...with and without Data Augmentation"); see finding 8.
- Numbers: 54.62, 54.23, 3.46, all 18 Table I cells, Table II rows, 520/260 split, 20 frames as 5x4, eight copies, p. 195/197/198/199/200 locations all match. Own arithmetic checks out: 66.3-54.62 = 11.68; 64.4-54.62 = 9.78; 1/26 = 3.85%; 3.46% = 9/260; 54.62 vs 54.23 = 142 vs 141 clips; 52.31 to 54.62 = 136 to 142 clips; 6 up / 2 down / 1 tie across the nine pairs.
- Labels: target first public 2019-04 (issue 2019-04-30, accepted 2019-04-03). Petridis 2019 arXiv v1 2019-04-02 (already reports AVLetters) = concurrent; Jang (IEEE Access, July 2019) and Mesbah (IVC 88, 2019) = concurrent; Bakry 2016, Tian & Ji 2017-01, Yang 2017-04, Saitoh 2016 (ACCV 2016 workshops) = prior. Correct.
- "Below the best" at publication is right under any reasonable condition definition; the problem is which numbers anchor it (finding 1).
- M06 behind: at least four earlier video-only results on the third-repetition protocol are above 54.62% (finding 4), so the rule is met even though the count is wrong. Saitoh et al. 2016 is a genuine prior for tiling frames into one image with AlexNet/GoogLeNet and augmentation (described consistently by Jang 2019 and Mesbah 2019), so the contribution "converted to a still image based lip reading" is not new.
- Citations: all seven DOIs and four arXiv ids match their titles, venues and years (Saitoh LNCS 10117 pp. 277-289, 2017; Petridis PRL 131:421-427, 2020; Mesbah IVC 88:76-83, 2019; Yang CVPR 2017 pp. 5066-5074).
- Body 6,780 characters without comments (limit 2,500-7,000); `short` has no slot codes; Verdict 4 sentences.

## Findings

1. **major — the standing mixes conditions (audio in training).**
   Text at fault: verdict.json `standing.basis` "Same corpus, split, class set and video-only input on both sides; results with audio in training (81.85%, 88.83%) are a different condition and are left out", together with the Verdict "about ten points below the best earlier results on that protocol, 64.4% [2]" and the M06 line "the best earlier figure is 64.4% ± 2.4% ... [2]".
   Evidence: Ngiam et al.'s 64.4% "video-only deep autoencoder" is learned with audio: "All deep autoencoder models were trained with all available unlabeled audio and video data" (Sec. 4.2) and "we were able to improve performance by learning better video features using other additional unlabeled audio and video data" (Sec. 4.3), with AVLetters2, CUAVE, a Stanford set and TIMIT as extra unlabelled data. Tian & Ji (Table 3) and Yang et al. (Table 5) both list the Ngiam autoencoder under "Cross Modality", i.e. the same condition as their own 88.83% and 81.85%. Yang et al. use the same 520/260 third-repetition split (Sec. 4.2). So the review keeps one audio-in-training result and drops two others in the same condition. notes.json p1 records Ngiam's condition without the audio.
   Fix: choose one definition and apply it everywhere. (a) Video at test time, any unlabelled audio allowed in feature learning: best prior is Yang et al. 2017, 81.85% on the identical split [10]; the paper is 27.23 points below<!--calc-->; Petridis 2019 is then not the best today. (b) No audio anywhere in training (the stricter and fairer match for this paper): drop Ngiam as the anchor; best prior is Bakry & Elgammal 65.13% [3] (also chosen over a 7x4 grid on the test repetition), then Zhao & Barnard 2009 58.85% and Petridis & Pantic 2016 58.1%; today Petridis 2019 66.3% (mean of ten runs). Option (b) keeps the existing "today" sentence. Under either option, state that Ngiam used extra unlabelled audio-video corpora, and update `standing.prior_best`, `standing.basis`, the Verdict, the M06 State-of-the-art line and the M03 State-of-the-art line ("audio-trained models score higher [10], a different condition" contradicts using [2] as the M06 anchor).

2. **major — "the test-set selection undoes ... the augmentation conclusion" is not shown.**
   Text at fault: M12 "Verdict: standard for the split; the test-set selection undoes the ranking and the augmentation conclusion"; Verdict "Both conclusions ... rest on the best of 18 test-set evaluations ... so neither holds as stated".
   Evidence: the AlexNet ranking is undone (54.62 vs 54.23 = one clip, best-of-18 picked on test; the authors themselves say "there is not an absolute winning model", p. 200). The augmentation conclusion is a paired comparison at fixed hyper-parameters, and test-set selection does not drive it: 6 of 9 pairs rise, 2 fall, 1 ties; the mean gain is +9.70 points over nine pairs and +4.57 points over the eight pairs without the failed 3.46% run<!--calc-->. That exceeds Ngiam's 2.4-point (2 s.d.) band and is near the 4.0-4.2-point 2-s.d. spread from Petridis 2019's s.d. of 2.0-2.1<!--calc-->. What weakens it is no repeated runs (a sign test on 6 vs 2 gives two-sided p = 0.29<!--calc-->) and the confound with about eight times more updates per epoch, not test-set selection. The authors' own wording "increases the success rate generally" (Sec. V) fits the data; "a good way of getting more successful results" overstates it.
   Fix: split the two. Ranking: undone by test-set selection on a one-clip lead. Augmentation: "direction favourable in 6 of 9 pairs, but one run per cell and confounded with the number of updates, so the size of the gain is unestablished". Change the Verdict's "neither holds as stated" to say the ranking does not hold and the augmentation effect is unquantified. The M12 section stays justified by the ranking alone.

3. **major — process note before the Appendix.**
   Text at fault: M06 "the best was read, so the behind rule (best comparable work) is met."
   Evidence: format rule 4 / review-format rule 3: no process narration before the Appendix; "behind rule" is internal vocabulary.
   Fix: delete the clause; if needed write "Bakry and Elgammal's 65.13% is the strongest of them."

4. **minor — "three earlier studies" score higher undercounts.**
   Text at fault: M06 "Three earlier studies on the repetition protocol report higher video-only accuracy"; Verdict "three earlier letter decoders score higher on the same protocol (Appendix)"; Appendix "video-only results on the repetition protocol above 54.62%: 3"; slots.json M06 note "Three earlier results higher."
   Evidence: also above 54.62% on the third-repetition protocol and earlier: Zhao & Barnard 2009 LBP 58.85% (Ngiam Table 1a; Petridis 2019 Table 3) and Feng et al. 2017 CNN & LSTM 57.7% (the target's own Table II and Petridis 2019 Table 3; the review's Appendix includes Feng in the population). With finding 1(b) Ngiam leaves the video-only set; the cross-modal set adds Srivastava & Salakhutdinov 2014 64.7% and Hu et al. 2016 64.6% (Petridis 2019 Table 3) and Yang 2017 81.85%.
   Fix: give the count with its denominator over the full prior population (20), for example "at least four earlier video-only results ... 65.13%, 58.85%, 58.1%, 57.7%", and say separately how many cross-modal results there are.

5. **minor — the paper's own Table II already places it below a prior CNN-LSTM.**
   Text at fault: "Where the claims outrun the evidence", third bullet: "Table II (p. 200) omits the 58.1% reported on the identical split [6], above all three of the paper's rows".
   Evidence: Table II lists Feng et al. CNN & LSTM at 57.70%, above all three of the paper's rows (54.62/54.23/52.31). The contribution "better performance than some methods used in [18]" (p. 195) holds for two of Feng's three variants only.
   Fix: add that the paper's own table shows a prior CNN-LSTM above every row, which narrows the claim against [18] to its two weaker variants.

6. **minor — run-spread comparison uses a different model's spread.**
   Text at fault: M03 "inside the 2-s.d. band of 2.4 points that Ngiam et al. report on this split [2]".
   Evidence: Ngiam's band is for an autoencoder+SVM, which is a different kind of model. Petridis 2019 gives s.d. 2.0-2.1 for end-to-end networks on this split (2 s.d. ≈ 4.0-4.2 points)<!--calc-->, which is closer to this paper's CNNs and makes the point stronger.
   Fix: cite the Petridis 2019 spread (already in M12) here, and mark the arithmetic with <!--calc-->.

7. **minor — internal jargon before the Appendix.**
   Text at fault: "16 earlier letter decoders with a record" (three times, in M06, M03 and M12 Usual approach) and in verdict.json `position` ("with a record").
   Evidence: "with a record" refers to the collection's records, which readers cannot see. It is the same kind of wording as the banned pipeline terms.
   Fix: "16 earlier letter decoders (Appendix)" or "16 of the 20 earlier letter decoders we examined".

8. **minor — slug and stored title are wrong; one reference note reads as a process note.**
   Text at fault: the folder/slug, bib filename and the link "[lip-reading-using-convolutional-neural-networks-with-and-without-data-augmentation.bib]" in References; notes.json `title_aliases`; and the reference 5 suffix "Described by Jang et al. 2019 and Mesbah et al. 2019."
   Evidence: Crossref and the PDF title block give "...with and without Pre-Trained Models". The "Data Augmentation" title exists only in the wiki manifest and registration and in the queue. The reference 5 suffix shows that the cited work was not consulted directly, which is the same kind of note as the banned "described through".
   Fix: if the pipeline permits, publish under a slug from the real title (lip-reading-using-convolutional-neural-networks-with-and-without-pre-trained-models), or at least keep the real title everywhere visible. Drop the reference 5 suffix (the body already says "as Jang et al. note").

9. **minor — Bakry anchor: version and selection.**
   Text at fault: "65.13% with one repetition held out [3]" (Verdict, M06, standing).
   Evidence: 65.13% is the maximum over a 7 (m) x 4 (kernel) grid in Bakry & Elgammal 2016 Table 4. The test repetition is not named ("test on one repeat"). The original MKPLS paper (Bakry & Elgammal, CVPR 2013) is cited by Petridis 2019 at 65.3%. So the strongest prior anchor is also selected on test data. This matters for the "test-set selection" argument.
   Fix: write "65.13%, best of 28 kernel settings, one repetition held out" and note the 2013 original at 65.3%.

Count: 9 findings (3 major, 6 minor).
