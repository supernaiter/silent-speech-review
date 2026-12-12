# A Diffusion Network Approach to Visual Speech Recognition

Javier R. Movellan, Paul Mineiro. Auditory-Visual Speech Processing (AVSP 1999), 1999. [ISCA Archive](https://www.isca-archive.org/avsp_1999/movellan99_avsp.html)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Tulips1: 12 speakers, digits one to four, voiced | Small read-word corpora of the time |  | ● Standard (–) |
| M02 Teacher signal | Word labels only | Word or unit labels only |  | ● Standard (–) |
| M03 Train / calibrate | Per-word maximum likelihood; likelihood and gradient from 20 sampled hidden paths | Per-word maximum-likelihood generative models |  | ● Standard (As for word HMMs.) |
| M04 Use-time act | Voiced digits; only the video is used | Voiced speech, video only |  | ● Standard (–) |
| M05 Sensing | Mouth-only grey video, 30 frames/s (Tulips1) | Mouth-region camera video |  | ● Standard (–) |
| M06 Decoding | Per-word diffusion network (continuous-state stochastic recurrent network) on Luettin lip features | HMM-family word or unit models | 13 of 25 | ● Standard (Transfer of the authors' model; new among lip readers with a known decoder (Appendix).) |
| M07 Runtime aids | Closed set of four words, argmax over word likelihoods | Closed-set word decision |  | ● Standard (–) |
| M08 Output | One of four digit words | Isolated words or units |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (–) |
| M10 Correction | None (offline) | None |  | – Not applicable (–) |
| M11 Eval reference | Tulips1 word labels | Corpus word labels |  | ● Standard (–) |
| M12 Evaluation | 12-fold leave-one-speaker-out, 96 utterances, best network, HMM numbers quoted | Leave-one-speaker-out on Tulips1, one accuracy, no interval | 5 of 7 | ● Standard (Margins of one to four utterances in 96.) |
| M13 Hardware & limits | Training about 10 times the HMM time; test time about equal | Not usually reported |  | ● Standard (–) |

</details>

## Verdict

On speaker-independent Tulips1 digit lip-reading (four words, 12 held-out speakers, 96 test utterances), the paper's 91.7% [[1]](#ref-1) was below the best earlier result, 94.8% from word HMMs on normalised mouth pixels [[2]](#ref-2), itself a best-of-grid figure three utterances ahead<!--calc-->, which no later matched result in the Appendix exceeds. The one changed component, the decoder (M06), is a per-word diffusion network, a recurrent network with continuous stochastic hidden state that none of the 21 earlier lip readers with a known decoder uses (Appendix); it stays standard: the model is the authors' own, continuous-state stochastic models already existed in acoustic recognition [[3]](#ref-3), and it is shown on one corpus. Against the label-matched HMM on the same lip-contour and intensity features the lead is 91.7% against 90.6%, one utterance in 96<!--calc-->, inside the 84.4-95.7% interval a later study gives for the same 91.7%, which it attributes to the group's NIPS 2000 follow-up [[4]](#ref-4). The 82.3% shape-only baseline matches neither shape figure of the cited ICSLP 1996 paper, 83.33% (outer contour) and 81.25% (inner and outer contour, the paper's own features) [[5]](#ref-5). The claim that diffusion networks "outperformed the best HMMs" therefore does not hold beyond one to four test utterances (Table 1); the authors' own caution that the results "should be interpreted with care" is the accurate reading.

## Against the field, component by component

### M06 Decoder: continuous-state stochastic recurrent network

**Usual approach:** 13 of the 25 earlier lip-reading decoders (Appendix) are HMM-family models, including both Tulips1 systems the paper is measured against [[5]](#ref-5), [[2]](#ref-2); 6 are MLPs or TDNNs, 1 a template matcher, 1 a deterministic recurrent network, 4 unstated. The paper keeps the HMM recipe around the decoder (one generative model per word, argmax over log-likelihoods) and makes the hidden state continuous and stochastic.

**State of the art:** 94.8% (1998) [[2]](#ref-2), 3.1 points above the paper<!--calc-->, from a front-end change, not a decoder change, and itself the best of a block-size and iteration grid on the test folds (Figs. 3-4); the best [later] matched result is 92.7% (2007, optical flow with an HMM) [[4]](#ref-4).

The model comes from the authors' own earlier diffusion-network papers (its references 10-11), and a stochastic linear system with continuous hidden state was already an acoustic word model [[3]](#ref-3), so the contribution is the transfer to lip reading (Appendix). Next to the front end the effect is small: 9 against 8 errors in 96, a relative 11%<!--calc-->, while normalising the input of an unchanged HMM gave "an error rate reduction of 76%" (Sec. 5) [[2]](#ref-2). Standard: a transferred design shown on one corpus with one best-of network.

### M12 Evaluation: margins on 96 test utterances

**Usual approach:** 5 of the 7 earlier Tulips1 decoders use the same 12-fold leave-one-speaker-out protocol (Appendix), and neither Luettin et al. nor Vanegas et al. reports an interval or test [[5]](#ref-5), [[2]](#ref-2).

**State of the art:** unchanged protocol; a [later] Tulips1 study (2007) attaches 95% intervals to every system (Table 5.7) [[4]](#ref-4).

This undoes the conclusion "In all cases the diffusion networks outperformed the best HMMs using equivalent visual preprocessing". With shape and intensity the margin is 88 against 87 correct utterances<!--calc-->; with shape only it is three utterances against the quoted 82.3% and four against the cited paper's 81.25% for the same inner and outer contour (Table 1) [[5]](#ref-5), which still lacks the paper's mouth-corner scale feature<!--calc-->. All three are best-of selections on the test speakers: Table 1 reports "the best obtained diffusion network", and Luettin et al. reach 90.6% with "only the first few best" features (Sec. 7), apparently ranked on the same folds (Figs. 3-4), as is Vanegas et al.'s grid point. Standard protocol, but its margins are no evidence for the decoder.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Tulips1: 12 speakers, digits one to four, voiced | Small read-word corpora of the time | – | standard |
| M02 Training-only supervision | Word labels only | Word or unit labels only | – | standard |
| M03 Training and adaptation | Per-word maximum likelihood; likelihood and gradient from 20 sampled hidden paths | Per-word maximum-likelihood generative models | – | standard |
| M04 Use-time action | Voiced digits; only the video is used | Voiced speech, video only | – | standard |
| M05 Sensors | Mouth-only grey video, 30 frames/s (Tulips1) | Mouth-region camera video | – | standard |
| M06 Processing and decoding | Per-word diffusion network (continuous-state stochastic recurrent network) on Luettin lip features | HMM-family word or unit models (13) | 94.8% Tulips1, HMM on normalised mouth pixels [[2]](#ref-2) | standard |
| M07 Lexicon and LM | Closed set of four words, argmax over word likelihoods | Closed-set word decision | – | standard |
| M08 Output | One of four digit words | Isolated words or units | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Tulips1 word labels | Corpus word labels | – | standard |
| M12 Evaluation | 12-fold leave-one-speaker-out, 96 utterances, best network, HMM numbers quoted | Leave-one-speaker-out on Tulips1, one accuracy, no interval (5) | Same protocol; 95% intervals per system, Tulips1 (2007) [[4]](#ref-4) | standard |
| M13 Device and cost | Training about 10 times the HMM time; test time about equal | Not usually reported | – | standard |

## Where the claims outrun the evidence

- The abstract says diffusion networks "outperformed the results obtained with the best hidden Markov models"; the best Tulips1 HMM then reached 94.8% [[2]](#ref-2), which the paper does not cite; only the body's "equivalent visual preprocessing" version holds.
- The abstract motivates the model by "continuous state dynamics" and continuous paths, yet no run compares a discrete-state model of matched size, and the number of nodes per network is not given [[1]](#ref-1).

## What the field needs next

- M06: diffusion network, HMM and recurrent network on the same features and folds, matched in size, with a paired test.
- M06 with M05: the diffusion network over the normalised pixel blocks of Vanegas et al. [[2]](#ref-2), to see whether front-end and decoder gains add.
- M12: a held-out-speaker test with several hundred utterances.

## Questions for the authors

- How many hidden nodes, and how many runs stand behind "the best obtained" network?
- Which publication reports the 82.3% shape-only HMM? It matches the outer-contour intensity entry (82.29%) of reference 7, not a shape entry.
- What are the per-speaker correct counts for both systems?

## Appendix: literature search

Population for both topics: visual or audio-visual speech recognisers first public before 1999-02. Candidates: 112 collection records whose title or component text names lip reading, speechreading, visual or audio-visual speech, visemes, the mouth or Tulips1, dated 1999 or earlier or undated (the 18 undated ones checked and later), plus the paper's 13 references and the earlier outside-collection lip readers of the M06 topic table, merged by real title. Decisions: 15 collection records included; 97 excluded (perception, clinical, synthesis, articulatory modelling, tracking, speaker identification, [later], three [concurrent] recognisers, the paper's two records). With 10 outside the collection (5 cited by the paper, among them Luettin's thesis and EUSIPCO paper, Gray et al. 1997 and Movellan 1995, both HMMs per their own papers; the same group's 1998 audio-visual fusion paper; Rabi and Lu 1998, labelled from its abstract; three earlier entries of the topic table), the prior population is 25. Dated against the paper (1999-08): prior before 1999-02, [concurrent] 1999-02 to 2000-02, [later] after.

**M06, lipreading-temporal-model-and-feature-learning.** Topic table counts: 7,345 slot-filled unique studies, 975 unique keyword matches of the record pattern; its earlier usual approach (HMM classifier, 113 of 159 keyword matches) covers decoders first public before 2015-07. Inclusion rule for this review: each of the 25 prior decoders labelled by decoder family. Design labels (confirmed, unique studies): HMM family 13, non-recurrent network 6 (Bregler and Konig 1994 as a TDNN per Gray et al.), template classifier 1, deterministic recurrent network 1, not stated 4; continuous-state stochastic dynamics 0 of the 21 with a known decoder. Out of setting: [[3]](#ref-3). Absence check over the whole collection, main text: 358 records match continuous-state, stochastic-differential, diffusion-network, linear-dynamical or Kalman terms, 59 of them lip-related, none dated before 1999-02 other than the paper's two records. Known-item recall: 4 of 4 (1.0). State of the art: [[2]](#ref-2); [later] [[4]](#ref-4) (its 91.7% row cites the group's NIPS 2000 follow-up); [concurrent] [[6]](#ref-6).

**M12, lipreading-speaker-dependence-protocol.** Topic table counts: 6,960 slot-filled unique studies, 975 unique keyword matches. Inclusion rule for this review: the 7 of the 25 prior decoders that evaluate on Tulips1, labelled by partition and by whether an interval or test is reported. Leave-one-speaker-out over 12 speakers: 5 of 7 (2 read, 2 Luettin works by the paper's own statement, Movellan 1995 by its listing with the same experiment in [[4]](#ref-4), Table 5.7); not stated: 2; interval or test reported: 0 of the 2 read. Known-item recall: as for M06, 4 of 4 (1.0).

Papers read besides the target: [[5]](#ref-5), [[2]](#ref-2); [[4]](#ref-4) and [[6]](#ref-6) read at the matching passage.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Movellan, J. R., Mineiro, P. “A Diffusion Network Approach to Visual Speech Recognition.” *Proc. Auditory-Visual Speech Processing (AVSP 1999)*, 1999. <https://www.isca-archive.org/avsp_1999/movellan99_avsp.html> Target. [wiki: avsp99-movellan99_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/avsp99-movellan99_avsp/article.md) [wiki: isca-movellan99_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-movellan99_avsp/article.md)
2. <a id="ref-2"></a>Vanegas, O., Tanaka, A., Tokuda, K., Kitamura, T. “HMM-based visual speech recognition using intensity and location normalization.” *Proc. 5th International Conference on Spoken Language Processing (ICSLP 1998)*, 1998. doi:[10.21437/ICSLP.1998-270](https://doi.org/10.21437/ICSLP.1998-270). Prior; best earlier Tulips1 leave-one-speaker-out result (94.8%). [wiki: isca-vanegas98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-vanegas98_icslp/article.md)
3. <a id="ref-3"></a>Digalakis, V., Rohlicek, J. R., Ostendorf, M. “ML estimation of a stochastic linear system with the EM algorithm and its application to speech recognition.” *IEEE Transactions on Speech and Audio Processing*, 1993, 1(4), 431–442. doi:[10.1109/89.242489](https://doi.org/10.1109/89.242489). Prior, outside the lip-reading setting; continuous-state stochastic model as an acoustic recogniser.
4. <a id="ref-4"></a>Makkook, M. A. “A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition.” *MASc thesis, University of Waterloo*, 2007. <http://hdl.handle.net/10012/3065> Later; Tulips1 results with 95% intervals (Table 5.7). [later] [wiki: oa-W2257285929](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2257285929/article.md)
5. <a id="ref-5"></a>Luettin, J., Thacker, N. A., Beet, S. W. “Speechreading using shape and intensity information.” *Proc. 4th International Conference on Spoken Language Processing (ICSLP 1996)*, 1996. doi:[10.21437/ICSLP.1996-15](https://doi.org/10.21437/ICSLP.1996-15). Prior; cited by the target as [7]; HMMs on Tulips1 shape and intensity features. [wiki: isca-luettin96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-luettin96_icslp/article.md)
6. <a id="ref-6"></a>Baldwin, J. F., Martin, T. P., Saeed, M. “Automatic Computer Lip-Reading using Fuzzy Set Theory.” *Proc. Auditory-Visual Speech Processing (AVSP 1999)*, 1999. <https://www.isca-archive.org/avsp_1999/baldwin99_avsp.html> Concurrent; Tulips1 fuzzy-rule recogniser. [concurrent] [wiki: isca-baldwin99_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-baldwin99_avsp/article.md)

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
- [`components/M06/lipreading-temporal-model-and-feature-learning.csv`](../../components/M06/lipreading-temporal-model-and-feature-learning.csv): M06 topic "lipreading-temporal-model-and-feature-learning", every candidate paper with its decision (7345 slot-filled, 975 pattern match, usual design in 113, 6 read in full)
- [`components/M12/lipreading-speaker-dependence-protocol.csv`](../../components/M12/lipreading-speaker-dependence-protocol.csv): M12 topic "lipreading-speaker-dependence-protocol", every candidate paper with its decision (6960 slot-filled, 975 pattern match, usual design in 52, 1 read in full)


## More reviews in Lip & face video

- [Estimation of speech acoustics from visual speech features: A comparison of linear and non-linear models](../estimation-of-speech-acoustics-from-visual-speech-features-a-comparison-of-linear-and-non-linear-mod/) (1999). No matched benchmark at the time (r = 0.55 to 0.64, one speaker); later linear results are level. First to compare static and velocity lip input; the network dates from 1989; split unclear.
- [Audio-Visual Speech Modeling for Continuous Speech Recognition](../audio-visual-speech-modeling-for-continuous-speech-recognition/) (2000). Best result of its time on continuous M2VTS digits (1.2% clean error vs 2.6% before), but the margin comes from a stronger acoustic model, not from fusion or the asynchrony modelling of the title.
- [Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system](../labeling-audio-visual-speech-corpora-and-training-an-ann-hmm-audio-visual-speech-recognition-system/) (2000). First results on a new one-speaker number corpus (4.0% audio, 35.1% video-only error); the automatic labelling was not new and is judged only by downstream error rates.
- [Stream weight optimization of speech and lip image sequence for audio-visual speech recognition](../stream-weight-optimization-of-speech-and-lip-image-sequence-for-audio-visual-speech-recognition/) (2000). One speaker's Japanese words: 55 to 56 points over audio-only in heavy noise, all from the video stream; no gain in clean speech, and the weight estimator is never compared with other methods.
- [A hybrid ANN/HMM audio-visual speech recognition system](../a-hybrid-ann-hmm-audio-visual-speech-recognition-system/) (2001). Babble-noise results on a one-speaker number corpus (21.4% error at -6 dB against 22.1% video-only); the automatic audio-video weight is fitted and tested on the same noises.
- [Comparing audio- and a-posteriori-probability-based stream confidence measures for audio-visual speech recognition](../comparing-audio-and-a-posteriori-probability-based-stream-confidence-measures-for-audio-visual-speec/) (2001). Entropy, voicing and dispersion weights land 4.45%, 4.81% and 5.91% above a hand-set optimum; no paired test establishes the order, and all values are fitted and scored on the same noises.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
