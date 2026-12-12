# Neural2Speech: A Transfer Learning Framework for Neural-Driven Speech Reconstruction

Jiawei Li, Chunxu Guo, Li Fu, Lu Fan, Edward F. Chang, Yuanning Li. ICASSP 2024 (arXiv 2023). [doi:10.1109/ICASSP48485.2024.10446614](https://doi.org/10.1109/ICASSP48485.2024.10446614) · [arXiv:2310.04644](https://arxiv.org/abs/2310.04644)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | About 20 min of heard TIMIT sentences, nine participants | Per-participant recordings |  | ● Standard |
| M02 Teacher signal | Stimulus audio as the training target | Paired audio |  | ● Standard |
| M03 Train / calibrate | Generator pretrained on 960 h LibriSpeech; LSTM adaptor per participant | No trained generator, of 20 earlier | 14 of 20 | ● Standard (Priors in 2 of 20; new is scale.) |
| M04 Use-time act | Passive listening to sentences | Production; listening in a minority |  | ● Standard |
| M05 Sensing | High-density ECoG, auditory cortex, high-gamma | ECoG grids |  | ● Standard |
| M06 Decoding | LSTM to wav2vec 2.0 features, HiFi-GAN | Spectrogram regression, of 20 earlier | 11 of 20 | ▲ Ahead (Contribution not isolated.) |
| M07 Runtime aids | None | None |  | ● Standard |
| M08 Output | Speech waveform | Speech waveform |  | ● Standard |
| M09 Confirmation | None (offline) | None |  | – Not applicable |
| M10 Correction | None (offline) | None |  | – Not applicable |
| M11 Eval reference | Stimulus audio; TIMIT phoneme labels | Stimulus audio |  | ● Standard |
| M12 Evaluation | 70/20/10 trial split; ESTOI, mel MSE, PER | Held-out trials |  | ● Standard (Baselines not described with a pretrained vocoder; no repeated runs.) |
| M13 Hardware & limits | Offline | Offline laboratory |  | ● Standard |

</details>

## Verdict

At publication the 28.6% phoneme error rate (PER) on heard TIMIT sentences from about 20 minutes of ECoG in each of nine participants [[1]](#ref-1) had no matched comparison, as earlier heard-speech reconstructions were scored on words or digits (at best 75% of digits recognized) [[2]](#ref-2) [[3]](#ref-3) or by spectrogram correlation on continuous film speech [[4]](#ref-4), never by phoneme error; today a dual-pathway decoder reaches 12.0% on the same recordings, where this paper's design scores 28.1% under the same scorer [[5]](#ref-5). The new component is the decoder route (M06): neural activity regressed onto continuous wav2vec 2.0 features and voiced by HiFi-GAN, which none of 20 earlier intracranial speech-audio decoders did (Appendix), so it is ahead by design. The training scheme (M03), a generator pretrained on 960 h of LibriSpeech with only an LSTM adaptor trained per participant, is standard: intracranial decoders had already been trained into the latent of a GAN built from public speech [[4]](#ref-4) and onto targets of a speech encoder pretrained without neural data [[6]](#ref-6). The framing that earlier decoders were "trained on neural recording data from scratch" (Sec. 1) fails for both, and 3 more of the 20 voiced their output with vocoders trained on other speech (Appendix). The strongest overreach is "large-scale pre-training is vital" (Sec. 3.2.2): neither baseline is described with a pretrained generator or vocoder, so generator and target are never separated, and a vocoder-voiced spectrogram baseline [[7]](#ref-7) is missing.

## Against the field, component by component

### M06 Decoder route: neural activity to self-supervised speech features

**Usual approach:** of 20 intracranial decoders that produced speech audio before April 2023, 11 regress a spectrogram [[8]](#ref-8) [[9]](#ref-9), 3 decode formant or vocoder parameters [[10]](#ref-10), 3 select stored units, 1 passes through articulatory kinematics [[11]](#ref-11), 1 decodes synthesizer parameters [[6]](#ref-6) and 1 a speech-GAN latent [[4]](#ref-4) (Appendix). The paper regresses 768-dimensional wav2vec 2.0 features at 49 Hz (Sec. 3.1.1-3.1.2).

**State of the art:** on the same participants with the same 70/20/10 proportions, the [later] dual-pathway decoder (eLife 2026) reaches 12.0% PER, while its acoustic pathway, this paper's design, scores 28.1% under the same scorer [[5]](#ref-5); the gain came from decoded words voiced by text-to-speech.

The nearest precedents lie outside intracranial synthesis: MEG and EEG mapped onto wav2vec 2.0 space for segment identification, with no audio [[12]](#ref-12), and video voiced through self-supervised speech units [[13]](#ref-13); [concurrent] ECoG decoders used HuBERT units (same senior author) [[14]](#ref-14) and wav2vec 2.0 features [[15]](#ref-15). The choice rests on the same group's encoding result that wav2vec 2.0 features track cortical responses (Sec. 2.1). Verdict: ahead by design, across nine participants. Its share of the ESTOI of 0.371 is not shown: no run swaps in a mel target under the same generator.

### M03 Training: generator pretrained on audio, adaptor per participant

**Usual approach:** 14 of the 20 earlier decoders train no speech generator; 3 voice spectrograms with a vocoder trained on other speech [[8]](#ref-8) [[7]](#ref-7) [[9]](#ref-9); 2 train the neural decoder into a generator or encoder pretrained without neural data [[4]](#ref-4) [[6]](#ref-6) (Appendix). The paper joins those 2 at larger scale: 960 h of audio, against about 5.5 h of Dutch speech for the GAN of Berezutskaya et al.

**State of the art:** no study isolates this step on a shared task; the best result on these recordings, 12.0% PER (eLife 2026) [[5]](#ref-5), keeps this acoustic stage. Articulatory synthesis transferred such decoders in 2021 [[16]](#ref-16).

Verdict: standard. Table 1 suggests the neural mapping, not the generator, limits the result: resynthesis reaches ESTOI 0.825 against 0.371 from neural input, though on other TIMIT sentences.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | About 20 min of heard TIMIT sentences, nine participants | Per-participant recordings | – | standard |
| M02 Training-only supervision | Stimulus audio as the training target | Paired audio | – | standard |
| M03 Training and adaptation | Generator pretrained on 960 h LibriSpeech; LSTM adaptor per participant | No trained generator, of 20 earlier (14) | – | standard |
| M04 Use-time action | Passive listening to sentences | Production; listening in a minority | – | standard |
| M05 Sensors | High-density ECoG, auditory cortex, high-gamma | ECoG grids | – | standard |
| M06 Processing and decoding | LSTM to wav2vec 2.0 features, HiFi-GAN | Spectrogram regression, of 20 earlier (11) | PER 12.0% same data ([later]; this design 28.1%) [[5]](#ref-5) | ahead |
| M07 Lexicon and LM | None | None | – | standard |
| M08 Output | Speech waveform | Speech waveform | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Stimulus audio; TIMIT phoneme labels | Stimulus audio | – | standard |
| M12 Evaluation | 70/20/10 trial split; ESTOI, mel MSE, PER | Held-out trials | – | standard |
| M13 Device and cost | Offline | Offline laboratory | – | standard |

## Where the claims outrun the evidence

- **Baselines.** Both were trained from scratch (Sec. 3.2.2), with no stated waveform stage; the MLP's mel-spectral error of 29.186 against 0.104 for the LSTM-CNN (Table 2) suggests different scaling. The pre-training conclusion is untested against the design of 3 earlier decoders (Appendix).
- **Fidelity.** Without the Laplacian loss, mel-spectral error falls from 0.067 to 0.017 while ESTOI drops from 0.371 to 0.327 (Table 2): the model trades spectral accuracy for intelligibility, though Sec. 3.2.2 calls its output high in fidelity.
- **Phoneme error rate.** Each test set holds about 60 of 599 trials, but PER uses 20 per participant (Sec. 3.2.2)<!--calc-->. The recognizer, trained "using the TIMIT set", may have seen the stimulus sentences and scores the original audio at 0.189, so the reported 0.286 sits 0.097 above its floor<!--calc-->. Listeners in the [later] full report recognized 71.6% of words [[17]](#ref-17).

## What the field needs next

- M06: mel, wav2vec 2.0 and HuBERT-unit targets compared under one pretrained generator and adaptor.
- M03: spectrogram regression voiced by a vocoder pretrained on the same 960 h, and a curve over 5 to 20 minutes of neural data.
- M12: a sentence-disjoint split and a recognizer trained without the stimulus sentences.

## Questions for the authors

- How do the baselines produce waveforms, and how is their error scaled?
- Were speech-responsive electrodes selected on all 599 trials or on training trials only?
- Do stimulus sentences recur across the split or in the recognizer's training set?
- Which wav2vec 2.0 layer is the adaptor's target: the convolutional feature encoder or a transformer block?
- Why is PER computed on 20 trials per participant, and which data selected the loss weight?

## Appendix: literature search

- **M06 intracranial-synthesis-intermediate-representation.** Inclusion rule: human decoders that turn intracranial recordings (ECoG, sEEG, depth or intracortical electrodes) into audible speech or a speech spectrogram, in any speech condition, first public before 2023-04-07 (the target's arXiv v1, 2023-10-07, minus 6 months); [concurrent] 2023-04-07 to 2024-04-07; versions merged; one label per study at its method passage. Excluded: word or phoneme classifiers with no audio output, text decoders voiced by text-to-speech, reviews, datasets, primate and noninvasive studies (noninvasive and non-neural signals checked separately as any-signal precedents). Cited works with no source text in the collection (Wang et al., ISBI 2020; Komeiji et al., ICASSP 2022) are unclassified. Keyword matches: 180 unique studies (slot-filled 7,345). Population: 20 prior decoders; spectrogram regression 11; formant or vocoder parameters 3; unit selection 3; articulatory intermediate 1; differentiable synthesizer parameters 1; speech-GAN latent 1; self-supervised speech features 0. Tier: confirmed. Absence check: keyword check of main texts in the whole collection for wav2vec, HuBERT, WavLM, data2vec or self-supervised speech representation together with a synthesis term and a neural-signal term, 189 documents; every one first public before 2023-04-07 read at the matching passage; 0 of them synthesize audio from self-supervised speech features of neural input. Read at the method passage: [[4]](#ref-4), [[6]](#ref-6), [[8]](#ref-8), [[11]](#ref-11), [[10]](#ref-10), [[9]](#ref-9), [[12]](#ref-12), [[13]](#ref-13); state of the art [[5]](#ref-5). Known-item recall: 1.0 (2 of 2 intracranial audio decoders cited by the target); 0.6 in the topic table (its own known items).
- **M03 audio-only-decoder-pretraining.** Inclusion rule: the same 20-study population, labelled by how the speech-generating part is trained. Keyword matches: 30 unique studies (slot-filled 1,526); the topic keywords catch 0 of the 5 prior intracranial decoders with a pretrained generator or separately trained vocoder (known-item recall 0.0; 0.67 in the topic table), so the population above is used. Counts: no trained generator 14; separately trained neural vocoder on other speech 3; speech generator or encoder trained without neural data with the neural decoder trained into it 2; acoustic stage trained on the participants' data 1. Tier: confirmed. Read at the method passage: [[4]](#ref-4), [[6]](#ref-6), [[7]](#ref-7); any signal [[16]](#ref-16).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Li, J., Guo, C., Fu, L., Fan, L., Chang, E. F., Li, Y. “Neural2Speech: A Transfer Learning Framework for Neural-Driven Speech Reconstruction.” *ICASSP 2024 - 2024 IEEE International Conference on Acoustics, Speech and Signal Processing*, 2024, 2200-2204. doi:[10.1109/ICASSP48485.2024.10446614](https://doi.org/10.1109/ICASSP48485.2024.10446614). arXiv:[2310.04644](https://arxiv.org/abs/2310.04644). Target. arXiv v1 posted 2023-10-07; v2 2024-01-31. [wiki: arxiv-2310.04644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.04644/article.md)
2. <a id="ref-2"></a>Akbari, H., Khalighinejad, B., Herrero, J. L., Mehta, A. D., Mesgarani, N. “Towards reconstructing intelligible speech from the human auditory cortex.” *Scientific Reports*, 2019, 9, 874. doi:[10.1038/s41598-018-37359-z](https://doi.org/10.1038/s41598-018-37359-z). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-reconstructing-intelligible-speech-from-the-human-auditory-cortex) [wiki: doi-10.1038-s41598-018-37359-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-018-37359-z/article.md) [wiki: pmc-6351601-audrecon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6351601-audrecon/article.md)
3. <a id="ref-3"></a>Pasley, B. N., David, S. V., Mesgarani, N., Flinker, A., Shamma, S. A., Crone, N. E., et al. “Reconstructing Speech from Human Auditory Cortex.” *PLoS Biology*, 2012, 10(1), e1001251. doi:[10.1371/journal.pbio.1001251](https://doi.org/10.1371/journal.pbio.1001251). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/reconstructing-speech-from-human-auditory-cortex) [wiki: doi-10.1371-journal.pbio.1001251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pbio.1001251/article.md) [wiki: pmc-3269422-pasley](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3269422-pasley/article.md) [wiki: pmc-3269422-speechrecon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3269422-speechrecon/article.md)
4. <a id="ref-4"></a>Berezutskaya, J., Ambrogioni, L., Ramsey, N. F., van Gerven, M. A. J. “Towards Naturalistic Speech Decoding from Intracranial Brain Data.” *2022 44th Annual International Conference of the IEEE Engineering in Medicine & Biology Society (EMBC)*, 2022, 3100-3104. doi:[10.1109/EMBC48229.2022.9871301](https://doi.org/10.1109/EMBC48229.2022.9871301). [wiki: doi-10.1109-embc48229.2022.9871301](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-embc48229.2022.9871301/article.md)
5. <a id="ref-5"></a>Li, J., Guo, C., Zhang, C., Chang, E. F., Li, Y. “High-fidelity neural speech reconstruction through an efficient acoustic-linguistic dual-pathway framework.” *eLife*, 2026, 14, RP109400. doi:[10.7554/eLife.109400](https://doi.org/10.7554/eLife.109400). First public as bioRxiv 10.1101/2025.09.24.678428. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/high-fidelity-neural-speech-reconstruction-through-an-efficient-acoustic-linguistic-dual-pathway-fra) [wiki: doi-10.7554-elife.109400](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.7554-elife.109400/article.md)
6. <a id="ref-6"></a>Wang, R., Chen, X., Khalilian-Gourtani, A., Yu, L., Dugan, P., Friedman, D., et al. “Distributed feedforward and feedback cortical processing supports human speech production.” *Proceedings of the National Academy of Sciences*, 2023, 120(42), e2300255120. doi:[10.1073/pnas.2300255120](https://doi.org/10.1073/pnas.2300255120). First public as bioRxiv 10.1101/2021.12.06.471521. [wiki: pmc-10589651-ffwd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10589651-ffwd/article.md)
7. <a id="ref-7"></a>Kohler, J., Ottenhoff, M. C., Goulis, S., Angrick, M., Colon, A. J., Wagner, L., et al. “Synthesizing Speech from Intracranial Depth Electrodes using an Encoder-Decoder Framework.” *arXiv*, 2021. arXiv:[2111.01457](https://arxiv.org/abs/2111.01457). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/synthesizing-speech-from-intracranial-depth-electrodes-using-an-encoder-decoder-framework) [wiki: arxiv-2111.01457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2111.01457/article.md)
8. <a id="ref-8"></a>Angrick, M., Herff, C., Mugler, E., Tate, M. C., Slutzky, M. W., Krusienski, D. J., et al. “Speech synthesis from ECoG using densely connected 3D convolutional neural networks.” *Journal of Neural Engineering*, 2019, 16(3), 036019. doi:[10.1088/1741-2552/ab0c59](https://doi.org/10.1088/1741-2552/ab0c59). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-ecog-using-densely-connected-3d-convolutional-neural-networks) [wiki: doi-10.1088-1741-2552-ab0c59](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ab0c59/article.md) [wiki: doi-10.1101-478644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-478644/article.md)
9. <a id="ref-9"></a>Berezutskaya, J., Freudenburg, Z. V., Vansteensel, M. J., Aarnoutse, E. J., Ramsey, N. F., van Gerven, M. A. J. “Direct speech reconstruction from sensorimotor brain activity with optimized deep learning models.” *Journal of Neural Engineering*, 2023, 20(5), 056010. doi:[10.1088/1741-2552/ace8be](https://doi.org/10.1088/1741-2552/ace8be). First public as bioRxiv 10.1101/2022.08.02.502503. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/direct-speech-reconstruction-from-sensorimotor-brain-activity-with-optimized-deep-learning) [wiki: doi-10.1088-1741-2552-ace8be](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ace8be/article.md) [wiki: pmc-10510111-recon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10510111-recon/article.md) [wiki: pmc-10510111-berezutskaya](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10510111-berezutskaya/article.md)
10. <a id="ref-10"></a>Guenther, F. H., Brumberg, J. S., Wright, E. J., Nieto-Castanon, A., Tourville, J. A., Panko, M., et al. “A wireless brain-machine interface for real-time speech synthesis.” *PLoS ONE*, 2009, 4(12), e8218. doi:[10.1371/journal.pone.0008218](https://doi.org/10.1371/journal.pone.0008218). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-wireless-brain-machine-interface-for-real-time-speech-synthesis) [wiki: doi-10.1371-journal.pone.0008218](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0008218/article.md) [wiki: pmc-2784218-wirelesssynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wirelesssynth/article.md) [wiki: pmc-2784218-wireless](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wireless/article.md)
11. <a id="ref-11"></a>Anumanchipalli, G. K., Chartier, J., Chang, E. F. “Speech synthesis from neural decoding of spoken sentences.” *Nature*, 2019, 568(7753), 493-498. doi:[10.1038/s41586-019-1119-1](https://doi.org/10.1038/s41586-019-1119-1). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-neural-decoding-of-spoken-sentences) [wiki: doi-10.1038-s41586-019-1119-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-019-1119-1/article.md) [wiki: pmc-9714519-speechsynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9714519-speechsynth/article.md)
12. <a id="ref-12"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5, 1097-1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
13. <a id="ref-13"></a>Hsu, W., Remez, T., Shi, B., Donley, J., Adi, Y. “ReVISE: Self-Supervised Speech Resynthesis with Visual Input for Universal and Generalized Speech Regeneration.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18796-18806. doi:[10.1109/CVPR52729.2023.01802](https://doi.org/10.1109/CVPR52729.2023.01802). arXiv:[2212.11377](https://arxiv.org/abs/2212.11377). [wiki: arxiv-2212.11377](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.11377/article.md)
14. <a id="ref-14"></a>Metzger, S. L., Littlejohn, K. T., Silva, A. B., Moses, D. A., Seaton, M. P., Wang, R., et al. “A high-performance neuroprosthesis for speech decoding and avatar control.” *Nature*, 2023, 620(7976), 1037-1046. doi:[10.1038/s41586-023-06443-4](https://doi.org/10.1038/s41586-023-06443-4). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control) [wiki: doi-10.1038-s41586-023-06443-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06443-4/article.md) [wiki: pmc-10826467-avatarnp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10826467-avatarnp/article.md)
15. <a id="ref-15"></a>Kim, M., Piao, Z., Lee, J., Kang, H. “BrainTalker: Low-Resource Brain-to-Speech Synthesis with Transfer Learning using Wav2Vec 2.0.” *arXiv*, 2023. arXiv:[2312.13600](https://arxiv.org/abs/2312.13600). [concurrent] [wiki: arxiv-2312.13600](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.13600/article.md)
16. <a id="ref-16"></a>Zhang, J., Richmond, K., Ling, Z., Dai, L. “TaLNet: Voice Reconstruction from Tongue and Lip Articulation with Transfer Learning from Text-to-Speech Synthesis.” *The Thirty-Fifth AAAI Conference on Artificial Intelligence (AAAI-21)*, 2021, 35(16), 14402-14410. doi:[10.1609/aaai.v35i16.17693](https://doi.org/10.1609/aaai.v35i16.17693). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/talnet-voice-reconstruction-from-tongue-and-lip-articulation-with-transfer-learning-from-text-to-spe) [wiki: doi-10.1609-aaai.v35i16.17693](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v35i16.17693/article.md)
17. <a id="ref-17"></a>Li, J., Guo, C., Chang, E. F., Li, Y. “Natural speech re-synthesis from direct cortical recordings using a pre-trained encoder-decoder framework.” *bioRxiv*, 2024. doi:[10.1101/2024.12.16.628596](https://doi.org/10.1101/2024.12.16.628596). Later, same group: extended report of the same decoder with a listener test. [later] [wiki: doi-10.1101-2024.12.16.628596](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.12.16.628596/article.md)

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
- [`components/M03/audio-only-decoder-pretraining.csv`](../../components/M03/audio-only-decoder-pretraining.csv): M03 topic "audio-only-decoder-pretraining", every candidate paper with its decision (1526 slot-filled, 30 pattern match, usual design in 9, 3 read in full)
- [`components/M06/intracranial-synthesis-intermediate-representation.csv`](../../components/M06/intracranial-synthesis-intermediate-representation.csv): M06 topic "intracranial-synthesis-intermediate-representation", every candidate paper with its decision (7345 slot-filled, 180 pattern match, usual design in 4, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores and cross-language pretraining are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A brain-to-text framework of decoding natural tonal sentences](../a-brain-to-text-framework-of-decoding-natural-tonal-sentences/) (2024). With a concurrent sEEG preprint, first character-level decoding of Mandarin sentences from brain implants (14-25% word error), but the language model includes the test sentences.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding and autoencoder guidance are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables](../adaptive-lda-classifier-enhances-real-time-control-of-an-eeg-brain-computer-interface-for-decoding-i/) (2024). Online EEG control of two imagined syllables: 55.7% adaptive vs 52.3% static per 500-ms window, no prior on the same measure; first controlled online test, but per-person tuning is scored in-sample.
- [An Accurate and Rapidly Calibrating Speech Neuroprosthesis](../an-accurate-and-rapidly-calibrating-speech-neuroprosthesis/) (2024). Lowest online large-vocabulary error of any speech neuroprosthesis, then and now: 2.5% WER, with 248 h of home use, in one participant. Rapid calibration is a cross-study claim.
- [Brain-to-Text Decoding with Context-Aware Neural Representations and Large Language Models](../brain-to-text-decoding-with-context-aware-neural-representations-and-large-language-models/) (2024). Best Brain-to-Text '24 result when posted (5.77% word error vs 8.93%), now passed (5.01%). Diphone outputs help; most of the lead comes from an LLM merging ten decoders, an earlier idea.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
