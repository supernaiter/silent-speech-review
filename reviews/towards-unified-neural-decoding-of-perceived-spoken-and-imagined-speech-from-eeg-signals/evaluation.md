Evaluator: a language model separate from the writer

# Evaluation: towards-unified-neural-decoding-of-perceived-spoken-and-imagined-speech-from-eeg-signals

Target: arxiv-2411-09243-unifieddec (arXiv:2411.09243v1, 2024-11-14; source PDF sha256 3cd80abf…409f9a matches the work-folder record; the source text is the target article itself). Checked against the target's text, the M04/M06 audits, notes.json, and the source texts of arxiv-2511.07918, arxiv-2105.14787, oa-W2975100131 (Alsaleh 2019), doi-10.1109-access.2021.3116196 (Panachakel 2021), doi-10.1038-s42003-021-02578-0 (Angrick 2021), isca-clayton20_interspeech, pmc-12453656-eegsirev and peerj-40989443-eegimgrev.

## What holds

- Standing "no shared measure" is right. Table I has no class set, and no chance level appears anywhere in the paper. §II-C ("evenly distributed across 20 classes, with 60 trials per class") points to 20 word classes, while the abstract points to classifying speech paradigms, so the review is right to treat the class set as unstated. The 2025 follow-up (arXiv:2511.07918; Lee, Jo, Ko; same lab; ten participants, 20 classes) reports connectivity statistics, with no classification accuracy. It is correctly labelled [later]. No later work reports accuracy on the same recording.
- These numbers check out against Table I and §III: 56.94 ± 1.60, 53.20 ± 1.84, 54.51 ± 1.86, 54.91 ± 1.37, +3.74 and −0.40, 49.05 against 48.52 (0.53), and the §III-A slip that puts 48.52 under beta where Table I lists 48.42. The t(9) = 1.69 one-sided p of about 0.063 is also correct. The ShallowConvNet reference [14] really is a saliency-prediction paper, and §IV does say "mimed".
- Angrick 2021 is described accurately: closed-loop real-time synthesis in one participant with stereotactic depth electrodes, with one whispered run and one imagined run.
- Panachakel 2021 is described accurately: MPC and MSC in the alpha, beta and gamma bands as a three-plane image fed to ResNet-50 on the ASU data.
- The Alsaleh quote is exact (Sec. 3.5.1).
- The DOIs and arXiv ids of refs [1]–[7] match their titles, venues and years.
- Read set and citations (point 4): all seven references carry a claim in the body. No citation appears to be there only to satisfy a gate. Ref [6] lies outside the M04 population but supports the M04 state-of-the-art sentence, and ref [7] supports two separate M06 points.

## Findings

1. **Major: M04 misdescribes the usual approach and wrongly credits the target with the listening-before-production design.**
   - Text at fault (Usual approach): "the closest design is the same group's 2021 recording of imagined speech, overt speech, speech perception and rest on 12 words [3]. The paper adds whispered speech and a 1.5-s listening interval before production in each trial (Fig. 1)."
   - Text at fault (Appendix): "Heard, overt and imagined speech together: Lee et al. 2021 [3]."
   - Evidence: KARA ONE (Zhao & Rudzicz 2015) records heard, imagined and articulated speech on the same prompts. Its stimulus state plays the prompt's "associated auditory utterance … through computer speakers" before the imagined and speaking states (described in peerj-40989443-eegimgrev). Saha et al. 2019, a decoder the target itself cites as [3], uses this dataset ("stimulus-based, imagined and articulated speech state"). Clayton et al. 2020 (Interspeech, FEIS; isca-clayton20_interspeech) has participants "listen to five repetitions of a phone …, then imagine speaking …, then overtly speak", which is heard, imagined and overt speech on the same items, with listening preceding production in every trial. Clayton 2020 and Zhao 2015 are both in this review's own M06 population, but neither is in the M04 population.
   - Fix: name KARA ONE (2015) and FEIS (2020) as earlier heard/imagined/overt designs with listening before production. Drop the claim that the listening interval is added. Say that only the whispered condition is new among the read priors. The verdict stays standard and is strengthened.

2. **Major: the M04 and M06 populations break the plan's "one population definition for M04 and M06".**
   - Text at fault: M04 is "40 prior unique studies, 32 with source text", while M06 is "91 prior unique studies, 87 classified … imagined-speech EEG decoders".
   - Evidence: the two include-sets share only 35 pids. The M06 set holds many scalp-EEG imagined-speech decoders that M04 lacks: Zhao 2015, Brigham 2010, Sereshkeh 2017a/b, Cooney 2018/2019, Nguyen 2017, Clayton 2020, Jahangiri 2017–2019, Garcia-Salinas 2019 and others. M04's "0 of 32 record whispered speech" and its sole heard/overt/imagined prior therefore rest on a population about half the size of the setting's.
   - Evidence, continued: the M06 set also carries labels from an earlier entry whose rule admits "MEG, ECoG, depth or intracortical" recordings. Those labels bring in ECoG (Leuthardt 2011, Pei 2011, Martin 2014, Martin 2016, doi-10.1007-s10916-018-1137-9), intracranial (Proix 2021 preprint, Angrick 2021) and MEG (Dash 2019, 2020 ×2, plus two other MEG studies; Suppes 1997 EEG+MEG). Yet the text calls 87 of them "imagined-speech EEG decoders". Angrick 2021 is excluded from M04 as intracranial but counted inside the M06 denominator.
   - Fix: rebuild one scalp-EEG population for both slots. Re-label M04 over it for whispered and heard conditions, and remove the about 12 non-scalp studies from M06, then restate both counts. The M06 verdict (standard) will not change, because per-channel input stays dominant.

3. **Major: a Verdict claim is not supported by Table I.**
   - Text at fault (Verdict): "the abstract's model ranking contradicts Table I". The claims bullet makes the same claim: "The abstract and §IV credit 'the spatial conventional neural network module'. Table I's highest cell is EEGNet …".
   - Evidence: the abstract names no network. It says the module was superior "especially in the gamma band". §III-A says "FBCNet generally outperforms the other models". If the module is FBCNet, Table I supports the authors' wording: FBCNet beats EEGNet in 10 of 12 band-by-measure cells, including gamma under both PLV (49.05 vs 48.52) and PLI (51.43 vs 50.84). The exceptions are beta PLV and total PLI. Only the single "Total/PLI" cell favours EEGNet.
   - Fix: replace "contradicts" with "does not name the network". Note that the highest overall cell (EEGNet, PLI, total) differs from the network the text favours, and that every FBCNet–EEGNet gap except the total-PLI one lies within one reported spread.

4. **Minor: M06 closest-design and count.**
   - Text at fault: "11 of 87 … one of them phase coherence per band [5]" and "The closest design feeds mean phase coherence …".
   - Evidence: two reviews in the collection (pmc-12453656-eegsirev, peerj-40989443-eegimgrev) describe Wang & Wang 2022 (AEMCSE, doi:10.1109/AEMCSE55572.2022.00016). That paper is an imagined-speech EEG classifier: "a parallel CNN model based on a multi-band brain network, utilizing correlation coefficients and phase-locking values". It feeds PLV per band into a CNN, which is closer to the target than Panachakel's MPC/MSC, and it is absent from the population. Qureshi 2018 (hybrid connectivity features) should also be checked for phase measures. In addition, "79.7% to 95.5%" in the text is the per-subject minimum (vowels, S13) and maximum (short-long words, S1). It is not a per-prompt-set result.
   - Fix: add Wang & Wang 2022 as a prior known through its citation in those reviews, and state the phase-synchrony-per-band count as at least 2. Reword the text to "per-subject accuracies from 79.7% (vowels) to 95.5% (short-long words)".

5. **Minor: the 2021 chance level is misleading.**
   - Text at fault: "The group's 2021 study stated chance, 11.11%, and used five-fold cross-validation [3]."
   - Evidence: in arXiv:2105.14787 that chance level belongs to speaker identification over nine participants, not to word or mode classification.
   - Fix: add "for nine-way speaker identification".

6. **Minor: the artifact-rejection claim is overstated.**
   - Text at fault: "only channels with eye artifacts are rejected (§II-C)". The M05 note reads "Only eye-artifact channels rejected."
   - Evidence: §II-C says "Channels with poor signal quality, such as those affected by electrooculography artifacts, were identified and rejected". Eye artifacts are given as one example, not the only criterion.
   - Fix: "channel rejection is described only by example (eye artifacts); no EMG handling is reported".

7. **Minor: the attribution of Wester 2006 is compressed.**
   - Text at fault (Verdict and `position`): "whispered and unspoken speech on EEG in 2006 [4]". Ref [4] is Alsaleh's 2019 thesis.
   - Evidence: the body states the attribution correctly. Alsaleh also notes that Wester recorded in blocks, and that design confound is relevant when Wester is used as a precedent.
   - Fix: write "Wester's 2006 EEG recordings of whispered and unspoken speech, as described in [4]". Optionally add "(block design)".

8. **Minor: M04 known-item recall is inconsistent.**
   - Text at fault: the Appendix gives "Known-item recall 0.5 (2 of 4 …)", but the M04 audit's `known_item_recall_<slug>` gives 0.75, with the basis "looked up in the 91-study target-time population". That entry was copied from M06.
   - Fix: store M04's own recall value in its audit, recomputed after the repair in finding 2.

9. **Minor: body length needs checking.**
   - Evidence: by my count the text before "## Appendix" runs to about 7,256 characters, including headings and the table. Check it against check_review's counting rule. If the limit is exceeded, trim the M04 artifact paragraph or the claims list.

Count: 9 findings (3 major, 6 minor).
