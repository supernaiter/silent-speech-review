Evaluator: a language model separate from the writer

# Evaluation: Jourlin, "Word-dependent acoustic-labial weights in HMM-based speech recognition" (AVSP 1997), wiki pid isca-jourlin97_avsp

Version check: the wiki source (`source/paper.pdf`, ISCA Archive scan, 4 pp., OCR in `sc_text.txt`) is the target workshop paper itself. Table 1 and Table 2 were checked against the rendered page image of p. 71 (the OCR garbles Table 2; the image is clean).

Checked and correct (no finding):
- Table 2 (page image): Acoustic 78% / 91%; Labial 25% / 40%; Synchronous equal 78% / 86%; Product equal 78% / 93%; Synchronous optimal 79% / 93%; Product optimal 79% / 93%. All Table 2 figures in the review match, including "79/93 vs 78/91" and "93% before and after" for the JLS product models. The OCR text reads "73 %" for product-equal PJ; the image shows 78%, which the review uses correctly.
- The contradiction with the abstract is real: the abstract says "For both speakers and both systems, the weights optimisation allows us to increase the recognition rate of our bimodal system", while JLS product models are 93% with equal and with optimised weights.
- Table 1 range 0.43-0.61 (PJ Silence and B 0.43, PJ P 0.61; JLS 0.44-0.54) and the 27 weights (26 letters plus silence) are correct. "Is not significant" (Sec. 4) and the proposal of a separate validation set (Sec. 4) are quoted and credited to the author correctly.
- PJ test size: 200 shots of four letters, 30% test, gives about 240 letters. The arithmetic is right and marked <!--calc-->. The JLS size is indeed not stated.
- Rogozan et al. 1997, Table 1 (p. 63, read from the page image because `text.txt` is a 545-byte stub and the OCR lost the cells): acoustic clean 90.8%, DI adaptive clean 95.4%, DI equal 87.8%. ICP-Grenoble corpus of 200 utterances, two-thirds learning and one-third test, "letter accuracy (correct letters minus inserted letters)". The review's 95.4% vs 90.8% and "on another split" are correct, and the metric is comparable (the target also counts insertions). The [concurrent] label (same workshop) is correct.
- Every DOI resolves to the stated title, authors and pages (Bregler 1993 ICASSP 557-560; Duchnowski 1994 ICSLP 547-550; Matthews 1996 ICSLP 38-41; Miyajima 2000 ICSLP vol. 2 1023-1026; Yu, Zeiler, Kolossa 2022 Sensors 22:5501; Jourlin SMC 1997 168-173).
- Yu et al. 2022: "outperforms oracle dynamic stream-weighting" and the 51% average relative WER reduction on LRS2/LRS3 match the abstract. The table's state-of-the-art cells are "–", which is correct for a different task.
- Body (Verdict to before the Appendix) is 6,871 characters without the calc markers. No banned or pipeline wording before the Appendix, and English only.

## Findings

1. **Major: the M03 "standard" verdict rests on a per-unit credit to Bregler et al. 1993 that a read source contradicts.**
   Text at fault: "the paper credits unit-dependent weighting to an earlier neural-network letter recognizer (Sec. 2.1) [4]"; "The per-unit idea predates the paper, by its own account [4]"; "Verdict: standard: not ahead by design, since unit-dependent weights came first". The Appendix and audit record Bregler 1993 as "per recognition unit (the target's description of [4])" with the weight rule "not described".
   Evidence: Bregler 1993 is not in the collection and was not read. Duchnowski et al. 1994, which was read and comes from the same group, describes its combination weights as "computed dynamically during recognition to reflect the estimated reliability of each modality. These 'entropy weights' [2] ...", and its [2] is Bregler, Hild, Manke, Waibel, ICASSP '93. So the best available description of Bregler 1993's weighting is entropy-based reliability weights computed per frame and shared by all units. The audit labels Duchnowski's own weighting exactly that way ("one weight pair per frame shared by all units"). That contradicts both the target's loose wording and the review's "per recognition unit" label, and it also means Bregler 1993's rule is described (automatic) and is not unclassified. The verdict rule forbids resting a verdict on an unread paper.
   Fix: drop "since unit-dependent weights came first" as the ground for the verdict. Either read Bregler 1993 and quote its weighting rule, or label Bregler 1993 automatic with frame-level entropy weights (as Duchnowski 1994, Sec. 2, attributes them) with unknown or per-frame granularity. Then rest "standard" on what holds: no gain shown beyond one point over the best equal-weight system, the author's own "not significant", and weights within 0.43-0.61. Alternatively, consider whether per-unit trained weights in an HMM are a first demonstration of the design, and say why that does not earn `ahead` (no effect demonstrated). Update the Verdict, M03 section, Appendix granularity count, audit decision and slots note to match.

2. **Major: Duchnowski et al. 1994 is mischaracterized in the standing sentence and in the "usual approach".**
   Text at fault: "the closest earlier task, one speaker's spelled English letters, gained a 30% clean error-rate reduction from fusion [2]" (Verdict; also verdict.json `standing.basis`: "one speaker's continuously spelled English letters"), and "3 set weights automatically, for example from output entropy during recognition [2]".
   Evidence: Duchnowski Sec. 1: "continuously spelled names and nonsense letter sequences of arbitrary length using the German alphabet". The letters are German, not English. One male speaker is correct (Sec. 3). The 30% is "Error rate reduction varied from 30% for clean data to 37% for noisy speech" for the best parameterizations (gray level, LDA) on data set mumi-2 (Sec. 3.1, Fig. 3). Footnote 3 says the bias "b in Eq. 2 was set to the empirical optimum for each parameterization and noise condition", so the entropy weights are only partly automatic: their offset was tuned per condition on the reported data.
   Fix: write "one speaker's spelled German letters". Add "best visual parameterization" to the 30%. In the usual approach, say the entropy weights carried a bias tuned per noise condition (Duchnowski, footnote 3), or count it as a hybrid of automatic and manual-per-condition.

3. **Major: the M03 usual-approach count is not a design count, and several priors left "unclassified" have described rules.**
   Text at fault: table cell "Automatic or trained weights shared by all units, of 4 stating a rule (3)" and slots.json M03 `field`/`n`=4/`matched`=3. The prose says "4 state a weight rule: 3 set weights automatically ... where granularity is stated, 3 of 4 share one weight among all units".
   Evidence (audit decisions): the 3 automatic are Duchnowski 1994, Meier 1996 and Adjoudani 1996. The 3 "one weight for all units" are Duchnowski 1994, Matthews 1996 and Su & Silsbee 1996. Only Duchnowski is in both sets, so the combined design "automatic and shared by all units" has 1 confirmed member, not 3. In addition:
   - Rogozan et al. 1997 (read) states their own earlier work used "empirically-obtained optimal modality weights (Alissali et al., 1996)", so Alissali 1996 has a manual-per-condition rule, not "weight rule not described".
   - Bregler 1993's rule is described via Duchnowski (finding 1).
   - The target says Su & Silsbee use "the same global weighting ... for all recognition units" when the audio is noisy.
   - Two of the three "automatic" priors (Duchnowski, Meier) are neural-network recognizers. Among earlier HMM recognizers the rule is mostly empirical or global (Matthews manual, Alissali empirical, Su & Silsbee global; Adjoudani automatic). This fits the author's own statement that "most of the HMM-based acoustic-labial systems works without even considering the weighting as a problem" (Sec. 2.1), which the review neither credits nor answers.
   Fix: reclassify Alissali 1996 (manual per condition, from Rogozan's description) and Bregler 1993 (automatic entropy, from Duchnowski's description). Report the rule counts and granularity counts separately with their denominators, and put only a true design count in the table cell (for example "Automatic or trained weights (3 of 6 stating a rule)", or the HMM-only split). Credit the target's Sec. 2.1 claim about HMM systems and say whether the population supports it.

4. **Major: the later study Miyajima et al. 2000 is misreported, and the main "next experiment" was already run there.**
   Text at fault: "Even the later study's 47-81% error reduction changes HMM training and weight granularity together [7]", and "What the field needs next: M03: per-unit against one global weight, fitted by the same criterion ...". Also the M03 State-of-the-art line and the Verdict's "per-unit weights are never tested against one global weight" (true of the target, but the review presents the comparison as still open).
   Evidence: Miyajima 2000 compares globally tied stream weights (GT-SW) against model-dependent stream weights (MD-SW) within the same HMM type (Fig. 5 panels a-1 vs a-2 for ML-HMMs, b-1 vs b-2 for MCE-HMMs; Sec. 4.5-4.6). It initializes MD-SW from the optimal global weight, and the authors conclude "further error reduction can be achieved by the use of model-dependent stream weights" (Sec. 5; also "The system performance is further improved by introducing model-dependent stream weights", Sec. 4.6). Only the 47-81% headline (ML+GT-SW vs MCE+MD-SW) mixes the two changes.
   Fix: say that Miyajima 2000 ran the per-unit vs global test the target lacks, with discriminatively trained weights on 35 speakers, under added noise, and found a further reduction. Reword the next-experiment item to what is still open after 2000 (for example, per-unit vs global under the error-count criterion on a held-out set in clean conditions, or on the target's corpora). Consider Potamianos & Graf, ICASSP 1998, "Discriminative training of HMM stream exponents" (cited by Miyajima as ref. 2) as a [later] item on trained stream exponents.

5. **Minor: "one point or none" leaves out the baseline and hides the JLS synchronous +7.**
   Text at fault: "since the gain is one point or none" (M03 verdict). verdict.json `short`: "lift French letter recognition by one point or none (79%, 93%)". Verdict: "the gain it credits to the weights is one point for speaker PJ ... and nothing for the product models of speaker JLS".
   Evidence (Table 2): against the same system with equal weights the gains are PJ +1/+1 and JLS +7 (synchronous)/0 (product). Against audio-only they are PJ +1 and JLS +2. "One point or none" is true only against the best equal-weight system.
   Fix: name the baseline, e.g. "one point or none over the best equal-weight system (+1 and +2 over audio-only)". The "claims outrun" bullet already explains the +7 correctly; make the Verdict and `short` consistent with it.

6. **Minor: the standing sentence compares across tasks without the one measure that travels.**
   Text at fault: Verdict sentence 1, which juxtaposes 79%/93% with Duchnowski's "30% clean error-rate reduction" and Rogozan's 95.4% vs 90.8%.
   Evidence: relative error reduction over audio-only is the only measure shared by all three. Target: PJ (22-21)/22 ≈ 5%, JLS (9-7)/9 ≈ 22%. Duchnowski: 30% clean (with per-condition bias). Rogozan DI adaptive: (9.2-4.6)/9.2 = 50% clean.
   Fix: add these figures with <!--calc-->. This places the target clearly below both the earlier and the [concurrent] fusion gains in clean audio, which is the standing statement the format asks for.

7. **Minor: the Jourlin SMC 1997 companion [9] is labelled [concurrent] and counted as a separate design without a check that it is not a version of the same paper.**
   Text at fault: Appendix, "[concurrent] included 9, among them ... the author's companion paper on weight estimation [9]". Reference 9, "Concurrent; same-author companion on weight estimation."
   Evidence: IEEE SMC 1997 (Orlando, October 1997) falls within ±6 months of the target's September 1997 date, so "[concurrent]" is right by date. The title ("Estimating acoustic-labial weights in connected speech recognition systems based on HMM", 6 pp.) and author suggest the same method, probably in a longer form. Under the rules, true versions of the same paper are merged and not counted as a separate concurrent design. Its content is not described anywhere, so it is cited only to fill the population.
   Fix: check the SMC abstract (IEEE Xplore abstract page). If it is the same simplex per-unit method, merge it as a version (concurrent count 8) and say in one body sentence whether it reports more data (for example a held-out set or noise). If it is different, say how in one phrase.

8. **Minor: Cox et al. 1997 [8] appears only in the Appendix inclusion rule.**
   Text at fault: "every earlier recognizer cited by the two [concurrent] weighting papers [8], [3]".
   Evidence: the citation has a real role (citation tracing for the population), so it is not merely decorative. But its substance is relevant to the M03 comparison and unused: [concurrent] per-SNR weights from an entropy-derived confidence of the audio recognizer. Together with Rogozan and Meier 1997, it shows that the concurrent norm was reliability- or SNR-driven global weighting.
   Fix: optional. Add a half-sentence in the M03 usual-approach paragraph noting that the three [concurrent] weighting papers at the same workshop all adapt one global weight to noise (Cox [8], Rogozan [3]), while the target fixes per-unit weights for clean audio only.

9. **Minor: the audit labels Rogozan and Miyajima as priors.**
   Text at fault: audit `read_fulltext_word-dependent-...` entries with `"role": "prior"` for `isca-rogozan97_avsp` (concurrent) and `isca-miyajima00_icslp` (later).
   Evidence: these conflict with the body labels ([concurrent], [later]) and with the dated population.
   Fix: set the roles to "concurrent" and "later" under the slug-suffixed key.

10. **Minor: the "fitted on training data" criticism should be credited to the author where he raises it.**
    Text at fault: "the weights are fitted on the data that trained the HMMs, with no held-out set" (M03 section, stated as the review's finding).
    Evidence: the author writes "we can use a validation set, distinct of both learning and test sets to estimate the weights. This should lead to a better estimation of these weights" (Sec. 4). The "claims outrun" bullet credits this, but the M03 section does not.
    Fix: add "as the author acknowledges (Sec. 4)" to the M03 sentence.

Total: 10 findings (4 major, 6 minor).
