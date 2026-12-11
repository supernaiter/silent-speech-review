Evaluator: a language model separate from the writer

Evaluation of visual-speech-recognition-using-pca-networks-and-lstms-in-a-tandem-gmm-hmm-system (wiki pid arxiv-1710.07161), 2026-12-11.
Work dir: /home/user/lw/visual-speech-recognition-using-pca-networks-and-lstms-in-a-tandem-gmm-hmm-system/.
The source checked is the arXiv v1 text in the wiki (papers/arxiv-1710.07161/source/text.txt, sha256 5af3ec03...). Its first page names the Springer ACCV 2016 Workshops chapter (doi:10.1007/978-3-319-54427-4_20), so it is the target article. Comparators read: Petridis et al. 2017 (arxiv-1701.05847, Sec. 5, Table 1), Petridis et al. 2019 (arxiv-1904.01954, Table 1), Petridis et al. BMVC 2017 (arxiv-1709.00443, Tables 3 and 6), Jeon and Kim 2022 (pmc-9099765-mvlip, Sec. 3.1, Tables 2 and 3), Wand et al. 2016 (arxiv-1601.08188, Sec. 3), Sepas-Moghaddam et al. 2021 (arxiv-2105.02802, Table 3). All 17 DOIs were checked against Crossref. Each one resolves to the stated title, year and pages (LNCS 10112 for Chung and Zisserman did not answer; its DOI is the known one). Gate rerun: check_review.py gives 0 FAIL, 1 WARN (15 papers read, budget 8), body 6,678 characters.

## Findings

1. **Major: the "today" figure is not the best result today on the same task and split.**
   - Text at fault (Verdict, sentence 1): "on the 12 held-out test speakers it reached 73.1%, against 93.6% today on the same split (mean of ten runs) [3]". The M06 "State of the art" line and the M06 table cell say the same, and so does `standing.today` in verdict.json.
   - Evidence: Jeon and Kim, Sensors 2022 (doi:10.3390/s22093597, in the collection as pmc-9099765-mvlip) report 98.31% on the frontal OuluVS2 phrases (Table 2, "Our"). They state that "we utilized the same data split as in other previous studies", with "Twelve speakers were used for testing" (Sec. 3.1), and they claim state of the art over 95.0 (Table 3).
   - Higher single-number results on the same 40/12 frontal split already existed before 2022:
     - Petridis et al. 2019's own maximum of 95.6% (Table 1);
     - Han et al. 2017 at 95.0% (multitask, all views, listed in the 2019 Table 1);
     - Petridis et al. BMVC 2017 at 94.7% maximum (Table 3, arxiv-1709.00443).
   - The mean of ten runs (93.6) is a fair point of comparison only against other means. The Verdict presents it as where the field stands, and it is not.
   - Fix: give the best current value with its conditions, for example "98.31% on the same 12 test speakers (Jeon and Kim 2022; own mouth crops, data augmentation, CTC decoding, one run)". Keep 93.6 ± 1.0 (max 95.6) as the best result with repeated runs, and add Jeon and Kim to the references and to the M06 topic table as [later]. The same paper's 98.31% single frontal view also exceeds the M05 cell's 96.8% (three views).

2. **Major: the review leaves out the stronger [concurrent] entries from the same challenge, and the target was the weakest of them.**
   - Text at fault (Verdict, last sentence): "[Concurrent] networks scored 84.5% on the same 12 test speakers [2] and 93.2% with BBC pre-training [5]".
   - Evidence: Petridis et al. 2019 Table 1 and Petridis et al. BMVC 2017 Table 3 (both read for this review) list these ACCV 2016 workshop entries on the same frontal 40/12 split:
     - Saitoh et al. 2016, CNN + data augmentation: 85.6%;
     - Lee et al. 2016, end-to-end CNN + LSTM: 81.1%, and 82.8% with cross-view training;
     - Chung and Zisserman 2016b ("Out of time"), pre-trained, + LSTM: 94.1%.
   - The same tables list the target at 74.1 frontal. That value is its word correctness; its sentence correctness is 73.1 (Table 1 of the target).
   - The "new best" label is still right against prior work. Petridis et al. 2017 Sec. 5 says "only the baseline results provided by the creators are available". However, a reader should learn that every other learned system in the same challenge scored higher on the test speakers. That standing matters more than the comparison with the 84.5 and 93.2 entries the review chose.
   - Fix: add one sentence to the Verdict and to `standing.basis`, with the challenge entries labelled [concurrent] and cited (Saitoh et al. 2016, Lee et al. 2016, Chung and Zisserman 2016b, all ACCV 2016 Workshops, LNCS 10117).

3. **Major: the "ahead by result" ground for M06 does not hold. Only the design ground stands.**
   - Text at fault (M06 section): "By result, 79% against 74.8% under the baseline's own leave-one-out protocol is about four times the 1.0-point run spread later measured on this benchmark [3], and the 30-degree view repeats the gain (Sec. 4.2)." The same ground appears in the Verdict ("by design and by the cross-validated margin") and in the M06 note in slots.json.
   - Evidence:
     - (a) The 1.0 s.d. is the spread over ten training runs of a different end-to-end model scored on the 40/12 test split (Petridis 2019 Table 1). It is not the uncertainty of a cross-validated mean over 52 speakers. The target's own between-speaker s.d. is 12.9 points on the frontal test speakers (Table 1). With 52 folds, the standard error of the cross-validated mean is about 1.8 points<!--calc-->. The baseline and the target are unpaired single runs, so 4.2 points is about two standard errors, not "four times the spread".
     - (b) The two sides use different measures. 79% is HTK sentence correctness. 74.8% is the baseline's phrase classification accuracy. The review itself says, under State of the art, that these coincide "only if the decoder is limited to the ten phrases, and the paper does not say". It applies that caveat to the 93.6 comparison but not to the 74.8 comparison that carries the `ahead`.
     - (c) Sec. 4.2 says: "To adjust our system parameters, we use a leave-one-out cross-validation scheme on the given training set. Later on, we apply the system in a leave-one out cross-validation scheme on the whole data". The system was therefore tuned on the 40 training speakers, and those speakers then supply 40 of the 52 folds of the cross-validation that carries the comparison.
     - (d) The "repeat" on the 30-degree view is "approximately 3% more than the baseline" (Sec. 4.2), which is smaller still.
   - Fix: drop the result ground. Rest `ahead` on rule (a) alone: no PCA network in the 137 earlier decoders, with the deciding priors read. Move (b) and (c) into "Where the claims outrun the evidence", where they are a stronger version of the existing "Cross-validation carries the comparison" bullet.

4. **Major: a deciding prior is misdescribed.** Wand et al. 2016 is speaker dependent.
   - Text at fault (M06): "Wand et al. had an LSTM lipreader at 79.6% word accuracy on held-out GRID speakers [8]. What is new is the PCA-filter front end inside that tandem chain, run speaker independent." Reference 8's note repeats "on held-out speakers".
   - Evidence: Wand et al. 2016 Sec. 3 says "speakers 10–19 form the evaluation set" and "All experiments are speaker-dependent, i.e. training and test data for the classifiers were always taken from the same speaker." "Held-out" there refers to speakers held out from hyperparameter tuning, not from training.
   - Fix: "Wand et al. reached 79.6% word accuracy with an LSTM lipreader on GRID, speaker dependent (each speaker trained and tested separately) [8]". Correct the reference note and the notes.json entry the same way.

5. **Minor: "beat the only earlier result" should say "the best earlier result".**
   - Text at fault (Verdict sentence 1, `short`, `standing.basis`): "the only earlier result on the ten OuluVS2 phrases".
   - Evidence: the challenge's preliminary results list two baselines, DCT + HMM at 74.8 and raw pixels + latent variable models at 73.0 (Petridis 2017 Table 1; Petridis BMVC 2017 Table 3).
   - Fix: "the better of the two challenge baselines (74.8% DCT and HMM; 73.0% latent variable models)".

6. **Minor: the cross-validation is described as speaker-wise more firmly than the paper states.**
   - Text at fault: "leave-one-speaker-out cross-validation" (Verdict) and "Leave-one-out over all 52 speakers" (M12 cell).
   - Evidence: the paper says only "leave-one out cross-validation scheme on the whole data, similar to the baseline" (Sec. 4.2). The Fig. 3 caption ("standard deviation across subjects") implies speaker folds but does not say so.
   - Fix: "leave-one-out cross-validation over all 52 speakers, as for the baseline (Sec. 4.2)".

7. **Minor: the Questions miss the tuning overlap.**
   - Evidence: the Sec. 4.2 quote in finding 3(c).
   - Fix: add "Were the parameters tuned on the 40 training speakers held fixed when those speakers served as cross-validation folds on the whole data, and what is the cross-validated score over the 12 test speakers' folds alone?"

8. **Minor: the view-pair selection point overstates the case.**
   - Text at fault: "the pair is singled out after five combinations were scored on test data, with no validation-only choice".
   - Evidence: the frontal plus 30-degree pair is also the best combination in cross-validation ("a sentence accuracy of nearly 83%", Sec. 4.2; Fig. 5). The defect is that no selection set is separate from both evaluations (the cross-validation folds include the test speakers). The pair was not picked on the test set alone.
   - Fix: "the pair is the best of five in both cross-validation and the test set, and neither is independent of the 12 test speakers".

9. **Minor: two prior works carry a "Concurrent" label in their reference notes.**
   - Text at fault: ref 14, "Concurrent; LBP-TOP input; ..."; ref 15, "Concurrent; cited by the target; ...".
   - Evidence: Sui et al. appeared at ICCV 2015 (2015-12) and Ninomiya et al. at Interspeech 2015 (2015-09). Both are before this review's concurrent window (2016-05 to 2017-05), so both are prior. The labels were carried over from a review with a 2016-03 target.
   - Fix: change both notes to "Prior; ..." (refs.json, <slug>.refs.json, .bib, <slug>.json).

10. **Minor: reference notes and the Appendix contain process notes or material from other reviews.**
    - Text at fault:
      - "read for the front-end topic" (refs 12 and 13);
      - "Read earlier for this topic" and "Re-dated" (Appendix);
      - ref 11's "AVLetters same protocol with error bars over random initialisation", which has nothing to do with this review.
    - Fix: say what each work is (for example "Prior; CNN phoneme-posterior visual features in a multi-stream HMM"). Replace "Read earlier for this topic" with "Also read, none with a PCA network:". Drop "Re-dated".

11. **Minor: the Takashima 2015 reference [13] is inconsistent across files and carries no claim.**
    - Bibliographic data: correct. Crossref gives 8 authors (Takashima, Kakihara, Aihara, Takiguchi, Ariki, Mitani, Omori, Nakazono), IPSJ TCVA 7, 64-68, 2015.
    - Inconsistency: <slug>.refs.json and <slug>.json give pid "doi-10.2197-ipsjtcva.7.64", but no such folder exists in the wiki. refs.json, which is the input to the reference build, has no pid for this entry. The reference appears to have been patched after the reference-building step.
    - Use in the review: it is cited only in the Appendix list of works read for the shared topic. Another review read it; this one did not, and the read_fulltext entries say "by": deep-complementary-bottleneck-features-for-visual-speech-recognition. It decides nothing here.
    - Fix: either drop [13] (the M06 absence claim rests on the 137-decoder check, not on it), or rebuild references with refs.json and the outputs agreeing and no pid pointing to a missing wiki page.

12. **Minor: the M06 "Usual approach" gives no count.**
    - Text at fault: the M06 "Usual approach" line, and in the Appendix: "Usual front end: hand-crafted features with an HMM, from the read works; no design count is given."
    - Evidence: the format requires the default design with its count and tier. The shared topic table already holds a mention count (hand-crafted features named in 96 of 122 earlier lip-reading decoders, DCT in 61, dated 2016-03).
    - Fix: re-date that count to this review's 137-decoder prior population, or state the 96 of 122 count with its date and tier in the Appendix. Name the count in plain words in the M06 line.

13. **Minor: the year of Petridis et al. 2019 differs between text and reference list.**
    - Text at fault: "(2019)" in the M06 State of the art line, against "Pattern Recognition Letters, 2020" in ref 3.
    - Fix: "(arXiv 2019; Pattern Recognition Letters 2020)", or 2020 in both places.

14. **Minor: the audit labels the later state-of-the-art timing as prior.**
    - Text at fault: the M06 ten-phrase audit, `state_of_the_art.timing: "prior"` for arxiv-1904.01954. The same value appears in its tally.
    - Fix: set "later" under this review's slug-suffixed key (append-only).

## Checks that passed
- Numbers against the paper:
  - 73.1 frontal sentence correctness, 79.2 for frontal plus 30 degrees, 65.0 for all views (Tables 1 and 3);
  - 17.2 and 30.8 test frame accuracy, 28 phonemes and 12 visemes (Table 2);
  - 15 Gaussians and 4 states per word (Sec. 3); 32,768-dimensional features; 60x90 grey images; 10,000 iterations;
  - "roughly 5%" and the baseline "74%" (Sec. 1, Abstract and Sec. 4.2); "The other views do not show improvements over the baseline" (Sec. 4.2).
- Comparator numbers: 84.5 and 74.8 (Petridis 2017 Table 1); 93.6 (1.0) and max 95.6 (Petridis 2019 Table 1); 96.8 for three views (Sepas-Moghaddam 2021 Table 3).
- Body length: 6,678 characters by the gate (inside 2,500-7,000). English only. No pipeline words before the Appendix.
- `short`: no slot codes, and it leads with the standing.
- M12 is a table cell only, which is correct.

Count: 14 findings (4 major, 10 minor).
