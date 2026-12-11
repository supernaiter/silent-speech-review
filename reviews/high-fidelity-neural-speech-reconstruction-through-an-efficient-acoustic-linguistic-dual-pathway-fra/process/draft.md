# High-fidelity neural speech reconstruction through an efficient acoustic-linguistic dual-pathway framework

Li J, Guo C, Zhang C, Chang EF, Li Y. eLife, 2026 (preprint 2025). [doi:10.7554/eLife.109400](https://doi.org/10.7554/eLife.109400)

## Verdict

On nine participants' 20-minute ECoG recordings of heard TIMIT sentences, the paper reaches 12.0% phoneme error rate and 18.9% word error rate (ASR-scored) [[1]](#ref-1), against 28.6% PER for the group's earlier acoustic-only decoder on the same recordings [[2]](#ref-2); no later result on these recordings exists, so it is still the best on this task. The component that carries the gain is the decoder (M06), and it is ahead by result: the paper's own acoustic pathway, scored the same way, sits at 28.1% PER and 74.6% WER. It is not ahead by design: 27 of 30 earlier intracranial decoders that produce audible speech vocode regressed acoustic features, but a Mandarin decoder from a team that included the senior author already merged decoded linguistic labels with an acoustic neural stream into one waveform [[3]](#ref-3), and decoded text was already spoken in a cloned voice [[4]](#ref-4) (Appendix). The intelligibility comes from the word decoder plus text-to-speech, which alone reaches 17.7% WER; merging adds spectral similarity and costs naturalness, so "resolving the acoustic-linguistic trade-off" (Abstract) overstates what the fusion adds. The neural-dependence control covers only the acoustic pathway, not the part that produces the words.

## Against the field, component by component

### M06 Decoding: acoustic and linguistic pathways merged by voice cloning

**Usual approach:** 27 of 30 earlier intracranial decoders with audio output regress acoustic, articulatory or latent speech features and vocode them (Appendix), from heard digits [[5]](#ref-5) to this group's sentences [[6]](#ref-6). The paper adds a word-token decoder voiced by pretrained text-to-speech, in a voice cloned from the acoustic path's output.

**State of the art:** For heard ECoG sentences the best earlier result is the group's acoustic-only decoder on the same recordings (2024): PER 28.6%, 71.6% of words recognized by listeners [[2]](#ref-2). This paper's 12.0% is now the best; no [later] study reports on these data (Appendix).

The gain survives a matched comparison: acoustic pathway to final output, WER 74.6% to 18.9% and PER 28.1% to 12.0% (57% relative<!--calc-->), same participants, split and scorer (Results), close to Neural2Speech's 0.286 PER on these data [[6]](#ref-6). The design has precedents, two of them uncited (Liu et al. and Card et al.). Liu et al. synthesized speech "by combining tonal syllable labels with nondiscriminant speech neural activity" [[3]](#ref-3); Metzger et al. decoded text and audio from the same cortex and personalized the voice from a pre-injury clip [[7]](#ref-7); Card et al. voiced decoded words with text-to-speech built to sound like the pre-ALS voice [[4]](#ref-4). What is new is that the voice reference itself comes from neural decoding rather than from a recording of the speaker. Verdict: ahead, by result on a matched condition, not as a first design.

Against the linguistic path alone, the merged output has higher mel-spectrogram R² (0.824 vs 0.627) but no better WER (18.9% vs 17.7%) and lower MOS (3.956 vs 4.822) (Results). The claimed "37.4% improvement in MOS scores over conventional methods" (Discussion) is over the paper's own acoustic path (2.878).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | About 20 min of ECoG per participant listening to TIMIT sentences, nine participants | Per-participant recordings | – | standard |
| M02 Training-only supervision | Stimulus audio and word transcripts | Paired audio or labels | – | standard |
| M03 Training and adaptation | Speech autoencoder pretrained on 960 h LibriSpeech; frozen Parler-TTS; CosyVoice 2.0 fine-tuned on TIMIT training sentences; per-participant adaptors | Per-participant training | – | standard |
| M04 Use-time action | Passive listening to sentences | Overt or attempted production | – | standard |
| M05 Sensors | High-density ECoG over lateral temporal cortex; speech-responsive electrodes | ECoG grids | – | standard |
| M06 Processing and decoding | LSTM adaptor into a pretrained speech latent and vocoder, plus a Transformer word-token decoder and text-to-speech, merged by voice cloning | Acoustic regression and vocoding (27) | Same recordings: PER 28.6% acoustic-only [[2]](#ref-2); this paper 12.0% | ahead |
| M07 Lexicon and LM | None stated; language priors inside the text-to-speech model | None | – | standard |
| M08 Output | Speech waveform in a voice cloned from the decoded audio | Speech waveform | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | TIMIT transcripts and stimulus audio | Stimulus transcripts | – | standard |
| M12 Evaluation | Random 70/20/10 trial split; WER by Whisper base; MOS; noise control on the acoustic path only | Held-out trials, objective and listener scores | – | standard |
| M13 Device and cost | Offline; synthesis two to three times the speech duration on one GPU | Offline laboratory | – | standard |

## Where the claims outrun the evidence

- The noise-replacement control (Fig. 3, supp. 3) covers the acoustic path only. The word decoder, which produces the intelligibility, is trained on about 14 minutes per participant with a random trial split<!--calc-->, and has no such control. The authors' answer to reviewers is partial evidence: 92 of 219 test words (42.0%) are absent from training, and WER does not track word overlap (Author response).
- Methods (Voice cloning) state that "Whisper first transcribes the original speech to provide accurate text prompts"; Results say it comes from the linguistic path. If Methods is right, the final WER does not measure neural decoding [[1]](#ref-1).
- The authors concede that the text-to-speech model "likely performs an implicit 'error correction'" (Discussion), and WER is scored by Whisper base (Methods); both favor fluent English, so WER rewards plausibility as well as decoded content [[1]](#ref-1).
- Voice identity is claimed but no speaker-similarity score is reported; mel-spectrogram R² rewards content alignment as much as timbre [[1]](#ref-1).
- "Enabling real-time speech reconstruction" (Discussion) conflicts with the authors' limitation that synthesis takes two to three times the speech duration [[1]](#ref-1).
- Results give 599 sentences, Methods 499 [[1]](#ref-1).

## What the field needs next

- M06: noise-replacement and shuffled-trial controls on the word decoder, plus a split in which no test sentence text appears in training.
- M12: human transcription of the final audio alongside ASR scoring, and a speaker-verification score against each original talker.

## Questions for the authors

- Which text drives the cloning step in the evaluated pipeline: the original speech transcript or the linguistic path's output?
- Does any test sentence's text also occur among the training trials?
- What is the WER of the linguistic path when its ECoG input is replaced with noise?

## Appendix: literature search

Population: decoders that turn intracranial recordings (ECoG, stereo-EEG, depth or intracortical electrodes) into audible speech, in any speech condition, first public before 2025-03, every candidate decided, versions and repeated reports of one system merged by title. Target first public 2025-09 (bioRxiv); [concurrent] 2025-03 to 2026-03.

- M06 intracranial-speech-synthesis-acoustic-and-linguistic-pathways (new). Inclusion rule: the population above; design compared is how the audio is produced: acoustic features regressed and vocoded; decoded text read by text-to-speech; text and acoustic outputs decoded in parallel; or decoded linguistic labels merged with an acoustic neural stream. Excluded: text-only or class-only decoders without audio, reviews, evaluation methods, non-speech sounds, noninvasive and fMRI studies (including the fMRI coarse-to-fine audio work the target cites). Counts: slot-filled 7,345 unique studies (M06); keyword matches (intracranial term near a synthesis term) 329 unique studies (component text); records screened with an intracranial modality and an audio-output term 110, all decided. Among the 30 prior (confirmed): acoustic only 27; decoded text read by text-to-speech 1 [[4]](#ref-4); parallel text and audio outputs 1 [[7]](#ref-7); decoded linguistic labels merged with an acoustic neural stream 1 [[3]](#ref-3). [concurrent] 3 and [later] 6, all acoustic only except one later text-to-speech system. Known-item recall 1.0 (5 items). Read: [[6]](#ref-6), [[3]](#ref-3), [[7]](#ref-7), [[4]](#ref-4), [[5]](#ref-5) (prior), [[2]](#ref-2) (state of the art).

## References

Numbered by first citation. BibTeX in the same order and keys: [high-fidelity-neural-speech-reconstruction-through-an-efficient-acoustic-linguistic-dual-pathway-fra.bib](high-fidelity-neural-speech-reconstruction-through-an-efficient-acoustic-linguistic-dual-pathway-fra.bib).

1. <a id="ref-1"></a>Li, J., Guo, C., Zhang, C., Chang, E. F., Li, Y. “High-fidelity neural speech reconstruction through an efficient acoustic-linguistic dual-pathway framework.” *eLife*, 2026, 14, RP109400. doi:[10.7554/eLife.109400](https://doi.org/10.7554/eLife.109400). Target; first public as bioRxiv preprint 10.1101/2025.09.24.678428. [wiki: doi-10.7554-elife.109400](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.7554-elife.109400/article.md) [wiki: pmc-12962650-dualpath](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12962650-dualpath/article.md) [wiki: pmc-12962650-hiresrecon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12962650-hiresrecon/article.md)
2. <a id="ref-2"></a>Li, J., Guo, C., Chang, E. F., Li, Y. “Natural speech re-synthesis from direct cortical recordings using a pre-trained encoder-decoder framework.” *bioRxiv*, 2024. doi:[10.1101/2024.12.16.628596](https://doi.org/10.1101/2024.12.16.628596). Prior, same group and recordings; state of the art for M06. [wiki: doi-10.1101-2024.12.16.628596](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.12.16.628596/article.md)
3. <a id="ref-3"></a>Liu, Y., Zhao, Z., Xu, M., Yu, H., Zhu, Y., Zhang, J., et al. “Decoding and synthesizing tonal language speech from brain activity.” *Science Advances*, 2023, 9(23), eadh0478. doi:[10.1126/sciadv.adh0478](https://doi.org/10.1126/sciadv.adh0478). Prior; merged decoded linguistic labels with an acoustic neural stream; deciding prior for M06. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-and-synthesizing-tonal-language-speech-from-brain-activity) [wiki: pmc-10256166-tonal-synth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10256166-tonal-synth/article.md) [wiki: pmc-10256166-tonaldecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10256166-tonaldecode/article.md) [wiki: doi-10.1126-sciadv.adh0478](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1126-sciadv.adh0478/article.md)
4. <a id="ref-4"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An Accurate and Rapidly Calibrating Speech Neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609-618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). Prior (medRxiv 2023-12); decoded text voiced by text-to-speech in the pre-ALS voice. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: pmc-11328962-rapidcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11328962-rapidcal/article.md) [wiki: doi-10.1056-NEJMoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-NEJMoa2314132/article.md) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md)
5. <a id="ref-5"></a>Akbari, H., Khalighinejad, B., Herrero, J. L., Mehta, A. D., Mesgarani, N. “Towards reconstructing intelligible speech from the human auditory cortex.” *Scientific Reports*, 2019, 9, 874. doi:[10.1038/s41598-018-37359-z](https://doi.org/10.1038/s41598-018-37359-z). Prior; heard-speech reconstruction to vocoder parameters. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-reconstructing-intelligible-speech-from-the-human-auditory-cortex) [wiki: doi-10.1038-s41598-018-37359-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-018-37359-z/article.md) [wiki: pmc-6351601-audrecon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6351601-audrecon/article.md)
6. <a id="ref-6"></a>Li, J., Guo, C., Fu, L., Fan, L., Chang, E. F., Li, Y. “Neural2Speech: A Transfer Learning Framework for Neural-Driven Speech Reconstruction.” *ICASSP 2024 - IEEE International Conference on Acoustics, Speech and Signal Processing*, 2024, 2200-2204. doi:[10.1109/ICASSP48485.2024.10446614](https://doi.org/10.1109/ICASSP48485.2024.10446614). arXiv:[2310.04644](https://arxiv.org/abs/2310.04644). Prior, same group and recordings; acoustic pathway lineage. [wiki: arxiv-2310.04644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.04644/article.md)
7. <a id="ref-7"></a>Metzger, S. L., Littlejohn, K. T., Silva, A. B., Moses, D. A., Seaton, M. P., Wang, R., et al. “A high-performance neuroprosthesis for speech decoding and avatar control.” *Nature*, 2023, 620(7976), 1037-1046. doi:[10.1038/s41586-023-06443-4](https://doi.org/10.1038/s41586-023-06443-4). Prior; text and audio decoded in parallel, voice personalized from a pre-injury clip. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control) [wiki: doi-10.1038-s41586-023-06443-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06443-4/article.md)
