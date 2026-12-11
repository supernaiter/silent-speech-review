Evaluator: a language model separate from the writer

# Evaluation: unsupervised-clustering-and-ensemble-learning-for-classifying-lip-articulation-in-fingerspelling (pmc-12196818-lipfinger)

Work dir: /home/user/lw/unsupervised-clustering-and-ensemble-learning-for-classifying-lip-articulation-in-fingerspelling/ (local fallback for the mount work dir).

Sources checked: target JATS text (wiki `papers/pmc-12196818-lipfinger/source/sc_text.txt`, sha256 matches extra.json); the released notebook `new_classification.ipynb` from github.com/NurzadaEnu/Lip-reading (raw file, outputs read cell by cell, cells counted from 0); Petridis et al. (arxiv-1904.01954), Papadimitriou and Potamianos (isca-papadimitriou24-fingerspell), Hilder et al. (isca-hilder10_avsp); M12 population members arxiv-1601.05861, arxiv-1709.00572, arxiv-1810.03414, w2812118123-iasiss; arxiv-2505.13784; Crossref for all five DOIs.

Confirmed as correct (no finding): the notebook claims. Cell 8 selects `['Aurika2', 'Nazerke1', 'Nazerke2']` out of five NEW_MANUAL folders (cell 7). Cell 14 gives `(1422,)` and cell 15 a stratified `train_test_split(..., random_state=42, stratify=y)` with 356 test clips, so test signers are in training. The Random Forest report (cell 22) shows support 136 for class 4 (136/356 = 38.2%), macro recall 0.70, class-0 recall 0.48 and accuracy 0.75. Decision Tree accuracy is 0.62 on test clips (cell 18). Groups are fixed per letter (cell 9). The paper states 4,200 recorded and 4,000 clustered clips (§3.1, §3.2). Petridis 36.8% (AVLetters2, speaker-independent 5-fold, raw images, Table 4) and Papadimitriou 64.85% ("Ours Hand", ChicagoFSWild, Table 2) are quoted correctly. Hilder k = 58 chosen with SC, DI and DBI (Sec. 3.4) is correct. M08 counts (fixed map 10 of 19, data-driven 9 of 19, 3 on visual features or trajectories) match the audit. The 9 of 19 count matches the M08 audit's candidate decisions, and the M08 `standard` verdict holds. All five DOIs resolve to the stated titles, venues and years. Body is 6,820 characters with no banned wording before the Appendix. `short` has no slot codes.

## Findings

### 1. (major) M12 "usual approach" presents the target as departing from a design it actually follows
Text: table row M12 "Held-out repetitions or speakers (18)"; §M12 "**Usual approach:** 18 of 22 earlier isolated-letter lip-reading studies split by held-out repetitions or speakers, 7 by held-out speakers".
Evidence: the target's random stratified clip split over repeated clips of the same signers (cell 15) tests unseen repetitions of seen speakers. That is what a held-out-repetition split tests too. In the review's own design counts, speaker-dependent splits are the majority: 11 held-out repetitions plus 1 random clip split = 12 of 22. Speaker-independent splits are a minority (7 of 22, and fewer after finding 2). Lumping repetitions with speakers into "18" makes the target look as if it breaks with 18 of 22 studies. In fact it sits with the speaker-dependent majority. The `behind` verdict can still stand, because there are at least 3 speaker-independent precedents and the §5 "across different performers" claim needs one. But the comparison with the usual approach is wrong.
Fix: rewrite the usual approach as "speaker-dependent test split (held-out repetitions or random clips), 12 of 22 (or the corrected figure); speaker-independent, 5 of 21". Say the target follows the speaker-dependent majority. Rest `behind` explicitly on the speaker-independent precedents plus the §5 claim. Change the table cell and slots.json `field`/`matched` to match.

### 2. (major) Held-out-speaker count of 7 includes two studies that do not qualify
Text: Verdict "7 of 22 earlier isolated-letter lip-reading studies test on held-out speakers"; §M12 "7 by held-out speakers"; Appendix "held-out speakers 7"; verdict.json position and <slug>.json expert_take_long carry the same figure.
Evidence:
- arxiv-1601.05861 (MKPLS) runs AVLetters only under the speaker semi-dependent protocol ("Table 4: SSD speech recognition on AvLetters"). Its speaker-independent test is on OuluVS phrases only ("Table 2 show the SI speech recognition accuracy for OuluVs"). For letters it is a held-out-repetition study.
- w2812118123-iasiss is not an isolated-letter decoder. Its "Multi-speaker (MS) and speaker-independent (SI) tasks are performed over CUAVE database" are digits and phones, and AVLetters appears only in its related work.
Corrected: held-out speakers 5 (isca-cox08_avsp, arxiv-1709.00572, arxiv-1810.03414, arxiv-1904.01954, t:cruz2018filipino). The prior population is 21, and held-out repetitions become 12. The `behind` rule (at least 3) is still met.
Fix: correct the counts in the Verdict, §M12, the Appendix, verdict.json, <slug>.json and slots.json. Add slug-suffixed corrections in the M12 audit, without touching the published keys.

### 3. (major) "Best" held-out-speaker letter result is contradicted inside the review's own population
Text: ref 2 note "best visual-only isolated-letter result on held-out speakers (AVLetters2)"; §M12 "**State of the art:** 36.8% for visual-only isolated English letters on held-out speakers"; "7 earlier studies hold out speakers, the best of them read [2]".
Evidence: arxiv-1810.03414 (Dense Multimodal Fusion, first public 2018) is in the M12 population labelled "held-out speakers". On AVLetters2 it trains on four speakers and tests on the fifth ("we use the letters spoken by four people for training and the rest for testing"). With visual input only it reports CorrRNN 60.17 and DMF 75.87, both above 36.8%. arxiv-1709.00572 (XFlow) reports 89.6% audio-visual on AVLetters with leave-one-person-out folds. These are not like-for-like: DMF trains with audio, uses one held-out speaker rather than 5 folds, and may classify frame-level inputs. Even so, the unqualified word "best" is false, and the behind rule's "best one read" is not shown for this population.
Fix: give the condition that makes 36.8% the best: "trained and tested on video only, 5-fold speaker-independent protocol". Name DMF 75.87% (audio used in training, one held-out speaker) as the excluded higher figure, with the reason. Alternatively, record DMF as read.

### 4. (major) Missed sign-language mouthing precedents, prior and concurrent
Text: Verdict "although a mouth stream had been fused into fingerspelling recognition before [5]"; M08 and M12 populations, which contain no sign-language mouthing work.
Evidence: Pham and Avramidis, "Transfer Learning from Visual Speech Recognition to Mouthing Recognition in German Sign Language" (wiki arxiv-2505.13784, FG 2025; arXiv v1 May 2025, within six months of 13 June 2025, so [concurrent]). It classifies mouthing clips with a random 8:1:1 clip split ("split it into training, validation and test sets in an 8:1:1 ratio"). It cites Koller, Ney and Bowden, "Read my lips: Continuous signer independent weakly supervised viseme recognition", ECCV 2014, pp. 281-296, which it describes as "the first use of viseme recognition ... within the context of sign language recognition". Koller 2014 is the nearest earlier design to the target on all three points the review argues. It recognises grouped mouth-shape classes (visemes) from signers' mouthing (M08). It tests on signers not seen in training (M12). It shows that lip cues had been used in sign recognition 11 years earlier (overreach paragraph). It is stronger evidence than Parelli [5], which the review cites only through a table label in [3] (finding 12).
Fix: add Koller et al. 2014 as a prior. It has no record in the collection, so label it through Pham and Avramidis's citation. Add Pham and Avramidis as [concurrent]. In M12, state that signer-independent evaluation of sign mouthing dates from 2014. In the Verdict, replace or supplement [5] with Koller 2014.

### 5. (minor) M12 state-of-the-art cell filled for a different task, and the year is inconsistent
Text: table "36.8% letters, held-out speakers (2019) [[2]]"; slots.json M12 `sota`; §M12 "(2020)".
Evidence: the review itself says the target "has no shared measure with earlier work". The target scores five Kazakh letter groups from fingerspelling mouthing, and [2] scores 26 English spoken letters. The format rule allows a state-of-the-art cell only for the same task and condition. The year is 2019 in the table and slots.json but 2020 in the section; first public is arXiv v1, April 2019.
Fix: set the cell and slots.json `sota` to "–". In the section write "(arXiv 2019; journal 2020)".

### 6. (minor) M08 "State of the art" line is off-component
Text: "**State of the art:** Signer-independent fingerspelling reaches 64.85% letter accuracy on ChicagoFSWild from the hand stream [[3]] (2024)".
Evidence: M08 is about output units, meaning how letter groups are formed. A hand-stream fingerspelling accuracy says nothing about grouping visual classes.
Fix: state that no lip-only fingerspelling result on grouped letters exists, and keep [3] only as context in the Verdict standing. Or cite the strongest data-driven viseme-set result in the M08 population.

### 7. (minor) "the same way" overstates the match with Hilder et al.
Text: Verdict "Hilder et al. built visual units the same way in 2010".
Evidence: Hilder et al. cluster automatically segmented AAM gestures of one speaker with CLUTO graph-based clustering over pairwise DTW costs ("the graph-based clustering algorithm results in the best clustering"). They build no recognizer. The target runs TimeSeriesKMeans with DTW/SoftDTW on letter-labelled landmark-distance clips.
Fix: "Hilder et al. used the same two ingredients in 2010: a DTW cost on lip trajectories and a silhouette-based choice of cluster count."

### 8. (minor) Test-leakage sentence states an inference as fact
Text: "4,000 clips entered clustering (§3.2) and the test clips are among them, so the test measures recovery of a partition chosen on the test clips themselves."
Evidence: the clustering code is not in the scored notebook, and the classification data load from the NEW_MANUAL folders. That the scored clips are a subset of the 4,000 clustered clips is implied by §3.2 but not shown. The labels are also letter-level groups, so the leak is in choosing the grouping, not per-clip labels.
Fix: "If, as §3.2 implies, the scored clips are among the 4,000 clustered, the grouping was chosen with the test clips."

### 9. (minor) Scored data probably come from two people, and the code excludes a third letter
Text: "three of five recording sets"; "1,422 clips, three recording sets".
Evidence: cell 7 lists NEW_MANUAL folders Aurika1, Aurika2, Nazerke1, Nazerke2 and SP2. The selected Aurika2, Nazerke1 and Nazerke2 suggest two signers, which is an inference from folder names. Cell 9 also drops `out_lcass = ['I2', 'MZ', 'TV']`, three letters, whereas §3.2 excludes only the two hardness and softness signs.
Fix: optionally add "apparently two of the five interpreters (folder names)" and the I2 exclusion as a further mismatch between the data described and the data scored.

### 10. (minor) Missed internal inconsistency in the cluster-count choice
Evidence: Table 2 gives a mean silhouette of 0.43 at 5 clusters (above 0.42 at 6), but Table 3 says that at 5 clusters "Clustering quality declines; group boundaries begin to merge". The Table 3 note says quality was "assessed visually and through classification performance". So the grouping was chosen partly on classification results, which adds to finding 8.
Fix: add one bullet under "Where the claims outrun the evidence".

### 11. (minor) Decision Tree inconsistency misdescribed
Text: "The Decision Tree is 63% "on the training dataset" in §3.3 but 62% in Table 4".
Evidence: §3.3 itself gives both "63% accuracy on the training dataset" and later "the Decision Tree classifier achieved 62% accuracy on the training set". The code's 0.62 is on test clips (cell 18).
Fix: "§3.3 gives the Decision Tree 63% and 62% 'on the training set'; the 62% in Table 4 is a test-clip value in the code."

### 12. (minor) Verdict rests a point on a paper that was not opened
Text: "a mouth stream had been fused into fingerspelling recognition before [[5]]".
Evidence: Parelli et al. has no record and is not in papers_read. The claim rests on the label "Hand/Mouth & 2D/3D Skel." in Table 2 of [3].
Fix: write "as tabulated by [3]" in the Verdict, or replace it with Koller 2014 (finding 4).

### 13. (minor) Notebook cell references need a counting basis
Text: "(cells 8, 14, 15)", "(cell 9)", "(cell 22)".
Evidence: the cell numbers are 0-based positions, but the notebook's execution counts differ (position 8 shows In[4], position 22 shows In[16]). A reader opening the notebook will look for In[8].
Fix: say once "notebook cells counted from 0", or cite execution counts.

### 14. (minor) M08 keyword set bounds the 9 of 19 count
Text: Appendix "45 unique studies by title keyword match (visem, lip shape, mouth shape, visual unit)".
Evidence: title-only matching misses synonyms such as lip gesture, mouth gesture, mouthing, articulatory class or pattern, visual phoneme and lip pattern. The unit Koller 2014 used (finding 4) is also absent from the population. The count is correct for these terms, but the novelty sentence ("not new against the Appendix population") depends on them.
Fix: widen the terms, or keep the claim bounded and add the synonyms you tried.

### 15. (minor) `<!--calc-->` placement
Text: "holding 38% of test clips<!--calc-->, so it has ...".
Evidence: the house rule puts the marker before the sentence's full stop.
Fix: move the marker to the end of the sentence, or split the sentence.

Count: 15 findings (4 major, 11 minor).
