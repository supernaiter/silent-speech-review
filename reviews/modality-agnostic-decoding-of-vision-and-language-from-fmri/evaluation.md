Evaluator: a language model separate from the writer

# Evaluation: modality-agnostic-decoding-of-vision-and-language-from-fmri

Target: wiki pid pmc-13090028-semreps (version of record, eLife 2026, doi 10.7554/eLife.107933). First public version: arxiv-2403.11771 v1 (2024-03-18, ICLR 2024 Re-Align workshop). Version check: the wiki holds both texts. pmc-13090028-semreps/source/text.txt is the eLife version of record with the author response, and arxiv-2403.11771/source/sc_text.txt is the v1 PDF (manifest version "v1"). The review correctly uses the v1 number (0.88) for standing at first public.

Gates rerun by the evaluator: check_review.py gives 0 FAIL, 0 WARN, body 6,941 characters, 9 references. The DOIs of all 8 DOI references match their titles, venues, volumes and pages in Crossref. arXiv 2505.10356 matches Ye et al. (v1 2025-05-15). The ±6-month labels are right: target first public 2024-03-18; Dirani and Pylkkänen 2024-05-28 is [concurrent]; Tang and Huth 2025 and Ye 2025 are [later].

Checked against the sources: 0.88 ViLT (v1 Sec. 3.1, "ViLT: 0.88± 0.03"); 81.86 / 78.15 / 72.52 (VoR Results and author response); 72.47 vs 70.02 and 69.42 (VoR imagery); 0.857 ImageBind, the highest entry in Appendix 2 table 2; the quotes "can leverage the additional training data from the other image modality", "can be attributed to the large training dataset" and "leading to best performance"; the 750-vertex searchlight; three imagined scenes chosen from 20 captions; and the author response to Reviewer 1 ("we are not aware of any work in which brain decoders were trained jointly on multiple stimulus modalities"). The Discussion does present the caption and imagery gains as advantages of a decoder "explicitly trained to pick up modality-invariant patterns", so the review's charge of overreach is supported. Image decoding shows no significant difference (VoR Results, Fig. 5).

## Findings

1. **major: the M03 population of 5 leaves out cross-modal decoders, some of which the target itself cites.**
   - Text at fault: Appendix "After include/exclude decisions on all candidates: 5 prior studies (1 in the collection ...; 4 cited by the target outside it ...)"; M03 "None of the 5 earlier studies trains one decoder ..."; table cell "(4)".
   - Evidence: the inclusion rule says "decoders the target cites that lie outside the collection are added". The target's reference list (article.xml) also includes these cross-modal MVPA decoders:
     - Man et al. 2012, "Sight and sound converge to form modality-invariant representations in temporoparietal cortex": objects decoded across videos and sounds.
     - Jung et al. 2018, "Modality-independent coding of scene categories in prefrontal cortex": scene categories decoded across images and sounds.
     - Liuzzi et al. 2017, "Cross-modal representation of spoken and written word meaning in left pars triangularis", and Handjaras et al. 2016, "How concepts are encoded in the human brain: a modality independent ...": both need an include/exclude decision.

     Earlier decoders that the target does not cite also fall under the rule's wording:
     - Akama et al. 2012, Front. Neuroinform., PMC3426793: mammals vs tools, spoken vs written Japanese words with pictures; "training was performed exclusively on the data of one modality, and testing on the other modality".
     - Oota et al. 2022, arXiv 2204.09564 (finding 2).

     The denominator of every design count and the "None of the 5" absence claim are therefore built on an incomplete population.
   - Fix: add these candidates with include/exclude decisions and their real first-public dates. Recount "trained on one modality, tested on another", "category-level output" and "joint training, item-level" with the new denominator (probably 8 to 9 priors). Update the table count, the M03 Usual approach line and the Appendix.

2. **major: a prior with joint training across presentation formats and per-item scoring is missing, and the "first of its kind" standing needs a narrower qualifier.**
   - Text at fault: Verdict "the paper ... was the first decoder of its kind"; M03 "None of the 5 earlier studies trains one decoder on separate trials of two stimulus modalities and scores individual items in each"; verdict.json standing.basis "No earlier decoder was trained on separate trials of two stimulus modalities and scored per item in each".
   - Evidence: Oota, Arora, Gupta, Bapi, "Cross-view Brain Decoding", arXiv 2204.09564 v1 (2022-04-18), uses the Pereira et al. 2018 Experiment 1 data per view (word+picture, sentence, word cloud).
     - Introduction: "a universal decoder trained across all views provides comparable inference accuracy for each of the views".
     - Methods: at test time "the input to each model can belong to any of the three views", scored by pairwise accuracy per concept against word embeddings.

     This is a prior decoder trained on separate trials of several presentation formats and scored per item in each. It breaks the absence claim as worded. The real remaining difference is that every Pereira view shows the written word, whereas the target pairs a word-free modality (photographs) with text. The authors' own "not aware of any work" statement is also contradicted by it (and possibly by Simanova 2014, finding 3).
   - Fix: read Oota 2022 at its universal-decoder passage, and add it as a prior with a design label. Restate the capability for rule (c) as "one decoder trained on separate trials of a picture-only modality and a text modality, identifying individual items in each". Name Oota 2022 as the closest prior in the Verdict and in M03. Credit the "first" wording to the authors (author response to Reviewer 1) with Oota as a counterexample to its broad form. M03 `ahead` can stand only under the narrowed capability.

3. **major: Simanova 2014 is a deciding prior named in the Verdict but was labelled from its abstract, and the abstract does not support the label.**
   - Text at fault: Verdict "decode two categories [3]"; Appendix "Simanova et al. ... labelled from their abstracts". The audit's design_counts place simanova2014modality under "trained on brain responses to one stimulus modality, tested on another".
   - Evidence: the only quote in notes.json (r4) is the abstract sentence "Modality-independent decoding was implemented by training and testing the searchlight method across modalities." That sentence does not say whether training used one modality or the pooled remaining modalities. A leave-one-modality-out scheme (train on three of the four modalities, test on the fourth) would be joint training on several stimulus modalities. The level would still be category, not item. The evaluator could not reach the full text either: the OUP, MPG PuRe and Radboud copies all returned 403. The label is therefore unverified, not wrong. The rules forbid resting a verdict on a paper that has not been read. Shinkareva 2011 and Fairhall and Caramazza 2013 enter the 4-of-5 count on the same abstract-only basis.
   - Fix: obtain Simanova 2014 (doi 10.1093/cercor/bhs324; Radboud repository handle 2066/115521) and quote its cross-modal training scheme. If it pools modalities, move it into a "joint training, category-level" row and make the item-level qualifier carry the M03 `ahead`. Until it is read, count Shinkareva, Fairhall and Simanova as unclassified on the training scheme and give that number.

4. **minor: Pereira 2018 is described too broadly, and its reading is missing from the audit.**
   - Text at fault: M03 "every format includes the written word and the formats are averaged before training [4]"; Appendix "Read in full: ... [[4]] (deciding prior)".
   - Evidence: the quote the writer used (notes r1) limits the averaging: "For some analyses, including the decoding analyses for experiments 2 and 3, we further averaged the images for each concept across the three paradigms". Experiment 1 keeps paradigm-specific images, which Oota 2022 later decoded per view. The audit's read_fulltext holds only Tang 2023 and Tang and Huth 2025, with no role-"prior" entry for pereira2018universal.
   - Fix: write "for its decoding analyses of experiments 2 and 3 the formats are averaged before training". Add a read_fulltext {pid: pereira2018universal, role: prior, loc, quote} entry.

5. **minor: the first public version claims more than parity.**
   - Text at fault: "The first public version claims only parity with the decoder trained on the correct modality (Sec. 3.1)."
   - Evidence: the v1 abstract says "modality-agnostic decoders perform as well as (and sometimes even better than) modality-specific decoders". Sec. 3.1 says "perform as well as the modality-specific decoders trained on the correct modality".
   - Fix: "The first public version claims parity, 'and sometimes even better' (Abstract), without testing the difference; the version of record adds a significant caption gain ..."

6. **minor: the 0.88 vs 0.857 discrepancy is presented without its spread and across different feature models.**
   - Text at fault: "The best joint score of the version of record, ImageBind 0.857 (Appendix 2), is below the 0.88 of the first public version (Sec. 3.1) ..."; Question "Why is the best joint accuracy 0.88 in the first public version and 0.857 in the version of record?"
   - Evidence: v1 reports "ViLT: 0.88± 0.03" (95% CI), so 0.857 lies inside the v1 interval. The two numbers also come from different models. The like-for-like comparison is ViLT: 0.88 in v1 against 0.839 in the version of record (Appendix 2 table 2, vilt fused_mean, its best ViLT variant). That drop of 0.041<!--calc--> exceeds the v1 half-interval.
   - Fix: compare ViLT with ViLT (0.88 ± 0.03 against 0.839), state the v1 interval, and keep the pipeline-change question. Leave the ImageBind 0.857 in standing.paper as is.

7. **minor: an inference is marked as arithmetic.**
   - Text at fault: "so the choice probably used the test stimuli and favours the joint decoder<!--calc-->."
   - Evidence: no arithmetic is involved. `<!--calc-->` is reserved for the reviewer's own calculations. The sentence is an inference from Appendix 2 naming no split; its "probably" wording is right.
   - Fix: remove the calc marker.

8. **minor: the ANOVA design is stated as fact beyond the text.**
   - Text at fault: "tested with ANOVAs that pool all feature models of six subjects as observations."
   - Evidence: the paper says "two repeated measures ANOVAs (grouping the data by subject) ... taking into account the results for all features and all subjects". Whether feature models enter as independent replicates within subject is not stated. The review's own Question 3 asks exactly this.
   - Fix: "... tested with repeated-measures ANOVAs over all feature models and subjects, which treat feature models as repeated observations within subject (Results, Imagery decoding)". Alternatively, keep the claim only as the question.

9. **minor: the slot verdicts disagree with the review's own descriptions (M01, M12).**
   - Text at fault: M01 row "Viewing images and reading captions in alternation, cross-modal one-back task | Passive viewing or reading of one stimulus modality | standard"; M12 row "feature variant chosen by best score | Held-out test set with selection on training data | standard".
   - Evidence: in both rows the paper departs from the stated usual approach, yet the verdict is `standard` with no audit (matched null). For M01, Reviewer 3 calls the cross-modal one-back "a relatively novel paradigm" (VoR, Reviewer 3 recommendations), and the authors list it as a confound (Limitations). For M12, the review itself argues that selection probably used test data.
   - Fix: either rewrite the "Usual approach" cells so that `standard` follows (e.g. M01 "Task-engaged viewing or reading; one-back common"), or give a reason. For M12, keep `standard` only if the review says the selection issue does not reach the rule for `behind`.

10. **minor: the later work Ye 2025 is understated in the State of the art line.**
    - Text at fault: "a 2025 brain-to-text router uses three fMRI datasets with one stimulus modality each [8]".
    - Evidence: notes r6 confirms "three different modality-specific datasets induced by visual (NSD), textual (Pereira), and auditory (Huth) stimuli". Ye et al. train one model across those datasets, so it is a later joint training across stimulus modalities, though across different subjects.
    - Fix: "a 2025 brain-to-text model is trained jointly on three single-modality fMRI datasets (images, text, speech) from different subjects, with no subject seeing both modalities [8]."

11. **minor: the Appendix and JSON contain process notes.**
    - Text at fault: Appendix "Read in full: [[2]] (deciding prior, at the matching passage)"; "Shinkareva et al., Fairhall and Caramazza, Simanova et al. and Dirani and Pylkkänen labelled from their abstracts"; extra.json and <slug>.json verification_status "... are labelled from their abstracts."
    - Evidence: "Read in full ... at the matching passage" contradicts itself. Statements about how deeply sources were consulted are process notes, which writer_lessons bans in JSON values and Appendix parentheticals. Once finding 3 is fixed, the abstract-only labels should be gone anyway.
    - Fix: list [2] under "read at the matching passage" separately from the papers read in full. After reading the deciding priors, drop the "labelled from their abstracts" sentences, or report the affected studies as unclassified on the design in question.

Count: 11 findings (3 major, 8 minor).
