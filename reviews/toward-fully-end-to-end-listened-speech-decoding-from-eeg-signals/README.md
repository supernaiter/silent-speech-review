# Toward Fully-End-to-End Listened Speech Decoding from EEG Signals

Jihwan Lee, Aditya Kommineni, Tiantian Feng, Kleanthis Avramidis, Xuan Shi, Sudarsana Reddy Kadiri, Shrikanth Narayanan. Interspeech 2024 (first public June 2024). DOI: [10.21437/Interspeech.2024-223](https://doi.org/10.21437/Interspeech.2024-223); arXiv: [2406.08644](https://arxiv.org/abs/2406.08644)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Listening to English sentences (public N400 set) | Listening to speech stimuli |  | ● Standard (Paired EEG and stimulus audio.) |
| M02 Teacher signal | None beyond mel, KL and adversarial losses on the paired audio | Acoustic targets only |  | ● Standard (No auxiliary text or phoneme loss.) |
| M03 Train / calibrate | Pretrained VITS speech module and self-supervised EEG module, five configurations | Supervised training from scratch |  | ● Standard (Pretrained speech generator as in Neural2Speech 2023; ranking within training-run spread.) |
| M04 Use-time act | Listening | Listening |  | ● Standard (Offline perception task.) |
| M05 Sensing | 128-channel scalp EEG | Research-grade scalp EEG |  | ● Standard (Parietal and temporal subset lowers scores (Table 2).) |
| M06 Decoding | S4 EEG encoder, flow connector, HiFi-GAN | Acoustic-feature regression plus vocoder; on ECoG, a speech-latent adaptor (Neural2Speech) |  | ● Standard (Same bridge as Neural2Speech; mechanism of the M08 change.) |
| M07 Runtime aids | None | None for acoustic output |  | – Not applicable (Acoustic output only.) |
| M08 Output | Waveform from one network, no intermediate acoustic feature | Acoustic feature target; of 3 prior acoustic decoders | 3 of 3 | ● Standard (New for scalp EEG; Neural2Speech did it on listening ECoG in 2023.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Stimulus audio paired with EEG | Stimulus audio or text |  | ● Standard (Speech resampled to 22,050 Hz for the pretrained speech module.) |
| M12 Evaluation | MCD, Mel-Corr, 95% intervals over test pairs; no EEG-free reference | No EEG-free reference; of 3 prior acoustic decoders | 3 of 3 | ● Standard (Configuration ranking within the intervals; baseline an adapted envelope network.) |
| M13 Hardware & limits | Offline, public data, one A40 GPU per configuration | Offline |  | ● Standard (No runtime reported.) |

</details>

## Verdict

FESDE opened its benchmark: on held-out sentences of the N400 listening set its best configurations reach 11.45 dB MCD and 14.71 Mel-Corr against 13.00 dB and 13.27 for a VLAAI network the authors adapted to output mel spectrograms (Table 1) [[1]](#ref-1), [[2]](#ref-2); today it is superseded on that split, by 1.27 dB and 9.36 Mel-Corr points in SENSE's five-seed reruns (FESDE 11.71 dB, SENSE 10.44 dB) [[3]](#ref-3)<!--calc-->, with a 2026 thesis reporting 9.87 dB on another scorer [[4]](#ref-4). Its one changed component, waveform output with no intermediate acoustic feature (M08), is new for scalp EEG but standard: Neural2Speech had decoded listening ECoG into a speech latent rendered by HiFi-GAN in 2023 [[5]](#ref-5), a work the paper cites. The lead over the baseline pits a speech generator against a regression network with no EEG-free reference, so it does not show that the EEG shapes the output. SENSE transcribes FESDE output on N400 at a Whisper word error rate of 1.2125 [[3]](#ref-3), and on other EEG data it yields mostly "short and semantically uninformative fragments" [[6]](#ref-6). The named best configuration overlaps PT-AUDIO on MCD and trails PT-AUDIO-EEG on Mel-Corr, while a retrain of FESDE lands 0.39 dB worse [[7]](#ref-7)<!--calc-->, more than the gaps that rank the pretrained configurations.

## Against the field, component by component

### M08 Output: waveform without an intermediate acoustic feature

**Usual approach:** All 3 earlier acoustic decoders of heard speech from scalp EEG or MEG regress acoustic features: MFCC [[8]](#ref-8), MFCC turned into audio by Griffin-Lim [[9]](#ref-9), and WORLD vocoder features through an autoencoder trained on VCTK [[10]](#ref-10) (Appendix). FESDE maps EEG into a VITS speech latent decoded by HiFi-GAN in one pass (Sec. 2.1).

**State of the art:** SENSE (2026), also waveform output, reaches 10.44 dB and 28.50 over five seeds, where FESDE trails by 1.27 dB and 9.36 points; on the successor's scorer the gap is 1.66 dB and 13.13 points (10.18 against FESDE's 11.84) [[3]](#ref-3), [[7]](#ref-7)<!--calc-->. A 2026 thesis reports 9.87 dB, but copies its baseline row from the successor and scores Mel-Corr on another scale [[4]](#ref-4).

The claim that FESDE "directly generates speech waveform given respective EEG signals" as a first (Sec. 1) holds for scalp EEG: none of the 3 earlier acoustic decoders of heard speech (6 listened-speech decoders in all) skips the acoustic feature (Appendix). It does not hold for brain signals: Neural2Speech, which the paper cites, trains an adaptor from listening ECoG into a Wav2Vec2.0 latent and a pretrained HiFi-GAN generator to "decode speech waveforms from the encoded speech representations" [[5]](#ref-5), the same bridge. Audible speech from listening EEG dates to Krishna et al. 2020, via MFCC [[9]](#ref-9). No mel-target decoder with the same encoder and vocoder is trained, so the gain from skipping the acoustic feature is unmeasured. Standard.

### M12 Evaluation: intervals over test pairs, no EEG-free reference

**Usual approach:** None of the 3 earlier acoustic decoders of heard speech from scalp EEG reports a shuffled-EEG or EEG-free reference (Appendix); FESDE adds 95% intervals over test pairs (Table 1).

**State of the art:** SENSE (2026) reruns FESDE and its successor over five seeds and adds Whisper word error rate, 1.0375 for SENSE and 1.2125 for FESDE on held-out sentences, which its authors call "an open challenge" [[3]](#ref-3).

Two named conclusions rest on this evaluation. "The best performance was achieved when both of the EEG and speech modules are pre-trained separately" (Sec. 4.1): only PT-AUDIO-FZ is clearly worse (11.71 ± 0.11 dB, 12.80 ± 0.71 Mel-Corr), and the top configurations differ by 0.13 to 0.26 dB (Table 1)<!--calc-->, less than the 0.39 dB by which the successor's retrain of FESDE misses the published 11.45 dB [[7]](#ref-7)<!--calc-->. "Outperforms prior works on objective metrics" (Abstract) rests on one adapted envelope network trained for 68 epochs (Sec. 3.2) with no stated waveform path, which from-scratch VANILLA already beats by 1.33 dB<!--calc-->. Standard, as in the field, but the ranking does not follow.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to English sentences (public N400 set) | Listening to speech stimuli | – | standard |
| M02 Training-only supervision | None beyond mel, KL and adversarial losses on the paired audio | Acoustic targets only | – | standard |
| M03 Training and adaptation | Pretrained VITS speech module and self-supervised EEG module, five configurations | Supervised training from scratch | – | standard |
| M04 Use-time action | Listening | Listening | – | standard |
| M05 Sensors | 128-channel scalp EEG | Research-grade scalp EEG | – | standard |
| M06 Processing and decoding | S4 EEG encoder, flow connector, HiFi-GAN | Acoustic-feature regression plus vocoder; on ECoG, a speech-latent adaptor (Neural2Speech) | – | standard |
| M07 Lexicon and LM | None | None for acoustic output | – | not applicable |
| M08 Output | Waveform from one network, no intermediate acoustic feature | Acoustic feature target; of 3 prior acoustic decoders (3) | SENSE 10.44 dB, 28.50 Mel-Corr, five seeds, 2026 [[3]](#ref-3) | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Stimulus audio paired with EEG | Stimulus audio or text | – | standard |
| M12 Evaluation | MCD, Mel-Corr, 95% intervals over test pairs; no EEG-free reference | No EEG-free reference; of 3 prior acoustic decoders (3) | SENSE rerun of FESDE: 11.71 dB, five seeds, word error rate 1.2125, 2026 [[3]](#ref-3) | standard |
| M13 Device and cost | Offline, public data, one A40 GPU per configuration | Offline | – | standard |

## Where the claims outrun the evidence

- The conclusion says the baseline "involves an intermediate conversion to text representation" (Sec. 6), but it is VLAAI with its last layer changed to output 80-band mel spectrograms (Sec. 3.2).
- The stimuli are synthesized, gender-neutral speech [[7]](#ref-7) and the speech module starts from single-speaker LJSpeech (Sec. 3.2); held-out subjects hear training sentences yet score as held-out sentences do (11.46 against 11.45 dB, Table 1), so a sentence-average output of one synthetic voice would reach similar MCD without the EEG.
- Word spotting reaches 60.12 unweighted F1 (Table 3) with no chance level stated.

## What the field needs next

- M08: the same EEG encoder trained to a mel target with the same HiFi-GAN vocoder, against the latent bridge, scored by MCD, Mel-Corr and ASR word error rate [[3]](#ref-3).
- M12: shuffled-EEG and EEG-free outputs of every configuration over several seeds, reported beside the decoded scores [[6]](#ref-6).

## Questions for the authors

- How was the baseline's mel spectrogram turned into a waveform, or was its MCD computed from mel spectrograms directly?
- How many training runs stand behind each row of Table 1?
- What do the configurations score with EEG shuffled across sentences or replaced by noise?

## Appendix: literature search

Window: prior = first public before 2023-12; [concurrent] 2023-12 to 2024-12; [later] after 2024-12 (target first public 2024-06, arXiv:2406.08644v1). One population for both topics, taken from the topic table of decoders of listened speech from scalp EEG or MEG and appended. Inclusion rule: decoders of listened speech from scalp EEG or MEG whose output is generated language (word, character or phoneme sequence) or acoustic speech (mel spectrogram, MFCC, vocoder features, waveform); closed-set classification or retrieval, envelope-only reconstruction, attention and match-mismatch tasks, reading, production or imagery tasks, intracranial and fMRI recordings, datasets, reviews and neurophysiology studies are excluded; versions merged; works the target cites screened by the same rule. Records screened: 245 from the topic table plus 6 added here; prior studies 6: Krishna et al. 2019 [[8]](#ref-8), Krishna et al. 2019-12 (text), Krishna et al. 2020 [[9]](#ref-9) (added; listening and speaking EEG, the listening condition included), Krishna et al. 2020-05 (text), Clayton et al. 2020 [[10]](#ref-10), the MEG semantic decoder 2023 (text). [concurrent]: ConvConcatNet and the ICASSP 2024 challenge mel decoder (acoustic), NeuSpeech, MAD, NeuGPT and BrainECHO (text). Excluded and added here: Krishna et al. 2020-04 (speaking EEG only), NeuroTalk [[11]](#ref-11) (spoken and imagined EEG), video-to-speech [[12]](#ref-12) (not a brain signal), VLAAI [[2]](#ref-2) (envelope). Excluded, cited by the target: Neural2Speech [[5]](#ref-5) and Angrick et al. 2019 (intracranial), the Défossez et al. decoder (retrieval), Willett et al. and Metzger et al. (intracortical, ECoG). Same-group prior: none with acoustic output. Read in full besides the target: [[7]](#ref-7), [[3]](#ref-3), [[6]](#ref-6), [[5]](#ref-5), [[4]](#ref-4) (tables), [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11), [[12]](#ref-12), [[8]](#ref-8).

- M08, listened-speech-noninvasive-text-and-speech-output (topic table, appended). Inclusion rule: the population above; design compared: acoustic output form (acoustic feature target, with or without a vocoder, against waveform generated with no intermediate acoustic feature). Slot-filled: 3,268 unique studies; keyword matches 95 unique studies. Prior (of 6): text only 3, acoustic 3; acoustic feature target 3 of 3 (confirmed: MFCC 2, WORLD vocoder features 1; audio produced by Griffin-Lim in 1); waveform with no intermediate acoustic feature 0 of 3 acoustic decoders (6 studies in all). Whole-collection keyword check (main text) for direct waveform generation from brain recordings: 13 records, all read at the matching passage, none an earlier decoder doing it; the phrases missed Neural2Speech [[5]](#ref-5) (listening ECoG, 2023-10, cited by the target), the deciding precedent, found by screening the target's references. Other signal: video-to-speech [[12]](#ref-12) (2021-04). State of the art [[3]](#ref-3), held-out sentences, Table 1; successor [[7]](#ref-7), Table II; lowest MCD [[4]](#ref-4), Table 7.2, other scorer scale. Known-item recall of this run 1.0 (5 of 5 prior records with source text); topic table recall 0.47.
- M12, listened-speech-noninvasive-decoder-test-controls (topic table, appended). Inclusion rule: the population above; design compared: an EEG-free, shuffled or noise-input reference reported beside acoustic scores. Slot-filled: 3,268 unique studies; keyword matches 95 unique studies. Prior acoustic decoders 3: with such a reference 0 of 3 (confirmed, each read at the passage that defines its test). State of the art [[3]](#ref-3) (five-seed reruns with word error rate). Known-item recall of this run 1.0 (same seeds); topic table recall 0.47.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Lee, J., Kommineni, A., Feng, T., Avramidis, K., Shi, X., Kadiri, S. R., et al. “Toward Fully-End-to-End Listened Speech Decoding from EEG Signals.” *Interspeech*, 2024, 1500-1504. doi:[10.21437/Interspeech.2024-223](https://doi.org/10.21437/Interspeech.2024-223). arXiv:[2406.08644](https://arxiv.org/abs/2406.08644). First public as arXiv:2406.08644v1 (12 Jun 2024); Interspeech 2024. [wiki: arxiv-2406.08644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.08644/article.md) [wiki: isca-lee24c-e2eeeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee24c-e2eeeg/article.md) [wiki: isca-lee24c_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee24c_interspeech/article.md)
2. <a id="ref-2"></a>Accou, B., Vanthornhout, J., Van hamme, H., Francart, T. “Decoding of the speech envelope from EEG using the VLAAI deep neural network.” *Scientific Reports*, 2023, 13, 812. doi:[10.1038/s41598-022-27332-2](https://doi.org/10.1038/s41598-022-27332-2). Envelope decoder; adapted by the target as its mel baseline. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network) [wiki: doi-10.1038-s41598-022-27332-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-27332-2/article.md) [wiki: pmc-9842721-vlaai](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9842721-vlaai/article.md)
3. <a id="ref-3"></a>Park, J., Lee, S., Park, H., Kwon, J. “SENSE: Semantic Neural Speech Synthesis from Brain Dynamics via Spatial Graph Encoding.” *arXiv preprint*, 2026. arXiv:[2609.37601](https://arxiv.org/abs/2609.37601). N400 reruns of FESDE and this paper with five seeds. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sense-semantic-neural-speech-synthesis-from-brain-dynamics-via-spatial-graph-encoding) [wiki: arxiv-2609.37601-sense](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.37601-sense/article.md)
4. <a id="ref-4"></a>Kapoor, A. “Decoding Listened Speech From Raw EEG Signals Using Subject-Independent Embeddings and Pre-Trained Foundation Models.” *Master's thesis, University of Eastern Finland*, 2026. <https://urn.fi/urn:nbn:fi:uef-20261375> same N400 splits, baseline numbers copied from this paper. [later] [wiki: uef-20261375-listenss](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/uef-20261375-listenss/article.md) [wiki: uef-kapoor26_thesis](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/uef-kapoor26_thesis/article.md)
5. <a id="ref-5"></a>Li, J., Guo, C., Fu, L., Fan, L., Chang, E. F., Li, Y. “Neural2Speech: A Transfer Learning Framework for Neural-Driven Speech Reconstruction.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 2200-2204. doi:[10.1109/ICASSP48485.2024.10446614](https://doi.org/10.1109/ICASSP48485.2024.10446614). arXiv:[2310.04644](https://arxiv.org/abs/2310.04644). Listening ECoG; first public as arXiv:2310.04644v1 (7 Oct 2023); cited by the target as ref. [5]. [wiki: arxiv-2310.04644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.04644/article.md)
6. <a id="ref-6"></a>Bao, G., Zeng, T., Feng, J., Xue, X. “MindVoice: Reconstructing Intelligible Speech from Non-invasive Neural Signals with Pretrained Priors.” *arXiv preprint*, 2026. arXiv:[2605.31173](https://arxiv.org/abs/2605.31173). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mindvoice-reconstructing-intelligible-speech-from-non-invasive-neural-signals-with-pretrained-priors) [wiki: arxiv-2605.31173-mindvoice](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.31173-mindvoice/article.md) [wiki: arxiv-2605-31173-mindvoice](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605-31173-mindvoice/article.md)
7. <a id="ref-7"></a>Lee, J., Feng, T., Kommineni, A., Kadiri, S. R., Narayanan, S. “Enhancing Listened Speech Decoding from EEG via Parallel Phoneme Sequence Prediction.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10887915](https://doi.org/10.1109/ICASSP49660.2025.10887915). arXiv:[2501.04844](https://arxiv.org/abs/2501.04844). Same group; FESDE with an auxiliary phoneme head, same N400 splits. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/enhancing-listened-speech-decoding-from-eeg-via-parallel-phoneme-sequence-prediction) [wiki: arxiv-2501.04844](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04844/article.md)
8. <a id="ref-8"></a>Krishna, G., Han, Y., Tran, C., Carnahan, M., Tewfik, A. H. “State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG.” *arXiv preprint*, 2019. arXiv:[1908.05743](https://arxiv.org/abs/1908.05743). Prior. [wiki: arxiv-1908.05743-eegasr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.05743-eegasr/article.md)
9. <a id="ref-9"></a>Krishna, G., Tran, C., Han, Y., Carnahan, M., Tewfik, A. H. “Speech Synthesis Using EEG.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 1235-1238. doi:[10.1109/ICASSP40776.2020.9053340](https://doi.org/10.1109/ICASSP40776.2020.9053340). arXiv:[2002.12756](https://arxiv.org/abs/2002.12756). Listening and speaking EEG; MFCC turned into audio with Griffin-Lim.
10. <a id="ref-10"></a>Clayton, J., Wellington, S., Valentini-Botinhao, C., Watts, O. “Decoding imagined, heard, and spoken speech: classification and regression of EEG using a 14-channel dry-contact mobile headset.” *Interspeech*, 2020, 4886-4890. doi:[10.21437/Interspeech.2020-2745](https://doi.org/10.21437/Interspeech.2020-2745). [wiki: isca-clayton20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-clayton20_interspeech/article.md)
11. <a id="ref-11"></a>Lee, Y., Lee, S., Kim, S., Lee, S. “Towards Voice Reconstruction from EEG during Imagined Speech.” *AAAI Conference on Artificial Intelligence*, 2023, 37(5), 6030-6038. doi:[10.1609/aaai.v37i5.25745](https://doi.org/10.1609/aaai.v37i5.25745). arXiv:[2301.07173](https://arxiv.org/abs/2301.07173). Spoken and imagined speech EEG. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-voice-reconstruction-from-eeg-during-imagined-speech) [wiki: arxiv-2301.07173](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.07173/article.md) [wiki: arxiv-2301-07173-neurotalk](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301-07173-neurotalk/article.md) [wiki: doi-10.1609-aaai.v37i5.25745](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v37i5.25745/article.md)
12. <a id="ref-12"></a>Mira, R., Vougioukas, K., Ma, P., Petridis, S., Schuller, B. W., Pantic, M. “End-to-End Video-to-Speech Synthesis Using Generative Adversarial Networks.” *IEEE Transactions on Cybernetics*, 2023, 53(6), 3454-3466. doi:[10.1109/TCYB.2022.3162495](https://doi.org/10.1109/TCYB.2022.3162495). arXiv:[2104.13332](https://arxiv.org/abs/2104.13332). Video-to-speech; first public as arXiv:2104.13332v1 (27 Apr 2021). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-video-to-speech-synthesis-using-generative-adversarial-networks) [wiki: arxiv-2104.13332](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.13332/article.md)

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
- [`components/M08/listened-speech-noninvasive-text-and-speech-output.csv`](../../components/M08/listened-speech-noninvasive-text-and-speech-output.csv): M08 topic "listened-speech-noninvasive-text-and-speech-output", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/listened-speech-noninvasive-decoder-test-controls.csv`](../../components/M12/listened-speech-noninvasive-decoder-test-controls.csv): M12 topic "listened-speech-noninvasive-decoder-test-controls", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores and cross-language pretraining are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A brain-to-text framework of decoding natural tonal sentences](../a-brain-to-text-framework-of-decoding-natural-tonal-sentences/) (2024). With a concurrent sEEG preprint, first character-level decoding of Mandarin sentences from brain implants (14-25% word error), but the language model includes the test sentences.
- [A hybrid neural network based on the small-world network for inner speech recognition](../a-hybrid-neural-network-based-on-the-small-world-network-for-inner-speech-recognition/) (2024). Below the best of its time: 27.66% on four inner-speech words vs 36.1% before; its spiking small-world front end is never shown to add anything, and its comparison table mixes recordings.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding and autoencoder guidance are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables](../adaptive-lda-classifier-enhances-real-time-control-of-an-eeg-brain-computer-interface-for-decoding-i/) (2024). Online EEG control of two imagined syllables: 55.7% adaptive vs 52.3% static per 500-ms window, no prior on the same measure; first controlled online test, but per-person tuning is scored in-sample.
- [ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals](../adt-network-a-novel-nonlinear-method-for-decoding-speech-envelopes-from-eeg-signals/) (2024). Below the best earlier envelope decoder: r 0.168 beats HappyQuokka only after its subject conditioner is removed (0.159; 0.185 as designed); the anticausal mask helps but the code does not enforce it.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
