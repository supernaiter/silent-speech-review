# A comparison of oscillatory characteristics in covert speech and speech perception

Jae Moon, Silvia Orlandi, Tom Chau. arXiv preprint, 2020; journal version Brain Research 1781:147778, 2022. [arXiv:2009.02816](https://arxiv.org/abs/2009.02816) · [doi:10.1016/j.brainres.2022.147778](https://doi.org/10.1016/j.brainres.2022.147778)

## Verdict

The paper [[1]](#ref-1) changes the task (M04), covert rehearsal of a word just heard, and the analysis (M06): t-CWT wavelet features with an SVM, band counts of those features, and a cross-task "pseudo" phase-amplitude coupling (PAC) between perception theta and covert-speech gamma. Both are standard: hearing and imagined articulation of one syllable were recorded together on MEG [[2]](#ref-2), and band-resolved analyses of covert speech precede it [[3]](#ref-3), [[4]](#ref-4), so the "first" claims (Abstract; Sec. 6) fail as worded (Appendix). No earlier study in the population computes PAC (Appendix), but the pseudo-PAC is also significant between non-matching words (Sec. 4.2). Evaluation (M12) is behind: features are selected on all trials before 10-fold CV (Secs. 3.5–3.6) and "above chance" has no chance level (Sec. 4.1), whereas the group had stated binomial chance limits in a two-session covert-speech design [[5]](#ref-5). What lasts is the perception-then-covert dyad, which the group later turned into an online decoder [[6]](#ref-6).

## Against the field, component by component

### M04 Use-time action: covert rehearsal after hearing the same word

**Usual approach:** covert speech without an analysed listening condition, 23 of 29 non-invasive covert-speech studies first public before 2020-03, including all 21 decoders (hand classification, Appendix), e.g. the group's own covert words against rest [[5]](#ref-5). The target precedes each covert trial with hearing the same word and adds rest (Sec. 3.2).

**State of the art:** Moon and Chau (2022) [later] train an online ternary decoder (two words plus rest) on such dyads, 75.3% against 60% chance in 10 participants [[6]](#ref-6); Clayton et al. (2020) [concurrent] recorded heard, imagined and spoken phones in 21 participants [[7]](#ref-7).

A listening condition analysed against covert speech appears in 6 of 29 priors, with the same speech items in 3 (Appendix): Tian and Poeppel recorded hearing and articulation imagery of one syllable in 12 participants [[2]](#ref-2); Villena-González et al. contrasted listening to tones with inner speech in 20 [[4]](#ref-4). The claim that "no studies to date" compared the two tasks' oscillations (Sec. 1) holds only for heard words. Repetition: 10 participants, two sessions, about 100 trials per binary problem (Sec. 3.6). Verdict: standard; hearing and imagery of one item were paired before [[2]](#ref-2).

### M06 Processing: t-CWT features, band counts, cross-task coupling

**Usual approach:** wavelet or time-frequency features with a shallow per-participant classifier: wavelet terms in 12 and SVM in 10 of the 21 prior decoders (pattern match, Appendix), as in the group's own wavelet features with a neural network [[5]](#ref-5). t-CWT selection and mRmR are new to the population (0 of 29, Appendix) but stay inside that family.

**State of the art:** Jahangiri and Sepulveda (2018) report 96.4% four-class covert-syllable accuracy from 64-channel EEG, subject-specific 10-fold CV over 30 trials per class, one class per run [[8]](#ref-8). The target's covert Blue-versus-Orange mean is 79.3% (Table 1; inference), with selection outside the folds.

Gehrig et al. analysed oscillations preparing overt and covert reading in 21 participants [[3]](#ref-3); Villena-González et al. found frontal gamma and theta power higher in listening than inner speech [[4]](#ref-4). The target counts discriminative features, not power. Its PAC is absent from 29 priors and 20 [concurrent] studies (pattern match, Appendix); the authors cite ECoG coupling evidence (Sec. 2). The within-task PAC figure is from participant 5 (Fig. 7); the authors concede the pseudo-coupling may "simply reflect task demands" (Sec. 5.4). Verdict: standard; the coupling lacks repetition across participants.

### M12 Evaluation: selection on all trials, chance not stated

**Usual approach:** a stated chance level or test against chance, in 13 of the 21 prior decoders, fold-wise feature selection in 2 (pattern match, Appendix).

**State of the art:** Moon and Chau (2022) [later] state a 60% chance level and test against permuted class labels [[6]](#ref-6).

Sereshkeh's covert yes-versus-no design (12 participants, two sessions) stated binomial 95% chance limits of 57.8% [[5]](#ref-5). The target runs t-tests on all trials (Sec. 3.5) and keeps 20 of about 500 features by mRmR before cross-validating (Sec. 3.6), so test folds helped choose the features. Verdict: behind, against the best comparable work [[5]](#ref-5).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Covert trials, per participant | Prompted covert trials | – | standard |
| M02 Training-only supervision | Condition labels only | None | – | standard |
| M03 Training and adaptation | Per participant, two sessions pooled | Per-participant calibration | – | standard |
| M04 Use-time action | Hear word, then covert rehearsal; rest | No analysed listening condition (confirmed 23) | [[6]](#ref-6) (2022) [later]: 75.3% online ternary, chance 60% | standard |
| M05 Sensors | 64-ch wet EEG, 58 analysed | Lab EEG cap | – | standard |
| M06 Processing and decoding | t-CWT + mRmR + RBF SVM; band counts; pseudo-PAC | Wavelet features, shallow classifier (pattern match 12) | [[8]](#ref-8) (2018): 96.4% four-class, 10-fold CV | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Binary class labels | Class labels | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Prompted condition labels | Prompted labels | – | standard |
| M12 Evaluation | Selection on all trials; no chance level | Stated chance level or test (pattern match 13) | [[6]](#ref-6) (2022) [later]: 60% chance, permuted-label control | behind |
| M13 Device and cost | Lab, 10 healthy adults | Laboratory study | – | standard |

## Where the claims outrun the evidence

- "This study is the first to characterize covert speech in terms of neural oscillatory engagement" (Abstract) is contradicted by earlier MEG and EEG work [[3]](#ref-3), [[4]](#ref-4) (Appendix).
- Paired trials share slow state such as arousal, which alone can produce trial-paired coupling (inference); the cross-word pseudo-PAC (Sec. 4.2) fits this.
- Sec. 4.2 reports significant cross-task gamma power correlations (Fig. 10); Sec. 5.4 says "no gamma-band correlations were observed".
- Table 1 prints SPO-CSO twice with different values.
- No multiple-comparison correction is stated (Sec. 3.9).

## What the field needs next

- M12: t-CWT and mRmR inside each fold, with a per-participant permutation null.
- M06: pseudo-PAC per participant against mismatched dyads, with more words.
- M04: a heard word followed by rest, so perception-versus-rest is not sound-versus-silence.

## Questions for the authors

- Were the t-tests and mRmR repeated inside each fold?
- What chance level and test support "significantly higher ... than chance level" (Sec. 4.1)?
- Which participants enter Fig. 8, and is the pseudo-PAC significant in each?

## Appendix: literature search

Setting for all topics: non-invasive (EEG, MEG) studies with instructed covert, imagined or inner speech, decoded or analysed; 160 candidate rows (ledger or full-text pattern over EEG, MEG and fNIRS rows first public up to 2021) screened one by one, versions merged; reviews, audiovisual or lipreading perception, overt-only, fNIRS-only, invasive, limb-motor-imagery and identity-decoding studies excluded. Prior (before 2020-03): 29 studies, 21 decoders and 8 analyses without a decoder (Tian 2010, Kauramäki 2010, Gehrig 2012, Tian 2015, Whitford 2017, Villena-González 2018, Jenson 2018, Lu 2019). [concurrent] (2020-03 to 2021-03): 20 studies, among them Clayton 2020 and Lu 2021. Cited by the target, not in the ledger: DaSalla 2009, Idrees and Farooq 2016, Tian and Poeppel 2012, Jack 2019, Hermes 2014 (ECoG). Same-group priors in the ledger: Sereshkeh 2018 (thesis); the target does not cite it.

- **M04 / covert-speech-paired-perception-condition.** Inclusion rule: imagined, covert, inner or silent speech near EEG or MEG in the ledger text; design of interest: a listening condition analysed against covert speech in the same participants, and whether the heard items are those produced covertly; a listening cue that is not analysed does not count. Ledger counts: slot-filled 5,595; pattern match 202 unique studies. Prior design counts (hand classification over 29): no analysed listening condition 23; listening condition analysed 6 (Tian 2010, Kauramäki 2010, Tian 2015, Whitford 2017, Villena-González 2018, Lu 2019); same speech items heard and produced covertly 3 (Tian 2010, Tian 2015, Whitford 2017). Full-text mentions over 29: rest condition 13, overt condition 18 (pattern match). Recall sample: 30 snippets, no further earlier EEG or MEG study with the design. Read in full: [[2]](#ref-2), [[4]](#ref-4), [[9]](#ref-9), [[7]](#ref-7), [[6]](#ref-6). Known-item recall 0.67.
- **M06 / imagined-speech-eeg-word-classification** (published table, reused). Inclusion rule: published rule (scalp-EEG classification of imagined speech into a closed set); this review adds the 21 prior decoders above. Ledger counts: slot-filled 7,345; pattern match 167 unique studies. Prior full-text mentions over 21 decoders: wavelet 12, SVM 10; over 29: t-CWT 0, mRmR 0 (pattern match). Read in full: [[5]](#ref-5), [[8]](#ref-8). Known-item recall 1.0.
- **M06 / covert-speech-oscillatory-band-analysis.** Inclusion rule: same pattern and population; design of interest: band-resolved oscillatory analysis of covert speech, phase-amplitude coupling, and cross-task coupling between perception and covert speech; band features used only as classifier input do not count. Ledger counts: slot-filled 7,345; pattern match 202 unique studies. Prior design counts: band-resolved analysis as a result in 4 of 8 analyses (Gehrig 2012, Villena-González 2018, Jenson 2018, Lu 2019; confirmed); named-band terms in 13 of 29 (pattern match); phase-amplitude or cross-frequency coupling 0 of 29 prior and 0 of 20 [concurrent] (pattern match); whole-wiki coupling snippets near covert speech: 4, all later. Cross-signal precedent cited by the target: Hermes 2014 (ECoG). Read in full: [[3]](#ref-3), [[4]](#ref-4), [[9]](#ref-9).
- **M12 / imagined-speech-eeg-chance-reference** (published table, reused). Inclusion rule: published rule (scalp-EEG imagined-speech classification; whether accuracy is referenced against chance); this review adds the 21 prior decoders above. Ledger counts: slot-filled 6,960; pattern match 167 unique studies. Prior full-text mentions over 21 decoders: chance level or test 13 (passages checked for Deng 2010, Min 2016, Nguyen 2017, Dash 2019 and Sereshkeh 2018), permutation null 4, fold-wise selection 2, multiple-comparison correction 6 (pattern match). Read in full: [[5]](#ref-5), [[6]](#ref-6). Known-item recall 0.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [a-comparison-of-oscillatory-characteristics-in-covert-speech-and-speech-perception.bib](a-comparison-of-oscillatory-characteristics-in-covert-speech-and-speech-perception.bib).

1. <a id="ref-1"></a>Moon, J., Orlandi, S., Chau, T. “A comparison of oscillatory characteristics in covert speech and speech perception.” *arXiv preprint*, 2020. doi:[10.48550/arXiv.2009.02816](https://doi.org/10.48550/arXiv.2009.02816). arXiv:[2009.02816](https://arxiv.org/abs/2009.02816). Target. Read as arXiv v1 (only version). Journal version: Brain Research 1781:147778 (2022), doi:10.1016/j.brainres.2022.147778. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-comparison-of-oscillatory-characteristics-in-covert-speech-and-speech-perception) [wiki: arxiv-2009.02816](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.02816/article.md)
2. <a id="ref-2"></a>Tian, X., Poeppel, D. “Mental imagery of speech and movement implicates the dynamics of internal forward models.” *Frontiers in Psychology*, 2010, 1, 166. doi:[10.3389/fpsyg.2010.00166](https://doi.org/10.3389/fpsyg.2010.00166). Prior; deciding prior for M04 (hearing and articulation imagery of the same syllable, MEG). [wiki: pmc-3158430-fwdmodels](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3158430-fwdmodels/article.md)
3. <a id="ref-3"></a>Gehrig, J., Wibral, M., Arnold, C., Kell, C. A. “Setting Up the Speech Production Network: How Oscillations Contribute to Lateralized Information Routing.” *Frontiers in Psychology*, 2012, 3, 169. doi:[10.3389/fpsyg.2012.00169](https://doi.org/10.3389/fpsyg.2012.00169). Prior; deciding prior for M06 (MEG oscillations in overt and covert reading preparation). [wiki: pmc-3368321-speechosc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3368321-speechosc/article.md)
4. <a id="ref-4"></a>Villena-González, M., Palacios-García, I., Rodríguez, E., López, V. “Beta Oscillations Distinguish Between Two Forms of Mental Imagery While Gamma and Theta Activity Reflects Auditory Attention.” *Frontiers in Human Neuroscience*, 2018, 12, 389. doi:[10.3389/fnhum.2018.00389](https://doi.org/10.3389/fnhum.2018.00389). Prior; deciding prior for M04 and M06 (inner speech versus passive listening, EEG time-frequency). [wiki: pmc-6178143-beta-imagery](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6178143-beta-imagery/article.md)
5. <a id="ref-5"></a>Rezazadeh Sereshkeh, A. “Development of a Hybrid Brain-Computer Interface Based on Imagined Speech Using Electroencephalography and Near-Infrared Spectroscopy.” *PhD thesis, University of Toronto*, 2018. <http://hdl.handle.net/1807/97898> Prior, same group (Chau); best comparable work for M12 (covert yes/no EEG, two sessions, binomial chance limits). [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
6. <a id="ref-6"></a>Moon, J., Chau, T. “Online decoding of covert speech based on the passive perception of speech.” *bioRxiv*, 2022. doi:[10.1101/2022.11.13.516334](https://doi.org/10.1101/2022.11.13.516334). [later], same group; journal version: International Journal of Neural Systems 33(9):2350048 (2023), doi:10.1142/S012906572350048X. [later] [wiki: doi-10.1101-2022.11.13.516334](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.11.13.516334/article.md)
7. <a id="ref-7"></a>Clayton, J., Wellington, S., Valentini-Botinhao, C., Watts, O. “Decoding Imagined, Heard, and Spoken Speech: Classification and Regression of EEG Using a 14-Channel Dry-Contact Mobile Headset.” *Proc. Interspeech 2020*, 2020, 4886-4890. doi:[10.21437/Interspeech.2020-2745](https://doi.org/10.21437/Interspeech.2020-2745). [concurrent]; heard, imagined and spoken phones in the same participants. [concurrent] [wiki: isca-clayton20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-clayton20_interspeech/article.md)
8. <a id="ref-8"></a>Jahangiri, A., Sepulveda, F. “The Relative Contribution of High-Gamma Linguistic Processing Stages of Word Production, and Motor Imagery of Articulation in Class Separability of Covert Speech Tasks in EEG Data.” *Journal of Medical Systems*, 2019, 43(2), 20. doi:[10.1007/s10916-018-1137-9](https://doi.org/10.1007/s10916-018-1137-9). Prior; state of the art of the published M06 word-classification table. [wiki: doi-10.1007-s10916-018-1137-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s10916-018-1137-9/article.md)
9. <a id="ref-9"></a>Lu, L., Wang, Q., Sheng, J., Liu, Z., Qin, L., Li, L., et al. “Neural tracking of speech mental imagery during rhythmic inner counting.” *eLife*, 2019, 8, e48971. doi:[10.7554/eLife.48971](https://doi.org/10.7554/eLife.48971). Prior; deciding prior for M04 and M06 (MEG frequency-tagged inner counting with a listening baseline). [wiki: pmc-6805153-meg-inner-counting](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6805153-meg-inner-counting/article.md)
