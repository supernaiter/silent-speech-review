# The effect of perceived auditory feedback on speech Brain-Computer Interface decoding performance

Schippers, Berezutskaya, Vansteensel, Freudenburg, Crone, Ramsey · Clinical Neurophysiology 180, 2111403 · 2025 · [doi:10.1016/j.clinph.2025.2111403](https://doi.org/10.1016/j.clinph.2025.2111403)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt monotone syllables Do to Ti, 10 or 12 repetitions per task | Prompted overt speech units |  | ● Standard (The group's overt task design.) |
| M02 Teacher signal | Syllable labels only | Class labels |  | ● Standard (No acoustic training target.) |
| M03 Train / calibrate | Per participant and per task; nested ten-fold search for the SVM penalty | Per participant |  | ● Standard (No transfer between the two feedback conditions.) |
| M04 Use-time act | Overt speech with auditory feedback masked by spectrum-matched pink noise, against normal feedback | Audible against mimed or mouthed speech | 8 of 8 | ▲ Ahead (None of 8 earlier neural comparisons keeps phonation while masking hearing; first neural-decoding demonstration, the contrast was run on EMG in 2011.) |
| M05 Sensing | HD-ECoG over left sensorimotor cortex, 128 or 32 electrodes | Clinical or HD-ECoG over sensorimotor cortex |  | ● Standard (Three able-bodied epilepsy patients.) |
| M06 Decoding | 65-95 Hz power, 700 ms epochs at 10 Hz, linear SVM | Band-power features, linear classifier |  | ● Standard (Fixed decoder so that only the condition varies.) |
| M07 Runtime aids | None | None |  | ● Standard (Closed set of seven syllables.) |
| M08 Output | One of 7 syllable labels | Closed set of speech units |  | ● Standard (Isolated syllables only.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (No interaction.) |
| M10 Correction | Offline | Offline |  | – Not applicable (No interaction.) |
| M11 Eval reference | Speech onset marked manually from audio | Acoustic alignment |  | ● Standard (Same procedure in both tasks.) |
| M12 Evaluation | Leave-one-repetition-out; permutation chance; Mann-Whitney on bootstrap means | Cross-validation within participant |  | ● Standard (Task order fixed; the within-subject tests compare ten bootstrap means per task.) |
| M13 Hardware & limits | Temporary clinical HD grids | Clinical grids |  | ● Standard (No chronic implant.) |

</details>

## Verdict

The paper [[1]](#ref-1) is the first neural speech decoder to score the same overt speech with and without the speaker hearing it: seven-syllable accuracy fell from 45.6-61.9% to 36.4-48.9% under masking noise in three ECoG participants (Sec. 3.3), with no earlier masked-feedback result from brain recordings (Appendix); today the only other one is a [later] single-participant EEG study, where six overt words fell from 69.83% to 57.29% under white noise [[2]](#ref-2). The changed component, the use-time condition (M04), is ahead as a first demonstration: all 8 earlier within-participant neural comparisons removed the voice by miming, which also removes phonation (Appendix). The causal reading is weaker: the masked task is described as the second task and alone carried an on-screen loudness meter (Sec. 2.2), speech was louder under noise in two of three participants (Sec. 3.1), and the reported U values imply ten bootstrap samples per task, not independent trials (Sec. 3.3)<!--calc-->. The authors cite the ALS miming results and set them aside because miming also removes phonation (Sec. 1), yet removing both cost only 2.1 points of word error rate [[3]](#ref-3) and 5.4 points of command accuracy [[4]](#ref-4)<!--calc-->, so the warning for people who cannot vocalize remains unsupported.

## Against the field, component by component

### M04 Use-time condition: overt speech with auditory feedback masked

**Usual approach:** Of 8 earlier neural decoders that report speech the speaker hears against speech they do not hear within the same participants, all 8 remove the voice by mimed or mouthed articulation (Appendix): ECoG [[5]](#ref-5) [[6]](#ref-6) [[4]](#ref-4), intracortical [[3]](#ref-3) [[7]](#ref-7), sEEG [[8]](#ref-8) and scalp EEG [[9]](#ref-9). The group's own earlier detector used the same Do-Re-Mi task with overt and mimed trials [[10]](#ref-10); the paper adds a masked repetition of it with spectrum-matched noise (Sec. 2.2). None of the 8 keeps phonation and masks hearing (Appendix).

**State of the art:** The one later masked-feedback decoder is Wang et al. (2026): overt words under calibrated white noise fell from 69.83% to 57.29% for one participant and six words [[2]](#ref-2), minus 18% relative<!--calc-->. The target's lower and upper range ends fall by 20% and 21% relative<!--calc-->; per-participant values appear only in Fig. 4A.

Anumanchipalli et al. tested mimed sentences "to rule out the possibility that the decoder is relying on the auditory feedback" [[5]](#ref-5), but miming also silences the larynx, as the authors note (Sec. 1). Masking keeps the larynx active. On muscle signals the contrast was run earlier: Herff et al. recorded audible speech under loud music on headphones in nine speakers, with word error rates "usually in the same region" as normal audible speech [[11]](#ref-11). Verdict: ahead as the first demonstration in neural decoding (Appendix), in three participants; the contrast itself was run on muscle signals in 2011.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt monotone syllables Do to Ti, 10 or 12 repetitions per task | Prompted overt speech units | – | standard |
| M02 Training-only supervision | Syllable labels only | Class labels | – | standard |
| M03 Training and adaptation | Per participant and per task; nested ten-fold search for the SVM penalty | Per participant | – | standard |
| M04 Use-time action | Overt speech with auditory feedback masked by spectrum-matched pink noise, against normal feedback | Audible against mimed or mouthed speech (8) | – | ahead |
| M05 Sensors | HD-ECoG over left sensorimotor cortex, 128 or 32 electrodes | Clinical or HD-ECoG over sensorimotor cortex | – | standard |
| M06 Processing and decoding | 65-95 Hz power, 700 ms epochs at 10 Hz, linear SVM | Band-power features, linear classifier | – | standard |
| M07 Lexicon and LM | None | None | – | standard |
| M08 Output | One of 7 syllable labels | Closed set of speech units | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Speech onset marked manually from audio | Acoustic alignment | – | standard |
| M12 Evaluation | Leave-one-repetition-out; permutation chance; Mann-Whitney on bootstrap means | Cross-validation within participant | – | standard |
| M13 Device and cost | Temporary clinical HD grids | Clinical grids | – | standard |

## Where the claims outrun the evidence

- The masked arm differs in more than hearing: it is described as the second task, with no counterbalancing stated, it ran in different software and it alone showed a loudness meter that participants had to watch (Sec. 2.2). Order, fatigue and the meter's visual load all predict lower accuracy, and also the difference before voice onset that the authors attribute to expectation (Sec. 4). The mimed trials, unheard in both tasks, were recorded but not analysed (Sec. 2.2).
- Speech was louder under masking for participants 1 and 3 despite the meter, and rest-period high-frequency power differed for the same two (Sec. 3.1); the authors discount both as inconsistent across participants (Sec. 4).
- U = 100 and U = 98 (Sec. 3.3) fit two groups of ten, where 100 is the maximum and the normal approximation gives p of about 0.0002<!--calc-->; more bootstrap draws would shrink p without new data. The authors state that no group test was possible (Sec. 3.3).
- The masked task had twelve repetitions against ten (Sec. 2.2): more training data, yet lower accuracy, which favours the authors.
- In people with ALS, mouthing raised word error from 9.1% to 11.2% on 50 words and from 23.8% to 24.7% on 125,000 words [[3]](#ref-3), and mimed commands reached 85.18% against 90.59% overt [[4]](#ref-4); modes were tested on different days with separate decoders, so the comparison is indirect.

## What the field needs next

- M04: decode the mimed trials of both tasks; a drop of similar size would point to order, noise or meter rather than lost hearing.
- M04: interleave masked and unmasked blocks in counterbalanced order with varying noise levels, as the authors propose (Sec. 4).
- M04: in a person who cannot vocalize, compare attempted speech with and without real-time synthesized voice playback [[7]](#ref-7), which the authors recommend (Sec. 4).
- M12: permute task labels over held-out epoch predictions, with ten repetitions per task.

## Questions for the authors

- Did each participant perform the Feedback task first, and how long was the gap between tasks?
- How many bootstrap samples entered each Mann-Whitney test, and what was resampled?
- What are the mimed-trial accuracies in each task?
- What were each participant's accuracies per task, and how many electrodes were kept?

## Appendix: literature search

Prior means first public before 2025-04; [concurrent] 2025-04 to 2026-04; target first public 2025-10 (online 2025-10-26, no preprint).

- M04, neural-speech-decoding-without-auditory-feedback. Inclusion rule: neural decoders (EEG, MEG, ECoG, sEEG, intracortical) of produced or attempted speech content or speech activity that report decoding, within the same participants, both for speech the speaker hears and for a condition in which the speaker does not hear their own voice while articulating (mimed, mouthed or silently attempted speech, or overt speech with auditory feedback masked or altered); contrasts with imagined or inner speech only, whispered speech, perception-only decoding, speech-mode classification, reviews, datasets without a decoding check, non-neural sensors and fMRI excluded; versions once. Non-neural sensors are excluded because they record articulator output, not the cortical feedback loop the target tests; the one earlier non-neural masking study is [[11]](#ref-11). Counts: 5,595 unique studies slot-filled for M04; 196 unique studies pattern match on the record text; 187 papers matched in the main text (neural recording and decoding terms with mimed, mouthed, silently attempted, masked or noise terms and overt or audible terms); 372 candidates in all, each decided. Prior: 8 unique studies, all comparing audible with mimed or mouthed speech (8 of 8), two of them speech-activity detectors [[8]](#ref-8) [[10]](#ref-10), none masking or altering feedback (0 of 8); one of them [[6]](#ref-6) is classified from its abstract. [concurrent]: 3 (VocalMind sEEG, 3M-CPSEED scalp EEG, de Borman et al. ECoG), all mimed or mouthed. [later]: 2, one with masked feedback [[2]](#ref-2). Masking search over the main text of every paper (masking, white, pink or broadband noise, perturbed, delayed or altered auditory feedback): 300 keyword matches, 76 in papers with neural recording and decoding terms; the only production decoder among them that masks feedback is the target, and the only later one is [[2]](#ref-2). Read: [[10]](#ref-10), [[5]](#ref-5), [[3]](#ref-3), [[4]](#ref-4), [[7]](#ref-7), [[9]](#ref-9), [[11]](#ref-11), [[2]](#ref-2). Known-item recall 0.5 for the record-text pattern (3 of 6 seeds) and 1.0 for the main-text search (6 of 6).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Schippers, A., Berezutskaya, J., Vansteensel, M. J., Freudenburg, Z. V., Crone, N. E., Ramsey, N. F. “The effect of perceived auditory feedback on speech Brain-Computer Interface decoding performance.” *Clinical Neurophysiology*, 2025, 180, 2111403. doi:[10.1016/j.clinph.2025.2111403](https://doi.org/10.1016/j.clinph.2025.2111403). Target. Version of record, available online 2025-10-26; no earlier preprint. [wiki: doi-10.1016-j.clinph.2025.2111403](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.clinph.2025.2111403/article.md)
2. <a id="ref-2"></a>Wang, H., Zhang, G., Xie, X., Qin, Y., Zheng, T., Zhou, C., et al. “Decoding Chinese speech across multiple neural conditions via EEG: dataset construction and interpretability driven spatial optimization.” *Frontiers in Psychology*, 2026, 17, 1833448. doi:[10.3389/fpsyg.2026.1833448](https://doi.org/10.3389/fpsyg.2026.1833448). Later; overt speech under white-noise masking, one participant, scalp EEG. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-chinese-speech-across-multiple-neural-conditions-via-eeg) [wiki: doi-10.3389-fpsyg.2026.1833448](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fpsyg.2026.1833448/article.md) [wiki: pmcid-PMC13453738](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmcid-PMC13453738/article.md) [wiki: pmc-13453738-chineeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13453738-chineeg/article.md) [wiki: pmc-13453738-chinese-eeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13453738-chinese-eeg/article.md) [wiki: pmc-13453738-chineseds](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13453738-chineseds/article.md) [wiki: pmc-13453738-cneeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13453738-cneeg/article.md)
3. <a id="ref-3"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620, 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). Prior; vocalized against mouthed attempts in one participant with ALS; bioRxiv 10.1101/2023.01.21.524489; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md) [wiki: pmc-10468393-neuroprosthesis](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10468393-neuroprosthesis/article.md)
4. <a id="ref-4"></a>Luo, S., Angrick, M., Coogan, C., Candrea, D. N., Wyse-Sookoo, K., Shah, S., et al. “Stable Decoding from a Speech BCI Enables Control for an Individual with ALS without Recalibration for 3 Months.” *Advanced Science*, 2023, 10, 2304853. doi:[10.1002/advs.202304853](https://doi.org/10.1002/advs.202304853). Prior; overlapping authors; overt and mimed commands in one participant with ALS; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/stable-decoding-from-a-speech-bci-enables-control-for-an-individual-with-als) [wiki: doi-10.1002-advs.202304853](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-advs.202304853/article.md) [wiki: pmc-10724434-stablebci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10724434-stablebci/article.md)
5. <a id="ref-5"></a>Anumanchipalli, G. K., Chartier, J., Chang, E. F. “Speech synthesis from neural decoding of spoken sentences.” *Nature*, 2019, 568, 493-498. doi:[10.1038/s41586-019-1119-1](https://doi.org/10.1038/s41586-019-1119-1). Prior; mimed sentences used as an auditory-feedback control; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-neural-decoding-of-spoken-sentences) [wiki: doi-10.1038-s41586-019-1119-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-019-1119-1/article.md) [wiki: pmc-9714519-speechsynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9714519-speechsynth/article.md)
6. <a id="ref-6"></a>Meng, K., Goodarzy, F., Kim, E., Park, Y. J., Kim, J. S., Cook, M. J., et al. “Continuous synthesis of artificial speech sounds from human cortical surface recordings during silent speech production.” *Journal of Neural Engineering*, 2023, 20(4), 046019. doi:[10.1088/1741-2552/ace7f6](https://doi.org/10.1088/1741-2552/ace7f6). Prior; overt-trained decoder tested on overt, mimed and imagined words; not cited by the target.
7. <a id="ref-7"></a>Wairagkar, M., Card, N. S., Singer-Clark, T., Hou, X., Iacobacci, C., Miller, L. M., et al. “An instantaneous voice-synthesis neuroprosthesis.” *Nature*, 2025, 644, 145-152. doi:[10.1038/s41586-025-09127-3](https://doi.org/10.1038/s41586-025-09127-3). Prior; bioRxiv 10.1101/2024.08.14.607690 (2024-08); vocalized-trained decoder applied to mimed speech, closed-loop synthesized voice; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-instantaneous-voice-synthesis-neuroprosthesis) [wiki: doi-10.1101-2024.08.14.607690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.08.14.607690/article.md) [wiki: pmc-11370360-instvoice](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11370360-instvoice/article.md) [wiki: pmc-12369848-voice-synth-np](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12369848-voice-synth-np/article.md) [wiki: pmc-12369848-voicesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12369848-voicesynth/article.md) [wiki: doi-10.1038-s41586-025-09127-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-025-09127-3/article.md)
8. <a id="ref-8"></a>Soroush, P. Z., Herff, C., Ries, S. K., Shih, J. J., Schultz, T., Krusienski, D. J. “The nested hierarchy of overt, mouthed, and imagined speech activity evident in intracranial recordings.” *NeuroImage*, 2023, 269, 119913. doi:[10.1016/j.neuroimage.2023.119913](https://doi.org/10.1016/j.neuroimage.2023.119913). Prior; bioRxiv 10.1101/2022.08.04.502829; overt, mouthed and imagined speech detection from sEEG; not cited by the target. [wiki: doi-10.1101-2022.08.04.502829](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.08.04.502829/article.md)
9. <a id="ref-9"></a>Park, J., Lee, S., Kim, S., Lee, S. “Towards Dynamic Neural Communication and Speech Neuroprosthesis Based on Viseme Decoding.” *ICASSP 2025 - IEEE International Conference on Acoustics, Speech and Signal Processing*, 2025, 1-5. doi:[10.1109/icassp49660.2025.10888113](https://doi.org/10.1109/icassp49660.2025.10888113). arXiv:[2501.14790](https://arxiv.org/abs/2501.14790). Prior; overt, mimed and imagined viseme decoding from scalp EEG; not cited by the target. [wiki: arxiv-2501.14790](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.14790/article.md)
10. <a id="ref-10"></a>Schippers, A., Vansteensel, M. J., Freudenburg, Z. V., Luo, S., Crone, N. E., Ramsey, N. F. “Don't put words in my mouth: speech perception can falsely activate a brain-computer interface.” *Journal of NeuroEngineering and Rehabilitation*, 2025, 22, 181. doi:[10.1186/s12984-025-01689-7](https://doi.org/10.1186/s12984-025-01689-7). Prior; same group; medRxiv 10.1101/2024.01.21.23300437; same Do-Re-Mi task, overt and mimed production detected from HD-ECoG. [wiki: pmc-10854295-falsepos](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10854295-falsepos/article.md) [wiki: doi-10.1186-s12984-025-01689-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1186-s12984-025-01689-7/article.md) [wiki: pmc-12362870-bcifa](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12362870-bcifa/article.md) [wiki: pmc-12362870-falsewords](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12362870-falsewords/article.md) [wiki: pmc-12362870-falsepos](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12362870-falsepos/article.md)
11. <a id="ref-11"></a>Herff, C., Janke, M., Wand, M., Schultz, T. “Impact of Different Feedback Mechanisms in EMG-based Speech Recognition.” *Proc. Interspeech 2011*, 2011, 2213-2216. doi:[10.21437/Interspeech.2011-579](https://doi.org/10.21437/Interspeech.2011-579). Prior; surface EMG, audible speech under loud headphone music; not cited by the target. [wiki: isca-herff11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-herff11_interspeech/article.md)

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
- [`components/M04/neural-speech-decoding-without-auditory-feedback.csv`](../../components/M04/neural-speech-decoding-without-auditory-feedback.csv): M04 topic "neural-speech-decoding-without-auditory-feedback", every candidate paper with its decision (5595 slot-filled, 196 pattern match, usual design in 7, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
