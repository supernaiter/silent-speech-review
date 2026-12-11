# Decoding words during sentence production with ECoG reveals syntactic role encoding and structure-dependent temporal dynamics

Adam M. Morgan, Orrin Devinsky, Werner K. Doyle, Patricia Dugan, Daniel Friedman, Adeen Flinker. Communications Psychology 3:87, 2025; first public as a bioRxiv preprint, October 2024. [doi:10.1038/s44271-025-00270-1](https://doi.org/10.1038/s44271-025-00270-1) · [doi:10.1101/2024.10.30.621177](https://doi.org/10.1101/2024.10.30.621177)

## Verdict

The paper [[1]](#ref-1) stands on no shared measure: it states no word-decoding accuracy in its text, while the one earlier scored transfer of an isolated-word classifier into sentences reached a 60.5% median word error rate without a language model and 25.6% with one (50 words, one participant with anarthria) [[2]](#ref-2), and no matched number has appeared since (Appendix). Its changed component, training only on picture naming and decoding lists and sentences (M01), is standard: Moses et al. fitted their word classifier only on isolated-word trials and decoded sentences with it [[2]](#ref-2), a paper the target cites only for articulatory representations. The headline result, sustained prefrontal coding of both nouns in passives with subjects in IFG and objects in MFG, rests on counts of significant classifiers out of 1,280 tested as independent binomial draws (§ Results); this evaluation (M12) is the weakest link. The sensorimotor "order of articulation" result is exposed to acoustic contamination of high-gamma, found in 3 of 5 centres by earlier work [[3]](#ref-3), which the paper does not test.

## Against the field, component by component

### M01 Training-time action: isolated picture naming as the only training data

**Usual approach:** train and test in one task: 14 of 16 earlier intracranial word decoders do so, 6 on isolated words (e.g. ten repeated words [[4]](#ref-4)) and 8 on sentences (Appendix). The target trains only on picture naming and applies the classifiers to lists and sentences (§ Results).

**State of the art:** Moses et al. (2021) fitted the word classifier on isolated-word trials and decoded sentences at a 60.5% median word error rate without and 25.6% with a language model over 15 blocks, 50 words, attempted speech, one participant [[2]](#ref-2); the only other earlier design of this kind trains on isolated code words for spelling in the same participant [[5]](#ref-5) (Appendix).

The target adds overt speech, ten patients and time-resolved decoding of both nouns through the utterance, which none of the 16 earlier decoders does (Appendix). As a decoder, though, it reports no transfer accuracy: lists and sentences are summarised as numbers of significant classifiers (83 for actives, 97 for passives, Fig. 4C, Fig. 5C), so no gain over same-task training can be stated. Verdict: standard; the design is in two earlier studies, read in full [[2]](#ref-2), [[5]](#ref-5).

### M12 Evaluation: classifier counts as evidence for role-specific coding

**Usual approach:** a permutation null per classifier and time sample, which the target uses (1,000 label shuffles, § Methods), followed by a test across participants for any group claim.

**State of the art:** for the same transfer, Moses et al. (2021) scored every sentence block and gave 95% confidence intervals over 15 blocks [[2]](#ref-2); the target gives no accuracy with an interval for any sentence condition.

The passive-versus-active contrasts are differences of 0.010 and 0.025 in the proportion of 1,280 classifiers with incongruent detections, tested as equal proportions (Fig. 5D), about 13 and 32 classifiers<!--calc-->. They are not independent: each patient and region contributes up to 20 windows on the same trials, so one patient's MFG could supply most of the object effect. The role code rests on 8 of 12 incongruent subject detections in IFG and 13 of 34 incongruent object detections in MFG (Fig. 5D). The authors' point that actives have about three times more data (§ Results) answers power, not dependence. Verdict: not reported; without per-patient passive results and a test with patients as the unit, the spatial code for syntactic roles is not established.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Picture naming of 6 words only; applied to lists and sentences | Training and test in the same task (14) | [[2]](#ref-2) (2021): 60.5% median WER without, 25.6% with language model, 50 words, attempted speech | standard |
| M02 Training-only supervision | Word labels from picture naming | Word labels | – | standard |
| M03 Training and adaptation | Per patient, region and 50 ms window | Per-participant classifier | – | standard |
| M04 Use-time action | Overt naming, lists, primed active and passive sentences | Isolated words or read sentences | – | standard |
| M05 Sensors | Left-hemisphere clinical ECoG, 10 patients, 1,256 electrodes | Clinical ECoG grids | – | standard |
| M06 Processing and decoding | One-vs-rest logistic regression on high-gamma, per region and window | Linear classifier on high-gamma | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Word label per time sample | Class label | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Manual transcription and word onsets | Manual or forced alignment | – | standard |
| M12 Evaluation | Permutation null; significant-classifier counts as binomial proportions | Permutation null; group test across participants | [[2]](#ref-2) (2021): per-block WER with 95% CI over 15 blocks | not reported |
| M13 Device and cost | Epilepsy monitoring unit, one session | Clinical monitoring | – | standard |

## Where the claims outrun the evidence

- "very little evidence supporting this assumption" (§ Introduction) and "an innovative cross-task classification approach" (§ Discussion) pass over the earlier sentence decoding with isolated-word classifiers [[2]](#ref-2).
- High-gamma at 70–150 Hz, a microphone signal also fed to the ECoG amplifier (§ Methods) and a sensorimotor classifier trained 50–100 ms after speech onset (Fig. 3A) meet the conditions under which acoustic contamination inflated decoding [[3]](#ref-3); no audio–neural correlation check is reported, and "avoided motor artifacts" (§ Introduction) does not address it.
- § Methods excludes 3 patients with 3 or fewer passives from passive analyses; the Fig. 5A–B captions state n = 10 patients.
- Each sentence trial follows two naming trials of the same two characters (§ Methods); MFG object coding "starting even before the onset of the sentence" (§ Results) could carry over from them, and no analysis by naming order is reported.
- The authors themselves concede that syntactic role and linear position are not disentangled (§ Discussion).

## What the field needs next

- M12: a mixed-effects model of trial-level decoding with patient as a random factor, and per-patient passive results.
- M05: an audio–neural correlation screen as in Roussel et al. [[3]](#ref-3) before attributing articulation-time decoding to cortex.
- M04: passives elicited without naming the same characters just before, in numbers matching actives.

## Questions for the authors

- Which patients enter Fig. 5: seven or ten?
- How many of the 13 MFG object and 8 IFG subject classifiers come from one patient?
- What are the picture-naming and sentence decoding accuracies per region, in numbers?

## Appendix: literature search

- **M01 / intracranial-isolated-word-training-transferred-to-sentences.** Inclusion rule: human intracranial studies (ECoG, sEEG, intracortical) that decode whole-word identity or word sequences from overt, attempted, mimed or imagined production, first public before 2024-04 (prior); versions merged by title; sub-word classifiers, synthesis without word output, perception or reading studies, mapping studies, reviews and datasets excluded; 2024-04 to 2025-04 is [concurrent]. Ledger counts: slot-filled 3,882; pattern match 1,182 unique studies; every candidate row given an include or exclude decision. Prior population after hand classification from methods passages: 16 studies. Design counts (confirmed): same isolated-word task for training and test 6 (Kellis 2010, Martin 2016, Stavisky 2019, Proix 2022, Petrosyan 2022, Ganesh 2022); trained and tested on sentences or phrases 8 (Herff 2015, Makin 2020, Sun 2020, Willett 2023, Metzger 2023, Card 2024, Liu 2024, Wu 2024); isolated-word training applied to multi-word utterances 2 (Moses 2021; Metzger 2022, same participant); unclassified 0. Usual design: training and test from the same task, 14 of 16. Makin 2020 is added to the population although the keyword pattern did not match it. [concurrent]: Silva 2024 (isolated-target training with phrase decoding, same group as Moses), Wandelt 2024, Kunz 2024. Time-resolved tracking of both nouns through a multi-word utterance: 0 of the 16 priors. Recall sample: 30 passages matched by a keyword pattern for isolated words near sentences and decoding; not one is an earlier intracranial study with the transfer design. Known-item recall 1.0 (2 seeds). Read in full: [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5).
- **Same-group prior:** Morgan et al. 2024 (bioRxiv, "A low-activity cortical network selectively encodes syntax") reports the same dataset (target, Methods); it is not in the searched collection.
- **Cross-topic precedent:** Roussel et al. 2020 [[3]](#ref-3), acoustic contamination of intracranial recordings during speech production.

## References

Numbered by first citation. BibTeX in the same order and keys: [decoding-words-during-sentence-production-with-ecog-reveals-syntactic-role-encoding-and-structure-de.bib](decoding-words-during-sentence-production-with-ecog-reveals-syntactic-role-encoding-and-structure-de.bib).

1. <a id="ref-1"></a>Morgan, A. M., Devinsky, O., Doyle, W. K., Dugan, P., Friedman, D., Flinker, A. “Decoding words during sentence production with ECoG reveals syntactic role encoding and structure-dependent temporal dynamics.” *Communications Psychology*, 2025, 3, 87. doi:[10.1038/s44271-025-00270-1](https://doi.org/10.1038/s44271-025-00270-1). Target; first public as bioRxiv 10.1101/2024.10.30.621177 (v1 2024-10-31, v3 2025-01-24), titled "Decoding words during sentence production: Syntactic role encoding and structure-dependent dynamics revealed by ECoG". [wiki: doi-10.1038-s44271-025-00270-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s44271-025-00270-1/article.md) [wiki: pmc-11565881-wordsent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11565881-wordsent/article.md)
2. <a id="ref-2"></a>Moses, D. A., Metzger, S. L., Liu, J. R., Anumanchipalli, G. K., Makin, J. G., Sun, P. F., et al. “Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria.” *New England Journal of Medicine*, 2021, 385, 217-227. doi:[10.1056/NEJMoa2027540](https://doi.org/10.1056/NEJMoa2027540). Prior; word classifier fitted on isolated-word trials and used for sentence decoding. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria) [wiki: doi-10.1056-nejmoa2027540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2027540/article.md) [wiki: pmc-8972947-nejmspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8972947-nejmspeech/article.md)
3. <a id="ref-3"></a>Roussel, P., Le Godais, G., Bocquelet, F., Palma, M., Hongjie, J., Zhang, S., et al. “Observation and assessment of acoustic contamination of electrophysiological brain signals during speech production and sound perception.” *Journal of Neural Engineering*, 2020, 17(5), 056028. doi:[10.1088/1741-2552/abb25e](https://doi.org/10.1088/1741-2552/abb25e). Prior; bioRxiv 722207 (2019). Acoustic contamination of ECoG and intracortical recordings. [wiki: jne-17-abb25e-acoustic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/jne-17-abb25e-acoustic/article.md)
4. <a id="ref-4"></a>Kellis, S., Miller, K., Thomson, K., Brown, R., House, P., Greger, B. “Decoding spoken words using local field potentials recorded from the cortical surface.” *Journal of Neural Engineering*, 2010, 7(5), 056007. doi:[10.1088/1741-2560/7/5/056007](https://doi.org/10.1088/1741-2560/7/5/056007). Prior; ten isolated words, training and test in the same task. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spoken-words-using-local-field-potentials-recorded-from-the-cortical-surface) [wiki: doi-10.1088-1741-2560-7-5-056007](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-5-056007/article.md) [wiki: pmc-2970568-lfpwords](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2970568-lfpwords/article.md)
5. <a id="ref-5"></a>Metzger, S. L., Liu, J. R., Moses, D. A., Dougherty, M. E., Seaton, M. P., Littlejohn, K. T., et al. “Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis.” *Nature Communications*, 2022, 13, 6510. doi:[10.1038/s41467-022-33611-3](https://doi.org/10.1038/s41467-022-33611-3). Prior; isolated code-word training for sentence spelling, same participant as Moses 2021. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa) [wiki: doi-10.1038-s41467-022-33611-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-022-33611-3/article.md) [wiki: pmc-9643551-bravospell](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9643551-bravospell/article.md)
