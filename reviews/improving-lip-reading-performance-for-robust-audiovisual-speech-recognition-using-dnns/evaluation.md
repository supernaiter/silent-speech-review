Evaluator: a language model separate from the writer

Target: isca-thangthai15b_avsp (FAAVSP 2015, Vienna, 11-13 September 2015; first public 2015-09). Source text checked: the collection's text for the target (ISCA PDF), Howell et al. IVC 2016 accepted manuscript (imavis-58310-visunits), Howell's PhD thesis (UEA eprint 53395, dated May 2015, target ref. [18]), Thangthai 2017 (isca-thangthai17-dnnsdt), Thangthai PhD thesis 2018 (UEA eprint 69215), Heckmann 2001, Duchnowski 1994, Mroueh 2015, Potamianos 2001, the M06 audit, and published M06 topic tables at origin/main. DOIs checked against the publisher registry.

## Findings

1. **major. The prior best is cited from a later source and labelled [later].**
   Text: Verdict: "against the corpus authors' 76.14% HMM system, submitted in June 2015 and printed later [[2]]"; ref. 2 is tagged "[later]"; verdict.json `prior_best` cites [@howell2016visual].
   Evidence: the IVC paper was received 26 June 2015, accepted 3 March 2016 and printed July 2016 (vol. 51), and it cites "Thangthai et al., 2015" itself. Under the ±6-month rule it is concurrent or later, so it cannot be the prior best. The same 75.58% and 76.14% numbers are already in Howell's PhD thesis, "Confusion Modelling for Lip-Reading", UEA, May 2015: Table 7.4 gives monophone 66.29 against triphone 75.58, and Table 7.7 gives 75.58 against 76.14, with the triphone protocol in Sec. 7.3.1. The target cites this thesis as ref. [18] (Sec. 4.1) but reports neither of its numbers. As a result, the review labels the same work [later] in its references and uses it as prior work in its standing, its M06 and M12 sections and its appendix (the audit's `read_prior` also lists imavis-58310-visunits).
   Fix: cite the May 2015 thesis as the prior for 75.58% and 76.14% (Tables 7.4 and 7.7). Keep the IVC paper only as the [later] journal version, or drop it. Add the paper's own gap: it cites the thesis but never compares against its 75.58% HMM.

2. **major. The 84.67% against 76.14% comparison is not like-for-like, so "ahead by result" (rule b) is not established against prior work.**
   Text: verdict.json basis: "Same corpus, speaker and ten-fold split as the corpus authors' HMM systems"; M06: "so the verdict rests on the result ... and the corpus authors' best bigram system by 8.53".
   Evidence: in Howell's thesis Sec. 6.x the folds are drawn at random ("split randomly into 10 folds"), and no source says they are the target's folds. The 76.14% system also trains a confusion model on a separate fold. Howell's features are combined AAM with Δ and ΔΔ terms and z-score normalisation, against the target's 23-dimensional AAM or 40-dimensional LDA-MLLT. Howell uses a word bigram whose grammar scale (30) and insertion penalty were chosen by "exhaustive search ... to produce the most accurate word decoding" (thesis Sec. 7.3.1), with no development set. The target uses a trigram with perplexity 13.73 and a scale searched over 9-20. The same group later measured how much language-model order alone is worth for DNN-HMM lip reading: bigram 53.83% against trigram 67.69% (+13.86 points<!--calc-->) on TCD-TIMIT (Thangthai 2018 thesis, Table 7.4). So the 8.53-point margin is within what the language-model difference alone could produce. The only matched-condition comparison is against the paper's own Kaldi GMM at 49.19%, which is about 26 points<!--calc--> below the prior GMM-HMM on the same corpus. That comparison is internal and is not against prior work.
   Fix: rest M06 `ahead` on rule (c), first demonstration. No prior network state scorer exceeds 30 words (the review's own appendix shows this), the closest priors are Heckmann 2001 (30 numbers) and Mroueh 2015 (frame phone classification only), and this paper is the first hybrid network-HMM lip reader on a continuous task of about 1000 words. Keep "new best" for the standing only with the caveat in the first sentence: a higher number, but the margin over the prior is confounded by language-model order and tuning. Delete "Same ... ten-fold split" from `basis`.

3. **minor. The denominator in "9 of 45 earlier neural lip-reading decoders" is mislabelled, and the 9 are mostly one group.**
   Text: Verdict: "network scorers for continuous speech existed in 9 of 45 earlier neural lip-reading decoders".
   Evidence: in the audit labels, 21 of the 45 are "network named only in related work or as an alternative; recognizer without one", so they are not neural decoders. Of the 9 `hybrid_continuous` entries, 6 come from the Heckmann/Berthommier group: heckmann00, heckmann01-annhmm, heckmann01_eurospeech, heckmann02, heckmann03 and berthommier01, mostly on the same single-speaker NUMBERS95-derived corpus. Two come from the Waibel group (Duchnowski 1994, Meier 1997), and one (Huang and Kingsbury 2013) is labelled only from the target's description. That is about three lineages, not nine independent designs. The count itself matches the audit labels and does not conflict with the published M06 tables I checked (deep-bottleneck-visual-features-lipreading, lipreading-temporal-model-and-feature-learning, word-lipreading-visual-front-end-pre-lrw).
   Fix: "in 9 of 45 earlier lip-reading decoders whose text names a network (six of them from one group on the same 30-number corpus)".

4. **minor. "27 keep a Gaussian-mixture HMM recognizer" overstates the labels.**
   Text: M06 Usual approach: "27 keep a Gaussian-mixture HMM recognizer and use the network only for segmentation, stream weights or not at all". Table: "Gaussian-mixture HMM (27 of 45 neural decoders) (27)".
   Evidence: the 21 "mention" studies include deformable templates (isca-chandramohan96_icslp), an SVM-HMM hybrid (doi-10.5281-zenodo.38970), SVM classifiers with dynamic Bayesian networks (rs-19574628-saenko) and viseme classification (arxiv-1301.4558). The audit label says only "recognizer without one". In the table the count also appears twice.
   Fix: "27 use no network inside the recognizer". Set the slots.json `field` to "Recognizer without a network (27 of 45)" so the rendered count appears once.

5. **minor. The prior population misses a prior that is in the collection.**
   Evidence: Noda et al., "Audio-visual speech recognition using deep learning", Applied Intelligence 42 (doi-10.1007-s10489-014-0629-7), was published online 20 December 2014. That makes it prior, and it names DNN, CNN and autoencoder, but it is not in the 1,362 candidates. It uses deep features with a multi-stream HMM on isolated Japanese words, so the 9 stays 9 and the denominator becomes 46.
   Fix: add it (label `nn_features_gmm_hmm`, prior) and update 45 to 46 and 1 to 2 wherever they appear.

6. **minor. "No later system reports on the corpus" and the appendix count of RM-3000 records are wrong.**
   Text: Verdict and M06 State of the art: "no later system reports on the corpus"; Appendix: "all main texts in the collection naming RM-3000, 8 records (5 studies)".
   Evidence: a search of the collection's source texts finds 19 records naming RM-3000, about 12 studies. Among them, Websdale and Milner (AVSP 2017, isca-websdale17_avsp) evaluate a later visual and audio-visual system on RM-3000. Its Table 4 gives binary-mask classification accuracy, a different task. The others are the Fenghour et al. Sensors 2021 table (Howell's RM-3000 at 52.31/43.47), an IEEE Access 2020 survey, Ivanko and Ryumin ISPRS 2021, LLEER IberSPEECH 2022, LIP-RTVE (LREC 2022 and arXiv 2311.12457) and Gimeno-Gómez EURASIP 2024. None reports a word-recognition result above 84.67%. The Thangthai 2018 thesis repeats 84.67% (Table 5.1).
   Fix: "no later word-recognition result on RM-3000". Correct the appendix counts and name Websdale 2017 as a later non-recognition use.

7. **minor. In M12, "fourfold" is presented as fact, and the verdict does not match the section.**
   Text: Verdict: "which overstates the network's share about fourfold<!--calc-->"; M12: "against the corpus authors' HMM the gain is 9.09 points".
   Evidence: the arithmetic is right (37.19/9.09 ≈ 4.1). But the 9.09 points also contain the trigram-against-bigram and front-end differences (finding 2), so it is not "the network's share". The paper's qualitative conclusion ("the DNN outperforms conventional HMMs in all experimental conditions") survives. Only the magnitude ("gain of 37.19%", Abstract; "huge improvement on the baseline HMM performance of 33%", Sec. 6) is undone, so raising M12 is justified. The section is titled "baseline strength" and argues that the baseline is weak, yet its verdict is `standard` with no explanation.
   Fix: "which suggests the abstract overstates the network's contribution several-fold; the cross-paper gap also mixes language-model order and features". Either justify `standard` in one sentence (one corpus, so the behind rule cannot be met) or retitle the section.

8. **minor. The third author question is partly answered by the paper.**
   Text: "Did the Gaussian-mixture baselines get delta features or normalised AAM vectors?"
   Evidence: the Kaldi CD-GMMs were built with the "train-mono and train-delta recipes" (Sec. 3.1), which add delta terms by recipe. The gap applies only to the HTK baselines (Secs. 4.4-4.5).
   Fix: limit the question to the HTK baselines and to normalisation.

9. **minor. The Potamianos 2001 condition is misstated.**
   Text: "raised clean WER to 13.3% from 12.4% [[7]] (Sec. 3)".
   Evidence: the source says "At 19.5 dB SNR ... from 12.4% audio-only ... degrades to 13.3%, when concatenative feature fusion is employed."
   Fix: "at 19.5 dB SNR".

10. **minor. The selection-data claim ignores the development set.**
   Text: "The language-model scale is searched over 9-20 (Sec. 3.2) with no selection data named (Secs. 3.2, 4.2)."
   Evidence: Sec. 4.2 defines 300 development utterances per fold. What the paper leaves unstated is whether the scale was chosen on them.
   Fix: "each fold has a 300-utterance development set (Sec. 4.2), but the paper does not say the scale was chosen on it."

11. **minor. The matched-condition audio-visual claim is stronger than the text.**
   Text: "adding nothing over lip reading at low SNR".
   Evidence: Sec. 5.4 says only that matched audio-visual is "significantly better than the audio-only system at lower SNR, and it close to the visual-only performance". The values exist only in Fig. 6.
   Fix: "ending close to the visual-only curve (Sec. 5.4, Fig. 6), with no reported gain over lip reading alone".

12. **minor. References are missing page ranges.**
   Evidence: the registry gives Duchnowski et al. ICSLP 1994, pp. 547-550, and Potamianos et al. Eurospeech 2001, pp. 1027-1030. All five DOIs match their titles, venues and years: 10.1016/j.imavis.2016.03.003 (IVC 51, 1-12, 2016), 10.21437/Interspeech.2017-106 (3657-3661), 10.21437/ICSLP.1994-139, 10.1109/ICASSP.2015.7178347 (2130-2134) and 10.21437/Eurospeech.2001-294.
   Fix: add the page ranges. If finding 1 is applied, add the thesis reference: Howell, D. L., "Confusion Modelling for Lip-Reading", PhD thesis, University of East Anglia, May 2015, https://ueaeprints.uea.ac.uk/id/eprint/53395/.

## Checked and correct

- All numbers from the target match: 84.67, 77.49, 49.19, 47.48, 37.76, 33.32, SE 0.30-0.81, perplexity 13.73, scale 9-20, 23-dimensional AAM, 40-dimensional LDA-MLLT.
- The arithmetic is correct: 35.48, 28.30, 7.18, 8.53, 9.09, 28.10.
- Prior values match their sources: Duchnowski 45-55% (Abstract), Heckmann 22.1% and 21.4% (Table 2), Mroueh 69.36% PER, Potamianos 4 and 6 dB.
- The quotes are exact.
- Both HiLDA definitions differ as the review says (Secs. 2.2, 3.1.1).
- The body is 6,893 characters including the table.
- The body is English only, with no pipeline words before the Appendix.
- `short` has no slot codes.
- Cells for other tasks hold "–".

Count: 12 findings (2 major, 10 minor).
