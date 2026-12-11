# Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface

Florescu, V.-M., Crevier-Buchman, L., Denby, B., Hueber, T., Colazo-Simon, A., Pillot-Loiseau, C., Roussel, P., Gendrot, C., Quattrocchi, S. · Interspeech 2010 · 2010 · [doi:10.21437/Interspeech.2010-195](https://doi.org/10.21437/Interspeech.2010-195)


**Section:** [Ultrasound & tongue imaging](../../README.md#ultrasound--tongue-imaging)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Vocalized and silent 50-word readings, 3 each per rig | Read prompts in the target mode |  | ● Standard (–) |
| M02 Teacher signal | Template word labels only | None |  | – Not applicable (–) |
| M03 Train / calibrate | Speaker-dependent; fusion weight tuned on one speaker | Per-speaker training |  | ● Standard (–) |
| M04 Use-time act | Crossed vocalized/silent tests and references | Overt-trained decoder tested on silent data | 3 of 3 | ● Standard (–) |
| M05 Sensing | Ultrasound and lip video; helmet vs fixed rig | HATS head-and-transducer support | 7 of 7 | ● Standard (–) |
| M06 Decoding | EigenTongues/EigenLips, DTW, 70/30 fusion | PCA image features |  | ● Standard (–) |
| M07 Runtime aids | Closed 50-word dictionary | Closed vocabulary |  | ● Standard (–) |
| M08 Output | Word label | Text |  | ● Standard (–) |
| M09 Confirmation | None | None |  | – Not applicable (–) |
| M10 Correction | None | None |  | – Not applicable (–) |
| M11 Eval reference | 50-entry list, 'en' twice (49 words) | Prompt text |  | ● Standard (–) |
| M12 Evaluation | Jackknife, 4 speakers, 95% intervals, no test | One speaker per model, vocalized test only | 4 of 4 | ● Standard (–) |
| M13 Hardware & limits | Laboratory rigs; heavy helmet | Laboratory setup |  | ✕ Not reported (Helmet mass not given (Sec. 2.2)) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the use-time condition (M04), crossing vocalized and silent articulation between tests and DTW references, and the mounting (M05), a helmet against a fixed rig. M04 is standard: the crossed design with matched silent training ran on surface EMG in 2005 [[2]](#ref-2), all 3 earlier overt-to-silent studies are EMG and uncited (Appendix), and the ultrasound result first appears in Hueber's 2009 thesis, the paper's reference 4 (Sec. 5). The loss's size is confounded with recording block and an unstated PCA basis: the fixed rig loses 47.2 points (58% relative), the helmet 29.6 (39%; Table 2)<!--calc-->, and "significantly" rests on no test (Sec. 5). M05 is standard: the helmet comes from phonetics, and parity rests on overlapping intervals from four speakers with no equivalence test (Sec. 6). Ruling out vocalized data "directly" outruns a test without practice, as Sec. 6 concedes; the group's [later] one-speaker demonstrator reached 100% on 10 silent digits with vocalized templates [[3]](#ref-3).

## Against the field, component by component

### M04 Use-time action: silent tests against vocalized and silent references

**Usual approach:** before 2010-03, 3 studies applied overt-trained decoders to silent data, all surface EMG (confirmed; Appendix): crossed tests [[2]](#ref-2), EMG-to-speech [[4]](#ref-4), silent-trained models [[5]](#ref-5). The paper repeats the 2005 design on ultrasound and lips.

**State of the art:** in 2021, ultrasound plus lips, modal-only training, one speaker, matched sentences: 38.42% silent against 29.59% modal WER (fMLLR, bigram LM) [[6]](#ref-6) [later], ratio 1.30<!--calc-->; multi-speaker in 2023, 47.15% against 26.87% (ratio 1.75, LM weight chosen per condition)<!--calc--> [[7]](#ref-7) [later]. Here the silent-test error ratio is 2.2 on the helmet, 3.5 fixed (<!--calc-->Table 2); DTW words and LM-decoded sentences do not rank.

Silent references lift the helmet score from 45.7% to 64.5% against 75.3% vocalized (Table 2), recovering 64% of the loss, 67% fixed<!--calc-->. In EMG (10 digits, 40 exemplars per word), matched training recovered nearly all of it (98.1% audible, 73.8% cross, 96.8% non-audible; Table 5 of [[2]](#ref-2)); silent-trained models cut WER from 62.13% to 54.36% (sentences, trigram LM) [[5]](#ref-5). The starting points differ, so the recoveries do not rank. Verdict: standard.

### M05 Sensors: helmet against table-fixed mounting

**Usual approach:** all 7 ultrasound decoders before 2010-03 used the HATS head-and-transducer support (confirmed; Appendix), all from this group [[8]](#ref-8), [[9]](#ref-9); the paper cites other holding systems, references 5 and 6 (Sec. 2).

**State of the art:** TaL speakers wore the UltraFit helmet [[10]](#ref-10) [later]; on TaL, 38.42% silent WER, one speaker (2021) [[6]](#ref-6) [later]. In 2011 the group's lighter helmet gave 94% on silent-trained dialing, one speaker, task grammar [[3]](#ref-3) [later].

Cross scores differ by about 12 points (<!--calc-->Table 2) with overlapping intervals and an opposite 5.7-point vocalized gap<!--calc-->, so neither parity nor a mounting effect is shown; the fixed rig leaves the head free (Sec. 2.1), unlike HATS. The authors concede the helmet is too heavy for long sessions (Sec. 2.2). Verdict: standard: the helmet came from phonetics (the paper's reference 7, Wrench et al. 2007) and the group had listed it [[11]](#ref-11); new among decoders (Appendix), compared without an equivalence protocol.

### M12 Evaluation: per-speaker jackknife with intervals

**Usual approach:** the 4 earlier ultrasound recognizers used one speaker per model and vocalized tests only (confirmed; Appendix); EMG had silent tests per speaker in 2005 [[2]](#ref-2).

**State of the art:** in 2021, the same sentences read silently and audibly as matched test sets [[6]](#ref-6) [later].

Intervals use n recordings (Eq. 4), treating one speaker's lists as independent<!--calc-->. Chance, about 2%<!--calc-->, is not stated. The fusion weight was tuned on one unnamed speaker (Sec. 4.2.1). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Vocalized and silent 50-word readings, 3 each per rig | Read prompts in the target mode | – | standard |
| M02 Training-only supervision | Template word labels only | None | – | not applicable |
| M03 Training and adaptation | Speaker-dependent; fusion weight tuned on one speaker | Per-speaker training | – | standard |
| M04 Use-time action | Crossed vocalized/silent tests and references | Overt-trained decoder tested on silent data (confirmed 3) | 38.42% silent vs 29.59% modal WER, 2021 [[6]](#ref-6) [later] | standard |
| M05 Sensors | Ultrasound and lip video; helmet vs fixed rig | HATS head-and-transducer support (confirmed 7) | 38.42% silent WER on TaL (UltraFit helmet), one speaker, 2021 [[6]](#ref-6) [later] | standard |
| M06 Processing and decoding | EigenTongues/EigenLips, DTW, 70/30 fusion | PCA image features | – | standard |
| M07 Lexicon and LM | Closed 50-word dictionary | Closed vocabulary | – | standard |
| M08 Output | Word label | Text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | 50-entry list, 'en' twice (49 words) | Prompt text | – | standard |
| M12 Evaluation | Jackknife, 4 speakers, 95% intervals, no test | One speaker per model, vocalized test only (confirmed 4) | Matched silent and modal sentences, 2021 [[6]](#ref-6) [later] | standard |
| M13 Device and cost | Laboratory rigs; heavy helmet | Laboratory setup | – | not reported |

## Where the claims outrun the evidence

- Mode is confounded with recording block: matched tests use the other 2 same-mode repetitions, cross tests the 3 of the other mode (Sec. 4.2.2), with order and sessions not given (Sec. 3); the 2005 EMG study shares the confound, pairs recorded in series [[2]](#ref-2).
- The PCA basis comes from training frames of an unstated mode (Sec. 4.1).
- Cross tests get 3 references against 2 (Sec. 4.2.2), so the reported cross-mode loss is a lower bound<!--calc-->.
- "Significantly" (Sec. 5) carries no test.

## What the field needs next

- M04: interleaved vocalized and silent blocks, with same-mode cross-block controls.
- M04: vocalized-to-silent adaptation (Sec. 6) against silent-only training.
- M05: an equivalence test of helmet against fixed rig, more speakers.
- M12: speaker-level intervals, a significance test, the chance level.

## Questions for the authors

- In what order and sessions were the repetitions recorded?
- Which mode's frames formed the PCA basis, and what are the per-speaker scores?
- Which speaker tuned the fusion weight?
- Table 1 lists "en" twice; were the two scored as one class?

## Appendix: literature search

**Setting.** M04 uses the published overt-to-silent population across all signals. M05 and M12 use ultrasound tongue-imaging speech decoders, with or without lip video. Target first public 2010-09 (Interspeech, 26–30 September 2010): prior before 2010-03, [concurrent] 2010-03 to 2011-03, [later] after. Versions merged by title.

**M04 overt-to-silent-transfer** (published table, reused). Inclusion rule: published rule, unchanged; decoders trained only on overt speech and applied to silent, mouthed, inner or imagined speech without retraining, any signal; versions once. Counts: slot-filled 5,595 unique studies; keyword matches 33 unique studies; confirmed 23 across all years. At the target time 3 prior, all surface EMG [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5), none cited by the target; crossed design with matched silent training 1 of 3; silent-trained comparison 2 of 3; imaging sensors 0 of 3; [concurrent] 1 (Wand et al., BIOSIGNALS 2011, EMG). Same-group earlier: a preliminary ultrasound result in Hueber's 2009 thesis, the target's reference 4, counted from the target's account (Sec. 5). Later ultrasound studies include [[3]](#ref-3), [[6]](#ref-6) and [[7]](#ref-7). Known-item recall 1.0 (published). Read in full: [[2]](#ref-2), [[5]](#ref-5), [[4]](#ref-4), [[6]](#ref-6), [[7]](#ref-7), [[3]](#ref-3).

**M05 ultrasound-probe-head-stabilization** (new topic). Inclusion rule: ultrasound tongue-imaging speech decoders (recognition, speech-unit classification or synthesis, with or without lip video), classified by head and probe holding: head-and-transducer support, stabilization helmet or headset, hand-held probe, or head-motion tracking; phonetics, tongue modelling, contour tracking, biofeedback, clinical classification, corpora without a decoder and reviews excluded; versions merged by title; boundary: ultrasound decoders, because probe holding is specific to ultrasound. Holding methods in the target's references: HATS, HOCUS tracking (reference 6) and the helmet of Wrench et al. 2007 (reference 7), counted from the target's account. Counts: slot-filled 7,329 unique studies; keyword matches 94 unique studies, 58 included. Prior 7 unique, all from the Hueber and Denby group, head-and-transducer support 7 of 7, helmet 0 of 7; [concurrent] 0; the target first with a helmet. Helmet or headset is mentioned in 38 of the 94 across all years (mention count). Known-item recall 1.0 (4 seeds). Read in full: [[8]](#ref-8), [[9]](#ref-9), [[11]](#ref-11), [[3]](#ref-3), [[10]](#ref-10).

**M12 ultrasound-recognition-test-condition** (published table, reused). Inclusion rule: published rule, unchanged; ultrasound tongue recognizers with a scored text output, classified by test articulation, speakers per model and image features; counted at the target time. Counts: slot-filled 6,960 unique studies; keyword matches 38 unique studies. Prior 4 unique (Hueber et al. 2007, 2008, 2009; Speech Communication, online 2009-11): one speaker per model 4 of 4 (two speakers studied in the Speech Communication paper), vocalized test only 4 of 4; [concurrent] 0. Known-item recall 0.75 (published). Read in full: [[8]](#ref-8), [[6]](#ref-6).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Florescu, V., Crevier-Buchman, L., Denby, B., Hueber, T., Colazo-Simon, A., Pillot-Loiseau, C., et al. “Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface.” *Proc. Interspeech 2010*, 2010, 450–453. doi:[10.21437/Interspeech.2010-195](https://doi.org/10.21437/Interspeech.2010-195). Target. [wiki: isca-florescu10-silentvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10-silentvocal/article.md) [wiki: isca-florescu10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10/article.md) [wiki: isca-florescu10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10_interspeech/article.md)
2. <a id="ref-2"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005, 331–336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
3. <a id="ref-3"></a>Denby, B., Cai, J., Hueber, T., Roussel, P., Dreyfus, G., Crevier-Buchman, L., et al. “Towards a Practical Silent Speech Interface Based on Vocal Tract Imaging.” *Proc. 9th International Seminar on Speech Production (ISSP 2011), Montreal*, 2011, 89–94. <https://www.gipsa-lab.grenoble-inp.fr/~thomas.hueber/mes_documents/Denby_et_al_ISSP_2011_Montreal.pdf> [later] [wiki: issp2011-denby-portable-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/issp2011-denby-portable-ssi/article.md)
4. <a id="ref-4"></a>Toth, A. R., Wand, M., Schultz, T. “Synthesizing Speech from Electromyography using Voice Transformation Techniques.” *Proc. Interspeech 2009*, 2009, 652–655. doi:[10.21437/Interspeech.2009-229](https://doi.org/10.21437/Interspeech.2009-229). [wiki: isca-toth09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth09_interspeech/article.md)
5. <a id="ref-5"></a>Janke, M., Wand, M., Schultz, T. “A Spectral Mapping Method for EMG-based Recognition of Silent Speech.” *Proc. 1st International Workshop on Bio-inspired Human-Machine Interfaces and Healthcare Applications (B-Interface 2010)*, 2010, 22–31. doi:[10.5220/0002814100220031](https://doi.org/10.5220/0002814100220031). [wiki: doi-10.5220-0002814100220031](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0002814100220031/article.md)
6. <a id="ref-6"></a>Ribeiro, M. S., Eshky, A., Richmond, K., Renals, S. “Silent versus Modal Multi-Speaker Speech Recognition from Ultrasound and Video.” *Proc. Interspeech 2021*, 2021. doi:[10.21437/Interspeech.2021-23](https://doi.org/10.21437/Interspeech.2021-23). arXiv:[2103.00333](https://arxiv.org/abs/2103.00333). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-versus-modal-multi-speaker-speech-recognition-from-ultrasound-and-video) [wiki: arxiv-2103.00333](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2103.00333/article.md) [wiki: doi-10.21437-interspeech.2021-23](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2021-23/article.md) [wiki: isca-ribeiro21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ribeiro21_interspeech/article.md) [wiki: isca-ribeiro21-silentus](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ribeiro21-silentus/article.md)
7. <a id="ref-7"></a>Beeson, R., Richmond, K. “Silent Speech Recognition with Articulator Positions Estimated from Tongue Ultrasound and Lip Video.” *Proc. Interspeech 2023*, 2023, 1149–1153. doi:[10.21437/Interspeech.2023-1966](https://doi.org/10.21437/Interspeech.2023-1966). [later] [wiki: isca-beeson23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-beeson23_interspeech/article.md) [wiki: isca-beeson23-articssr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-beeson23-articssr/article.md) [wiki: doi-10.21437-interspeech.2023-1966](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2023-1966/article.md)
8. <a id="ref-8"></a>Hueber, T., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface.” *Proc. Interspeech 2009*, 2009, 640–643. doi:[10.21437/Interspeech.2009-226](https://doi.org/10.21437/Interspeech.2009-226). [wiki: isca-hueber09_cdms](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber09_cdms/article.md) [wiki: isca-hueber09-visuophon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber09-visuophon/article.md) [wiki: isca-hueber09_mshmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber09_mshmm/article.md) [wiki: isca-hueber09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber09_interspeech/article.md)
9. <a id="ref-9"></a>Hueber, T., Benaroya, E., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Development of a silent speech interface driven by ultrasound and optical images of the tongue and lips.” *Speech Communication*, 2010, 52(4), 288–300. doi:[10.1016/j.specom.2009.11.004](https://doi.org/10.1016/j.specom.2009.11.004). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/development-of-a-silent-speech-interface-driven-by-ultrasound-and-optical-images-of-the-tongue-and-l) [wiki: doi-10.1016-j.specom.2009.11.004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.11.004/article.md)
10. <a id="ref-10"></a>Ribeiro, M. S., Sanger, J., Zhang, J., Eshky, A., Wrench, A., Richmond, K., et al. “TaL: A Synchronised Multi-Speaker Corpus of Ultrasound Tongue Imaging, Audio, and Lip Videos.” *IEEE Spoken Language Technology Workshop (SLT 2021)*, 2021. doi:[10.1109/SLT48900.2021.9383619](https://doi.org/10.1109/SLT48900.2021.9383619). arXiv:[2011.09804](https://arxiv.org/abs/2011.09804). [later] [wiki: arxiv-2011.09804](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.09804/article.md) [wiki: doi-10.1109-slt48900.2021.9383619](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-slt48900.2021.9383619/article.md)
11. <a id="ref-11"></a>Hueber, T., Chollet, G., Denby, B., Stone, M. “Acquisition of Ultrasound, Video and Acoustic Speech Data for a Silent-Speech Interface Application.” *Proc. 8th International Seminar on Speech Production (ISSP 2008), Strasbourg*, 2008, 365–369. <http://issp2008.loria.fr/Proceedings/PDF/issp2008-85.pdf> [wiki: conf-issp2008-hueber-acquisition](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/conf-issp2008-hueber-acquisition/article.md)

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
- [`components/M04/overt-to-silent-transfer.csv`](../../components/M04/overt-to-silent-transfer.csv): M04 topic "overt-to-silent-transfer", every candidate paper with its decision (5595 slot-filled, 33 pattern match, usual design in 23, 104 read in full)
- [`components/M05/ultrasound-probe-head-stabilization.csv`](../../components/M05/ultrasound-probe-head-stabilization.csv): M05 topic "ultrasound-probe-head-stabilization", every candidate paper with its decision (7329 slot-filled, 94 pattern match, usual design in 7, 6 read in full)
- [`components/M12/ultrasound-recognition-test-condition.csv`](../../components/M12/ultrasound-recognition-test-condition.csv): M12 topic "ultrasound-recognition-test-condition", every candidate paper with its decision (6960 slot-filled, 38 pattern match, usual design in 7, 8 read in full)


## More reviews in Ultrasound & tongue imaging

- [Development of a Silent Speech Interface Driven by Ultrasound and Optical Images of the Tongue and Lips](../development-of-a-silent-speech-interface-driven-by-ultrasound-and-optical-images-of-the-tongue-and-l/) (2010). HMM phone recognizer standard; recognition-then-unit-selection output departs from frame-wise mapping, incl. the group's 2007 one, but is tested only on oracle phones.
- [Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface Employing a Language Model](../recognition-and-real-time-performances-of-a-lightweight-ultrasound-based-silent-speech-interface/) (2011). First silent-speech recognizer with a 5,000-word vocabulary: 17.4% WER on later rescoring; earlier silent work stopped at 108 words; now 6.17%. 'Accuracy' ignores insertions; only decoding is timed.
- [Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface](../statistical-mapping-between-articulatory-and-acoustic-data-for-an-ultrasound-based-silent-speech-int/) (2011). Decoding standard: borrowed GMM and recognition-then-synthesis HMM, ranked against a GMM without output trajectories; output standard: image-based voicing at 0.82, below 2018; no listener score.
- [Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface](../visuo-phonetic-decoding-using-multi-stream-and-context-dependent-models-for-an-ultrasound-based-sile/) (2009). Standard transfer of tied triphones (prior on articulatory data) and AVSR multi-stream HMMs to ultrasound-plus-lip decoding; baseline below the group's 2008 result; no single-stream test.
- [Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface](../continuous-articulatory-to-acoustic-mapping-using-phone-based-trajectory-hmm-for-a-silent-speech-int/) (2012). Level with the group's 2011 result on the same corpus (5.60 vs 5.6 dB); the new mapping beats a re-run of the older method by about 0.3 dB, but no more after decoding errors than with correct phones.
- [Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips](../continuous-speech-phone-recognition-from-ultrasound-and-optical-images-of-the-tongue-and-lips/) (2007). First phone recognizer driven by ultrasound tongue images: 54.5% for one speaker, below earlier coil-and-palate recognizers; the figure relies on a word list that includes the test words.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
