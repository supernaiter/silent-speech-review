# Style Modeling for Multi-Speaker Articulation-to-Speech

Miseul Kim, Zhenyu Piao, Jihyun Lee, Hong-Goo Kang. ICASSP 2023, pp. 1-5. DOI [10.1109/ICASSP49357.2023.10095404](https://doi.org/10.1109/ICASSP49357.2023.10095404); arXiv [2312.13603](https://arxiv.org/abs/2312.13603).


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | R e a d   s e n t e n c e s ,   H a s k i n s   c o r p u s ,   8   s p e a k e r s | Read sentences |  | ● Standard (Corpus of [@cao2022speaker].) |
| M02 Teacher signal | P a i r e d   a u d i o ;   p i t c h   a n d   e n e r g y   t a r g e t s | Paired audio |  | ● Standard (Auxiliary losses only.) |
| M03 Train / calibrate | S p e a k e r   l a b e l   p l u s   E M A - d e r i v e d   s t y l e   e m b e d d i n g | Reference-audio speaker embedding, 7 of 9 | 7 of 9 | ● Standard (Label and EMA-derived vectors existed [@oneata2021speaker; @katsurada2020speaker].) |
| M04 Use-time act | V o c a l i z e d   s p e e c h ,   t w o   r a t e s | Vocalized speech |  | ● Standard (Silent use untested.) |
| M05 Sensing | S i x   E M A   s e n s o r s ,   3 - D | Six-sensor EMA |  | ● Standard (Corpus sensors.) |
| M06 Decoding | C o n f o r m e r   t o   m e l ,   H i F i - G A N | Parametric vocoder, 11 of 14 | 11 of 14 | ● Standard (Carries most of the gain.) |
| M07 Runtime aids | S p e a k e r   l a b e l   a t   u s e   t i m e | None or reference audio |  | ● Standard (Seen speakers only.) |
| M08 Output | W a v e f o r m   i n   t h e   s p e a k e r ' s   v o i c e | Vocoded speech |  | ● Standard (–) |
| M09 Confirmation | N o n e | None |  | – Not applicable (Offline.) |
| M10 Correction | N o n e | None |  | – Not applicable (Offline.) |
| M11 Eval reference | N o   n a t u r a l   o r   v o c o d e d   r e f e r e n c e | Natural-speech reference |  | ✕ Not reported (CER has no anchor.) |
| M12 Evaluation | S p l i t   a n d   r u n s   n o t   s t a t e d | Held-out sentences per speaker |  | ✕ Not reported (Ablation steps lack spread.) |
| M13 Hardware & limits | L a b o r a t o r y   E M A | Laboratory EMA |  | ● Standard (Offline.) |

</details>

## Verdict

The paper reports 6.436 dB mel-cepstral distortion (MCD) and 26.01% ASR character error rate (CER) for eight-speaker synthesis from articulography (EMA) on the Haskins corpus, against 6.809 dB and 31.14% for its own retrained baseline [[1]](#ref-1), but it shares no measure with earlier work: the earlier results on this corpus, best 6.52 dB MCD over 13 cepstra on 50 held-out sentences per speaker with one model per target speaker [[2]](#ref-2), cannot be ranked against a paper that states neither its MCD definition nor its split, and no later study in the Appendix population reports a matched number. Both changed components are standard: a shared multi-speaker EMA model with a speaker vector computed from the EMA itself already existed [[3]](#ref-3), and the neural vocoder follows the three most recent of 14 earlier EMA or PMA synthesizers with a stated vocoder (Appendix). Of the 0.373 dB MCD gain over the baseline, the new generator gives 0.296 dB and the title's style embedding 0.038 dB, while the style embedding raises CER from 25.68% to 26.01% <!--calc-->. The claims that both embeddings are "definitely effective" (Sec. 5.2) and that the style embedding "exactly captures" speaker style (Sec. 5.3) outrun table rows without repeated runs or spread and one plotted sentence.

## Against the field, component by component

### M03 Training: speaker and style conditioning

**Usual approach:** Of 9 earlier synthesizers that drive one model shared across speakers from a non-acoustic signal with a speaker input, 7 took that input from reference audio, typically x-vectors [[4]](#ref-4), one of them also testing a learned per-speaker identity vector [[5]](#ref-5), and 2 derived it from the signal itself, from ultrasound [[6]](#ref-6) or EMA [[3]](#ref-3) (Appendix). The paper feeds a one-hot label plus a time-varying style embedding computed from EMA and trained against pitch and energy targets that are dropped at inference (Sec. 3.3).

**State of the art:** The closest result is the 2020 EMA d-vector, which lowered the best MCD by 0.19 dB on the 28 training speakers of 32 and did not help the 4 unseen ones [[3]](#ref-3); the paper's speaker label gains 0.039 dB and its style embedding 0.038 dB, each about a fifth of that on another corpus, so the ratio is indicative only <!--calc-->.

The paper faults the time-averaged d-vector (Sec. 2.1) but runs no time-averaged variant. CER worsens with the style embedding, a decline the authors report themselves and attribute to prosody variation (Sec. 5.2). Pitch and energy are shown only for one sentence (Fig. 3), whereas an earlier EMA synthesizer reported F0 error over its test subset, 10.49 Hz RMSE [[7]](#ref-7). The label also limits use to the eight training speakers (Sec. 3). Verdict: standard; both the label and the signal-derived design existed before, and the pitch- and energy-supervised variant shows no measurable gain.

### M06 Processing: conformer generator and neural vocoder

**Usual approach:** 11 of 14 earlier EMA or PMA synthesizers with a stated design regressed parametric vocoder features; the 3 with a neural vocoder are the most recent [[8]](#ref-8), [[2]](#ref-2), [[9]](#ref-9) (Appendix). The paper uses mel targets with HiFi-GAN pre-trained on LJSpeech and fine-tuned on Haskins (Sec. 4.2), and replaces the baseline's transformer, adapted from EMG-to-speech [[10]](#ref-10), with an integration block and 8 conformer blocks (Sec. 3).

**State of the art:** No multi-speaker EMA result shares a measure with this paper. The best single-speaker EMA intelligibility is 6.67% ASR word error rate on MNGU0 with F0 and loudness inputs (2024) [[11]](#ref-11) [later], on another corpus and speaker setting.

This component, not the title one, produces the result. With no speaker or style input, the new generator (integration block plus conformer) moves CER from 31.14% to 26.62% and MCD from 6.809 to 6.513 dB, 88% of the CER gain and 79% of the MCD gain of the full system <!--calc-->. The authors credit the conformer themselves (Sec. 5.2), but whether the baseline gets a speaker input is not stated, the yardstick is their own retrained baseline (Sec. 4.2), and the listening test scores only the full system against it (Table 1), so the MOS rise from 2.67 to 3.24 is not attributable to either component. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read sentences, Haskins corpus, 8 speakers | Read sentences | – | standard |
| M02 Training-only supervision | Paired audio; pitch and energy targets | Paired audio | – | standard |
| M03 Training and adaptation | Speaker label plus EMA-derived style embedding | Reference-audio speaker embedding, 7 of 9 (7) | – | standard |
| M04 Use-time action | Vocalized speech, two rates | Vocalized speech | – | standard |
| M05 Sensors | Six EMA sensors, 3-D | Six-sensor EMA | – | standard |
| M06 Processing and decoding | Conformer to mel, HiFi-GAN | Parametric vocoder, 11 of 14 (11) | – | standard |
| M07 Lexicon and LM | Speaker label at use time | None or reference audio | – | standard |
| M08 Output | Waveform in the speaker's voice | Vocoded speech | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | No natural or vocoded reference | Natural-speech reference | – | not reported |
| M12 Evaluation | Split and runs not stated | Held-out sentences per speaker | – | not reported |
| M13 Device and cost | Laboratory EMA | Laboratory EMA | – | standard |

## Where the claims outrun the evidence

- "Definitely effective" (Sec. 5.2) rests on MCD steps of 0.039 and 0.038 dB reported without repeated runs, spread or significance test (Table 2) <!--calc-->; without a run spread they cannot be told from training noise.
- The split is not stated (Secs. 4.1-4.3). Each Haskins speaker read the same 720 sentences at a normal and a fast rate [[2]](#ref-2), so a random split can leak test sentences, read at the other rate or by other speakers, into training.
- No natural or vocoded reference is scored (Table 1, Table 2), so the CER mixes synthesis and ASR errors.
- The laryngectomee motivation (Sec. 1) is tested on vocalized speech of typical, seen speakers only.

## What the field needs next

- M03: repeated runs of the ablation with a time-averaged EMA d-vector as in [[3]](#ref-3), plus test-set pitch and energy errors.
- M12: a published sentence-disjoint Haskins split with a fixed MCD definition, comparable with [[2]](#ref-2).
- M04: a test on silently articulated EMA.
- M07: style inferred from EMA alone, without the label, on held-out speakers.

## Questions for the authors

- Which sentences form the test set, and are their repetitions or other speakers' readings in training? How much do scores vary across runs?
- Is the baseline one model pooled over the eight speakers?
- How is MCD computed, and what CER does the ASR give on natural speech?
- Was HiFi-GAN fine-tuned on audio that includes test sentences?

## Appendix: literature search

**M03, topic speaker-embedding-conditioning.** Inclusion rule: synthesizers that generate speech audio from a non-acoustic speech signal (articulatory imaging, EMA or PMA, EMG, lip or face video) with one model shared across speakers and a speaker or style input to the decoder, classified by where that input comes from at use time (reference audio, speaker label, input signal); recognition-only systems, enhancement or separation with audio input, conversion from acoustic input and synthesis without any speaker input (including pooled multi-speaker training without one) excluded; every decoder the target cites decided; versions counted once; prior = first public before 2022-11, [concurrent] 2022-11 to 2023-11. Counts: 1,526 slot-filled, 42 pattern match (unique studies); 68 candidate records decided (56 from the topic table plus the target's cited decoders and the target). Prior population at the target's date: 9 unique systems, confirmed: reference audio 7, derived from the input signal 2 (EMA d-vector [[3]](#ref-3), ultrasound x-vector network [[6]](#ref-6)), speaker label 1 as a second tested variant of a reference-audio system [[5]](#ref-5). [concurrent]: 6 systems (speaker label 2, input signal 2, reference audio 2). Read in full or at the deciding passage: [[3]](#ref-3), [[6]](#ref-6), [[4]](#ref-4), [[5]](#ref-5). Known-item recall 1.0 (3 of 3 earlier systems with a speaker input checked in their text).

**M06, topic articulography-to-speech-synthesis.** Inclusion rule: speech synthesizers driven by measured point-tracking articulography (EMA or PMA) that generate a waveform; inversion, talking heads, text-to-speech, recognizers, model-only articulatory synthesizers and estimators without a waveform stage excluded; versions merged; prior = first public before 2022-11. Counts: 7,345 slot-filled, 69 pattern match (unique studies); all 76 candidate records decided plus 7 works outside the keyword candidates (the target's citations and earlier dated studies). Prior population: 32 unique studies; vocoder stated in an available text for 14: parametric 11, neural 3 [[8]](#ref-8), [[2]](#ref-2), [[9]](#ref-9); 18 without available text. Read at the deciding passage: [[2]](#ref-2), [[9]](#ref-9), [[7]](#ref-7). Known-item recall 1.0 (the 3 waveform-generating EMA synthesizers the target cites that are in the collection).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Kim, M., Piao, Z., Lee, J., Kang, H. “Style Modeling for Multi-Speaker Articulation-to-Speech.” *ICASSP 2023 - 2023 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10095404](https://doi.org/10.1109/ICASSP49357.2023.10095404). arXiv:[2312.13603](https://arxiv.org/abs/2312.13603). Target; arXiv v1 21 December 2023. [wiki: arxiv-2312.13603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.13603/article.md)
2. <a id="ref-2"></a>Cao, B., Wisler, A., Wang, J. “Speaker Adaptation on Articulation and Acoustics for Articulation-to-Speech Synthesis.” *Sensors*, 2022, 22(16), 6056. doi:[10.3390/s22166056](https://doi.org/10.3390/s22166056). [wiki: doi-10.3390-s22166056](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22166056/article.md)
3. <a id="ref-3"></a>Katsurada, K., Richmond, K. “Speaker-Independent Mel-Cepstrum Estimation from Articulator Movements Using D-Vector Input.” *Interspeech 2020*, 2020, 3176-3180. doi:[10.21437/Interspeech.2020-1630](https://doi.org/10.21437/Interspeech.2020-1630).
4. <a id="ref-4"></a>Ribeiro, M. S., Sanger, J., Zhang, J., Eshky, A., Wrench, A., Richmond, K., et al. “TaL: A Synchronised Multi-Speaker Corpus of Ultrasound Tongue Imaging, Audio, and Lip Videos.” *Proc. IEEE Spoken Language Technology Workshop (SLT)*, 2021. doi:[10.1109/SLT48900.2021.9383619](https://doi.org/10.1109/SLT48900.2021.9383619). arXiv:[2011.09804](https://arxiv.org/abs/2011.09804). [wiki: arxiv-2011.09804](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.09804/article.md) [wiki: doi-10.1109-slt48900.2021.9383619](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-slt48900.2021.9383619/article.md)
5. <a id="ref-5"></a>Oneata, D., Stan, A., Cucu, H. “Speaker Disentanglement in Video-to-Speech Conversion.” *arXiv preprint*, 2021. arXiv:[2105.09652](https://arxiv.org/abs/2105.09652). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-disentanglement-in-video-to-speech-conversion) [wiki: arxiv-2105.09652-spkdisent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2105.09652-spkdisent/article.md)
6. <a id="ref-6"></a>Shandiz, A. H., Tóth, L., Gosztolya, G., Markó, A., Csapó, T. G. “Neural Speaker Embeddings for Ultrasound-Based Silent Speech Interfaces.” *Interspeech 2021*, 2021, 1932-1936. doi:[10.21437/Interspeech.2021-1466](https://doi.org/10.21437/Interspeech.2021-1466). arXiv:[2106.04552](https://arxiv.org/abs/2106.04552). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neural-speaker-embeddings-for-ultrasound-based-silent-speech-interfaces) [wiki: arxiv-2106.04552](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.04552/article.md) [wiki: doi-10.21437-interspeech.2021-1466](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2021-1466/article.md) [wiki: isca-shandiz21-usspeaker](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shandiz21-usspeaker/article.md) [wiki: isca-shandiz21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shandiz21_interspeech/article.md)
7. <a id="ref-7"></a>Taguchi, F., Kaburagi, T. “Articulatory-to-Speech Conversion Using Bi-directional Long Short-term Memory.” *Interspeech 2018*, 2018, 2499-2503. doi:[10.21437/Interspeech.2018-999](https://doi.org/10.21437/Interspeech.2018-999). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/articulatory-to-speech-conversion-using-bi-directional-long-short-term-memory) [wiki: isca-taguchi18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-taguchi18_interspeech/article.md)
8. <a id="ref-8"></a>Chen, Y., Hung, K., Chuang, S., Sherman, J., Huang, W., Lu, X., et al. “EMA2S: An End-to-End Multimodal Articulatory-to-Speech System.” *2021 IEEE International Symposium on Circuits and Systems (ISCAS)*, 2021, 1-5. doi:[10.1109/ISCAS51556.2021.9401485](https://doi.org/10.1109/ISCAS51556.2021.9401485). arXiv:[2102.03786](https://arxiv.org/abs/2102.03786). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ema2s-an-end-to-end-multimodal-articulatory-to-speech-system) [wiki: arxiv-2102.03786](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.03786/article.md)
9. <a id="ref-9"></a>Wu, P., Watanabe, S., Goldstein, L., Black, A. W., Anumanchipalli, G. K. “Deep Speech Synthesis from Articulatory Representations.” *Interspeech 2022*, 2022, 779-783. doi:[10.21437/Interspeech.2022-10892](https://doi.org/10.21437/Interspeech.2022-10892). arXiv:[2209.06337](https://arxiv.org/abs/2209.06337). [wiki: arxiv-2209.06337](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.06337/article.md)
10. <a id="ref-10"></a>Gaddy, D., Klein, D. “An Improved Model for Voicing Silent Speech.” *Proceedings of the 59th Annual Meeting of the Association for Computational Linguistics and the 11th International Joint Conference on Natural Language Processing (Volume 2: Short Papers)*, 2021, 175-181. doi:[10.18653/v1/2021.acl-short.23](https://doi.org/10.18653/v1/2021.acl-short.23). arXiv:[2106.01933](https://arxiv.org/abs/2106.01933). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-improved-model-for-voicing-silent-speech) [wiki: arxiv-2106.01933](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.01933/article.md)
11. <a id="ref-11"></a>Liu, Y., Yu, B., Lin, D., Wu, P., Cho, C. J., Anumanchipalli, G. K. “Fast, High-Quality and Parameter-Efficient Articulatory Synthesis using Differentiable DSP.” *arXiv preprint*, 2024. arXiv:[2409.02451](https://arxiv.org/abs/2409.02451). [later] [wiki: arxiv-2409.02451](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.02451/article.md)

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
- [`components/M03/speaker-embedding-conditioning.csv`](../../components/M03/speaker-embedding-conditioning.csv): M03 topic "speaker-embedding-conditioning", every candidate paper with its decision (1526 slot-filled, 42 pattern match, usual design in 20, 4 read in full)
- [`components/M06/articulography-to-speech-synthesis.csv`](../../components/M06/articulography-to-speech-synthesis.csv): M06 topic "articulography-to-speech-synthesis", every candidate paper with its decision (7345 slot-filled, 69 pattern match, usual design in 40, 3 read in full)


## More reviews in Other sensors

- [Deep Speech Synthesis from MRI-Based Articulatory Representations](../deep-speech-synthesis-from-mri-based-articulatory-representations/) (2023). No earlier ASR score to compare: the first learned MRI-to-speech model fed tracked contours, at 69.2% character error on one speaker; later systems do far better. Contours never tested against images.
- [Force-induced ion generation in zwitterionic hydrogels for a sensitive silent-speech sensor](../force-induced-ion-generation-in-zwitterionic-hydrogels-for-a-sensitive-silent-speech-sensor/) (2023). No matched prior: 95% on 26 Morse-coded letters is a two-pulse switch task, not speech, with its test cohort unstated; the hydrogel's fivefold sensitivity is never tested in recognition.
- [MindSpeech: Continuous imagined speech decoding using high-density fNIRS and prompt tuning for advanced human-AI interaction](../mindspeech-continuous-imagined-speech-decoding-using-high-density-fnirs-and-prompt-tuning-for-advanc/) (2024). First fNIRS decoder to generate free text (sentence continuations); its gain over shuffled brain input is small and, corrected over seven metrics, holds for two of four participants.
- [Rethinking the Methods and Algorithms for Inner Speech Decoding and Making Them Reproducible](../rethinking-the-methods-and-algorithms-for-inner-speech-decoding-and-making-them-reproducible/) (2022). Below the best earlier result: 29.21% on six imagined words against 45.00% on the same recordings in 2021; the claimed state of the art does not hold, and the tuning gains rest on pooled-trial tests.
- [Electrode Setup for Electromyography-Based Silent Speech Interfaces: A Pilot Study](../electrode-setup-for-electromyography-based-silent-speech-interfaces-a-pilot-study/) (2025). Level with the group's earlier phone accuracy (48.42% vs best 50.54%), but channels are ranked singly on one speaker and the final eight-channel set is not tested in this paper.
- [Exploring Language Dependency in Ultrasound-to-Speech Synthesis](../exploring-language-dependency-in-ultrasound-to-speech-synthesis/) (2025). The only second-language test of an ultrasound-to-speech system: English mel error was 5-43% higher, but English was the speakers' non-native language and no listening test was run.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
