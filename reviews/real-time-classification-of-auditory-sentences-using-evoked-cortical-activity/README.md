# Real-time classification of auditory sentences using evoked cortical activity in humans

Moses, D. A.; Leonard, M. K.; Chang, E. F. Journal of Neural Engineering 15(3), 036005 (2018). [doi:10.1088/1741-2552/aaab6f](https://doi.org/10.1088/1741-2552/aaab6f)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Heard 10 sentences, 25-30 times each | Repeated fixed stimuli |  | ● Standard (Same paradigm as the group's perception studies; listening only, no production.) |
| M02 Teacher signal | TIMIT phone labels | Aligned phone labels |  | ● Standard (Labels come with the stimuli; no forced alignment needed.) |
| M03 Train / calibrate | Per subject; online retraining | Per-subject training |  | ● Standard (Incremental online retraining for the direct scheme only.) |
| M04 Use-time act | Listening; audio played at use | Perceived or overt speech |  | ● Standard (Perception task; a block-start beep and a fixed interval set trial timing.) |
| M05 Sensing | 2 x 128-ch ECoG, high gamma | Clinical ECoG |  | ● Standard (Two subjects; channels chosen by a speech-vs-silence t-test.) |
| M06 Decoding | Trial PCA-LDA; fixed-alignment phone scores | Viterbi phone models, of 3 | 2 of 3 | ● Standard (Template classification (Suppes 1999) and phone-model scoring (Herff 2015; Moses 2016) precede it; the HMM scheme has no search. Later, same group: 76%, best of three, chance 20%, offline [@moses2019realtime].) |
| M07 Runtime aids | 10 sentences, known onset and alignment | Truth-containing closed set, of 3 | 2 of 3 | ● Standard (Tighter than any earlier sentence-level decoder (Appendix); scaling untested (authors, Sec. 4).) |
| M08 Output | 1 of 10 labels | Closed-set label |  | ● Standard (Displayed prediction only.) |
| M09 Confirmation | Displayed; thumbs up/down unanalysed | None |  | ● Standard (The response is collected but not reported.) |
| M10 Correction | None | None |  | – Not applicable (Closed-set proof of concept without correction.) |
| M11 Eval reference | 10 recordings, 9 speakers | Fixed stimulus set |  | ● Standard (Test items are the training recordings.) |
| M12 Evaluation | Online accuracy; duration control | Online accuracy, of 2 | 2 of 2 | ● Standard (Each scheme online in one subject; no interval or test against chance; 2 comparable priors, so not behind.) |
| M13 Hardware & limits | One workstation; 2.57 s onset-locked window | Brain: formant or cursor, of 2; lip video: phrases | 2 of 2 | ● Standard (New for brain signals (Appendix); real-time phrase classification existed for lip video [@saitoh2011development].) |

</details>

## Verdict

The paper [[1]](#ref-1) changes how a brain-signal speech decoder is operated (M13): the first brain-signal decoder in the Appendix to classify whole sentences online, it is standard, because real-time lip reading already classified 50 fixed phrases [[2]](#ref-2) and earlier online neural decoders drove formants [[3]](#ref-3) or a cursor [[4]](#ref-4). Both decoders (M06) are standard: whole-utterance templates [[5]](#ref-5) and phone-model scoring [[6]](#ref-6), [[7]](#ref-7) came first. The use-time constraint (M07), ten sentences with known onset and alignment, is standard. The evaluation (M12) reports online accuracy as both earlier online decoders did, each scheme online in one subject. The strongest confound is the stimulus set: ten fixed recordings heard in training and at test, so the result is re-identification.

## Against the field, component by component

### M13 Device and operation: online sentence classification

**Usual approach:** Of 2 brain-signal speech decoders before 2017-07 that ran online (Appendix), one turned attempted vowels into formants with feedback "within 50 ms" [[3]](#ref-3), the other moved a cursor by phoneme articulation at 68–91% final target accuracy [[4]](#ref-4); none output an utterance.

**State of the art:** Card et al. (2024) [later] decode attempted speech online into sentences with language models: 99.6% word accuracy, 50 words, day 1 (intracortical, ALS) [[8]](#ref-8); not comparable to 10-way heard-sentence classification (chance 10%).

The authors' claim that "no published work has demonstrated real-time classification of phoneme sequences or entire sentences from neural signals" (§1) holds for brain signals: no earlier screened study or full-text hit has it (Appendix). Across signals it does not: lip reading recognised 50 phrases in real time at 81.6% (three speakers) within 0.161 s [[2]](#ref-2). Online, a prediction waits for a 2.57 s window locked to a known onset (§2.6.1, §2.7). Verdict: standard.

### M06 Processing and decoding: whole-trial template and phone scoring

**Usual approach:** Of 3 sentence-level brain-signal decoders before 2017-07 (Appendix), 2 combine phone models by Viterbi search [[6]](#ref-6), [[7]](#ref-7) and 1 matches whole utterances to averaged templates [[5]](#ref-5).

**State of the art:** Card et al. (2024) [later] join decoded phonemes into sentences with language models online: 90.2% word accuracy at 125,000 words (attempted speech, intracortical, ALS) [[8]](#ref-8).

The direct scheme is the template idea on single trials; Suppes et al. averaged trials and reached 27% for heard and 90% for read sentences [[5]](#ref-5). The HMM scheme drops the 2016 decoder's search: "the values of q are already known" (§2.6.2), so it scores a fixed-alignment template of phone likelihoods, with no language model. Each scheme ran online in a different subject (§2.6), so 98% (A, offline) against 91% (B, online) cannot rank them. Verdict: standard.

### M07 Lexicon and LM: ten known sentences with known timing

**Usual approach:** 2 of 3 earlier sentence-level brain decoders restrict output to a set containing the truth, 24 or 48 sentences [[5]](#ref-5) or a per-phrase dictionary holding the spoken words [[6]](#ref-6); 1 uses an open phonemic n-gram [[7]](#ref-7) (Appendix).

**State of the art:** Card et al. (2024) [later]: 90.2% word accuracy at 125,000 words, day 2, language models [[8]](#ref-8).

The paper adds onset and alignment to the closed set: ten candidates (chance 10%, Fig. 3), each with its own time-aligned phone sequence, timed by a block-start beep and a constant interval (§2.5). The authors concede a continuous decoder "should not rely on explicit stimulus timing" (§4). Verdict: standard.

### M12 Evaluation: what the online figures show

**Usual approach:** Both earlier online brain-signal speech decoders report online accuracy (2 of 2, Appendix).

**State of the art:** Card et al. (2024) [later]: 99.6% online at 50 words [[8]](#ref-8).

The duration control is a strength: with the first 0.9 s, shorter than any sentence, accuracy stays at 90% or higher (§3; offline ten-fold cross-validation, §2.7). Each headline is one final block, 50 trials for A and 100 for B (§3), with no interval or test against chance. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Heard 10 sentences, 25-30 times each | Repeated fixed stimuli | – | standard |
| M02 Training-only supervision | TIMIT phone labels | Aligned phone labels | – | standard |
| M03 Training and adaptation | Per subject; online retraining | Per-subject training | – | standard |
| M04 Use-time action | Listening; audio played at use | Perceived or overt speech | – | standard |
| M05 Sensors | 2 x 128-ch ECoG, high gamma | Clinical ECoG | – | standard |
| M06 Processing and decoding | Trial PCA-LDA; fixed-alignment phone scores | Viterbi phone models, of 3 (confirmed 2) | [[8]](#ref-8) (2024) [later]: 90.2%, 125,000 words, online | standard |
| M07 Lexicon and LM | 10 sentences, known onset and alignment | Truth-containing closed set, of 3 (confirmed 2) | [[8]](#ref-8) (2024) [later]: 90.2%, 125,000 words | standard |
| M08 Output | 1 of 10 labels | Closed-set label | – | standard |
| M09 Confirmation | Displayed; thumbs up/down unanalysed | None | – | standard |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | 10 recordings, 9 speakers | Fixed stimulus set | – | standard |
| M12 Evaluation | Online accuracy; duration control | Online accuracy, of 2 (confirmed 2) | [[8]](#ref-8) (2024) [later]: 99.6% on 50 words online | standard |
| M13 Device and cost | One workstation; 2.57 s onset-locked window | Brain: formant or cursor, of 2; lip video: phrases (confirmed 2) | [[8]](#ref-8) (2024) [later]: 99.6%, 50 words, attempted speech | standard |

## Where the claims outrun the evidence

- "Accurate real-time speech decoding in a limited vocabulary setting" (Abstract) re-identifies the ten recordings heard in training (§2.2, §2.6.2); the HMM scheme "can predict stimuli that were not presented during training" (§4), but no new sentence, speaker or recording is tested.
- "The highest observed accuracy in a single block (98% accuracy with subject A)" (§4) is an offline simulation (§3).
- "Less than 7 minutes of training data" (Abstract) fits B (about 6.5 min); A's reported 90% followed about 11 min (§3).
- Nine speakers for ten sentences (§4) make speaker nearly determine the label; the authors saw no speaker effect in confusions, but no test holds speaker fixed.
- Speed (§4): timings are offline, as the authors state (§2.7), each from the scheme not run online in that subject (§3); display delay is unmeasured.

## What the field needs next

- M11 and M12: test new speakers and new sentences built from trained phones (§4).
- M07 and M13: detect onsets, decide early, and report online delay.

## Questions for the authors

- What was the online delay from sentence offset to display?
- Did subject A reach 90% with under 7 minutes of training?
- How often did subject A's thumbs up or down match the classifier's correctness?

## Appendix: literature search

Prior means first public before 2017-07; [concurrent] 2017-07 to 2018-07 (target accepted manuscript online 2018-01); [later] after. All topics use one setting: speech decoding from brain signals (ECoG, sEEG, intracortical, scalp EEG, MEG, fNIRS), heard, produced, attempted or imagined; design counts stay brain-only because no other signal carries cortical responses to heard speech; M13 novelty is checked across all input signals. Every folder first public in 2018 or earlier was screened on content; none is unclassified.

- M13, real-time-neural-speech-decoding. Inclusion rule: a decoder of speech content run online during the experiment; offline decoders, studies without a decoder, reviews, attention or P300 selection, non-speech BCIs, simulations and non-brain signals excluded; versions merged. Ledger: 6,075 unique studies slot-filled; 248 unique studies pattern match. Screened: 36 folders; included 3 (prior [[3]](#ref-3), [[4]](#ref-4); [concurrent] Sereshkeh et al., online binary EEG classification of imagined yes/no, in a 2018 thesis and a journal paper online 2017-11); 25 excluded (no speech decoder 9, review 4, isolated units 4, attention 3, other 5); 5 folders merged as versions or further reports; the target; 1 [later] 2018 folder. Usual design: formant or cursor output, 2 of 2 prior (confirmed). Full-text scan, brain signals, 2018 or earlier: 3 hits, none earlier than the target with the design; all signals: 11 hits; prior real-time recognisers outside brain signals include [[2]](#ref-2), BioKIT (EMG, online-capable, 2014) and, through [[2]](#ref-2)'s citations, real-time audio-visual ASR and Korean isolated-word lip reading. Outside the screen, fNIRS yes/no answering in locked-in patients (Chaudhary et al., 2017) is excluded: no speech content. Target's reference list: refs 11–14 are same-group real-time spectral mapping (Cheung and Chang, no decoder), encoding models, [[4]](#ref-4) and speech-activity detection. Read: [[3]](#ref-3), [[4]](#ref-4), [[2]](#ref-2); state of the art [[8]](#ref-8). Known-item recall 1.0.
- M12, real-time-intracranial-speech-online-evaluation (published table, reused and appended). Inclusion rule: the published intracranial table, screened with the M13 include rule; it is the intracranial part of the M13 population; the non-invasive part has one [concurrent] binary covert-word EEG classifier and no utterance decoder. Behind needs 3 comparable priors; 2 exist, so standard; the published table's pattern count misses both priors and the target. Ledger: 6,960 unique studies slot-filled; 134 unique studies pattern match. Screened: 21 folders; included 2 (as M13), 12 excluded, 5 folders merged as versions or further reports, the target. Online accuracy reported: 2 of 2 (confirmed); offline replay 0 of 2; trivial-cue control 0 of 2. Read: [[3]](#ref-3), [[4]](#ref-4); state of the art [[8]](#ref-8); [later] same group [[9]](#ref-9). Known-item recall 1.0.
- M06, neural-sentence-level-decoding. Inclusion rule: a brain-signal decoder whose output is a multi-word utterance (closed-set sentence or phrase identity, or a word or phone sequence from continuous utterances); isolated-unit decoders, acoustic reconstruction, attention decoding, studies without a decoder, reviews and non-brain signals excluded; versions merged. Ledger: 7,345 unique studies slot-filled; 929 unique studies pattern match. Screened: 141 folders; included 3 [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7) (one same-group); 129 folders excluded, 109 unique studies (no decoder 64, isolated units 22, review 15, attention 10, reconstruction 6, other 12); 4 folders merged as versions or further reports; the target; 2 [later] 2018 studies; [concurrent] included 0. Usual design: phone models with Viterbi search, 2 of 3 (confirmed); online 0 of 3. Read: [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7); state of the art [[8]](#ref-8); [later] same group [[9]](#ref-9). Known-item recall 1.0.
- M07, neural-sentence-decoding-use-time-constraint. Inclusion rule: the M06 population; design: what output set the decoder may choose from at use. Ledger: 119 unique studies slot-filled; 929 unique studies pattern match. Closed set containing the truth 2 of 3 (confirmed); open phonemic n-gram 1 of 3. Read: as M06; state of the art [[8]](#ref-8). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Moses, D. A., Leonard, M. K., Chang, E. F. “Real-time classification of auditory sentences using evoked cortical activity in humans.” *Journal of Neural Engineering*, 2018, 15(3), 036005. doi:[10.1088/1741-2552/aaab6f](https://doi.org/10.1088/1741-2552/aaab6f). Target. Read as the NIHMS author manuscript of the journal article (PMC10560396). [wiki: pmc-10560396-rtsent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10560396-rtsent/article.md) [wiki: doi-10.1088-1741-2552-aaab6f](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aaab6f/article.md)
2. <a id="ref-2"></a>Saitoh, T. “Development of communication support system using lip reading.” *Proc. Auditory-Visual Speech Processing (AVSP 2011)*, 2011. <https://www.isca-archive.org/avsp_2011/saitoh11_avsp.html> Prior; real-time closed-set phrase recognition from lip video (M13). [wiki: isca-saitoh11_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saitoh11_avsp/article.md)
3. <a id="ref-3"></a>Guenther, F. H., Brumberg, J. S., Wright, E. J., Nieto-Castanon, A., Tourville, J. A., Panko, M., et al. “A wireless brain-machine interface for real-time speech synthesis.” *PLoS ONE*, 2009, 4(12), e8218. doi:[10.1371/journal.pone.0008218](https://doi.org/10.1371/journal.pone.0008218). Prior; online formant synthesis from intracortical activity (M13, M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-wireless-brain-machine-interface-for-real-time-speech-synthesis) [wiki: doi-10.1371-journal.pone.0008218](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0008218/article.md) [wiki: pmc-2784218-wireless](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wireless/article.md) [wiki: pmc-2784218-wirelesssynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wirelesssynth/article.md)
4. <a id="ref-4"></a>Leuthardt, E. C., Gaona, C., Sharma, M., Szrama, N., Roland, J., Freudenberg, Z., et al. “Using the electrocorticographic speech network to control a brain-computer interface in humans.” *Journal of Neural Engineering*, 2011, 8(3), 036004. doi:[10.1088/1741-2560/8/3/036004](https://doi.org/10.1088/1741-2560/8/3/036004). Prior; online cursor control from phoneme articulation (M13, M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/using-the-electrocorticographic-speech-network-to-control-a-brain-computer-interface-in-humans) [wiki: doi-10.1088-1741-2560-8-3-036004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-8-3-036004/article.md) [wiki: pmc-3701859-ecognetwork](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3701859-ecognetwork/article.md)
5. <a id="ref-5"></a>Suppes, P., Han, B., Epelboim, J., Lu, Z. “Invariance between subjects of brain wave representations of language.” *Proceedings of the National Academy of Sciences*, 1999, 96(22), 12953-12958. doi:[10.1073/pnas.96.22.12953](https://doi.org/10.1073/pnas.96.22.12953). Prior; EEG sentence classification by averaged templates (M06, M07). [wiki: pmc-23179-invariance](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-23179-invariance/article.md)
6. <a id="ref-6"></a>Herff, C., Heger, D., de Pesters, A., Telaar, D., Brunner, P., Schalk, G., et al. “Brain-to-text: decoding spoken phrases from phone representations in the brain.” *Frontiers in Neuroscience*, 2015, 9, 217. doi:[10.3389/fnins.2015.00217](https://doi.org/10.3389/fnins.2015.00217). Prior; phone models, dictionary and n-gram LM with Viterbi search (M06, M07). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain-to-text-decoding-spoken-phrases-from-phone-representations-in-the-brain) [wiki: pmc-4464168-brain2text](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4464168-brain2text/article.md) [wiki: pmc-4464168-brain2text15](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4464168-brain2text15/article.md) [wiki: doi-10.3389-fnins.2015.00217](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2015.00217/article.md)
7. <a id="ref-7"></a>Moses, D. A., Mesgarani, N., Leonard, M. K., Chang, E. F. “Neural speech recognition: continuous phoneme decoding using spatiotemporal representations of human cortical activity.” *Journal of Neural Engineering*, 2016, 13(5), 056004. doi:[10.1088/1741-2560/13/5/056004](https://doi.org/10.1088/1741-2560/13/5/056004). Prior, same group; perceived-speech phoneme Viterbi decoder (M06, M07). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neural-speech-recognition-continuous-phoneme-decoding-using-spatiotemporal-representations-of-human) [wiki: pmc-5031534-nsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5031534-nsr/article.md) [wiki: pmc-5031534-phoneme](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5031534-phoneme/article.md)
8. <a id="ref-8"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T. “An accurate and rapidly calibrating speech neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609-618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). Later; online attempted-speech decoding into sentences with language models (M13, M06, M07, M12). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md) [wiki: doi-10.1056-NEJMoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-NEJMoa2314132/article.md) [wiki: pmc-11328962-rapidcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11328962-rapidcal/article.md)
9. <a id="ref-9"></a>Moses, D. A., Leonard, M. K., Makin, J. G., Chang, E. F. “Real-time decoding of question-and-answer speech dialogue using human cortical activity.” *Nature Communications*, 2019, 10, 3096. doi:[10.1038/s41467-019-10994-4](https://doi.org/10.1038/s41467-019-10994-4). Later, same group; perceived-question decoding by offline simulation; comparison (M06, M12). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-decoding-of-question-and-answer-speech-dialogue-using-human-cortical-activity) [wiki: doi-10.1038-s41467-019-10994-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-019-10994-4/article.md) [wiki: pmc-6667454-qa](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qa/article.md) [wiki: pmc-6667454-qadecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qadecode/article.md) [wiki: pmc-6667454-qadialogue](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qadialogue/article.md)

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
- [`components/M06/neural-sentence-level-decoding.csv`](../../components/M06/neural-sentence-level-decoding.csv): M06 topic "neural-sentence-level-decoding", every candidate paper with its decision (7345 slot-filled, 929 pattern match, usual design in 2, 5 read in full)
- [`components/M07/neural-sentence-decoding-use-time-constraint.csv`](../../components/M07/neural-sentence-decoding-use-time-constraint.csv): M07 topic "neural-sentence-decoding-use-time-constraint", every candidate paper with its decision (119 slot-filled, 929 pattern match, usual design in 2, 4 read in full)
- [`components/M12/real-time-intracranial-speech-online-evaluation.csv`](../../components/M12/real-time-intracranial-speech-online-evaluation.csv): M12 topic "real-time-intracranial-speech-online-evaluation", every candidate paper with its decision (6960 slot-filled, 134 pattern match, usual design in 18, 3 read in full)
- [`components/M13/real-time-neural-speech-decoding.csv`](../../components/M13/real-time-neural-speech-decoding.csv): M13 topic "real-time-neural-speech-decoding", every candidate paper with its decision (6075 slot-filled, 248 pattern match, usual design in 2, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Decoding spoken phonemes from sensorimotor cortex with High-Density ECoG grids](../decoding-spoken-phonemes-from-sensorimotor-cortex-with-high-density-ecog-grids/) (2018). Spatiotemporal templates on HD-ECoG (M06, M05) reuse the group's gesture decoder; the density claim is untested: standard. Voice-onset and rest anchoring confound the temporal gain.
- [Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features](../inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features/) (2018). Covariance tangent-space + RVM (M06) is new to imagined-speech EEG but beats only at-chance baselines; evaluation is behind: no test against chance, which 3 of 7 priors ran.
- [A Novel Task-Oriented Text Corpus in Silent Speech Recognition and its Natural Language Generation Construction Method](../a-novel-task-oriented-text-corpus-in-silent-speech-recognition-and-its-natural-language-generation-construction-method/) (2019). Needs-oriented prompt text (M11) is behind: designed, phoneme-balanced patient corpora with recognition results predate it. The claimed SSR gain has no test set or numbers (M12).
- [Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices](../generating-natural-intelligible-speech-from-brain-activity-in-motor-premotor-and-inferior-frontal-co/) (2019). Unit selection (M06) and own-voice concatenation (M08) are standard: an EMG design new to ECoG, never compared on its folds; 4-choice test (M12) on 30 best words; naturalness unmeasured.
- [Neural ensemble dynamics in dorsal motor cortex during speech in people with paralysis](../neural-ensemble-dynamics-in-dorsal-motor-cortex-during-speech-in-people-with-paralysis/) (2019). Dorsal hand-knob arrays (M05) are ahead: no prior speech decoder read them, two participants; the SVM (M06) and trial-level split (M12) are standard; overt-speech confounds untested.
- [Real-time decoding of question-and-answer speech dialogue using human cortical activity](../real-time-decoding-of-question-and-answer-speech-dialogue-using-human-cortical-activity/) (2019). Context prior from the decoded question (M07) is ahead, gaining in 3 of 3 participants; HMM decoder (M06) is standard; no online accuracy or latency backs the real-time claim.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
