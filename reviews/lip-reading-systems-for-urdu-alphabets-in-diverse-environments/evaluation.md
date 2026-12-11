Evaluator: a language model separate from the writer

# Evaluation: Lip reading systems for Urdu alphabets in diverse environments (doi-10.1038-s41598-026-53299-5)

Sources checked: target text (papers/doi-10.1038-s41598-026-53299-5/source/sc_text.txt, Europe PMC XML of the Sci Rep version, published 2026-06-14, received 2025-02-16: this is the target article itself); Petridis et al. (arxiv-1904.01954 text, Tables 3-4 and Sec. 6); Makar and Vashkevich (bguir-2026-makarvsr text); Cox et al. 2008 (isca-cox08_avsp text); Ozcan and Basturk (w2944749979-turkishcnn text); Ait Khayi et al. 2025 (doi-10.23939-mmc2025.01.090 text); both audits; Crossref for six DOIs; arXiv API for 1802.05521 and 1904.01954.

Confirmed and correct: Table 6/7/9/10 values (81.97, 69.45, 51.07, 95.70; 96.79 vs 96.75; 73.57 vs 73.54); 12.52 and 30.90 point gaps; 15/40 and 4/40 flipped cells; six of seven rows per 280-clip average augmented; macro F1 0.82 vs 0.69 (Table 14); the abstract quote "excels in generalization, reaching 69.45%"; the "Connectionist Temporal Classification (CTC) loss" claim in the discussion against softmax plus cross-entropy (Eq. 15-16) in all three model sections; "almost all the models were falling in the overfitting problems"; "new speakers or environmental conditions"; batch size chosen by "better accuracy"; no definition of the training/test split or of seen/unseen anywhere in the target (only related-work splits at the 83/29, 7630/1430/1430 and 80-20 passages). Petridis 66.3% (AVLetters, first two utterances train, last test, same speakers) and 36.8% (AVLetters2, speaker-independent 5-fold) are correct, as are Makar 14.3% and 3.9-31.9%; Makar (Doklady BGUIR 24(1), 2026) is correctly [concurrent]. The M01 attribution to the group's digits paper is sound: 10.1109/ACCESS.2025.3531640 resolves to Baloch, Ali, Hussain, Sadiq, Alkahtani, "Urdu Lip Reading Systems for Digits in Controlled and Uncontrolled Environment", IEEE Access 13, 24906-24927 (2025); the target's own Related work describes it as 15 speakers, indoor and outdoor, sixfold augmentation with the same techniques, and the same three models, and says flips and +10° rotation "degrade performance and should be avoided". The 17-of-21 count matches the M12 audit candidate list (21 prior decoders with a record; 4 marked not located). All DOIs and the two arXiv ids match their titles, venues and years.

## Findings

1. **major** — Text: "If unseen meant held-out speakers, 81.97% over 40 classes would be more than double the best held-out-speaker letter result over 26 classes [[2]](#ref-2)<!--calc-->; we read the headline as a figure on speakers also seen in training." and the M01 line "the best visual-only letter results are 66.3% on AVLetters with seen speakers and 36.8% on AVLetters2 with held-out speakers (2019)".
   Evidence: the review's own reference [6], Cruz et al. 2018, is described in the target (Related work, refs 27) as training on 30 Filipino speakers and testing on 10 different speakers, reaching 45.16% on 26 English letters; the M01 audit itself labels it "30 training and 10 different test speakers". 45.16% is a prior held-out-speaker letter result above 36.8%, and 81.97 / 45.16 = 1.82, not "more than double". Cruz also shows that held-out-speaker accuracy rises with the number of training speakers (30 vs 4 in AVLetters2); ULRA has 15 speakers, so a held-out-speaker reading of 81.97% is not implausible on this argument alone. The inference that the headline is a seen-speaker figure therefore rests on a wrong premise. The deeper point (the split is undefined, so the generalization claims fail) stands without it.
   Fix: drop "more than double ... we read the headline as a figure on speakers also seen in training"; say instead that the paper never states whether unseen clips come from held-out speakers, and that held-out-speaker letter results range from 36.8% with 4 training speakers [2] to 45.16% with 30 training speakers [6] (as described by the target). Qualify the M01 State of the art as "under the AVLetters2 speaker-independent protocol".

2. **minor** — Text (Verdict and standing.basis): "the nearest controlled letter results are 66.3% with seen speakers and 36.8% with held-out speakers on English letters".
   Evidence: the read Petridis paper (Sec. 6) names a higher seen-speaker letter figure, 91.2% on AVLetters2 with a subject-dependent protocol (Pei et al. 2013), and 69.6% on AVLetters with a random 60/40 split; a 2025 prior in the population (Ait Khayi et al., Mathematical Modeling and Computing 12(1), doi-10.23939-mmc2025.01.090) reports 99.75% on AVLetters2 with no stated split. "Controlled" also collides with the paper's own "controlled environment" term. "No shared measure" remains right, but the comparator range is presented as tighter and lower than it is.
   Fix: replace "controlled" with "under a stated protocol", and add that seen-speaker letter figures reach 91.2% on AVLetters2 (Pei 2013, as reported by [2]), which is the relevant comparator if unseen means seen speakers.

3. **minor** — Text (13-components table): M01 and M12 state-of-the-art cells "36.8% held-out speakers [[2]]" / "36.8% [[2]]".
   Evidence: the review's own standing is "no shared measure"; 36.8% is English letters, 26 classes, 5-speaker leave-speakers-out, while the target's condition is undefined. The rule allows a cell only for the same task and condition.
   Fix: set both cells to "–", or write "36.8%, English letters, held-out speakers (different condition) [2]" in M12 only.

4. **minor** — Text: "1,200 clips expanded sixfold to 8,400 (Table 1)" and table cell "Sixfold augmentation incl. flips".
   Evidence: 1,200 × 7 = 8,400 (target: "1200 × 7 = 8400 video clips"); six augmented copies plus the originals is a sevenfold total. The paper's own "six times its original size" is the inconsistency; the review repeats it. The count also comes from the Augmented dataset text, not Table 1 (which lists folder ranges).
   Fix: "1,200 clips plus six augmented copies, 8,400 in total (§ Augmented dataset)<!--calc-->"; optionally note the paper's "six times" wording as an internal inconsistency.

5. **minor** — Text (Appendix M12): "not located in the main text of 4 (... Ali et al. 2021 with a random 75/25 clip split ...)".
   Evidence: a random 75/25 clip split is a stated split, just not one defined by repetitions or speakers; calling it "not located" contradicts the description beside it.
   Fix: "4 do not define the split by repetitions or speakers: two state none in the main text, Ali et al. 2021 uses a random 75/25 clip split, ...".

6. **minor** — Text (Verdict): "the same group used the same recording plan, augmentation and three classifiers for Urdu digits a year earlier".
   Evidence: the digits paper appeared in IEEE Access in January 2025; the target was first public 2026-06-14, about 17 months later (it was submitted 2025-02-16).
   Fix: "about a year and a half earlier" or "in 2025".

7. **minor** — Text (M01): "No Urdu letter result precedes this paper (Appendix)" with verdict standard.
   Evidence: SKILL rule (c) gives `ahead` for a first demonstration; the review asserts a first (no earlier Urdu letter decoder among 24) but does not say why it is not (c). Arabic letters (Aljohani and Jaha 2023, ref [5]) and the group's own Urdu digits corpus make "standard by design" defensible, but the reason should be explicit.
   Fix: add one clause: "a new-language letter corpus built to the group's own digits recipe, with Arabic letters already done [5], is a new dataset rather than a new capability, so the verdict is standard."

8. **minor** — Text before the Appendix: "with a record" (M01 and M12 Usual approach lines: "17 of 21 earlier letter lip-reading decoders with a record", "17 of 21 earlier letter decoders with a record").
   Evidence: "with a record" refers to collection coverage, i.e. pipeline vocabulary in the body; Appendix also uses "(pattern match)" and "(slot-filled)" as free text rather than "keyword matches".
   Fix: body: "17 of 21 earlier letter decoders (Appendix)"; Appendix: "keyword matches" for "pattern match".

9. **minor** — Text (M01): "Tables 6 to 8 score blurred, translated, flipped, jittered and rotated versions of the test clips".
   Evidence: the tables do include augmented rows (confirmed), but the paper does not say the augmented rows are derived from the same actual test clips, nor whether augmented copies of test clips sit in training. Stated as fact, it goes slightly beyond the text; the review correctly asks this as a question later.
   Fix: "Tables 6 to 8 include blurred, translated, flipped, jittered and rotated clips in every test average", and keep the leakage point as the question it already is.

Count: 9 findings (1 major, 8 minor).
