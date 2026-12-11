# Diffusion Latent Representations for Neural Decoding

Wong, Laschowski. bioRxiv preprint, 2026. [doi:10.64898/2026.07.08.737343](https://doi.org/10.64898/2026.07.08.737343)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued attempted sentences | Cued attempted sentences |  | ● Standard (One participant.) |
| M02 Teacher signal | Text-to-speech audio of the cued sentences | Text-to-speech targets |  | ● Standard (As in earlier voice synthesis.) |
| M03 Train / calibrate | Four Transformers, teacher forcing; frozen DiffWave, EnCodec | Per-participant training |  | ● Standard (Final-epoch results.) |
| M04 Use-time act | Attempted speech | Attempted speech |  | ● Standard (Benchmark task.) |
| M05 Sensing | 256-electrode intracortical array | Utah arrays |  | ● Standard (Benchmark features.) |
| M06 Decoding | RVQ tokens of an intermediate DiffWave latent plus Mel | Parameters or units driving a fixed vocoder | 3 of 3 | ● Standard (Takagi and Nishimoto design applied to speech; no usable free-running output.) |
| M07 Runtime aids | No language model | No language model in voice synthesizers |  | ● Standard (Whisper prior acts at scoring.) |
| M08 Output | Audio from a frozen DiffWave | Audio or text |  | ● Standard (Scored as Whisper transcripts.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cued text vs Whisper transcripts | Cued text |  | ● Standard (No reference WER.) |
| M12 Evaluation | Teacher-forced, true Mel, per timestep; free-running only end to end | No majority: free-running 6, teacher-forced or unstated 5, undetermined 4 |  | ● Standard (Oracle Mel confounds the timestep ranking; no reference WER.) |
| M13 Hardware & limits | Offline | Offline research system |  | ● Standard (No latency figures.) |

</details>

## Verdict

On the Brain-to-Text '25 data of one participant, the complete system scores 125.3% WER free-running (Table II) [[1]](#ref-1), against the 6.3% the paper lists for the earlier decoder of Card et al. [[2]](#ref-2), but unmatched: Whisper transcripts of synthesized audio without a language model against phoneme decoding with language models, on a 1,409-trial subset of the 1,426-trial validation partition [[3]](#ref-3) not shown to match the 6.3%. No later result exists on that subset; voice from this participant reached 43.75% median listener WER earlier [[4]](#ref-4) and 5.24% average in the [concurrent] brain2voice 2.0 [[5]](#ref-5), on other sentences. The changed component, decoding into an intermediate DiffWave latent plus a Mel spectrogram (M06), is standard: no earlier neural speech synthesizer injects a predicted latent at an intermediate reverse step (Appendix), but the design is the image method of Takagi and Nishimoto [[6]](#ref-6), cited by the paper, and its speech instance gives no usable free-running output. The predicted Mel alone reaches 3.5% teacher-forced and adding the decoded latent raises the error to 4.6% (Tables I-II), so nothing shows that the latent carries neural information beyond the Mel. The Abstract's claim that diffusion latents are effective intermediate representations is unsupported.

## Against the field, component by component

### M06 Decoding: neural activity mapped into an intermediate diffusion latent

**Usual approach:** 3 of 3 earlier intracortical speech synthesizers map neural features to parameters, units or exemplars that drive a fixed synthesizer or pretrained vocoder: formants [[7]](#ref-7), unit selection [[8]](#ref-8), LPCNet features [[4]](#ref-4); ECoG synthesizers share the design [[9]](#ref-9) (Appendix). The paper instead predicts EnCodec tokens of the noisy DiffWave latent at reverse step 1, 2 or 3 of 6, plus the Mel conditioning.
**State of the art:** the [concurrent] brain2voice 2.0 (2026) decodes the same participant into LPCNet features and 8-codebook RVQ tokens, without diffusion, at 5.24% average listener WER [[5]](#ref-5); against the paper's 125.3% Whisper WER on other sentences, only the direction of the gap is comparable.

One earlier decoder in the population generates audio with a diffusion model, a diffusion vocoder trained on scalp-EEG latents [[10]](#ref-10), and none injects a predicted latent at an intermediate reverse step (Appendix). The injection comes from fMRI image reconstruction, where a predicted latent is noised and denoised by a frozen latent diffusion model under a decoded conditioning [[6]](#ref-6). Verdict: standard. The design is Takagi and Nishimoto's method applied to speech, and its first speech instance gives no usable free-running output (125.3%, Table II), so it is not a first demonstration.

### M12 Evaluation: teacher forcing with oracle conditioning

**Usual approach:** no majority among 15 earlier autoregressive brain-signal decoders: 6 state free-running output, 5 are teacher-forced or unstated, 4 undetermined (Appendix). The Abstract gives teacher-forced numbers only.
**State of the art:** no result on this task; the [concurrent] Brain2Speech-Net (2026) shows the practice the paper lacks, a ground-truth speech reference WER (0.025) beside its system's Whisper WER [[11]](#ref-11).

Jo et al. found teacher-forced EEG-to-text scores at least three times free-running ones [[12]](#ref-12); Makin et al. tested on their own predictions [[13]](#ref-13). Here WER goes from 4.6% teacher-forced to 125.3% free-running (Table II). The timestep ranking gives latent models the ground-truth Mel (Sec. II-F), and the authors note that later steps place "greater emphasis on the conditioning factor" (Sec. II-C). Verdict: standard. No earlier decoder runs the missing control (a noise latent at the same step, or an oracle floor), so there is no behind count, but the oracle conditioning undoes the paper's main finding that representation choice drives reconstruction.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued attempted sentences | Cued attempted sentences | – | standard |
| M02 Training-only supervision | Text-to-speech audio of the cued sentences | Text-to-speech targets | – | standard |
| M03 Training and adaptation | Four Transformers, teacher forcing; frozen DiffWave, EnCodec | Per-participant training | – | standard |
| M04 Use-time action | Attempted speech | Attempted speech | – | standard |
| M05 Sensors | 256-electrode intracortical array | Utah arrays | – | standard |
| M06 Processing and decoding | RVQ tokens of an intermediate DiffWave latent plus Mel | Parameters or units driving a fixed vocoder (3) | 5.24% average listener WER, other sentences, 2026 [[5]](#ref-5) | standard |
| M07 Lexicon and LM | No language model | No language model in voice synthesizers | – | standard |
| M08 Output | Audio from a frozen DiffWave | Audio or text | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Cued text vs Whisper transcripts | Cued text | – | standard |
| M12 Evaluation | Teacher-forced, true Mel, per timestep; free-running only end to end | No majority: free-running 6, teacher-forced or unstated 5, undetermined 4 | – | standard |
| M13 Device and cost | Offline | Offline research system | – | standard |

## Where the claims outrun the evidence

- "Our method isolates the effect of intermediate representation choice" (p. 4): each timestep has its own model and all share the oracle Mel, whose weight grows with the step (Sec. II-C).
- The 125.3% is attributed to sequence generation "rather than reconstruction from the predicted intermediate representations" (p. 4), but no component was run free-running in isolation, so the failure is not located (Table II).
- Table II lists Card et al. under "Autoregressive generation", and Sec. IV groups it with the paper's autoregressive design (p. 4); Card et al. decode phonemes and assemble words with language models [[2]](#ref-2), so the table only looks matched.
- The stop threshold was tuned on the validation set (p. 3), and every result is reported on that same set.

## What the field needs next

1. M12: inject a noise or zero latent at each step, with predicted and true Mel, to measure what the decoded latent adds.
2. M12: free-running WER per component, with Whisper WER of PiperTTS audio and of DiffWave from ground-truth latents as floors.
3. M06: predict the latents frame-wise, as earlier synthesizers do, and score with listeners on the Wairagkar benchmark.

## Questions for the authors

- What Whisper WER do PiperTTS audio and DiffWave reconstructions from ground-truth latents reach?
- Which 17 validation trials were dropped, and was the 6.3% for Card et al. computed on the same 1,409?
- What WER does latent model 3 give when its prediction is replaced by noise?
- Which Whisper model was used, and how large is the spread across seeds?

## Appendix: literature search

Target first public 2026-07 (bioRxiv v1, posted 2026-07-13): prior before 2026-01, [concurrent] 2026-01 to 2027-01, [later] after 2027-01.

**M06, diffusion-latent-targets-in-neural-speech-synthesis.** Inclusion rule: speech-audio synthesis or reconstruction from neural recordings (scalp EEG, MEG, fMRI, ECoG, sEEG, intracortical), any task; diffusion named only in references, reviews or as future work does not count; versions merged by title. Counts: 7,345 slot-filled unique studies; 218 pattern match (unique studies; 283 records), a keyword population that still holds reviews, non-neural systems, undated and later records, plus 61 keyword matches in the main text of other records, all excluded (non-neural input or no acoustic output). Main text of the 218 checked for diffusion terms: 20 records matched; each decided at the passage; every candidate decided, 0 unclassified. Prior diffusion generator: 1 [[10]](#ref-10); prior injection at an intermediate reverse step: 0; [concurrent] RVQ vocoder tokens: 1 [[5]](#ref-5). Outside the population: image decoding from fMRI [[6]](#ref-6). Usual design among the 3 prior intracortical synthesizers (confirmed, one label each; boundary chosen for the target's recording type and participant population): parameters, units or exemplars driving a fixed synthesizer or pretrained vocoder, 3 [[7]](#ref-7), [[8]](#ref-8), [[4]](#ref-4). Read in full or at the method passage: [[10]](#ref-10), [[6]](#ref-6), [[9]](#ref-9), [[4]](#ref-4) (prior); [[5]](#ref-5) (state of the art). Recall sample: 30 keyword matches across the collection read at the matching passage, none with the injection design. Known-item recall: 1.0 (4 of 4).

**M12, brain-text-generation-test-controls.** Inclusion rule: earlier autoregressive brain-signal decoders of multi-word language classified in this topic table (12 decoders first public before 2024-08, plus Makin 2020 and two 2019-2020 EEG decoders; Jo et al. excluded as an evaluation study), first public before 2026-01; decoders from 2024-08 to 2025-12 are not labelled, so the split is not a count at the target date; design compared: headline from free-running or teacher-forced output; non-autoregressive decoders (CTC, classification, frame-wise synthesis), including the earlier decoders of this participant [[2]](#ref-2), [[4]](#ref-4), are outside. Counts: 6,960 slot-filled unique studies; 688 pattern match (unique studies). Design counts over 15 prior decoders: free-running stated 6; teacher-forced or unstated 5; generation mode undetermined 4; 0 unclassified. Read at the deciding passages: [[12]](#ref-12), [[13]](#ref-13); [[11]](#ref-11) (reference-WER practice, [concurrent]). Known-item recall of the topic: 0.89 (8 of 9).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wong, B., Laschowski, B. “Diffusion Latent Representations for Neural Decoding.” *bioRxiv preprint*, 2026. doi:[10.64898/2026.07.08.737343](https://doi.org/10.64898/2026.07.08.737343). bioRxiv v1, posted 2026-07-13 [wiki: doi-10.64898-2026.07.08.737343](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.64898-2026.07.08.737343/article.md)
2. <a id="ref-2"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An Accurate and Rapidly Calibrating Speech Neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609-618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). medRxiv preprint doi:10.1101/2023.12.26.23300110, posted 2023-12-26 [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: pmc-11328962-rapidcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11328962-rapidcal/article.md) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md)
3. <a id="ref-3"></a>Feghhi, E., Hu, J., Hadidi, N., Kao, J. C. “LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses.” *arXiv preprint*, 2026. arXiv:[2603.14002](https://arxiv.org/abs/2603.14002). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lightbeam-an-accurate-and-memory-efficient-ctc-decoder-for-speech-neuroprostheses) [wiki: arxiv-2603.14002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002/article.md) [wiki: arxiv-2603.14002-lightbeam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002-lightbeam/article.md)
4. <a id="ref-4"></a>Wairagkar, M., Card, N. S., Singer-Clark, T., Hou, X., Iacobacci, C., Miller, L. M., et al. “An instantaneous voice-synthesis neuroprosthesis.” *Nature*, 2025, 644(8075), 145-152. doi:[10.1038/s41586-025-09127-3](https://doi.org/10.1038/s41586-025-09127-3). bioRxiv preprint doi:10.1101/2024.08.14.607690, posted 2024-08-19 [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-instantaneous-voice-synthesis-neuroprosthesis) [wiki: pmc-12369848-voice-synth-np](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12369848-voice-synth-np/article.md) [wiki: pmc-12369848-voicesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12369848-voicesynth/article.md) [wiki: doi-10.1038-s41586-025-09127-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-025-09127-3/article.md) [wiki: doi-10.1101-2024.08.14.607690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.08.14.607690/article.md)
5. <a id="ref-5"></a>Wairagkar, M., Srinivasan, A., Card, N. S., Singer-Clark, T., Hou, X., Iacobacci, C., et al. “Brain2voice 2.0: High-performance voice synthesis brain-computer interface.” *bioRxiv preprint*, 2026. doi:[10.64898/2026.06.30.735633](https://doi.org/10.64898/2026.06.30.735633). bioRxiv v1, posted 2026-07-06 [concurrent] [wiki: doi-10.64898-2026.06.30.735633](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.64898-2026.06.30.735633/article.md)
6. <a id="ref-6"></a>Takagi, Y., Nishimoto, S. “High-resolution image reconstruction with latent diffusion models from human brain activity.” *Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 14453-14463. doi:[10.1109/CVPR52729.2023.01389](https://doi.org/10.1109/CVPR52729.2023.01389). bioRxiv preprint doi:10.1101/2022.11.18.517004
7. <a id="ref-7"></a>Guenther, F. H., Brumberg, J. S., Wright, E. J., Nieto-Castanon, A., Tourville, J. A., Panko, M., et al. “A Wireless Brain-Machine Interface for Real-Time Speech Synthesis.” *PLoS ONE*, 2009, 4(12), e8218. doi:[10.1371/journal.pone.0008218](https://doi.org/10.1371/journal.pone.0008218). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-wireless-brain-machine-interface-for-real-time-speech-synthesis) [wiki: doi-10.1371-journal.pone.0008218](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0008218/article.md) [wiki: pmc-2784218-wireless](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wireless/article.md) [wiki: pmc-2784218-wirelesssynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wirelesssynth/article.md)
8. <a id="ref-8"></a>Wilson, G. H., Stavisky, S. D., Willett, F. R., Avansino, D. T., Kelemen, J. N., Hochberg, L. R., et al. “Decoding spoken English from intracortical electrode arrays in dorsal precentral gyrus.” *Journal of Neural Engineering*, 2020, 17(6), 066007. doi:[10.1088/1741-2552/abbfef](https://doi.org/10.1088/1741-2552/abbfef). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spoken-english-from-intracortical-electrode-arrays-in-dorsal-precentral-gyrus) [wiki: doi-10.1088-1741-2552-abbfef](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-abbfef/article.md)
9. <a id="ref-9"></a>Metzger, S. L., Littlejohn, K. T., Silva, A. B., Moses, D. A., Seaton, M. P., Wang, R., et al. “A high-performance neuroprosthesis for speech decoding and avatar control.” *Nature*, 2023, 620(7976), 1037-1046. doi:[10.1038/s41586-023-06443-4](https://doi.org/10.1038/s41586-023-06443-4). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control) [wiki: doi-10.1038-s41586-023-06443-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06443-4/article.md)
10. <a id="ref-10"></a>Sato, M., Tomeoka, K., Horiguchi, I., Arulkumaran, K., Kanai, R., Sasai, S. “Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data.” *arXiv preprint*, 2024. arXiv:[2407.07595](https://arxiv.org/abs/2407.07595). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/scaling-law-in-neural-data-non-invasive-speech-decoding-with-175-hours-of-eeg-data) [wiki: arxiv-2407.07595](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.07595/article.md)
11. <a id="ref-11"></a>Suresh Chandra, S., Cai, Z., Tsao, Y., King, S., Sisman, B. “Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis without Text Decoding.” *arXiv preprint*, 2026. arXiv:[2609.04455](https://arxiv.org/abs/2609.04455). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding) [wiki: arxiv-2609.04455](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.04455/article.md) [wiki: arxiv-2609-04455-b2snet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-04455-b2snet/article.md) [wiki: arxiv-2609.04455-brain2speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.04455-brain2speech/article.md)
12. <a id="ref-12"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2025, 16, 350. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv preprint 2405.06459 (Are EEG-to-Text Models Working?) [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/evaluating-eeg-to-text-models-through-noise-based-performance-analysis) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md) [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md) [wiki: doi-10.1038-s41598-025-29587-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-29587-x/article.md)
13. <a id="ref-13"></a>Makin, J. G., Moses, D. A., Chang, E. F. “Machine translation of cortical activity to text with an encoder-decoder framework.” *Nature Neuroscience*, 2020, 23(4), 575-582. doi:[10.1038/s41593-020-0608-8](https://doi.org/10.1038/s41593-020-0608-8). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/machine-translation-of-cortical-activity-to-text-with-an-encoder-decoder-framework) [wiki: doi-10.1038-s41593-020-0608-8](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-020-0608-8/article.md)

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
- [`components/M06/diffusion-latent-targets-in-neural-speech-synthesis.csv`](../../components/M06/diffusion-latent-targets-in-neural-speech-synthesis.csv): M06 topic "diffusion-latent-targets-in-neural-speech-synthesis", every candidate paper with its decision (7345 slot-filled, 218 pattern match, usual design in 3, 6 read in full)
- [`components/M12/brain-text-generation-test-controls.csv`](../../components/M12/brain-text-generation-test-controls.csv): M12 topic "brain-text-generation-test-controls", every candidate paper with its decision (6960 slot-filled, 688 pattern match, usual design in 23, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [A generalizable speech neuroprosthesis](../a-generalizable-speech-neuroprosthesis/) (2026). Lowest error on the T12 benchmark holdout (3.77% vs 5.10%), but with other users' copies of test sentences; 7.09% without them. Pooling beats per-user models for all six users.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
