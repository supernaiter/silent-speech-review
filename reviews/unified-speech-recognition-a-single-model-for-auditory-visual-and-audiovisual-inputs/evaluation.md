# Evaluator: a language model separate from the writer

Review evaluated: Unified Speech Recognition (Haliassos et al., NeurIPS 2024; first public arXiv:2411.02256, 2024-11). Date: 2026-12-06.

Summary: 17 findings in the review (1 high, 6 medium, 10 low) and 1 finding outside it, in published reviews. No verdict changes. The M12 spread count is wrong because seed tables in appendices were missed. The state-of-the-art criticism needs the authors' own qualification and the setting of the comparison. Several points are presented as the reviewer's findings when the authors make them themselves.

Checked and correct: version (arXiv v1, PDF hash matches); Table 1a (85.5% unshared against 36.4% shared VSR; 57% relative); the Sec. 4.1 wording on "self-supervised pre-training" and "curriculum learning"; Table 2 and Fig. 2 (37.8/40.7/45.6%); Table 4 (22.3, 26.6, 29.1%); Table 5 (21.5/1.2/1.1 against Auto-AVSR 19.1/1.0/0.9; LP Conformer 12.8% at 100,000 h); Table 6 (15.4/1.9/1.9 against 14.6/1.5/1.5); Table 12 (46.4 against 38.6%); Table 15 (five seeds, Base only); Tables 16 and 17; the Sec. 5.2 "433 vs. 1,759 hours" wording against 223 labelled LRS2 hours; the Sec. 5.1 "1.1% WER for VSR" slip; USR 2.0 at 17.6/0.9/0.8% from 656 labelled and 2,649 unlabelled hours, 23.7% against 26.9% at Large and 30 h, and "halves training time"; Ma et al. 2022 with ten runs; the AV-CPL quotes ("do not require filtering", EMA tracking) and the u-HuBERT quote; DOIs for Makino et al., Ma et al. (NMI 4, 930-939) and Auto-AVSR. In the four reused tables every published key and list prefix is unchanged; the new entries are appended. No banned or process wording and no CJK characters appear in the review, its JSON fields, the plan, the reference notes or the appended table entries.

Population check (185 date-unresolved of 1,048): this bin does not affect the absence claims. It has 0 hits for confidence filtering, attention pseudo-labels and in-training teachers, so "0 of 648" and "one prior design" hold whatever the true dates. It could affect only the M12 spread count (see F1 and F17). Verdicts do not depend on it.

---

## F1. High. M12 run-spread count is wrong (1 of 124)

- Location: M12 Usual approach; table row M12 (pattern match 123); slots.json M12 (n 124, matched 123); Appendix M12; appended entries in the M12 table (usual approach, dated counts, read outcome).
- Evidence: at least one more prior LRS3 study in the population reports run spread. Lohrenz et al., "Relaxed Attention for Transformer Models" (arXiv:2209.09735, 2022) evaluates lip reading on LRS3. Its App. A.5 (Table 7) tests "statistical significance when using 5 different random seeds". The study is in the 648 prior set: it appears in the M02 pseudo-label and M03 self-supervision prior hit lists. u-HuBERT [3], which the review cites and has read, reports "the WER mean and standard deviation over five runs when fine-tuning" on 433 h of LRS3 (App. B.4, Table 15). The review places u-HuBERT outside the population, but it is a deciding prior for this very review. Both passages sit after the reference list, so matching that stops at the references misses them. The same cut would also miss the target's own seed table (App. H). The claim that only "the same group's Ma et al." reports spread is therefore false.
- Fix: recount over the full text, appendices included. Write "2 of 124 prior studies naming LRS3 report run spread (Ma et al., ten runs; Lohrenz et al., five seeds), and u-HuBERT reports five fine-tuning runs [3]". Set M12 matched to 122 or fewer and correct the appended M12 entries. Drop "the same group's" as an exclusive claim. Cost about +70 characters; offset by the cuts in F7 and F10.

## F2. Medium. The abstract's state-of-the-art claim: the authors' own qualification and the setting of the comparison

- Location: Verdict, sentence 5; verdict.json "short" and "position"; M12 discussion, first sentence.
- Evidence: the abstract says "achieves state-of-the-art performance compared to recent methods on LRS3 and LRS2 … as well as on the newly released WildVSR dataset". The authors qualify this themselves in the body. Sec. 5.2 says USR "approaches top results [27, 52, 53], which use significantly more labelled data". App. E says WildVSR results are "similar" to RAVEn with self-training. The winning rows are not like-for-like. Auto-AVSR at 3,448 h uses separate models, and its labels "include automatic transcriptions from ASR models trained on large-scale, often non-public datasets" (Table 5 note). USR uses 433 labelled and 1,326 unlabelled hours with one model. The numbers in the review are correct. However, the Verdict states "fails" without saying that the body concedes the point or that the leading systems use a different label regime. The M12 section credits Sec. 5.2, but the Verdict does not.
- Fix (Verdict, about the same length): "The abstract's unqualified state-of-the-art claim is contradicted by Tables 5, 6 and 12, where separate supervised models with several times more, partly ASR-transcribed, labelled hours lead; the body itself says USR 'approaches top results' (Sec. 5.2)." Change verdict.json "short" to match.

## F3. Medium. "Best separate models" picks the wrong row

- Location: Verdict, sentence 3.
- Evidence: in Table 4 (Large, LRS3+Vox2, high-resource), the best separate-model VSR result is Lip2Vec at 26.0%, not BRAVEn at 26.6%. USR's 22.3% still wins.
- Fix: "(22.3% against 26.0% for Lip2Vec and 26.6% for BRAVEn, Table 4)", or drop "best". Cost +20 characters.

## F4. Medium. "Mostly" is not supported by 86 of 648

- Location: M03 Usual approach, first sentence; table row M03.
- Evidence: "Separate models per task, mostly after self-supervised pre-training (named in 86 of 648 …)". 86 of 648 is 13%, and it is a mention count. The count also measures self-supervision, not separate models, which is the design the slot is about.
- Fix: replace "mostly" with "often", or give a denominator in which self-supervision is the majority. Say that the table count is the self-supervision mention count. Net 0 characters.

## F5. Medium. The M02 ablation caveat ignores the spread the paper does report

- Location: M02 discussion, sentence 2 ("single Base, 30-hour ablation cells with no spread reported").
- Evidence: Table 15 gives a seed SD of 0.40 for Base low-resource VSR (36.2 ± 0.40), close to the Table 2 setting. The filter gain (2.9 points) and the CTC-attention gain (7.8 points) are far larger (inference). App. D.1 and Table 10a also sweep the thresholds with pre-training (36.0 to 37.7%) and report results "consistent across a range of different thresholds". What remains open is scale (Base only, 30 h), not noise.
- Fix: "USR's additions are ablated on Base at 30 h only; the gaps (2.9 and 7.8 points, Table 2) exceed the 0.4-point Base seed SD (Table 15)." About the same length.

## F6. Medium. The M12 state-of-the-art line gives no result on the slot's own step

- Location: M12 State of the art; table row M12 (State of the art column).
- Evidence: M12 is about "state-of-the-art claims and run spread". The line gives only WER values. Published reviews use USR 2.0's App. Table 13 (mean and SD over three seeds, low-resource LRS3) as the M12 protocol reference. The writer already appended that quote to the M12 table, but the body does not use it.
- Fix: add "USR 2.0 gives mean and SD over three seeds (App. Table 13)". Cost about +60 characters.

## F7. Medium. In-paper inconsistency missed: App. H cites u-HuBERT for omitting error bars

- Location: Where the claims outrun the evidence (new bullet), or M12 discussion.
- Evidence: App. H: "Due to high computational demands and in line with previous studies [13, 17, 18, 15, 16], we do not include error bars for our main results." Reference [16] is u-HuBERT, which reports mean and SD over five runs (its App. B.4, Table 15). The paper's appeal to field practice therefore misdescribes one of its own cited works.
- Fix: one bullet, about 110 characters. Offset it by dropping the question "Which five seeds were used for Table 15?" (about 45 characters), which does not bear on any verdict, and by the shortening in F10.

## F8. Low. The Verdict's state-of-the-art sentence needs the qualifier used elsewhere

- Location: Verdict, last sentence.
- Evidence: "USR 2.0 now leads public-data LRS3 with one model at 17.6/0.9/0.8%". The bare state of the art in the published M12 table is SynthVSR at 16.9%, on public audio-visual data with an LM and synthetic video. Published reviews describe USR 2.0 as best "without an external LM or synthetic video". USR 2.0's 17.6% also comes from a Huge model.
- Fix: add "without an external LM" (+25 characters), as the M12 section already does.

## F9. Low. The u-HuBERT comparison is anachronistic and is the authors' own point

- Location: M03 discussion, first sentence.
- Evidence: the review sets u-HuBERT's 2022 claim ("on par or better than") against BRAVEn (2024). At u-HuBERT's time, the separate AV-HuBERT Large model had 28.6% against u-HuBERT's 29.1% (Table 4). The target itself says u-HuBERT "does not reach the performance of separately fine-tuned models [17, 18]" (Sec. 1).
- Fix: "The authors note that u-HuBERT trails separately fine-tuned models (Sec. 1; 29.1% against 26.6% for BRAVEn, Table 4); USR reverses it (22.3%)." About the same length.

## F10. Low. Table 17: credit the authors' own conclusion

- Location: M03 discussion, last sentence ("pseudo-labelling does most of the work").
- Evidence: App. K states this conclusion: "semi-supervised training (without pre-training) significantly surpasses the self-supervised baseline".
- Fix: "… 43.9% (Table 17), as the authors note (App. K)." Drop "pseudo-labelling does most of the work" (net about −20 characters).

## F11. Low. Table 1a: credit how the authors frame it

- Location: M03 discussion, sentence 2.
- Evidence: Sec. 4.1 already attributes the 85.5% to "optimisation challenges, in line with prior research [13, 17]". The review's "(inference)" restates the authors' framing and presents it as a weakness. The finding the review can claim is narrower: the unshared baseline omits the remedies that separate models use.
- Fix: keep the inference, but open with "As the authors state (Sec. 4.1), unshared VSR from scratch hits known optimisation problems; …".

## F12. Low. The Appendix M03 design count contradicts the body

- Location: Appendix M03, modality-dropout-training ("one prior design, AV-CPL; the rest cite u-HuBERT").
- Evidence: the body names three prior single-model designs (Makino et al., u-HuBERT, AV-CPL). Makino et al. is in the population but the single-model pattern misses it. u-HuBERT lies outside the population boundary.
- Fix: "three prior designs: AV-CPL by pattern; Makino et al. and u-HuBERT read directly". Appendix only, so it does not count against the body.

## F13. Low. BRAVEn, the main comparator, has no reference entry

- Location: Verdict and M03 (BRAVEn 26.6%); Appendix same-group line.
- Evidence: BRAVEn (Haliassos, Zinonos, Mira, Petridis, Pantic, ICASSP 2024, pp. 11431-11435; first public 2024-04, prior) is the review's main numeric comparator and a same-group prior design, but it has no numbered reference.
- Fix: add it as a numbered reference with its ICASSP 2024 bibliographic data, marked as a same-group prior.

## F14. Low. LP Conformer reference mixes versions

- Location: reference 10.
- Evidence: the entry gives the arXiv title ("Conformers are All You Need …") with the ICASSP 2024 venue and pages. The ICASSP 2024 paper is titled "Conformer is All You Need for Visual Speech Recognition", pp. 10136-10140, doi:10.1109/ICASSP48485.2024.10446532.
- Fix: use the ICASSP title and add the DOI.

## F15. Low. u-HuBERT reference uses the arXiv title for a NeurIPS entry

- Location: reference 3.
- Evidence: the NeurIPS 2022 paper is "u-HuBERT: Unified Mixed-Modal Speech Pretraining and Zero-Shot Transfer to Unlabeled Modality" (Advances in Neural Information Processing Systems 35), doi:10.52202/068431-1538.
- Fix: use the proceedings title as the main title, add the DOI, and keep the arXiv title as a note.

## F16. Low. New unsuffixed top-level state-of-the-art key in a reused published table

- Location: appended M03 modality-dropout-training table.
- Evidence: the published table had no top-level state-of-the-art key. This review adds one without the slug suffix (USR 2.0, 17.6%). The plan says entries are appended "under keys ending in the slug". No published key changes, so the table is still append-only, but the bare key now sets a topic-wide state of the art for other reviews.
- Fix: keep only the slug-suffixed key, or confirm that the topic-wide key is intended.

## F17. Low. The Appendix should report what the unresolved bin holds for M12

- Location: Appendix population line and Appendix M12.
- Evidence: the date-unresolved bin holds 38 LRS3 studies and 12 run-spread hits, and their overlap is not reported. Studies from January to April 2024 with no month would count as prior.
- Fix: add the overlap of the two (and their dates, if any are prior) to the M12 Appendix line.

---

## Outside this review

## O1. SynthVSR DOI is wrong in four published reviews

- Location: on main, the reference lists and BibTeX of the published reviews of AKVSR, confidence-based self-training for EMG-to-speech, VALLR, and Ma et al. 2022 (visual speech recognition for multiple languages in the wild).
- Evidence: they give doi:10.1109/CVPR52729.2023.01806, which is registered to "Post-Processing Temporal Action Detection" (Nag et al., CVPR 2023, pp. 18837-18845). SynthVSR (Liu et al., CVPR 2023, pp. 18806-18815) is doi:10.1109/CVPR52729.2023.01803. The wiki source record for SynthVSR carries the same wrong DOI, which explains how it spread. This review does not cite SynthVSR. A correction to the four reviews is not yet on main.
- Fix: correct the four reviews (review text, README and BibTeX) and the wiki source record to .01803.
