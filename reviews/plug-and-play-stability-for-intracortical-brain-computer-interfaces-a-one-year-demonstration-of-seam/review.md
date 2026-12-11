# Plug-and-Play Stability for Intracortical Brain-Computer Interfaces: A One-Year Demonstration of Seamless Brain-to-Text Communication

Fan C, Hahn N, Kamdar F, Avansino D, Wilson GH, Hochberg L, Shenoy KV, Henderson JM, Willett FR. NeurIPS 2023 (first public November 2023). [doi:10.52202/075280-1831](https://doi.org/10.52202/075280-1831) [arXiv:2311.03611](https://arxiv.org/abs/2311.03611)

## Verdict

At first public this was the first decoder mapping neural activity directly to text that was recalibrated online from its own output beyond a month (Appendix): 6.16% WER over 403 days against 26.51% for the frozen seed in the same sessions [[1]](#ref-1). Earlier systems without a calibration task were selectors: a cursor for one month [[2]](#ref-2), a fixed cursor decoder for months [[3]](#ref-3), plug-and-play ECoG cursor control [[4]](#ref-4) and a fixed-setting ECoG speller at two letters per minute [[5]](#ref-5); the direct-text precedent was offline (0.84% character error with a language model, sessions at most 7 days apart [[6]](#ref-6)). Today no later online text decoder drops the calibration task: the [concurrent] speech system at 2.5% WER still uses Copy Task calibration alongside confirmed-sentence fine-tuning [[7]](#ref-7). Recalibration (M03) is therefore ahead as a first demonstration, though its 6.16% sits above the 3.4% the predecessor reached with daily supervised recalibration and an offline language model [[6]](#ref-6). The strongest overreach: online, CORP beats only a frozen decoder (Table 1), and "seamless" outruns a protocol that paused the participant after every sentence (Sec. 4).

## Against the field, component by component

### M03 Training and calibration: continual recalibration on language-model pseudo-labels

**Usual approach:** 20 of 24 earlier online implanted BCIs classified recalibrate with supervised data per session or day or state no other scheme; 2 recalibrate from use, both cursor and click decoders [[8]](#ref-8), [[2]](#ref-2); 2 fix their settings for home use [[9]](#ref-9), [[5]](#ref-5) (Appendix). None of the 5 earlier decoders mapping activity directly to text recalibrates from use (Appendix); the predecessor collected 50 calibration sentences per day [[6]](#ref-6).

**State of the art:** on the matched condition, no calibration task, one month of closed-loop cursor control "without any supervised retraining" (2023) [[2]](#ref-2) and free typing over 29 days with retrospectively inferred labels [[8]](#ref-8); no later online text decoder qualifies. The [concurrent] speech system (2.5% WER) recalibrated with twenty Copy Task sentences on request [[7]](#ref-7); a [concurrent] ECoG click decoder ran 90 days unchanged [[10]](#ref-10).

The gain belongs to this component: 6.16% against 26.51% WER in the same sessions (Table 1), a 77% relative cut<!--calc-->, repeated over 15 monthly sessions. Offline, CORP is 1.6 points from a ground-truth-label bound, 3.68% against 2.05% (Table 1), and the language model makes the labels usable: raw decoder outputs as labels give 19.22% CER against 4.80% (Table 2).

The novelty is the online demonstration of a direct text decoder, not the idea. The predecessor already "retrained in an unsupervised manner by using a language model to error-correct and retrain the decoder", 7.3% raw error offline, and asked for online confirmation [[6]](#ref-6). The authors credit cursor self-training, including the self-calibrating typing system of their ref. 22, and non-invasive language-model adaptation (Sec. 2), but not that offline simulation (Sec. 3.2.1). Verdict: ahead, a first demonstration (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Seed: 21 sessions of attempted handwriting (one participant) | Cued attempted movements or speech | – | standard |
| M02 Training-only supervision | Character CTC on cued text (seed); corrected decoder output for updates | Text-derived labels | – | standard |
| M03 Training and adaptation | Continual recalibration after every sentence on language-model pseudo-labels, replay buffer, noise augmentation | Supervised calibration per session or day, or none stated, of 24 (20) | – | ahead |
| M04 Use-time action | Attempted handwriting, copy task | Cued attempted movements or speech | – | standard |
| M05 Sensors | Two 96-channel arrays, hand knob; threshold crossings | Intracortical arrays | – | standard |
| M06 Processing and decoding | Two-layer GRU, 512 units, day-specific input layers | Recurrent decoder | – | standard |
| M07 Lexicon and LM | 3-gram (130,000 words) with GPT-2 XL rescoring | n-gram language model, LLM rescoring | – | standard |
| M08 Output | 31 characters to text | Text output | – | standard |
| M09 Confirmation | Verbal end-of-sentence report; no output confirmation | No confirmation in copy-task evaluation | – | standard |
| M10 Correction | None (copy task) | No correction in copy-task evaluation | – | standard |
| M11 Reference construction | Brown corpus sentences, no repetition | Cued sentence text | – | standard |
| M12 Evaluation | 15 online sessions over 403 days, one participant; offline 10 seeds | Held-out sessions, one or few participants | – | standard |
| M13 Device and cost | Update of about 9 s between sentences | Laboratory GPU | – | standard |

## Where the claims outrun the evidence

- "Significantly outperforming other baseline methods" (Abstract) rests on a frozen seed and an offline FA stabilizer [[11]](#ref-11) (23.03% against 23.15%, Table 1), with no test statistic; CORP against supervised recalibration is offline only.
- The offline CORP value (3.68%) was "improved due to hyperparameter search" on the blocks it is scored on (Table 1 caption).
- The headline 93.84% "accuracy" (Abstract, Sec. 1) is undefined; it equals 100 minus the 6.16% online WER<!--calc-->.
- Sec. 3.2.1 gives the predecessor's 1.5% character error for a frozen decoder without saying it includes a language model; raw it was 11.1% [[6]](#ref-6).
- "Longest-running" (Abstract) holds for intracortical systems; a fixed-setting ECoG speller had run for months [[5]](#ref-5).
- CORP blocks followed the seed block except in "a few sessions" not listed (Sec. 4).
- "Seamless" is a projected deployment: the participant reported each sentence aloud, researchers stopped the decoder, and he waited about 9 s per update (Sec. 4).
- Task independence (Sec. 1) is shown for handwriting in one participant, as the authors concede (Sec. 5).

## What the field needs next

- M03: an online head-to-head against daily supervised recalibration and confirmed-label fine-tuning [[7]](#ref-7) on the same days.
- M03: stress tests of the named failure mode: longer gaps and lower starting accuracy, logging label error.
- M12: speech and more participants, to test the task-independence claim.
- M09: background updates with automatic end-of-sentence detection and no pause, measured online.

## Questions for the authors

- Which sessions ran the CORP blocks before the seed block, and what are the per-session seed and CORP WERs?
- Is the 93.84% accuracy 100 minus word error rate, and how is it averaged across sessions?
- Which data chose the offline CORP hyperparameters, and were the online settings fixed in advance?
- Why does one passage give 405 days and the rest 403?
- How often did the language-model output used as a pseudo-label differ from the cued sentence online?

## Appendix: literature search

**M03, implanted-bci-cross-day-recalibration.** Inclusion rule: primary reports of implanted BCIs (intracortical, ECoG, endovascular, sEEG) used online by people with paralysis for communication or computer control; offline-only, neuroscience, hardware, non-human, review and non-paralysis studies excluded; versions merged. Window: target first public 2023-11 (arXiv v1); prior before 2023-05, [concurrent] 2023-05 to 2024-05, [later] after. Every study of the topic table and every implanted human BCI the target cites was re-dated; cited non-human stabilizers and a non-invasive language-model speller adaptation are excluded from the count. Counts: 1,526 slot-filled; 323 keyword matches (unique titles); 434 candidate records, each with a decision. Prior studies 33: 24 with source text, 9 without (the target's refs. 20 and 22 and [[4]](#ref-4) among them, unclassified); [concurrent] 8; [later] 12. Prior with text: per-session or daily supervised calibration or neither term 20 (keyword matches); recalibration from use 2 [[8]](#ref-8), [[2]](#ref-2); fixed settings 2 [[9]](#ref-9), [[5]](#ref-5); online language-model pseudo-labels 0; direct neural-to-text decoders (handwriting, speech, code-word spelling, finger typing) 5, recalibrated from use 0; point-and-click and switch spellers 5, counted separately (classes confirmed in each source text). Offline language-model retraining: [[6]](#ref-6). Read: [[6]](#ref-6) Results and Fig. 3, [[2]](#ref-2) Introduction, [[8]](#ref-8) Abstract, [[5]](#ref-5) Results (prior); [[7]](#ref-7) Results ([concurrent]). Through 2024-12, 1 of 37 studies with source text in the topic table recalibrates online from unconfirmed language-model labels: this paper. Known-item recall 1.0 (4 implanted BCIs cited by the target and in the collection).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Fan, C., Hahn, N., Kamdar, F., Avansino, D., Wilson, G. H., Hochberg, L., et al. “Plug-and-Play Stability for Intracortical Brain-Computer Interfaces: A One-Year Demonstration of Seamless Brain-to-Text Communication.” *Advances in Neural Information Processing Systems 36 (NeurIPS 2023)*, 2023, 36, 42258-42270. doi:[10.52202/075280-1831](https://doi.org/10.52202/075280-1831). arXiv:[2311.03611](https://arxiv.org/abs/2311.03611). Target; arXiv v1 posted 2023-11-06. [wiki: arxiv-2311.03611](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.03611/article.md) [wiki: pmc-11086983-plugplay](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11086983-plugplay/article.md) [wiki: pmc-pmc11086983](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc11086983/article.md)
2. <a id="ref-2"></a>Wilson, G. H., Willett, F. R., Stein, E. A., Kamdar, F., Avansino, D. T., Hochberg, L. R., et al. “Long-term unsupervised recalibration of cursor BCIs.” *bioRxiv*, 2023. doi:[10.1101/2023.02.03.527022](https://doi.org/10.1101/2023.02.03.527022). [wiki: pmc-9915729-cursorrecal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9915729-cursorrecal/article.md)
3. <a id="ref-3"></a>Hosman, T., Pun, T. K., Kapitonava, A., Simeral, J. D., Hochberg, L. R. “Months-long high-performance fixed LSTM decoder for cursor control in human intracortical brain-computer interfaces.” *2023 11th International IEEE/EMBS Conference on Neural Engineering (NER)*, 2023, 1-5. doi:[10.1109/NER52421.2023.10123740](https://doi.org/10.1109/NER52421.2023.10123740).
4. <a id="ref-4"></a>Silversmith, D. B., Abiri, R., Hardy, N. F., Natraj, N., Tu-Chan, A., Chang, E. F., et al. “Plug-and-play control of a brain-computer interface through neural map stabilization.” *Nature Biotechnology*, 2021, 39(3), 326-335. doi:[10.1038/s41587-020-0662-5](https://doi.org/10.1038/s41587-020-0662-5).
5. <a id="ref-5"></a>Vansteensel, M. J., Pels, E. G. M., Bleichner, M. G., Branco, M. P., Denison, T., Freudenburg, Z. V., et al. “Fully implanted brain-computer interface in a locked-in patient with ALS.” *New England Journal of Medicine*, 2016, 375(21), 2060-2066. doi:[10.1056/NEJMoa1608085](https://doi.org/10.1056/NEJMoa1608085). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/fully-implanted-brain-computer-interface-in-a-locked-in-patient-with-als) [wiki: pmc-5326682-als-implant-bci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5326682-als-implant-bci/article.md)
6. <a id="ref-6"></a>Willett, F. R., Avansino, D. T., Hochberg, L. R., Henderson, J. M., Shenoy, K. V. “High-performance brain-to-text communication via handwriting.” *Nature*, 2021, 593(7858), 249-254. doi:[10.1038/s41586-021-03506-2](https://doi.org/10.1038/s41586-021-03506-2). Prior, same group and participant; offline unsupervised language-model retraining (M03). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/high-performance-brain-to-text-communication-via-handwriting) [wiki: pmc-8163299-b2thand](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8163299-b2thand/article.md) [wiki: doi-10.1038-s41586-021-03506-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-021-03506-2/article.md)
7. <a id="ref-7"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An Accurate and Rapidly Calibrating Speech Neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609-618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: pmc-11328962-rapidcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11328962-rapidcal/article.md) [wiki: doi-10.1056-NEJMoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-NEJMoa2314132/article.md) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md)
8. <a id="ref-8"></a>Jarosiewicz, B., Sarma, A. A., Saab, J., Franco, B., Cash, S. S., Eskandar, E. N., et al. “Retrospectively supervised click decoder calibration for self-calibrating point-and-click brain–computer interfaces.” *Journal of Physiology-Paris*, 2016, 110(4), 382-391. doi:[10.1016/j.jphysparis.2017.03.001](https://doi.org/10.1016/j.jphysparis.2017.03.001). [wiki: pmc-5591042-clickcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5591042-clickcal/article.md)
9. <a id="ref-9"></a>Oxley, T. J., Yoo, P. E., Rind, G. S., Ronayne, S. M., Lee, C. M. S., Bird, C., et al. “Motor neuroprosthesis implanted with neurointerventional surgery improves capacity for activities of daily living tasks in severe paralysis: first in-human experience.” *Journal of NeuroInterventional Surgery*, 2021, 13(2), 102-108. doi:[10.1136/neurintsurg-2020-016862](https://doi.org/10.1136/neurintsurg-2020-016862). [wiki: pmc-7848062-neurointerv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7848062-neurointerv/article.md)
10. <a id="ref-10"></a>Candrea, D. N., Shah, S., Luo, S., Angrick, M., Rabbani, Q., Coogan, C., et al. “A click-based electrocorticographic brain-computer interface enables long-term high-performance switch scan spelling.” *Communications Medicine*, 2024, 4(1), 207. doi:[10.1038/s43856-024-00635-3](https://doi.org/10.1038/s43856-024-00635-3). [concurrent] [wiki: pmc-10571601-clickecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10571601-clickecog/article.md) [wiki: pmc-11494178-clickecog2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11494178-clickecog2/article.md)
11. <a id="ref-11"></a>Degenhart, A. D., Bishop, W. E., Oby, E. R., Tyler-Kabara, E. C., Chase, S. M., Batista, A. P., et al. “Stabilization of a brain-computer interface via the alignment of low-dimensional spaces of neural activity.” *Nature Biomedical Engineering*, 2020, 4(7), 672-685. doi:[10.1038/s41551-020-0542-9](https://doi.org/10.1038/s41551-020-0542-9). [wiki: pmc-7822646-lowdimstabil](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7822646-lowdimstabil/article.md)
