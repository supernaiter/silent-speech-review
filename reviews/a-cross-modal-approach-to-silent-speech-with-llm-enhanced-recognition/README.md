# A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition
Tyler Benster, Guy Wilson, Reshef Elisha, Francis R Willett, Shaul Druckmann. arXiv preprint, 2024. [arXiv:2403.05583](https://arxiv.org/abs/2403.05583)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Book sentences read aloud and mouthed silently (Gaddy & Klein corpus) | Parallel vocalized and silent recordings |  | ● Standard (Unchanged.) |
| M02 Teacher signal | crossCon: frame-level EMG-audio contrast; supTcon; latent DTW | Transcripts; audio contrast in 1 of 1,260 prior (pattern match) |  | ● Standard (Precedent in lip reading [@ma2021globallocal]; gain on validation only and absent without LibriSpeech (Sec. 5).) |
| M03 Train / calibrate | LibriSpeech audio in training; LLM tuned on 100 validation utterances | Signal data only; audio-only corpus in at least 6 of 1,260 prior (pattern match) |  | ● Standard (Audio-only corpora in prior lip readers [@chung2017lrs]; validation gain only.) |
| M04 Use-time act | Silent articulation, offline | Offline decoding |  | ● Standard (Unchanged.) |
| M05 Sensing | Face and neck sEMG of the Gaddy corpus | Multi-channel facial sEMG |  | ● Standard (Channel count not restated (Sec. 4).) |
| M06 Decoding | ResNet encoders, Transformer, CTC, 4-gram beam 5000 | CTC with n-gram beam search |  | ● Standard (Gaddy (2022) lineage.) |
| M07 Runtime aids | GPT-3.5/GPT-4 merges top-1 outputs of 10 models (LISA) | n-gram or WFST LM named in 124 of 1,260 prior (mention count) |  | ● Standard (LLM N-best selection in acoustic ASR before it [@ma2023generative]; new: candidates from ten seeds, no ROVER baseline; two other top-3 Brain-to-Text 24 entries took it up.) |
| M08 Output | Characters via CTC | Characters or words |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | Offline study |  | – Not applicable (Offline benchmark.) |
| M10 Correction | None | Offline study |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | Gaddy (2022) split; two corpus books removed from LibriSpeech | Corpus test split |  | ● Standard (Book removal blocks label leakage (Sec. 4).) |
| M12 Evaluation | Open-vocabulary Gaddy test, one speaker; selection on validation | Open vocabulary from the Gaddy benchmark; at least 3 of 51 prior sEMG (pattern match) |  | ● Standard (Selected LISA ensemble worst of three on test, as the authors report (Sec. 6, Table 6).) |
| M13 Hardware & limits | 10-model ensemble and hosted LLM at use time | Offline benchmark |  | ● Standard (Authors name 10x compute and API drift (Discussion).) |

</details>

## Verdict
All three components the paper changes are standard [[1]](#ref-1). Contrastive EMG-audio alignment (M02) and audio-only LibriSpeech training (M03) were used in lip reading before [[2]](#ref-2), [[3]](#ref-3), and their gains rest on one speaker's validation data. The LLM merge of ten models' outputs (M07) applies LLM selection over ASR N-best lists [[4]](#ref-4) to ten differently seeded decoders; two other top-3 Brain-to-Text '24 entries took it up beside the authors' own 3rd-place entry [later] [[5]](#ref-5). As the authors report (Sec. 6), the headline 12.2% is the ensemble chosen on 100 validation utterances, worst of three on test (8.0% to 12.2%, Table 6), and those ensembles share members. The claim to "the first instance where noninvasive silent speech recognition on an open vocabulary has cleared the threshold of 15% WER" (Abstract) holds only for silent articulation, since voiced lip reading reached 12.8% on LRS3 [[6]](#ref-6). Each corpus has one participant (Sec. 7; Sec. 5).

## Against the field, component by component

### M02 Training-only supervision: contrastive alignment with paired audio
**Usual approach:** decoders learn from transcripts; 1 of 1,260 prior text decoders shows contrastive audio alignment (pattern match, Appendix). crossCon contrasts each 10-ms EMG frame with its simultaneous audio frame (Sec. 4.1).
**State of the art:** the target's own MONA, 22.2% Gaddy test WER without the LLM step (2024, Table 3), against 28.8% for Gaddy (2022) [[7]](#ref-7).

Ma et al. pretrained a video encoder with local audio-visual contrastive objectives [[2]](#ref-2); Défossez et al. align M/EEG with wav2vec 2.0 features [[8]](#ref-8). New is its use on EMG with paired audio (Appendix). On validation means of five initializations, audio CTC and LibriSpeech take WER from 30.4% to 25.5%, crossCon to 23.3%, and "Without inclusion of the LibriSpeech dataset, crossCon provides no benefit" (Sec. 5). Verdict: standard.

### M03 Training data: audio-only speech corpus
**Usual approach:** decoders train only on recordings of the signal; at least 6 of 1,260 prior text decoders add an audio-only corpus, all visual or audio-visual (pattern match, Appendix), among them a 2016 lip reader [[3]](#ref-3).
**State of the art:** the best Gaddy silent figure is the target's own system, 8.93% with a LibriSpeech-tuned LLM as re-reported [later] in 2026 [[9]](#ref-9).

LibriSpeech lowers validation WER from 27.6% to 25.5% (Sec. 5); no test ablation exists. Tuning the LLM on 270 LibriSpeech examples gives 9.2% test WER for the selected ensemble, against 12.2% after tuning on silent-EMG validation (Appendix A.3), which the authors attribute to overfitting "the lexicon of the provided predictions" (Sec. 6). Verdict: standard.

### M07 Use-time language information: LLM merge of an ensemble
**Usual approach:** 124 of 1,260 prior text decoders name an n-gram or WFST language model (mention count, Appendix). Three rescore one beam with GPT2 or OPT [[10]](#ref-10), [[11]](#ref-11), [[12]](#ref-12); four combine decoders by ROVER or voting [[13]](#ref-13).
**State of the art:** on Brain-to-Text '24 the [later] LightBeam (2026) reaches 5.01% WER, mean of 10 seeds, noncausal Transformer and Llama 3.1 8B merge [[14]](#ref-14), against LISA's 8.9%.

LLM selection or rewriting over an N-best list was in use for acoustic ASR before the target [[4]](#ref-4), [[15]](#ref-15); new is drawing the hypotheses from ten seeds. Most beams of one model differ "by only one word" (Sec. 5); ten models give 13.1% validation WER against 18.0% for ten beams of the best one (Table 4). On Brain-to-Text '24 the unfine-tuned merge moved a 14.6% seed average to 13.7%; the 8.9% adds LLM fine-tuning against a one-model baseline [[5]](#ref-5). No ROVER or vote baseline isolates the LLM's share (Table 4). Verdict: standard.

### M12 Evaluation: test vocabulary, selection and spread
**Usual approach:** the open-vocabulary test comes with the Gaddy benchmark [[7]](#ref-7); at least 3 of 51 prior sEMG text decoders name one (pattern match, Appendix).
**State of the art:** as protocol, the [later] intracortical LightBeam (2026) reports means over 10 seeds with paired t-tests [[14]](#ref-14).

The selection rule chose the ensemble at 7.3% validation WER; on test it scored 12.2%, while two at 7.6% scored 9.1% and 8.0% (Table 6). Across ten MONA runs, validation and test ranks correlate only weakly (rho 0.22, not significant, Table 7). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Book sentences read aloud and mouthed silently (Gaddy & Klein corpus) | Parallel vocalized and silent recordings | – | standard |
| M02 Training-only supervision | crossCon: frame-level EMG-audio contrast; supTcon; latent DTW | Transcripts; audio contrast in 1 of 1,260 prior (pattern match) | Target's MONA 22.2% (2024); prior 28.8% [[7]](#ref-7) | standard |
| M03 Training and adaptation | LibriSpeech audio in training; LLM tuned on 100 validation utterances | Signal data only; audio-only corpus in at least 6 of 1,260 prior (pattern match) | Target's own system, 8.93% as re-reported [[9]](#ref-9) (2026) | standard |
| M04 Use-time action | Silent articulation, offline | Offline decoding | – | standard |
| M05 Sensors | Face and neck sEMG of the Gaddy corpus | Multi-channel facial sEMG | – | standard |
| M06 Processing and decoding | ResNet encoders, Transformer, CTC, 4-gram beam 5000 | CTC with n-gram beam search | – | standard |
| M07 Lexicon and LM | GPT-3.5/GPT-4 merges top-1 outputs of 10 models (LISA) | n-gram or WFST LM named in 124 of 1,260 prior (mention count) | [[14]](#ref-14) (2026): 5.01% B2T 24, noncausal, Llama 3.1 8B; LISA 8.9% | standard |
| M08 Output | Characters via CTC | Characters or words | – | standard |
| M09 Confirmation | None | Offline study | – | not applicable |
| M10 Correction | None | Offline study | – | not applicable |
| M11 Reference construction | Gaddy (2022) split; two corpus books removed from LibriSpeech | Corpus test split | – | standard |
| M12 Evaluation | Open-vocabulary Gaddy test, one speaker; selection on validation | Open vocabulary from the Gaddy benchmark; at least 3 of 51 prior sEMG (pattern match) | Protocol, intracortical: [[14]](#ref-14) (2026), 10 seeds, t-tests | standard |
| M13 Device and cost | 10-model ensemble and hosted LLM at use time | Offline benchmark | – | standard |

## Where the claims outrun the evidence
- The fine-tuned LLM credited for the record adds 1.0 test point (13.2% to 12.2%, Table 6) (inference).
- As the authors note, a LibriSpeech fine-tune transfers poorly to other ensembles, 15.0% and 21.1% (Appendix A.3).
- As the authors note, the 10.4% Brain-to-Text validation figure is fitted on the same 600 sentences (Sec. 6).

## What the field needs next
- M07: compare the LLM merge with ROVER and voting over the same ten models.
- M12: report LISA test WER with spread over independently built ensembles.

## Questions for the authors
- What do ROVER or majority voting over the same ten models score on test?
- Which GPT-3.5 snapshot was fine-tuned for Table 3, and at what temperature?

## Appendix: literature search
Population (all topics): text decoders (sentence, word, phoneme or character, spelling) from a non-acoustic speech signal of any type; acoustic-only, dataset-only and review-only records excluded; versions merged by record key, title and conference paper stem. 2,247 unique studies: 1,260 prior (before 2023-09), 80 [concurrent] (2023-09 to 2024-09), 630 [later], 276 date unresolved, 1 undated. Month from the arXiv id, bioRxiv DOI or conference; Willett et al. 2023 dated by its bioRxiv posting (2023-01). M12 uses the surface-EMG subset (87 unique; 51 prior), because the test-vocabulary question is specific to sEMG. Design counts are text pattern matches with every prior hit decided; studies without a hit are counted as not using the design and stay unclassified.

M02, contrastive-alignment-of-non-acoustic-and-audio-latents. Inclusion rule: decoders whose training aligns the signal latent with a latent of paired speech audio through a contrastive loss; distillation or regression without a contrastive term, audio-visual fusion needing audio at test and mentions excluded. Counts: 31 slot-filled, 55 pattern match (unique studies). Text search: 13 prior hits, 1 included [[2]](#ref-2), 12 excluded (regression, memory-slot contrast, mentions, a survey, retrieval; one frame-level audio-visual contrast inside an AVSR model, excluded by boundary); Chung et al. (2020), a contrastive audio-visual synchronization loss for word lip reading. Design: 1 of 1,260 (1,247 without a hit), plus Chung et al. (2020). sEMG: 0 of 51, also under a broad term (contrastive, InfoNCE, triplet or CLIP anywhere in the text) applied to all 51. Date unresolved: 8 hits, 0 with the design (fusion with audio at test, memory-slot contrast, mentions, captioning). Outside the setting: [[8]](#ref-8). Read in full: [[2]](#ref-2), [[8]](#ref-8), [[9]](#ref-9).

M03, audio-only-speech-corpus-in-non-acoustic-recognizer-training. Inclusion rule: decoders trained with transcribed speech audio that has no recording of the signal; language-model-only text, pseudo-labelling and generated signal data excluded. Counts: 1,526 slot-filled, 23 pattern match (unique studies). Text search: 11 prior hits, 5 included (2015 audio-visual phone recognizer, 2016 lip reader [[3]](#ref-3), two 2022 pretraining models, a 2023 low-resource lip reader), 6 excluded (baselines, LM text, generated visual features, acoustic recognizers); a 2022 AVSR model with a wav2vec 2.0 front-end pretrained on Libri-Light, found outside the pattern, also qualifies, so the count is a lower bound: at least 6 of 1,260. Date unresolved: 1 included (a frozen ASR pretrained on LibriSpeech, audio at test). sEMG: 0 of 51. Read in full: [[3]](#ref-3), [[9]](#ref-9).

M07, llm-transcript-correction (published table, all years: 119 slot-filled, 382 pattern match, n-gram 78; known-item recall 0.5). Inclusion rule: published rule dated against 2024-03; design of interest a neural or large LM applied to several hypotheses of one or more decoders. Prior counts: any language model or lexicon 339 of 1,260 and n-gram, WFST or Kaldi 124 (mention counts, unclassified); single-decoder neural or LLM rescoring 2 hits, both included, plus [[12]](#ref-12) (design stated by the target, Sec. 4.5); several decoders combined 11 hits, 4 included without an LLM, 0 with an LLM. [concurrent]: GPT2-XL n-best rescoring (2023-11), lip-conditioned correction (2024-09). Outside the population (acoustic ASR, prior): ChatGPT selection or correction over an N-best list [[4]](#ref-4) (2023-07), N-best T5 [[15]](#ref-15) (2023-03); [concurrent] generative error correction of one ASR N-best (2024-02, acoustic input, excluded by boundary). They set the M07 verdict, since the design came from acoustic ASR. Read in full: [[10]](#ref-10), [[11]](#ref-11), [[13]](#ref-13), [[12]](#ref-12), [[5]](#ref-5), [[14]](#ref-14).

M12, emg-text-unseen-sentence-test (published table, all years: 64 pattern match, sentence-disjoint or open vocabulary named in 13; known-item recall 1.0). Inclusion rule: published rule on the sEMG subset, dated against 2024-03. Prior: 11 hits, 3 included (2006, 2011, 2014), 8 excluded (citations, a review, a closed decoding vocabulary); 40 without a hit, so 3 is a lower bound. The Gaddy and Klein benchmark lineage, scored by ASR on synthesis, lies outside the population. Outside the population: [[6]](#ref-6). Read in full: [[6]](#ref-6), [[9]](#ref-9), [[14]](#ref-14).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2403.05583](https://doi.org/10.48550/arXiv.2403.05583). arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). Target. [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
2. <a id="ref-2"></a>Ma, S., Zeng, Z., McDuff, D., Song, Y. “Contrastive Learning of Global-Local Video Representations.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2021. arXiv:[2104.05418](https://arxiv.org/abs/2104.05418). Prior. [wiki: arxiv-2104.05418](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.05418/article.md)
3. <a id="ref-3"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md)
4. <a id="ref-4"></a>Ma, R., Qian, M., Manakul, P., Gales, M., Knill, K. “Can Generative Large Language Models Perform ASR Error Correction?.” *arXiv preprint*, 2023. doi:[10.48550/arXiv.2307.04172](https://doi.org/10.48550/arXiv.2307.04172). arXiv:[2307.04172](https://arxiv.org/abs/2307.04172). Prior; acoustic ASR, outside the population.
5. <a id="ref-5"></a>Willett, F. R., Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E., et al. “Brain-to-Text Benchmark '24: Lessons Learned.” *arXiv preprint*, 2024. arXiv:[2412.17227](https://arxiv.org/abs/2412.17227). Later, same group. [later] [wiki: arxiv-2412.17227](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17227/article.md)
6. <a id="ref-6"></a>Chang, O., Liao, H., Serdyuk, D., Shah, A., Siohan, O. “Conformer is All You Need for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10136-10140. doi:[10.1109/ICASSP48485.2024.10446532](https://doi.org/10.1109/ICASSP48485.2024.10446532). arXiv:[2302.10915](https://arxiv.org/abs/2302.10915). Prior. [wiki: arxiv-2302.10915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.10915/article.md)
7. <a id="ref-7"></a>Gaddy, D. “Voicing Silent Speech.” *PhD thesis, EECS Department, University of California, Berkeley*, 2022. <http://www2.eecs.berkeley.edu/Pubs/TechRpts/2022/EECS-2022-68.html> Prior; the comparator of the target (Table 3).
8. <a id="ref-8"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5(10), 1097-1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Prior, outside the setting (perception). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
9. <a id="ref-9"></a>Lee, J., Lee, J., Lee, K. “GETS: Guiding EMG-to-Speech Synthesis via Silent Speech Recognition.” *Interspeech*, 2026. doi:[10.21437/Interspeech.2026-1938](https://doi.org/10.21437/Interspeech.2026-1938). Later. [later] [wiki: isca-lee26r_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee26r_interspeech/article.md)
10. <a id="ref-10"></a>Prajwal, K. R., Afouras, T., Zisserman, A. “Sub-word Level Lip Reading With Visual Attention.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2022. doi:[10.1109/CVPR52688.2022.00510](https://doi.org/10.1109/CVPR52688.2022.00510). arXiv:[2110.07603](https://arxiv.org/abs/2110.07603). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sub-word-level-lip-reading-with-visual-attention) [wiki: arxiv-2110.07603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2110.07603/article.md) [wiki: cvf-prajwal22-subword-vtp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-prajwal22-subword-vtp/article.md) [wiki: cvpr22-prajwal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvpr22-prajwal/article.md)
11. <a id="ref-11"></a>Sankar, S., Beautemps, D., Elisei, F., Perrotin, O., Hueber, T. “Investigating the dynamics of hand and lips in French Cued Speech using attention mechanisms and CTC-based decoding.” *Interspeech*, 2023, 4978-4982. doi:[10.21437/Interspeech.2023-1669](https://doi.org/10.21437/Interspeech.2023-1669). arXiv:[2306.08290](https://arxiv.org/abs/2306.08290). Prior. [wiki: arxiv-2306.08290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.08290/article.md) [wiki: isca-sankar23-cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sankar23-cuedspeech/article.md)
12. <a id="ref-12"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620(7976), 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). Prior, same group (bioRxiv 2023-01). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md)
13. <a id="ref-13"></a>Guo, P., Wang, H., Mu, B., Zhang, A., Chen, P. “The NPU-ASLP System for Audio-Visual Speech Recognition in MISP 2022 Challenge.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10097011](https://doi.org/10.1109/ICASSP49357.2023.10097011). arXiv:[2303.06341](https://arxiv.org/abs/2303.06341). Prior. [wiki: arxiv-2303.06341](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.06341/article.md)
14. <a id="ref-14"></a>Feghhi, E., Hu, J., Hadidi, N., Kao, J. C. “LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses.” *Interspeech*, 2026, 861-865. doi:[10.21437/Interspeech.2026-2947](https://doi.org/10.21437/Interspeech.2026-2947). arXiv:[2603.14002](https://arxiv.org/abs/2603.14002). Later. [later] [wiki: arxiv-2603.14002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002/article.md)
15. <a id="ref-15"></a>Ma, R., Gales, M. J. F., Knill, K. M., Qian, M. “N-best T5: Robust ASR Error Correction using Multiple Input Hypotheses and Constrained Decoding Space.” *Interspeech*, 2023, 3267-3271. doi:[10.21437/Interspeech.2023-1616](https://doi.org/10.21437/Interspeech.2023-1616). arXiv:[2303.00456](https://arxiv.org/abs/2303.00456). Prior; acoustic ASR, outside the population.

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
- [`components/M02/contrastive-alignment-of-non-acoustic-and-audio-latents.csv`](../../components/M02/contrastive-alignment-of-non-acoustic-and-audio-latents.csv): M02 topic "contrastive-alignment-of-non-acoustic-and-audio-latents", every candidate paper with its decision (31 slot-filled, 55 pattern match, usual design in 1259, 3 read in full)
- [`components/M03/audio-only-speech-corpus-in-non-acoustic-recognizer-training.csv`](../../components/M03/audio-only-speech-corpus-in-non-acoustic-recognizer-training.csv): M03 topic "audio-only-speech-corpus-in-non-acoustic-recognizer-training", every candidate paper with its decision (1526 slot-filled, 23 pattern match, usual design in 1254, 2 read in full)
- [`components/M07/llm-transcript-correction.csv`](../../components/M07/llm-transcript-correction.csv): M07 topic "llm-transcript-correction", every candidate paper with its decision (119 slot-filled, 382 pattern match, usual design in 78, 4 read in full)
- [`components/M12/emg-text-unseen-sentence-test.csv`](../../components/M12/emg-text-unseen-sentence-test.csv): M12 topic "emg-text-unseen-sentence-test", every candidate paper with its decision (6960 slot-filled, 64 pattern match, usual design in 13, 3 read in full)


## More reviews in Surface EMG

- [A Parallel Ultra-Low Power Silent Speech Interface based on a Wearable, Fully-dry EMG Neckband](../a-parallel-ultra-low-power-silent-speech-interface-based-on-a-wearable-fully-dry-emg-neckband/) (2025). A fully dry wearable EMG neckband with ultra-low-power BioGAP-Ultra classifies 8 silently articulated words for one healthy user at 68% accuracy, dropping to 54% on an unseen re-wearing session; acquisition plus BLE uses 22.2 mW.
- [A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations](../a-silent-speech-decoding-system-from-eeg-and-emg-with-heterogenous-electrode-configurations/) (2025). Pooled EEG/EMG pretraining lifts 64-word accuracy, but each test subject's training sessions, the patient's included, are in pretraining; the coordinate kernel is neither new nor best.
- [Articulatory Feature Prediction from Surface EMG during Speech Production](../articulatory-feature-prediction-from-surface-emg-during-speech-production/) (2025). Articulatory route works on vocalized EMG but trails the mel baseline on WER; it exists for ECoG since 2019, and the electrode subset is never tested against equal-size alternatives.
- [CAT-Net: A Cross-Attention Tone Network for Cross-Subject EEG-EMG Fusion Tone Decoding](../cat-net-a-cross-attention-tone-network-for-cross-subject-eeg-emg-fusion-tone-decoding/) (2025). Cross-attention EEG-EMG fusion is new among EEG-EMG decoders but rests on a five-fold ablation with no seed count; no EEG-only result, and the subject adversary adds 0.41 points.
- [Confidence-Based Self-Training for EMG-to-Speech: Leveraging Synthetic EMG for Robust Modeling](../confidence-based-self-training-for-emg-to-speech-leveraging-synthetic-emg-for-robust-modeling/) (2025). Synthetic EMG with confidence filtering (M03, standard) gives a small real-EMG gain, 23.30% to 21.87% WER on one speaker; large gains appear only on synthetic test EMG.
- [emg2speech: Synthesizing speech from electromyography using self-supervised speech models](../emg2speech-synthesizing-speech-from-electromyography-using-self-supervised-speech-models/) (2025). Ports a 2023 ECoG recipe (text-to-speech HuBERT units, CTC) to EMG; phoneme guidance (M02) and covariance input (M06) are standard. Table 6 mixes listener and decoder scoring, so it ranks no route.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
