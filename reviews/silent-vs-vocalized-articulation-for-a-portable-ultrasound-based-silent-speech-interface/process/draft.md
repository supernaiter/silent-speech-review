# Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface

Florescu, V.-M., Crevier-Buchman, L., Denby, B., Hueber, T., Colazo-Simon, A., Pillot-Loiseau, C., Roussel, P., Gendrot, C., Quattrocchi, S. · Interspeech 2010 · 2010 · [doi:10.21437/Interspeech.2010-195](https://doi.org/10.21437/Interspeech.2010-195)

## Verdict

The paper [[1]](#ref-1) changes the use-time condition (M04), crossing vocalized and silent articulation between tests and DTW references, and the mounting (M05), a helmet against a fixed rig. M04 is standard: the crossed design with matched silent training ran on surface EMG in 2005 [[2]](#ref-2), and all 3 earlier overt-to-silent studies are EMG and uncited (Appendix); this is the first imaging instance. The cross-mode loss is real, but its size is confounded with recording block and an unstated PCA basis, the fixed rig loses 47.2 points where the helmet loses 29.6 (inference; Table 2), and "significantly" rests on no test (Sec. 5). M05 is standard: none of the 7 earlier ultrasound decoders used a helmet (Appendix), but "can be used instead" (Sec. 6) rests on overlapping intervals from four speakers and cross scores about 12 points apart (inference; Table 2). Calling vocalized data unusable "directly" (Sec. 5) outruns a test without practice: the group later reached 100% on silent digits with vocalized templates after practice [[3]](#ref-3).

## Against the field, component by component

### M04 Use-time action: silent tests against vocalized and silent references

**Usual approach:** before 2010-03, 3 studies applied overt-trained decoders to silent data, all surface EMG (confirmed; Appendix): crossed word recognition with training in each manner [[2]](#ref-2), EMG-to-speech [[4]](#ref-4), and silent-specific models against cross-modal testing [[5]](#ref-5). The paper repeats the 2005 design on ultrasound and lip video citing only Hueber's thesis (Sec. 5).

**State of the art:** in 2021, speaker-dependent ultrasound plus lip video with modal-only training: 38.42% silent against 29.59% modal WER on matched sentences (fMLLR, bigram LM) [[6]](#ref-6) [later], an error ratio of 1.30 (inference); multi-speaker in 2023, 47.15% against 26.87% [[7]](#ref-7) [later]. Here the ratio is 2.2 on the helmet, 3.5 fixed (inference; Table 2); isolated-word DTW and LM-decoded sentences do not rank.

Silent references lift the helmet score from 45.7% to 64.5% against 75.3% vocalized (Table 2), recovering 64% of the loss, and 67% on the fixed rig (inference). In EMG, matched training recovered nearly all of it (98.1% audible, 73.8% cross, 96.8% non-audible; Table 5 of [[2]](#ref-2)); silent-specific models cut WER from 62.13% to 54.36% [[5]](#ref-5). Silent-to-silent stays below vocalized-to-vocalized on both rigs (Table 2), a gap the 2005 study tied to speaker practice [[2]](#ref-2) and this paper defers to future work (Sec. 6). Verdict: standard.

### M05 Sensors: helmet against table-fixed mounting

**Usual approach:** all 7 ultrasound decoders before 2010-03 held head and probe in the HATS head-and-transducer support (confirmed; Appendix), all from this group [[8]](#ref-8), [[9]](#ref-9), which had listed a helmet as an option [[10]](#ref-10); the paper is the first decoder tested on one (Appendix).

**State of the art:** helmets became the default; each TaL participant wore the UltraFit stabilising helmet (2021) [[11]](#ref-11) [later], and in 2011 the group's lightweight helmet reached 94% word accuracy on silent dialing commands, one speaker, task grammar [[3]](#ref-3) [later].

Parity rests on overlapping intervals, untested. The rigs differ where M04 lies: cross scores are 42.2% and 45.7% on the helmet against 30.5% and 33.8% fixed (Table 2); part of the cross-mode loss is a mounting effect (inference). The authors concede it is too heavy for long sessions (Sec. 2.2). Verdict: standard; new for ultrasound decoders, parity not shown.

### M12 Evaluation: per-speaker jackknife with intervals

**Usual approach:** the 4 earlier ultrasound recognizers each modelled one speaker and tested vocalized speech only (confirmed; Appendix); EMG had silent tests per speaker in 2005 [[2]](#ref-2).

**State of the art:** in 2021, the same sentences read silently and audibly as matched test sets [[6]](#ref-6) [later].

Intervals use n recordings (Eq. 4), treating one speaker's lists as independent and understating between-speaker spread (inference). Chance, 2% (inference), is not stated. The fusion weight was tuned on one unnamed speaker (Sec. 4.2.1), not excluded from the means. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Vocalized and silent 50-word readings, 3 each per rig | Read prompts in the target mode | – | standard |
| M02 Training-only supervision | Template word labels only | None | – | not applicable |
| M03 Training and adaptation | Speaker-dependent; fusion weight tuned on one speaker | Per-speaker training | – | standard |
| M04 Use-time action | Crossed vocalized/silent tests and references | Overt-trained decoder tested on silent data; crossed design (confirmed 1) | 38.42% silent vs 29.59% modal WER, 2021 [[6]](#ref-6) [later] | standard |
| M05 Sensors | Ultrasound and lip video; helmet vs fixed rig | HATS head-and-transducer support (confirmed 7) | 94% silent dialing, one speaker, 2011 [[3]](#ref-3) [later] | standard |
| M06 Processing and decoding | EigenTongues/EigenLips, DTW, 70/30 fusion | PCA image features | – | standard |
| M07 Lexicon and LM | Closed 50-word dictionary | Closed vocabulary | – | standard |
| M08 Output | Word label | Text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | 50-word list covering French phonemes | Prompt text | – | standard |
| M12 Evaluation | Jackknife, 4 speakers, 95% intervals, no test | One speaker, vocalized test only (confirmed 4) | Matched silent and modal sentences, 2021 [[6]](#ref-6) [later] | standard |
| M13 Device and cost | Laboratory rigs; heavy helmet | Laboratory setup | – | not applicable |

## Where the claims outrun the evidence

- Mode is confounded with recording block: matched tests use the other 2 same-mode repetitions, cross tests the 3 of the other mode (Sec. 4.2.2), with order and sessions not given (Sec. 3); the 2005 EMG study recorded both manners in one session with unchanged electrodes [[2]](#ref-2).
- The PCA basis comes from 5,500 training frames of an unstated mode (Sec. 4.1); a vocalized basis encodes silent frames worse (inference).
- The 2-against-3 reference count favours cross scores, so the recovery by silent training is understated, not inflated (Sec. 4.2.2; inference).
- "Significantly" (Sec. 5) carries no test.

## What the field needs next

- M04: interleaved vocalized and silent blocks in one session, with same-mode cross-block controls.
- M04: vocalized-to-silent adaptation (Sec. 6) against silent-only training at equal data.
- M05: an equivalence test of helmet against fixed rig, more speakers.
- M12: speaker-level intervals, a significance test, the chance level.

## Questions for the authors

- In what order and sessions were the repetitions recorded; was the probe refitted between modes?
- Which mode's frames formed the PCA basis in cross tests?
- Which speaker tuned the fusion weight, and is that speaker in the means?
- What are the per-speaker scores?

## Appendix: literature search

**Setting.** M04 uses the published overt-to-silent population across all signals. M05 and M12 use ultrasound tongue-imaging speech decoders, with or without lip video. Target first public 2010-09 (Interspeech, 26–30 September 2010): prior before 2010-03, [concurrent] 2010-03 to 2011-03, [later] after. Versions merged by title.

**M04 overt-to-silent-transfer** (published table, reused). Inclusion rule: published rule, unchanged; decoders trained only on overt speech and applied to silent, mouthed, inner or imagined speech without retraining, any signal; versions once. Counts: slot-filled 5,595 unique studies; term search 33 unique studies; confirmed 23 across all years. At the target time 3 prior, all surface EMG [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5), none cited by the target; crossed design with matched silent training 1 of 3; silent-trained comparison 2 of 3; imaging sensors 0 of 3; [concurrent] 1 (Wand et al., BIOSIGNALS 2011, EMG). Same-group earlier: a preliminary result in Hueber's 2009 thesis, cited by the target. Later ultrasound studies include [[3]](#ref-3), [[6]](#ref-6) and [[7]](#ref-7). Known-item recall 1.0 (published). Read in full: [[2]](#ref-2), [[5]](#ref-5), [[4]](#ref-4), [[6]](#ref-6), [[7]](#ref-7), [[3]](#ref-3).

**M05 ultrasound-probe-head-stabilization** (new topic). Inclusion rule: ultrasound tongue-imaging speech decoders (recognition, speech-unit classification or synthesis, with or without lip video), classified by head and probe holding: head-and-transducer support, stabilization helmet or headset, hand-held probe, or head-motion tracking; phonetics, tongue modelling, contour tracking, biofeedback, clinical classification, corpora without a decoder and reviews excluded; versions merged by title. Counts: slot-filled 7,329 unique studies; term search 94 unique studies, 58 included. Prior 7 unique, all from the Hueber and Denby group, head-and-transducer support 7 of 7, helmet 0 of 7; [concurrent] 0; the target first with a helmet. Helmet or headset terms appear in 38 of the 94 term-search studies across all years (mention count). Known-item recall 1.0 (4 seeds). Read in full: [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), [[3]](#ref-3), [[11]](#ref-11).

**M12 ultrasound-recognition-test-condition** (published table, reused). Inclusion rule: published rule, unchanged; ultrasound tongue recognizers with a scored text output, classified by test articulation, speakers per model and image features; counted at the target time. Counts: slot-filled 6,960 unique studies; term search 38 unique studies. Prior 4 unique (Hueber et al. 2007, 2008, 2009; Speech Communication, online 2009-11): one speaker per model 4 of 4, vocalized test only 4 of 4; [concurrent] 0. Known-item recall 0.75 (published). Read in full: [[8]](#ref-8), [[6]](#ref-6).

## References

Numbered by first citation. BibTeX in the same order and keys: [silent-vs-vocalized-articulation-for-a-portable-ultrasound-based-silent-speech-interface.bib](silent-vs-vocalized-articulation-for-a-portable-ultrasound-based-silent-speech-interface.bib).

1. <a id="ref-1"></a>Florescu, V., Crevier-Buchman, L., Denby, B., Hueber, T., Colazo-Simon, A., Pillot-Loiseau, C., et al. “Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface.” *Proc. Interspeech 2010*, 2010, 450–453. doi:[10.21437/Interspeech.2010-195](https://doi.org/10.21437/Interspeech.2010-195). Target. [wiki: isca-florescu10-silentvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10-silentvocal/article.md) [wiki: isca-florescu10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10/article.md) [wiki: isca-florescu10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10_interspeech/article.md)
2. <a id="ref-2"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005, 331–336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
3. <a id="ref-3"></a>Denby, B., Cai, J., Hueber, T., Roussel, P., Dreyfus, G., Crevier-Buchman, L., et al. “Towards a Practical Silent Speech Interface Based on Vocal Tract Imaging.” *Proc. 9th International Seminar on Speech Production (ISSP 2011), Montreal*, 2011, 89–94. <https://www.gipsa-lab.grenoble-inp.fr/~thomas.hueber/mes_documents/Denby_et_al_ISSP_2011_Montreal.pdf> [later] [wiki: issp2011-denby-portable-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/issp2011-denby-portable-ssi/article.md)
4. <a id="ref-4"></a>Toth, A. R., Wand, M., Schultz, T. “Synthesizing Speech from Electromyography using Voice Transformation Techniques.” *Proc. Interspeech 2009*, 2009, 652–655. doi:[10.21437/Interspeech.2009-229](https://doi.org/10.21437/Interspeech.2009-229). [wiki: isca-toth09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth09_interspeech/article.md)
5. <a id="ref-5"></a>Janke, M., Wand, M., Schultz, T. “A Spectral Mapping Method for EMG-based Recognition of Silent Speech.” *Proc. 1st International Workshop on Bio-inspired Human-Machine Interfaces and Healthcare Applications (B-Interface 2010)*, 2010, 22–31. doi:[10.5220/0002814100220031](https://doi.org/10.5220/0002814100220031). [wiki: doi-10.5220-0002814100220031](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0002814100220031/article.md)
6. <a id="ref-6"></a>Ribeiro, M. S., Eshky, A., Richmond, K., Renals, S. “Silent versus Modal Multi-Speaker Speech Recognition from Ultrasound and Video.” *Proc. Interspeech 2021*, 2021. doi:[10.21437/Interspeech.2021-23](https://doi.org/10.21437/Interspeech.2021-23). arXiv:[2103.00333](https://arxiv.org/abs/2103.00333). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-versus-modal-multi-speaker-speech-recognition-from-ultrasound-and-video) [wiki: arxiv-2103.00333](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2103.00333/article.md) [wiki: doi-10.21437-interspeech.2021-23](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2021-23/article.md) [wiki: isca-ribeiro21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ribeiro21_interspeech/article.md) [wiki: isca-ribeiro21-silentus](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ribeiro21-silentus/article.md)
7. <a id="ref-7"></a>Beeson, R., Richmond, K. “Silent Speech Recognition with Articulator Positions Estimated from Tongue Ultrasound and Lip Video.” *Proc. Interspeech 2023*, 2023, 1149–1153. doi:[10.21437/Interspeech.2023-1966](https://doi.org/10.21437/Interspeech.2023-1966). [later] [wiki: isca-beeson23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-beeson23_interspeech/article.md) [wiki: isca-beeson23-articssr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-beeson23-articssr/article.md) [wiki: doi-10.21437-interspeech.2023-1966](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2023-1966/article.md)
8. <a id="ref-8"></a>Hueber, T., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface.” *Proc. Interspeech 2009*, 2009, 640–643. doi:[10.21437/Interspeech.2009-226](https://doi.org/10.21437/Interspeech.2009-226). [wiki: isca-hueber09_cdms](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber09_cdms/article.md) [wiki: isca-hueber09-visuophon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber09-visuophon/article.md) [wiki: isca-hueber09_mshmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber09_mshmm/article.md) [wiki: isca-hueber09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber09_interspeech/article.md)
9. <a id="ref-9"></a>Hueber, T., Benaroya, E., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Development of a silent speech interface driven by ultrasound and optical images of the tongue and lips.” *Speech Communication*, 2010, 52(4), 288–300. doi:[10.1016/j.specom.2009.11.004](https://doi.org/10.1016/j.specom.2009.11.004). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/development-of-a-silent-speech-interface-driven-by-ultrasound-and-optical-images-of-the-tongue-and-l) [wiki: doi-10.1016-j.specom.2009.11.004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.11.004/article.md)
10. <a id="ref-10"></a>Hueber, T., Chollet, G., Denby, B., Stone, M. “Acquisition of Ultrasound, Video and Acoustic Speech Data for a Silent-Speech Interface Application.” *Proc. 8th International Seminar on Speech Production (ISSP 2008), Strasbourg*, 2008, 365–369. <http://issp2008.loria.fr/Proceedings/PDF/issp2008-85.pdf> [wiki: conf-issp2008-hueber-acquisition](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/conf-issp2008-hueber-acquisition/article.md)
11. <a id="ref-11"></a>Ribeiro, M. S., Sanger, J., Zhang, J., Eshky, A., Wrench, A., Richmond, K., et al. “TaL: A Synchronised Multi-Speaker Corpus of Ultrasound Tongue Imaging, Audio, and Lip Videos.” *IEEE Spoken Language Technology Workshop (SLT 2021)*, 2021. doi:[10.1109/SLT48900.2021.9383619](https://doi.org/10.1109/SLT48900.2021.9383619). arXiv:[2011.09804](https://arxiv.org/abs/2011.09804). [later] [wiki: arxiv-2011.09804](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.09804/article.md) [wiki: doi-10.1109-slt48900.2021.9383619](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-slt48900.2021.9383619/article.md)
