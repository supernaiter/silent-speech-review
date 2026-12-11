# The Semantic Bottleneck: Leveraging Semantic Representations for Non-Invasive Speech Decoding

Gilad D. Landau, Dulhan Jayalath, Oiwi Parker Jones. arXiv preprint, 2026. [arXiv:2609.10296](https://arxiv.org/abs/2609.10296)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | SigLIP, VICReg and cosine losses to frozen embeddings | Contrastive or regression alignment to pretrained features |  | ● Standard (–) |
| M02 Teacher signal | One ADA sentence embedding per sentence | Neural features to a text generator, of 16 earlier decoders | 8 of 16 | ● Standard (Priors: Feng and Nie, Neuro2Semantic, MapGuide.) |
| M03 Train / calibrate | One listener, 61.80 h training, seven seeds | Within-subject training |  | ● Standard (–) |
| M04 Use-time act | Passive listening to Sherlock Holmes audiobooks | Passive listening |  | ● Standard (–) |
| M05 Sensing | Whole-head MEG, sentence-length windows | Whole-head MEG or EEG, or fMRI |  | ● Standard (–) |
| M06 Decoding | Spatial attention, dilated convolutions, attention pooling | Convolutional brain module |  | ● Standard (–) |
| M07 Runtime aids | Frozen embedding inverter (iterative corrector) | Language model or recognizer conditioned on brain features |  | ● Standard (Credited to another Morris et al. paper.) |
| M08 Output | Free sentence text | Free text |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None offline |  | – Not applicable (–) |
| M10 Correction | None (offline) | None offline |  | – Not applicable (–) |
| M11 Eval reference | Held-out sessions, 172 test sentences | Held-out stimuli or sessions |  | ● Standard (Text overlap not stated.) |
| M12 Evaluation | Noise controls for three systems; baselines re-run | Noise or random-input control |  | ● Standard (Lead within run spread.) |
| M13 Hardware & limits | Offline study | Offline |  | – Not applicable (–) |

</details>

## Verdict

On held-out LibriBrain sessions of one listener (172 test sentences) the semantic bottleneck reaches BERTScore 0.830, level with the authors' re-run of BrainECHO at 0.828 [[1]](#ref-1), [[2]](#ref-2), but its BLEU-1 of 0.100 trails the authors' re-run of the word-aligned decoder of d'Ascoli et al. at 0.190 [[3]](#ref-3) and the same group's 2025 LibriBrain system at 0.25 under a 250-word set [[4]](#ref-4); no prior, concurrent or later work reports this split (Appendix). The changed component, one sentence embedding inverted to text, is absent from the 16 earlier non-invasive decoders of listened speech (Appendix) but not new: the same embedding space and corrector were run on fMRI during image viewing [[5]](#ref-5) and on intracranial recordings of perceived speech [[6]](#ref-6) in 2025, and MapGuide steered a generator toward fMRI-predicted text embeddings in 2024 [[7]](#ref-7); it is standard. The claim that semantics beats acoustic or lexical targets is untested: its only contrast, BrainECHO, also differs in encoder, objective and generator (Sec. 2, Table 3). "Improved sentence-level results" rests on a BERTScore lead of 0.002, within run spreads of 0.001 to 0.002; most of the BLEU-1 and ROUGE-1 lead survives with noise input, and the brain-driven BERTScore gain, 0.011, is under half the re-run word-aligned decoder's 0.026 (Table 3)<!--calc-->.

## Against the field, component by component

### M02 Training-only supervision: one sentence embedding as the decoding target

**Usual approach:** of 16 earlier decoders of text from non-invasive recordings of listened speech, 8 feed neural features into a text generator [[8]](#ref-8), 3 pass through a speech-model latent [[9]](#ref-9), [[2]](#ref-2), 3 score language-model candidates against brain-derived word features [[10]](#ref-10), [[11]](#ref-11), 1 steers a generator toward a regressed text embedding [[7]](#ref-7) and 1 rescores word classifications [[4]](#ref-4) (Appendix). The paper routes all text through one ADA embedding per sentence, chosen by round-trip, perturbation and length tests (Table 1).

**State of the art:** no other system reports the target's split (Appendix); on LibriBrain the best text results are word-aligned, BLEU-1 0.25 and BERTScore 0.80 to 0.81 with a 250-word set (2025) [[4]](#ref-4), against 0.100 and 0.830 here under a different protocol, and [concurrent] word-aligned decoding with language-model rescoring reaches 65.6% WER on other sentences of the same participant (2026) [[12]](#ref-12).

Three close priors go uncited: ada-002 embeddings inverted by Vec2Text from fMRI [[5]](#ref-5) and from intracranial responses to perceived speech [[6]](#ref-6), and MapGuide's regression-plus-contrastive mapping to text embeddings [[7]](#ref-7), which the target repeats with a sigmoid contrastive term (Eqs. 1-2). New are MEG, listened speech and the selection tests (Table 1). Verdict: standard; no run keeps the encoder and swaps only the target.

### M07 Lexicon and LM: a frozen embedding inverter as the generator

**Usual approach:** all 16 earlier decoders generate or select text with a language model or recognizer guided by brain features; none inverts a predicted sentence embedding (Appendix).

**State of the art:** the closest system, Neuro2Semantic (2025), fine-tunes the Vec2Text corrector on neural embeddings instead of using it frozen [[6]](#ref-6).

The authors call the inverters "black-box components" (Sec. 5) and note over-generation (Sec. 4.1): WER 1.925 against 1.018 for BrainECHO (Table 3). Sec. 3.4 credits the corrector to "Language model inversion" (arXiv:2311.13647), which inverts next-token distributions; the method described is Vec2Text [[13]](#ref-13). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | SigLIP, VICReg and cosine losses to frozen embeddings | Contrastive or regression alignment to pretrained features | – | standard |
| M02 Training-only supervision | One ADA sentence embedding per sentence | Neural features to a text generator, of 16 earlier decoders (8) | – | standard |
| M03 Training and adaptation | One listener, 61.80 h training, seven seeds | Within-subject training | – | standard |
| M04 Use-time action | Passive listening to Sherlock Holmes audiobooks | Passive listening | – | standard |
| M05 Sensors | Whole-head MEG, sentence-length windows | Whole-head MEG or EEG, or fMRI | – | standard |
| M06 Processing and decoding | Spatial attention, dilated convolutions, attention pooling | Convolutional brain module | – | standard |
| M07 Lexicon and LM | Frozen embedding inverter (iterative corrector) | Language model or recognizer conditioned on brain features | – | standard |
| M08 Output | Free sentence text | Free text | – | standard |
| M09 Confirmation | None (offline) | None offline | – | not applicable |
| M10 Correction | None (offline) | None offline | – | not applicable |
| M11 Reference construction | Held-out sessions, 172 test sentences | Held-out stimuli or sessions | – | standard |
| M12 Evaluation | Noise controls for three systems; baselines re-run | Noise or random-input control | – | standard |
| M13 Device and cost | Offline study | Offline | – | not applicable |

## Where the claims outrun the evidence

- On BLEU-1 the target leads BrainECHO by 0.039 and its own noise control already by 0.025; on ROUGE-1, 0.041 and 0.022 (Table 3)<!--calc-->. The lexical edge is mostly text prior, as the authors' leakage caveat anticipates (Sec. 3.2).
- The "3.2-point" and "6.0 points" uplifts (Sec. 4.1) are relative percentages, 2.6 BERTScore and 4.7 ADA-cosine points in absolute terms<!--calc-->; ADA cosine is the target's own training space (Sec. 4.1).
- The same group's LibriBrain system gains 0.10 BLEU-1 over noise input [[4]](#ref-4); the target gains 0.014, and Table 3 omits that system<!--calc-->.
- Selection values disagree: ADA length bias 0.432 and expressivity 0.888 in Table 1, 0.521 in Fig. 8 and 0.897 in Fig. 2; Table 1's 0.925 soft reversibility is not among the Fig. 9 fits (0.902, 0.993, 0.333).
- The word-aligned bar re-runs d'Ascoli et al. (Table 3), whose gains [concurrent] work finds largely reproducible without brain data [[12]](#ref-12); here its noise control drops BLEU-1 from 0.190 to 0.072.

## What the field needs next

- M02: keep the brain module and losses and swap only the target (ADA, speech latent, word embeddings).
- M07: fine-tune the inverter on predicted embeddings, as [[6]](#ref-6) does, and report length-matched WER.
- M12: add the protocol of [[4]](#ref-4) and absolute noise uplifts.

## Questions for the authors

- How were BrainECHO and the word-level decoder re-implemented, over how many runs (only seven seeds for the target are stated, Appendix C), and with which BERTScore model and rescaling?
- Which ADA version and inverter checkpoint were used, which selection values (Table 1 or Figs. 2, 8, 9) decided the choice, and was "Language model inversion" the intended citation?
- Does test-session text occur in training or inverter data?

## Appendix: literature search

Window: prior = first public before 2026-03; [concurrent] 2026-03 to 2027-03 (target arXiv v1, 9 Sep 2026); [later] after 2027-03.

**M02, topic noninvasive-listened-sentence-text-decoding-target** (also used for M07). Inclusion rule: decoders that output text from scalp EEG, MEG, fMRI or fNIRS while participants listen to spoken language, scored as text; reading, typing, imagery and other production tasks, visual or video stimuli, intracranial recordings, per-item word or segment classification, datasets and competitions without a text decoder, re-evaluations, reviews and neurophysiology excluded; versions merged; works the target cites screened by the same rule. Counts: 116 unique studies by keyword matches (main text), 31 unique studies slot filled for M02, 39 further records by inversion keywords across the whole collection; 194 candidates screened, every one with a decision. Population: 16 prior studies, all classified, one (BrainECHO) from the target's description; 7 [concurrent] studies. Design: neural features fed to a text generator 8 of 16; speech-model latent then a recognizer 3 of 16; language-model candidates scored against brain-derived features 3 of 16; text embedding regressed and generator steered 1 of 16; word classification with rescoring 1 of 16; one sentence embedding inverted to text 0 of 16. Design priors outside the population: Feng and Nie (fMRI, image viewing, 2025-03), found among the 39 inversion-keyword records and excluded as visual; Neuro2Semantic (intracranial, 2025), also run on scalp EEG during imagery as a baseline in January 2026; Mind Captioning (fMRI, video, 2024). Recall sample: 30 inversion-keyword records outside the population, none with the design. Read: [[4]](#ref-4), [[7]](#ref-7), [[6]](#ref-6), [[5]](#ref-5), [[11]](#ref-11), [[14]](#ref-14) (video captioning from fMRI, text optimized toward decoded features), [[10]](#ref-10); state of the art [[4]](#ref-4); [concurrent] same-group result on another protocol, 65.6% WER on a LibriBrain100 sentence subset [[12]](#ref-12). Known-item recall: 5 of 7 cited decoders found by the keyword rule, 0.71; the two missed were added and excluded by the rule.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Landau, G. D., Jayalath, D., Parker Jones, O. “The Semantic Bottleneck: Leveraging Semantic Representations for Non-Invasive Speech Decoding.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2609.10296](https://doi.org/10.48550/arXiv.2609.10296). arXiv:[2609.10296](https://arxiv.org/abs/2609.10296). Target. arXiv v1, 9 Sep 2026. [wiki: arxiv-2609.10296](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.10296/article.md)
2. <a id="ref-2"></a>Li, J., Song, Z., Wang, J., Zhang, M., Zhang, Z. “BrainECHO: Semantic Brain Signal Decoding through Vector-Quantized Spectrogram Reconstruction for Whisper-Enhanced Text Generation.” *Findings of the Association for Computational Linguistics: ACL 2025*, 2025, 2762-2778. doi:[10.18653/v1/2025.findings-acl.142](https://doi.org/10.18653/v1/2025.findings-acl.142). arXiv:[2410.14971](https://arxiv.org/abs/2410.14971). Prior; acoustic-latent sentence decoder, re-run by the target (Table 3).
3. <a id="ref-3"></a>d'Ascoli, S., Bel, C., Rapin, J., Banville, H., Benchetrit, Y., Pallier, C., et al. “Towards decoding individual words from non-invasive brain recordings.” *Nature Communications*, 2025, 16, 10521. doi:[10.1038/s41467-025-65499-0](https://doi.org/10.1038/s41467-025-65499-0). arXiv:[2412.17829](https://arxiv.org/abs/2412.17829). Prior; word-aligned decoder re-run by the target (Table 3). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings) [wiki: pmc-12658044-word-meg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-word-meg/article.md) [wiki: pmc-12658044-worddec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-worddec/article.md) [wiki: doi-10.1038-s41467-025-65499-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-65499-0/article.md)
4. <a id="ref-4"></a>Jayalath, D., Landau, G., Parker Jones, O. “Unlocking Non-Invasive Brain-to-Text.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2505.13446](https://doi.org/10.48550/arXiv.2505.13446). arXiv:[2505.13446](https://arxiv.org/abs/2505.13446). Prior; same group, LibriBrain brain-to-text with a 250-word set (Table 3). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unlocking-non-invasive-brain-to-text) [wiki: arxiv-2505.13446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13446/article.md)
5. <a id="ref-5"></a>Feng, F., Nie, J. “Brain2Text Decoding Model Reveals the Neural Mechanisms of Visual Semantic Processing.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2503.22697](https://doi.org/10.48550/arXiv.2503.22697). arXiv:[2503.22697](https://arxiv.org/abs/2503.22697). Prior; fMRI (image viewing) to ada-002 sentence embeddings decoded by Vec2Text. [wiki: arxiv-2503.22697](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.22697/article.md)
6. <a id="ref-6"></a>Shams, S., Antonello, R., Mischler, G., Bickel, S., Mehta, A., Mesgarani, N. “Neuro2Semantic: A Transfer Learning Framework for Semantic Reconstruction of Continuous Language from Human Intracranial EEG.” *Proc. Interspeech 2025*, 2025. doi:[10.21437/Interspeech.2025-1010](https://doi.org/10.21437/Interspeech.2025-1010). Prior; ada-002 embeddings inverted by a fine-tuned Vec2Text corrector, intracranial. [wiki: isca-shams25-neuro2sem](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shams25-neuro2sem/article.md) [wiki: isca-shams25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shams25_interspeech/article.md)
7. <a id="ref-7"></a>Zhao, X., Sun, J., Wang, S., Ye, J., Zhang, X., Zong, C. “MapGuide: A Simple yet Effective Method to Reconstruct Continuous Language from Brain Activities.” *Proc. NAACL 2024 (Long Papers)*, 2024. doi:[10.18653/v1/2024.naacl-long.211](https://doi.org/10.18653/v1/2024.naacl-long.211). arXiv:[2403.17516](https://arxiv.org/abs/2403.17516). Prior; fMRI mapped to text embeddings that guide generation. [wiki: arxiv-2403.17516](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.17516/article.md)
8. <a id="ref-8"></a>Ye, Z., Ai, Q., Liu, Y., de Rijke, M., Zhang, M., Lioma, C., et al. “BrainLLM: Generative Language Decoding from Brain Recordings.” *Communications Biology*, 2025, 8(1), 346. doi:[10.1038/s42003-025-07731-7](https://doi.org/10.1038/s42003-025-07731-7). arXiv:[2311.09889](https://arxiv.org/abs/2311.09889). Prior; fMRI features as a language-model prompt. [wiki: arxiv-2311.09889](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.09889/article.md)
9. <a id="ref-9"></a>Yang, Y., Duan, Y., Zhang, Q., Jo, H., Zhou, J., Lee, W. H., et al. “NeuSpeech: Decode Neural signal as Speech.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2403.01748](https://doi.org/10.48550/arXiv.2403.01748). arXiv:[2403.01748](https://arxiv.org/abs/2403.01748). Prior; MEG through a Whisper speech model. [wiki: arxiv-2403.01748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.01748/article.md)
10. <a id="ref-10"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26(5), 858-866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). Prior; language-model candidates scored by an fMRI encoding model. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md)
11. <a id="ref-11"></a>Wang, B., Xu, X., Zhang, L., Xiao, B., Wu, X., Chen, J. “Semantic reconstruction of continuous language from MEG signals.” *Proc. ICASSP 2024*, 2024. doi:[10.1109/ICASSP48485.2024.10448281](https://doi.org/10.1109/ICASSP48485.2024.10448281). arXiv:[2309.07701](https://arxiv.org/abs/2309.07701). Prior; MEG to word embeddings, then candidate scoring. [wiki: arxiv-2309.07701](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.07701/article.md)
12. <a id="ref-12"></a>Jayalath, D., Parker Jones, O. “Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2609.40359](https://doi.org/10.48550/arXiv.2609.40359). arXiv:[2609.40359](https://arxiv.org/abs/2609.40359). Concurrent; same group, word-aligned sentence decoding on LibriBrain100. [concurrent] [wiki: arxiv-2609-40359-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-shortcuts/article.md) [wiki: arxiv-2609.40359](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359/article.md)
13. <a id="ref-13"></a>Morris, J. X., Kuleshov, V., Shmatikov, V., Rush, A. M. “Text Embeddings Reveal (Almost) As Much As Text.” *Proc. EMNLP 2023*, 2023. doi:[10.18653/v1/2023.emnlp-main.765](https://doi.org/10.18653/v1/2023.emnlp-main.765). arXiv:[2310.06816](https://arxiv.org/abs/2310.06816). Prior; the Vec2Text iterative corrector.
14. <a id="ref-14"></a>Horikawa, T. “Mind Captioning: Evolving descriptive text of mental content from human brain activity.” *Science Advances*, 2025. doi:[10.1126/sciadv.adw1464](https://doi.org/10.1126/sciadv.adw1464). Prior; bioRxiv 2024 (doi:10.1101/2024.04.23.590673); caption-level features decoded from fMRI, text optimized toward them (video viewing). [wiki: doi-10.1101-2024.04.23.590673-mindcaption](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.04.23.590673-mindcaption/article.md)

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
- [`components/M02/noninvasive-listened-sentence-text-decoding-target.csv`](../../components/M02/noninvasive-listened-sentence-text-decoding-target.csv): M02 topic "noninvasive-listened-sentence-text-decoding-target", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
