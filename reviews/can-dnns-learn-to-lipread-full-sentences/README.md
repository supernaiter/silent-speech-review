# Can DNNs Learn to Lipread Full Sentences?

George Sterpu, Christian Saam, Naomi Harte. 2018 25th IEEE International Conference on Image Processing (ICIP), 2018. [doi:10.1109/ICIP.2018.8451388](https://doi.org/10.1109/ICIP.2018.8451388) · [arXiv:1805.11685](https://arxiv.org/abs/1805.11685)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read TIMIT sentences (the paper states 59 subjects) | Voiced read or broadcast speech |  | – Not applicable (No training-time task for a user.) |
| M02 Teacher signal | Viseme transcriptions derived from the phonetic transcripts | Transcript-derived unit labels |  | ● Standard (12-class map, not the comparator's 13 Neti units.) |
| M03 Train / calibrate | Corpus speaker-dependent lists (paper states 59 subjects) | Dataset speaker-dependent protocol |  | ● Standard (As in [@thangthai2017phonemes] and [@sterpu2017aam].) |
| M04 Use-time act | Voiced reading, offline | Voiced speech |  | – Not applicable (Offline study of recorded video.) |
| M05 Sensing | Frontal lip crops, 36x36 grey (also RGB, 64x64) | Frontal lip region of interest |  | ● Standard (The 30-degree view is unused.) |
| M06 Decoding | Attention encoder-decoder on DCT or 2D CNN features; monotonic attention; joint CTC term | HMM decoding, 44 of 48 prior | 44 of 48 | ● Standard (Highest number, on unmatched labels; monotonic attention and joint CTC new to lip reading, no gain.) |
| M07 Runtime aids | Beam search, width 4; no external language model | No external language model |  | ● Standard (The learnt sentence prior stands in for one.) |
| M08 Output | 12 viseme classes | Viseme accuracy |  | ● Standard (No word-level result.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Dataset speaker-dependent lists, SA sentences removed | Dataset speaker-dependent lists |  | ● Standard (Sentences repeated across speakers are not separated.) |
| M12 Evaluation | One run per system; zero-input control | One accuracy per system |  | ● Standard (Zero-input control; no sentence-type split.) |
| M13 Hardware & limits | Not stated | Not stated |  | ✕ Not reported (No compute or latency figures.) |

</details>

## Verdict

On speaker-dependent TCD-TIMIT sentence lip reading, the paper's 66.27% viseme accuracy was the highest reported, 19.66 points above the best earlier system, a DNN-HMM without a language model at 46.61% [[1]](#ref-1), but on its own 12-class viseme map with SA sentences removed rather than the comparator's 13 Neti units, and no later study reports this measure <!--calc-->. The changed component, the decoder, is standard: attention encoder-decoders already read sentences from lips [[2]](#ref-2), and the two additions new to lip reading, monotonic attention and a joint CTC term, raised no accuracy (Table 1). The strongest confound is the authors' own control: a decoder fed only zeros scores 45.87%, 0.74 points short of the earlier best, so much of the margin is a learnt sentence prior on a split whose sentences recur across speakers [[3]](#ref-3) <!--calc-->. The claim that the network "actually" learns to lipread holds in the form the zero-input control supports (15.65 points from DCT video), not through the per-viseme comparison offered for it <!--calc-->.

## Against the field, component by component

### M06 Decoding: attention encoder-decoder for sentence lip reading

**Usual approach:** Before the paper, 44 of 48 sentence-level lip-reading decoders used HMM-family decoding, including every earlier TCD-TIMIT system [[4]](#ref-4), [[1]](#ref-1), [[5]](#ref-5); 3 trained a neural model with CTC [[6]](#ref-6), [[7]](#ref-7) and 1 used an attention encoder-decoder [[2]](#ref-2) (Appendix).

**State of the art:** On TCD-TIMIT viseme accuracy the paper's 66.27% is the latest report; the group's later work scores characters [[3]](#ref-3). For sentence lip reading generally, the best visual-only result on public labelled data is 17.6% WER on LRS3 [[8]](#ref-8) ([later], 2026), and 12.8% is reported with large non-public training data [[9]](#ref-9) ([later], 2023).

With DCT features the encoder-decoder lifts the HMM baseline from 31.59% to 61.52%; the 2D CNN adds 5.55 points over the DCT BiLSTM (66.27% vs 60.72%, Table 1) <!--calc-->. Against the earlier best the gain is 19.66 points absolute and 42% relative, but the two results are not on matched labels or lists: the comparator scores 13 Neti units on 1,736 test utterances [[1]](#ref-1), while the paper uses a 12-class map whose two largest classes cover 52.56% of tokens (Sec. 4), drops SA sentences and gives no test count <!--calc-->.

No earlier lip reader in the 48 used monotonic attention or a joint CTC-attention loss (Appendix); WLAS proposed a monotonic constraint and online decoding as future work [[2]](#ref-2), which the target credits (Sec. 4), and [concurrent] LCANet [[10]](#ref-10) and Petridis et al. [[11]](#ref-11) combine CTC with attention. Neither addition raised accuracy: monotonic attention gave 61.58% against 61.52%, the joint term 61.18% at its single weight of 0.2, a weighting the authors themselves call possibly unsuited (Sec. 4) <!--calc-->. The joint term mainly aided convergence: systems L and O trained only with it. Verdict: standard: the highest number, but on unmatched labels, and the new components carry no measured gain.

### M12 Evaluation: what the margin measures

**Usual approach:** Earlier TCD-TIMIT decoders report one viseme accuracy per system without a language model, against a corpus baseline of 34.54% [[1]](#ref-1), or with a bigram worth about 3.4 points [[4]](#ref-4) <!--calc-->; none removes the video.

**State of the art:** The authors' 2020 study separates sx sentences, spoken by about seven speakers each, from si sentences read by one speaker, and calls the pooled error rate misleading in its speaker-independent tests [[3]](#ref-3) ([later], 2020); no viseme-accuracy result with that split exists.

Without video the decoder scores 45.87%, 10.87 points above the HMM with a bigram (35%) <!--calc-->. In the speaker-dependent partition the sx test sentences are already seen in training under other speakers [[3]](#ref-3), so the prior is partly memorised text. The visual contribution is 15.65 points for DCT and 20.40 for the best CNN system over zero input, not the 34.68 points over HMM baseline A that the per-viseme analysis implies <!--calc-->. Verdict: standard; the control is a strength, the missing sentence-type split is the gap.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read TIMIT sentences (the paper states 59 subjects) | Voiced read or broadcast speech | – | not applicable |
| M02 Training-only supervision | Viseme transcriptions derived from the phonetic transcripts | Transcript-derived unit labels | – | standard |
| M03 Training and adaptation | Corpus speaker-dependent lists (paper states 59 subjects) | Dataset speaker-dependent protocol | – | standard |
| M04 Use-time action | Voiced reading, offline | Voiced speech | – | not applicable |
| M05 Sensors | Frontal lip crops, 36x36 grey (also RGB, 64x64) | Frontal lip region of interest | – | standard |
| M06 Processing and decoding | Attention encoder-decoder on DCT or 2D CNN features; monotonic attention; joint CTC term | HMM decoding, 44 of 48 prior (44) | 66.27% viseme accuracy, this paper; no later report on this measure | standard |
| M07 Lexicon and LM | Beam search, width 4; no external language model | No external language model | – | standard |
| M08 Output | 12 viseme classes | Viseme accuracy | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Dataset speaker-dependent lists, SA sentences removed | Dataset speaker-dependent lists | – | standard |
| M12 Evaluation | One run per system; zero-input control | One accuracy per system | – | standard |
| M13 Device and cost | Not stated | Not stated | – | not reported |

## Where the claims outrun the evidence

- "Not only learning the language model, but actually learning to lipread" (Abstract) rests on Table 2, which compares system K with HMM baseline A, not with zero-input system D. Its two largest gains, +73.50 for Lips relaxed narrow opening and +56.17 for Tongue up or down, are the two classes the decoder emits before it uses the video, together 52.56% of occurrences (Sec. 4).
- "The first successful application of online and monotonic attention to lipreading" (Sec. 4) holds for monotonic attention (Appendix), but nothing online is measured: no latency, whole-utterance beam search (Sec. 3.2).

## What the field needs next

- M12: report sx and si sentences separately, with the zero-input control.
- M06: sweep the CTC weight beyond 0.2 with repeated seeds.
- M06: measure streaming latency of monotonic attention with a unidirectional encoder.

## Questions for the authors

- How many speakers and test utterances remain after removing the SA sentences (the group's 2017 baseline used 56 speakers [[4]](#ref-4)), and are the lists those behind the 46.61% comparator?
- Is the 12-class map in Table 2 the same as the Neti units behind the 46.61%?
- Which checkpoint is scored, and how were iteration counts and convergence decided without a development set?
- How many runs per system were trained, and what is their spread?

## Appendix: literature search

**M06 / sentence-lipreading-sequence-objective.** Inclusion rule: sentence-level lip-reading, VSR and AVSR decoders of the topic's 633-study keyword population (pattern match, unique studies, main text; 7,345 slot-filled unique studies scanned), plus the decoder the target cites that the population misses, dated against [[12]](#ref-12), arXiv v1 (2018-05): prior before 2017-11, [concurrent] 2017-11 to 2018-11, [later] after; year-only 2017 items dated by venue month. Excluded: human perception or neuroscience studies, phonetic analyses without a decoder, reviews, corpus papers, enhancement, separation, synchronisation and keyword spotting, and isolated-word or phrase classifiers. Prior decoders: 48 (pattern match, one design label per study): HMM family 44, CTC 3, attention encoder-decoder 1, joint CTC and attention 0, monotonic attention 0. [Concurrent] decoders: 12, of which 2 combine CTC with attention [[10]](#ref-10), [[11]](#ref-11). Absence check: 804 studies with text first public before 2017-11 naming lip reading or audio-visual speech recognition, searched for the phrases "monotonic attention", "hard monotonic" and "online monotonic" and for joint or hybrid CTC-attention wording: 0 matches for monotonic attention, 1 for joint CTC-attention, a reference to audio ASR only; the WLAS proposal of a monotonic constraint as future work [[2]](#ref-2) uses other wording. Known-item recall of the keyword population: 4 of 5 sentence-level decoders cited by the target (0.8); the missed one [[1]](#ref-1) was added. Same-group prior: [[4]](#ref-4). Papers read at the matching passage: [[1]](#ref-1), [[4]](#ref-4), [[2]](#ref-2), [[6]](#ref-6), [[7]](#ref-7), [[5]](#ref-5) (prior); [[10]](#ref-10), [[11]](#ref-11) ([concurrent]); [[3]](#ref-3), [[8]](#ref-8), [[9]](#ref-9) ([later]). The topic table records 22 further reads made for other reviews.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Thangthai, K., Bear, H. L., Harvey, R. “Comparing Phonemes and Visemes with DNN-based Lipreading.” *Workshop on Lip-Reading using Deep Learning Methods, British Machine Vision Conference (BMVC)*, 2017. arXiv:[1805.02924](https://arxiv.org/abs/1805.02924). Prior; best earlier speaker-dependent TCD-TIMIT viseme accuracy (46.61%), cited by the target as [4]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/comparing-phonemes-and-visemes-with-dnn-based-lipreading) [wiki: arxiv-1805.02924](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.02924/article.md)
2. <a id="ref-2"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). Prior; attention encoder-decoder for sentence lip reading. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md)
3. <a id="ref-3"></a>Sterpu, G., Saam, C., Harte, N. “How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2020, 28, 1052-1064. doi:[10.1109/TASLP.2020.2980436](https://doi.org/10.1109/TASLP.2020.2980436). arXiv:[2004.08250](https://arxiv.org/abs/2004.08250). Later; same group; repeated sx sentences in TCD-TIMIT. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/how-to-teach-dnns-to-pay-attention-to-the-visual-modality-in-speech-recognition) [wiki: arxiv-2004.08250](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2004.08250/article.md)
4. <a id="ref-4"></a>Sterpu, G., Harte, N. “Towards Lipreading Sentences with Active Appearance Models.” *The 14th International Conference on Auditory-Visual Speech Processing (AVSP)*, 2017. doi:[10.21437/AVSP.2017-14](https://doi.org/10.21437/AVSP.2017-14). arXiv:[1805.11688](https://arxiv.org/abs/1805.11688). Prior; same group; DCT + HMM baseline (31.59%), cited by the target as [2]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-lipreading-sentences-with-active-appearance-models) [wiki: isca-sterpu17_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sterpu17_avsp/article.md) [wiki: arxiv-1805.11688](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.11688/article.md)
5. <a id="ref-5"></a>Thangthai, K., Harvey, R. “Improving Computer Lipreading via DNN Sequence Discriminative Training Techniques.” *Interspeech 2017*, 2017, 3657-3661. doi:[10.21437/Interspeech.2017-106](https://doi.org/10.21437/Interspeech.2017-106). Prior. [wiki: isca-thangthai17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_lipread/article.md) [wiki: isca-thangthai17-dnnsdt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17-dnnsdt/article.md) [wiki: isca-thangthai17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_interspeech/article.md) [wiki: isca-thangthai17_lipdnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_lipdnn/article.md)
6. <a id="ref-6"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior; CTC sentence lip reading on GRID. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
7. <a id="ref-7"></a>Sanabria, R., Metze, F., De La Torre, F. “Robust End-to-End Deep Audiovisual Speech Recognition.” *arXiv preprint*, 2016. arXiv:[1611.06986](https://arxiv.org/abs/1611.06986). Prior. [wiki: arxiv-1611.06986](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.06986/article.md)
8. <a id="ref-8"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Later; lowest LRS3 visual-only WER with public labelled data, hybrid CTC/attention. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/pay-attention-to-ctc-fast-and-robust-pseudo-labelling-for-unified-speech-recognition) [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
9. <a id="ref-9"></a>Chang, O., Liao, H., Serdyuk, D., Shah, A., Siohan, O. “Conformer is All You Need for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10136-10140. doi:[10.1109/ICASSP48485.2024.10446532](https://doi.org/10.1109/ICASSP48485.2024.10446532). arXiv:[2302.10915](https://arxiv.org/abs/2302.10915). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/conformers-are-all-you-need-for-visual-speech-recognition) [wiki: arxiv-2302.10915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.10915/article.md)
10. <a id="ref-10"></a>Xu, K., Li, D., Cassimatis, N., Wang, X. “LCANet: End-to-End Lipreading with Cascaded Attention-CTC.” *IEEE International Conference on Automatic Face and Gesture Recognition (FG)*, 2018, 548-555. doi:[10.1109/FG.2018.00088](https://doi.org/10.1109/FG.2018.00088). arXiv:[1803.04988](https://arxiv.org/abs/1803.04988). Concurrent; cascaded attention-CTC decoder. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lcanet-end-to-end-lipreading-with-cascaded-attention-ctc) [wiki: arxiv-1803.04988](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1803.04988/article.md)
11. <a id="ref-11"></a>Petridis, S., Stafylakis, T., Ma, P., Tzimiropoulos, G., Pantic, M. “Audio-Visual Speech Recognition With A Hybrid CTC/Attention Architecture.” *2018 IEEE Spoken Language Technology Workshop (SLT)*, 2018, 513-520. doi:[10.1109/SLT.2018.8639643](https://doi.org/10.1109/SLT.2018.8639643). arXiv:[1810.00108](https://arxiv.org/abs/1810.00108). Concurrent; hybrid CTC/attention. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-with-a-hybrid-ctc-attention-architecture) [wiki: arxiv-1810.00108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.00108/article.md)
12. <a id="ref-12"></a>Sterpu, G., Saam, C., Harte, N. “Can DNNs Learn to Lipread Full Sentences?.” *2018 25th IEEE International Conference on Image Processing (ICIP)*, 2018, 16-20. doi:[10.1109/ICIP.2018.8451388](https://doi.org/10.1109/ICIP.2018.8451388). arXiv:[1805.11685](https://arxiv.org/abs/1805.11685). Target. [concurrent] [wiki: arxiv-1805.11685](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.11685/article.md)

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
- [`components/M06/sentence-lipreading-sequence-objective.csv`](../../components/M06/sentence-lipreading-sequence-objective.csv): M06 topic "sentence-lipreading-sequence-objective", every candidate paper with its decision (7345 slot-filled, 633 pattern match, usual design in 291, 6 read in full)


## More reviews in Lip & face video

- [Audio-Visual Speech Recognition with a Hybrid CTC/Attention Architecture](../audio-visual-speech-recognition-with-a-hybrid-ctc-attention-architecture/) (2018). No earlier sentence-level AVSR study trains hybrid CTC/attention (0 of 32), but no CTC- or attention-only result, LRW under the no-external-data claim, a lone run: standard.
- [Audio-visual speech-processing system for Polish applicable to human-computer interaction](../audio-visual-speech-processing-system-for-polish-applicable-to-human-computer-interaction/) (2018). Level with the author's own uncited 2015 result on the same corpus: 79% of Polish phrases at 0 dB against 76%, but the audio-only baseline differs and the fusion ranking has no spread.
- [Building Large-vocabulary Speaker-independent Lipreading Systems](../building-large-vocabulary-speaker-independent-lipreading-systems/) (2018). Level with the best TCD-TIMIT lip reader of 2018 (53.83% word accuracy, unseen speakers); the 68% from longer language models likely reflects sentences shared across speakers.
- [Deep Audio-Visual Speech Recognition](../deep-audio-visual-speech-recognition/) (2018). LRS2-BBC outlasts the models: the CTC vs seq2seq comparison is confounded, the 22-point gain is not attributable to the new architecture, and test speaker overlap is unreported.
- [Deep Learning for Lip Reading using Audio-Visual Information for Urdu Language](../deep-learning-for-lip-reading-using-audio-visual-information-for-urdu-language/) (2018). No shared measure: the paper reports no lip-reading result on its new Urdu corpus, only 62% audio word accuracy with no stated split; the visual network was never trained.
- [Deep Lip Reading: a comparison of models and an online application](../deep-lip-reading-a-comparison-of-models-and-an-online-application/) (2018). Standard: first CTC and Transformer lip readers side by side on LRS2, but objective and architecture are confounded and runs single; online decoding lacks partial-hypothesis accuracy and ms delay.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
