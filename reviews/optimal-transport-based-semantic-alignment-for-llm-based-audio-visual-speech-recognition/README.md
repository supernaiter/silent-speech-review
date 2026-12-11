# Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition

Xugang Lu, Peng Shen, Yu Tsao, Hisashi Kawai. arXiv preprint, 2026. [doi:10.48550/arXiv.2607.09001](https://doi.org/10.48550/arXiv.2607.09001) [arXiv:2607.09001](https://arxiv.org/abs/2607.09001)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced LRS3 speech | Voiced speech |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Training-only transport and contrastive alignment of audio and video features to LLM token embeddings | Transcripts only, no text-side alignment loss | 295 of 295 | ● Standard (Same-group precedents: transport to language-model embeddings in CTC recognition [@lu2023otctc], audio-visual version for enhancement [@lin2025dlavse]; new parts not ablated, no spread.) |
| M03 Train / calibrate | Frozen encoders; LoRA on LLaMA 3.2 3B; NOISEX babble augmentation | Frozen encoders with a LoRA-tuned LLM |  | ● Standard (As in [@cappellazzo2025llamaavsr] and [@yeo2025mmsllama].) |
| M04 Use-time act | Voiced speech; additive noise at test | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Mouth video plus audio | Camera plus microphone |  | ● Standard (Unchanged.) |
| M06 Decoding | Channel concatenation, picked from five options; LLM decoder | Concatenation or cross-attention before an LLM |  | ● Standard (Fusion choice follows [@yeo2025mmsllama].) |
| M07 Runtime aids | LLaMA 3.2 3B decoder; no external LM; prompt not given | LLM decoder, no external LM |  | ● Standard (Unchanged.) |
| M08 Output | Text | Text |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | Mostly absent |  | – Not applicable (Offline study.) |
| M10 Correction | None | Mostly absent |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRS3 official split; 1,321 test utterances | Public split |  | ● Standard (Unchanged.) |
| M12 Evaluation | Three settings, one row each; selection data unstated; two comparator rows not their sources' best or matched cells; no spread | One configuration per headline row; no spread |  | ● Standard (No spread is the field norm; setting 3 still beats every printed comparator.) |
| M13 Hardware & limits | Offline; no compute reported | Offline benchmark |  | ● Standard (Unchanged.) |

</details>

## Verdict

On LRS3 with 433 labelled hours, the paper's best clean WER, 0.71% (setting 1, Table V) [[1]](#ref-1), is below the best earlier 433-hour clean result, 0.56% [[2]](#ref-2) (Table 1), which is still the lowest found today; at −5 dB NOISEX babble its setting 3 (7.16%, 0.73% clean) is level with the matched earlier system on the same Whisper, AV-HuBERT and LLaMA 3.2 3B parts, MMS-LLaMA [[3]](#ref-3) at query frequency 5 (7.28%, 0.92% clean, Table 5). The changed component, training-only optimal-transport alignment of audio and video features to LLM token embeddings (M02), is new among 295 earlier AVSR studies (Appendix), but the authors' own cited transport alignment to language-model embeddings for CTC recognition [[4]](#ref-4) and their uncited audio-visual version for enhancement, DLAV-SE [[5]](#ref-5), already did this with BERT; M02 is standard, though its gain over the paper's own baseline holds at every SNR in all three settings (Table V). The state-of-the-art claim (Sec. I) fails on clean speech against [[2]](#ref-2); against the printed comparators setting 3 wins at every SNR, by margins of about 0.1 point with no spread and settings chosen without a stated validation protocol. That the gain comes from semantic alignment rather than regularisation is untested: the transport and contrastive terms are never separated in Tables III–V, and no non-semantic auxiliary loss is tried.

## Against the field, component by component

### M02 Training-only supervision: optimal-transport alignment to LLM token embeddings

**Usual approach:** AVSR systems train on transcripts alone; LLM-based ones [[6]](#ref-6) [[3]](#ref-3) train the projector into the LLM input space only through the recognition loss. None of 295 earlier and 52 [concurrent] AVSR studies adds a training-only loss tying encoder features to text embeddings (Appendix).

**State of the art:** No other AVSR system in the population uses a text-side loss (Appendix). The lowest 433-hour clean WER is 0.56% [[2]](#ref-2) (2025), with Whisper Large-V2 and no text-side loss, against 0.71% here; the [concurrent] AVUR-LLM [[7]](#ref-7) reports 0.75% (Table 2).

The authors credit optimal transport in their own linguistic distillation for ASR [[4]](#ref-4) and in LLM captioning [[8]](#ref-8) (Sec. I). DLAV-SE [[5]](#ref-5), first public in 2025-01 with Lu and Tsao as authors, adds the visual stream: an "OT-based fusion strategy to align audio-visual and linguistic distributions" (Sec. III), where "After training, the PLM is no longer required at inference" (Abstract). New here are the LLM token space as target, couplings as contrastive labels, and a virtual bucket. Only the bucket is ablated; the authors call its gain "slight" (Sec. III.B): −5 dB WER 8.06% to 7.98%, clean 0.76% to 0.80% (Table III).

Against the same system without the alignment loss (Table V), the gain is 20% relative clean (setting 1) and 14% at −5 dB (setting 3)<!--calc-->. It depends on the weight α: at 0.7 and 0.9 the −5 dB WER (8.82%, 9.38%) is worse than without alignment (8.34%), and at 0.5 clean WER is 0.88% against 0.89% (Table IV). Verdict: standard: same-group precedents exist, and the new parts are shown on one corpus with no spread.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced LRS3 speech | Voiced speech | – | standard |
| M02 Training-only supervision | Training-only transport and contrastive alignment of audio and video features to LLM token embeddings | Transcripts only, no text-side alignment loss (295) | [[2]](#ref-2) 0.56% clean at 433 h, no text-side loss (2025) | standard |
| M03 Training and adaptation | Frozen encoders; LoRA on LLaMA 3.2 3B; NOISEX babble augmentation | Frozen encoders with a LoRA-tuned LLM | – | standard |
| M04 Use-time action | Voiced speech; additive noise at test | Voiced speech | – | standard |
| M05 Sensors | Mouth video plus audio | Camera plus microphone | – | standard |
| M06 Processing and decoding | Channel concatenation, picked from five options; LLM decoder | Concatenation or cross-attention before an LLM | – | standard |
| M07 Lexicon and LM | LLaMA 3.2 3B decoder; no external LM; prompt not given | LLM decoder, no external LM | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | LRS3 official split; 1,321 test utterances | Public split | – | standard |
| M12 Evaluation | Three settings, one row each; selection data unstated; two comparator rows not their sources' best or matched cells; no spread | One configuration per headline row; no spread | [[9]](#ref-9) mean ± SD over three seeds [concurrent] | standard |
| M13 Device and cost | Offline; no compute reported | Offline benchmark | – | standard |

## Where the claims outrun the evidence

- "Establish state-of-the-art performance" (Sec. I) fails on clean speech: 0.71% against 0.56% [[2]](#ref-2). That paper's audio-only Whisper reaches 0.54% (Table 1), against 1.0% in Whisper-Flamingo (Table A2), which may reflect another scorer<!--calc-->; neither it nor the target states its text normalisation.
- Two comparator rows are not their sources' best or matched cells [[1]](#ref-1) (Table V): MMS-LLaMA's (7.44% at −5 dB, 0.95% clean) is a query-frequency-3 ablation (Table 5), where frequency 5 gives 7.28% and its 433-hour Table 1 row 0.9% clean [[3]](#ref-3); Whisper-Flamingo's (19.8%, 1.5%) is its beam-15 model on MUSAN babble (Table A2), and its authors warn that "Noisy WER from methods using different noise datasets are not directly comparable" (Table 3 caption) [[10]](#ref-10). Setting 3 still beats both.
- "These hyper-parameters were selected empirically" (Sec. III.D); the use of the validation set is not stated [[1]](#ref-1), and setting 3's lead over MMS-LLaMA at −5 dB is 1.6% relative<!--calc--> with no spread.
- "Significantly improved the performance" [[1]](#ref-1) (Sec. III.D) has no test, yet the authors call clean-trained fusion baselines spanning 0.80% to 1.00% (Table I) not significantly different (Sec. III.A), a wider span than the 0.89% to 0.71% gain.

## What the field needs next

- M02: transport loss alone, contrastive loss with uniform labels, and a cosine loss to token embeddings, on one baseline.
- M12: one setting chosen on validation data and three seeds; MMS-LLaMA's best configuration on the same NOISEX test data.

## Questions for the authors

- Which data chose the three settings and checkpoints?
- Does Table IV fix λ = 0.1? If so, its α = 0.3 row (0.71% clean, 2.36% at 0 dB) and setting 2 (0.76%, 2.26%) share a configuration, and its α = 0.1 row (0.73%) and Table III's bucket row (0.80%) too, so differences of 0.05 to 0.10 points would be run-to-run variation<!--calc-->, the size of the margins over MMS-LLaMA.
- Which noise file is used at test, how is WER text normalised, and is decoding greedy or beam search?

## Appendix: literature search

- Setting, the same for both topics: studies whose main text names audio-visual speech recognition, versions merged by title, the target (three entries) and one survey excluded: 347 studies. Dated against 2026-07: prior before 2026-01 (295), [concurrent] 2026-01 to 2027-01 (52), no later work; month from the arXiv id, else year; 42 studies without a year dated from the latest year they cite (2024 or earlier: prior; 2026: [concurrent]).
- M02, llm-avsr-ot-text-space-alignment (new topic table). Inclusion rule: each study labelled by whether training adds a loss aligning audio or visual encoder features with text or LLM token embeddings that is not used at inference; a projector trained only through the recognition loss, CTC or forced alignment, and audio-visual losses without a text side do not count. Counts: 31 unique studies slot-filled for M02; 349 unique studies match the population rule by keyword (347 after exclusions). Keyword matches in the main text, prior: optimal transport 0, text-space alignment 5, linguistic transfer 9; [concurrent]: 1, 4, 0. At the matching passage none is a training-only text-side loss (LLM input projections, related-work mentions, audio-to-visual distillation, one flow-matching use); a wider synonym check (contrastive, align or distil near text, transcript or language model) gave 56 prior matches, none a text-side loss in a recognizer (one audio-visual retrieval model uses a caption-text contrastive term). Design count: 0 of 295 prior, 0 of 52 [concurrent]. Outside the population: DLAV-SE [[5]](#ref-5). Read: [[5]](#ref-5), [[3]](#ref-3), [[6]](#ref-6), [[11]](#ref-11) (0.73% clean at 433 labelled and 1,759 unlabelled hours, Table II), [[2]](#ref-2) (prior); [[7]](#ref-7) (state of the art, [concurrent]). Known-item recall 1.0 (Llama-AVSR, MMS-LLaMA); the transport keywords find both known transport designs in the collection (the target, DLAV-SE).
- M12, avsr-noise-and-run-variability-protocol (topic table, appended). Inclusion rule: the published rule over the population above, dated against 2026-07. Counts: 6,960 unique studies slot-filled for M12; 349 unique studies match the population rule by keyword. Prior 295: a run-variability keyword in 63 (upper bound for reporting spread), LRS3 in 112 (25 of them with a variability keyword), babble or NOISEX in 112. Read: [[3]](#ref-3), [[6]](#ref-6), [[10]](#ref-10) (prior); [[9]](#ref-9) (state of the art, [concurrent]). Known-item recall 1.0 (3 of 3: Llama-AVSR, Whisper-Flamingo, MMS-LLaMA in the population).
- Lineage of unchanged components: frozen encoders, LoRA and NOISEX babble augmentation follow [[6]](#ref-6) and [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Lu, X., Shen, P., Tsao, Y., Kawai, H. “Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2607.09001](https://doi.org/10.48550/arXiv.2607.09001). arXiv:[2607.09001](https://arxiv.org/abs/2607.09001). First public as arXiv:2607.09001v1 (10 Jul 2026); text read: v2 (13 Aug 2026), same table values as v1. [wiki: arxiv-2607-09001-otalign](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607-09001-otalign/article.md) [wiki: arxiv-2607.09001](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.09001/article.md) [wiki: arxiv-2607.09001-otavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.09001-otavsr/article.md)
2. <a id="ref-2"></a>Yang, Z., Jiang, R., Yeo, Y. H., Fu, X., Xi, W., Zhao, J. “Visually-Adaptive Guided Robust Speech Recognition with Parameter-Efficient Adaptation.” *Interspeech*, 2025. doi:[10.21437/Interspeech.2025-606](https://doi.org/10.21437/Interspeech.2025-606). [wiki: isca-yang25e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yang25e_interspeech/article.md)
3. <a id="ref-3"></a>Yeo, J. H., Rha, H., Park, S. J., Ro, Y. M. “MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens.” *Findings of the Association for Computational Linguistics: ACL 2025*, 2025. doi:[10.18653/v1/2025.findings-acl.1065](https://doi.org/10.18653/v1/2025.findings-acl.1065). arXiv:[2503.11315](https://arxiv.org/abs/2503.11315). First public as arXiv:2503.11315 (2025-03); text read: v2 (5 Jun 2025). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mms-llama-efficient-llm-based-audio-visual-speech-recognition-with-minimal-multimodal-speech-tokens) [wiki: arxiv-2503.11315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.11315/article.md) [wiki: acl-2025-mms-llama](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2025-mms-llama/article.md)
4. <a id="ref-4"></a>Lu, X., Shen, P., Tsao, Y., Kawai, H. “Cross-modal Alignment with Optimal Transport for CTC-based ASR.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2023. arXiv:[2309.13650](https://arxiv.org/abs/2309.13650). Cited by the target as [18].
5. <a id="ref-5"></a>Lin, M., Hou, J., Chen, C., Chien, S., Chen, J., Lu, X., et al. “Bridging The Multi-Modality Gaps of Audio, Visual and Linguistic for Speech Enhancement.” *arXiv preprint*, 2025. arXiv:[2501.13375](https://arxiv.org/abs/2501.13375). Prior; shares two authors with the target. [wiki: arxiv-2501.13375](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.13375/article.md)
6. <a id="ref-6"></a>Cappellazzo, U., Kim, M., Chen, H., Ma, P., Petridis, S., Falavigna, D., et al. “Large Language Models are Strong Audio-Visual Speech Recognition Learners.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10889251](https://doi.org/10.1109/ICASSP49660.2025.10889251). arXiv:[2409.12319](https://arxiv.org/abs/2409.12319). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-language-models-are-strong-audio-visual-speech-recognition-learners) [wiki: arxiv-2409.12319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12319/article.md) [wiki: doi-10.1109-icassp49660.2025.10889251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp49660.2025.10889251/article.md)
7. <a id="ref-7"></a>Su, F., Li, C., Liu, J., Ju, W., Suo, H., Li, M. “Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement.” *arXiv preprint*, 2026. arXiv:[2603.03811](https://arxiv.org/abs/2603.03811). [concurrent] [wiki: arxiv-2603.03811](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.03811/article.md) [wiki: arxiv-2603-03811-sparseavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-03811-sparseavsr/article.md)
8. <a id="ref-8"></a>Rho, K., Lee, H., Iverson, V., Chung, J. S. “LAVCap: LLM-based Audio-Visual Captioning using Optimal Transport.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. arXiv:[2501.09291](https://arxiv.org/abs/2501.09291). Cited by the target as [20].
9. <a id="ref-9"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). [concurrent] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
10. <a id="ref-10"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech*, 2024. doi:[10.21437/interspeech.2024-322](https://doi.org/10.21437/interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Values from arXiv:2406.10082v3 (2024-11-19). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md) [wiki: isca-rouditchenko24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24_interspeech/article.md) [wiki: isca-rouditchenko24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24-whisperflamingo/article.md) [wiki: in24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-whisperflamingo/article.md)
11. <a id="ref-11"></a>Zhang, J., Wan, G., Li, J., Gao, J., Zhao, D., Ling, Z. “Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models.” *arXiv preprint*, 2025. arXiv:[2510.22961](https://arxiv.org/abs/2510.22961). [wiki: arxiv-2510.22961](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.22961/article.md) [wiki: arxiv-2510-22961-sfmavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-22961-sfmavsr/article.md)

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
- [`components/M02/llm-avsr-ot-text-space-alignment.csv`](../../components/M02/llm-avsr-ot-text-space-alignment.csv): M02 topic "llm-avsr-ot-text-space-alignment", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/avsr-noise-and-run-variability-protocol.csv`](../../components/M12/avsr-noise-and-run-variability-protocol.csv): M12 topic "avsr-noise-and-run-variability-protocol", every candidate paper with its decision (6960 slot-filled, 349 pattern match, usual design in 183, 3 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
