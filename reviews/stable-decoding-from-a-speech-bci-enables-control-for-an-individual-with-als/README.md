# Stable Decoding from a Speech BCI Enables Control for an Individual with ALS without Recalibration for 3 Months

Luo, Angrick, Coogan, Candrea, Wyse-Sookoo, Shah, Rabbani, Milsap, Weiss, Anderson, Tippett, Maragakis, Clawson, Vansteensel, Wester, Tenore, Hermansky, Fifer, Ramsey, Crone. Advanced Science 10(35), 2304853 (2023). [doi:10.1002/advs.202304853](https://doi.org/10.1002/advs.202304853)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued reading of six command words | Cued overt or attempted speech |  | ● Standard (Inherited.) |
| M02 Teacher signal | Cued word identity as label | Cued class labels |  | ● Standard (Inherited.) |
| M03 Train / calibrate | Trained once, frozen, Day-95 normalization | Trained or refit in the session or on the day of use, 5 of 8 prior | 5 of 8 | ● Standard (Moses 2021: accumulating data, no daily recalibration, offline; one participant.) |
| M04 Use-time act | Self-paced uncued overt commands | Every trial cued, 7 of 8 prior | 7 of 8 | ● Standard (Mimed commands still cued; one participant.) |
| M05 Sensing | ECoG grid, 60 electrodes, high gamma | Clinical or research ECoG grids |  | ● Standard (Inherited.) |
| M06 Decoding | High-gamma peak detection, CNN classifier | Detect-then-classify decoders |  | ● Standard (Inherited.) |
| M07 Runtime aids | No LM; after enter only back is valid | No lexicon for small command sets |  | ● Standard (Interface rule enters the accuracy (§5).) |
| M08 Output | Six commands to navigation and devices | Text or audio output |  | ● Standard (Inherited.) |
| M09 Confirmation | Enter selects; triple enter activates functional control | Confirmation step |  | ● Standard (Inherited.) |
| M10 Correction | Back command unselects | Correction command |  | ● Standard (Inherited.) |
| M11 Eval reference | Transcribed audio or lip movements | Transcribed own speech |  | ● Standard (Dysarthric speech transcribed by the team.) |
| M12 Evaluation | Accuracy on issued commands; detection errors per min | Chance level 7 of 8; detection errors 2 of 8 (both pattern match) |  | ● Standard (Accuracy excludes detection errors.) |
| M13 Hardware & limits | Chronic ECoG, ALS, laboratory sessions | Chronic implant in a speech-impaired user |  | ● Standard (Home use claimed, not tested.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes calibration (M03: one decoder and one normalization, frozen after training, used online for 3 months) and the use-time action (M04: self-paced, uncued speech commands driving a board and devices). No prior closed-loop intracranial speech decoder of the 8 in the Appendix did either, but the repetition (one participant, 35 sessions, a second mimed decoder, no seeds) does not meet the rule for ahead, so both are standard. The motivation is less open than written: models trained on accumulating data had needed no daily or weekly recalibration over 81 weeks, shown post hoc and offline [[2]](#ref-2); freezing online is the new step. The 90.59% median counts only issued commands and passes a rule turning any command after enter into back (§5). Non-significant slopes are read as stability, with no equivalence margin or retrained comparator.

## Against the field, component by component

### M03 Training and adaptation: one frozen decoder

**Usual approach:** Train or refit in the session or on the day of use: 5 of 8 prior closed-loop intracranial speech decoders (confirmed, Appendix) [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7); one trained on data accumulated across months, with 81-week stability analysed post hoc [[2]](#ref-2). The paper trains on days 77–120 and freezes everything from day 194 (§2.1, §2.2).

**State of the art:** [later] same trial, offline (2026): a CNN trained on months 7–11 reached 65.9% on 12 syllable tokens (chance 8.33%) over months 12–25 with no significant decline; the months 1–6 model, called "relatively stable", averaged 55.67% over 554 test days but declined [[8]](#ref-8). The [concurrent] intracortical route recalibrates fast: 99.6% word accuracy on a 50-word vocabulary with a language model, on day 1 after 30 min of data (2024) [[9]](#ref-9), not comparable.

Moses 2021 found its models "performed consistently throughout the 81-week study period without daily or weekly recalibration" [[2]](#ref-2), with training data accumulating; the target cites it only for decoding and high-gamma features (§1, §3) and builds instead on non-speech work (Appendix). The 74 days between training and first use are never sampled (inference), and no retrained decoder runs on the same days, so the cost of freezing is unmeasured. The authors see stable decoders bootstrapping "more sophisticated, albeit less stable, decoders" (§4). Verdict: standard.

### M04 Use-time action: self-paced commands for device control

**Usual approach:** Every trial cued: 7 of 8 prior decoders (confirmed, Appendix) [[10]](#ref-10), [[2]](#ref-2), [[7]](#ref-7); Metzger 2022 starts spelling on a detected speech attempt but cues each letter [[11]](#ref-11); Leuthardt 2011 alone drove a cursor. The paper detects each command from a high-gamma peak, uncued.

**State of the art:** [concurrent] self-initiated home conversation with an intracortical sentence decoder, 248.3 h over 8.4 months (2024) [[9]](#ref-9); sentences, not commands.

The strongest design point, with what self-paced use needs: 0.19 false and 0.19 missed detections per minute and a 1.24-s delay (§2.2). It holds for overt dysarthric speech: mimed commands were cued by a 2-s cross (§2.5), and the authors concede that non-phonating users are untested (§3). Verdict: standard.

### M12 Evaluation: detection errors

**Usual approach:** Chance level in 7 of 8 prior decoders; false or missed detections counted in 2 of 8 (both pattern match, Appendix) [[10]](#ref-10), [[2]](#ref-2). The paper adds simulated chance (16.16%) and detection errors per minute.

**State of the art:** [later] implanted ECoG click BCI (2026): daytime decoders applied to night recordings gave 245 unintended click-commands per hour; a night mode was error-free on 79% of nights over about 1.5 years [[12]](#ref-12).

Accuracy counts issued commands only (§2.2), scores below 0.55 become missed detections, and the enter-to-back rule is built into chance (§5); that accuracy is scored after the rule is (inference). With the rule disabled, functional control gave 86.49%, a different task (§2.5). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued reading of six command words | Cued overt or attempted speech | – | standard |
| M02 Training-only supervision | Cued word identity as label | Cued class labels | – | standard |
| M03 Training and adaptation | Trained once, frozen, Day-95 normalization | Trained or refit in the session or on the day of use, 5 of 8 prior (confirmed 5) | [later] same trial, offline: 65.9% (12 classes), no decline over months 12–25 [[8]](#ref-8) | standard |
| M04 Use-time action | Self-paced uncued overt commands | Every trial cued, 7 of 8 prior (confirmed 7) | [concurrent] self-initiated home use, 248.3 h [[9]](#ref-9) | standard |
| M05 Sensors | ECoG grid, 60 electrodes, high gamma | Clinical or research ECoG grids | – | standard |
| M06 Processing and decoding | High-gamma peak detection, CNN classifier | Detect-then-classify decoders | – | standard |
| M07 Lexicon and LM | No LM; after enter only back is valid | No lexicon for small command sets | – | standard |
| M08 Output | Six commands to navigation and devices | Text or audio output | – | standard |
| M09 Confirmation | Enter selects; triple enter activates functional control | Confirmation step | – | standard |
| M10 Correction | Back command unselects | Correction command | – | standard |
| M11 Reference construction | Transcribed audio or lip movements | Transcribed own speech | – | standard |
| M12 Evaluation | Accuracy on issued commands; detection errors per min | Chance level 7 of 8; detection errors 2 of 8 (both pattern match) | [later] 245 unintended clicks per hour, home click BCI [[12]](#ref-12) | standard |
| M13 Device and cost | Chronic ECoG, ALS, laboratory sessions | Chronic implant in a speech-impaired user | – | standard |

## Where the claims outrun the evidence

- Framing. "Eliminating the model retraining and baseline recalibration steps altogether" (§3) is set against non-speech BCIs [[13]](#ref-13), [[14]](#ref-14), not against the speech evidence of [[2]](#ref-2).
- Stability. Non-significant slopes over 35 sessions (§2.2) are not equivalence; in later offline data from the same trial, decay depended on the training window [[8]](#ref-8).
- Home use. The Abstract's "feasibility of unassisted home use" exceeds the authors' own "simulated real‐life settings in laboratory" (§2.5) and "one of the first steps" (§4).
- Mimed speech. Trained to day 225, used days 236–313 without retraining (85.18%), with cued trials (§2.5).

## What the field needs next

- M03: frozen versus retrained decoders on the same days, with an equivalence margin, in more participants.
- M04: uncued commands without phonation.
- M12: accuracy over all detections, without the interface rule; unintended activations per hour at home [[12]](#ref-12).

## Questions for the authors

- Was accuracy scored after the enter-to-back rule, and what is it over all detected events?
- How did the decoder perform between day 120 and day 194?
- How many training runs or seeds?

## Appendix: literature search

Setting (one population for M03, M04 and M12): decoders that turn intracranial recordings (ECoG, sEEG, intracortical) made during produced, attempted, mimed or imagined speech into output for the user in real time. Ledger pattern over the whole wiki: 223 pattern-match studies (unique, all years). At the target's time (prior = first public before 2023-04; target first public 2023-10), after removing offline decoders, perception tasks, reviews, non-intracranial signals and non-speech BCIs and merging versions: 8 prior decoders [[3]](#ref-3), [[4]](#ref-4), [[10]](#ref-10), [[2]](#ref-2), [[5]](#ref-5), [[11]](#ref-11), [[6]](#ref-6), [[7]](#ref-7). [concurrent]: [[15]](#ref-15), [[16]](#ref-16) (same participant), [[9]](#ref-9). Non-speech calibration and long-term ECoG stability work named from the target's citations, not counted: [[13]](#ref-13), [[14]](#ref-14), [[17]](#ref-17), [[18]](#ref-18), [[19]](#ref-19).

- M03 intracranial-closed-loop-decoder-recalibration. Inclusion rule: the setting above, classified by calibration regime across days; offline stability analyses noted, not counted as online use. Ledger counts: 1,526 slot-filled; 223 pattern match (unique studies, all years); full-text mentions (upper bounds): retraining or recalibration 114, no-recalibration wording 39. At the target's time (confirmed, 8 prior): trained or refit in the session or on the day of use 5; trained on accumulating data, with signal stability and the benefit of accumulated data shown offline 1 [[2]](#ref-2); not stated in the main text 2; frozen decoder online for a month or more 0. Read in full: [[2]](#ref-2) (deciding prior); [[8]](#ref-8) (state of the art). Known-item recall of the ledger pattern 1.0 (4 seeds).
- M04 intracranial-self-paced-speech-command-control. Inclusion rule: the setting above, classified by use-time action (every trial cued; self-initiated start with cued items; uncued) and by what the output drives. Ledger counts: 5,595 slot-filled; 223 pattern match (unique studies); full-text mentions (upper bounds): cued 77, self-paced 54, device control 43. At the target's time (confirmed, 8 prior): every trial cued 7; self-initiated start with cued items 1 [[11]](#ref-11); uncued 0; control output (1-D cursor) 1 [[4]](#ref-4). Read in full: [[11]](#ref-11) (deciding prior); [[9]](#ref-9) (state of the art). Known-item recall of the ledger pattern 1.0 (4 seeds).
- M12 self-paced-speech-bci-detection-errors. Inclusion rule: the setting above, classified by whether chance level and a false-detection rate are reported. Ledger counts: 6,960 slot-filled; 223 pattern match (unique studies); full-text mentions (upper bounds): chance 75, false detection 31. At the target's time (pattern match, 8 prior): chance level 7; false or missed detections counted 2 [[10]](#ref-10), [[2]](#ref-2). Read in full: [[10]](#ref-10) (prior); [[12]](#ref-12) (state of the art). Known-item recall of the ledger pattern 1.0 (4 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Luo, S., Angrick, M., Coogan, C., Candrea, D. N., Wyse-Sookoo, K., Shah, S., et al. “Stable Decoding from a Speech BCI Enables Control for an Individual with ALS without Recalibration for 3 Months.” *Advanced Science*, 2023, 10(35), 2304853. doi:[10.1002/advs.202304853](https://doi.org/10.1002/advs.202304853). [wiki: pmc-10724434-stablebci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10724434-stablebci/article.md) [wiki: doi-10.1002-advs.202304853](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-advs.202304853/article.md)
2. <a id="ref-2"></a>Moses, D. A., Metzger, S. L., Liu, J. R., Anumanchipalli, G. K., Makin, J. G., Sun, P. F., et al. “Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria.” *New England Journal of Medicine*, 2021, 385(3), 217–227. doi:[10.1056/NEJMoa2027540](https://doi.org/10.1056/NEJMoa2027540). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria) [wiki: doi-10.1056-nejmoa2027540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2027540/article.md) [wiki: pmc-8972947-nejmspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8972947-nejmspeech/article.md)
3. <a id="ref-3"></a>Guenther, F. H., Brumberg, J. S., Wright, E. J., Nieto-Castanon, A., Tourville, J. A., Panko, M., et al. “A Wireless Brain-Machine Interface for Real-Time Speech Synthesis.” *PLoS ONE*, 2009, 4(12), e8218. doi:[10.1371/journal.pone.0008218](https://doi.org/10.1371/journal.pone.0008218). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-wireless-brain-machine-interface-for-real-time-speech-synthesis) [wiki: pmc-2784218-wirelesssynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wirelesssynth/article.md) [wiki: pmc-2784218-wireless](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wireless/article.md) [wiki: doi-10.1371-journal.pone.0008218](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0008218/article.md)
4. <a id="ref-4"></a>Leuthardt, E. C., Gaona, C., Sharma, M., Szrama, N., Roland, J., Freudenberg, Z., et al. “Using the electrocorticographic speech network to control a brain-computer interface in humans.” *Journal of Neural Engineering*, 2011, 8(3), 036004. doi:[10.1088/1741-2560/8/3/036004](https://doi.org/10.1088/1741-2560/8/3/036004). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/using-the-electrocorticographic-speech-network-to-control-a-brain-computer-interface-in-humans) [wiki: doi-10.1088-1741-2560-8-3-036004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-8-3-036004/article.md) [wiki: pmc-3701859-ecognetwork](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3701859-ecognetwork/article.md)
5. <a id="ref-5"></a>Angrick, M., Ottenhoff, M. C., Diener, L., Ivucic, D., Ivucic, G., Goulis, S., et al. “Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity.” *Communications Biology*, 2021, 4, 1055. doi:[10.1038/s42003-021-02578-0](https://doi.org/10.1038/s42003-021-02578-0). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi) [wiki: doi-10.1038-s42003-021-02578-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-021-02578-0/article.md) [wiki: pmc-8460739-realtimesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8460739-realtimesynth/article.md)
6. <a id="ref-6"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620(7976), 1031–1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). First public as bioRxiv preprint 10.1101/2023.01.21.524489 (2023-01) [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md) [wiki: pmc-10468393-neuroprosthesis](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10468393-neuroprosthesis/article.md)
7. <a id="ref-7"></a>Wandelt, S. K., Bjånes, D. A., Pejsa, K., Lee, B., Liu, C., Andersen, R. A. “Representation of internal speech by single neurons in human supramarginal gyrus.” *Nature Human Behaviour*, 2024, 8(6), 1136–1149. doi:[10.1038/s41562-024-01867-y](https://doi.org/10.1038/s41562-024-01867-y). First public as medRxiv preprint 10.1101/2022.11.02.22281775 (2022-11-05) [wiki: doi-10.1038-s41562-024-01867-y](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41562-024-01867-y/article.md) [wiki: pmc-11199147-internalsmg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11199147-internalsmg/article.md)
8. <a id="ref-8"></a>Ouyang, Z., Walmsley, K., Luo, S., Tippett, D., Wyse-Sookoo, K., Fifer, M., et al. “Stable speech BCI performance during slow progression of ALS: A longitudinal ECoG study.” *Research Square*, 2026. doi:[10.21203/rs.3.rs-9156039/v1](https://doi.org/10.21203/rs.3.rs-9156039/v1). Research Square preprint (read); version of record: Journal of NeuroEngineering and Rehabilitation, 2026, doi:10.1186/s12984-026-02119-y [later] [wiki: pmc-13042181-ecog-als-longitudinal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13042181-ecog-als-longitudinal/article.md) [wiki: doi-10.21203-rs.3.rs-9156039-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9156039-v1/article.md) [wiki: doi-10.21203-rs.3.rs-9156039.v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9156039.v1/article.md) [wiki: pmc-13042181-alsspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13042181-alsspeech/article.md)
9. <a id="ref-9"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An Accurate and Rapidly Calibrating Speech Neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609–618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). First public as medRxiv preprint 10.1101/2023.12.26.23300110 (2023-12) [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: doi-10.1056-NEJMoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-NEJMoa2314132/article.md) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md) [wiki: pmc-11328962-rapidcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11328962-rapidcal/article.md)
10. <a id="ref-10"></a>Moses, D. A., Leonard, M. K., Makin, J. G., Chang, E. F. “Real-time decoding of question-and-answer speech dialogue using human cortical activity.” *Nature Communications*, 2019, 10, 3096. doi:[10.1038/s41467-019-10994-4](https://doi.org/10.1038/s41467-019-10994-4). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-decoding-of-question-and-answer-speech-dialogue-using-human-cortical-activity) [wiki: doi-10.1038-s41467-019-10994-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-019-10994-4/article.md) [wiki: pmc-6667454-qadecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qadecode/article.md)
11. <a id="ref-11"></a>Metzger, S. L., Liu, J. R., Moses, D. A., Dougherty, M. E., Seaton, M. P., Littlejohn, K. T., et al. “Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis.” *Nature Communications*, 2022, 13, 6510. doi:[10.1038/s41467-022-33611-3](https://doi.org/10.1038/s41467-022-33611-3). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa) [wiki: doi-10.1038-s41467-022-33611-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-022-33611-3/article.md) [wiki: pmc-9643551-bravospell](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9643551-bravospell/article.md) [wiki: pmc-9643551-bravospelling](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9643551-bravospelling/article.md)
12. <a id="ref-12"></a>Leinders, S., Aarnoutse, E. J., Branco, M. P., Freudenburg, Z. V., Geukes, S. H., Schippers, A., et al. “Implanted brain-computer interface functionality during nighttime in late-stage amyotrophic lateral sclerosis.” *Scientific Reports*, 2026, 16, 14001. doi:[10.1038/s41598-026-44228-7](https://doi.org/10.1038/s41598-026-44228-7). [later] [wiki: pmc-13133098-alsnight](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13133098-alsnight/article.md)
13. <a id="ref-13"></a>Silversmith, D. B., Abiri, R., Hardy, N. F., Natraj, N., Tu-Chan, A., Chang, E. F., et al. “Plug-and-play control of a brain-computer interface through neural map stabilization.” *Nature Biotechnology*, 2021, 39(3), 326–335. doi:[10.1038/s41587-020-0662-5](https://doi.org/10.1038/s41587-020-0662-5).
14. <a id="ref-14"></a>Brandman, D. M., Hosman, T., Saab, J., Burkhart, M. C., Shanahan, B. E., Ciancibello, J. G., et al. “Rapid calibration of an intracortical brain-computer interface for people with tetraplegia.” *Journal of Neural Engineering*, 2018, 15(2), 026007. doi:[10.1088/1741-2552/aa9ee7](https://doi.org/10.1088/1741-2552/aa9ee7). [wiki: pmc-5823702-rapidcalib](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5823702-rapidcalib/article.md)
15. <a id="ref-15"></a>Metzger, S. L., Littlejohn, K. T., Silva, A. B., Moses, D. A., Seaton, M. P., Wang, R., et al. “A high-performance neuroprosthesis for speech decoding and avatar control.” *Nature*, 2023, 620(7976), 1037–1046. doi:[10.1038/s41586-023-06443-4](https://doi.org/10.1038/s41586-023-06443-4). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control) [wiki: doi-10.1038-s41586-023-06443-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06443-4/article.md) [wiki: pmc-10826467-avatarnp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10826467-avatarnp/article.md)
16. <a id="ref-16"></a>Angrick, M., Luo, S., Rabbani, Q., Candrea, D. N., Shah, S., Milsap, G. W., et al. “Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS.” *Scientific Reports*, 2024, 14, 9617. doi:[10.1038/s41598-024-60277-2](https://doi.org/10.1038/s41598-024-60277-2). First public as medRxiv preprint 10.1101/2023.06.30.23291352 (2023-07-01) [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/online-speech-synthesis-using-a-chronically-implanted-brain-computer-interface-in-an-individual-with) [wiki: doi-10.1038-s41598-024-60277-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-024-60277-2/article.md) [wiki: pmc-11053081-als-ecog-synth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11053081-als-ecog-synth/article.md) [wiki: pmc-11053081-onlinesyn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11053081-onlinesyn/article.md)
17. <a id="ref-17"></a>Vansteensel, M. J., Pels, E. G. M., Bleichner, M. G., Branco, M. P., Denison, T., Freudenburg, Z. V., et al. “Fully Implanted Brain-Computer Interface in a Locked-In Patient with ALS.” *New England Journal of Medicine*, 2016, 375(21), 2060–2066. doi:[10.1056/NEJMoa1608085](https://doi.org/10.1056/NEJMoa1608085). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/fully-implanted-brain-computer-interface-in-a-locked-in-patient-with-als) [wiki: pmc-5326682-als-implant-bci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5326682-als-implant-bci/article.md)
18. <a id="ref-18"></a>Benabid, A. L., Costecalde, T., Eliseyev, A., Charvet, G., Verney, A., Karakas, S., et al. “An exoskeleton controlled by an epidural wireless brain-machine interface in a tetraplegic patient: a proof-of-concept demonstration.” *The Lancet Neurology*, 2019, 18(12), 1112–1122. doi:[10.1016/S1474-4422(19)30321-7](https://doi.org/10.1016/S1474-4422(19)30321-7).
19. <a id="ref-19"></a>Moly, A., Costecalde, T., Martel, F., Martin, M., Larzabal, C., Karakas, S., et al. “An adaptive closed-loop ECoG decoder for long-term and stable bimanual control of an exoskeleton by a tetraplegic.” *Journal of Neural Engineering*, 2022, 19(2), 026021. doi:[10.1088/1741-2552/ac59a0](https://doi.org/10.1088/1741-2552/ac59a0).

## Materials

Data behind this review. Full texts of the papers are not included.

- [`review.md`](review.md): the review text (source)
- [`refs.bib`](refs.bib): references (BibTeX)
- [`slots.json`](slots.json): for each of the 13 components: this paper's choice, field practice, number of matching papers, verdict
- [`figures.json`](figures.json): figure definitions
- [`evaluation.md`](evaluation.md): independent evaluation by a second reviewer
- [`triage.md`](triage.md): how each evaluation finding was checked against the sources and resolved
- [`process/log.json`](process/log.json): process record: each step, who did it (reader, script, writer, evaluator), when, the checks run and the input versions
- [`process/notes.json`](process/notes.json): reading notes on the target and comparator papers: claims, numbers, conditions and what is not stated, with locations
- [`process/plan.json`](process/plan.json): plan: which components the paper changes and the topics it is compared on
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M03/intracranial-closed-loop-decoder-recalibration.csv`](../../components/M03/intracranial-closed-loop-decoder-recalibration.csv): M03 topic "intracranial-closed-loop-decoder-recalibration", every candidate paper with its decision (1526 slot-filled, 223 pattern match, usual design in 5, 2 read in full)
- [`components/M04/intracranial-self-paced-speech-command-control.csv`](../../components/M04/intracranial-self-paced-speech-command-control.csv): M04 topic "intracranial-self-paced-speech-command-control", every candidate paper with its decision (5595 slot-filled, 223 pattern match, usual design in 7, 2 read in full)
- [`components/M12/self-paced-speech-bci-detection-errors.csv`](../../components/M12/self-paced-speech-bci-detection-errors.csv): M12 topic "self-paced-speech-bci-detection-errors", every candidate paper with its decision (6960 slot-filled, 223 pattern match, usual design in 7, 3 read in full)


## More reviews in Other sensors

- [Jointly Learning Visual and Auditory Speech Representations from Raw Data](../jointly-learning-visual-and-auditory-speech-representations-from-raw-data/) (2023). RAVEn's asymmetric momentum-teacher objective (M03) ties AV-HuBERT at Large with 30 h (32.5%); its lead comes with self-training (M02), whose pseudo-label decoding is not stated.
- [Semantic reconstruction of continuous language from non-invasive brain recordings](../semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings/) (2023). LM candidates scored by encoding-model likelihood (M06) were ahead in 2022, as the authors claim; the scorer is now overtaken. GPT prior (M07) is standard; one pilot-touched test story limits M12.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding (M06) and autoencoder guidance (M02) are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [Online speech synthesis using a chronically implanted brain–computer interface in an individual with ALS](../online-speech-synthesis-using-a-chronically-implanted-brain-computer-interface-in-an-individual-with/) (2024). Closed-loop word synthesis (M06) from a chronic ECoG implant in ALS (M13) holds on six keywords at 80% listener accuracy; standard designs, one participant, stability untested.
- [Ultrasensitive Textile Strain Sensors Redefine Wearable Silent Speech Interfaces with High Machine Learning Efficiency](../ultrasensitive-textile-strain-sensors-redefine-wearable-silent-speech-interfaces-with-high-machine-learning-efficiency/) (2024). Standard sensor (M05) and decoder (M06): one throat strain channel, small CNN. 95.25% on 20 words, with split grouping and production mode unstated, does not show silent, session-independent decoding.
- [Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation](../whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr/) (2024). Whisper-Flamingo is a well-engineered combination of prior parts; its clean LRS3 gain disappears at beam 1, and one model trails per-pair models in noisy translation (20.5 vs 20.8 BLEU).

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
