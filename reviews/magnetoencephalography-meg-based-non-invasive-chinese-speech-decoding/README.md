# Magnetoencephalography (MEG) Based Non-Invasive Chinese Speech Decoding

Jia, Wang, Shen, Hu, An, Shu, Wu. Journal of Neural Engineering 22(6):066014, 2025; arXiv preprint June 2025 (v1 reviewed). [doi:10.1088/1741-2552/ae1ea2](https://doi.org/10.1088/1741-2552/ae1ea2) · [arXiv:2506.12817](https://arxiv.org/abs/2506.12817)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt reading of cued words | Cued closed set |  | ● Standard (–) |
| M02 Teacher signal | Alignment to TTS-speech and word vectors | Speech-model latent (2 of 5) | 2 of 8,995 | ● Standard (Fixed per-word targets; baseline not width-matched.) |
| M03 Train / calibrate | Per-subject CV; noise augmentation | Per-subject training |  | ● Standard (–) |
| M04 Use-time act | Overt reading, 48 words, MEG | Intracranial overt (5 of 11) | 5 of 8,995 | ● Standard (First Mandarin MEG set (Appendix); design from English MEG.) |
| M05 Sensing | Helium-free MEG; 61 channels in code | Scalp EEG or intracranial |  | ✕ Not reported (Channel count not stated in the paper.) |
| M06 Decoding | 70-170 Hz envelope; EEGNet | Published compact CNNs |  | ● Standard (Baseline narrower.) |
| M07 Runtime aids | None | None |  | – Not applicable (Closed word set.) |
| M08 Output | One of 48 words | Class label |  | ● Standard (–) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cued word labels | Cued class |  | ● Standard (–) |
| M12 Evaluation | No muscle control; no spread | None stated (12 of 26) | 12 of 8,995 | ✕ Not reported (–) |
| M13 Hardware & limits | Offline; 9 healthy participants aged 12-60 | Offline, healthy participants |  | ● Standard (–) |

</details>

## Verdict

The headline, 10.69% top-1 for 48 overtly read Mandarin words from MEG within nine subjects (chance 2.08%) [[1]](#ref-1), had no earlier result on a shared measure and has none today; the nearest earlier MEG figure is up to 96% for five spoken phrases [[2]](#ref-2), and the nearest [later] non-invasive Mandarin figures are 69.93% for six overt verbs [[3]](#ref-3) and 82.37% among 101 read-aloud sentences [[4]](#ref-4), both from EEG. The recording (M04) is standard: the first MEG set among 11 earlier Mandarin production decoders (Appendix), it ports an English MEG design to Mandarin. The text-and-speech alignment (M02) is standard: MEG latents were aligned to wav2vec 2.0 [[5]](#ref-5) and to acoustic and text levels together [[6]](#ref-6) earlier, so the arXiv claim to be the first modality-assisted non-invasive decoder fails; the journal narrows it to Chinese, where it holds. The baseline is not width-matched (one EEGNet with 8 output maps against two branches totalling 42 to 178) and the alignment targets are one fixed vector per word, so the 3.29-point top-1 gain is not shown to come from text or acoustic content. With overt reading, a 70-170 Hz envelope and no muscle control, the paper does not show that the decoded information is neural.

## Against the field, component by component

### M02 Training-only targets: text and synthetic-speech embeddings

**Usual approach:** Five earlier EEG or MEG decoders add an alignment target during training (Appendix): speech-model latents in two [[5]](#ref-5) [[7]](#ref-7), acoustic levels with text supervision in one [[6]](#ref-6); speech and text features were also combined as EEG classifier inputs [[8]](#ref-8). This paper aligns a 48-class classifier to synthetic speech and word embeddings of its labels.

**State of the art:** Joint text and wav2vec 2.0 contrastive alignment for reading-aloud Mandarin EEG, 82.37% top-1 among 101 sentences, with ablations reporting the two axes complementary, 2026 [[4]](#ref-4) ([later]); different data, not matched.

The paper calls Défossez et al. non-invasive in Sec. 2.1 and invasive in Sec. 2.2, then claims priority (arXiv Abstract; Sec. 6); numbers here are from arXiv v1. The same group's [concurrent] SACM aligns sEEG with audio for Chinese [[9]](#ref-9). Speech features are averaged to one vector per word (code, train.py:282), a fixed class prototype. Width alone is not the cause either: fastText+Mel (42 maps) reaches 32.83% top-5 and BERT+wav2vec2 (178) 33.81% (Table 2). Verdict: standard.

### M04 Use-time action: overt reading of 48 Mandarin words with MEG

**Usual approach:** Of 11 earlier Mandarin production decoders, five record overt speech intracranially, four imagined speech with EEG, one silent articulation with EEG and EMG, and one spoken monosyllables with EEG [[10]](#ref-10); none uses MEG (Appendix). The paper's own Mandarin prior is ECoG, 63.6% for eight tone syllables [[11]](#ref-11).

**State of the art:** No matched result. Nearest: 69.93% for six overt verbs (chance 16.7%<!--calc-->), EEG, 30 participants, 2026 [[3]](#ref-3); in English MEG, up to 96.65% for five spoken phrases (chance 20%), 2020 [[2]](#ref-2).

The balanced word set (Table 1) is useful, but the design, overt cued closed-set reading under MEG, is that of [[2]](#ref-2); the first is in language only. Verdict: standard.

### M12 Evaluation: muscle contamination and run spread

**Usual approach:** Of 26 earlier articulated-speech EEG or MEG decoders, 12 state no muscle control (six from one MEG group), 8 only remove artifacts, 3 decode before articulation, one compares an EMG-only decoder and 2 test against the muscle reference [[12]](#ref-12) [[7]](#ref-7) (Appendix). The paper states none.

**State of the art:** For 64 mouthed words, EMG alone (26.9%) nearly matched around-ear EEG alone (28.1%), and orthogonalizing the EEG against EMG lowered it to 24.5%, 2026 [[13]](#ref-13) ([later]).

Subjects read aloud during the 1 s stimulus (Sec. 3.2), the input is the 70-170 Hz envelope (Sec. 3.3), and energy peaks near 0.9 s (Fig. 4). Dash et al. recorded jaw motion and answered the artifact objection with an earlier comparison [[2]](#ref-2); this paper records no reference. Its conclusion that MEG contains speech information (Sec. 5.3) therefore lacks a pre-articulation window, EMG reference or contamination test. Ablation claim (iii) of Sec. 5.6 rests on 0.19 to 0.35 top-5 points over wav2vec2 alone with no spread across the 20 repeats<!--calc-->. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt reading of cued words | Cued closed set | – | standard |
| M02 Training-only supervision | Alignment to TTS-speech and word vectors | Speech-model latent (2 of 5) (2) | – | standard |
| M03 Training and adaptation | Per-subject CV; noise augmentation | Per-subject training | – | standard |
| M04 Use-time action | Overt reading, 48 words, MEG | Intracranial overt (5 of 11) (5) | – | standard |
| M05 Sensors | Helium-free MEG; 61 channels in code | Scalp EEG or intracranial | – | not reported |
| M06 Processing and decoding | 70-170 Hz envelope; EEGNet | Published compact CNNs | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One of 48 words | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Cued word labels | Cued class | – | standard |
| M12 Evaluation | No muscle control; no spread | None stated (12 of 26) (12) | – | not reported |
| M13 Device and cost | Offline; 9 healthy participants aged 12-60 | Offline, healthy participants | – | standard |

## Where the claims outrun the evidence

- "Acoustic information embedded in brain signals" (Abstract): the features come from a commercial TTS voice (Sec. 4.2), constant per word; no experiment in Sec. 5 separates acoustic content from a label-embedding effect.
- "Significantly improve" (Sec. 1): no test or standard deviation appears (Tables 2-6).
- The headline is the best of 18 configurations by test-fold mean (Table 6)<!--calc-->; no validation-based choice is stated.
- Cross-subject top-1 rises from 4.15% to 4.76% (Table 3), 0.61 points<!--calc--> with no spread.

## What the field needs next

- M12: record facial EMG and audio with MEG; report decoding before articulation and from EMG alone.
- M02: compare against a width-matched baseline and random fixed per-word vectors.
- M04: the silent-reading paradigm the authors plan (Sec. 6), recorded on the same 48 words, would remove the articulation confound.

## Questions for the authors

- How many MEG channels enter the decoder? The paper leaves C symbolic; the code lists 61.
- What is the standard deviation across the 20 repeats?
- Do the single-assistance ablations in Fig. 6 use one or two encoder branches, and of what width?

## Appendix: literature search

- Window: target first public 2025-06 (arXiv v1, 15 June 2025); prior = first public before 2024-12; [concurrent] = 2024-12 to 2025-12; later after.
- M02, noninvasive-auxiliary-alignment-to-speech-or-text-features (new topic). Inclusion rule: scalp-EEG or MEG decoders of speech or language that, during training only, align the brain latent with representations from another modality (pretrained speech model, acoustic features, or text or word embeddings) through a contrastive or distribution-matching loss; related-work mentions, speech models refined with brain data and hits without an alignment objective are excluded; versions count once. Counts: 1,654 unique EEG or MEG studies scanned; 6 slot-filled; 60 unique studies by keyword match (main text), every one decided. Prior population: 5 (confirmed): speech-model latent 2, word embeddings 1, acoustic and speech-encoder alignment with text supervision 1, alignment between EEG conditions with model latents only in an ablation 1; text and speech features together as contrastive targets of a closed-set classifier 0; excluded priors 2. The pattern requires a contrastive-type loss near a model or feature name, so distribution-matching and input-feature designs fall outside it; [[8]](#ref-8) is such an outside prior. Same group, [concurrent]: [[9]](#ref-9) (intracranial). Read: [[5]](#ref-5), [[6]](#ref-6), [[4]](#ref-4). Known-item recall: 1.0 (3 of 3).
- M04, mandarin-speech-production-decoder-recording-type (new topic). Inclusion rule: decoders run on neural recordings (scalp EEG, MEG, ECoG, sEEG, intracortical) made while people produce Mandarin speech units overtly, silently or in imagery; perception, listening, silent-reading, handwriting and review papers, analyses without a decoder and decoders run only on another group's public data are excluded; versions count once. Counts: 5,595 unique studies slot-filled; 183 unique studies by keyword match; every candidate decided. Prior population: 11 (confirmed): 10 in the collection plus [[10]](#ref-10), cited by [[4]](#ref-4); intracranial overt 5, scalp EEG imagined 4, EEG with EMG silent 1, scalp EEG overt 1, MEG 0. [Concurrent]: 8. Read: [[2]](#ref-2), [[3]](#ref-3).
- M12, articulated-speech-noninvasive-muscle-artifact-control (topic table, appended). Inclusion rule: topic-table rule (articulated speech decoded from scalp EEG or MEG; design compared: the muscle-contamination control), re-cut at 2024-12. Counts: 6,960 unique studies slot-filled; 407 unique studies by keyword match; 20 prior studies before 2024-01 in the table plus 6 first public 2024-01 to 2024-11, 26 in total (confirmed): none stated 12 (6 from the Dash and Wang MEG group; Dash 2020 recorded a jaw-motion reference but reports no contamination test, so it stays under none stated), artifact removal only 8, decoding window before articulation 3, EMG-only decoder 1, muscle-reference contamination test 2. Read: [[2]](#ref-2), [[12]](#ref-12), [[7]](#ref-7), [[13]](#ref-13).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Jia, Z., Wang, H., Shen, Y., Hu, F., An, J., Shu, K., et al. “Magnetoencephalography (MEG) Based Non-Invasive Chinese Speech Decoding.” *Journal of Neural Engineering*, 2025, 22(6), 066014. doi:[10.1088/1741-2552/ae1ea2](https://doi.org/10.1088/1741-2552/ae1ea2). arXiv:[2506.12817](https://arxiv.org/abs/2506.12817). Target. arXiv v1 15 June 2025 (reviewed text); journal version published 25 November 2025. [wiki: arxiv-2506.12817](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.12817/article.md) [wiki: doi-10.1088-1741-2552-ae1ea2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ae1ea2/article.md)
2. <a id="ref-2"></a>Dash, D., Ferrari, P., Wang, J. “Decoding Imagined and Spoken Phrases From Non-invasive Neural (MEG) Signals.” *Frontiers in Neuroscience*, 2020, 14, 290. doi:[10.3389/fnins.2020.00290](https://doi.org/10.3389/fnins.2020.00290). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-and-spoken-phrases-from-non-invasive-neural-meg-signals) [wiki: pmc-7154084-megphrases](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7154084-megphrases/article.md)
3. <a id="ref-3"></a>Liu, B., Chen, G., Yin, L., Liu, J. “Decoding Mandarin Action Verbs from EEG Using a Dual-LSTM Network: Towards Practical Assistive Brain-Computer Interfaces.” *Sensors*, 2026, 26(9), 2749. doi:[10.3390/s26092749](https://doi.org/10.3390/s26092749). Later. [later] [wiki: pmc-13165879-mandarinverbs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13165879-mandarinverbs/article.md) [wiki: doi-10.3390-s26092749](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s26092749/article.md) [wiki: pmc-13165879-verb](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13165879-verb/article.md) [wiki: pmc-13165879-verb2lstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13165879-verb2lstm/article.md)
4. <a id="ref-4"></a>Zheng, T., Xie, X., Zhu, X., Peng, X., Tian, F. “Joint Text-Audio Alignment for EEG-to-Text Decoding in Chinese Speech Production and Perception.” *arXiv preprint*, 2026. arXiv:[2607.25626](https://arxiv.org/abs/2607.25626). Later. [later] [wiki: arxiv-2607.25626-eegalign](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.25626-eegalign/article.md) [wiki: arxiv-2607.25626](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.25626/article.md)
5. <a id="ref-5"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5(10), 1097-1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Prior; arXiv August 2022. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
6. <a id="ref-6"></a>Yang, Y., Jo, H., Duan, Y., Zhang, Q., Zhou, J., Hu, X., et al. “MAD: Multi-Alignment MEG-to-Text Decoding.” *arXiv preprint*, 2024. arXiv:[2406.01512](https://arxiv.org/abs/2406.01512). Prior. [wiki: arxiv-2406.01512](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.01512/article.md)
7. <a id="ref-7"></a>Sato, M., Tomeoka, K., Horiguchi, I., Arulkumaran, K., Kanai, R., Sasai, S. “Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data.” *arXiv preprint*, 2024. arXiv:[2407.07595](https://arxiv.org/abs/2407.07595). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/scaling-law-in-neural-data-non-invasive-speech-decoding-with-175-hours-of-eeg-data) [wiki: arxiv-2407.07595](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.07595/article.md)
8. <a id="ref-8"></a>Wang, B., Xu, X., Zhang, Z., Zhu, H., Yan, Y., Wu, X., et al. “Self-Supervised Speech Representation and Contextual Text Embedding for Match-Mismatch Classification with EEG Recording.” *2024 IEEE International Conference on Acoustics, Speech, and Signal Processing Workshops (ICASSPW)*, 2024, 111-112. doi:[10.1109/ICASSPW62465.2024.10625969](https://doi.org/10.1109/ICASSPW62465.2024.10625969). Prior; outside the collection.
9. <a id="ref-9"></a>Wang, H., Jia, Z., Shen, Y., Wang, Z., Li, S., Shu, K., et al. “SACM: SEEG-Audio Contrastive Matching for Chinese Speech Decoding.” *arXiv preprint*, 2025. arXiv:[2505.19652](https://arxiv.org/abs/2505.19652). Concurrent; same group. [concurrent] [wiki: arxiv-2505.19652](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.19652/article.md)
10. <a id="ref-10"></a>Li, M., Liao, S., Pun, S. H., Chen, F. “Effects of EEG Analysis Window Location on Classifying Spoken Mandarin Monosyllables.” *2023 11th International IEEE/EMBS Conference on Neural Engineering (NER)*, 2023, 1-4. doi:[10.1109/NER52421.2023.10123748](https://doi.org/10.1109/NER52421.2023.10123748). Prior; outside the collection.
11. <a id="ref-11"></a>Liu, Y., Zhao, Z., Xu, M., Yu, H., Zhu, Y., Zhang, J., et al. “Decoding and synthesizing tonal language speech from brain activity.” *Science Advances*, 2023, 9(23), eadh0478. doi:[10.1126/sciadv.adh0478](https://doi.org/10.1126/sciadv.adh0478). Prior; cited by the target as [22]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-and-synthesizing-tonal-language-speech-from-brain-activity) [wiki: pmc-10256166-tonal-synth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10256166-tonal-synth/article.md)
12. <a id="ref-12"></a>Sato, M., Kabe, Y., Nobe, S., Yoshida, A., Inoue, M., Shimizu, M., et al. “Delineating neural contributions to electroencephalogram-based speech decoding.” *bioRxiv*, 2024. doi:[10.1101/2024.05.09.591996](https://doi.org/10.1101/2024.05.09.591996). Prior. [wiki: doi-10.1101-2024.05.09.591996](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.05.09.591996/article.md)
13. <a id="ref-13"></a>Inoue, M., Hatakeyama, E., Kita, Y., Sasai, S. “Large-scale training data enhances silent speech decoding with around-ear EEG.” *Journal of Neural Engineering*, 2026, 23(2), 026027. doi:[10.1088/1741-2552/ae54d0](https://doi.org/10.1088/1741-2552/ae54d0). Later. [later] [wiki: doi-10.1088-1741-2552-ae54d0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ae54d0/article.md)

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
- [`components/M02/noninvasive-auxiliary-alignment-to-speech-or-text-features.csv`](../../components/M02/noninvasive-auxiliary-alignment-to-speech-or-text-features.csv): M02 topic "noninvasive-auxiliary-alignment-to-speech-or-text-features", every candidate paper with its decision (6 slot-filled, 60 pattern match, usual design in 2, 4 read in full)
- [`components/M04/mandarin-speech-production-decoder-recording-type.csv`](../../components/M04/mandarin-speech-production-decoder-recording-type.csv): M04 topic "mandarin-speech-production-decoder-recording-type", every candidate paper with its decision (5595 slot-filled, 183 pattern match, usual design in 5, 3 read in full)
- [`components/M12/articulated-speech-noninvasive-muscle-artifact-control.csv`](../../components/M12/articulated-speech-noninvasive-muscle-artifact-control.csv): M12 topic "articulated-speech-noninvasive-muscle-artifact-control", every candidate paper with its decision (6960 slot-filled, 407 pattern match, usual design in 11, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.
- [An instantaneous voice-synthesis neuroprosthesis](../an-instantaneous-voice-synthesis-neuroprosthesis/) (2025). Closed-loop sentence voice from intracortical arrays holds for one participant; the design is standard, forced-choice and proxy-target metrics overstate intelligibility.
- [Brain-to-Text Decoding: A Non-invasive Approach via Typing](../brain-to-text-decoding-a-non-invasive-approach-via-typing/) (2025). Executed typing as the decoded action was ahead for MEG/EEG in 2025; keystroke-locked decoding and an n-gram LM are standard, and decoding needs known keystroke times.
- [Decoding Covert Speech from EEG Using a Functional Areas Spatio-Temporal Transformer](../decoding-covert-speech-from-eeg-using-a-functional-areas-spatio-temporal-transformer/) (2025). On the 2020 BCI Competition imagined-word set, 54.8% trails earlier per-subject results (66.93%, 82.6%); the brain-region grouping is not shown to help; the word cue is uncontrolled.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
