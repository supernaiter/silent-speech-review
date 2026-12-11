# DiffMV-ETS: Diffusion-based Multi-Voice Electromyography-to-Speech Conversion using Speaker-Independent Speech Training Targets

Scheck, K., Dombeck, T., Ren, Z., Wu, P., Wand, M., Schultz, T. · Interspeech 2025 · 2025 · [doi:10.21437/Interspeech.2025-1914](https://doi.org/10.21437/Interspeech.2025-1914)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Silent articulation; audible session recordings | Recorded articulation |  | ● Standard (From the EMG-Vox protocol.) |
| M02 Teacher signal | Text-to-speech targets, no wearer audio | Wearer's own audio | 15 of 16 | ▲ Ahead (First open-vocabulary EMG system with no voice recordings tied to the EMG (Appendix).) |
| M03 Train / calibrate | EMG-Vox pretraining (3 speakers), one-speaker training | Per-speaker training |  | ● Standard (As in EMG-Vox pretraining.) |
| M04 Use-time act | Silent articulation plus voice prompt | Silent or overt articulation |  | ● Standard (As in SU-E2S.) |
| M05 Sensing | 8-channel monopolar sEMG, 800 Hz | Facial sEMG montage |  | ● Standard (EMG-Vox setup.) |
| M06 Decoding | Decoder stack: DiT prior and diffusion decoder, speaker-conditional BigVGAN | Spectral target, one voice | 15 of 16 | ▲ Ahead (Beats the authors' SU-E2S run on similarity and MOS; one trained model each; diffusion not isolated.) |
| M07 Runtime aids | Open vocabulary, no lexicon or LM (VCTK sentences) | Open-vocabulary synthesis, no LM |  | ● Standard (No language model in synthesis.) |
| M08 Output | Selectable voice from reference audio | One output voice | 15 of 16 | ● Standard (SU-E2S did this in 2023; voice prompts over 20 s.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | VCTK prompts, held-out sentences | Prompted transcripts |  | ● Standard (Speaker IDs not listed.) |
| M12 Evaluation | One speaker; ASR CER, SBS, cosine, MOS | One-speaker EMG synthesis test |  | ● Standard (No repeated runs; CER gaps under 1 point.) |
| M13 Hardware & limits | Lab recording, healthy speaker | Offline lab study |  | ● Standard (No impaired user.) |

</details>

## Verdict

The paper [[1]](#ref-1) is the first multi-voice silent-EMG synthesizer trained without the wearer's audio, on a corpus it introduces: .842 speaker cosine similarity to unseen voices and 3.5 similarity MOS against .809 and 2.9 for the authors' own re-run of SU-E2S [[2]](#ref-2) on the same split and targets (Tables 2, 3); no later study reports on this corpus. Its 45.8% ASR CER cannot be placed against the open-vocabulary silent-EMG benchmark [[3]](#ref-3), where the best is now 11.89% WER [[4]](#ref-4) on another corpus and metric. Two components are ahead: training on text-to-speech targets with no voice recording tied to the EMG (a first for EMG; the recipe came from ECoG [[5]](#ref-5)), and the voice-conversion decoder stack, which beats the SU-E2S run on similarity and naturalness at p < 0.05 with one trained model each and no ablation of its parts. Intelligibility did not move (45.8% against 46.4% CER, not significant, §4.1). The strongest confound is domain: target voice, voice-conversion training data and test voices all come from LibriTTS or LibriTTS-R, so the MOS advantage of synthetic targets is partly in-domain, as the authors suggest (§4.2).

## Against the field, component by component

### M02 Training-only supervision: text-to-speech targets for silent EMG

**Usual approach:** 15 of the 16 earlier surface-EMG synthesis systems in the population train on the wearer's own audio (Appendix), recorded with the EMG [[6]](#ref-6) or vocalized and aligned to silent EMG [[3]](#ref-3); the exception used auxiliary human speakers [[7]](#ref-7), described as closed-vocabulary [[8]](#ref-8) and "requiring that also auxiliary speakers record EMG" (§1). The paper trains on StyleTTS2 speech of the prompted sentences (§3.1).

**State of the art:** No later study reports on this corpus (Appendix), so 45.8% CER with synthetic targets (2025) stands. Text-to-speech targets came first in ECoG [[5]](#ref-5) and intracortical synthesis [[9]](#ref-9); a [concurrent] EMG study also drops subject audio [[10]](#ref-10), and a [later] pilot applies it after laryngectomy [[11]](#ref-11).

The authors claim "the first work to train multi-voice EMG-to-speech systems with speaker-independent targets" (Abstract), and the population supports it (Appendix). Wearer, auxiliary-speaker and synthetic targets give 46.0%, 51.7% and 45.8% CER (Table 2). Verdict: ahead as a first demonstration: none of the 16 earlier EMG systems (Appendix) trained open-vocabulary synthesis without voice recordings tied to the EMG; SU-E2S "was only trained with speech of the same speaker" (§1).

### M06 Decoding: voice-conversion decoder stack on EMG-predicted soft units

**Usual approach:** 15 of the 16 earlier systems map EMG to spectral features or select units in one voice (Appendix), e.g. [[12]](#ref-12); soft units appear once, in SU-E2S [[2]](#ref-2), and a diffusion stage once, refining one speaker's mel spectrograms [[13]](#ref-13). The paper keeps the SU-E2S encoder and replaces its decoder with transformer diffusion models, 80 ms / 20 ms mel frames (against 64 ms / 10 ms) and a speaker-conditional BigVGAN (§2, §3.3).

**State of the art:** this paper's scores (2025) remain the best on EMG-VCTK (Appendix).

Against the SU-E2S run with the same encoder, data and targets, naturalness MOS rises from 2.3 to 3.0 and similarity as above (Tables 2, 3), at p < 0.05 across test items and raters; CER stays level. Verdict: ahead on result for the stack as a whole; with one trained model per system and no ablation, the gain is not attributable to diffusion.

### M08 Output: selectable voice from reference audio

**Usual approach:** 15 of the 16 earlier EMG systems speak in one voice (Appendix); SU-E2S introduced reference-audio voice selection for EMG in 2023 [[2]](#ref-2).

**State of the art:** the paper's scores above (2025).

Verdict: standard. Wearer-voice scores use over 20 seconds of the wearer's own audio as prompt (§3.4).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent articulation; audible session recordings | Recorded articulation | – | standard |
| M02 Training-only supervision | Text-to-speech targets, no wearer audio | Wearer's own audio (15) | – | ahead |
| M03 Training and adaptation | EMG-Vox pretraining (3 speakers), one-speaker training | Per-speaker training | – | standard |
| M04 Use-time action | Silent articulation plus voice prompt | Silent or overt articulation | – | standard |
| M05 Sensors | 8-channel monopolar sEMG, 800 Hz | Facial sEMG montage | – | standard |
| M06 Processing and decoding | Decoder stack: DiT prior and diffusion decoder, speaker-conditional BigVGAN | Spectral target, one voice (15) | – | ahead |
| M07 Lexicon and LM | Open vocabulary, no lexicon or LM (VCTK sentences) | Open-vocabulary synthesis, no LM | – | standard |
| M08 Output | Selectable voice from reference audio | One output voice (15) | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | VCTK prompts, held-out sentences | Prompted transcripts | – | standard |
| M12 Evaluation | One speaker; ASR CER, SBS, cosine, MOS | One-speaker EMG synthesis test | – | standard |
| M13 Device and cost | Lab recording, healthy speaker | Offline lab study | – | standard |

## Where the claims outrun the evidence

- "ETS systems trained with synthetic targets can out[perform]" same-speaker ones (§1) holds for Direct-ETS (50.3 to 46.5 CER) and for the naturalness MOS of system D (2.5 to 3.0), but not for SU-E2S (46.1 to 46.4) or for the CER of system D (46.0 to 45.8, untested)<!--calc-->; the authors explain the drop in wearer-referenced scores themselves (§4.2).
- The higher MOS for synthetic targets (3.0 and 3.5 against 2.5 and 3.2, Table 3) is rated on LibriTTS-R voices, while the target voice is LibriTTS-R speaker 27 and voice conversion trained on LibriTTS-R train-clean (§3.1, §3.2).
- A CER rise from 46.7 to 50.3 for German-accented targets is read as showing accent mismatch does not hurt (§4.3, Table 4), but CER comes from an English ASR model (§3.4) that may score accented synthesis worse regardless of EMG content.
- "no audio recordings are needed for ETS training" (§5) is shown for one healthy speaker who could phonate (§3.1).

## What the field needs next

- M02: text-to-speech targets with EMG from speakers who cannot phonate (planned, §5), and target voices disjoint from test voices.
- M06: ablate diffusion decoder, vocoder conditioning and mel framing against SU-E2S.
- M12: listener transcription and repeated runs; the intelligibility claims rest on CER gaps of 0.1 to 0.6 points<!--calc-->.

## Questions for the authors

- Was the SU-E2S decoder trained on the same voice-conversion corpus as DiffMV-ETS?
- Were CER, SBS and wearer-voice similarity computed on all 476 silent test utterances?
- Which LibriTTS-R speakers were the unseen voices?
- How many training runs per system, with which seeds?

## Appendix: literature search

- Population for M02, M06 and M08: surface-EMG speech synthesis systems first public before 2025-02 (target first public 2025-08), versions merged by title; prior, [concurrent] and [later] decided by first-public month (concurrent 2025-02 to 2026-02); 16 included, 25 candidates excluded (non-synthesis, other signals, reviews, speech-to-EMG); cited studies outside the collection added by DOI ([[2]](#ref-2), [[7]](#ref-7) and the 2024 cross-speaker study of the same group). Training target: wearer's own audio 15, auxiliary human speakers 1, text-to-speech 0. Intermediate: spectral or unit selection 15, soft units 1; diffusion stage 1. Output voice: one voice 15, reference-audio selection 1. Search for the corpus and model names over all source texts: 7 texts, none with a new result on the corpus. Known-item recall of this population: 1.0 (5 of 5 EMG systems the target cites that are in the collection).
- M02 synthetic-speech-target (topic table). Inclusion rule: decoders of speech acoustics or units from a non-acoustic signal trained on target speech the user did not produce (text-to-speech, a reference speaker, a converted voice); paired or DTW-transferred own audio and text-only targets excluded; versions once. Slot-filled 31 unique studies; pattern match 56 unique studies; topic-table usual design supervision recorded as other, 8 of 32 (slot-filled). Topic-table known-item recall 0.0. Read in full: [[8]](#ref-8) (as the reprint of [[2]](#ref-2)), [[3]](#ref-3), [[13]](#ref-13), [[5]](#ref-5), [[9]](#ref-9), target.
- M06 emg-to-speech-intermediate-target (topic table). Inclusion rule: surface-EMG speech synthesis classified by the intermediate target before the waveform (spectral, self-supervised units, articulatory features, text or phonemes); recognition-only, auxiliary-EMG and review studies excluded; versions once. Slot-filled 7,345 unique studies; pattern match 54 unique studies; all-years usual design spectral, 37 of 54 (pattern match). Topic-table known-item recall 1.0. Read in full: [[8]](#ref-8), [[13]](#ref-13), [[12]](#ref-12), [[14]](#ref-14) [concurrent], target.
- M08 biosignal-to-speech-voice-control (topic table). Inclusion rule: speech synthesis from a non-acoustic speech signal with the output voice set by a speaker representation (reference audio, speaker label, face image); single-voice systems, text-to-speech after text decoding and acoustic-input conversion excluded; versions once. Slot-filled 3,268 unique studies; pattern match 93 unique studies; all-years usual design speaker label or reference-audio embedding, 48 (pattern match). Topic-table known-item recall 1.0. Read in full: [[8]](#ref-8), target.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Scheck, K., Dombeck, T., Ren, Z., Wu, P., Wand, M., Schultz, T. “DiffMV-ETS: Diffusion-based Multi-Voice Electromyography-to-Speech Conversion using Speaker-Independent Speech Training Targets.” *Proc. Interspeech 2025*, 2025, 5573–5577. doi:[10.21437/Interspeech.2025-1914](https://doi.org/10.21437/Interspeech.2025-1914). Target. [wiki: isca-scheck25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-scheck25_interspeech/article.md)
2. <a id="ref-2"></a>Scheck, K., Schultz, T. “Multi-Speaker Speech Synthesis from Electromyographic Signals by Soft Speech Unit Prediction.” *Proc. ICASSP 2023*, 2023. doi:[10.1109/ICASSP49357.2023.10097120](https://doi.org/10.1109/ICASSP49357.2023.10097120). Prior; SU-E2S.
3. <a id="ref-3"></a>Gaddy, D., Klein, D. “An Improved Model for Voicing Silent Speech.” *Proc. ACL-IJCNLP 2021 (Short Papers)*, 2021, 175–181. doi:[10.18653/v1/2021.acl-short.23](https://doi.org/10.18653/v1/2021.acl-short.23). arXiv:[2106.01933](https://arxiv.org/abs/2106.01933). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-improved-model-for-voicing-silent-speech) [wiki: arxiv-2106.01933](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.01933/article.md) [wiki: doi-10.18653-v1-2021.acl-short.23](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2021.acl-short.23/article.md)
4. <a id="ref-4"></a>Lee, J., Lee, J., Lee, K. “GETS: Guiding EMG-to-Speech Synthesis via Silent Speech Recognition.” *Proc. Interspeech 2026*, 2026. doi:[10.21437/Interspeech.2026-1938](https://doi.org/10.21437/Interspeech.2026-1938). [later] [wiki: isca-lee26r_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee26r_interspeech/article.md)
5. <a id="ref-5"></a>Metzger, S. L., Littlejohn, K. T., Silva, A. B., Moses, D. A., Seaton, M. P., Wang, R., et al. “A high-performance neuroprosthesis for speech decoding and avatar control.” *Nature*, 2023, 620. doi:[10.1038/s41586-023-06443-4](https://doi.org/10.1038/s41586-023-06443-4). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control) [wiki: doi-10.1038-s41586-023-06443-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06443-4/article.md) [wiki: pmc-10826467-avatarnp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10826467-avatarnp/article.md)
6. <a id="ref-6"></a>Janke, M., Diener, L. “EMG-to-Speech: Direct Generation of Speech From Facial Electromyographic Signals.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2375–2385. doi:[10.1109/TASLP.2017.2738568](https://doi.org/10.1109/TASLP.2017.2738568). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/emg-to-speech-direct-generation-of-speech-from-facial-electromyographic-signals) [wiki: doi-10.1109-taslp-2017-2738568](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2738568/article.md)
7. <a id="ref-7"></a>Li, H., Liang, Y., Gao, H., Liu, L., Wang, Y., Chen, D., et al. “Silent Speech Interface With Vocal Speaker Assistance Based on Convolution-Augmented Transformer.” *IEEE Transactions on Instrumentation and Measurement*, 2023, 72, 1–11. doi:[10.1109/TIM.2023.3273660](https://doi.org/10.1109/TIM.2023.3273660). Prior; cited by the target as [9].
8. <a id="ref-8"></a>Scheck, K. “Personalizing Myoelectric Silent Speech Interfaces via Cross-Speaker Training and Voice Timbre Control.” *University of Bremen (dissertation)*, 2026. doi:[10.26092/elib/5498](https://doi.org/10.26092/elib/5498). Reprints SU-E2S [ICASSP 2023]; used as its text. [concurrent] [wiki: doi-10.26092-elib.5498](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.26092-elib.5498/article.md)
9. <a id="ref-9"></a>Wairagkar, M., Card, N. S., Singer-Clark, T., Hou, X., Iacobacci, C., Miller, L. M., et al. “An instantaneous voice-synthesis neuroprosthesis.” *Nature*, 2025. doi:[10.1038/s41586-025-09127-3](https://doi.org/10.1038/s41586-025-09127-3). bioRxiv preprint 10.1101/2024.08.14.607690 (2024-08). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-instantaneous-voice-synthesis-neuroprosthesis) [wiki: doi-10.1101-2024.08.14.607690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.08.14.607690/article.md) [wiki: pmc-12369848-voice-synth-np](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12369848-voice-synth-np/article.md)
10. <a id="ref-10"></a>Gowda, H. T., Comstock, D. C., Miller, L. M. “emg2speech: Synthesizing speech from electromyography using self-supervised speech models.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2510.23969](https://doi.org/10.48550/arXiv.2510.23969). arXiv:[2510.23969](https://arxiv.org/abs/2510.23969). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/emg2speech-synthesizing-speech-from-electromyography-using-self-supervised-speech-models) [wiki: arxiv-2510.23969](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.23969/article.md)
11. <a id="ref-11"></a>Kaushal, N. K., Comstock, D. C., Belafsky, P. C., Ramirez-Aristizabal, A., Miller, L. M. “Noninvasive Speech Restoration After Total Laryngectomy Using Surface Electromyography: Pilot Study.” *Laryngoscope Investigative Otolaryngology*, 2026. doi:[10.1002/lio2.70559](https://doi.org/10.1002/lio2.70559). [later] [wiki: doi-10.1002-lio2.70559](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-lio2.70559/article.md) [wiki: pmc-13537912-semglar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13537912-semglar/article.md) [wiki: pmc-13537912-larysemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13537912-larysemg/article.md) [wiki: pmc-13537912-semg-larynx](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13537912-semg-larynx/article.md) [wiki: pmc-13537912-semg_laryngectomy](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13537912-semg_laryngectomy/article.md) [wiki: pmc-13537912-laryngsemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13537912-laryngsemg/article.md)
12. <a id="ref-12"></a>Wu, P., Yu, B., Scheck, K., Black, A. W., Krishnapriyan, A. S., Chen, I. Y., et al. “Deep Speech Synthesis from Multimodal Articulatory Representations.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2412.13387](https://doi.org/10.48550/arXiv.2412.13387). arXiv:[2412.13387](https://arxiv.org/abs/2412.13387). [wiki: arxiv-2412.13387](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.13387/article.md)
13. <a id="ref-13"></a>Ren, Z., Scheck, K., Hou, Q., van Gogh, S., Wand, M., Schultz, T. “Diff-ETS: Learning a Diffusion Probabilistic Model for Electromyography-to-Speech Conversion.” *Proc. IEEE EMBC 2024*, 2024. doi:[10.1109/EMBC53108.2024.10781553](https://doi.org/10.1109/EMBC53108.2024.10781553). arXiv:[2405.08021](https://arxiv.org/abs/2405.08021). [wiki: arxiv-2405.08021](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.08021/article.md)
14. <a id="ref-14"></a>Gowda, H. T., Miller, L. M. “Non-invasive electromyographic speech neuroprosthesis: a geometric perspective.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2502.05762](https://doi.org/10.48550/arXiv.2502.05762). arXiv:[2502.05762](https://arxiv.org/abs/2502.05762). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/non-invasive-electromyographic-speech-neuroprosthesis-a-geometric-perspective) [wiki: arxiv-2502.05762](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.05762/article.md)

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
- [`components/M02/synthetic-speech-target.csv`](../../components/M02/synthetic-speech-target.csv): M02 topic "synthetic-speech-target", every candidate paper with its decision (31 slot-filled, 56 pattern match, usual design in 8, 2 read in full)
- [`components/M06/emg-to-speech-intermediate-target.csv`](../../components/M06/emg-to-speech-intermediate-target.csv): M06 topic "emg-to-speech-intermediate-target", every candidate paper with its decision (7345 slot-filled, 54 pattern match, usual design in 37, 4 read in full)
- [`components/M08/biosignal-to-speech-voice-control.csv`](../../components/M08/biosignal-to-speech-voice-control.csv): M08 topic "biosignal-to-speech-voice-control", every candidate paper with its decision (3268 slot-filled, 93 pattern match, usual design in 48, 4 read in full)


## More reviews in Surface EMG

- [A Parallel Ultra-Low Power Silent Speech Interface based on a Wearable, Fully-dry EMG Neckband](../a-parallel-ultra-low-power-silent-speech-interface-based-on-a-wearable-fully-dry-emg-neckband/) (2025). A fully dry wearable EMG neckband with ultra-low-power BioGAP-Ultra classifies 8 silently articulated words for one healthy user at 68% accuracy, dropping to 54% on an unseen re-wearing session; acquisition plus BLE uses 22.2 mW.
- [A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations](../a-silent-speech-decoding-system-from-eeg-and-emg-with-heterogenous-electrode-configurations/) (2025). Pooled EEG/EMG pretraining lifts 64-word accuracy, but each test subject's training sessions, the patient's included, are in pretraining; the coordinate kernel is neither new nor best.
- [Articulatory Feature Prediction from Surface EMG during Speech Production](../articulatory-feature-prediction-from-surface-emg-during-speech-production/) (2025). Articulatory route works on vocalized EMG but trails the mel baseline on WER; it exists for ECoG since 2019, and the electrode subset is never tested against equal-size alternatives.
- [CAT-Net: A Cross-Attention Tone Network for Cross-Subject EEG-EMG Fusion Tone Decoding](../cat-net-a-cross-attention-tone-network-for-cross-subject-eeg-emg-fusion-tone-decoding/) (2025). Cross-attention EEG-EMG fusion is new among EEG-EMG decoders but rests on a five-fold ablation with no seed count; no EEG-only result, and the subject adversary adds 0.41 points.
- [Confidence-Based Self-Training for EMG-to-Speech: Leveraging Synthetic EMG for Robust Modeling](../confidence-based-self-training-for-emg-to-speech-leveraging-synthetic-emg-for-robust-modeling/) (2025). Synthetic EMG with confidence filtering (training, standard) gives a small real-EMG gain, 23.30% to 21.87% WER on one speaker; large gains appear only on synthetic test EMG.
- [emg2speech: Synthesizing speech from electromyography using self-supervised speech models](../emg2speech-synthesizing-speech-from-electromyography-using-self-supervised-speech-models/) (2025). Ports a 2023 ECoG recipe (text-to-speech HuBERT units, CTC) to EMG; phoneme guidance and covariance input are standard. Table 6 mixes listener and decoder scoring, so it ranks no route.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
