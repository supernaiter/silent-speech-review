# Speech decoding using cortical and subcortical electrophysiological signals

Hemmings Wu, Chengwei Cai, Wenjie Ming, Wangyu Chen, Zhoule Zhu, Chen Feng, Hongjie Jiang, Zhe Zheng, Mohamad Sawan, Ting Wang, Junming Zhu. Frontiers in Neuroscience 18, 1345308 (2024). [doi:10.3389/fnins.2024.1345308](https://doi.org/10.3389/fnins.2024.1345308); preprint [doi:10.1101/2023.11.12.566678](https://doi.org/10.1101/2023.11.12.566678)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt reading of 407 Mandarin characters | Cued overt reading of words or syllables |  | ● Standard |
| M02 Teacher signal | Labels from the segmented voice | Labels derived from the recorded audio |  | ● Standard |
| M03 Train / calibrate | Per-region bLSTM fits, session-based random splits | Per-participant fit |  | ● Standard |
| M04 Use-time act | Overt speech only | Overt speech |  | ● Standard |
| M05 Sensing | Right-hemisphere sEEG, two participants; temporal gyri against thalamus and limbic structures | No tissue, depth or structure comparison, of 12 prior | 10 of 12 | ● Standard |
| M06 Decoding | Band power in three bands, three-layer bLSTM | Recurrent or linear decoder on high-gamma features |  | ● Standard |
| M07 Runtime aids | None | None |  | – Not applicable |
| M08 Output | Place (7), manner (8), tone (4) classes | Phoneme, word or acoustic targets |  | ● Standard |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Voice segmented, mapped to a place-manner chart | Audio-derived reference |  | ● Standard |
| M12 Evaluation | Accuracy vs uniform chance; no contamination, auditory or silent control | Contamination test, auditory screen or silent condition, of 12 prior | 9 of 12 | ▼ Behind |
| M13 Hardware & limits | Clinical sEEG in two epilepsy patients | Clinical implants |  | ● Standard |

</details>

## Verdict

At first public (2023-11) the headline results, 58.3% four-way tone accuracy from thalamic contacts and 86.5% seven-way consonant-place accuracy from the superior temporal gyrus (uniform chance 25% and 14.3%) [[1]](#ref-1), had no earlier intracranial result on the same measure (Appendix); today the closest per-syllable tone result is 69.1% (chance 25%) from ECoG in one participant [[2]](#ref-2) [later], about 11 points higher<!--calc-->; a [concurrent] ECoG decoder reaches 57% without and 93% with a language model [[3]](#ref-3), and a [concurrent] same-group sEEG decoder 38.48-52.75% per participant [[4]](#ref-4). The changed component, the recording site (M05), is standard: produced vowels had been decoded from subthalamic neurons [[5]](#ref-5) and from units including hippocampus and amygdala [[6]](#ref-6), and relative contact depth had been compared for speech detection [[7]](#ref-7). The evaluation (M12) is behind: 9 of 12 earlier depth-electrode decoders had a contamination test, auditory screen or silent condition (Appendix), and this paper has none. Voice pitch has been shown to leak into intraoperative DBS and cortical recordings [[8]](#ref-8), so the thalamic tone advantage is not shown to be neural.

## Against the field, component by component

### M05 Sensors: cortical against subcortical sEEG contacts

**Usual approach:** Of 12 depth-electrode speech decoders first public before 2023-05, 10 compare no tissue, depth or structure categories, 1 compares relative contact depth for speech detection [[7]](#ref-7) and 1 is unclassified; none of the 12 compares speech-content decoding between cortical and subcortical structures (Appendix).

**State of the art:** [later] (2025) In 30 participants with 3,249 contacts, speech detection found "limited contribution from subcortical areas" [[9]](#ref-9).

The claim that earlier decoding neglected subcortical structures (Abstract) misses a prior the paper does not cite: subthalamic neurons in 21 patients decoded five produced vowels at 100% (chance 20%) [[5]](#ref-5), and a pooled population including amygdala and parahippocampal units decoded them at 93% [[6]](#ref-6). Soroush et al., whom the paper cites, found relevant channels "in both cortical and subcortical areas", grouped by relative depth [[7]](#ref-7); a [concurrent] same-group decoder is "driven by both cortical and subcortical signals" [[4]](#ref-4). The comparison is thin: only right-hemisphere contacts of two left-dominant participants (§Materials and methods), and one cortical plus one subcortical channel in the combined analysis (§Results); the authors state the first two limits (§Discussion). Verdict: standard. Content rather than detection is the new step; both parts existed.

### M12 Evaluation: overt speech without a contamination or self-hearing control

**Usual approach:** 9 of the 12 earlier depth-electrode decoders have a control: a contamination test in 5 [[10]](#ref-10), an auditory-channel screen in 2 [[7]](#ref-7), [[6]](#ref-6), a condition without vocal output in 5 [[5]](#ref-5); categories overlap and 3 have none (Appendix). The paper is with the 3.

**State of the art:** (2022) A per-participant contamination test on ten sEEG participants reading words aloud found no significant correlation (p > 0.01) in any [[10]](#ref-10).

In intraoperative recordings from DBS leads and cortical electrodes, a speech-induced component "tracks the fundamental frequency of the participant’s voice" over 70-240 Hz [[8]](#ref-8). The paper's 70-150 Hz feature (§sEEG and acoustic signal processing) overlaps that range, tones are pitch contours, and no audio-neural test, silent block or listening control is reported. Verdict: behind the best comparable work. Transfer of that artifact to chronic sEEG is an inference, but without a control the named conclusion that "thalamic neural signals are best for tone prediction" (§Discussion) is not shown to be neural.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt reading of 407 Mandarin characters | Cued overt reading of words or syllables | – | standard |
| M02 Training-only supervision | Labels from the segmented voice | Labels derived from the recorded audio | – | standard |
| M03 Training and adaptation | Per-region bLSTM fits, session-based random splits | Per-participant fit | – | standard |
| M04 Use-time action | Overt speech only | Overt speech | – | standard |
| M05 Sensors | Right-hemisphere sEEG, two participants; temporal gyri against thalamus and limbic structures | No tissue, depth or structure comparison, of 12 prior (10) | – | standard |
| M06 Processing and decoding | Band power in three bands, three-layer bLSTM | Recurrent or linear decoder on high-gamma features | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Place (7), manner (8), tone (4) classes | Phoneme, word or acoustic targets | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Voice segmented, mapped to a place-manner chart | Audio-derived reference | – | standard |
| M12 Evaluation | Accuracy vs uniform chance; no contamination, auditory or silent control | Contamination test, auditory screen or silent condition, of 12 prior (9) | [[10]](#ref-10) (2022): contamination test, ten participants, none found | behind |
| M13 Device and cost | Clinical sEEG in two epilepsy patients | Clinical implants | – | standard |

## Where the claims outrun the evidence

- The Abstract says combining inputs "yielded the highest prediction accuracy, especially for tone"; the Fig. 4 legend (E,F) says superior temporal plus thalamic input "remains lower than the prediction accuracy generated from sEEG features from the thalamus alone", and for place the superior temporal gyrus is best "with or without sEEG input from subcortical regions" (Fig. 4A,B). Results supports only an improvement over the cortical channel alone (§Results).
- Chance is uniform (1/7, 1/8, 1/4; §Results), valid only for balanced classes; class counts are not reported. The first public Abstract swaps the place and manner chance levels (12.5% and 14.3%).
- Only pooled best-region accuracies are given (Fig. 3, Fig. 4), with no per-participant result.

## What the field needs next

- M12: a per-contact contamination test and a mimed or listen-back block before any thalamic tone claim, as in [[10]](#ref-10).
- M05: dominant-hemisphere coverage, all contacts per structure and per-participant results.
- M08: per-character tone accuracy against a majority-class baseline, comparable with [[2]](#ref-2).

## Questions for the authors

- How were the single channels chosen, and what are per-participant accuracies over the 1,000 splits?
- What were the voice pitch ranges, and does thalamic 70-150 Hz power correlate with the recorded audio?

## Appendix: literature search

Population for both topics: human decoders of produced, attempted, mimed or imagined speech that read depth electrodes (sEEG shafts, depth microwires or intraoperative subcortical microelectrodes, alone or with grids); reviews, perception or listening studies, mapping without a speech decoder, non-speech decoders, surface-only and intracortical-array studies excluded; versions and reports of one cohort merged by real title. Target first public 2023-11 (bioRxiv v1, 2023-11-13); prior = first public before 2023-05; [concurrent] = 2023-05 to 2024-05; [later] after. Candidates: 936 records of the intracranial speech keyword matches (618 unique studies, main text), the target's references, and subcortical speech decoders named in the speech-artifact literature; every record decided (include 17, [concurrent] 9, [later] 395, excluded 513, target 2). Prior population: 12 unique studies, 10 with source text (Meng 2021 by title; Tankus 2021 by abstract). [concurrent] depth-electrode decoders: Thomas 2023, an sEEG semantic-representation decoder (2023-10), Feng 2023 (same group), Chen 2024, Arthur and Csapo 2024, Du-IN 2024. Of the target's references, 3 are depth-electrode speech decoders in the prior population (Soroush 2023, Angrick 2021 EMBC, Verwoert 2022) and 1 is [concurrent] (Thomas 2023); its surface, intracortical, scalp EEG and MEG references are outside the population.

- M05 intracranial-speech-recording-site. Inclusion rule: the population above; design compared: decoding compared between cortical and subcortical structures, and speech content (not only speech activity) decoded from a subcortical structure; grey against white matter or relative depth counts as a depth comparison. Counts: slot-filled 7,329; pattern match 618 (unique studies). Designs (of 12): no category comparison 10; relative depth for speech detection 1 (Soroush); unclassified 1 (Meng 2021); cortical against subcortical structures 0; speech content from structures the target calls subcortical 2 (Tankus 2012, pooled with cortex; Tankus 2021, subthalamic only). Keyword search, main text of every candidate dated 2023 or earlier, for thalamus, hippocampus, subthalamic, basal ganglia, pallidus, putamen, caudate, amygdala or subcortical within 200 characters of a decoding term: 19 records; 3 population records (Soroush; Verwoert 2022, two versions, on movement decoding), the target, and 15 reviews, perception or motor studies or reference strings. Tone terms over the same records: 105 records; none first public before 2023-05 is an intracranial tone decoder of produced speech, and the earliest such decoders are [concurrent] (Liu 2023, Lu 2023, Feng 2023, Zhang 2024). Read: [[7]](#ref-7), [[6]](#ref-6), [[5]](#ref-5) (priors); [[4]](#ref-4) ([concurrent]); [[9]](#ref-9) ([later]). Known-item recall 1.0 (3 of 3 cited depth-electrode decoders in the collection).
- M12 intracranial-overt-speech-acoustic-contamination-control. Inclusion rule: the same population; design compared: an audio-neural contamination test or removal, an auditory-channel screen, or a decoded condition without vocal output; assessment studies without a decoder (Bush 2022) are deciding priors, not counted. Counts: slot-filled 6,960; pattern match 618 (unique studies). Designs (of 12, overlapping): contamination test 5; auditory-channel screen 2; condition without vocal output 5 (Meng 2021 by its title); either 9; neither 3. Read: [[10]](#ref-10), [[7]](#ref-7), [[6]](#ref-6), [[8]](#ref-8), [[5]](#ref-5) (priors). Known-item recall 1.0 (2 of 2 cited depth-electrode decoders with a control).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wu, H., Cai, C., Ming, W., Chen, W., Zhu, Z., Feng, C., et al. “Speech decoding using cortical and subcortical electrophysiological signals.” *Frontiers in Neuroscience*, 2024, 18, 1345308. doi:[10.3389/fnins.2024.1345308](https://doi.org/10.3389/fnins.2024.1345308). Target. Published 29 February 2024; first public as bioRxiv preprint doi:10.1101/2023.11.12.566678 (v1, 2023-11-13), titled "Investigation of contributions from cortical and subcortical brain structures for speech decoding". [wiki: doi-10.3389-fnins.2024.1345308](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2024.1345308/article.md) [wiki: pmc-10937352-cortsub](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10937352-cortsub/article.md) [wiki: doi-10.1101-2023.11.12.566678](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2023.11.12.566678/article.md)
2. <a id="ref-2"></a>Qian, Y., Liu, C., Yu, P., Ran, X., Li, S., Yang, Q., et al. “Real-time decoding of full-spectrum Chinese using brain-computer interface.” *Science Advances*, 2025, 11(45), eadz9968. doi:[10.1126/sciadv.adz9968](https://doi.org/10.1126/sciadv.adz9968). Later; high-density ECoG, one participant, per-syllable tone decoding. [later] [wiki: doi-10.1126-sciadv.adz9968](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1126-sciadv.adz9968/article.md) [wiki: pmc-12588286-chinesebci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12588286-chinesebci/article.md) [wiki: pmc-12588286-cnfullspec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12588286-cnfullspec/article.md) [wiki: pmc-12588286-cnrtbc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12588286-cnrtbc/article.md) [wiki: pmc-12588286-fullspec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12588286-fullspec/article.md) [wiki: pmc-12588286-mandarin-ecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12588286-mandarin-ecog/article.md)
3. <a id="ref-3"></a>Zhang, D., Wang, Z., Qian, Y., Zhao, Z., Liu, Y., Hao, X., et al. “A brain-to-text framework for decoding natural tonal sentences.” *Cell Reports*, 2024, 43(11), 114924. doi:[10.1016/j.celrep.2024.114924](https://doi.org/10.1016/j.celrep.2024.114924). Concurrent (bioRxiv 2024-03); ECoG over ventral sensorimotor cortex, five participants, Mandarin sentences. [concurrent] [wiki: doi-10.1016-j.celrep.2024.114924](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.celrep.2024.114924/article.md) [wiki: doi-10.1101-2024.03.16.585337](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.03.16.585337/article.md)
4. <a id="ref-4"></a>Feng, C., Cao, L., Wu, D., Zhang, E., Wang, T., Jiang, X., et al. “Acoustic inspired brain-to-sentence decoder for logosyllabic language.” *bioRxiv*, 2023. doi:[10.1101/2023.11.05.562313](https://doi.org/10.1101/2023.11.05.562313). Concurrent; same group; Mandarin sentences from sEEG; journal version Cyborg and Bionic Systems 6:0257 (2025), doi:10.34133/cbsystems.0257. [concurrent] [wiki: doi-10.1101-2023.11.05.562313](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2023.11.05.562313/article.md) [wiki: pmc-12038182-seeg-mandarin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12038182-seeg-mandarin/article.md)
5. <a id="ref-5"></a>Tankus, A., Solomon, L., Aharony, Y., Faust-Socher, A., Strauss, I. “Machine learning algorithm for decoding multiple subthalamic spike trains for speech brain-machine interfaces.” *Journal of Neural Engineering*, 2021, 18(6), 066021. doi:[10.1088/1741-2552/ac3315](https://doi.org/10.1088/1741-2552/ac3315). Prior; subthalamic single neurons, 21 patients, produced, perceived and imagined vowels.
6. <a id="ref-6"></a>Tankus, A., Fried, I., Shoham, S. “Structured neuronal encoding and decoding of human speech features.” *Nature Communications*, 2012, 3, 1015. doi:[10.1038/ncomms1995](https://doi.org/10.1038/ncomms1995). Prior; depth microwires in medial frontal, medial temporal and superior temporal sites, 606 units screened by auditory controls. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/structured-neuronal-encoding-and-decoding-of-human-speech-features) [wiki: doi-10.1038-ncomms1995](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-ncomms1995/article.md)
7. <a id="ref-7"></a>Soroush, P. Z., Herff, C., Ries, S. K., Shih, J. J., Schultz, T., Krusienski, D. J. “The nested hierarchy of overt, mouthed, and imagined speech activity evident in intracranial recordings.” *NeuroImage*, 2023, 269, 119913. doi:[10.1016/j.neuroimage.2023.119913](https://doi.org/10.1016/j.neuroimage.2023.119913). Prior; sEEG speech activity detection, 7 participants; bioRxiv 10.1101/2022.08.04.502829; cited by the target. [wiki: doi-10.1101-2022.08.04.502829](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.08.04.502829/article.md)
8. <a id="ref-8"></a>Bush, A., Chrabaszcz, A., Peterson, V., Saravanan, V., Dastolfo-Hromack, C., Lipski, W. J., et al. “Differentiation of speech-induced artifacts from physiological high gamma activity in intracranial recordings.” *NeuroImage*, 2022, 250, 118962. doi:[10.1016/j.neuroimage.2022.118962](https://doi.org/10.1016/j.neuroimage.2022.118962). Prior; speech-induced artifact in subthalamic DBS leads, mapping electrodes and ECoG; no decoder. [wiki: pmc-8922158-speechartifact](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8922158-speechartifact/article.md)
9. <a id="ref-9"></a>Verwoert, M., Ottenhoff, M. C., Tousseyn, S., van Dijk, J. P., Kubben, P. L., Herff, C. “Moving beyond the motor cortex: A brain-wide evaluation of target locations for intracranial speech neuroprostheses.” *Cell Reports*, 2025, 44(9), 116241. doi:[10.1016/j.celrep.2025.116241](https://doi.org/10.1016/j.celrep.2025.116241). Later (bioRxiv 10.1101/2024.11.29.626019); sEEG speech detection, 30 participants. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/moving-beyond-the-motor-cortex-a-brain-wide-evaluation-of-target-locations-for-intracranial-speech-n) [wiki: doi-10.1016-j.celrep.2025.116241](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.celrep.2025.116241/article.md)
10. <a id="ref-10"></a>Verwoert, M., Ottenhoff, M. C., Goulis, S., Colon, A. J., Wagner, L., Tousseyn, S., et al. “Dataset of Speech Production in intracranial Electroencephalography.” *Scientific Data*, 2022, 9(1), 434. doi:[10.1038/s41597-022-01542-9](https://doi.org/10.1038/s41597-022-01542-9). Prior; sEEG, ten participants reading words, with a per-participant contamination test; bioRxiv 10.1101/2022.04.05.487183; cited by the target. [wiki: doi-10.1038-s41597-022-01542-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01542-9/article.md) [wiki: doi-10.1101-2022.04.05.487183](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.04.05.487183/article.md) [wiki: pmc-9307753-spproddata](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9307753-spproddata/article.md)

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
- [`components/M05/intracranial-speech-recording-site.csv`](../../components/M05/intracranial-speech-recording-site.csv): M05 topic "intracranial-speech-recording-site", every candidate paper with its decision (7329 slot-filled, 618 pattern match, usual design in 16, 9 read in full)
- [`components/M12/intracranial-overt-speech-acoustic-contamination-control.csv`](../../components/M12/intracranial-overt-speech-acoustic-contamination-control.csv): M12 topic "intracranial-overt-speech-acoustic-contamination-control", every candidate paper with its decision (6960 slot-filled, 618 pattern match, usual design in 20, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores and cross-language pretraining are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A brain-to-text framework of decoding natural tonal sentences](../a-brain-to-text-framework-of-decoding-natural-tonal-sentences/) (2024). With a concurrent sEEG preprint, first character-level decoding of Mandarin sentences from brain implants (14-25% word error), but the language model includes the test sentences.
- [A hybrid neural network based on the small-world network for inner speech recognition](../a-hybrid-neural-network-based-on-the-small-world-network-for-inner-speech-recognition/) (2024). Below the best of its time: 27.66% on four inner-speech words vs 36.1% before; its spiking small-world front end is never shown to add anything, and its comparison table mixes recordings.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding and autoencoder guidance are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables](../adaptive-lda-classifier-enhances-real-time-control-of-an-eeg-brain-computer-interface-for-decoding-i/) (2024). Online EEG control of two imagined syllables: 55.7% adaptive vs 52.3% static per 500-ms window, no prior on the same measure; first controlled online test, but per-person tuning is scored in-sample.
- [ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals](../adt-network-a-novel-nonlinear-method-for-decoding-speech-envelopes-from-eeg-signals/) (2024). Below the best earlier envelope decoder: r 0.168 beats HappyQuokka only after its subject conditioner is removed (0.159; 0.185 as designed); the anticausal mask helps but the code does not enforce it.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
