# Evaluator: a language model separate from the writer

Review: deep-complementary-bottleneck-features-for-visual-speech-recognition (Petridis & Pantic, ICASSP 2016, doi:10.1109/ICASSP.2016.7472088). Date: 2026-12-03.
Checked against: target `papers/doi-10.1109-icassp.2016.7472088/source/sc_text.txt`; Takashima et al. 2015 publisher PDF (J-STAGE, sha256 9bd57e69…5b0b, same file as sources.json); `iccv15-sui_dboltzmann`, `w2076462394-ngiamavsr`, `arxiv-1904.01954` source texts; Crossref for every DOI; the four audits, pop.json and population.py.

Severity: Major = changes a Verdict sentence, a slot position or a key factual claim; Moderate = a misstatement, missing condition or rule breach that needs a fix; Minor = wording, consistency or completeness.

Totals: 3 Major, 8 Moderate, 7 Minor (18).

## Findings

### 1. Major: "one run each" is stated as a fact the paper does not give
- Location: Verdict ("from one run each (Table 1)"); Where the claims outrun the evidence, Complementarity ("one run"); M12 heading ("one run"); 13-components table M12 ("Repetition splits, one run"); slots.json M12 choice; verdict.short ("is one run"); row `en.key_result` ("one run each") and `en.limitations` ("from one run").
- Evidence: Table 1 and Sec. 4.2 do not state the number of runs or seeds. The writer's own notes entry t20 records that "No random seeds or repeated training/evaluation runs are reported". Questions for the authors asks "How many runs stand behind each Table 1 cell", which contradicts stating one run as fact.
- Fix: replace with "with no repetition or spread reported (Sec. 4, Table 1)" everywhere (table cell: "Repetition splits, no spread reported"). This is about the same length.

### 2. Major: the strongest confound of the complementarity claim is missed (DBNF-C is better on its own, and the size was tuned only for the proposed variant)
- Location: M06 body and Where the claims outrun the evidence, Complementarity.
- Evidence: Table 1 gives DBNF-C alone 78.0 vs DBNF alone 75.8 (OuluVS) and 48.5 vs 44.6 (AVLetters). The gain from DCT injection alone (+2.2, +3.9) is as large as or larger than the gain after concatenation with DCT (+2.0, +2.7). So the data fit "the injected DCT input gives a better-trained bottleneck" as well as "the bottleneck becomes complementary"; the paper (Sec. 4.4: "The joint training reduces the redundant information ... and makes them more complementary") has no test that separates the two. Second, Fig. 2 plots only DBNF-C and DCT + DBNF-C over bottleneck size, and the size of 50 was picked where DCT + DBNF-C peaks (Sec. 4.3: "In both cases the maximum is achieved when the bottleneck size is 50 ... and this is the size used in subsequent experiments"). The DBNF and DCT + DBNF baselines were run at that size and never tuned (Table 1 caption: "The bottleneck size is set to 50"). Selection on the test set (Sec. 4.1 has only training and test sets) therefore favours only the proposed variant, and that bias goes straight into the 2.0 and 2.7 point gains.
- Fix: in Complementarity, replace "one run, size picked on test" with: "no spread is reported; DBNF-C alone also beats DBNF alone (78.0 vs 75.8, 48.5 vs 44.6, Table 1), so complementarity is not separated from a better-trained bottleneck; size 50 was chosen on test for DCT + DBNF-C only (Sec. 4.3, Fig. 2), and the baseline was not tuned". To keep the length, drop the M06 sentence "two single runs differ by about 1.7 points SD (inference)" (see finding 11).

### 3. Major: the Verdict attributes the use-time DCT concatenation to the priority rebuttal, although the authors credit Sui et al. for it themselves
- Location: Verdict sentence 2 ("Its priority claim fails: ... and DCT concatenated with bottleneck features at use time is the design of Sui et al. [3]"); M06 body ("Use-time DCT concatenation is Sui et al.'s").
- Evidence: Sec. 1 of the target says: "Sui et al. [8] ... the bottleneck features were concatenated with Discrete Cosine Transform (DCT) features and fed to an HMM." The authors claim novelty only for pixels (Abstract) and for "DBNFs directly from pixels which are also complementary to DCT features" (Sec. 1). Sui's use-time concatenation does not contradict either claim. The rules say to credit what the authors state before criticising it. Only Takashima et al. 2015 rebuts the pixel claim.
- Fix: in the Verdict, end the rebuttal at [2] and write "use-time concatenation with DCT is Sui et al.'s design, as the authors state (Sec. 1) [3]". In M06, add "as the authors note (Sec. 1)".

### 4. Moderate: the comparison with Ngiam et al. in the Verdict and verdict.short drops its conditions and the authors' own concession
- Location: Verdict ("58.1%, is 6.3 points below a 2011 autoencoder (inference)"); verdict.short and `en.summary` ("58.1% trails 2011 AVLetters work").
- Evidence: Ngiam's 64.4% (Table 1a, "± 2 s.d." over initialisation) uses unlabelled AVLetters2, Stanford and CUAVE data for feature learning, and a linear SVM on features pooled over the whole utterance (Ngiam Sec. 4.2). The target itself says its result "is worse than the results reported by Ngiam et al. [6]" and that "the comparison with these works is not fair" because of the external data (Sec. 4.4). As written, the Verdict presents the authors' own caveat as the reviewer's finding and compares unlike setups.
- Fix: write "6.3 points below Ngiam et al.'s autoencoder, which adds unlabelled external video, a gap the authors concede (Sec. 4.4)". A cleaner same-condition yardstick is Zhao et al. 2009 (LBP-TOP + SVM, 58.85% on the same split, as listed in [4] Table 1a and [5] Table 3), which the authors call "similar" (Sec. 4.4). In verdict.short, replace "58.1% trails 2011 AVLetters work" with "58.1% is below 2009–2014 results on the same AVLetters split".

### 5. Moderate: the population is given as 975 studies, but the decoder population is 869
- Location: Appendix, first paragraph ("1,359 ledger folders and 975 unique studies by pattern match"). The same 975 appears per topic as "pattern match 975 unique studies".
- Evidence: 122 + 19 + 727 + 1 = 869, not 975. pop.json has 1,342 merged studies, of which 473 were removed (list 105, recognizer-term filter 368). That leaves 869 decoders plus the target. The figure 975 is the raw ledger string-match count before merging and non-decoder removal.
- Fix: "975 unique studies by ledger pattern match; after version merging and non-decoder removal, 869 decoders: prior 122, [concurrent] 19, [later] 727, 1 date unresolved". The per-topic "pattern match 975" can stay as the ledger tally, labelled as such.

### 6. Moderate: priors in the target's own reference list that are missing from the ledger are not named
- Location: Appendix (it names only Takashima [2] and Sui [3] as citation-tracked).
- Evidence: the target cites:
  - Zhao et al. 2009 (ref [10]; LBP-TOP, 58.85% on the same AVLetters split per [4] Table 1a and [5] Table 3), a prior result above the target's 58.1% with no external data;
  - Matthews et al. 2002 (ref [9]; the protocol's origin, 44.6%);
  - Huang & Kingsbury 2013 (ref [5]; a deep belief network predicting HMM-state posteriors, which bears on the M02 "HMM-state targets" design);
  - Pei et al. 2013 (ref [17]; different protocol).

  None of these is in the wiki (no manifest matches), and none is named in the review. The rules require naming such priors, described through the target's citation and labelled.
- Fix: add one Appendix sentence: "Priors cited by the target and absent from the ledger: Zhao et al. 2009 (58.85%, same split, via [4]), Matthews et al. 2002, Huang and Kingsbury 2013 (HMM-state targets), Pei et al. 2013 (different protocol)." This adds about 200 characters, which is within the Appendix and outside the body limit.

### 7. Moderate: the absence claim "0 of 122 inject DCT" rests on one narrow regex with no recall sample
- Location: Verdict ("0 of 122 prior lip-reading decoders, pattern match, Appendix"); M06 body; slots.json M06 note.
- Evidence: the M06 audit has `fulltext_pattern: null` and `recall_sample: []`. The count comes from `features_injected_into_hidden_layer` = `(append|concatenat|inject|add|feed)\w*[^.]{0,100}(to|in|into|at) the (bottleneck|hidden|middle|intermediate) layer`, which misses wordings such as "joint training with DCT" or "auxiliary input". The known-item recall of 5 of 5 measures the population, not this design. The two closest priors (Takashima 2015, Sui 2015) are outside the 122. Read separately, neither injects DCT: Takashima integrates audio and visual bottleneck features after extraction (Sec. 6.3), and Sui ICCV 2015 concatenates after the DBM (Sec. 3.6). The rules require the full-text step with a recall sample for an absence claim. The conclusion is probably right, but it lacks that support.
- Fix: run `--fulltext-pattern` with a broader injection and joint-training pattern, read the recall snippets, and report the figure in the Appendix. Alternatively, state the absence against the named read priors: "none of the 122 (pattern match) nor [2], [3], [6], [8]".

### 8. Moderate: [2] is counted inside the 122 in M02
- Location: M02 Usual approach ("8 name forced-alignment frame labels, as in [7] and [2]").
- Evidence: Takashima et al. 2015 is not in the wiki or in pop.json. The audit lists it as citation-tracked, and the 8 prior PIDs are Noda 2014, the Noda journal version, tcyb.2013.2250954, xue05 and saenko, among others. The sentence implies [2] is one of the 8.
- Fix: "8 name forced-alignment frame labels, as in [7]; [2] (citation-tracked) also uses them". This is about the same length.

### 9. Moderate: the forced-alignment criticism ignores that AVLetters has no audio
- Location: Verdict, last sentence ("no comparison with forced-alignment labels"); M02 "Usual approach" framing.
- Evidence: Ngiam Sec. 4.2 says: "As the raw audio was not available for this dataset, we used it for evaluation on a visual-only lipreading task". The target states there are no viseme labels (Sec. 3). Forced alignment was possible only on OuluVS. The testable gap is the one in notes t54: no bottleneck features are reported before fine-tuning, so the targets have no measured effect.
- Fix: in the Verdict, write "The k-means targets (M02) are not compared with autoencoder-only or utterance-label training, and the LSTM (M06) is not compared with an HMM (Table 1)". This is about the same length.

### 10. Moderate: process wording and banned words in the JSON fields
- Location: slots.json notes for M01, M05, M07, M08 and M11 ("Inherited."), which flow into `<slug>.json`. extra.json / `<slug>.json` `verification_status.open_items`:
  - "read_fulltext entries inherited from the two reused published topic tables"
  - "check_review read-budget WARN, if shown"
  - "is not hand-checked study by study"
  - "not read off the plot"
  - "known only through"
- Evidence: these use the banned "inherited" and "not read" wording and narrate the process. They read as process notes, not open questions about the paper or the sources.
- Fix:
  - In the slots notes, replace "Inherited." with a substantive note, e.g. M01 "Read letters and phrases", M05 "Corpus-supplied or tracked mouth ROI", M07 "Closed set, no LM", M08 "One label per utterance", M11 "Corpus labels".
  - Rewrite the open items as substantive items, e.g. "Bakry and Elgammal 2013 and Srivastava and Salakhutdinov 2014 values are as listed in Petridis et al. 2020 Table 3; their protocols are to be confirmed from the original papers" and "Fig. 2 values are as stated in Sec. 4.3".
  - Drop the read-budget and hand-check items.

### 11. Minor: the noise yardstick "SD 1.2 to 2.0" is selective and taken from other pipelines
- Location: Verdict; M06 body ("±2.4 (2 s.d.) ... two single runs differ by about 1.7 points SD (inference)").
- Evidence: Ngiam's ±2.4 is ±2 s.d. (Table 1 caption), so SD 1.2 is correct. Note that [5] Table 3 misprints it as "64.4 (2.4)" under "Mean (Std)". The SDs in [5] Table 3 on the same split are 2.1, 1.8 and 2.0, and DBM + SVM is 2.5. All of these come from different pipelines (SVM on pooled features, end-to-end BLSTM). The OuluVS gain of 2.0 is judged with an AVLetters yardstick.
- Fix: write "SD 1.2 to 2.5 for other pipelines on this split [4], [5] (inference)" and delete the 1.7-point sentence in M06, which also frees space for finding 2.

### 12. Minor: Bakry and Elgammal's "same split" rests on a table listing the review did not check against the original
- Location: Where the claims outrun the evidence, Baselines ("Bakry and Elgammal's 65.3% on the same split [5] goes unmentioned").
- Evidence: [5] Table 3's caption describes the protocol only for the end-to-end models. Bakry's protocol is not stated there, and the original was not consulted (extra.json open item). The rules say not to rest a missed-citation charge on a paper whose condition is unconfirmed.
- Fix: "Bakry and Elgammal's 65.3%, listed by [5] with the same-split results, goes unmentioned". Alternatively, use Zhao et al. 2009 (finding 6), whose split is stated by [4].

### 13. Minor: the year of [5] is inconsistent
- Location: M06, M02 and M12 State-of-the-art lines and table cells ("(2019)"); References ("2020"); slots.json sota cells.
- Evidence: Crossref 10.1016/j.patrec.2020.01.022 gives issued 2020-03, and arXiv 1904.01954 v1 is from April 2019. The checklist requires years to agree across text, table and References.
- Fix: use "(arXiv 2019)" in the text and table, or "2020" throughout.

### 14. Minor: Takashima's 50.9% is given without its conditions
- Location: M06 body.
- Evidence: Takashima et al. 2015 Sec. 6.1 and 6.3 report one male speaker with hearing loss, 216 test words from the ATR Japanese B-set, monophone HMMs, and phoneme targets from forced alignment, with a supervised convolutive network rather than an autoencoder. The DOI, the release date (2015-07-27), the 12 × 24 luminance input, the 30-unit bottleneck and the 50.9% are all confirmed in the publisher PDF.
- Fix: write "50.9% visual-only word recognition (one speaker, 216 Japanese words)". This adds about 35 characters; compensate elsewhere.

### 15. Minor: the Sui ICCV Table 4 values are given without the task
- Location: M06 body ("their bottleneck feature goes from 57.3% to 67.8% with DCT").
- Evidence: Sui et al. ICCV 2015 Table 4 reports these on AusTalk 12 four-digit strings with speaker-disjoint three-fold cross-validation and an HMM. "Augmented" is defined in Sec. 3.6 as concatenation with DCT. The values are confirmed.
- Fix: add "(AusTalk digits, word accuracy)".

### 16. Minor: the Noda CNN is cited as the conference version without noting that the target cites the CNN work
- Location: M06 body ("Noda et al. had trained a CNN on raw mouth images [7]").
- Evidence: the target's Sec. 1 cites Noda et al. (Applied Intelligence 2015, its ref [4]; wiki `doi-10.1007-s10489-014-0629-7`) for "a convolutional neural network to predict the phoneme". As written, the sentence can read as an uncited prior.
- Fix: "Noda et al., cited by the authors, trained a CNN on raw mouth images (phoneme posteriors, no bottleneck) [7]".

### 17. Minor: the known-item recall for two topics comes from earlier reviews' seeds
- Location: Appendix, M06 temporal ("1.0 (9 of 9)") and M12 ("1.0 (8 of 8)").
- Evidence: these are the top-level `known_item_recall` values of reused topic tables. Their seeds were set for other target papers, and no recall entry is keyed to this review.
- Fix: compute recall with this target's cited priors as seeds (Ngiam, Ninomiya, Noda journal, Sui ICCV), or label the figures "(seeds of the published table)".

### 18. Minor: the pixel-input count of 5 counts the Noda conference and journal papers separately
- Location: M06 Usual approach and Appendix ("pixel-input network 5").
- Evidence: the audit note lists `isca-noda14-cnnlip` and its journal version `doi-10.1007-s10489-014-0629-7` as two of the five, and two more are mentions only.
- Fix: say "5 (4 distinct designs; 2 are mentions)", or justify the journal paper as a distinct design (it adds audio-visual fusion).

## Checked and confirmed (no change needed)

- **Dating.** First public 2016-03 is correct. Crossref gives issued 2016-03; ICASSP 2016 was held 20–25 March 2016; there is no arXiv preprint, and the wiki copy is the accepted manuscript with the ICASSP footer. The windows (prior < 2015-09, [concurrent] 2015-09 to 2016-09) are applied consistently:
  - Ninomiya, Interspeech 2015 (6 September 2015), and Sui ICCV 2015 (December) are [concurrent] and are not used as missed citations.
  - Takashima, IPSJ TCVA (released 2015-07-27), is prior.
  - Sui, ICASSP 2015 (April), is prior.
  - Wand, ICASSP 2016, and Takashima, Interspeech 2016 (September), are [concurrent].
- **Priority rebuttal.** It is sound. Takashima et al. 2015 (DOI 10.2197/ipsjtcva.7.64, verified on Crossref and against the PDF) extracts a 30-unit bottleneck from a supervised convolutive network fed 12 × 24 luminance lip pixels. It is used for lip reading at 50.9% (Sec. 6.3), and it was received in March 2015 and released in July 2015. Sui ICASSP 2015 is the target's ref. [8] (Extracting deep bottleneck features for visual speech recognition), and the target itself describes it as LBP input concatenated with DCT. No other pre-2015-09 pixel-input bottleneck system was found:
  - Ninomiya 2015 uses 10-dimensional eigenface PCA scores (Sec. 4.2) and is [concurrent].
  - Ngiam uses PCA-whitened 32-dimensional input with an overcomplete first layer.
  - Noda gives CNN phoneme posteriors with no bottleneck.
- **Numbers.**
  - Gains: 81.8 − 79.8 = 2.0 and 58.1 − 55.4 = 2.7.
  - Sec. 4.3 gives 50.8% against Table 1's 48.5% for DBNF-C on AVLetters at size 50, and on OuluVS DBNF-C peaks at 60 (79.5%).
  - Utterance counts: 7 of 260 (144 → 151) and 8 of 400 (319 → 327), consistent with the rounding.
  - Best result 58.1%; [5] Table 3 gives 66.3 (2.0), maximum 69.2, ten runs, the same first-two/last split, subject-dependent (footnote 1).
  - Chance 1/26 = 3.8%; Ngiam 64.4 − 58.1 = 6.3; Bakry and Elgammal 65.3 as listed in [5] Table 3.
- **Counts.** Every Appendix design count matches the keyed `dated_pattern_counts_<slug>` and extra.json topics: M06 96/61/10/5/2/1/0/0, concurrent 4, later 137; temporal 111/15/9/4, 3, 469/242; M02 46/8/5/1/0, 4/0, 57/16; M12 50/37/34/8/6, 268/231. slots.json `matched` values are integers with n = 122.
- **Bottleneck size chosen on test.** This holds: Sec. 4.1 defines only training and test sets, and Sec. 4.3 picks the maximum.
- **Quotes.** All are exact:
  - "the first work that extracts DBNFs for visual speech recognition directly from pixels"
  - "only three works"
  - "clearly shows" (lowercase in the source)
  - "the usual number of visemes"
  - "without explicit knowledge of the beginning and end"

  The segmentation argument holds: the label is a majority vote over each supplied utterance clip (Sec. 4.2), which presupposes both utterance boundaries.
- **Same-group priors.** No earlier lip-reading or bottleneck paper by the group is in the wiki (the earliest Petridis wiki entry is FAAVSP 2015, laughter versus speech). The statement is adequate.
- **DOIs.** All 9 DOIs resolve on Crossref with matching titles and pages. There is no Japanese text and no model name in md, json, row, slots, refs, bib or verdict.
- **Length.** The body is at 6,998 characters. Fixes 1, 3, 8 and 9 are length-neutral. Fixes 2, 4, 14 and 15 add about 350 characters, which the M06 1.7-point sentence (finding 11, about 190 characters) and shortened repeated State-of-the-art lines can absorb, e.g. M02 and M12 written as "[5]: ten runs, 66.3% (SD 2.0)".
