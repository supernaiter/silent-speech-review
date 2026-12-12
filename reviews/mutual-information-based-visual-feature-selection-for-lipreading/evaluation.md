Evaluator: a language model separate from the writer

# Evaluation: Mutual Information Based Visual Feature Selection for Lipreading (Scanlon et al., Interspeech 2004)

Sources checked: the target text in the wiki (isca-scanlon04-interspeech, ISCA PDF, DOI 10.21437/Interspeech.2004-423, 4 pages; this is the article itself, so the version is right). Prior and later papers from the wiki: Potamianos and Neti 2003 (Table 1, Table 2, Sec. 2.1), Potamianos and Scanlon 2005 (Sec. 1, Table 2), the JHU 2000 workshop report (Sec. 3.1), Duchnowski et al. 1994, Potamianos et al. 2003 AVSP, Huang 2003, Heckmann 2003 and Scanlon et al. 2003. Other sources: the OpenAlex abstracts of Potamianos and Graf 1998 (MMSP) and Scanlon and Reilly 2001 (MMSP), and the Gurban and Thiran 2009 TSP postprint from EPFL Infoscience (fetched, checked at Sec. II and the reference list, then deleted). Also read from origin/main: the published review of Gurban and Thiran 2009 and the topic table components/M06/avsr-visual-feature-selection-and-reduction. I checked all 9 DOIs against Crossref and each matches its title, venue and year.

Confirmed correct:
- All Table 1 numbers.
- The calculations: 16.00 points, 21% relative, about 31 points to the operating point, and 1.78 to 3.68 points for three variants.
- The 1.6-point threshold.
- The 5403/663/623 split and 29.46% MS visual-only WER in Potamianos and Neti 2003.
- The 28.2% in the last column of the 2005 Table 2 (intra- and inter-frame LDA/MLLT).
- The odd/even-column contradiction between the 2004 Sec. 2.2 and the 2005 Sec. 1.
- The quotes "first attempt", "mimic the mutual information based ones", "diminish" and "the best MI selection technique of the table".

The standing ("level with the best", 28.88 vs own energy 28.56 vs 29.46 prior) holds.

## Findings

1. **major: the `ahead` for M06 rests on a basis that earlier work contradicts, and no repetition is stated.**
   - Text at fault (M06): "Verdict: ahead, as the first lipreading result in which a class-label rule beats the energy rule at equal size (Appendix)". Also in the Verdict: "is ahead as a first demonstration in lipreading".
   - Evidence: two earlier decoders, both cited by the target and both in this review's own population, already showed a class-label reduction beating an unsupervised one at the same output size.
     - Duchnowski et al. 1994 (target ref. 3, isca-duchnowski94_icslp): LDA trained on 62 phone labels gives 32 coefficients. These score 53/52% word accuracy against 52/45% for 32 principal components (Sec. 2.2.2 and the results table).
     - Potamianos and Graf 1998 (target ref. 7, ext:potamianos1998lda): the abstract says the LDA features were "consistently outperforming principal component analysis and discrete wavelet transform based visual features".
     - The IBM front end that this paper modifies already projects the 100 energy-selected coefficients to 30 with a label-trained intra-frame LDA (Potamianos and Neti 2003, Sec. 2.1).
   - The boundary in the Appendix ("for DCT front ends") excludes these designs. So what is new is narrower: the first ranking of individual transform coefficients by a class-label criterion. That is exactly the authors' own claim in Sec. 1.
   - Repetition: there is one corpus, one split and no repeated runs. Fig. 4 adds two temporal schemes across d = 5 to 25 on the same data. The review does not say which form of repetition it relies on. The writer lessons say "A novel component shown once is 'standard'". There is also no gain at the operating point, and no comparison against the label-driven projection already in use.
   - Fix: rewrite the basis as "first ranking of individual DCT coefficients by a class-label criterion, as the authors claim (Sec. 1)". Name Duchnowski 1994 and Potamianos and Graf 1998 as earlier class-label projections that beat unsupervised ones at equal size. State the repetition basis (two temporal schemes over d = 5 to 25, one corpus). Unless finding 2 is cleared and that basis is judged sufficient, downgrade M06 to `standard`, and keep the novelty in the prose. Update the `short`, the table row, slots.json and verdict.json to match.

2. **major: a same-author earlier paper is missing, and another table in the collection labels it as mutual-information ranking.**
   - Text at fault (Appendix): "Same-author priors: [9] (energy, included) and the first author's 2003 audio-only phone recognizer ...". Also "mutual information or another class-label criterion 0".
   - Evidence: Scanlon and Reilly, "Feature analysis for automatic speechreading", IEEE MMSP 2001, pp. 625–630, doi:10.1109/MMSP.2001.962802. It is a visual feature analysis paper by the first author. Gurban and Thiran 2009 cite it as [26], together with a textbook, for the maximum-MI selection rule (their Eq. 2, Sec. II-B).
   - The published topic table components/M06/avsr-visual-feature-selection-and-reduction counts it as "mutual-information ranking without redundancy". The published Gurban review counts the same.
   - Its abstract does not mention mutual information, so the label is uncertain. But this review neither lists it nor gives a decision for it, and its "0" contradicts a table already published in the same collection.
   - Fix: obtain the 2001 paper and check its selection passage. If it ranks visual features by MI with class labels, the first-demonstration `ahead` fails as a same-group prior. If it does not, list it under same-author priors with an exclusion reason, and note the label conflict in the Appendix.

3. **major: a later direct test of MI selection against LDA is missing, and it answers the review's own open question.**
   - Text at fault: "no row compares MI with a label-driven LDA projection to the same small size, so MI is not shown to beat the projection the field already applied". Also in What the field needs next: "MI selection against intra-frame LDA from the energy pool at the same output size (5 to 30)".
   - Evidence: Gurban and Thiran 2009 (IEEE TSP 57(12), doi:10.1109/TSP.2009.2026513, published review in the collection) select DCT coefficients by maximum MI and by redundancy-penalised MI, and compare both with LDA on CUAVE.
     - Per the published review, LDA beats maximum MI from 4 to 20 features in visual-only tests (§V-B). This is exactly the small-size range where this paper's only gain lies.
     - The [later] Drugman, Gurban and Thiran 2007 (MMSP) is the conference precursor.
   - Fix: add Gurban and Thiran 2009 as [later] evidence in the M06 section, with its corpus named because it is not the IBM set. Say that the open comparison was later run, and that at small sizes LDA came out ahead. Reword or drop the first "next" item; for example, keep only "on the IBM corpus, with the variant chosen on the held-out set".

4. **minor: wrong source for intra-frame LDA.**
   - Text at fault: "at 100 coefficients the IBM pipeline also applies an intra-frame LDA projection after selection [[4]](#ref-4)".
   - Evidence: the 2000 workshop report keeps 24 energy-selected coefficients and applies LDA only across 15 stacked frames (Sec. 3.1.3–3.1.4, Fig. 3.1). The intra-frame LDA from 100 to 30 dimensions appears in Potamianos and Neti 2003, Sec. 2.1 [2], and in the target, Sec. 3.1.
   - Fix: cite [2] (or the target's Sec. 3.1) instead of [4].

5. **minor: the standing today is also level, and [13] adds nothing to the judgement.**
   - Text at fault: "today the best on that test set is the [later] 28.2% of the same group [[3]](#ref-3)". Also "A 2017 CNN-LSTM with a learned front end reached 5.07% on another partition [[13]](#ref-13)".
   - Evidence: 28.88 − 28.2 = 0.68 points, inside the 1.6-point threshold. The 2005 baseline template at n = 100 gives 28.6 in the same column (2005 Table 2), so the later gain is not significant either. [13] uses another partition and no coefficient selection; it is in the read list but supports no comparison in the text.
   - Fix: add "(0.7 points, also within the threshold)<!--calc-->". Either drop [13], or use it for one point: later systems on this corpus learn the front end and select no DCT coefficients, so the selection rule is obsolete. Do not leave it as a bare number.

6. **minor: the reversal claim is overstated.**
   - Text at fault: "at 100 coefficients three of the five MI variants are significantly worse than energy (Table 1), so for most variants they reverse".
   - Evidence: the abstract's "diminish" refers to the proposed method, eq. (4), which is level (28.88 vs 28.56). The three worse rows are two ablations (22 classes; 66 classes with uniform priors) and JMI-avg. Two of the margins, 1.78 and 1.84 points, only just exceed a threshold the authors give as "about 1.6%".
   - Fix: "for the proposed rule the gain vanishes; two ablations and JMI-avg are 1.8 to 3.7 points worse, at or beyond the authors' approximate 1.6-point threshold".

7. **minor: a sentence contradicts what the table shows.**
   - Text at fault: "The five-coefficient rows also drop the intra-frame LDA/MLLT that the 100-coefficient rows use (Table 1 caption), so no row isolates the selection rule from where the labels enter."
   - Evidence: at d = 5, neither arm has intra-frame LDA, so that column does isolate the selection rule. What is missing is a comparison of MI selection against a label-trained projection at the same size (see finding 3).
   - Fix: "The five-coefficient rows compare selection rules without the intra-frame LDA/MLLT that every operating-point system uses, so the gain is shown only where the field's own label-driven projection is switched off."

8. **minor: the usual-approach count hides that most of it comes from one laboratory.**
   - Text at fault: "of the 12 that state the selection rule, 11 keep the highest-energy coefficients".
   - Evidence: 8 of the 11 energy designs are reports of the same IBM front end: the 2000 workshop report, potamianos00c, 01_eurospeech, 01-impaired, 03_avsp, 03_eurospeech, huang03_avsp and the Proc. IEEE 2003 overview. The other three are Heckmann 2002, Heckmann 2003 and Scanlon 2003. The 13th DCT front end, Potamianos, Graf and Cosatto (ICIP 1998), is unclassified and not named.
   - Fix: add "8 of them reports of the IBM front end that this paper modifies" to the Usual-approach line, and name the unclassified DCT front end in the Appendix.

9. **minor: incomplete reference entries.**
   - Ref. 1 lacks its pages; Crossref gives 2037–2040.
   - Ref. 9 lacks its pages, which the target gives as 127–132.
   - The other DOIs (refs 2, 5, 6, 10–14) match their titles, venues and years.
   - Fix: add the page ranges.

10. **minor: no room left for the fixes.**
    - Evidence: the body before the Appendix is 6,932 characters with comments stripped, against a 7,000 cap that review-format.md says is not a target. Findings 1–3 add text.
    - Fix: trim the State-of-the-art paragraph (the [11], [12] uptake clause can shrink to one clause) and the M12 and M13 notes to make room.

Count: 10 findings (3 major, 7 minor).
