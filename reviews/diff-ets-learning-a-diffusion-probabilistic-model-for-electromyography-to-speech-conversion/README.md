# Diff-ETS: Learning a Diffusion Probabilistic Model for Electromyography-to-Speech Conversion

Ren, Z., Scheck, K., Hou, Q., van Gogh, S., Wand, M., Schultz, T. · IEEE EMBC 2024 · 2024 · [doi:10.1109/EMBC53108.2024.10781553](https://doi.org/10.1109/EMBC53108.2024.10781553) · [arXiv:2405.08021](https://arxiv.org/abs/2405.08021)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Silent and audible reading of book sentences (one speaker) | Recorded articulation |  | ● Standard (Gaddy and Klein corpus.) |
| M02 Teacher signal | Audible-speech mel targets transferred to silent EMG by DTW, training only | Voiced-audio targets transferred by DTW |  | ● Standard (As in Gaddy and Klein 2021.) |
| M03 Train / calibrate | Encoder trained on one speaker; diffusion pretrained with Grad-TTS on LJSpeech, then fine-tuned or trained jointly | Per-speaker training |  | ● Standard (Text-to-speech pretraining only on the diffusion side.) |
| M04 Use-time act | Silent articulation | Silent articulation |  | ● Standard (Gaddy benchmark condition.) |
| M05 Sensing | 8-channel monopolar facial EMG, 1 kHz | Facial sEMG montage |  | ● Standard (Gaddy corpus.) |
| M06 Decoding | Score-based diffusion refines EMG-predicted mel spectrograms before a frozen HiFi-GAN | Spectral target vocoded directly, no diffusion stage | 15 of 15 | ▲ Ahead (Ahead by design: no diffusion stage in 15 earlier EMG systems (Appendix); MOS gain in all six variants; WER 30.0% to 32.1%; video-to-speech used diffusion earlier.) |
| M07 Runtime aids | Open vocabulary, no lexicon or language model | Open-vocabulary synthesis, no LM |  | ● Standard (No use-time text.) |
| M08 Output | One voice, pretrained HiFi-GAN | One output voice |  | ● Standard (Vocoder training data not stated.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Gaddy benchmark transcripts and test split | Benchmark transcripts |  | ● Standard (Test-utterance count not stated.) |
| M12 Evaluation | Whisper medium.en WER and CER, LSD, FAD, 10-listener MOS; one trained model per variant | Benchmark WER, one run |  | ● Standard (Encoder baseline weaker than the released Gaddy and Klein model; ground-truth WER 2.9% here vs 4.47% in the SU-E2S scoring.) |
| M13 Hardware & limits | Offline; latency trade-off claimed, no timing reported | Offline lab study |  | ✕ Not reported (No inference time or parameter count for any number of reverse steps.) |

</details>

## Verdict

On the one measure it shares with earlier work, Diff-ETS [[1]](#ref-1) was below the best at publication and is further behind today: its best system scores 32.1% WER (Whisper medium.en) on the Gaddy and Klein silent test set, against 25.74% for Gaddy and Klein's released model scored with the same recognizer on the same utterances in SU-E2S [[2]](#ref-2), and 11.89% for the [later] GETS [[3]](#ref-3) today. Its headline, naturalness MOS 3.70 against 3.19 for its own encoder (Table I), is the first diffusion gain reported for EMG-to-speech, so the refinement stage is ahead by design for EMG (Appendix), although video-to-speech had used diffusion months before [[4]](#ref-4), [[5]](#ref-5). The gain costs intelligibility: every diffusion variant raises WER over the encoder, from 30.0% to between 32.1% and 35.2%, as the authors report (§III-C). The strongest confound is the baseline: the encoder that diffusion improves is about 4 points worse than the released Gaddy and Klein model (4.26, from a scoring with 4.47% ground-truth WER against 2.9% here)<!--calc-->, and only the diffusion side receives LJSpeech pretraining, so the size of the gain on a strong encoder is open. The latency trade-off claimed in §IV is not timed (§III-C, Table I).

## Against the field, component by component

### M06 Decoding: diffusion refinement of EMG-predicted mel spectrograms

**Usual approach:** None of the 15 earlier surface-EMG synthesis systems (Appendix) places a diffusion stage between encoder and vocoder; 14 map EMG to spectral features for a vocoder or select recorded speech units, as Gaddy and Klein do [[6]](#ref-6), and one predicts soft speech units [[2]](#ref-2).

**State of the art:** At publication the best result on this test set with the same recognizer was 25.74% WER [[2]](#ref-2); today it is 11.89% WER (2026; Whisper-medium) from a [later] diffusion generator steered by a recognizer pretrained on LRS2 and LRS3 [[3]](#ref-3), 20.2 points below Diff-ETS<!--calc-->.

The claim that "this work proposes the first usage of diffusion-based models for ETS" (§I) holds for EMG: none of the 15 earlier systems and neither concurrent one uses diffusion (Appendix). Across signals it fails: LipVoicer [[4]](#ref-4) conditioned a diffusion model on silent video eleven months earlier, and DiffV2S [[5]](#ref-5) described itself as the "first time to utilize the diffusion model in video-to-speech synthesis"; the paper cites neither, though its own reference Diff-E [[7]](#ref-7) applied diffusion to imagined-speech EEG classification.

Against its own encoder, naturalness MOS rises by 16% relative (3.19 to 3.70) and FAD falls from 0.089 to 0.042, while WER rises by 7% relative (30.0% to 32.1%)<!--calc-->. The two sides are not training-matched: only the diffusion model receives LJSpeech pretraining and 2,000 further epochs (§III-B).

Verdict: ahead by design: none of the 15 earlier EMG synthesis systems has a diffusion stage (Appendix); the naturalness gain repeats across all six variants, two training schemes and three step counts (Table I), on one speaker; video-to-speech is the closest prior.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent and audible reading of book sentences (one speaker) | Recorded articulation | – | standard |
| M02 Training-only supervision | Audible-speech mel targets transferred to silent EMG by DTW, training only | Voiced-audio targets transferred by DTW | – | standard |
| M03 Training and adaptation | Encoder trained on one speaker; diffusion pretrained with Grad-TTS on LJSpeech, then fine-tuned or trained jointly | Per-speaker training | – | standard |
| M04 Use-time action | Silent articulation | Silent articulation | – | standard |
| M05 Sensors | 8-channel monopolar facial EMG, 1 kHz | Facial sEMG montage | – | standard |
| M06 Processing and decoding | Score-based diffusion refines EMG-predicted mel spectrograms before a frozen HiFi-GAN | Spectral target vocoded directly, no diffusion stage (15) | 11.89% WER, silent EMG, Gaddy test set, Whisper-medium, LRS2/LRS3-pretrained guidance recognizer [[3]](#ref-3) | ahead |
| M07 Lexicon and LM | Open vocabulary, no lexicon or language model | Open-vocabulary synthesis, no LM | – | standard |
| M08 Output | One voice, pretrained HiFi-GAN | One output voice | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Gaddy benchmark transcripts and test split | Benchmark transcripts | – | standard |
| M12 Evaluation | Whisper medium.en WER and CER, LSD, FAD, 10-listener MOS; one trained model per variant | Benchmark WER, one run | – | standard |
| M13 Device and cost | Offline; latency trade-off claimed, no timing reported | Offline lab study | – | not reported |

## Where the claims outrun the evidence

- "Diff-ETS significantly improved speech naturalness over the baseline" (Abstract): the baseline encoder scores 30.0% WER (Table I), while the released (June 2022 repository) Gaddy and Klein model scores 25.74% and SU-E2S 26.29% with Whisper medium.en on the same silent test utterances (SU-E2S [[2]](#ref-2), reprinted in the [later] dissertation [[8]](#ref-8)), and 25.12% in a [later] Whisper-medium re-scoring [[9]](#ref-9). The two scorings differ on ground truth (2.9% here, 4.47% in SU-E2S), but the gap exceeds that. We infer two causes, a tenfold lower learning rate than Gaddy and Klein's (§III-B; [[6]](#ref-6)) and a HiFi-GAN of unstated training data; a weaker encoder leaves diffusion more to repair.
- The MOS test (10 listeners, 15 samples per model, Mann-Whitney U; §III-B, Table I) treats repeated ratings as independent and leaves differences among diffusion variants (3.57 to 3.70) untested.
- The temperature of 3.5 was chosen with predicted UTMOS scores "in our preliminary study" (§III-C); the data used for that choice are not named.
- The latency and performance trade-off (§I, §IV) rests on no timing, real-time factor or parameter count; between 50 and 1,000 steps MOS moves by 0.10 (Table I)<!--calc-->.
- The authors' explanation of the WER increase, ignored phonemes (§III-C), is untested.

## What the field needs next

- M06: run the diffusion stage on the strongest available encoder and condition it on predicted phonemes or text, as GETS later did with recognizer text [[3]](#ref-3), to show naturalness and intelligibility rising together.
- M12: human transcription alongside ASR, a listener model with listener and item effects, and repeated training runs.
- M13: real-time factor and parameter count per number of reverse steps.

## Questions for the authors

- How many test utterances were synthesized, and were all of them silent EMG?
- On which data was the temperature of 3.5 selected with UTMOS?
- On which corpus and voice was the frozen HiFi-GAN trained?
- Why does the encoder score 30.0% WER against 25.74% for the released model?

## Appendix: literature search

- Population for M06: surface-EMG speech synthesis systems first public before 2023-11 (target first public 2024-05, arXiv v1); prior, [concurrent] and [later] decided by first-public month (concurrent 2023-11 to 2024-11); versions merged by title. Of the 69 keyword candidates of the topic table, 9 are included as prior, 13 merged as versions, 1 concurrent system and 1 concurrent exclusion, 19 later and 25 excluded (recognition only, other signals, reviews, speech-to-EMG); 6 earlier systems are added from the topic population and the target's reference list, three of them outside the collection (Diener et al. 2015, IJCNN; Scheck et al. 2023 and Ren et al. 2023, ITG Speech Communication), characterised from the target's account of them. Included: 15; intermediate spectral or unit selection 14, soft speech units 1; diffusion stage 0 of 15. Concurrent EMG systems with a diffusion stage: 0 of 2. Search for diffusion terms in the main text of the 12 included systems held in the collection and the SU-E2S paper: 0 of 13 texts. Keyword matches for diffusion terms together with EMG terms over all source texts of the collection: no earlier EMG synthesis system: 27 texts match, the target and 26 others; the 4 first public before 2024-05 are neuroscience abstracts, a review and two drift-diffusion models of behaviour, none an EMG synthesizer. Cross-signal priors with diffusion: video-to-speech, 2 ([[4]](#ref-4), [[5]](#ref-5)). Known-item recall: 1.0 (3 of 3 EMG synthesis systems the target cites that are in the collection).
- M06 emg-to-speech-intermediate-target (topic table). Inclusion rule: surface-EMG speech synthesis classified by the intermediate target before the waveform (spectral, self-supervised units, articulatory features, text or phonemes); recognition-only, auxiliary-EMG and review studies excluded; versions once. Slot-filled 7,345 unique studies; pattern match 54 unique studies; all-years usual design spectral acoustic target, 37 of 54 (pattern match); at the target's time, no diffusion stage, 15 of 15 (confirmed). Read in full for this review: [[6]](#ref-6), [[8]](#ref-8) (as the reprint of [[2]](#ref-2)), [[4]](#ref-4), [[5]](#ref-5), [[3]](#ref-3), target. Other works examined for this topic table: [[10]](#ref-10) [later], [[11]](#ref-11) [later], [[12]](#ref-12). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Ren, Z., Scheck, K., Hou, Q., van Gogh, S., Wand, M., Schultz, T. “Diff-ETS: Learning a Diffusion Probabilistic Model for Electromyography-to-Speech Conversion.” *Proc. IEEE EMBC 2024*, 2024, 1–4. doi:[10.1109/EMBC53108.2024.10781553](https://doi.org/10.1109/EMBC53108.2024.10781553). arXiv:[2405.08021](https://arxiv.org/abs/2405.08021). Target. [wiki: arxiv-2405.08021](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.08021/article.md)
2. <a id="ref-2"></a>Scheck, K., Schultz, T. “Multi-Speaker Speech Synthesis from Electromyographic Signals by Soft Speech Unit Prediction.” *Proc. ICASSP 2023*, 2023, 1–5. doi:[10.1109/ICASSP49357.2023.10097120](https://doi.org/10.1109/ICASSP49357.2023.10097120). Prior; SU-E2S.
3. <a id="ref-3"></a>Lee, J., Lee, J., Lee, K. “GETS: Guiding EMG-to-Speech Synthesis via Silent Speech Recognition.” *Proc. Interspeech 2026*, 2026. doi:[10.21437/Interspeech.2026-1938](https://doi.org/10.21437/Interspeech.2026-1938). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/gets-guiding-emg-to-speech-synthesis-via-silent-speech-recognition) [wiki: isca-lee26r_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee26r_interspeech/article.md)
4. <a id="ref-4"></a>Yemini, Y., Shamsian, A., Bracha, L., Gannot, S., Fetaya, E. “LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading.” *Proc. ICLR 2024*, 2024. doi:[10.48550/arXiv.2306.03258](https://doi.org/10.48550/arXiv.2306.03258). arXiv:[2306.03258](https://arxiv.org/abs/2306.03258). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipvoicer-generating-speech-from-silent-videos-guided-by-lip-reading) [wiki: arxiv-2306.03258](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.03258/article.md)
5. <a id="ref-5"></a>Choi, J., Hong, J., Ro, Y. M. “DiffV2S: Diffusion-based Video-to-Speech Synthesis with Vision-guided Speaker Embedding.” *Proc. IEEE/CVF ICCV 2023*, 2023, 7778–7787. doi:[10.1109/ICCV51070.2023.00718](https://doi.org/10.1109/ICCV51070.2023.00718). arXiv:[2308.07787](https://arxiv.org/abs/2308.07787). [wiki: cvf23-choi_diffv2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-choi_diffv2s/article.md) [wiki: arxiv-2308.07787-diffv2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.07787-diffv2s/article.md)
6. <a id="ref-6"></a>Gaddy, D., Klein, D. “An Improved Model for Voicing Silent Speech.” *Proc. ACL-IJCNLP 2021 (Short Papers)*, 2021, 175–181. doi:[10.18653/v1/2021.acl-short.23](https://doi.org/10.18653/v1/2021.acl-short.23). arXiv:[2106.01933](https://arxiv.org/abs/2106.01933). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-improved-model-for-voicing-silent-speech) [wiki: arxiv-2106.01933](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.01933/article.md) [wiki: doi-10.18653-v1-2021.acl-short.23](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2021.acl-short.23/article.md)
7. <a id="ref-7"></a>Kim, S., Lee, Y., Lee, S., Lee, S. “Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG.” *Proc. Interspeech 2023*, 2023, 1159–1163. doi:[10.21437/Interspeech.2023-1381](https://doi.org/10.21437/Interspeech.2023-1381). arXiv:[2307.14389](https://arxiv.org/abs/2307.14389). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/diff-e-diffusion-based-learning-for-decoding-imagined-speech-eeg) [wiki: isca-kim23g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim23g_interspeech/article.md) [wiki: arxiv-2307.14389](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.14389/article.md)
8. <a id="ref-8"></a>Scheck, K. “Personalizing Myoelectric Silent Speech Interfaces via Cross-Speaker Training and Voice Timbre Control.” *University of Bremen (dissertation)*, 2026. doi:[10.26092/elib/5498](https://doi.org/10.26092/elib/5498). Reprints SU-E2S [ICASSP 2023]; used as its text. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/personalizing-myoelectric-silent-speech-interfaces-via-cross-speaker-training-and-voice-timbre-contr) [wiki: doi-10.26092-elib.5498](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.26092-elib.5498/article.md)
9. <a id="ref-9"></a>Han, D., Hwang, I., Lee, J., Lee, J., Lee, K. “TAP-ETS: Time Aligned Phoneme Guiding for EMG-to-Speech Synthesis.” *Proc. Interspeech 2026*, 2026, 3610–3614. doi:[10.21437/Interspeech.2026-3485](https://doi.org/10.21437/Interspeech.2026-3485). [later] [wiki: isca-han26f-tapets](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-han26f-tapets/article.md)
10. <a id="ref-10"></a>Wu, P., Yu, B., Scheck, K., Black, A. W., Krishnapriyan, A. S., Chen, I. Y., et al. “Deep Speech Synthesis from Multimodal Articulatory Representations.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2412.13387](https://doi.org/10.48550/arXiv.2412.13387). arXiv:[2412.13387](https://arxiv.org/abs/2412.13387). [later] [wiki: arxiv-2412.13387](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.13387/article.md)
11. <a id="ref-11"></a>Gowda, H. T., Miller, L. M. “Non-invasive electromyographic speech neuroprosthesis: a geometric perspective.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2502.05762](https://doi.org/10.48550/arXiv.2502.05762). arXiv:[2502.05762](https://arxiv.org/abs/2502.05762). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/non-invasive-electromyographic-speech-neuroprosthesis-a-geometric-perspective) [wiki: arxiv-2502.05762](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.05762/article.md)
12. <a id="ref-12"></a>Metzger, S. L., Littlejohn, K. T., Silva, A. B., Moses, D. A., Seaton, M. P., Wang, R., et al. “A high-performance neuroprosthesis for speech decoding and avatar control.” *Nature*, 2023, 620, 1037–1046. doi:[10.1038/s41586-023-06443-4](https://doi.org/10.1038/s41586-023-06443-4). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control) [wiki: doi-10.1038-s41586-023-06443-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06443-4/article.md) [wiki: pmc-10826467-avatarnp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10826467-avatarnp/article.md)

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
- [`components/M06/emg-to-speech-intermediate-target.csv`](../../components/M06/emg-to-speech-intermediate-target.csv): M06 topic "emg-to-speech-intermediate-target", every candidate paper with its decision (7345 slot-filled, 54 pattern match, usual design in 37, 4 read in full)


## More reviews in Surface EMG

- [A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition](../a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition/) (2024). Standard throughout: the LLM merge of ten seeded EMG decoders follows acoustic N-best LLM correction; crossCon and LibriSpeech gains are validation-only. Headline 12.2% is a selected ensemble.
- [Deep Speech Synthesis from Multimodal Articulatory Representations](../deep-speech-synthesis-from-multimodal-articulatory-representations/) (2024). Best result at publication for speech from one speaker's vocal-tract MRI (33.4% WER vs 69.5%), but half the gain comes from the new pipeline, not the multi-sensor pre-training it highlights.
- [Geometry of orofacial neuromuscular signals: speech articulation decoding using surface electromyography](../geometry-of-orofacial-neuromuscular-signals-speech-articulation-decoding-using-surface-electromyography/) (2024). Tracking muscle activity through each silent code word improves letter shortlists. The experiment leaves first-choice accuracy and corrected typing speed open.
- [Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data](../scaling-law-in-neural-data-non-invasive-speech-decoding-with-175-hours-of-eeg-data/) (2024). Scaling curve from one participant without seeds (training, behind); EOG/EMG fed to the EEG encoder as a contamination test (evaluation, standard); headline top-10 from the unaugmented model.
- [A Parallel Ultra-Low Power Silent Speech Interface based on a Wearable, Fully-dry EMG Neckband](../a-parallel-ultra-low-power-silent-speech-interface-based-on-a-wearable-fully-dry-emg-neckband/) (2025). Below earlier silent EMG results (68% on 8 commands, one volunteer); the first worn EMG band dry throughout with reported results, but accuracy fell to 54% after re-donning.
- [A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations](../a-silent-speech-decoding-system-from-eeg-and-emg-with-heterogenous-electrode-configurations/) (2025). Pooled EEG/EMG pretraining lifts 64-word accuracy, but each test subject's training sessions, the patient's included, are in pretraining; the coordinate kernel is neither new nor best.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
