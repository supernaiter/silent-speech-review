Evaluator: a language model separate from the writer

Review: lip-reading-using-deep-learning-in-turkish-language (wiki ijai-2024-turkish; second copy w4400733400-turkish24). The source text checked was the IJ-AI 13(3) article itself (sc_text.txt and sc.pdf, incl. the embedded images of Figs. 9, 13 and 16).

Items confirmed without a finding:
- Abstract "There is no dataset in Turkish for lip reading" against Sec. 2 (own 20-number corpus, ref. 29; Atila and Sabaz word/sentence corpora, ref. 6); Berkol et al. 2,335 instances, published 5 January 2023. Correct.
- "Good level" (Sec. 7) against 84.5% / 85.5% (ref. 30) / 88.5% (ref. 32) in Sec. 2; Ma et al. LRW (Sec. 2) vs LRW-1000 (Sec. 6); Elrefaei 79% vs 70.09%; abstract 71.8% vs Table 3's 75%. All correct.
- Frame-tiling precedent: Sec. 2 says ref. 30 put lip regions "from all frames of a word video and recorded sequentially in a single photograph". Correct, so tiling is not new.
- Figs. 9, 13 and 16 show `X,y = test_generator.next()` / `score = model.evaluate(X, y)`. So each figure is computed on one batch. Correct.
- 224/7 = 32 px per tile; 1/19 = 5.3% chance; at least 380 verb and 660 noun test clips (Sec. 3.2). Correct.
- One standard error: on 64 clips each, the SE of the difference is sqrt(.797·.203/64 + .719·.281/64) = 7.54 points. The lead is 7.81 points (51 vs 46 clips), i.e. about 1.04 SE. The claim "about one standard error" and "five clips" are both correct.
- Every DOI resolves to the stated title, authors, venue and year.
- No banned words or process words found in the .md or the JSON files.
- Under the check_review counting rule ([[n]](#ref-n) counted as [n], calc tags dropped), the body is within limits.

## Findings

1. **major. "Today" standing is unbounded, and a concurrent result inside the review's own inclusion rule is missing.**
   - Text at fault: "still the highest Turkish word figure today (Appendix)" (Verdict). Also verdict.json `standing.today`: "84.5% ... remains the highest Turkish word figure in the population".
   - Evidence: Erbey and Barışçı, "Lip-Reading Classification of Turkish Digits Using Ensemble Learning Architecture Based on 3DCNN", Applied Sciences 15(2):563, published 2025-01-08, doi:10.3390/app15020563. The paper uses a self-recorded Turkish digit set. Its abstract reports 93.24% for I3D and 94.53% with ensembling. The review's own inclusion rule covers it ("closed word, phrase or digit sets ... recorded by the authors"; [concurrent] up to 2025-03). It is not in the collection, and the review never names it.
   - Also missed: a later study by the same group as ref. 2 on the same 111-word / 113-sentence set (CNN-LSTM, 67,080 samples): Sabaz, Atila et al., Signal, Image and Video Processing 20(4), 2026, doi:10.1007/s11760-026-05252-2. Its abstract gives no accuracy, so "highest today" cannot be stated as fact for the 111-word set.
   - No confirmed later Turkish word-vocabulary result above 84.5% was found. Pervan Akman et al. 2024 (IJMSIT 8(2)) reports 60% on 6 YouTube classes.
   - Fix:
     - Bound the claim: "the highest figure on a Turkish word vocabulary among the studies in the Appendix".
     - Add the [concurrent] 94.53% on ten self-recorded Turkish digits [Erbey and Barışçı 2025] to `today`, and to the M06 Appendix as [concurrent].
     - Name Sabaz et al. 2026 as [later] work on the 111-word set with no accuracy available.
     - Keep "no shared measure".

2. **minor. The Atila and Sabaz figure can now be confirmed from its own abstract. The 24-speaker figure is attributed to the wrong sources.**
   - Text at fault: ref-2 line "24 speakers; ResNet-18 with Bi-LSTM, 84.5% on words, as reported by the target (Sec. 2) and Berkol et al. 2023 (Sec. 1)". Also `prior_best` "as reported by [@berkol2023turkish] and the target".
   - Evidence: the article's abstract (online 2022-06-29; text available through the open bibliographic record) states "two new datasets, one with 111 words and other with 113 sentences" and "ResNet-18 and Bi-LSTM pair gives the best results in both word and sentence datasets with accuracy values 84.5% and 88.55%". The 24 speakers appear only in Berkol et al. (Sec. 1: "a total of 24 individuals"). The target's Sec. 2 gives no speaker count.
   - Its abstract also says "there is no current study and dataset in Turkish". This is the same claim the target repeats two years later, and it strengthens the "No Turkish data" bullet.
   - Fix:
     - Cite 111 words and 84.5% to [2]'s Abstract directly.
     - Attribute 24 speakers to Berkol et al. (Sec. 1) only.
     - State that its division is not described in the sources used.

3. **minor. The "64ths" arithmetic does not hold for adjectives.**
   - Text at fault: "75%, 71.88%, 79.69% and 64.06% are 48, 46, 51 and 41 sixty-fourths" (M12). Also "whole numbers of 64ths" (Verdict and Appendix).
   - Evidence: the Keras progress bar shows "2/2" steps for nouns (Fig. 13) and verbs (Fig. 16). With the default evaluate batch of 32, that means 33-64 clips. In that range 0.7188 and 0.7969 are reached only by 46/64 and 51/64, so those two batches held 64 clips<!--calc-->. Fig. 9 (adjectives) shows "4/4" steps, i.e. 97-128 clips (e.g. 96/128). The Inception-v3 64.06% has no evaluation figure at all, so 41/64 is a guess.
   - The conclusion that each score covers a fraction of the test set survives: at most 128 of at least 380 adjective clips.
   - Fix: "nouns and verbs are scored on one batch of 64 clips (46 and 51 correct); adjectives on one batch of 97-128 clips (Fig. 9 shows 4 steps)<!--calc-->". Drop the 41/64 claim, or mark it as inference.

4. **minor. M12: the verdict label is right, but the argument against the subset ranking is missing a confound.**
   - Text at fault: "so 'The verbs dataset performed better than other datasets' (Sec. 6) is not supported. Verdict: standard; a separate test set is described, but only one batch of it is scored."
   - Evidence on the label:
     - "not reported" is wrong because figures are reported, and the rules forbid `not_reported` beside a filled cell.
     - "behind" would need at least 3 earlier works that score a held-out test set in full. The 7 earlier studies keep no test set apart from tuning data (0 of 7), so they do not meet a condition the target fails.
     - The target is better on paper and worse in execution, so "standard" is the defensible label. The one-standard-error claim is correct (7.81 vs SE 7.54 points).
   - The section omits that verbs (19 classes, chance 5.3%) and nouns (33 classes, chance 3.0%) differ in class count. The ranking is therefore confounded even apart from sampling noise.
   - Fix:
     - Add "and the verbs set has 19 classes against 33 for nouns<!--calc-->".
     - Make the verdict sentence explain the label: "standard: a separate test set is described, which none of 7 earlier studies has, but only one batch of it is scored".

5. **minor. The `short` line contradicts itself and overstates.**
   - Text at fault: "No shared measure: 71.9-79.7% ... trails the 84.5% reported earlier on 111 Turkish words; each score uses one small test batch, so subset gaps are noise."
   - Evidence: "trails" asserts a ranking that "no shared measure" denies (19-33 classes against 111, different corpora). "Noise" overstates a lead of about 1 SE.
   - Fix: "No shared measure: 72-80% on three self-recorded Turkish word sets, below the 84.5% reported on a different 111-word Turkish set; each score comes from one test batch, so the gaps between subsets are within sampling error."

6. **minor. The first-public date is two months late.**
   - Text at fault: "dated against the target's first public 2024-09 (issue date; DOI registered 2024-07): prior before 2024-03, [concurrent] 2024-03 to 2025-03".
   - Evidence: Crossref creation date is 2024-07-17. The rules date standing from the earliest public version, so the window is 2024-01 to 2025-01. No priors move: Aripin and Setiawan (online 2024-04) and Erbey and Barışçı (2025-01-08) are [concurrent] either way.
   - Fix: date from 2024-07 (online), with prior before 2024-01 and [concurrent] 2024-01 to 2025-01, in both Appendix entries and the audit rule.

7. **minor. M06 count shown without its denominator. The basis for "standard" is left implicit.**
   - Text at fault: table cell "Convolutional front-end with an LSTM or GRU back-end (5)". Also "drops the recurrent layer that 5 of 9 earlier classifiers ... use".
   - Evidence:
     - The 5 of 9 split is a slim majority. 4 of 9 earlier classifiers, including the same group's 2022 numbers study, have no recurrent back-end.
     - Tiling has a precedent (ref. 30). So "standard" is right, not "ahead", and "behind" is not warranted on design alone.
     - The table loses the denominator. The prose frames the choice as a regression without saying the field is split.
     - "Jeon and Kim 2022 twice" counts two Sensors papers (22(8):2938 and 22(20):7738). They are distinct articles, but the Appendix should say they are two designs, not two reports of one experiment.
   - Fix:
     - Cell: "Convolutional front-end with an LSTM or GRU back-end (5 of 9)".
     - Verdict sentence: "...that 5 of 9 earlier classifiers use (the other 4 have none)".
     - Appendix: "Jeon and Kim 2022, two distinct designs".

Count: 7 findings (1 major, 6 minor).
