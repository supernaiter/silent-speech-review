# A comparison of oscillatory characteristics in covert speech and speech perception

Jae Moon, Silvia Orlandi, Tom Chau. arXiv preprint v1, 2020 (reviewed here); revised and retitled journal version, Brain Research 1781:147778, 2022. [arXiv:2009.02816](https://arxiv.org/abs/2009.02816) · [doi:10.1016/j.brainres.2022.147778](https://doi.org/10.1016/j.brainres.2022.147778)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Covert trials, per participant | Prompted covert trials |  | ● Standard (Unchanged; passive-perception training proposed, not tested.) |
| M02 Teacher signal | Condition labels only | None |  | ● Standard (Unchanged.) |
| M03 Train / calibrate | Per participant, two sessions pooled | Per-participant calibration |  | ● Standard (Unchanged (Sereshkeh 2018 lineage).) |
| M04 Use-time act | Hear word, then covert rehearsal; rest | No analysed listening condition | 23 of 30 | ● Standard (Jenson 2014 and Tian 2010 paired heard and covert syllables.) |
| M05 Sensing | 64-ch wet EEG, 58 analysed | Lab EEG cap |  | ● Standard (Unchanged.) |
| M06 Decoding | t-CWT + mRmR + RBF SVM; band counts; pseudo-PAC | Wavelet features, shallow classifier | 12 of 21 | ● Standard (Within-covert coupling has an intracranial precedent (Hermes 2014); coupling not repeated per participant.) |
| M07 Runtime aids | None | None |  | – Not applicable (Closed binary set.) |
| M08 Output | Binary class labels | Class labels |  | ● Standard (Unchanged.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompted condition labels | Prompted labels |  | ● Standard (Unchanged.) |
| M12 Evaluation | Selection on all trials; no chance level | Stated chance level or test | 13 of 21 | ▼ Behind (Behind Sereshkeh 2018 (same group) on the chance reference.) |
| M13 Hardware & limits | Lab, 10 healthy adults | Laboratory study |  | ● Standard (Unchanged.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the task (M04), covert rehearsal of a word just heard, and the analysis (M06): t-CWT wavelet features with an SVM, band counts of those features, and a cross-task "pseudo" phase-amplitude coupling (PAC) between perception theta and covert-speech gamma. Both are standard. Alpha/beta ERSP in heard-syllable discrimination and covert production of the same syllables was compared on EEG before [[2]](#ref-2), so the "first" claims (Secs. 1, 5, 6) fail as worded (Appendix). Within-covert theta-gamma coupling has an intracranial precedent the authors cite (Hermes 2014, Sec. 2); only the cross-task pseudo-PAC lacks one (Appendix). Evaluation (M12) is behind: "above chance" has no chance level (Sec. 4.1), whereas the group had stated binomial chance limits in a two-session covert-speech design [[3]](#ref-3); features are also selected on all trials before 10-fold CV (Secs. 3.5–3.6). What lasts is the perception-then-covert dyad, later an online decoder [[4]](#ref-4).

## Against the field, component by component

### M04 Use-time action: covert rehearsal after hearing the same word

**Usual approach:** covert speech without an analysed listening condition, 23 of 30 non-invasive covert-speech studies first public before 2020-03, including all 21 decoders (hand classification, Appendix), e.g. the group's own covert words against rest [[3]](#ref-3). The target precedes each covert trial with hearing the same word and adds rest (Sec. 3.2).

**State of the art:** Moon and Chau (2022) [later] train an online ternary decoder (two words plus rest) on such dyads, 75.3% against a stated 60% chance in 10 participants [[4]](#ref-4); Clayton et al. (2020) [concurrent] recorded heard, imagined and spoken phones in 21 participants [[5]](#ref-5).

A listening condition analysed against covert speech appears in 7 of 30 priors, with the same speech items in 4 (Appendix): Jenson et al. used heard /ba/–/da/ discrimination and covert production of those syllables in 20 participants [[2]](#ref-2); Tian and Poeppel recorded hearing and articulation imagery of one syllable in 10 (8 in Exp. 5) [[6]](#ref-6). Repetition: 10 participants, two sessions, 100 trials per class (Secs. 3.2, 3.9). Verdict: standard; heard and covert items were paired before [[2]](#ref-2).

### M06 Processing: t-CWT features, band counts, cross-task coupling

**Usual approach:** wavelet features with a shallow per-participant classifier: wavelet terms in 12 and SVM in 10 of the 21 prior decoders (pattern match, Appendix), as in the group's own work [[3]](#ref-3). t-CWT and mRmR appear in 0 of 30 priors (Appendix) but stay inside that family.

**State of the art:** Jahangiri and Sepulveda (2018) report 96.4% four-class covert-syllable accuracy, 64-channel EEG, 10-fold CV, one class per run [[7]](#ref-7). The target's binary covert mean is 79.3% (Table 1; inference); neither protocol separates class from block or selection, so the numbers do not compare.

Band-resolved results appear in 5 of 9 prior analyses (Appendix), e.g. frontal gamma and theta higher in listening than inner speech [[8]](#ref-8). The within-task PAC figure is from participant 5 (Fig. 7). The authors leave open whether the pseudo-coupling "simply reflects task demands" (Sec. 5.4). Verdict: standard; the coupling lacks repetition across participants.

### M12 Evaluation: selection on all trials, chance not stated

**Usual approach:** a stated chance level or test against chance, in 13 of the 21 prior decoders (pattern match; passages checked in 6, Appendix).

**State of the art:** Moon and Chau (2022) [later] state a 60% chance level and test against permuted class labels [[4]](#ref-4).

Sereshkeh's covert yes-versus-no design (12 participants, two sessions) stated binomial 95% chance limits of 57.8% [[3]](#ref-3). The target keeps 20 of about 500 features by mRmR after t-tests on all trials (Secs. 3.5–3.6), so test folds helped choose them; the group's concurrent work also selects once on the whole dataset [[9]](#ref-9). Verdict: behind on the chance reference: at least 3 earlier decoders state chance, best comparable work read [[3]](#ref-3).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Covert trials, per participant | Prompted covert trials | – | standard |
| M02 Training-only supervision | Condition labels only | None | – | standard |
| M03 Training and adaptation | Per participant, two sessions pooled | Per-participant calibration | – | standard |
| M04 Use-time action | Hear word, then covert rehearsal; rest | No analysed listening condition (confirmed 23) | [[4]](#ref-4) (2022) [later]: 75.3% online ternary, chance 60% | standard |
| M05 Sensors | 64-ch wet EEG, 58 analysed | Lab EEG cap | – | standard |
| M06 Processing and decoding | t-CWT + mRmR + RBF SVM; band counts; pseudo-PAC | Wavelet features, shallow classifier (pattern match 12) | [[7]](#ref-7) (2018): 96.4% four-class, one class per run; not comparable with the binary target | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Binary class labels | Class labels | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Prompted condition labels | Prompted labels | – | standard |
| M12 Evaluation | Selection on all trials; no chance level | Stated chance level or test (pattern match 13) | [[4]](#ref-4) (2022) [later]: 60% chance, permuted-label control | behind |
| M13 Device and cost | Lab, 10 healthy adults | Laboratory study | – | standard |

## Where the claims outrun the evidence

- "This study is the first to characterize covert speech in terms of neural oscillatory engagement" (Abstract) is contradicted by earlier EEG work [[2]](#ref-2), [[8]](#ref-8) (Appendix).
- The authors report pseudo-PAC also across words and relate it to correlated perception theta phase (Sec. 4.2; Fig. 9a); paired trials also share slow state such as arousal (inference).
- Sec. 4.2 reports significant cross-task gamma power correlations (Fig. 10); Sec. 5.4 says "no gamma-band correlations were observed".
- Table 1 prints SPO-CSO twice with different values.
- Apart from the ERSP (Fig. 6, FDR), no correction is stated for the t-CWT masks (Sec. 3.5), per-time-point PAC tests (Sec. 3.8) or Fig. 10.

## What the field needs next

- M12: t-CWT and mRmR inside each fold, with a per-participant permutation null.
- M06: pseudo-PAC per participant against mismatched dyads, with more words.
- M04: a heard word followed by rest, so perception-versus-rest is not sound-versus-silence.

## Questions for the authors

- Were the t-tests and mRmR repeated inside each fold?
- What chance level and test support "significantly higher ... than chance level" (Sec. 4.1)?
- Which participants enter Fig. 8, and is the pseudo-PAC significant in each?

## Appendix: literature search

Setting for all topics: non-invasive (EEG, MEG) studies with instructed covert, imagined or inner speech, decoded or analysed; 160 candidate rows (ledger or full-text pattern over EEG, MEG and fNIRS rows first public up to 2021) screened one by one, versions merged; reviews, audiovisual or lipreading perception, overt-only, fNIRS-only, invasive, limb-motor-imagery and identity-decoding studies excluded. The boundary is scalp recording because the target's methods and claims concern scalp EEG; invasive studies the target cites count as cross-signal precedents for novelty. Prior (before 2020-03): 30 studies, 21 decoders and 9 analyses without a decoder (Tian 2010, Kauramäki 2010, Gehrig 2012, Jenson 2014, Tian 2015, Whitford 2017, Villena-González 2018, Jenson 2018, Lu 2019). [concurrent] (2020-03 to 2021-03): 21 studies, among them Clayton 2020, Lu 2021 and the same group's Anaraki 2020 [[9]](#ref-9). Cited by the target, not in the ledger: DaSalla 2009, Idrees and Farooq 2016, Tian and Poeppel 2012, Jack 2019, Hermes 2014 (ECoG; theta-gamma coupling suppressed during covert speech, per the target's Sec. 2). Same-group priors: the Sereshkeh 2018 thesis, one ledger study holding three earlier EEG designs (offline yes/no versus rest, online yes/no and no/rest, ternary hybrid fNIRS-EEG), absent from the target's reference list [[3]](#ref-3).

- **M04 / covert-speech-paired-perception-condition.** Inclusion rule: imagined, covert, inner or silent speech near EEG or MEG in the ledger text; design of interest: a listening condition analysed against covert speech in the same participants, and whether the heard items are those produced covertly; a listening cue that is not analysed does not count. Ledger counts: slot-filled 5,595; pattern match 202 unique studies. Prior design counts (hand classification over 30): no analysed listening condition 23; listening condition analysed 7 (Tian 2010, Kauramäki 2010, Jenson 2014, Tian 2015, Whitford 2017, Villena-González 2018, Lu 2019); same speech items heard and produced covertly 4 (Tian 2010, Jenson 2014, Tian 2015, Whitford 2017). Full-text mentions over 30: rest condition 13, overt condition 19 (pattern match). Recall sample: 30 snippets, no further earlier EEG or MEG study with the design. Read in full: [[2]](#ref-2), [[6]](#ref-6), [[8]](#ref-8), [[10]](#ref-10), [[5]](#ref-5), [[4]](#ref-4). Known-item recall 0.67.
- **M06 / imagined-speech-eeg-word-classification** (published table, reused). Inclusion rule: published rule (scalp-EEG classification of imagined speech into a closed set); this review adds the 21 prior decoders above. Ledger counts: slot-filled 7,345; pattern match 167 unique studies. Prior full-text mentions over 21 decoders: wavelet 12, SVM 10; over 30: t-CWT 0, mRmR 0; over 21 [concurrent]: mRmR 1 (Anaraki 2020) (pattern match). Read in full: [[3]](#ref-3), [[7]](#ref-7). Known-item recall 1.0.
- **M06 / covert-speech-oscillatory-band-analysis.** Inclusion rule: same pattern and population; design of interest: band-resolved oscillatory analysis of covert speech, phase-amplitude coupling, and cross-task coupling between perception and covert speech; band features used only as classifier input do not count. Ledger counts: slot-filled 7,345; pattern match 202 unique studies. Prior design counts: band-resolved analysis as a result in 5 of 9 analyses (Jenson 2014, Gehrig 2012, Villena-González 2018, Jenson 2018, Lu 2019; confirmed); named-band terms in 14 of 30 (pattern match); phase-amplitude or cross-frequency coupling 0 of 30 prior and 0 of 21 [concurrent] (pattern match); whole-wiki coupling snippets near covert speech: 4, all later. Cross-signal precedent for within-covert coupling: Hermes 2014 (ECoG). Read in full: [[2]](#ref-2), [[11]](#ref-11), [[8]](#ref-8), [[10]](#ref-10).
- **M12 / imagined-speech-eeg-chance-reference** (published table, reused). Inclusion rule: published rule (scalp-EEG imagined-speech classification; whether accuracy is referenced against chance); this review adds the 21 prior decoders above. Ledger counts: slot-filled 6,960; pattern match 167 unique studies. Prior full-text mentions over 21 decoders: chance level or test 13 (passages checked for Deng 2010, Min 2016, Nguyen 2017, Dash 2019, arXiv 1911.04255 and Sereshkeh 2018), permutation null 4, fold-wise selection 2, multiple-comparison correction 6 (pattern match). Read in full: [[3]](#ref-3), [[9]](#ref-9), [[4]](#ref-4). Known-item recall of the reused table 0.0: its one seed is a 2024 study outside this prior population.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Moon, J., Orlandi, S., Chau, T. “A comparison of oscillatory characteristics in covert speech and speech perception.” *arXiv preprint*, 2020. doi:[10.48550/arXiv.2009.02816](https://doi.org/10.48550/arXiv.2009.02816). arXiv:[2009.02816](https://arxiv.org/abs/2009.02816). Target; this review covers arXiv v1, the only arXiv version. Revised and retitled journal version: “A comparison and classification of oscillatory characteristics in speech perception and covert speech”, Brain Research 1781:147778 (2022), doi:10.1016/j.brainres.2022.147778. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-comparison-of-oscillatory-characteristics-in-covert-speech-and-speech-perception) [wiki: arxiv-2009.02816](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.02816/article.md)
2. <a id="ref-2"></a>Jenson, D., Bowers, A. L., Harkrider, A. W., Thornton, D., Cuellar, M., Saltuklaroglu, T. “Temporal dynamics of sensorimotor integration in speech perception and production: independent component analysis of EEG data.” *Frontiers in Psychology*, 2014, 5, 656. doi:[10.3389/fpsyg.2014.00656](https://doi.org/10.3389/fpsyg.2014.00656). Prior; EEG mu alpha/beta ERSP in heard /ba/-/da/ discrimination and covert production of the same syllables; deciding prior for M04. [wiki: pmc-4091311-tdsim](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4091311-tdsim/article.md)
3. <a id="ref-3"></a>Rezazadeh Sereshkeh, A. “Development of a Hybrid Brain-Computer Interface Based on Imagined Speech Using Electroencephalography and Near-Infrared Spectroscopy.” *PhD thesis, University of Toronto*, 2018. <http://hdl.handle.net/1807/97898> Prior, same group (Chau): offline yes/no, online yes/no and hybrid fNIRS-EEG designs; best comparable work for M12. [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
4. <a id="ref-4"></a>Moon, J., Chau, T. “Online decoding of covert speech based on the passive perception of speech.” *bioRxiv*, 2022. doi:[10.1101/2022.11.13.516334](https://doi.org/10.1101/2022.11.13.516334). Same group; journal version: International Journal of Neural Systems 33(9):2350048 (2023), doi:10.1142/S012906572350048X. [later] [wiki: doi-10.1101-2022.11.13.516334](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.11.13.516334/article.md)
5. <a id="ref-5"></a>Clayton, J., Wellington, S., Valentini-Botinhao, C., Watts, O. “Decoding Imagined, Heard, and Spoken Speech: Classification and Regression of EEG Using a 14-Channel Dry-Contact Mobile Headset.” *Proc. Interspeech 2020*, 2020, 4886-4890. doi:[10.21437/Interspeech.2020-2745](https://doi.org/10.21437/Interspeech.2020-2745). Heard, imagined and spoken phones in the same participants. [concurrent] [wiki: isca-clayton20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-clayton20_interspeech/article.md)
6. <a id="ref-6"></a>Tian, X., Poeppel, D. “Mental imagery of speech and movement implicates the dynamics of internal forward models.” *Frontiers in Psychology*, 2010, 1, 166. doi:[10.3389/fpsyg.2010.00166](https://doi.org/10.3389/fpsyg.2010.00166). Prior; hearing and articulation imagery of the same syllable (MEG). [wiki: pmc-3158430-fwdmodels](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3158430-fwdmodels/article.md)
7. <a id="ref-7"></a>Jahangiri, A., Sepulveda, F. “The Relative Contribution of High-Gamma Linguistic Processing Stages of Word Production, and Motor Imagery of Articulation in Class Separability of Covert Speech Tasks in EEG Data.” *Journal of Medical Systems*, 2018, 43(2), 20. doi:[10.1007/s10916-018-1137-9](https://doi.org/10.1007/s10916-018-1137-9). Prior (online 2018-12; volume 43, 2019); state of the art of the published M06 word-classification table. [wiki: doi-10.1007-s10916-018-1137-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s10916-018-1137-9/article.md)
8. <a id="ref-8"></a>Villena-González, M., Palacios-García, I., Rodríguez, E., López, V. “Beta Oscillations Distinguish Between Two Forms of Mental Imagery While Gamma and Theta Activity Reflects Auditory Attention.” *Frontiers in Human Neuroscience*, 2018, 12, 389. doi:[10.3389/fnhum.2018.00389](https://doi.org/10.3389/fnhum.2018.00389). Prior; inner speech versus listening to tones, EEG time-frequency. [wiki: pmc-6178143-beta-imagery](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6178143-beta-imagery/article.md)
9. <a id="ref-9"></a>Rahimipour Anaraki, J., Moon, J., Chau, T. “Revisiting the Application of Feature Selection Methods to Speech Imagery BCI Datasets.” *arXiv preprint*, 2020. doi:[10.48550/arXiv.2008.07660](https://doi.org/10.48550/arXiv.2008.07660). arXiv:[2008.07660](https://arxiv.org/abs/2008.07660). Same group; feature selection on a two-colour covert speech and speech presentation dataset. [concurrent] [wiki: arxiv-2008.07660](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.07660/article.md)
10. <a id="ref-10"></a>Lu, L., Wang, Q., Sheng, J., Liu, Z., Qin, L., Li, L., et al. “Neural tracking of speech mental imagery during rhythmic inner counting.” *eLife*, 2019, 8, e48971. doi:[10.7554/eLife.48971](https://doi.org/10.7554/eLife.48971). Prior; MEG frequency-tagged inner counting with a listening baseline. [wiki: pmc-6805153-meg-inner-counting](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6805153-meg-inner-counting/article.md)
11. <a id="ref-11"></a>Gehrig, J., Wibral, M., Arnold, C., Kell, C. A. “Setting Up the Speech Production Network: How Oscillations Contribute to Lateralized Information Routing.” *Frontiers in Psychology*, 2012, 3, 169. doi:[10.3389/fpsyg.2012.00169](https://doi.org/10.3389/fpsyg.2012.00169). Prior; MEG oscillations preparing overt and covert reading. [wiki: pmc-3368321-speechosc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3368321-speechosc/article.md)

## Materials

Data behind this review. Full texts of the papers are not included.

- [`review.md`](review.md): the review text (source)
- [`refs.bib`](refs.bib): references (BibTeX)
- [`slots.json`](slots.json): for each of the 13 components: this paper's choice, field practice, number of matching papers, verdict
- [`figures.json`](figures.json): figure definitions
- [`evaluation.md`](evaluation.md): independent evaluation by a second reviewer
- [`process/log.json`](process/log.json): process record: each step, who did it (reader, script, writer, evaluator), when, the checks run and the input versions
- [`process/notes.json`](process/notes.json): reading notes on the target and comparator papers: claims, numbers, conditions and what is not stated, with locations
- [`process/plan.json`](process/plan.json): plan: which components the paper changes and the topics it is compared on
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M04/covert-speech-paired-perception-condition.csv`](../../components/M04/covert-speech-paired-perception-condition.csv): M04 topic "covert-speech-paired-perception-condition", every candidate paper with its decision (5595 slot-filled, 202 pattern match, usual design in 23, 6 read in full)
- [`components/M06/covert-speech-oscillatory-band-analysis.csv`](../../components/M06/covert-speech-oscillatory-band-analysis.csv): M06 topic "covert-speech-oscillatory-band-analysis", every candidate paper with its decision (7345 slot-filled, 202 pattern match, usual design in 5, 4 read in full)
- [`components/M06/imagined-speech-eeg-word-classification.csv`](../../components/M06/imagined-speech-eeg-word-classification.csv): M06 topic "imagined-speech-eeg-word-classification", every candidate paper with its decision (7345 slot-filled, 167 pattern match, usual design in 48, 2 read in full)
- [`components/M12/imagined-speech-eeg-chance-reference.csv`](../../components/M12/imagined-speech-eeg-chance-reference.csv): M12 topic "imagined-speech-eeg-chance-reference", every candidate paper with its decision (6960 slot-filled, 167 pattern match, usual design in 95, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Brain2Char: a deep architecture for decoding text from brain recordings](../brain2char-a-deep-architecture-for-decoding-text-from-brain-recordings/) (2020). Character CTC decoding from ECoG; all changes are standard. The 7.0-10.6% WER relies on repeated sentences, as the authors concede, and unseen sentences average 80% WER.
- [Continuous Silent Speech Recognition using EEG](../continuous-silent-speech-recognition-using-eeg/) (2020). Standard on silent reading (M04) and CTC decoding (M06); 83% WER on 30 sentences repeated in training, with an undisclosed 4-gram LM and no chance baseline, does not show EEG decoding.
- [Decoding Imagined and Spoken Phrases From Non-invasive Neural (MEG) Signals](../decoding-imagined-and-spoken-phrases-from-non-invasive-neural-meg-signals/) (2020). Scalogram CNNs (M06) and ImageNet weights (M03) were new for imagined speech but standard: effects not isolated; 93% imagination sits on a 43.77% pre-stimulus floor (Table 1).
- [Decoding spoken English from intracortical electrode arrays in dorsal precentral gyrus](../decoding-spoken-english-from-intracortical-electrode-arrays-in-dorsal-precentral-gyrus/) (2020). 39-phoneme decoding from dorsal Utah arrays (M06) and overt-speech confound controls (M12) are standard: both have read priors, T5 alone carries them, and folds share words.
- [Discriminative Multi-modality Speech Recognition](../discriminative-multi-modality-speech-recognition/) (2020). Enhance-then-AV-recognise (M06) is standard: video used twice predates it (2002, 2013); LRS3 0 dB WER 41.1% to 25.5%, but a lone run, a clean-trained AV baseline and copied baselines.
- [How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition](../how-to-teach-dnns-to-pay-attention-to-the-visual-modality-in-speech-recognition/) (2020). Action-unit loss (M02) is ahead: no prior decoder regresses action units; gains hold over five LRS2 runs but are not tied to the units, and LRS2 errors stay far above pre-trained systems.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
