Evaluator: a language model separate from the writer

Evaluation of `a-silent-speech-interface-with-machine-learning-recognition-model-using-microneedle-array-electrodes.md` (wiki pid doi-10.1016-j.snr.2025.100407), 2026-12-11.
Sources checked: the target's own text (`papers/doi-10.1016-j.snr.2025.100407/source/text.txt`, sha256 61eb5437…, ScienceDirect open-access version of record; Crossref record created 2025-11-21, so first public 2025-11 holds); Meltzner 2018 source text (`papers/doi-10.1088-1741-2552-aac965`); Benster 2024 (`papers/arxiv-2403.05583`); Crossref records for all ten references; publisher-portal summaries of Tian 2022 (ECNU Pure, AZoNano, StatNano; the Cell Press full text returned 403); web searches for microneedle, dry-needle, intramuscular/fine-wire and epidermal/tattoo facial EMG speech decoders. No linkedin.txt exists in the work dir, so nothing to check there.

Overall: version, body length (6,602 characters before the Appendix), English only, no pipeline vocabulary before the Appendix, `short` without slot codes, numbers 5.6x (0.04005/0.00716), 34% relative, 24.4%, 8.9%, 1.4%, 95.63%/88.13%, 92.64% all match their sources. The M05 `ahead` by design survives the counterexample hunt. The problems are the Tian 2022 characterisation, the reasoning in the M12 section, and a weaker-than-available basis for the standing.

## Findings

1. **major — Tian 2022 is described with facts the review does not have, and probably is not a silent-speech recognizer.**
   Text at fault: Verdict "EMG fused with a jaw-side mechanical channel was already reported [[3]], [[4]]"; M05 "two feed it to the classifier [[3]], [[4]]"; Appendix "2 fusing the mechanical channel (confirmed) … [[3]] from the target's Table 3".
   Evidence: the target's Table 3 gives only "H. Tian et al. (2022) [21] | EMG+DGEMS | 71 | | 96.85". It does not say where the sensor sits, whether speech was silent, or whether the channels are fused. Publisher-side summaries say that two patches sit "on the chin and throat". They describe the mechanical channel as capturing "mechanical vibration" and report accuracy ">95% under noise". That points to voiced speech with a throat-vibration channel. If so, Tian 2022 falls outside the topic's own inclusion rule ("silent-speech recognizers"), and the mechanical channel is not "jaw-side". The figure caption does say the features are "fused", so the fusion part holds. The other two attributes come from no source the review read.
   Fix: rest "standard" for the strain channel on Kang 2025 [4] alone, which was read and is enough for `standard`. Either drop [3] from the Verdict and the count, or describe it only as "EMG with a chin-and-throat mechanical sensor, speaking mode not stated in the target's table". Restate the population as 2 prior silent recognizers, 1 fusing (Kang), and add Tian as unclassified if it is kept. Delete "jaw-side" for [3].

2. **major — the M12 section undoes the strain gain with an argument that does not hold, and names the wrong conclusion.**
   Text at fault: "The 34% relative strain gain comes from one run per configuration, while the decoder ablation spans 8.5% to 8.7% for a single module swap (Table 4); the run spread is unknown, so the size of the strain gain is not established. This undoes the paper's comparison with Table 3, which the authors themselves call 'not necessarily comparable' (Sec. 3.2)."; Verdict "The strain gain, 12.9% to 8.5% WER, rests on one validation run per configuration…".
   Evidence: a 0.2-point difference between two architectures says nothing about seed-to-seed spread. The validation set is 10% of 1,396 words × 5 sets, about 700 tokens. On that set, 8.5% against 12.9% is a gap of roughly 2.7 binomial standard errors<!--calc-->. The validation losses (about 0.30 against 0.48, Sec. 3.2, Fig. 5(a)) point the same way. One run per configuration does not plausibly erase a 4.4-point gap. The rule says M12 earns a section only when it undoes a named conclusion. The conclusion actually at risk is the headline itself: "a solid WER of 8.5% for a dataset of 1396 words" (Abstract, Conclusion). It is a validation-curve value ("During training, the WER was 8.5 %", Sec. 3.2, Fig. 5(b)). The paper does not say whether it is the final or the best epoch, and no test-split WER is given. The Table 3 comparison is one the authors already disclaim, so "undoing" it adds nothing.
   Fix: keep the M12 section, but name the headline 8.5% as the undone conclusion, as a validation value with possible epoch selection and no test-split score. Delete the Table 4 run-spread argument. In the Verdict and M05, attribute the doubt about the strain gain to the contact-force confound, which the review already raises (Sec. 2.1 quote) and which is the real open point. Do not attribute it to one run per configuration. Add a question: is 8.5% the final-epoch or the minimum validation WER?

3. **major — the standing basis against Meltzner 2018 omits the decisive difference and states an unmarked inference.**
   Text at fault: "the nearest reference, then and now, is 8.9% WER on a 2,200-word vocabulary of continuous mouthed phrases with a grammar, speaker-dependent [[2]], a harder unit"; verdict.json basis "The prior unit (continuous phrases with a grammar) is harder than single words".
   Evidence: whether grammar-constrained phrases are "harder" than isolated words from a 1,396-word list is debatable. The grammar constrains decoding, while isolated words carry no context. The sentence is the reviewer's inference with no marker. The difference that settles it is in the sources. Meltzner's Corpus 3 was built "to test the ability to recognize words that were previously unseen during model training" (Meltzner 2018, Methods/Corpus 3). The target, in contrast, has "five sets of data" per word and a random 7:1:2 split (Sec. 3.2), so the other tokens of almost every validation word are in training. That makes the task closed-set classification of seen words. The "no shared measure" label is correct, but the reason should be this one. "Then and now" is also asserted without naming later open-vocabulary silent-EMG results. Benster et al. 2024 (arXiv 2403.05583, prior to the target) reports 12.2% WER on the Gaddy silent-EMG benchmark. That is open-vocabulary sentences from one speaker, so it is not matched, but `today` should say why it is excluded.
   Fix: replace "a harder unit" with "Meltzner tests phoneme models on words unseen in training, while every word in the target's validation set also occurs in its training set (five recordings per word, random split, Sec. 3.2)". Mark any remaining judgement with <!--calc-->. In `standing.today` and the M12 State of the art line, add one clause: open-vocabulary silent-EMG sentence decoding is at 12.2% WER (Benster 2024, prior) but is a different task.

4. **minor — "no held-out test score" contradicts the review's own LOSO sentence.**
   Text at fault: Verdict "no held-out test score is reported (M12)" against M12 "With one subject held out, WER is 24.4% (Table 2)".
   Evidence: Table 2 is a held-out-subject score. The paper calls it a "validation dataset" (Sec. 3.2), but it is held out.
   Fix: "no score on the 20% test split is reported; the only held-out figure is 24.4% WER with one subject left out (Table 2)".

5. **minor — the authors' own priority claim is not credited.**
   Text at fault: M05 "The needle electrode is new to speech decoding (Appendix)".
   Evidence: the Highlights state: "Micromachined flexible microneedle array (MNA) electrodes was first used in an SSI system, and achieved excellent sensing performance." (notes t19). The rules require crediting the authors' claims before confirming or criticising them.
   Fix: "The authors claim the first use of microneedle electrodes in a silent speech interface (Highlights); none of the 11 earlier speech decoders in the Appendix contradicts it."

6. **minor — the M05 `ahead` holds, but the denominator undersells the evidence.**
   Text at fault: "none of the 11 earlier speech decoders in the Appendix records EMG through skin-penetrating needles".
   Evidence: the 11 are mostly works the target cites. The absence rests on the term search over the whole collection (46 extra source-text matches plus the 30-item recall sample), and that is what supports it. My own search outside the collection (microneedle, dry-needle, intramuscular/fine-wire/hooked-wire facial EMG; epidermal and tattoo electrodes, which are non-penetrating) found no earlier speech decoder with skin-penetrating EMG. The closest hits are not decoders: microneedle facial EMG for facial-palsy monitoring (npj Digital Medicine 2024), Kim 2015/2018 microneedle sEMG for limbs, and the intracortical microneedles of Ibayashi 2018. The concurrent Kurotaki preprint (posted 2025-11-07) rejects microneedles. So the verdict stands.
   Fix: none needed for the verdict. Optionally state the full-collection keyword basis next to the 11 in the Appendix line.

7. **minor — the M05 State of the art line is not the best non-penetrating result.**
   Text at fault: "With non-penetrating facial electrodes, 92.64% on 110 words (2021) [[6]]".
   Evidence: Meltzner 2018 ([2], read) reaches 8.9% WER on a 2,200-word vocabulary with non-penetrating face-and-neck sensors, a far larger task. The 92.64% is an accuracy on a different vocabulary. The audit itself labels it "electrode-construction reference, not the target task".
   Fix: either name it as the reference electrode result, or use [2] as the best non-penetrating large-vocabulary result. The table cell already correctly shows "–".

8. **minor — the M12 "Usual approach" line is a single study, not a field default.**
   Text at fault: "**Usual approach:** The nearest earlier large-vocabulary study reports WER per subject and data set…".
   Fix: state the default (a score on a held-out test split or held-out sessions, reported per subject), then cite [2] as the example.

9. **minor — wrong page range for Shafiq 2024.**
   Text at fault: reference 8, "IEEE Access, 2024, 12, 14028-14039".
   Evidence: Crossref and the target's reference list both give 14027-14039.
   Fix: change to 14027-14039 in refs.json, .bib and the row JSON.

10. **minor — the motion-robustness bullet compares figures from different test sets.**
    Text at fault: "93.1% and 95% against 95.3% on 16 words (Sec. 3.2, Fig. 9) come from one user with ten repetitions per word, so the gap is about four trials".
    Evidence: 95.3% comes from the resting classification test (Fig. 7(a)), whose user count and repetitions are not given. The ten repetitions apply only to the motion test (Fig. 9). "About four trials" (2.2% of 160<!--calc-->) applies only to the head-shaking case. The elbow case differs by 0.3 points, under one trial.
    Fix: "head shaking 93.1% and elbow waving 95% (one user, 16 words × 10, Fig. 9) against 95.3% at rest from a separate test (Fig. 7(a)); the larger gap is about four of 160 trials".

Checked without finding: DOIs, titles, venues and years of refs 1-7 and 9-10 against Crossref. The author list of [3] matches Crossref, not the target's reference list, which is correct. [concurrent] for Kurotaki (2025-11-07 against 2025-11) is right. Kang 2025 (2025-04-21) is 7 months before the target, so prior is right. The strain channel is one channel ("Channel 6", Sec. 3.2), consistent with "a strain channel" throughout. RMS 5.6x and the "amplitude is not SNR" critique are right. M07 `not_reported` (no lexicon or LM stated for CTC, Sec. 2.3) is right.

Count: 10 findings (3 major, 7 minor).
