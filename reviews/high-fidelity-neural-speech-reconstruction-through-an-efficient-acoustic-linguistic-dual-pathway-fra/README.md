# High-fidelity neural speech reconstruction through an efficient acoustic-linguistic dual-pathway framework

Li J, Guo C, Zhang C, Chang EF, Li Y. eLife, 2026 (preprint 2025). [doi:10.7554/eLife.109400](https://doi.org/10.7554/eLife.109400)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | About 20 min of ECoG per participant listening to TIMIT sentences, nine participants | Per-participant recordings |  | ● Standard (Same recordings as the group's earlier decoders.) |
| M02 Teacher signal | Stimulus audio and word transcripts | Paired audio or labels |  | ● Standard |
| M03 Train / calibrate | Speech autoencoder pretrained on 960 h LibriSpeech; frozen Parler-TTS; CosyVoice 2.0 fine-tuned on TIMIT training sentences; per-participant adaptors | Per-participant training |  | ● Standard (Acoustic path as in Neural2Speech.) |
| M04 Use-time act | Passive listening to sentences | Overt or attempted production |  | ● Standard |
| M05 Sensing | High-density ECoG over lateral temporal cortex; speech-responsive electrodes | ECoG grids |  | ● Standard |
| M06 Decoding | Transformer word-token decoder voiced by pretrained text-to-speech, merged by voice cloning with an LSTM-to-vocoder acoustic path | Acoustic regression and vocoding | 26 of 29 | ▲ Ahead (Ahead for text-to-speech decoding of heard speech; merged designs existed [@liu2023tonal].) |
| M07 Runtime aids | None stated; language priors inside the text-to-speech model | None |  | ● Standard |
| M08 Output | Speech waveform in a voice cloned from the decoded audio | Speech waveform |  | ● Standard |
| M09 Confirmation | None (offline) | None |  | – Not applicable |
| M10 Correction | None (offline) | None |  | – Not applicable |
| M11 Eval reference | TIMIT transcripts and stimulus audio | Stimulus transcripts |  | ● Standard |
| M12 Evaluation | Random 70/20/10 trial split; WER by Whisper base; MOS; noise control on the acoustic path only | Held-out trials, objective and listener scores |  | ● Standard (No speaker-similarity score; no control on the word decoder; possible sentence repeats across the random split.) |
| M13 Hardware & limits | Offline; synthesis two to three times the speech duration on one GPU | Offline laboratory |  | ● Standard |

</details>

## Verdict

On nine participants' 20-minute ECoG recordings of heard TIMIT sentences, the paper reaches 12.0% phoneme error rate and 18.9% word error rate [[1]](#ref-1); under the paper's own scorer the group's earlier acoustic-only decoder [[2]](#ref-2) scores 28.1% PER and 74.6% WER, and no later result on these recordings exists, so it was and remains the best on this task (its published 28.6% used a recognizer that scores clean speech at 18.9% [[3]](#ref-3)). The gain belongs to a word-token decoder voiced by pretrained text-to-speech (M06, ahead), the first such design on heard-speech ECoG (Appendix); that pathway alone reaches 17.7% WER and 11.0% PER, so merging it with the acoustic path adds spectral similarity, not intelligibility, and "resolving the acoustic-linguistic trade-off" (Abstract) overstates the fusion. Neither part is new as a design: 26 of 29 earlier intracranial audio decoders are acoustic-only, but a Mandarin decoder from a team including the senior author merged decoded labels with an acoustic neural stream [[4]](#ref-4), and decoded text was voiced to sound like a participant's pre-ALS voice [[5]](#ref-5) (Appendix). The neural-dependence control covers only the acoustic path, and possible sentence repeats across the random split leave the word decoder's result open.

## Against the field, component by component

### M06 Decoding: word-token decoder and text-to-speech, merged with an acoustic path

**Usual approach:** 26 of 29 earlier intracranial decoders with audio output regress acoustic, articulatory or latent speech features and vocode them (Appendix), from heard digits [[6]](#ref-6) to this group's sentences [[2]](#ref-2).

**State of the art:** On these recordings the earlier best is the group's acoustic-only decoder (2023): 28.6% PER under its own recognizer, which scores clean speech at 18.9%, while the paper's recognizer scores −5 dB noisy speech at 6.0% [[2]](#ref-2), [[3]](#ref-3). Under one scorer the paper goes from 28.1% to 12.0%; no [later] study reports on these data (Appendix).

The matched gain is internal: WER 74.6% to 18.9%, PER 28.1% to 12.0% (the paper's "58%") from acoustic path to final output (Results). It is carried by the linguistic path, whose 11.0% PER the merge does not improve; the authors say the output's error structure is "largely inherited" from the text-to-speech prior (Fig. 4). The earlier linguistic decoder of heard TIMIT gave phonemes, not audio [[7]](#ref-7). The precedents for the merge are partly uncited (Liu et al., Card et al.): Liu et al. synthesized speech "by combining tonal syllable labels with nondiscriminant speech neural activity" [[4]](#ref-4); Metzger et al. decoded text and audio in parallel [[8]](#ref-8). Verdict: ahead, for the first text-to-speech decoding of heard-speech ECoG, beating the acoustic-only design on a matched scorer; the voice-cloning merge does not earn it.

Against the linguistic path alone, the merged output has higher R² (0.824 vs 0.627), no better WER (18.9% vs 17.7%) and lower MOS (3.956 vs 4.822); the authors attribute the linguistic path's MOS above ground truth (4.234) to noisy TIMIT recordings (Results). The "37.4% improvement in MOS scores over conventional methods" (Discussion) matches the gain over the acoustic path (2.878)<!--calc-->.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | About 20 min of ECoG per participant listening to TIMIT sentences, nine participants | Per-participant recordings | – | standard |
| M02 Training-only supervision | Stimulus audio and word transcripts | Paired audio or labels | – | standard |
| M03 Training and adaptation | Speech autoencoder pretrained on 960 h LibriSpeech; frozen Parler-TTS; CosyVoice 2.0 fine-tuned on TIMIT training sentences; per-participant adaptors | Per-participant training | – | standard |
| M04 Use-time action | Passive listening to sentences | Overt or attempted production | – | standard |
| M05 Sensors | High-density ECoG over lateral temporal cortex; speech-responsive electrodes | ECoG grids | – | standard |
| M06 Processing and decoding | Transformer word-token decoder voiced by pretrained text-to-speech, merged by voice cloning with an LSTM-to-vocoder acoustic path | Acoustic regression and vocoding (26) | Same recordings, same scorer: acoustic-only 28.1% PER vs 12.0% here [[2]](#ref-2) | ahead |
| M07 Lexicon and LM | None stated; language priors inside the text-to-speech model | None | – | standard |
| M08 Output | Speech waveform in a voice cloned from the decoded audio | Speech waveform | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | TIMIT transcripts and stimulus audio | Stimulus transcripts | – | standard |
| M12 Evaluation | Random 70/20/10 trial split; WER by Whisper base; MOS; noise control on the acoustic path only | Held-out trials, objective and listener scores | – | standard |
| M13 Device and cost | Offline; synthesis two to three times the speech duration on one GPU | Offline laboratory | – | standard |

## Where the claims outrun the evidence

- The noise-replacement control (Fig. 3, supp. 3, added in revision) covers the acoustic path only. The word decoder, which produces the intelligibility, is trained on about 14 minutes per participant with a random trial split<!--calc-->, and has no such control. Partly answered: 92 of 219 test words (42.0%) are absent from training (Author response).
- Methods (Voice cloning) state that "Whisper first transcribes the original speech to provide accurate text prompts"; Results say it comes from the linguistic path. If Methods is right, the final WER does not measure neural decoding [[1]](#ref-1).
- The text-to-speech model "likely performs an implicit 'error correction'" (Discussion, authors' caveat) and Whisper base scores WER (Methods); both favor fluent English [[1]](#ref-1).
- Voice identity is claimed without a speaker-similarity score; R² rewards content alignment as much as timbre [[1]](#ref-1).
- "Enabling real-time speech reconstruction" (Discussion) had no latency support in the 2025 preprint and conflicts with the revised limitation that synthesis takes two to three times the speech duration [[1]](#ref-1).
- Results give 599 sentences, Methods 499 [[1]](#ref-1); 599 trials from 499 sentences implies about 100 repeats<!--calc-->, as in this paradigm before [[7]](#ref-7), and a random trial split can then put one text in training and test, undoing the M06 word-decoder result.

## What the field needs next

- M06: noise-replacement and shuffled-trial controls on the word decoder, plus a split in which no test sentence text appears in training.
- M12: human transcription of the final audio and a speaker-verification score against each talker.

## Questions for the authors

- Which text drives the cloning step in the evaluated pipeline: the original speech transcript or the linguistic path's output?
- What is the WER of the linguistic path when its ECoG input is replaced with noise?

## Appendix: literature search

Population: decoders that turn intracranial recordings (ECoG, stereo-EEG, depth or intracortical electrodes) into audible speech, in any speech condition, first public before 2025-03, every candidate decided, versions and repeated reports of one system merged by title. Target first public 2025-09 (bioRxiv); the 2026 version of record is reviewed, with headline numbers unchanged from the preprint; [concurrent] 2025-03 to 2026-03.

- M06 intracranial-speech-synthesis-acoustic-and-linguistic-pathways (new). Inclusion rule: the population above; design compared is how the audio is produced: acoustic features regressed and vocoded; decoded text read by text-to-speech; text and acoustic outputs decoded in parallel; or decoded linguistic labels merged with an acoustic neural stream. Excluded: text-only or class-only decoders without audio, reviews, evaluation methods, non-speech sounds, noninvasive and fMRI studies (including the fMRI coarse-to-fine audio work the target cites); the heard-TIMIT phoneme decoder [[7]](#ref-7) is excluded for having no audio output. Counts: slot-filled 7,345 unique studies (M06); keyword matches (intracranial term near a synthesis term) 329 unique studies (component text); records screened with an intracranial modality and an audio-output term 110, all decided. Among the 29 prior (confirmed; the 2023 and 2024 reports of the group's acoustic decoder merged as one experiment): acoustic only 26; decoded text read by text-to-speech 1 [[5]](#ref-5); parallel text and audio outputs 1 [[8]](#ref-8); decoded linguistic labels merged with an acoustic neural stream 1 [[4]](#ref-4). [concurrent] 3 and [later] 6, all acoustic only except one later text-to-speech system. Known-item recall 1.0 (5 items). Read: [[4]](#ref-4), [[8]](#ref-8), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7) (prior), [[2]](#ref-2), [[3]](#ref-3) (state of the art).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Li, J., Guo, C., Zhang, C., Chang, E. F., Li, Y. “High-fidelity neural speech reconstruction through an efficient acoustic-linguistic dual-pathway framework.” *eLife*, 2026, 14, RP109400. doi:[10.7554/eLife.109400](https://doi.org/10.7554/eLife.109400). Target; first public as bioRxiv preprint 10.1101/2025.09.24.678428. [wiki: doi-10.7554-elife.109400](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.7554-elife.109400/article.md) [wiki: pmc-12962650-dualpath](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12962650-dualpath/article.md) [wiki: pmc-12962650-hiresrecon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12962650-hiresrecon/article.md)
2. <a id="ref-2"></a>Li, J., Guo, C., Fu, L., Fan, L., Chang, E. F., Li, Y. “Neural2Speech: A Transfer Learning Framework for Neural-Driven Speech Reconstruction.” *ICASSP 2024 - IEEE International Conference on Acoustics, Speech and Signal Processing*, 2024, 2200-2204. doi:[10.1109/ICASSP48485.2024.10446614](https://doi.org/10.1109/ICASSP48485.2024.10446614). arXiv:[2310.04644](https://arxiv.org/abs/2310.04644). Prior, same group and recordings; acoustic-only state of the art on these data (M06). [wiki: arxiv-2310.04644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.04644/article.md)
3. <a id="ref-3"></a>Li, J., Guo, C., Chang, E. F., Li, Y. “Natural speech re-synthesis from direct cortical recordings using a pre-trained encoder-decoder framework.” *bioRxiv*, 2024. doi:[10.1101/2024.12.16.628596](https://doi.org/10.1101/2024.12.16.628596). Prior, same group, recordings and decoder as Neural2Speech (later report with a listener test). [wiki: doi-10.1101-2024.12.16.628596](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.12.16.628596/article.md)
4. <a id="ref-4"></a>Liu, Y., Zhao, Z., Xu, M., Yu, H., Zhu, Y., Zhang, J., et al. “Decoding and synthesizing tonal language speech from brain activity.” *Science Advances*, 2023, 9(23), eadh0478. doi:[10.1126/sciadv.adh0478](https://doi.org/10.1126/sciadv.adh0478). Prior; merged decoded linguistic labels with an acoustic neural stream; deciding prior for M06. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-and-synthesizing-tonal-language-speech-from-brain-activity) [wiki: pmc-10256166-tonal-synth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10256166-tonal-synth/article.md) [wiki: pmc-10256166-tonaldecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10256166-tonaldecode/article.md) [wiki: doi-10.1126-sciadv.adh0478](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1126-sciadv.adh0478/article.md)
5. <a id="ref-5"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An Accurate and Rapidly Calibrating Speech Neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609-618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). Prior (medRxiv 2023-12); decoded text voiced by text-to-speech in the pre-ALS voice. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: pmc-11328962-rapidcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11328962-rapidcal/article.md) [wiki: doi-10.1056-NEJMoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-NEJMoa2314132/article.md) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md)
6. <a id="ref-6"></a>Akbari, H., Khalighinejad, B., Herrero, J. L., Mehta, A. D., Mesgarani, N. “Towards reconstructing intelligible speech from the human auditory cortex.” *Scientific Reports*, 2019, 9, 874. doi:[10.1038/s41598-018-37359-z](https://doi.org/10.1038/s41598-018-37359-z). Prior; heard-speech reconstruction to vocoder parameters. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-reconstructing-intelligible-speech-from-the-human-auditory-cortex) [wiki: doi-10.1038-s41598-018-37359-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-018-37359-z/article.md) [wiki: pmc-6351601-audrecon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6351601-audrecon/article.md)
7. <a id="ref-7"></a>Moses, D. A., Mesgarani, N., Leonard, M. K., Chang, E. F. “Neural speech recognition: continuous phoneme decoding using spatiotemporal representations of human cortical activity.” *Journal of Neural Engineering*, 2016, 13(5), 056004. doi:[10.1088/1741-2560/13/5/056004](https://doi.org/10.1088/1741-2560/13/5/056004). Prior; phoneme decoding of heard TIMIT sentences, no audio output. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neural-speech-recognition-continuous-phoneme-decoding-using-spatiotemporal-representations-of-human) [wiki: pmc-5031534-nsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5031534-nsr/article.md) [wiki: pmc-5031534-phoneme](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5031534-phoneme/article.md)
8. <a id="ref-8"></a>Metzger, S. L., Littlejohn, K. T., Silva, A. B., Moses, D. A., Seaton, M. P., Wang, R., et al. “A high-performance neuroprosthesis for speech decoding and avatar control.” *Nature*, 2023, 620(7976), 1037-1046. doi:[10.1038/s41586-023-06443-4](https://doi.org/10.1038/s41586-023-06443-4). Prior; text and audio decoded in parallel, voice personalized from a pre-injury clip. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control) [wiki: doi-10.1038-s41586-023-06443-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06443-4/article.md)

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
- [`components/M06/intracranial-speech-synthesis-acoustic-and-linguistic-pathways.csv`](../../components/M06/intracranial-speech-synthesis-acoustic-and-linguistic-pathways.csv): M06 topic "intracranial-speech-synthesis-acoustic-and-linguistic-pathways", every candidate paper with its decision (7345 slot-filled, 329 pattern match, usual design in 26, 8 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
