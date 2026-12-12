Evaluator: a language model separate from the writer

# Evaluation: Lip Reading Using Committee Networks With Two Different Types of Concatenated Frame Images

Wiki pid: doi-10.1109-access.2019.2927166. Work dir: /home/user/lw/lip-reading-using-committee-networks-with-two-different-types-of-concatenated-frame-blocks/.
I checked these against the target PDF (page images of Tables 2-6 and Figs. 5-6): the source text, the wiki texts of arXiv 1709.00443, 1904.01954, 1701.05847, AVSP 2017 Sterpu and AVSP 2008 Lucey, the published topic table components/M06/lip-landmark-geometric-stream.json (origin/main), the arXiv version histories, and Crossref.
Gate: check_review.py gives 0 FAIL, 0 WARN, body 6,897 characters.

## Checks the caller asked for

- (1) Title. The PDF reads "Concatenated Frame Images". The displayed `#` title, reference [1] and the .bib entry all use "Images", so they are correct. No major. The slug, and the record title in the wiki manifest, still say "Blocks". The only place the review package mentions that is a process note in extra.json (finding 7).
- (2) Standing. The test protocol matches: both use 40 training speakers and 12 test speakers. Petridis BMVC 2017 splits its 40 training speakers 35/5 for validation, while the target trains on all 40, so the prior had less training data, not more. The camera view is inferred, not matched: the target never names one. Its limitation on near-frontal faces (Sec. III-C) and its frontal comparison rows make frontal very likely. I checked Fung and Mak's 87.6 separately (frontal). The 0.9-point gap lies inside the prior's 1.1-point SD, so the review overstates how certain the result is (finding 4). The 93.6% (1.0), max 95.6, is in Table 1 of 1904.01954. v1 is dated 2 Apr 2019, v4 9 Jul 2019, and the abstract is the same across all four versions. The target was received 26 Apr 2019 and published 8 Jul 2019, so [concurrent] is correct. The same Table 1 lists an OuluVS2-only prior the review never names (finding 5).
- (3) M12. The 4 of 6 checks out against the audit: ICASSP 2017 30/10, BMVC 2017 35/5, AVSP 2017 35/5, Zimmermann 2016 cross-validation; 2 not classified. Three of the four come from one group, and M12 uses a different denominator (6) from M03/M06 (9). Both are explained only partly (finding 8). On test-speaker selection: the paper names no validation split, and Table 4/Fig. 5 drive the choices. The review states this as a fact, though it is a strong inference (finding 9).
- (4) M05 `not reported` is correct: the view is never stated. verdict.json `basis`, however, asserts "same ... view" (finding 6). The review built a new OuluVS2-only topic and left the published M06 lip-landmark-geometric-stream table alone. That table's candidates include the closest prior to the paper's central claim (finding 1).

## Findings

1. **major.** The closest prior is missing, and the new topic does not reconcile with the published table.
   - Text: "Neither half is new." The evidence offered is [4] (raw + difference images) and [5]. The Appendix topic is "M06, OuluVS2 phrase front-end representation".
   - Evidence: Lucey et al. 2008, "Patch-based analysis of visual speech from multiple views" (AVSP 2008, wiki isca-lucey08_avsp), states in its abstract: "fusion of holistic and the best patch based features further improves visual speech recognition performance, compared to either feature set alone". That is the target's own committee claim (whole-mouth plus patch beats either alone), shown 11 years earlier. Lucey's patches are a grid over the ROI, not landmark-centred.
   - The paper is a candidate in the published components/M06/lip-landmark-geometric-stream.json. That table also carries a design count "landmark-centred patches replacing the mouth crop: prior 0" under the landmark-guided review's keys. The target is the first such design in the collection and is not appended there.
   - Limiting the population to OuluVS2 papers excludes any prior on another corpus by construction. The Appendix does not justify that narrower boundary for a design question about the input representation.
   - Fix:
     - Cite Lucey 2008 [prior] in the M06 section and the Verdict as the first holistic-plus-patch fusion.
     - Append slug-suffixed keys (decision, design and period for the target) to the published lip-landmark-geometric-stream table.
     - Either widen the M06 design population beyond OuluVS2, or justify the OuluVS2 boundary in the Appendix.

2. **major.** The review misstates what Sterpu and Harte 2017 found.
   - Text: "Patch active appearance models built from 17 x 17 pixel neighbourhoods of the landmarks already outperformed holistic appearance for lip reading [5]."
   - Evidence (isca-sterpu17_avsp, Sec. 4.1-4.2): Patch AAMs beat Holistic AAMs in fitting convergence. In recognition, only the Holistic no-op model was lowest; "The other three models perform similarly" (Holistic SIFT ≈ Patch), all at about 25%, which is "significantly lower than DCT".
   - The M06 `standard` verdict survives, because landmark-patch appearance still existed as a lip-reading feature, but the sentence is wrong.
   - Fix: "Patch active appearance models (17 x 17 pixel neighbourhoods of the landmarks) were already used as lip-reading features; they fitted better than holistic models but recognised no better than holistic SIFT and below DCT [5]."

3. **minor.** Correct, no action needed. The title is right in the displayed heading, ref [1] and the .bib ("...Concatenated Frame Images", as in the PDF and on the DOI landing page).

4. **minor.** The standing reads as more certain than the data allow.
   - Text: "was below the best earlier comparable result, 91.8% mean of 10 runs" (Verdict); `at_publication: "below the best"`.
   - Evidence: 91.8 carries SD 1.1 (1709.00443 Table 2). The target's 90.9 ±0.7 is a mean over committee draws from one pool of ten networks. A 0.9-point gap is within one SD of the prior.
   - Fix: add "0.9 points below, within that model's 1.1-point run spread", or phrase it as "not above the best earlier result". Keep the direction.

5. **minor.** A stronger OuluVS2-only prior goes unnamed.
   - Evidence: Table 1 of 1904.01954, which the review read, lists Han et al. 2017 (ICIP), "Multitask CNN + BLSTM", max 95.0. It was trained on all OuluVS2 views with no external data. The 0.6-point gain in 1904.01954's abstract (95.6 vs 95.0) is measured against it.
   - Multi-view training is a different training-data condition, so 91.8 can stay as the matched prior.
   - Fix: name Han et al. 2017 (outside the collection, cited through 1904.01954) in the Appendix as excluded for multi-view training, and say so once in the standing basis.

6. **minor.** The standing basis contradicts M05.
   - Text: verdict.json `basis`: "Same corpus, split, view and data restriction".
   - Evidence: M05 is `not reported`, and the Verdict says "The camera view is not stated". The 40-speaker training set is also split 35/5 in the prior.
   - Fix: "Same corpus, test speakers and data restriction; frontal view inferred from the paper's comparison rows and its near-frontal limitation (Sec. III-C)."

7. **minor.** Process notes in JSON.
   - Text: extra.json `verification_status`: "...the collection record title says Concatenated Frame Blocks."; "...were read from the page images ... are plot readings"; "...are outside the collection; ... taken from the target and from Petridis et al. 2017 Table 3."
   - Evidence: under writer_lessons these are process notes. The last item is also partly wrong, because Fung and Mak 2018 is not in Petridis 2017 Table 3: that table predates it.
   - Fix: drop the title note; reword to plain facts ("Fig. 5 and Fig. 6 values are approximate plot values"); attribute Fung and Mak's frontal 87.6 to their own paper or the target.

8. **minor.** The M12 count needs qualifying.
   - Text: "4 of the 6 earlier OuluVS2 phrase decoders in the collection hold out validation speakers or cross-validate".
   - Evidence: 3 of the 4 are Petridis et al. (ICASSP 2017, AVSP 2017, BMVC 2017), which is one group's practice. The denominator (6) differs from M03/M06 (9) because the three outside-collection decoders are unclassified. This is stated only implicitly.
   - Fix: add "(three from one group; the three decoders cited from outside the collection are unclassified)". The behind rule (≥3, best read: BMVC 2017) is still met.

9. **minor.** An inference is stated as fact.
   - Text: "the landmark subset and the committee size were chosen on the test speakers"; "because that subset scored best on the test speakers".
   - Evidence: the paper names only training and test speakers (Sec. III) and justifies J = 16 and eight members by the Table 4 and Fig. 5 accuracies. It never labels these explicitly as test accuracies.
   - Fix: "with no validation split named, the landmark subset and committee size were chosen on the reported test accuracies (Table 4, Fig. 5)."

10. **minor.** The Fig. 6 bullet is tilted.
    - Text: "rests on Fig. 6, where 5 of the 12 test speakers score below the better single network."
    - Evidence, from my reading of the bars: speakers 15, 26 and 34 are within about 0.5-1.3 points of the better single network. Only 43 (about 97 vs 99) and 51 (about 77 vs 79) are clearly below. The authors' wording is "higher than or comparable to".
    - Fix: "5 of the 12 test speakers score below the better single network, two of them by about 2 points; the committee is clearly above it for only 5."

11. **minor.** The reference label is duplicated.
    - Text: ref [3]: "Concurrent; Table 1 ... [concurrent]".
    - Fix: keep one label.

Checked with no fault found:
- Numbers: 90.9 ±0.7, 85.6, 81.1, 87.6 (Table 6); 86.9 and 83.9 (Table 2); 83.9, 89.1 and 80.7 (Table 4); the ranges 87.2-90.6 and 85.0-88.6 (Table 5); 377 MB, 1.684 GFLOPs, 4 MB × 8 and 0.134 × 8 (Table 3); Fig. 5 at about 90.9 and 90.1.
- The 84.5% in [4] with its 30/10 split.
- The calc values 2.7 and 0.9.
- DOIs for [1], [5], [6], [7] and [8], and arXiv titles for [2], [3], [4] and [9].
- The prior, concurrent and later labels.
- The `short` line, which has no slot codes.

Count: 11 findings (2 major, 9 minor).
