# MyoCodec: A Streaming Neural Codec for Electromyography

Lee, J., Avramidis, K., Lee, J., Feng, T., Dehak, N., Narayanan, S. · arXiv preprint · 2026 · [arXiv:2609.36687](https://arxiv.org/abs/2609.36687)

## Verdict

On speech synthesized from vocalized Gaddy-corpus EMG, the paper's causal system reaches 21.12% WER with Whisper large-v3 (Table 5, 100 ms lookahead, split unstated) [[1]](#ref-1); no earlier causal system was scored on this corpus, and the nearest offline figure, 12.6% for Gaddy's model retrained by the same first author on the original 99-utterance split against differently built references [[2]](#ref-2), is not a shared measure, then or today. The change that matters for speech, a frozen causal codec front end pretrained on twelve EMG corpora (M06), is standard: pretrained EMG encoders for speech synthesis already existed [[3]](#ref-3) [[4]](#ref-4) [[5]](#ref-5) and the same group had published an EMG codec [[6]](#ref-6). Streaming (M13) is also standard: causal EMG-to-speech dates from 2017, and an earlier system reached under 20 ms algorithmic latency [[4]](#ref-4), against 100 ms lookahead here. The paper's best evidence, a 6.65-point WER lead over TinyMyo under one shared causal decoder<!--calc-->, cannot be credited to the codec design: MyoCodec's pretraining included the Gaddy corpus (§2.3, Table 8), TinyMyo's included no speech EMG [[3]](#ref-3). The Table 5 row labelled Gaddy and Klein (38.49%) is their encoder feeding the paper's decoder, not their system.

## Against the field, component by component

### M06 EMG front end: frozen, pretrained causal codec

**Usual approach:** Of 20 earlier surface-EMG speech-synthesis studies (Appendix), 14 train the EMG encoder from scratch on the target corpus [[7]](#ref-7) [[2]](#ref-2); 2 pretrain on the same corpus, 3 across speakers or articulatory modalities, and 2 with self-supervision on EMG. The paper freezes an encoder pretrained on twelve corpora, 1.9% of it speech EMG (§3.4).

**State of the art:** No causal result on vocalized Gaddy EMG precedes the paper. The nearest offline figure is 12.6% WER in 2025 (Whisper large-v3, original 99-utterance split, forced-alignment transcripts as references) [[2]](#ref-2) (prior); its ground truth scores 8.6% there against 3.76% in the paper's Table 5, so references or utterances differ and the 21.12% is a cross-condition comparison only<!--calc-->.

TinyMyo, self-supervised on three non-speech EMG datasets, gave 33.54% WER on silent Gaddy EMG [[3]](#ref-3); EMG-to-speech models were pretrained on other biosignals, unlabeled EMG and other speakers [[4]](#ref-4) and multimodally [[5]](#ref-5). Discrete EMG tokens come from the same group's BioCodec, pretrained on emg2qwerty [[6]](#ref-6), which the authors call "one of the first" such codecs (§1). What is new is a causal Transformer codec used frozen.

Within the paper, MyoCodec beats TinyMyo by 27.77% to 21.12% WER, a 23.9% relative reduction<!--calc-->, and retrained BioCodec (28.33%) by 7.21 points<!--calc-->, with one downstream model and no augmentation (Appendix D, Table 5). The sides share labels but not pretraining data: the Gaddy corpus (156 channel-hours, Table 8) is in MyoCodec's pretraining, not in TinyMyo's [[3]](#ref-3), and BioCodec's retraining data are not stated. The authors call this "plug-in compatibility" (§3.4). Verdict: standard.

### M13 Streaming: codec latency versus speech latency

**Usual approach:** 15 of the same 20 earlier studies synthesize offline over whole utterances; 5 run causally or in real time, from 2017 on (Appendix), including a causal unit decoder with a 1 s receptive field [[8]](#ref-8).

**State of the art:** End-to-end streaming EMG-to-speech under 20 ms algorithmic latency in 2026, inside a 50 ms feedback target [[4]](#ref-4) (prior).

The codec is fast, 0.482 ms per 20 ms frame on one GPU and 6.18 ms on one CPU thread (Table 7; CPU in §3.2), but the speech result uses 100 ms lookahead, best at 100 to 140 ms (Fig. 4), and the decoder and speech codec are not timed. As a speech system it does not reach the earlier sub-20 ms design. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Vocalized speech EMG (Gaddy corpus) for the speech task | Recorded articulation | – | standard |
| M02 Training-only supervision | Paired audio as speech-codec latents; auxiliary phoneme loss | Paired audio targets | – | standard |
| M03 Training and adaptation | Codec pretrained on 12 EMG corpora, frozen downstream | Per-corpus training | – | standard |
| M04 Use-time action | Vocalized; causal, 100 ms lookahead | Overt speech, offline | – | standard |
| M05 Sensors | 8-channel face and neck sEMG | Facial sEMG array | – | standard |
| M06 Processing and decoding | Frozen causal Transformer codec front end | Encoder trained from scratch on the target corpus (14) | – | standard |
| M07 Lexicon and LM | None | No language model in synthesis | – | standard |
| M08 Output | Speech-codec latent to waveform | Synthesized audio | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Corpus transcripts; Whisper scoring | Corpus transcripts | – | standard |
| M12 Evaluation | One speaker; test utterances unstated | Original test split | – | not reported |
| M13 Device and cost | Codec 0.482 ms per 20 ms frame; speech at 100 ms lookahead | Offline synthesis (15) | Under 20 ms algorithmic latency, audible EMG, own corpora [[4]](#ref-4) (2026) | standard |

## Where the claims outrun the evidence

- "MyoCodec outperforms all baselines across every evaluated metric" (§3.2) holds for Table 5, but its Gaddy and Klein row is their bidirectional encoder feeding the paper's shared causal decoder (Appendix D); Gaddy's model, retrained offline by Lee et al., scored 12.6% with the same recognizer on another split [[2]](#ref-2).
- The abstract says biosignals "still lack" a streaming low-bitrate codec; the authors themselves describe BioCodec [[6]](#ref-6) as causal, so the distinction is frame-wise streaming (§1).
- The paper's Gaddy speech task (emg2speech) does not name its test utterances or count (Appendix D), so its 21.12% matches no earlier result.
- The public corpus reader assigns every vocalized Gaddy file to the pretraining train split and applies the official test and dev lists only to silent files (readers.py, read_gaddy); if the released codec was built this way, vocalized test-sentence recordings entered pretraining, contrary to §2.3 (inference from the code).

## What the field needs next

- M06: pretrain MyoCodec without the Gaddy and ALS speech corpora and rerun Table 5, and report silent EMG.
- M13: tabulate the Fig. 4 WER at 0 to 40 ms lookahead and time the full EMG-to-waveform pipeline (front end, causal decoder, speech codec).
- M12: score on the original 99-utterance test split.

## Questions for the authors

- Which Gaddy test utterances were used, and were vocalized recordings of those sentences in MyoCodec's pretraining, as the public read_gaddy split would allow?
- On what data was BioCodec retrained for the Gaddy speech task?
- What WER does the published Gaddy and Klein model reach under your scorer and split?

## Appendix: literature search

- M06, pretrained-emg-encoder-for-speech-synthesis. Inclusion rule: surface-EMG studies that synthesize speech (waveform, acoustic features, units or articulatory features) from EMG, plus EMG representation models evaluated on such a task; versions merged by title; EMG-to-text only, speech-to-EMG, non-EMG signals, physiology, perception studies and reviews excluded. Slot-filled for M06: 7,345 unique studies; keyword matches: 33 unique studies, joined with the surface-EMG modality filter into 61 candidate records; 36 records included, merged into 27 studies (20 prior, 7 concurrent), and 25 excluded with reasons; every included study labelled from its main text. Designs among the 20 prior: from scratch 14, same-corpus pretraining 2, cross-speaker or cross-modality pretraining 3, self-supervised pretraining on EMG 2 (one study in two groups). Read in full: [[2]](#ref-2), [[3]](#ref-3), [[6]](#ref-6), [[4]](#ref-4), [[5]](#ref-5). Known-item recall 1.0 (10 of 10).
- M13, causal-streaming-emg-to-speech. Same population and inclusion rule (slot-filled for M13: 6,075 unique studies; keyword matches: 33 unique studies); design compared: causal, real-time or streaming synthesis against offline synthesis. Among the 20 prior: offline 15, causal 5. Read in full: [[4]](#ref-4), [[8]](#ref-8), [[3]](#ref-3). Known-item recall 1.0 (10 of 10).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Lee, J., Avramidis, K., Lee, J., Feng, T., Dehak, N., Narayanan, S. “MyoCodec: A Streaming Neural Codec for Electromyography.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2609.36687](https://doi.org/10.48550/arXiv.2609.36687). arXiv:[2609.36687](https://arxiv.org/abs/2609.36687). Target. Read as arXiv v1. [wiki: arxiv-2609-36687-myocodec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-36687-myocodec/article.md) [wiki: arxiv-2609.36687-myocodec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.36687-myocodec/article.md)
2. <a id="ref-2"></a>Lee, J., Huang, K., Avramidis, K., Pistrosch, S., Gonzalez-Machorro, M., Lee, Y., et al. “Articulatory Feature Prediction from Surface EMG during Speech Production.” *Proc. Interspeech 2025*, 2025, 320–324. doi:[10.21437/Interspeech.2025-565](https://doi.org/10.21437/Interspeech.2025-565). arXiv:[2505.13814](https://arxiv.org/abs/2505.13814). Prior; same first author; nearest offline vocalized-EMG WER under Whisper large-v3, Gaddy's 2022 dissertation model retrained on vocalized data (M06, standing). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/articulatory-feature-prediction-from-surface-emg-during-speech-production) [wiki: arxiv-2505.13814](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13814/article.md) [wiki: isca-lee25d_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee25d_interspeech/article.md) [wiki: isca-lee25d-semgartic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee25d-semgartic/article.md)
3. <a id="ref-3"></a>Fasulo, M., Spacone, G., Ingolfsson, T. M., Li, Y., Benini, L., Cossettini, A. “TinyMyo: a Tiny Foundation Model for Flexible EMG Signal Processing at the Edge.” *IEEE Transactions on Biomedical Engineering*, 2026. doi:[10.1109/TBME.2026.3736157](https://doi.org/10.1109/TBME.2026.3736157). arXiv:[2512.15729](https://arxiv.org/abs/2512.15729). Prior (arXiv v1, December 2025); deciding prior for the pretrained EMG front end (M06).
4. <a id="ref-4"></a>Scheck, K. “Personalizing Myoelectric Silent Speech Interfaces via Cross-Speaker Training and Voice Timbre Control.” *University of Bremen (dissertation)*, 2026. doi:[10.26092/elib/5498](https://doi.org/10.26092/elib/5498). Prior (issued January 2026); EMG pretraining (M06) and streaming synthesis under 20 ms (M13). [wiki: doi-10.26092-elib.5498](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.26092-elib.5498/article.md)
5. <a id="ref-5"></a>Wu, P., Yu, B., Scheck, K., Black, A. W., Krishnapriyan, A. S., Chen, I. Y., et al. “Deep Speech Synthesis from Multimodal Articulatory Representations.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2412.13387](https://doi.org/10.48550/arXiv.2412.13387). arXiv:[2412.13387](https://arxiv.org/abs/2412.13387). Prior; multimodal pretraining for EMG-to-speech (M06). [wiki: arxiv-2412.13387](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.13387/article.md)
6. <a id="ref-6"></a>Avramidis, K., Feng, T., Jeong, W., Lee, J., Cui, W., Leahy, R. M., et al. “Neural codecs as biosignal tokenizers.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2510.09095](https://doi.org/10.48550/arXiv.2510.09095). arXiv:[2510.09095](https://arxiv.org/abs/2510.09095). Prior; same group's earlier EMG codec (M06).
7. <a id="ref-7"></a>Gaddy, D., Klein, D. “An Improved Model for Voicing Silent Speech.” *Proceedings of the 59th Annual Meeting of the Association for Computational Linguistics and the 11th International Joint Conference on Natural Language Processing (Volume 2: Short Papers)*, 2021, 175–181. doi:[10.18653/v1/2021.acl-short.23](https://doi.org/10.18653/v1/2021.acl-short.23). arXiv:[2106.01933](https://arxiv.org/abs/2106.01933). Prior; baseline encoder in the target's Table 5; trains from scratch (M06). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-improved-model-for-voicing-silent-speech) [wiki: arxiv-2106.01933](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.01933/article.md) [wiki: doi-10.18653-v1-2021.acl-short.23](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2021.acl-short.23/article.md)
8. <a id="ref-8"></a>Gowda, H. T., Comstock, D. C., Miller, L. M. “emg2speech: Synthesizing speech from electromyography using self-supervised speech models.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2510.23969](https://doi.org/10.48550/arXiv.2510.23969). arXiv:[2510.23969](https://arxiv.org/abs/2510.23969). Prior; causal EMG-to-speech decoder (M13). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/emg2speech-synthesizing-speech-from-electromyography-using-self-supervised-speech-models) [wiki: arxiv-2510.23969](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.23969/article.md)
