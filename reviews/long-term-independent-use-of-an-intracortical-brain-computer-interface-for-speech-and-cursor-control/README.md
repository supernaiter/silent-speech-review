# Long-term independent use of an intracortical brain–computer interface for speech and cursor control

Card NS, Singer-Clark T, Peracha H, et al. Nature Medicine, 2026. [doi:10.1038/s41591-026-04414-6](https://doi.org/10.1038/s41591-026-04414-6); bioRxiv preprint [doi:10.1101/2025.06.26.661591](https://doi.org/10.1101/2025.06.26.661591), posted 2025-07-07


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Copy-task plus confirmed use sentences | Prompted sentences |  | ● Standard (As in the prior system.) |
| M02 Teacher signal | CTC phoneme labels from text | Phoneme or character targets |  | ● Standard (As in the prior system.) |
| M03 Train / calibrate | Speech: day embedding from use data; cursor: daily task | Per-session supervised calibration | 29 of 37 | ● Standard (Cursor fixed after day 654; daily task retrains click only.) |
| M04 Use-time act | Attempted speech, vocalized then silent | Attempted speech |  | ● Standard (Silent strategy adopted over time.) |
| M05 Sensing | Four 64-electrode Utah arrays, vPCG | Intracortical arrays |  | ● Standard (As in the prior system.) |
| M06 Decoding | Transformer phoneme decoder | Recurrent decoder | 9 of 13 | ● Standard (Departs from recurrent norm; switch not tested with repetitions.) |
| M07 Runtime aids | n-gram plus large language model rescoring | n-gram plus LM rescoring |  | ● Standard (As in the prior system.) |
| M08 Output | Text, speech output, PC input | Text on screen |  | ● Standard (As in the prior system.) |
| M09 Confirmation | Gaze rating and commit | Researcher-scored sentences |  | ● Standard (Ratings also select training data.) |
| M10 Correction | Gaze or cursor correction | Manual correction |  | ● Standard (12.7% of words changed in corrected sentences.) |
| M11 Eval reference | Copy-task text; self-labels | Prompted text |  | ● Standard (No ground truth in independent use.) |
| M12 Evaluation | Self-rated accuracy plus copy-task WER | Online WER plus self-ratings |  | ● Standard (Self-ratings as in Card 2024; no confirmed-sentence WER.) |
| M13 Hardware & limits | Independent home use, care-partner setup | Researcher-run sessions | 34 of 37 | ● Standard (0 of 37 priors with speech (Appendix); one participant.) |

</details>

## Verdict

Independent home use (M13) is the real advance but rates standard: 3 of 37 prior implanted communication BCIs ran without researchers present, 0 with a speech decoder (Appendix), and the result rests on one participant, as the Discussion concedes [[1]](#ref-1). Its 3,800 h include the researcher-supervised sessions before day 281 (Results), so the Abstract's "no researchers present" covers less than the total. Calibration (M03) is standard: speech recalibration from confirmed sentences repeats the prior system [[2]](#ref-2), and the cursor keeps the usual daily task. The Transformer (M06) departs from the recurrent norm (9 of 13, Appendix) but rates standard: no repeated comparison ties the 99.2% to it (Methods). The main confound, which the authors concede (Methods), is that independent-use accuracy rests on unchecked self-ratings.

## Against the field, component by component

### M13 Deployment: independent home use

**Usual approach:** Of 37 prior studies with source text, 34 ran only in staff-run sessions (27 with no home term, 7 at home), 3 without researchers present (term search, Appendix): a fully implanted ECoG speller [[3]](#ref-3), an endovascular system [[4]](#ref-4) and a portable intracortical system [[5]](#ref-5). Here care partners set up in about 20 min, for continuous use of up to 19 h (Results).

**State of the art:** By duration, 7 years of independent home use of an ECoG click speller (2024) [[6]](#ref-6); for speech, this paper (2025), used on 364 of 397 days after independent use began. A [later] same-group paper decodes a second participant in research sessions [[7]](#ref-7).

The authors' claim that "few have supported independent daily use in a home environment, and none to our knowledge have done so for speech or for both speech and computer control simultaneously" (Discussion) holds: 0 of 37 priors used a speech decoder independently, and an ECoG speech-command BCI named it as a goal only [[8]](#ref-8) (Appendix). Their claim that "independent and stable long-term use" of multielectrode arrays "remained previously unknown" (Discussion) holds for long-term use only: a participant had run 18 home sessions "with no assistance from researchers" [[5]](#ref-5). Percutaneous wires and four networked computers, conceded in the Discussion, leave it short of the two fully implanted precedents, too few to call it behind. Verdict: standard.

### M03 Calibration: speech fine-tuning and daily cursor calibration

**Usual approach:** 29 of 37 priors show neither use-data recalibration nor a fixed decoder; 4 recalibrate from use data and 4 keep one decoder fixed (term search, Appendix). Here the speech decoder gets a day-specific embedding after 5–6 sentences and trains on confirmed sentences, with 0–20 prompted sentences per day.

**State of the art:** For text, pseudo-label recalibration in 15 monthly handwriting sessions over 403 days (2023) [[9]](#ref-9); for cursors, one month of research sessions "without any supervised retraining" (2023) [[10]](#ref-10).

The speech design repeats the prior system, where "correctly decoded sentences are used to fine-tune the neural decoder online" [[2]](#ref-2). After day 654 the RNN cursor decoder stayed fixed, and the daily 9.2-min task retrains only the click decoder and normalization (Methods). Earlier work dropped the task in short research series, by retrospective labels over 29 days [[11]](#ref-11) or unsupervised recalibration [[10]](#ref-10), or fixed a click decoder [[12]](#ref-12) [[4]](#ref-4); the paper cites none of the four, two from its own trial (Appendix). Verdict: standard.

### M06 Decoder: Transformer phoneme decoder

**Usual approach:** Of 13 prior online speech decoders, 9 are recurrent, 1 Transformer, 3 other (term search, Appendix). The Transformer replaced the RNN on post-implant day 600.

**State of the art:** 2.5% WER in the prior system's final 5 Copy Task sessions, 125,000 words (2024) [[2]](#ref-2); this paper (2025) reports 99.2% copy accuracy with the speaking mode not stated, and 96.5% for silent speech (Results).

The group's earlier Transformer predicted voice features, not phonemes [[13]](#ref-13). The authors "did not perform a formal multiple-repetitions evaluation of the effect of switching decoder architectures" (Methods), so the gain rests on non-overlapping periods. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Copy-task plus confirmed use sentences | Prompted sentences | – | standard |
| M02 Training-only supervision | CTC phoneme labels from text | Phoneme or character targets | – | standard |
| M03 Training and adaptation | Speech: day embedding from use data; cursor: daily task | Per-session supervised calibration (pattern match 29) | [[10]](#ref-10) (2023): one month of research sessions, no supervised retraining | standard |
| M04 Use-time action | Attempted speech, vocalized then silent | Attempted speech | – | standard |
| M05 Sensors | Four 64-electrode Utah arrays, vPCG | Intracortical arrays | – | standard |
| M06 Processing and decoding | Transformer phoneme decoder | Recurrent decoder (pattern match 9) | [[2]](#ref-2) (2024): 2.5% WER, copy task, 125,000 words; target 99.2% accuracy | standard |
| M07 Lexicon and LM | n-gram plus large language model rescoring | n-gram plus LM rescoring | – | standard |
| M08 Output | Text, speech output, PC input | Text on screen | – | standard |
| M09 Confirmation | Gaze rating and commit | Researcher-scored sentences | – | standard |
| M10 Correction | Gaze or cursor correction | Manual correction | – | standard |
| M11 Reference construction | Copy-task text; self-labels | Prompted text | – | standard |
| M12 Evaluation | Self-rated accuracy plus copy-task WER | Online WER plus self-ratings | [[2]](#ref-2) (2024): 3.7% WER, 925 confirmed conversation sentences | standard |
| M13 Device and cost | Independent home use, care-partner setup | Researcher-run sessions (pattern match 34) | [[6]](#ref-6) (2024): 7 years, ECoG click speller | standard |

## Where the claims outrun the evidence

- The authors concede they had no way "to independently check the ground truth of independent use sentences" (Methods); the prior system confirmed 925 conversation sentences [[2]](#ref-2), a check this paper drops.
- "Mostly correct" admits about a third of words wrong (Methods), and that class is 26.1% of the 92% headline [[1]](#ref-1).
- As the Results concede, the later-months gain mixes speaking strategy, sentence length and system updates [[1]](#ref-1).
- "Reduced calibration requirements" (Introduction) compares decoders from different periods; the daily task remains [[1]](#ref-1).

## What the field needs next

- M13: the protocol in more participants, outcomes prespecified [[7]](#ref-7).
- M12: blinded checks of sampled independent-use sentences, as in [[2]](#ref-2).
- M03: cursor recalibration from free use [[10]](#ref-10).

## Questions for the authors

- Which sessions and speaking mode give the 99.2%?
- What were self-ratings before and after the day-600 switch?
- How many training seeds per speech decoder?

## Appendix: literature search

Population for all three topics: primary reports of implanted BCIs (intracortical, ECoG, endovascular, sEEG) used online by people with paralysis for communication or computer control; offline decoding, neuroscience, hardware, motor control, non-human subjects, reviews and epilepsy-monitoring participants excluded; versions and repeated reports of one experiment merged by title. Term search over slot records and source texts (implant, communication or control, paralysis and online terms): 434 candidate records, 323 unique titles, each with a decision. Target first public 2025-07 (bioRxiv); prior before 2025-01, [concurrent] 2025-01 to 2026-01, [later] after 2026-01. Prior studies 44: 37 with source text, 7 without and so unclassified (Nuyujukian 2018; Weiss 2019; Jarosiewicz 2015; Bacher 2015; Simeral 2011; Hochberg 2006; Gilja 2015); [concurrent] 3, [later] 4. Of the 7, Weiss 2019 (the portable intracortical system behind [[5]](#ref-5)'s home sessions, cited by the target) bears on M13 and Jarosiewicz 2015 (self-calibrating typing, built on by [[11]](#ref-11)) on M03. Same-group priors: Card 2024, Wairagkar 2024, Singer-Clark 2024, Brandman 2018 (daily rapid cursor calibration); from the same trial (BrainGate2): Jarosiewicz 2016, Wilson 2023. Recall sample: 30 drawn from 190 term-search hits outside the population whose source text has an implant term (independent, home, personal, daily or long-term use and care-partner terms); 0 new studies, 1 later report of an included study (nighttime use of the Vansteensel system, 2026), merged.

**M13 implanted-bci-independent-home-use.** Inclusion rule: population above; design classified as use without researchers present, home or residence sessions run by staff, or neither term; Singer-Clark 2024 counts as staff-run, since its "independently" means self-directed computer use with no statement that researchers were absent. Slot-filled 6,075 unique studies; term search 323 unique titles. Prior with text 37: staff-run 34 (no home term 27, home 7), independent 3 (fully implanted 2), with a speech decoder 0; 7 unclassified. Known-item recall 1.0 (14 seeds). Read: [[3]](#ref-3) Results, [[6]](#ref-6) Abstract, [[4]](#ref-4) Results, [[5]](#ref-5) Methods, [[14]](#ref-14) Abstract and Results, [[2]](#ref-2) Results and Discussion, [[7]](#ref-7) Methods.

**M03 implanted-bci-cross-day-recalibration.** Inclusion rule: population above; design classified as recalibration from use data without a calibration task, one fixed decoder for weeks or months, or neither term (per-session supervised calibration or not stated). Slot-filled 1,526 unique studies; term search 323 unique titles. Prior with text 37: neither 29, from use 4, fixed 4; pointer or click decoders 21, of which 4 without a daily calibration task (2D cursor 2, click 3), 0 of them cited by the target; 7 unclassified. Boundary: an ECoG exoskeleton study that updates its decoder during free use is outside the population. Known-item recall 1.0 (14 seeds). Read: [[2]](#ref-2) Video 4 legend, [[9]](#ref-9) Abstract and Methods, [[10]](#ref-10) Introduction and Results, [[11]](#ref-11) Abstract and Introduction, [[12]](#ref-12) Abstract, [[4]](#ref-4) Results.

**M06 online-speech-decoder-architecture.** Inclusion rule: population above, online speech decoders only; design classified as recurrent, Transformer or other. Slot-filled 7,345 unique studies; term search 323 unique titles. Prior speech decoders 13: recurrent 9, Transformer 1, other 3. Known-item recall 1.0 (14 seeds). Read: [[13]](#ref-13) Methods, [[2]](#ref-2) Results.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Card, N. S., Singer-Clark, T., Peracha, H., Iacobacci, C., Hou, X., Wairagkar, M., et al. “Long-term independent use of an intracortical brain–computer interface for speech and cursor control.” *Nature Medicine*, 2026, 32(7), 2504-2510. doi:[10.1038/s41591-026-04414-6](https://doi.org/10.1038/s41591-026-04414-6). Target. Version of Record (PMC13375540); first public as bioRxiv 10.1101/2025.06.26.661591, posted 2025-07-07. [wiki: pmc-13375540-ibciterm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13375540-ibciterm/article.md) [wiki: pmc-13375540-ltbci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13375540-ltbci/article.md) [wiki: pmc-13375540-ltc-speechbci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13375540-ltc-speechbci/article.md)
2. <a id="ref-2"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An Accurate and Rapidly Calibrating Speech Neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609-618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). Prior, same group and participant; medRxiv 10.1101/2023.12.26.23300110 posted 2023-12-26. Deciding prior for M03 (speech), M06 and M12. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: pmc-11328962-rapidcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11328962-rapidcal/article.md) [wiki: doi-10.1056-NEJMoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-NEJMoa2314132/article.md) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md)
3. <a id="ref-3"></a>Vansteensel, M. J., Pels, E. G., Bleichner, M. G., Branco, M. P., Denison, T., Freudenburg, Z. V., et al. “Fully Implanted Brain–Computer Interface in a Locked-In Patient with ALS.” *New England Journal of Medicine*, 2016, 375(21), 2060-2066. doi:[10.1056/NEJMoa1608085](https://doi.org/10.1056/NEJMoa1608085). Prior; fully implanted independent home use (M13). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/fully-implanted-brain-computer-interface-in-a-locked-in-patient-with-als) [wiki: pmc-5326682-als-implant-bci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5326682-als-implant-bci/article.md)
4. <a id="ref-4"></a>Oxley, T. J., Yoo, P. E., Rind, G. S., Ronayne, S. M., Lee, C. M. S., Bird, C., et al. “Motor neuroprosthesis implanted with neurointerventional surgery improves capacity for activities of daily living tasks in severe paralysis: first in-human experience.” *Journal of NeuroInterventional Surgery*, 2021, 13(2), 102-108. doi:[10.1136/neurintsurg-2020-016862](https://doi.org/10.1136/neurintsurg-2020-016862). Prior; endovascular system used at home without expert recalibration (M03, M13). [wiki: pmc-7848062-neurointerv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7848062-neurointerv/article.md)
5. <a id="ref-5"></a>Dekleva, B. M., Weiss, J. M., Boninger, M. L., Collinger, J. L. “Generalizable cursor click decoding using grasp-related neural transients.” *Journal of Neural Engineering*, 2021, 18(4), 0460e9. doi:[10.1088/1741-2552/ac16b2](https://doi.org/10.1088/1741-2552/ac16b2). Prior; intracortical home sessions without researchers (M13). Cited by the target. [wiki: pmc-8491307-cursorclick](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8491307-cursorclick/article.md)
6. <a id="ref-6"></a>Vansteensel, M. J., Leinders, S., Branco, M. P., Crone, N. E., Denison, T., Freudenburg, Z. V., et al. “Longevity of a Brain–Computer Interface for Amyotrophic Lateral Sclerosis.” *New England Journal of Medicine*, 2024, 391(7), 619-626. doi:[10.1056/NEJMoa2314598](https://doi.org/10.1056/NEJMoa2314598). Prior; state of the art for duration of independent home use (M13). [wiki: pmc-11395392-bcilong](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11395392-bcilong/article.md)
7. <a id="ref-7"></a>Fogg, Z. M., Card, N. S., Wairagkar, M., Srinivasan, A., Singer-Clark, T., Hou, X., et al. “A generalizable speech neuroprosthesis.” *bioRxiv*, 2026. doi:[10.64898/2026.07.23.739430](https://doi.org/10.64898/2026.07.23.739430). Later work from the same group; speech decoding in a second participant, research sessions (M13). [later] [wiki: pmc-13483768-speechnp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13483768-speechnp/article.md) [wiki: doi-10.64898-2026.07.23.739430](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.64898-2026.07.23.739430/article.md)
8. <a id="ref-8"></a>Luo, S., Angrick, M., Coogan, C., Candrea, D. N., Wyse‐Sookoo, K., Shah, S., et al. “Stable Decoding from a Speech BCI Enables Control for an Individual with ALS without Recalibration for 3 Months.” *Advanced Science*, 2023, 10(35), 2304853. doi:[10.1002/advs.202304853](https://doi.org/10.1002/advs.202304853). Prior; fixed ECoG speech-command decoder (M03, M13). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/stable-decoding-from-a-speech-bci-enables-control-for-an-individual-with-als) [wiki: pmc-10724434-stablebci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10724434-stablebci/article.md)
9. <a id="ref-9"></a>Fan, C., Hahn, N., Kamdar, F., Avansino, D., Wilson, G. H., Hochberg, L., et al. “Plug-and-Play Stability for Intracortical Brain-Computer Interfaces: A One-Year Demonstration of Seamless Brain-to-Text Communication.” *Advances in Neural Information Processing Systems*, 2023, 36. arXiv:[2311.03611](https://arxiv.org/abs/2311.03611). Prior; state of the art for text-decoder recalibration from use (M03). [wiki: pmc-11086983-plugplay](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11086983-plugplay/article.md) [wiki: arxiv-2311.03611](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.03611/article.md)
10. <a id="ref-10"></a>Wilson, G. H., Willett, F. R., Stein, E. A., Kamdar, F., Avansino, D. T., Hochberg, L. R., et al. “Long-term unsupervised recalibration of cursor BCIs.” *bioRxiv*, 2023. doi:[10.1101/2023.02.03.527022](https://doi.org/10.1101/2023.02.03.527022). Prior, same trial (BrainGate2); state of the art for cursor recalibration without supervised retraining (M03). [wiki: pmc-9915729-cursorrecal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9915729-cursorrecal/article.md)
11. <a id="ref-11"></a>Jarosiewicz, B., Sarma, A. A., Saab, J., Franco, B., Cash, S. S., Eskandar, E. N., et al. “Retrospectively supervised click decoder calibration for self-calibrating point-and-click brain–computer interfaces.” *Journal of Physiology-Paris*, 2016, 110(4), 382-391. doi:[10.1016/j.jphysparis.2017.03.001](https://doi.org/10.1016/j.jphysparis.2017.03.001). Prior, same trial (BrainGate2); click and cursor decoders calibrated from free typing (M03). [wiki: pmc-5591042-clickcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5591042-clickcal/article.md)
12. <a id="ref-12"></a>Candrea, D. N., Shah, S., Luo, S., Angrick, M., Rabbani, Q., Coogan, C., et al. “A click-based electrocorticographic brain-computer interface enables long-term high-performance switch scan spelling.” *Communications Medicine*, 2024, 4(1), 207. doi:[10.1038/s43856-024-00635-3](https://doi.org/10.1038/s43856-024-00635-3). Prior; fixed click decoder for 90 days (M03); Research Square 10.21203/rs.3.rs-3158792/v1 posted 2023-09-25. [wiki: pmc-10571601-clickecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10571601-clickecog/article.md)
13. <a id="ref-13"></a>Wairagkar, M., Card, N. S., Singer-Clark, T., Hou, X., Iacobacci, C., Miller, L. M., et al. “An instantaneous voice-synthesis neuroprosthesis.” *Nature*, 2025, 644(8075), 145-152. doi:[10.1038/s41586-025-09127-3](https://doi.org/10.1038/s41586-025-09127-3). Prior, same group and participant; bioRxiv 10.1101/2024.08.14.607690 posted 2024-08-19; online Transformer decoder (M06). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-instantaneous-voice-synthesis-neuroprosthesis) [wiki: doi-10.1101-2024.08.14.607690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.08.14.607690/article.md) [wiki: pmc-11370360-instvoice](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11370360-instvoice/article.md) [wiki: pmc-12369848-voice-synth-np](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12369848-voice-synth-np/article.md) [wiki: pmc-12369848-voicesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12369848-voicesynth/article.md)
14. <a id="ref-14"></a>Singer-Clark, T., Hou, X., Card, N. S., Wairagkar, M., Iacobacci, C., Peracha, H., et al. “Speech motor cortex enables BCI cursor control and click.” *Journal of Neural Engineering*, 2025, 22(3), 036015. doi:[10.1088/1741-2552/add0e5](https://doi.org/10.1088/1741-2552/add0e5). Prior, same group and participant; bioRxiv 10.1101/2024.11.12.623096 posted 2024-11-22. [wiki: doi-10.1101-2024.11.12.623096](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.11.12.623096/article.md) [wiki: doi-10.1088-1741-2552.add0e5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552.add0e5/article.md) [wiki: pmc-11601350-spmotor](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11601350-spmotor/article.md) [wiki: pmc-12208300-cursor](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12208300-cursor/article.md) [wiki: pmc-12208300-spchcursor](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12208300-spchcursor/article.md) [wiki: pmc-12208300-vpcg-cursor](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12208300-vpcg-cursor/article.md)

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
- [`components/M03/implanted-bci-cross-day-recalibration.csv`](../../components/M03/implanted-bci-cross-day-recalibration.csv): M03 topic "implanted-bci-cross-day-recalibration", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M06/online-speech-decoder-architecture.csv`](../../components/M06/online-speech-decoder-architecture.csv): M06 topic "online-speech-decoder-architecture", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M13/implanted-bci-independent-home-use.csv`](../../components/M13/implanted-bci-independent-home-use.csv): M13 topic "implanted-bci-independent-home-use", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Cascaded decoding with the pretrained encoder is a strong standard result; the end-to-end audio-LLM path beats the prior end-to-end entry but trails RNN cascades, and the cross-species gain is small.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features (M06) and phase vocoder (M08) standard, unablated; no listener test (M12, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.
- [Do EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding](../do-eeg-foundation-models-transfer-to-speech-a-benchmark-on-overt-and-imagined-speech-decoding/) (2026). Benchmark (M03) confirms earlier reports that LaBraM gains nothing on speech EEG; decoders (M06) sit far below same-corpus results; test-subject early stopping (M12).
- [EEG-Based Imagined Speech Decoding Using a Hybrid CNN-SNN Architecture](../eeg-based-imagined-speech-decoding-using-a-hybrid-cnn-snn-architecture/) (2026). CNN-to-LIF decoder (M06) is standard: a 2024 SNN-CNN inner-speech decoder precedes it; 80.13% on the validation subset is not comparable with the 82.6% competition test score (M12); no SNN ablation.
- [iPhoneme: Brain-to-Text Communication for ALS Using ConformerXL Decoding](../iphoneme-brain-to-text-communication-for-als-using-conformerxl-decoding/) (2026). Behind: 26.61% WER is four times the 6.67% holdout baseline on the same recordings; the T15 best-result claim fails, the scoring split is unnamed and the gaze interface is untested.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
