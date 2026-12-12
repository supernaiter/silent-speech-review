# Simulation Experiment of BCI Based on Imagined Speech EEG Decoding

Kang Wang, Xueqian Wang, Gang Li. arXiv preprint (cs.HC), 2017. [arXiv:1705.07771](https://arxiv.org/abs/1705.07771)


**Section:** [Acoustic, whisper & wearable motion sensors](../../README.md#acoustic-whisper--wearable-motion-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Imagined /a/, /u/, rest (public dataset) | Cued imagined units |  | ● Standard (Taken from the dataset.) |
| M02 Teacher signal | Label sequences, no audio | Class labels without audio |  | ● Standard (No audio in imagined speech.) |
| M03 Train / calibrate | From scratch on synthetic sequences | Per-subject training on recordings |  | ● Standard (Length and smoothing not given.) |
| M04 Use-time act | Offline cued vowel imagery | Offline cued imagery |  | ● Standard (No new recording.) |
| M05 Sensing | 8 CSP channels per class; Table I assumes 118 | Multichannel scalp EEG |  | ● Standard (Inherited scalp-EEG dataset, CSP-projected.) |
| M06 Decoding | CNN, one-layer LSTM, CTC | Trial classification | 20 of 29 | ● Standard (Borrowed design; no unseen neural test.) |
| M07 Runtime aids | None | None for closed-set decoders |  | – Not applicable (Language model left to future work.) |
| M08 Output | Label sequence over vowels and rest | Class label per trial |  | ● Standard (Re-ordered trial labels.) |
| M09 Confirmation | Offline | None |  | – Not applicable (No feedback.) |
| M10 Correction | Offline | None |  | – Not applicable (No correction.) |
| M11 Eval reference | Generating label sequence | Cued item identity |  | ● Standard (Reference built the data.) |
| M12 Evaluation | Test built from training trials; no baseline | Test trials kept apart | 10 of 10 | ▼ Behind (Undoes the feasibility claim.) |
| M13 Hardware & limits | Offline simulation | Offline analysis |  | – Not applicable (No device.) |

</details>

## Verdict

The headline, a character-level edit distance of 0.009 on synthetic sequences (Table II) [[1]](#ref-1), had no comparable earlier result in 2017 and has none today, because the test exists only in this paper; a later CTC decoder on real silent-reading EEG reached 83.34% word error on 30 distinct sentences [[2]](#ref-2). The paper changes the decoder (M06), a CNN and LSTM trained with connectionist temporal classification (CTC), where 20 of 29 earlier electrophysiological speech decoders classify segmented trials and 2 search over audio-labelled frames [[3]](#ref-3), [[4]](#ref-4) (Appendix). None of those 29 used CTC, but the design existed in speech recognition and lipreading (§II-C) [[5]](#ref-5), and the experiment does not show it working on unseen brain signals, so it is standard; the same design now leads brain-to-text decoding [[6]](#ref-6). The evaluation (M12) is behind: test sequences recycle the 30 trials per class that generate every training sequence (§III), while all 10 earlier imagined-speech decoders with a stated split keep test trials apart [[7]](#ref-7), [[8]](#ref-8) (Appendix). The conclusion that sentence-level semantic information can be decoded from EEG (§V) does not follow.

## Against the field, component by component

### M06 Decoder: CNN-LSTM with an alignment-free sequence objective

**Usual approach:** Before 2017, 20 of 29 earlier electrophysiological speech decoders classified segmented trials, 7 regressed acoustics and 2 ran Viterbi search over frames labelled from recorded audio [[3]](#ref-3), [[4]](#ref-4) (Appendix). The paper puts CTC over a one-layer LSTM (Sec. II-B, II-C), so a label sequence is learned without frame labels.

**State of the art:** Recurrent decoders trained with CTC now lead brain-to-text decoding: 23.8% word error on a 125,000-word vocabulary from intracortical arrays in 2023 [[9]](#ref-9) and 2.5% in 2024 [[6]](#ref-6), both [later] and for attempted speech. On scalp EEG, CTC was applied to spoken and heard sentences in 2019 [[10]](#ref-10); on silently read sentences, the closest test of the target's task, it reached 83.34% word error on 30 distinct sentences, and 92.55% on a held-out subject, in 2020 [[2]](#ref-2) [later].

The motivation holds: Herff et al. labelled ECoG from phone-aligned audio (Sec. 2) [[3]](#ref-3), a route unavailable without sound. The rule applied: 0 of 29 earlier brain decoders used CTC or a recurrent network (Appendix), which would count as new by design, but novelty is judged across signals; the paper itself follows Deep Speech and LipNet (Sec. II-C), and LipNet, a prior lipreading system (2016), trained a convolutional-recurrent network with CTC that "does not require alignments" [[5]](#ref-5). A first-demonstration credit needs held-out brain data, which the test lacks. Synthetic sentences concatenate whole trials (Sec. III-B), so segment boundaries are trial boundaries, and without a per-segment classifier baseline what CTC adds is not separated from trial classification.

### M12 Evaluation: test sequences built from training trials

**Usual approach:** Each of the 10 earlier imagined or covert-speech decoders with a stated split tests on trials kept apart from training: a fixed partition [[7]](#ref-7), ten-fold [[11]](#ref-11), 15-fold [[12]](#ref-12) or leave-one-out cross-validation [[8]](#ref-8) (Appendix). Because only 30 of 50 trials per class enter the synthesis (Sec. III-A), the test set generated before training and the 128 new training sequences per iteration (Sec. III-C) come from the same pools.

**State of the art:** CTC sentence decoding from silent-reading EEG was tested in 2020 [later] on held-out recordings and a held-out subject, at 83.34% and 92.55% word error [[2]](#ref-2).

Over 200 iterations the network trains on 25,600 sequences drawn from 90 trials, so each test segment is a trial it has fitted many times<!--calc-->. The fall from 0.869 to 0.009 (Table II) is then a training curve, and the 20 unused trials per class were the obvious held-out pool. Each class's 8 channels also stack CSP projections that differ by class (Sec. III-A), which implies the label is readable from the projection, not imagery. Verdict: behind, against the best comparable work, Deng et al.'s partition into training and testing trials [[7]](#ref-7), with 10 earlier studies meeting the condition. The authors' own caveat that the test is synthetic (Sec. V) does not cover recycled trials.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Imagined /a/, /u/, rest (public dataset) | Cued imagined units | – | standard |
| M02 Training-only supervision | Label sequences, no audio | Class labels without audio | – | standard |
| M03 Training and adaptation | From scratch on synthetic sequences | Per-subject training on recordings | – | standard |
| M04 Use-time action | Offline cued vowel imagery | Offline cued imagery | – | standard |
| M05 Sensors | 8 CSP channels per class; Table I assumes 118 | Multichannel scalp EEG | – | standard |
| M06 Processing and decoding | CNN, one-layer LSTM, CTC | Trial classification (20) | Real EEG, 30 sentences: 83.34% WER [[2]](#ref-2) [later] | standard |
| M07 Lexicon and LM | None | None for closed-set decoders | – | not applicable |
| M08 Output | Label sequence over vowels and rest | Class label per trial | – | standard |
| M09 Confirmation | Offline | None | – | not applicable |
| M10 Correction | Offline | None | – | not applicable |
| M11 Reference construction | Generating label sequence | Cued item identity | – | standard |
| M12 Evaluation | Test built from training trials; no baseline | Test trials kept apart (10) | Held-out subject: 92.55% WER [[2]](#ref-2) [later] | behind |
| M13 Device and cost | Offline simulation | Offline analysis | – | not applicable |

## Where the claims outrun the evidence

- §V: "The results demonstrate that sentence-level semantic information can be decoded from EEG directly through a decoding network." The test strings are random sequences over two vowels and rest (§III-B), carry no semantics, and are made of training trials (§III-C).
- §II-C says CTC "avoids the reliance on sound information or segment labels". In the synthetic data the segment labels generated the signal (§III-B), so this is asserted, not tested.
- Table I and Fig. 1 describe the network under an assumed 118 channels and 50-sample segments (§II-A), while the data have 8 channels (§III-A); the configuration behind Table II is not given.

## What the field needs next

- M12: held-out trials or sessions, scored against a per-segment classifier with repeat-merging.
- M06: synthetic sequences cut inside trials, so the alignment-free objective has an alignment to find.
- M05: one spatial filter set (or raw channels) shared by all classes, so the projection carries no label.

## Questions for the authors

- How many test sequences were generated, of what lengths, and from which trials?
- Were the dataset's CSP filters fitted on all 50 trials per class or on the 30 used?

## Appendix: literature search

**M06 intracranial-continuous-speech-sequence-decoder.** Inclusion rule: electrophysiological speech decoders first public before 2016-11-22 (target first public 2017-05-22; [concurrent] 2016-11-22 to 2017-11-22): the 20 prior intracranial decoders of the topic table, intracranial decoders of 2016-02 to 2016-11 among its candidates (Martin 2016, Moses 2016, Muller 2016), scalp-EEG decoders of imagined or covert speech in the collection (Suppes 1997, Deng 2010, Torres-Garcia 2012, Yoshimura 2016, Mohanchandra 2016) and every neural decoder the target cites (DaSalla 2009, its reference 8, without source text, labelled from the target's description). Design compared: closed-set classification of segmented trials, regression to acoustics, HMM/Viterbi search over audio-aligned frames, or an alignment-free sequence objective on a recurrent network. Excluded: synthetic-data studies, reviews (one 2016 candidate), analyses without a decoder (four 2016 candidates), [concurrent] Min 2016 and Leonard 2016, [later] Nguyen 2017; versions once. Counts: topic table 7,345 slot-filled unique studies and 618 pattern match unique studies (all years). Target-time population 29 prior unique studies, 28 with source text; one route label per study: classification 20, acoustic regression 7, HMM/Viterbi with audio-derived frame labels 2, CTC 0, recurrent network 0. Main-text keyword search of the whole collection for CTC or recurrent-network terms in papers with at least three electrophysiology terms: 97 unique studies, 3 first public before 2016-11-22 (Moses 2016, which names recurrent networks only as related work, and two oscillation analyses in which CTC means communication through coherence); none is a prior decoder with either design. Outside the population and cited by the target as the design's source: LipNet [[5]](#ref-5) (lip video, prior) and Deep Speech (audio). Later CTC decoders: [[10]](#ref-10) (scalp EEG), [[9]](#ref-9) and [[6]](#ref-6) (intracortical). Read at the deciding passage: [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5) (priors); [[9]](#ref-9), [[6]](#ref-6), [[10]](#ref-10), [[2]](#ref-2) (state of the art, [later]). Known-item recall 1.0 (3 of 3 neural decoders the target cites with source text: Deng 2010, Martin 2016, Herff 2015).

**M12 imagined-speech-neural-test-partition-and-artifact-controls.** Inclusion rule: the topic table's population (electrophysiological decoders of imagined, covert or inner speech) first public before 2016-11-22: Suppes 1997, Deng 2010, Leuthardt 2011, Pei 2011, Torres-Garcia 2012, Martin 2014, Ikeda 2014, Martin 2016, Yoshimura 2016, Mohanchandra 2016, plus DaSalla 2009 (no source text, unclassified). Narrower than the M06 setting because the target imitates imagined-speech trials; overt and heard-speech decoders are left out. Design compared: test trials kept apart from training trials (k-fold, leave-one-out, fixed partition, odd/even split or online test) against recycling the same trials. Counts: topic table 6,960 slot-filled unique studies and 309 pattern match unique studies (all years); target-time population 11 prior unique studies, 10 classified at the passage that states the split, 10 of 10 keep test trials apart, 0 recycle them. Read at the deciding passage: [[7]](#ref-7), [[11]](#ref-11), [[12]](#ref-12), [[8]](#ref-8) (priors); [[2]](#ref-2) (state of the art, [later]). Known-item recall 1.0 (2 of 2 imagined-speech decoders the target cites with source text).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wang, K., Wang, X., Li, G. “Simulation Experiment of BCI Based on Imagined Speech EEG Decoding.” *arXiv preprint (cs.HC)*, 2017. doi:[10.48550/arXiv.1705.07771](https://doi.org/10.48550/arXiv.1705.07771). arXiv:[1705.07771](https://arxiv.org/abs/1705.07771). Target; arXiv v1 2017-05-22, the only version. [wiki: arxiv-1705.07771](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1705.07771/article.md)
2. <a id="ref-2"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “Continuous Silent Speech Recognition using EEG.” *arXiv preprint*, 2020. arXiv:[2002.03851](https://arxiv.org/abs/2002.03851). Later; CTC decoder on real silent-reading EEG; cites the target as synthetic-data precedent. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/continuous-silent-speech-recognition-using-eeg) [wiki: arxiv-2002.03851](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2002.03851/article.md)
3. <a id="ref-3"></a>Herff, C., Heger, D., de Pesters, A., Telaar, D., Brunner, P., Schalk, G., et al. “Brain-to-text: decoding spoken phrases from phone representations in the brain.” *Frontiers in Neuroscience*, 2015, 9, 217. doi:[10.3389/fnins.2015.00217](https://doi.org/10.3389/fnins.2015.00217). Prior; target ref. [11]; audio-aligned phone labels for ECoG. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain-to-text-decoding-spoken-phrases-from-phone-representations-in-the-brain) [wiki: doi-10.3389-fnins.2015.00217](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2015.00217/article.md) [wiki: pmc-4464168-brain2text](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4464168-brain2text/article.md) [wiki: pmc-4464168-brain2text15](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4464168-brain2text15/article.md)
4. <a id="ref-4"></a>Moses, D. A., Mesgarani, N., Leonard, M. K., Chang, E. F. “Neural speech recognition: continuous phoneme decoding using spatiotemporal representations of human cortical activity.” *Journal of Neural Engineering*, 2016, 13(5), 056004. doi:[10.1088/1741-2560/13/5/056004](https://doi.org/10.1088/1741-2560/13/5/056004). Prior; Viterbi decoding with an n-gram phoneme model from ECoG. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neural-speech-recognition-continuous-phoneme-decoding-using-spatiotemporal-representations-of-human) [wiki: pmc-5031534-phoneme](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5031534-phoneme/article.md) [wiki: pmc-5031534-nsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5031534-nsr/article.md)
5. <a id="ref-5"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior; target ref. [14]; CNN-recurrent network with CTC for lipreading. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
6. <a id="ref-6"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An Accurate and Rapidly Calibrating Speech Neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609–618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). Later; intracortical attempted speech, 125,000-word vocabulary. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md) [wiki: doi-10.1056-NEJMoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-NEJMoa2314132/article.md)
7. <a id="ref-7"></a>Deng, S., Srinivasan, R., Lappas, T., D'Zmura, M. “EEG classification of imagined syllable rhythm using Hilbert spectrum methods.” *Journal of Neural Engineering*, 2010, 7(4), 046006. doi:[10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006). Prior; target ref. [9]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-classification-of-imagined-syllable-rhythm-using-hilbert-spectrum-methods) [wiki: doi-10.1088-1741-2560-7-4-046006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-4-046006/article.md)
8. <a id="ref-8"></a>Martin, S., Brunner, P., Iturrate, I., Millán, J. d. R., Schalk, G., Knight, R. T., et al. “Word pair classification during imagined speech using direct brain recordings.” *Scientific Reports*, 2016, 6, 25803. doi:[10.1038/srep25803](https://doi.org/10.1038/srep25803). Prior; target ref. [10]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/word-pair-classification-during-imagined-speech-using-direct-brain-recordings) [wiki: doi-10.1038-srep25803](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-srep25803/article.md) [wiki: pmc-4863149-wordpair](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4863149-wordpair/article.md) [wiki: pmc-4863149-ecog-word-pairs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4863149-ecog-word-pairs/article.md) [wiki: pmc-pmc4863149](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc4863149/article.md)
9. <a id="ref-9"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620, 1031–1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). Later; RNN with CTC, intracortical attempted speech. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md)
10. <a id="ref-10"></a>Krishna, G., Han, Y., Tran, C., Carnahan, M., Tewfik, A. H. “State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG.” *arXiv preprint*, 2019. arXiv:[1908.05743](https://arxiv.org/abs/1908.05743). Later; CTC on real EEG recorded during spoken and heard sentences. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/state-of-the-art-speech-recognition-using-eeg-and-towards-decoding-of-speech-spectrum-from-eeg) [wiki: arxiv-1908.05743-eegasr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.05743-eegasr/article.md)
11. <a id="ref-11"></a>Pei, X., Barbour, D. L., Leuthardt, E. C., Schalk, G. “Decoding vowels and consonants in spoken and imagined words using electrocorticographic signals in humans.” *Journal of Neural Engineering*, 2011, 8(4), 046028. doi:[10.1088/1741-2560/8/4/046028](https://doi.org/10.1088/1741-2560/8/4/046028). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-vowels-and-consonants-in-spoken-and-imagined-words-using-electrocorticographic-signals-in-h) [wiki: doi-10.1088-1741-2560-8-4-046028](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-8-4-046028/article.md) [wiki: pmc-3772685-vowelcons](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3772685-vowelcons/article.md)
12. <a id="ref-12"></a>Ikeda, S., Shibata, T., Nakano, N., Okada, R., Tsuyuguchi, N., Ikeda, K., et al. “Neural decoding of single vowels during covert articulation using electrocorticography.” *Frontiers in Human Neuroscience*, 2014, 8, 125. doi:[10.3389/fnhum.2014.00125](https://doi.org/10.3389/fnhum.2014.00125). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neural-decoding-of-single-vowels-during-covert-articulation-using-electrocorticography) [wiki: doi-10.3389-fnhum.2014.00125](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2014.00125/article.md) [wiki: pmc-3945950-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3945950-covertvowel/article.md)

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
- [`components/M06/intracranial-continuous-speech-sequence-decoder.csv`](../../components/M06/intracranial-continuous-speech-sequence-decoder.csv): M06 topic "intracranial-continuous-speech-sequence-decoder", every candidate paper with its decision (7345 slot-filled, 618 pattern match, usual design in 8, 6 read in full)
- [`components/M12/imagined-speech-neural-test-partition-and-artifact-controls.csv`](../../components/M12/imagined-speech-neural-test-partition-and-artifact-controls.csv): M12 topic "imagined-speech-neural-test-partition-and-artifact-controls", every candidate paper with its decision (6960 slot-filled, 309 pattern match, usual design in 14, 5 read in full)


## More reviews in Acoustic, whisper & wearable motion sensors

- [Effectiveness of Generative Adversarial Network for Non-Audible Murmur-to-Whisper Speech Conversion](../effectiveness-of-generative-adversarial-network-for-non-audible-murmur-to-whisper-speech-conversion/) (2018). First adversarially trained murmur-to-whisper converter: 35.67% listener WER vs 65.5% for its own baseline, but no comparison with the established GMM converter and only one speaker.
- [End-to-End Silent Speech Recognition with Acoustic Sensing](../end-to-end-silent-speech-recognition-with-acoustic-sensing/) (2021). Standard on sensing and decoding: phone-sonar phase features and an attention decoder work on 54 mouthed sentences of 29 words; the cross-user claim rests on tuning data that include the test users.
- [EarCommand: "Hearing" Your Silent Speech Commands In Ear](../earcommand-hearing-your-silent-speech-commands-in-ear/) (2022). Earphone SSI senses ear-canal deformation with inaudible in-ear echoes to recognize silently mouthed commands; abstract reports 10.02% WER on 32 word commands and 12.33% on 25 sentence commands.
- [Machine Learning Methods for Automatic Silent Speech Recognition Using a Wearable Graphene Strain Gauge Sensor](../machine-learning-methods-for-automatic-silent-speech-recognition-using-a-wearable-graphene-strain-ga/) (2022). Below the field at publication: 55% on 15 words from one throat strain gauge and one person, where EMG had reached 95.13% on 65 words. Voiced or mouthed is never stated.
- [Ultrathin crystalline-silicon-based strain gauges with deep learning algorithms for silent speech interfaces](../ultrathin-crystalline-silicon-based-strain-gauges-with-deep-learning-algorithms-for-silent-speech-in/) (2022). Eight silicon strain channels and a 3D CNN are standard; two pooled speakers and no seeds put the test behind; a held-out set reaches 56% before adaptation.
- [EchoSpeech: Continuous Silent Speech Recognition on Minimally-obtrusive Eyewear Powered by Acoustic Sensing](../echospeech-continuous-silent-speech-recognition-on-minimally-obtrusive-eyewear-powered-by-acoustic/) (2023). Glasses-mounted inaudible FMCW sonar recognizes silent speech from facial skin echoes: 4.5% WER on 31 commands and 6.1% on connected digits in 12 users, with walking/noise tests and a 73.3 mW demo.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
