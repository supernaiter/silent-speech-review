Evaluator: a language model separate from the writer

# Evaluation: Rethinking the Methods and Algorithms for Inner Speech Decoding and Making Them Reproducible (pmc-11523721-rethink; doi-10.1101-2022.03.22.485286)

Sources checked: target text (PMC11523721 XML text, Tables 1-3 and A1-A8, Secs. 1-7); bioRxiv API (v1 posted 2022-03-23, abstract already gives 35.20% and 29.21% and the state-of-the-art claim); Lee et al. 2020 arXiv v1 text; Lee et al. 2021 wiki record (evidence quotes e10-e20, e43); Cooney et al. 2020 text (Table 4, Secs. 2.1, 2.3); Singh and Gumaste 2020 text (Sec. 4.1); Carvalho et al. 2024 Table 1; Alzahrani et al. 2024 results table; Van Dyck and Van Hulle 2026 Table 2; Warren 2026 thesis Table 2-3; Crossref for all nine DOIs and arXiv for both arXiv ids.

## Standing check (the critical question)

The at-publication standing "below the best" holds. Both comparators use the same recordings as the target: Lee et al. 2020 Sec. II-A "The dataset used for this study is the open data of Coretto et al." (15 subjects, six channels, the six Spanish words arriba/abajo/derecha/izquierda/adelante/atrás, 40 trials per word, per-subject 5-fold CV, 31.40 ± 2.73%); Lee et al. 2021 uses the "Coretto DB" (same 15 subjects, six channels, six words, 32/8 train/test trials per class per fold, per-subject 5-fold, 45.00 ± 3.13%), plus a second, separate BCI Competition 2020 set that the review does not use. Neither uses the Nieto "Thinking out loud" set. Protocols differ (5-fold on 40 trials per class against five random 80-10-10 splits of about 45 trials per class), and the review states this in `standing.basis`; the 15.79-point gap is about five times either study's across-subject SD, so the protocol difference cannot close it. Dates: target first public 2022-03-23 (bioRxiv v1, same headline numbers as the version of record); Lee 2021 early access 2021-07 and Lee 2020 arXiv 2020-08-28 are both more than six months earlier, so "prior" is correct. The "today" half has a gap (finding 2).

## Findings

1. **Major. The reference network is misattributed and the 1.76-point "protocol shift" compares two different networks; the M12 "undoes the named conclusion" argument fails with it.**
   Text: Verdict "the reference CNN [[7]](#ref-7) fed at the native 1024 Hz …" and "That gain is close to the 1.76-point shift between the reference network's published nested-cross-validation result and the paper's re-run at the same 128 Hz"; M12 "26.66% for the reference network at 128 Hz in the re-run (Table A7) against 24.90% under nested cross-validation in its source [[7]](#ref-7)"; M06 "3 downsample to 128 Hz, among them the reference network [[7]](#ref-7)".
   Evidence: the target names its reference network as target ref. 7 = Cooney, Folli, Coyle 2019 SMC (this review's [6]): Sec. 1 "The backbone CNN architecture used in this work is based on the work of Cooney et al. [7]"; Sec. 5 "based on the CNN architecture of the reference network [7]". The review's [7] is Cooney et al. 2020 (target ref. 24). The 24.90% in Cooney 2020 Table 4 is EEGNet under the *inter-subject* hyperparameter mode (one hyperparameter set for all subjects); the same table gives EEGNet intra 24.46%, deep CNN 24.42/24.78%, shallow CNN 24.88/24.35%. The target's own Table 2 lumps "2019, 2020 — [7, 24] CNN … 24.90%". So 26.66% against 24.90% mixes network, hyperparameter mode and split; it is not a protocol-only or implementation-only shift, and it cannot show that the within-paper paired gains (same splits, Tables A7/A8) are noise.
   Fix: cite the reference network as [6] everywhere (Verdict, M06 usual approach, table row M06 if named). Delete the 1.76-point argument from the Verdict, M12, slots.json M12 note and verdict.json `position`. Then either drop the M12 section (keep the table row "not reported" and the question "On which data were the 40 filters and the 1024 Hz rate chosen?"), or rebuild it on evidence that does bear on the named conclusion, e.g. that the significance in Sec. 6 comes from a one-tailed paired t-test over pooled test samples ("used 10% of the overall samples, i.e., 332 for vowels and 403 for words"), which treats trials from 15 subjects and five splits as independent, and that the authors themselves find 128 against 1024 Hz at 40 filters not significant for vowels (Sec. 4.1.1, Fig. 4). Word any such point as the reviewer's inference.

2. **Major. "Today" standing omits higher reported results on the same six words and leaves Kamble et al. out of the population.**
   Text: Verdict "no later study in the population passes 45.00% (best [later] matched figure 34%, 2024 …)"; Appendix [Later] list.
   Evidence: Alzahrani et al. 2024 (the review's [11], cited for its results table) lists on Coretto et al. 2017 six classes Kamble et al. 2022, SPWVD + CNN, 60.42% (IEEE TIM, 10.1109/TIM.2022.3216673, late 2022, [later]) and Kamble et al. 2023, RADWT + bagging, 72.36% (10.1109/TIM.2023.3241973, [later]), both labelled subject-independent. The audit's own screen records Mahapatra and Bhuyan 2022 at 96.49% on six Coretto words (per Warren 2026, Table 2-3), [concurrent]; the review names the study in the Appendix but not its number. None of these passes the matched within-subject condition as far as the listings show, but a reader who knows them will see "no later study passes 45.00%" as wrong. (Warren 2026 lists Kamble 2023 on the Nguyen recordings, so the dataset of Kamble 2023 conflicts between the two listings and needs checking.)
   Fix: add Kamble 2022 and 2023 to the population with include/exclude decisions; in the Verdict keep the qualifier already in verdict.json ("within subject") and add one clause, e.g. "higher figures on these recordings (96.49% [concurrent], 60.42% and 72.36% [later]) come from pooled-subject or unstated protocols and are not matched".

3. **Major. False absence and undercount in the M06 usual-approach line.**
   Text: "3 downsample to 128 Hz, among them … and none states feeding 1024 Hz (Appendix)"; Appendix "input downsampled to 128 Hz 3, native 1024 Hz stated 0, rate not stated 7"; table "(3 downsample to 128 Hz)".
   Evidence: Singh and Gumaste 2020 (read, [9]) Sec. 4.1, dataset3: "the sampling frequency is 1024Hz … the input is a [550,6,4096] dimensional matrix", i.e. the full 4 s trial at the native rate is fed to its feature transformation and decoder. Alzahrani et al. 2024 [11] lists Biswas and Sinha 2018 and García-Salinas et al. 2018 on these recordings as "Downsampled to 128 Hz".
   Fix: downsampled to 128 Hz 5 of 10 (Cooney 2019 SMC, Cooney 2020, Lee 2020, Biswas 2018 and García-Salinas 2018 as listed by [11]); native 1024 Hz stated 1 (Singh and Gumaste 2020, covariance features); not stated 4. Rewrite "none states feeding 1024 Hz" as "one feeds the native 1024 Hz, to a covariance-feature classifier [9]". The verdict "standard" is unaffected and is in fact strengthened. The CNN count (6 of 10: Cooney 2019 SMC, Cooney 2019 word pairs, Cooney 2020, Lee 2020, Tamm 2020, Lee 2021) checks out.

4. **Minor. The vowel "contradiction" ignores the authors' own framing.**
   Text: "its extension to vowels in Sec. 7 contradicts Sec. 6, which concedes 35.68% for an earlier transfer-learning model".
   Evidence: Sec. 6 continues "… if we compare to the work without transfer learning (which is the fair comparison, as transfer learning adds a new dimension). We also found that there is no significant difference between the best reported results with transfer learning [7, 24] and iSpeech-CNN." The 35.68% is a leave-one-subject-out model fine-tuned on the held-out subject, a different setting.
   Fix: credit the authors' restriction and say that the unqualified Sec. 7 claim drops the setting restriction that Sec. 6 states. Do not call it a contradiction.

5. **Minor. Filter-count wording.**
   Text: "with 40 instead of 20 first-layer filters".
   Evidence: Sec. 4.1.3 "this filter number was 20 for the initial three layers; however, we have changed this number to 40"; Sec. 2.3 "40 filters are used in the first four layers of both networks".
   Fix: "40 instead of 20 filters in the early layers". Optionally add the three-or-four-layer inconsistency to "Where the claims outrun the evidence".

6. **Minor. The standing sentence mixes metrics.**
   Text: Verdict sentence 1 "… and under nested cross-validation pairwise word discrimination there is 48.0 to 50.1% against 50% chance (2026)".
   Evidence: Van Dyck and Van Hulle Table 2 reports within-category pairwise balanced accuracy (chance 50%), not six-class accuracy. The numbers are correct, but they sit in the like-for-like standing sentence.
   Fix: end the standing sentence at the 34% figure and move the pairwise result to the M12 or M06 state-of-the-art line, labelled as a different, two-class metric.

7. **Minor. Collection vocabulary before the Appendix.**
   Text: M12 "3 of the 4 earlier decoders on these recordings with source text"; table M12 "of 4 prior with source text (3)".
   Evidence: "with source text" describes what the collection holds, not the field (format rule 8).
   Fix: "3 of the 4 earlier decoders whose test protocol is reported in detail".

8. **Minor. A third earlier result above the headline goes unmentioned.**
   Text: Verdict names 31.40% and 45.00% only.
   Evidence: Biswas and Sinha 2018 (prior, six words, subject-dependent k-fold) is listed at 33.63% by [11]. The Appendix records it, but the Verdict and the "claims outrun" bullet ("two earlier studies") do not.
   Fix: "two earlier studies … report 31.40% and 45.00% [3], [2], and a 2018 SVM is listed at 33.63% [11]".

Checked and correct: all arithmetic (1.29, 1.26, 2.55, 2.69, 4.30, 0.32, 15.79; 1/27 test trials ≈ 3.7 points); 29.12% against 29.21% (Sec. 5, Table A8); Table 3 values; "the paper cites neither" Lee study (no Lee reference in the target's list); Carvalho 2024 at 34% words, 5-fold within subject; Sarmiento 2021 dated 2021-09-29, so [concurrent]; all DOIs, titles, venues, years and author lists (Crossref) and both arXiv ids; body length within the gate's measure; English only; `short` has no slot codes.

8 findings: 3 major, 5 minor.
