# Evaluator: a language model separate from the writer

Review: identification-of-vowels-in-consonant-vowel-consonant-words-from-speech-imagery-based-eeg-signals (Chengaiyan, Retnapandian, Anandan, Cognitive Neurodynamics 14(1):1-19, online 2019-10-04).
Date: 2026-12-08. Inputs checked: review .md, slots/verdict/extra/row JSON, refs, notes.json, the three topic audits, the target source text (pmc-6974026-vowelcvc), the passages of the named comparators, and the published topic tables and reviews in silent-speech-review.

Counts: 2 high, 6 medium, 6 low (14 findings).

Body length is 6,976 characters against a 7,000 limit. Each fix below says what to cut so that it costs nothing net. Recommended cuts that free about 250 characters: the "17.24 points higher (inference), under conditions that are not like-for-like" clause (finding 7), Cooney et al. in the M06 State of the art line (finding 7), and "Four problems undercut it." plus "(term search, unique studies, Appendix)" where the Appendix reference already carries the tier.

---

## 1. HIGH: the M06/M12 prior population of 11 leaves out known pre-2019-04 decoders, so "none a deep network" and "deep networks 0" are wrong

**Location:** M06 Usual approach ("9 of 11 ... none a deep network"); Appendix M06 word-classification entry ("deep networks 0"; "the studies of the published M12 ... study list dated before 2019-04"); slots.json M06/M12 `field`; extra.json `at_target_time`.

**Evidence:**
- Saha and Fels, "Hierarchical Deep Feature Learning For Decoding Imagined Speech From EEG" (arxiv-1904.04352 in the collection; doi:10.1609/aaai.v33i01.330110019). The published review of that paper (silent-speech-review/reviews/hierarchical-deep-feature-learning-for-decoding-imagined-speech-from-eeg) and its M12 chance-reference entry date it "first public January 2019" (AAAI-19). That makes it a prior for this target's 2019-04 cut. This review instead lists it as "Saha 2019a, 2019-04 [concurrent]". It is a CNN + LSTM + deep autoencoder decoder, so it is a prior deep network.
- Sree and Kavitha 2017 (ICSCN, March 2017; ref. [3]) is a same-group imagined-vowel EEG decoder with a deep belief network. The rules count distinct earlier same-group designs as priors. The review names it but keeps it outside the 11, then says "none a deep network" in the next sentence. The Verdict cites the same paper as the group's "DBN vowel classifier [3]".
- The Appendix says the population is "the published M12 imagined-speech-eeg-chance-reference study list ... dated before 2019-04". That published table's entry for the Pawar 2020 target (cut 2019-09) adds "7 decoders the collection lacks": DaSalla 2009, Brigham and Kumar 2010, Chi 2011, Wang 2013, Torres-Garcia 2016, Pawar and Dhage 2017, and Qureshi 2018. All seven are before 2019-04, and none is in the 11. The published M06 cnn-recurrent-hybrid table also names neural-network KARA ONE priors: Zhao and Rudzicz 2015 (doi:10.1109/ICASSP.2015.7178118) and Sun and Qin 2016 (arXiv 1612.05369).
- The target itself cites DaSalla 2009, Idrees and Farooq 2016, and Rojas and Ramos 2016. The review lists them "beyond the 11" but leaves them out of the denominator.
- The M12 table's known-item recall is 0.0 (Appendix). That fits a population that misses known items.

**Fix:**
- Rebuild the target-time population as the 11, plus Saha and Fels 2019-01, plus Sree and Kavitha 2017, plus the seven decoders the published table already lists for a later cut, plus the three the target cites. Add Zhao and Rudzicz 2015 if the KARA ONE entry is kept. Studies with no text in the collection go in an "unclassified for term counts" bucket.
- Restate the M06 usual-approach count against the new denominator, with deep networks at least 2 (Saha and Fels 2019; Sree and Kavitha 2017).
- Replace "none a deep network" with, for example: "deep networks in 2 (Saha and Fels 2019, Sree and Kavitha 2017 [3])".
- Recompute the M12 "9 of 11" on the same base. The non-collection studies are unclassified.
- Set the Saha 2019a date to 2019-01 (prior) in extra.json and the audit.

## 2. HIGH: the connectivity-input absence claim has prior counterexamples; "the pairing is new" and verdict.json "no prior ... decoder feeds connectivity estimators to a classifier" overreach

**Location:**
- Verdict ("none of 11 prior imagined-speech EEG decoders feeds connectivity to a classifier (Appendix)").
- M06 Usual approach ("none connectivity input").
- M06 body ("The pairing is new (Appendix)").
- Appendix: both M06 entries ("connectivity as input: 0 of 11"; "the target only (0 of 3 prior, 0 of 1 [concurrent])").
- verdict.json `position` and row `expert_take_long` ("no prior imagined-speech EEG decoder feeds connectivity estimators to a classifier"). This sentence is absolute, carries no Appendix count, and is contradicted by the sources below.
- `short` / `en.summary` ("new pairing").

**Evidence:**
- Qureshi, Min, Park, Cho, Choi, Lee, "Multiclass Classification of Word Imagination Speech With Hybrid Connectivity Features", IEEE Trans. Biomed. Eng. 65(10):2168-2177, doi:10.1109/TBME.2017.2786251 (2017-12 early access, 2018 issue). This is a prior. The collection describes it through Alsaleh 2019 (oa-W2975100131): "Covariance-based connectivity, and maximum cross-correlation were selected as the extraction methods. For classification, a sigmoid activation function-based extreme learning machine (ELM) was compared with linear and non-linear SVMs, RF, and KNNs". Five imagined English words. It comes from the same lab as Min 2016 [6], and the published multiclass-covert-speech review already cites it.
- Saha and Fels 2019-01 (prior; finding 1), arxiv-1904.04352 text: "we compute the joint variability of the channels in the form of a covariance matrix" and "In order to decode spatial connections between the electrodes from the channel covariance matrix, we use six-layered 1D convolutional networks". That is connectivity-type input to a deep network before the cut.
- Saha, Fels and Abdul-Mageed, arxiv-1904.04358 (2019-04-08, [concurrent]): "computing the channel cross-covariance, resulting in positive, semi-definite matrices encoding the connectivity of the electrodes". arxiv-1904.05746 (Interspeech 2019, [concurrent]) has the same sentence. Both are missing from the connectivity topic's concurrent list, which holds Pawar 2020 only.
- Nguyen et al. 2017 [4] feed covariance-matrix descriptors of selected channels to an RVM: "Doing so allows us incorporating both spatial and spectral correlation" (Sec. 3.2.1). The published Saha review calls that "the baseline's own descriptor". Treat it as a boundary case.
- The connectivity term search (coherence, DTF, PDC, transfer entropy, Granger, PLV/PLI, "functional/effective/brain connectivity") cannot hit "covariance-based connectivity", "cross-correlation" or "connectivity of the electrodes". The 0 counts are an artefact of the term list.

**Fix:**
- Narrow every absence statement to the estimators the target uses, and state the boundary in the inclusion rule. Example for the Verdict, about the same length as the current sentence: "none of N prior decoders feeds spectral or directed estimators (coherence, DTF, PDC, transfer entropy) to a classifier (Appendix); covariance and cross-correlation connectivity preceded it [Qureshi 2018], also into a deep network [Saha and Fels 2019]".
- Add Qureshi 2018 and Saha and Fels 2019 to refs (both have DOIs).
- Change "The pairing is new" to "The estimator set is new; connectivity-type input to a deep network is not".
- Correct verdict.json `position`, `short` and `en.summary` the same way, for example "new estimator set" instead of "new pairing".
- The M06 verdict stays standard.

## 3. MEDIUM: the connectivity-topic Appendix reads as if only 3 prior decoders exist

**Location:** Appendix, M06 imagined-speech-eeg-connectivity-feature-decoder ("First public before 2020-04 and scalp-EEG imagined-speech decoders: 3 prior (Min 2016, Yoshimura 2016, Sereshkeh 2018), 1 [concurrent] (Pawar 2020)"; "Usual design: no connectivity input, 3 of 3 prior").

**Evidence:** The other M06 topic counts 11 prior decoders (more after finding 1) on the same date cut. The 3 are only the decoders among the connectivity term hits.

**Fix:** Write "Among the term-search hits, decoders first public before 2020-04: 3 prior ...". Drop "Usual design ... 3 of 3", because the word-classification topic carries the usual design. This saves characters.

## 4. MEDIUM: the five classes are spelling classes, not five vowel phonemes, so comparisons with five isolated imagined vowels are not like-for-like (inference)

**Location:** M06 Usual approach ("Min et al. ... classify the same five vowels"); M06 and M12 State of the art ("On five imagined vowels"); slots M06/M12 `sota`; Where the claims outrun the evidence.

**Evidence:**
- Table 1, "u" column: Bun, Bus, Cup, Gum, Hug, Hut, Jug, Pup, Sum, Sun. Every one is pronounced with /ʌ/ in English, not /u/.
- The "e" column includes "Her" (/ɜː/), and the "a" column mixes "Car" (/ɑː/) with "Can" and "Cat" (/æ/).
- The Introduction calls the classes "(/a/,/e/,/i/,/o/,/u/)".
- Min et al. [6], Cooney et al. [7] and Sarmiento et al. [5] use isolated /a e i o u/. For Cooney and Sarmiento these are Spanish vowels.

**Fix:**
- Add one sentence to the word-confound bullet or to M12: "The classes follow spelling: no 'u' word contains /u/ and 'Her' sits under 'e' (Table 1, inference)."
- Change "the same five vowels" to "five isolated vowels".
- Pay for this with the cuts in finding 7.

## 5. MEDIUM: the trivial-baseline point is incomplete; the RNN results fall below the same baseline

**Location:** M12 body ("always answering 'not a' scores 80% (inference), the reported imagery accuracy").

**Evidence:** Under the review's own reading (one-against-rest with 10 words per vowel), a constant "not a" answer scores 80%. The RNN overall accuracies are 75% for speech and 70% for imagery (§ Classification accuracy using DBN; notes t23, t25), both below that rate. The DBN imagery per-vowel range "from 79 to 81%" (notes t27) straddles it.

**Fix:** Append "; the RNN's 75% and 70% fall below it (inference)". That is about 45 characters, covered by finding 7.

## 6. MEDIUM: the authors' own observation that shared-consonant words give similar coherence is not credited, and "different consonants per group" overstates Table 1

**Location:** M12 body ("the label equals word-group identity, with different consonants per group (Table 1)").

**Evidence:**
- § Results and discussions, EEG coherence analysis: "Consonant–Vowel–Consonant (CVC) words of the same vowel having one consonant in common had similar coherence values" (comparing "Car" and "Can"). The authors themselves report that the consonant frame shapes the features. That supports the confound and should be credited to them.
- Consonants are not disjoint across groups. Initial B, C/K, D, G, H, J, L, P, R, S and T each appear in several columns (for example Bed, Bun, Box; Did, Dog, Dad; Sit, Sob, Sum). What differs per group is the word set.

**Fix:** Replace "with different consonants per group (Table 1)" with "the words differ per group (Table 1), and the authors report that words sharing a consonant had similar coherence (§ EEG coherence analysis)". The net change is about 60 characters, covered by finding 7.

## 7. MEDIUM: the 17.24-point gap is computed across incompatible protocols; Cooney et al. in the M06 State of the art line mixes subject dependence

**Location:** M06 State of the art ("The target's 80% ... is 17.24 points higher (inference), under conditions that are not like-for-like"; "per participant, Cooney et al. (2020) [later] reach 30.00% against 20% chance [7]").

**Evidence:**
- The target's 80% is most likely a per-vowel binary (one-against-rest) accuracy with an 80% majority rate (finding 5), on spelling classes from CVC words (finding 4).
- Sarmiento's 62.76% is a five-class accuracy against 20% chance, on isolated Spanish vowels, tested on 30% of each held-out participant's trials. The source says: "the training set is defined as the data from the other 14 subjects ... the testing set is defined as the data from subject 1 ... tested with 30% of the testing set".
- Cooney's 30.00% is per-participant nested CV. It is a different subject-dependence condition from the target's subject split and from Sarmiento.
- The rules forbid presenting numbers across protocols as like-for-like. Giving a signed difference invites that reading even with the caveat.

**Fix:**
- Replace the last sentence with: "The target's 80% equals the one-against-rest majority rate (inference); Sarmiento's 62.76% is five-class against 20% chance."
- Drop the Cooney clause from M06; Cooney stays as the M12 State of the art.
- Net saving is about 120 characters.

## 8. MEDIUM: wrong electrode count, 16 instead of 14

**Location:** slots.json M05 `choice` ("F3, F7, T3, T5 of 16 electrodes"), rendered in the 13-components table; `en.sensor` in the row and JSON ("16 electrodes of the 10-20 system").

**Evidence:** § EEG acquisition: "Signals from Fronto-polar (Fp1, Fp2), Frontal (F3, F7, F4, F8), Temporal (T3, T4, T5, T6), Parietal (P3, P4) and Occipital lobes (O1, O2) were acquired". That is 14 electrodes. C3 and C4 appear only in the general description of the 10-20 system. No notes entry supports 16.

**Fix:** Change 16 to 14 in the slot and `en.sensor`. No net character change.

## 9. LOW: "one unrepeated split" asserts what the paper does not say, and conflicts with the Questions

**Location:** M12 body ("calls one unrepeated split 'leave one out cross validation'"); Questions ("Which subjects were tested, and was the split repeated?").

**Evidence:** The paper describes three training and three testing subjects and says nothing about repetition (notes t38, t39).

**Fix:** Write "calls a 3/3 subject split, with no repetition reported, ...". No net change.

## 10. LOW: "the band is chosen after testing" needs the sentence that shows it

**Location:** M12 body; slots M12 `note`; `en.limitations`.

**Evidence:** The Fig. 18 versus "for both the protocols" contrast shows an inconsistency, not selection. Selection is shown by § Classification of vowels using RNN and DBN: "classification accuracy of each vowel in gamma band was high for speech protocol and classification accuracy of each vowel in theta band was high for speech imagery protocol compared to other EEG bands" (notes t30, t30b). Accuracy was compared across bands on the test subjects, and the best band per protocol is the one reported.

**Fix:** Cite that sentence's location after "the band is chosen after testing". The Fig. 18 inconsistency can stay as a separate point, or be cut to save characters.

## 11. LOW: the Abstract's DBN 80% has the same aggregation problem as the 72%

**Location:** Where the claims outrun the evidence, first bullet.

**Evidence:** The Abstract gives 80% (DBN) "overall". The section gives 82% for speech and 80% for imagery. 80% matches imagery only, and the mean would be 81% (inference).

**Fix:** This is optional. "72% matches neither and 80% only imagery" adds about 20 characters.

## 12. LOW: location labels and the validation citation

**Location:** "(§ Experimental protocol)" in Where the claims outrun the evidence; M12 "leave one out cross validation".

**Evidence:**
- The source has no "Experimental protocol" heading. The protocol paragraph ("Experimental protocol was designed for vowels ...", "each subject were asked to perform the task ... only once") sits under § EEG acquisition in the article version read.
- The paper justifies its "leave one out cross validation" by citing Martin et al. 2016 (Sci. Rep. 6:25803), an intracranial word-pair study.

**Fix:** Use "§ EEG acquisition". Optionally note that the cited validation source is an intracranial study.

## 13. LOW: tier labels missing on counts in the Verdict

**Location:** Verdict ("none of 11 prior ... (Appendix)"; "9 of 11 priors refer accuracy to chance (Appendix)").

**Evidence:** The rules say every count names its tier. The second count is a term-search mention count, an upper bound (Appendix M12).

**Fix:** Write "(mention count, Appendix)". After finding 1, update both counts to the rebuilt denominator.

## 14. LOW: the M12 "behind" rule is met but not said explicitly

**Location:** M12 body, "Yardstick: best comparable work [4]. Verdict: behind."

**Evidence:** The rule needs at least 3 earlier comparable works meeting the condition, with the best read and named. It is met:
- Deng et al. [9]: "Assuming a binomial mass of n = 300, p = 1/3" (Sec. 3).
- Suppes et al. [10]: "at a chance level, which in the present case is 1/7" (Results).
- Nguyen et al. [4]: "in all cases significantly above chance level" (Abstract).
- Sereshkeh 2018: "all participants exceeding chance level (57.8%)" (Ch. 5).

All four quotes match notes.json. After finding 1 the term count changes, but these read priors still carry the verdict.

**Fix:** Write "Rule met by [9], [10] and [4], all read; best comparable work [4]. Verdict: behind." This costs about the same as the current two sentences.

---

## Checked and found correct

- **Source version:** the collection text is the Cognitive Neurodynamics article itself (PMC6974026; received 2019-01-03, accepted 2019-09-30). The first-public date of 2019-10 (online 2019-10-04) and the window (prior before 2019-04, [concurrent] 2019-04 to 2020-04) are correct. Cooney 2020-08 and Sarmiento 2021-09 are correctly [later].
- **DOIs:** all ten resolve to the cited works with matching authors, venue, volume and pages: 10.1007/s11571-019-09558-5, 10.4018/IJCINI.2015100103, 10.1109/ICSCN.2017.8085710 (2017-03), 10.1088/1741-2552/aa8235, 10.3390/s21196503, 10.1155/2016/2618265, 10.3390/s20164629, 10.1109/ICCI-CC.2015.7259410, 10.1088/1741-2560/7/4/046006 and 10.1073/pnas.94.26.14965. The IJBET 2019 same-group paper (10.1504/IJBET.2019.10022442) is 30(4):329, 2019, with no month, so "date unresolved" is correct.
- **Target quotes in the review are exact in the source:**
  - "using brain connectivity estimators and deep learning techniques have not been attempted so far"
  - "wavelet decomposition of EEG signals and Deep Belief Networks"
  - "either 'a' or not 'a'"
  - "2 output units"
  - "leave one out cross validation"
  - "unbiased validation"
  - "done for 10 CVC words per each vowel"
  - "for both the protocols"
  - "proving that a vowel can be identified from any CVC word"
  - "preliminary"
- **Vowel-word confound (Table 1):** 10 fixed words per vowel, split by subject, so test words were seen in training. Correct.
- **80% trivial baseline:** correctly marked as inference and correctly derived under the one-against-rest reading.
- **Split called leave-one-out:** the same paragraph says "leave one out cross validation", "unbiased validation" and three training plus three testing subjects. Correct.
- **72% versus 75% and 70%:** correct, and the mean of 72.5% is marked as inference.
- **DBN weight count:** 6·500 + 500·500 + 500·1000 + 1000·2000 + 2000·2 = 2,757,000 weights, excluding biases. "About 2.76 million (inference)" is correct. Table 2 gives 30 × 20 (600) per band and vowel, and the text says "for one EEG band and for one vowel".
- **Sarmiento 62.76% (SD 6.45, BD2, 50 participants):** held out each participant from training, as verified in Sec. 4.3.
- **Cooney 30.00% versus 20% chance:** matches the quote, per participant with 4-fold nested CV.
- **Authors' caveat:** "preliminary" (Conclusion) is credited to the authors.
- **Banned wording:** none in the review text or in JSON values. The only hits are the allowed tier machine values ("pattern-based term search") and review_basis "full_text". No Japanese, no tool or model names.
