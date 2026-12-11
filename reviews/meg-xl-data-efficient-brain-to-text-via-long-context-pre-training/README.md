# MEG-XL: Data-Efficient Brain-to-Text via Long-Context Pre-Training

Jayalath D, Parker Jones O. ICML 2026 (arXiv preprint, first public 2026). [arXiv:2602.02494](https://arxiv.org/abs/2602.02494) · [doi:10.48550/arXiv.2602.02494](https://doi.org/10.48550/arXiv.2602.02494)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | R e s t ,   m o t o r   a n d   l i s t e n i n g   M E G | Listening or reading |  | ● Standard (Public corpora.) |
| M02 Teacher signal | M a s k e d   B i o C o d e c - c o d e   p r e d i c t i o n ;   T 5   w o r d   t a r g e t s | LaBraM and d'Ascoli lines |  | ● Standard (EEG tokenizer on MEG.) |
| M03 Train / calibrate | S e l f - s u p e r v i s e d ,   1 5 0 - s   c o n t e x t ,   a b o u t   3 0 0   h | Task objective only | 33 of 36 | ▲ Ahead (Ahead on multi-subject corpora; behind supervised on deep single-subject data.) |
| M04 Use-time act | P e r c e i v e d   s p e e c h | Perception |  | ● Standard (No imagined speech.) |
| M05 Sensing | M E G ,   5 0   H z | MEG or EEG |  | ● Standard (Aliasing risk conceded.) |
| M06 Decoding | J o i n t   t r a n s f o r m e r   o v e r   5 0   w o r d   w i n d o w s | d'Ascoli line |  | ● Standard (Overlapping windows.) |
| M07 Runtime aids | N o n e ;   f i x e d   5 0   w o r d s | None |  | ● Standard (Closed vocabulary.) |
| M08 Output | O n e   o f   5 0   w o r d s | Closed-set retrieval |  | ● Standard (Falls at 250 words.) |
| M09 Confirmation | N o n e | None |  | – Not applicable (Offline.) |
| M10 Correction | N o n e | None |  | – Not applicable (Offline.) |
| M11 Eval reference | D a t a s e t   w o r d   l a b e l s | Dataset labels |  | ● Standard (Corpora in pre-training validation.) |
| M12 Evaluation | C h a n c e   b a s e l i n e   o n l y ,   t h r e e   s e e d s | No no-brain control | 30 of 36 | ▼ Behind (Best comparable work ran a generic one; none preserved overlap.) |
| M13 Hardware & limits | O f f l i n e   G P U | Offline |  | ● Standard (Clinical use distant.) |

</details>

## Verdict

At first public, MEG-XL [[1]](#ref-1) set the best result on its multi-subject listening-MEG corpora with 13% of the training data: 47.0% and 54.9% top-10 balanced accuracy over 50 words on MEG-MASC and Armeni, against about 22% and 44% for the authors' re-run of the supervised decoder of d'Ascoli et al. [[2]](#ref-2) (Fig. 3) and 33.2% and 26.3% for the best foundation model, LaBraM [[3]](#ref-3) (Table 1); on the deep single-subject LibriBrain it stays below the supervised decoder (57.3% against about 64%), and no later work reports this condition. The changed component, pre-training (M03), is ahead by result on the multi-subject corpora; 33 of 36 earlier perception decoders train the brain encoder on the task alone and none pre-trains on other recordings (Appendix). The evaluation (M12) is behind: 6 of 36 earlier decoders ran a no-brain input control [[4]](#ref-4) and MEG-XL runs none, while it reads overlapping 3-second windows jointly, the input on which the d'Ascoli decoder scores 22.0% with no brain signal against 22.3% on real MEG in a [later] test [[5]](#ref-5). The gain over foundation models fed the same input format holds; whether the absolute "47–57% against a 20% random baseline" (Sec. 3.1) comes from the brain is, by inference, open.

## Against the field, component by component

### M03 Training: long-context self-supervised pre-training

**Usual approach:** 33 of 36 earlier perception word or text decoders from EEG or MEG train the brain encoder only on the supervised task; EEG2TEXT [[6]](#ref-6), DeWave [[7]](#ref-7) and CET-MAE [[8]](#ref-8) pre-train on the task EEG itself, and none on recordings from other datasets or people (Appendix). Self-supervised models such as Brain's Bitter Lesson [[9]](#ref-9) and BrainOmni [[10]](#ref-10) existed outside word decoding, with contexts 5–300× shorter than 150 seconds (Sec. 1).

**State of the art:** MEG-XL itself on MEG-MASC and Armeni at low data (2026); the re-run supervised decoder on LibriBrain (Fig. 3). The [later] LibriBrain100 benchmark shows the same split on different data (2026, Fig. 14) [[11]](#ref-11).

At 13% of the data MEG-XL leads the best foundation model by 13.8, 28.6 and 17.0 points on MEG-MASC, Armeni and LibriBrain, and the re-run supervised decoder by about 25 and 11 points on the first two while trailing it by about 7 on LibriBrain<!--calc--> (Table 1, Fig. 3). With all data it trails the supervised decoder by about 7 points on Armeni and 11 on LibriBrain<!--calc--> (Fig. 3), so "joint best with all data" (Sec. 3.1) holds among foundation models only. The randomly initialised MEG-XL stays below the pre-trained one (Fig. 3), and the 100-Hz rerun keeps 41.9%, 51.7% and 52.2% at 13%, 8.7 to 25.4 points above every foundation-model baseline (Table 5)<!--calc-->. Verdict: ahead by result on the multi-subject corpora, behind supervised training on deep single-subject data from about 2.5 hours, as the authors concede (Sec. 3.2). Context length is not isolated: baselines differ in corpus and size, and BIOT and LaBraM see 24 and 15 seconds (Appendix A.3).

### M12 Evaluation: no no-brain control on overlapping windows

**Usual approach:** 30 of 36 earlier perception decoders report accuracy against chance only; 6 run a generic no-brain input control [[12]](#ref-12), [[13]](#ref-13), [[14]](#ref-14), among them the authors' own LibriBrain decoder, which feeds noise of matched mean and standard deviation to the trained model (Table 3) [[4]](#ref-4) (Appendix). None of the 36 preserves window overlap in its control (Appendix).

**State of the art:** the best protocol now is that of the [later] timing-shortcut study (2026): an overlap-preserving synthetic input plus a run with the overlap removed, applied to the d'Ascoli joint-window decoder [[5]](#ref-5).

MEG-XL fine-tunes on the same input construction, 50 three-second windows from 0.5 seconds before each word onset attended jointly (Sec. 3), so the same timing cue is probably available to it; this is an inference, since the shortcut study tests only the d'Ascoli decoder. If so, the "47–57%" (Sec. 3.1) shows word information only once an overlap-preserving no-brain input is scored. Verdict: behind the best comparable work, the authors' own 2025 decoder with a generic no-brain control; the overlap-preserving control MEG-XL needs had no precedent before the [later] study.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Rest, motor and listening MEG | Listening or reading | – | standard |
| M02 Training-only supervision | Masked BioCodec-code prediction; T5 word targets | LaBraM and d'Ascoli lines | – | standard |
| M03 Training and adaptation | Self-supervised, 150-s context, about 300 h | Task objective only (33) | Itself on MEG-MASC and Armeni; supervised re-run of [[2]](#ref-2) on LibriBrain | ahead |
| M04 Use-time action | Perceived speech | Perception | – | standard |
| M05 Sensors | MEG, 50 Hz | MEG or EEG | – | standard |
| M06 Processing and decoding | Joint transformer over 50 word windows | d'Ascoli line | – | standard |
| M07 Lexicon and LM | None; fixed 50 words | None | – | standard |
| M08 Output | One of 50 words | Closed-set retrieval | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Dataset word labels | Dataset labels | – | standard |
| M12 Evaluation | Chance baseline only, three seeds | No no-brain control (30) | – | behind |
| M13 Device and cost | Offline GPU | Offline | – | standard |

## Where the claims outrun the evidence

- Context length is credited for the data efficiency (Abstract), but the evidence for it comes from linear probes at 7% of the data and masked-token prediction (Fig. 4, Fig. 5), not from fine-tuning with context varied.
- The public pre-training configuration holds out Armeni session 010 and MEG-MASC subjects 03 and 11 for validation (configs/train_criss_cross_multi_50hz_med.yaml), so evaluation corpora informed checkpoint selection; the paper states no subject-overlap audit (Sec. 3).
- Top-250 retrieval gives 25.4% at full data on LibriBrain with no chance level (Table 4), against 0.3621 for the dataset paper's supervised decoder on a held-out session [[15]](#ref-15); the splits differ, so this is no measured gap.

## What the field needs next

- M12: score every data fraction with an overlap-preserving synthetic input and with independently decoded windows.
- M03: vary pre-training context in fine-tuning with corpus, steps and model fixed.
- M11: keep evaluation corpora out of pre-training validation; test on held-out sessions.

## Questions for the authors

- What do MEG-XL and the supervised baseline score with a synthetic signal that keeps the window overlap?
- Were Armeni session 010 and MEG-MASC subjects 03 and 11 used to select the reported checkpoint?
- Is the top-50 vocabulary ranked on training data only, which seeds underlie Table 1, and what is chance for top-250 retrieval?

## Appendix: literature search

- Shared population. Decoders of words, speech segments or sentences from scalp EEG or MEG recorded while participants perceive language (listening or reading); production-only tasks, reviews, datasets without a decoder, neurophysiology, acoustic reconstruction, sub-word units, spellers and other signals excluded; versions merged. Prior = first public before 2025-08-02; [concurrent] 2025-08-02 to 2026-08-02; [later] after. Built from the 39 prior decoders of the 2026-05 screen of the topic table and the 2025-05 screen, re-dated: 35 prior, 6 [concurrent], target excluded; the LibriBrain dataset paper is included for its word classifier; CET-MAE, absent from the collection, is appended and included: 36 prior.
- M03 perceived-word-decoder-brain-encoder-pretraining. Inclusion rule: the shared population; design compared is self-supervised pre-training of the brain encoder before supervised word or text decoding, on the task recordings or on other recordings (a pretrained speech or language model on the stimulus or output side does not count). Slot-filled 1,526 unique studies; keyword matches 688 unique studies. Among the 36 prior: supervised task objective only 33; self-supervised pre-training on the task recordings 3 (EEG2TEXT, DeWave, CET-MAE); on other recordings 0. Self-supervised brain models without a word decoder (Brain's Bitter Lesson, LaBraM, BIOT, EEGPT, BrainOmni) enter as the target's re-trained baselines. Read in full: [[6]](#ref-6), [[2]](#ref-2), [[15]](#ref-15), [[11]](#ref-11). Known-item recall 1.0 (5 of 5 word decoders the target cites).
- M12 noninvasive-perceived-word-evaluation. Inclusion rule: the shared population; design compared is a no-brain input control (noise, synthetic or shuffled brain input). Slot-filled 6,960 unique studies; keyword matches 503 unique studies. Among the 36 prior: generic no-brain input control 6 (Jo 2024, NeuSpeech, MAD, a 2023 cross-subject splitting study, a 2024 EEG passage-retrieval study, Jayalath 2025), overlap-preserving 0; none 30 (one with language-model-only null sequences). Read in full: [[12]](#ref-12), [[13]](#ref-13), [[14]](#ref-14), [[4]](#ref-4), [[5]](#ref-5). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Jayalath, D., Parker Jones, O. “MEG-XL: Data-Efficient Brain-to-Text via Long-Context Pre-Training.” *International Conference on Machine Learning (ICML)*, 2026. doi:[10.48550/arXiv.2602.02494](https://doi.org/10.48550/arXiv.2602.02494). arXiv:[2602.02494](https://arxiv.org/abs/2602.02494). Target; v2 (2026-05-09) read, v1 (2026-02-02) Table 1 identical. [wiki: arxiv-2602.02494](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.02494/article.md)
2. <a id="ref-2"></a>d'Ascoli, S., Bel, C., Rapin, J., Banville, H., Benchetrit, Y., Pallier, C., et al. “Towards decoding individual words from non-invasive brain recordings.” *Nature Communications*, 2025, 16, 10521. doi:[10.1038/s41467-025-65499-0](https://doi.org/10.1038/s41467-025-65499-0). arXiv:[2412.17829](https://arxiv.org/abs/2412.17829). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings) [wiki: pmc-12658044-word-meg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-word-meg/article.md) [wiki: pmc-12658044-worddec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-worddec/article.md) [wiki: doi-10.1038-s41467-025-65499-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-65499-0/article.md)
3. <a id="ref-3"></a>Jiang, W., Zhao, L., Lu, B. “Large Brain Model for Learning Generic Representations with Tremendous EEG Data in BCI.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2405.18765](https://arxiv.org/abs/2405.18765).
4. <a id="ref-4"></a>Jayalath, D., Landau, G., Parker Jones, O. “Unlocking Non-Invasive Brain-to-Text.” *arXiv preprint*, 2025. arXiv:[2505.13446](https://arxiv.org/abs/2505.13446). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unlocking-non-invasive-brain-to-text) [wiki: arxiv-2505.13446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13446/article.md)
5. <a id="ref-5"></a>Jayalath, D., Parker Jones, O. “Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text.” *arXiv preprint*, 2026. arXiv:[2609.40359](https://arxiv.org/abs/2609.40359). [later] [wiki: arxiv-2609-40359-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-shortcuts/article.md) [wiki: arxiv-2609.40359](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359/article.md) [wiki: arxiv-2609-40359-timingshort](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-timingshort/article.md) [wiki: arxiv-2609.40359-b2t-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359-b2t-shortcuts/article.md)
6. <a id="ref-6"></a>Liu, H., Hajialigol, D., Antony, B., Han, A., Wang, X. “EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer.” *arXiv preprint*, 2024. arXiv:[2405.02165](https://arxiv.org/abs/2405.02165). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg2text-open-vocabulary-eeg-to-text-decoding-with-eeg-pre-training-and-multi-view-transformer) [wiki: arxiv-2405.02165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.02165/article.md)
7. <a id="ref-7"></a>Duan, Y., Zhou, J., Wang, Z., Wang, Y., Lin, C. “DeWave: Discrete EEG Waves Encoding for Brain Dynamics to Text Translation.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2023. arXiv:[2309.14030](https://arxiv.org/abs/2309.14030).
8. <a id="ref-8"></a>Wang, J., Song, Z., Ma, Z., Qiu, X., Zhang, M., Zhang, Z. “Enhancing EEG-to-Text Decoding through Transferable Representations from Pre-trained Contrastive EEG-Text Masked Autoencoder.” *Annual Meeting of the Association for Computational Linguistics (ACL)*, 2024. arXiv:[2402.17433](https://arxiv.org/abs/2402.17433).
9. <a id="ref-9"></a>Jayalath, D., Landau, G., Shillingford, B., Woolrich, M., Parker Jones, O. “The Brain's Bitter Lesson: Scaling Speech Decoding With Self-Supervised Learning.” *International Conference on Machine Learning (ICML)*, 2025. arXiv:[2406.04328](https://arxiv.org/abs/2406.04328).
10. <a id="ref-10"></a>Xiao, Q., Cui, Z., Zhang, C., Chen, S., Wu, W., Thwaites, A., et al. “BrainOmni: A Brain Foundation Model for Unified EEG and MEG Signals.” *arXiv preprint*, 2025. arXiv:[2505.18185](https://arxiv.org/abs/2505.18185).
11. <a id="ref-11"></a>Mantegna, F., Jayalath, D., Elvers, G., Kim, T., Ballyk, B., Fung, A., et al. “LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale.” *arXiv preprint*, 2026. arXiv:[2608.25204](https://arxiv.org/abs/2608.25204). [later] [wiki: arxiv-2608-25204-libribrain100](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608-25204-libribrain100/article.md) [wiki: arxiv-2608.25204](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.25204/article.md) [wiki: arxiv-2608.25204-libribrain100](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.25204-libribrain100/article.md)
12. <a id="ref-12"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2025, 16, 350. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md)
13. <a id="ref-13"></a>Yang, Y., Duan, Y., Zhang, Q., Jo, H., Zhou, J., Lee, W. H., et al. “NeuSpeech: Decode Neural signal as Speech.” *arXiv preprint*, 2024. arXiv:[2403.01748](https://arxiv.org/abs/2403.01748). [wiki: arxiv-2403.01748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.01748/article.md)
14. <a id="ref-14"></a>Yang, Y., Jo, H., Duan, Y., Zhang, Q., Zhou, J., Hu, X., et al. “MAD: Multi-Alignment MEG-to-Text Decoding.” *arXiv preprint*, 2024. arXiv:[2406.01512](https://arxiv.org/abs/2406.01512). [wiki: arxiv-2406.01512](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.01512/article.md)
15. <a id="ref-15"></a>Özdogan, M., Landau, G., Elvers, G., Jayalath, D., Somaiya, P., Mantegna, F., et al. “LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale.” *arXiv preprint*, 2025. arXiv:[2506.02098](https://arxiv.org/abs/2506.02098). [wiki: arxiv-2506.02098](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02098/article.md)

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
- [`components/M03/perceived-word-decoder-brain-encoder-pretraining.csv`](../../components/M03/perceived-word-decoder-brain-encoder-pretraining.csv): M03 topic "perceived-word-decoder-brain-encoder-pretraining", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/noninvasive-perceived-word-evaluation.csv`](../../components/M12/noninvasive-perceived-word-evaluation.csv): M12 topic "noninvasive-perceived-word-evaluation", every candidate paper with its decision (6960 slot-filled, 503 pattern match, usual design in 11, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.
- [Do EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding](../do-eeg-foundation-models-transfer-to-speech-a-benchmark-on-overt-and-imagined-speech-decoding/) (2026). Benchmark confirms earlier reports that LaBraM gains nothing on speech EEG; decoders sit far below same-corpus results; test-subject early stopping.
- [EEG-Based Imagined Speech Decoding Using a Hybrid CNN-SNN Architecture](../eeg-based-imagined-speech-decoding-using-a-hybrid-cnn-snn-architecture/) (2026). CNN-to-LIF decoder is standard: a 2024 SNN-CNN inner-speech decoder precedes it; 80.13% on the validation subset is not comparable with the 82.6% competition test score; no SNN ablation.
- [iPhoneme: Brain-to-Text Communication for ALS Using ConformerXL Decoding](../iphoneme-brain-to-text-communication-for-als-using-conformerxl-decoding/) (2026). Behind: 26.61% WER is four times the 6.67% holdout baseline on the same recordings; the T15 best-result claim fails, the scoring split is unnamed and the gaze interface is untested.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
