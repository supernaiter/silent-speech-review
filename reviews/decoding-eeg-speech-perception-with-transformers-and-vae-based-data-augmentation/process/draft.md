# Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation

Terrance Yu-Hao Chen, Yulin Chen, Pontus Soederhaell, Sadrishya Agrawal, Kateryna Shapovalenko. arXiv preprint, 2025. [arXiv:2501.04359](https://arxiv.org/abs/2501.04359)

## Verdict

On the Brennan listening EEG the paper's 26.82% top-10 word accuracy over 601 classes, on a validation split [[1]](#ref-1), shares no measure with the best earlier result on these data, 25.7 ± 2.9% top-10 among 190 test segments against a 5.3% random model [[2]](#ref-2), still the reference today; it also equals what always guessing the chapter's ten most frequent words would score, about 26.6%<!--calc-->. Both changed components are standard: an EMG-derived encoder with a closed-set classifier and a CTC sentence decoder (11 and 9 of 24 earlier studies, Appendix), and VAE-generated EEG that changed nothing at 50% or 90% replacement (Sec. 7.3). The evaluation is behind: 5 of 24 earlier perception decoders tested a brain-free or null input (Appendix) [[3]](#ref-3), while this paper gives validation values with no chance level, frequency baseline or test result. That gap undoes the agreement with "Meta's benchmark" (Sec. 7.2) and the inference that "a meaningful signal exists in the data" (Sec. 10).

## Against the field, component by component

### M06 Processing and decoding: an EMG transducer as EEG encoder

**Usual approach:** of 24 earlier decoders of perceived words, segments or sentences from scalp EEG or MEG, 11 fit a closed-set classifier and 9 a text-generating sequence decoder (Appendix). The paper runs both heads on the convolutional transformer of the EMG work of Gaddy and Klein [[4]](#ref-4), without its audio targets and vocoder (Sec. 4.1-4.2).

**State of the art:** on these data, 25.7 ± 2.9% top-10 among 190 segments, 33 listeners, three runs (2023) [[2]](#ref-2); BrainECHO [concurrent] reports BLEU [[5]](#ref-5), the same group's [later] study another measure [[6]](#ref-6).

Krishna et al. had already trained end-to-end CTC and attention recognizers on EEG recorded "while the subjects were listening" [[7]](#ref-7), so the EMG origin claimed in the v2 abstract is lineage (Appendix), and no ablation tests that encoder against an EEG-native one. The classifier plateaued within two epochs (v1, Sec. 9.1.1); the authors conclude it "exploited word distribution priors rather than learning EEG-specific features" (Sec. 7.2). Its 4.1% top-1 matches the share of "the" in the chapter, about 4.2%<!--calc-->. Verdict: standard.

### M03 Training data: VAE-generated EEG

**Usual approach:** the 3 earlier neural speech decoders with a generative model of the signal use it to transform or represent EEG, not to add samples (Appendix): GAN and VAE feature generators [[8]](#ref-8), [[9]](#ref-9) and a diffusion encoder [[10]](#ref-10). Decoding per-word latent Gaussians into replacement EEG (Sec. 4.3) is the departure.

**State of the art:** no neural speech decoder in the Appendix search, earlier or later, reports a gain from generated training samples (2025 search); the paper's result is a null.

Replacing 50% or 90% of inputs gave no gain (Sec. 7.3); the authors blame insufficient "diversity or informativeness". A classifier at the frequency prior cannot gain from samples drawn around per-word means that leave the label distribution unchanged<!--calc-->. The VAE never reached the sentence decoder, whose overfitting (training WER 2.91%, validation 93.23%, Table 3) is the real failure. Verdict: standard.

### M12 Evaluation: no floor, shared sentences

**Usual approach:** of the 24 earlier perception decoders, 18 test no brain-free input, 5 do, 1 is unclassified (Appendix); Jo et al. found that "many EEG-to-text models perform similarly or even better on noise" [[3]](#ref-3), and NeuSpeech and MAD report Gaussian-noise inputs [[11]](#ref-11), [[12]](#ref-12).

**State of the art:** on these data, top-10 beside a 5.3% random model, three runs (2023) [[2]](#ref-2).

An 8:1:1 split exists (v1, Sec. 9.1.2), yet only validation values appear, with no chance level, frequency baseline or run spread. The split was built so that "all sentences appeared in both the training and validation sets, though with data from different subjects" (v1); v2 calls the step a fix for "data leakage" (Sec. 7.2). With all 84 sentences in training, 2.91% training WER measures memorized transcripts and 93.23% validation WER shows no signal, so Sec. 10 does not follow. Verdict: behind; 5 earlier studies meet the condition, the best read being [[3]](#ref-3).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Passive listening to an audiobook chapter | Listening datasets | – | standard |
| M02 Training-only supervision | Word labels and character transcripts | Text labels | – | standard |
| M03 Training and adaptation | VAE-generated EEG replacing 50-90% of classifier inputs; masking | Generative model transforms or represents EEG, no added samples, of 3 (3) | – | standard |
| M04 Use-time action | Perception only | Perception only | – | standard |
| M05 Sensors | 61-channel laboratory EEG | Scalp EEG or MEG | – | standard |
| M06 Processing and decoding | EMG transducer encoder; 601-way classifier and CTC sentence decoder | Closed-set classifier, of 24 (11) | – | standard |
| M07 Lexicon and LM | Closed 601-word set; CTC beam search, no language model | Closed sets, no language model | – | standard |
| M08 Output | Word labels; character strings | Labels or text | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Public data; random 8:1:1 split | Public datasets | – | standard |
| M12 Evaluation | Validation only; no chance, frequency baseline or brain-free control | No brain-free control, of 24 (18) | – | behind |
| M13 Device and cost | Offline laboratory | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- **"Consistent with Meta's benchmark"** (Sec. 7.2): top-10 over 601 words, validation split, 10 listeners (v1, Sec. 9.1.1), against top-10 among 190 segments, 33 listeners (Tables 1-2 of [[2]](#ref-2)); the closeness reflects the frequency prior<!--calc-->.
- **Sec. 1** says generative augmentation and transformer modelling "improve generalization and accuracy"; Sec. 7.3 reports no gain, and Sec. 7.2 concedes "generalization remained poor".
- **Citation** (Sec. 2.2): "a recent ECoG-based decoder" with 94% whole-word accuracy is cited to a reference entry that lists Willett et al. as authors of the EEG inner-speech dataset of Nieto et al. [[13]](#ref-13).

## What the field needs next

- M12: on the Brennan EEG, report word decoders beside the most-frequent-words baseline and a brain-free input, on a held-out test split, with several seeds.
- M11: sentence-disjoint splits for sentence decoders on an 84-sentence story.
- M03: test generated EEG only once the decoder beats the frequency prior.

## Questions for the authors

- What do the classifier and the ten-most-frequent-words guess score on the test split?
- Does "data leakage" in v2 refer to the v1 split with every sentence in both sets?
- How many runs stand behind each row of Table 3?
- Which study backs the 94% figure in Sec. 2.2?

## Appendix: literature search

Window: prior = first public before 2024-07-08; [concurrent] 2024-07-08 to 2025-07-08; target first public 2025-01-08 (arXiv v1).

M06 noninvasive-perceived-word-decoder-architecture (one population, also used for M12). Inclusion rule: decoders of words, speech segments or sentences from scalp EEG or MEG recorded while participants perceive language (listening or reading), any decoder type; production-only tasks, reviews, datasets without a decoder, neurophysiology without a language decoder and acoustic or envelope reconstruction excluded; versions once.

- Counts: 7,345 slot filled studies; 503 unique studies with keyword matches, every study first public up to 2025-06 screened on title and record text, unclassified 0. Prior: 24 unique studies; [concurrent]: 10 (one, BrainECHO, without a record in the collection).
- Designs among the 24 (pattern match, unique studies): closed-set classifier 11; sequence decoder generating text 9; match/mismatch 2; contrastive retrieval 2. Usual design: closed-set classifier, 11 of 24. CTC or attention recognizer from acoustic speech recognition on listening EEG: 1 [[7]](#ref-7).
- Works the target cites: [[2]](#ref-2) included; imagined-speech, overt-speech, EMG, dataset, representation-learning and tool references excluded. Not cited: [[7]](#ref-7), [[3]](#ref-3), [[11]](#ref-11), [[12]](#ref-12).
- Read at the matching passage: [[2]](#ref-2) (Tables 1-2), [[7]](#ref-7) (Abstract), [[3]](#ref-3) (Abstract), [[11]](#ref-11) (Sec. 3.3), [[12]](#ref-12) (Sec. 4.3).
- Known-item recall: 1.0 (1 of 1, the perception decoder the target cites).

M12 noninvasive-perceived-word-evaluation. Inclusion rule: same population as above; design compared: a brain-free or null input control.

- Counts: 6,960 slot filled studies; 503 unique studies with keyword matches; same 24 prior studies.
- Designs (pattern match, unique studies, classified at the passage that reports the control): brain-free or null control 5 (noise input in training and test, Gaussian-noise input twice, shuffled input, language-model-only null); none 18; unclassified 1 (no source text). Usual design: no brain-free control, 18 of 24.
- Known-item recall: as for M06.

M03 synthetic-biosignal-training-data. Inclusion rule: speech or language decoders from neural signals (scalp EEG, MEG, ECoG, sEEG, intracortical) first public before 2024-07-08 that use a generative model (VAE, GAN, diffusion) of the neural signal, to add generated samples to training or to transform or represent the signal; generators of the speech output, signal-level augmentation, non-neural signals, neurophysiology and reviews excluded; versions once.

- Counts: 1,526 slot filled studies for the training slot; 13 unique studies with keyword matches in the topic table. Whole-collection search for a generative-model term with a generation or augmentation term and a neural-signal term: 102 identifiers, each decided: 3 included, 2 target versions, 75 excluded, 22 first public in 2025 or later.
- Designs among the 3 (pattern match, unique studies): generative model turns raw EEG features into decoder input 2 [[8]](#ref-8), [[9]](#ref-9); diffusion representation learning 1 [[10]](#ref-10); generated samples added to training 0.
- Read at the matching passage: [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10) (Abstracts).
- Known items: none; the target cites generative augmentation only outside neural signals (its references 14-15).

## References

Numbered by first citation. BibTeX in the same order and keys: [decoding-eeg-speech-perception-with-transformers-and-vae-based-data-augmentation.bib](decoding-eeg-speech-perception-with-transformers-and-vae-based-data-augmentation.bib).

1. <a id="ref-1"></a>Chen, T. Y., Chen, Y., Soederhaell, P., Agrawal, S., Shapovalenko, K. “Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation.” *arXiv*, 2025. doi:[10.48550/arXiv.2501.04359](https://doi.org/10.48550/arXiv.2501.04359). arXiv:[2501.04359](https://arxiv.org/abs/2501.04359). Target. arXiv v1 8 Jan 2025; v2 29 Dec 2025 (same reported values). [wiki: arxiv-2501-04359-augvae](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501-04359-augvae/article.md) [wiki: arxiv-2501.04359](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04359/article.md)
2. <a id="ref-2"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5, 1097–1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Prior. arXiv v1 25 Aug 2022. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
3. <a id="ref-3"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2025. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Prior. arXiv v1 10 May 2024 titled "Are EEG-to-Text Models Working?". [wiki: doi-10.1038-s41598-025-29587-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-29587-x/article.md) [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md)
4. <a id="ref-4"></a>Gaddy, D., Klein, D. “Digital Voicing of Silent Speech.” *Proc. 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP)*, 2020, 5521-5530. doi:[10.18653/v1/2020.emnlp-main.445](https://doi.org/10.18653/v1/2020.emnlp-main.445). arXiv:[2010.02960](https://arxiv.org/abs/2010.02960). Prior; EMG lineage of the target's encoder. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/digital-voicing-of-silent-speech) [wiki: arxiv-2010.02960](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.02960/article.md) [wiki: doi-10.18653-v1-2020.emnlp-main.445](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2020.emnlp-main.445/article.md)
5. <a id="ref-5"></a>Li, J., Song, Z., Wang, J., Zhang, M., Liu, H., Zhang, M., et al. “BrainECHO: Semantic Brain Signal Decoding through Vector-Quantized Spectrogram Reconstruction for Whisper-Enhanced Text Generation.” *Findings of the Association for Computational Linguistics: ACL 2025*, 2025. doi:[10.18653/v1/2025.findings-acl.142](https://doi.org/10.18653/v1/2025.findings-acl.142). arXiv:[2410.14971](https://arxiv.org/abs/2410.14971). Concurrent. arXiv v1 19 Oct 2024. [concurrent]
6. <a id="ref-6"></a>Auster, Q., Shapovalenko, K., Ma, C., Sun, D. “A Penny for Your Thoughts: Decoding Speech from Inexpensive Brain Signals.” *arXiv*, 2025. doi:[10.48550/arXiv.2511.04691](https://doi.org/10.48550/arXiv.2511.04691). arXiv:[2511.04691](https://arxiv.org/abs/2511.04691). Later; same group (Shapovalenko co-author), same EEG data. [later] [wiki: arxiv-2511.04691](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.04691/article.md)
7. <a id="ref-7"></a>Krishna, G., Han, Y., Tran, C., Carnahan, M., Tewfik, A. H. “State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG.” *arXiv*, 2019. doi:[10.48550/arXiv.1908.05743](https://doi.org/10.48550/arXiv.1908.05743). arXiv:[1908.05743](https://arxiv.org/abs/1908.05743). Prior. [wiki: arxiv-1908.05743-eegasr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.05743-eegasr/article.md)
8. <a id="ref-8"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “Improving EEG based continuous speech recognition using GAN.” *arXiv*, 2020. doi:[10.48550/arXiv.2006.01260](https://doi.org/10.48550/arXiv.2006.01260). arXiv:[2006.01260](https://arxiv.org/abs/2006.01260). Prior. [wiki: arxiv-2006.01260-eeggan](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2006.01260-eeggan/article.md)
9. <a id="ref-9"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “Constrained Variational Autoencoder for improving EEG based Speech Recognition Systems.” *arXiv preprint*, 2020. doi:[10.48550/arXiv.2006.02902](https://doi.org/10.48550/arXiv.2006.02902). arXiv:[2006.02902](https://arxiv.org/abs/2006.02902). Prior. [wiki: arxiv-2006.02902-eegvae](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2006.02902-eegvae/article.md)
10. <a id="ref-10"></a>Kim, S., Lee, Y., Lee, S., Lee, S. “Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG.” *Proc. Interspeech 2023*, 2023, 1159–1163. doi:[10.21437/Interspeech.2023-1381](https://doi.org/10.21437/Interspeech.2023-1381). arXiv:[2307.14389](https://arxiv.org/abs/2307.14389). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/diff-e-diffusion-based-learning-for-decoding-imagined-speech-eeg) [wiki: arxiv-2307.14389](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.14389/article.md) [wiki: arxiv-2307-14389-diffe](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307-14389-diffe/article.md) [wiki: isca-kim23g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim23g_interspeech/article.md) [wiki: isca-kim23g-diffe](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim23g-diffe/article.md)
11. <a id="ref-11"></a>Yang, Y., Duan, Y., Zhang, Q., Jo, H., Zhou, J., Lee, W. H., et al. “NeuSpeech: Decode Neural signal as Speech.” *arXiv*, 2024. arXiv:[2403.01748](https://arxiv.org/abs/2403.01748). Prior. [wiki: arxiv-2403.01748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.01748/article.md)
12. <a id="ref-12"></a>Yang, Y., Jo, H., Duan, Y., Zhang, Q., Zhou, J., Hu, X., et al. “MAD: Multi-Alignment MEG-to-Text Decoding.” *arXiv*, 2024. arXiv:[2406.01512](https://arxiv.org/abs/2406.01512). Prior. [wiki: arxiv-2406.01512](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.01512/article.md)
13. <a id="ref-13"></a>Nieto, N., Peterson, V., Rufiner, H. L., Kamienkowski, J. E., Spies, R. “Thinking out loud, an open-access EEG-based BCI dataset for inner speech recognition.” *Scientific Data*, 2022, 9, 52. doi:[10.1038/s41597-022-01147-2](https://doi.org/10.1038/s41597-022-01147-2). Prior; the target's reference [17] lists this dataset under other authors. [wiki: doi-10.1038-s41597-022-01147-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01147-2/article.md)
