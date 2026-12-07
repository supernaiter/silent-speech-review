# A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition
Tyler Benster, Guy Wilson, Reshef Elisha, Francis R Willett, Shaul Druckmann. arXiv preprint, 2024. [arXiv:2403.05583](https://arxiv.org/abs/2403.05583)

## Verdict
The paper changes three components of silent-EMG recognition [[1]](#ref-1). Contrastive EMG-audio alignment (M02) and audio-only LibriSpeech training (M03) are standard: lip reading used both years earlier [[2]](#ref-2), [[3]](#ref-3). The LLM merge of ten models' outputs (M07) is ahead: no earlier decoder in the Appendix population merges several decoders with an LLM, the gain repeats on intracortical data, and the top three Brain-to-Text '24 entries adopted it [later] [[4]](#ref-4). The headline 12.2% comes from the ensemble chosen on 100 validation utterances, which was the worst of three on test (8.0% to 12.2%, Table 6). "First below 15% WER" holds only for silently articulated input, since voiced lip reading, which the authors rank best for open vocabulary (Sec. 2), had reached 12.8% [[5]](#ref-5). All results come from one speaker [later] [[6]](#ref-6), and no LISA test number carries a spread.

## Against the field, component by component

### M02 Training-only supervision: contrastive alignment with paired audio
**Usual approach:** decoders learn from transcripts; 1,259 of 1,260 prior text decoders show no contrastive alignment with audio (pattern match, Appendix). crossCon contrasts each 10-ms EMG frame with its simultaneous audio frame (Sec. 4.1).
**State of the art:** MONA without the LLM scores 22.2% Gaddy test WER against 28.8% for Gaddy (2022) [[7]](#ref-7) (Table 3); the [later] 11.89% of GETS (2026) scores synthesized speech, not a training loss [[6]](#ref-6).

Ma et al. pretrained a video encoder with cross-modal contrastive objectives for lip reading [[2]](#ref-2); Défossez et al. align M/EEG with wav2vec 2.0 features of heard speech [[8]](#ref-8). New is the frame-level form on EMG; none of 51 prior sEMG decoders matches (Appendix). The effect is conditional: on validation means of five initializations, audio CTC and LibriSpeech take WER from 30.4% to 25.5%, crossCon to 23.3%, and "Without inclusion of the LibriSpeech dataset, crossCon provides no benefit" (Sec. 5). Verdict: standard.

### M03 Training data: audio-only speech corpus
**Usual approach:** decoders train only on recordings of the signal; 5 of 1,260 prior text decoders add an audio-only corpus, all visual or audio-visual (pattern match, Appendix), among them a 2016 sentence lip reader [[3]](#ref-3).
**State of the art:** the [later] GETS (2026) reports 8.93% for MONA LISA with the LLM fine-tuned on LibriSpeech [[6]](#ref-6).

LibriSpeech lowers validation WER from 27.6% to 25.5% (Sec. 5). Tuning the LLM on 270 LibriSpeech examples gives 9.2% test WER for the selected ensemble, against 12.2% after tuning on silent-EMG validation (Appendix A.3), which the authors attribute to overfitting "the lexicon of the provided predictions" (Sec. 6). Verdict: standard.

### M07 Use-time language information: LLM merge of an ensemble
**Usual approach:** 124 of 1,260 prior text decoders name an n-gram or WFST language model (mention count, Appendix). Three rescore one decoder's beam with GPT2 or OPT [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11); four combine decoders without an LLM, by ROVER or voting [[12]](#ref-12).
**State of the art:** on Brain-to-Text '24 the [later] LightBeam (2026) reaches 5.01% WER, mean of 10 seeds, with an LLM merge that cites this paper [[13]](#ref-13), against LISA's 8.9%.

No earlier study merges several decoders' outputs with an LLM (0 of 1,260, Appendix). Beams of one model differ "by only one word" (Sec. 5); the ten-model merge gives 13.1% validation WER against 18.0% for ten beams of the best model (Table 4). The gain repeats on intracortical data (8.9% against a 9.8% leaderboard top, Sec. 5). The [later] competition report finds the merge used "by all 3 top entrants" [[4]](#ref-4). No ROVER or vote baseline isolates the LLM's share (Table 4). Verdict: ahead.

### M12 Evaluation: test vocabulary, selection and spread
**Usual approach:** 3 of 51 prior sEMG text decoders name an open-vocabulary test (pattern match, Appendix).
**State of the art:** the [later] LightBeam (2026) reports means over 10 seeds with paired t-tests [[13]](#ref-13).

The selection rule chose the ensemble at 7.3% validation WER; on test it scored 12.2%, while two at 7.6% scored 9.1% and 8.0% (Table 6). Across ten MONA runs, validation and test ranks correlate only weakly (rho 0.22, not significant, Table 7). Fine-tuning gains 1.0 test point (13.2% to 12.2%) (inference). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Book sentences read aloud and mouthed silently (Gaddy & Klein corpus) | Parallel vocalized and silent recordings | – | standard |
| M02 Training-only supervision | crossCon: frame-level EMG-audio contrast; supTcon; latent DTW | No contrastive audio alignment, among 1,260 prior (pattern match 1,259) | [[6]](#ref-6) (2026): 11.89% via synthesis; MONA 22.2% text | standard |
| M03 Training and adaptation | LibriSpeech audio in training; LLM tuned on 100 validation utterances | No audio-only corpus, among 1,260 prior (pattern match 1,255) | [[6]](#ref-6) (2026): 8.93%, LLM tuned on LibriSpeech | standard |
| M04 Use-time action | Silent articulation, offline | Offline decoding | – | standard |
| M05 Sensors | Face and neck sEMG of the Gaddy corpus | Multi-channel facial sEMG | – | standard |
| M06 Processing and decoding | ResNet encoders, Transformer, CTC, 4-gram beam 5000 | CTC with n-gram beam search | – | standard |
| M07 Lexicon and LM | GPT-3.5/GPT-4 merges top-1 outputs of 10 models (LISA) | n-gram beam search, among 1,260 prior (pattern match 124) | [[13]](#ref-13) (2026): 5.01% B2T 24; LISA 8.9% | ahead |
| M08 Output | Characters via CTC | Characters or words | – | standard |
| M09 Confirmation | None | Offline study | – | not applicable |
| M10 Correction | None | Offline study | – | not applicable |
| M11 Reference construction | Gaddy (2022) split; two corpus books removed from LibriSpeech | Corpus test split | – | standard |
| M12 Evaluation | Open-vocabulary Gaddy test, one speaker; selection on validation | Closed or unstated vocabulary, among 51 prior sEMG (pattern match 48) | [[13]](#ref-13) (2026): 10 seeds, t-tests | standard |
| M13 Device and cost | 10-model ensemble and hosted LLM at use time | Offline benchmark | – | standard |

## Where the claims outrun the evidence
- The 15% threshold (Abstract) is met without fine-tuning (13.2%, Table 6).
- A LibriSpeech fine-tune transfers poorly to other ensembles, 15.0% and 21.1% (Appendix A.3).
- On Brain-to-Text the 10.4% validation figure is fitted on the same 600 sentences (Sec. 6).
- Compute and API drift are conceded (Sec. 6); no latency is measured.

## What the field needs next
- M07: compare the LLM merge with ROVER and voting over the same ten models.
- M12: report LISA test WER with spread over independently built ensembles.
- M02: test crossCon on a second EMG speaker with LibriSpeech held constant.

## Questions for the authors
- What do ROVER or majority voting over the same ten models score on test?
- Which text normalization precedes WER?
- Which API model snapshot and temperature produced Table 3?

## Appendix: literature search
Population (all topics): text decoders (sentence, word, phoneme or character, spelling) from a non-acoustic speech signal of any type; acoustic-only, dataset-only and review-only records excluded; versions merged by record key, title and conference paper stem. 2,247 unique studies: 1,260 prior (before 2023-09), 80 [concurrent] (2023-09 to 2024-09), 630 [later], 276 date unresolved, 1 undated. Month from the arXiv id, bioRxiv DOI or conference; Willett et al. 2023 dated by its bioRxiv posting (2023-01). M12 uses the surface-EMG subset (87 unique; 51 prior), because the test-vocabulary question is specific to sEMG. Design counts are text pattern matches with every prior hit decided; studies without a hit are unclassified by reading.

M02, contrastive-alignment-of-non-acoustic-and-audio-latents. Inclusion rule: decoders whose training aligns the signal latent with a latent of paired speech audio through a contrastive loss; distillation or regression without a contrastive term, audio-visual fusion needing audio at test and mentions excluded. Ledger: 31 slot-filled, 55 pattern match (unique studies). Text search: 13 prior hits, 1 included [[2]](#ref-2), 12 excluded (regression, memory-slot contrast, mentions, a survey, retrieval; one frame-level audio-visual contrast inside an AVSR model, excluded by boundary); Chung et al. (2020), a contrastive audio-visual synchronization loss for word lip reading. Usual design: no contrastive alignment, 1,259 of 1,260 (1,247 unclassified). sEMG: 0 of 51. Outside the setting: [[8]](#ref-8). Read in full: [[2]](#ref-2), [[8]](#ref-8), [[6]](#ref-6).

M03, audio-only-speech-corpus-in-non-acoustic-recognizer-training. Inclusion rule: decoders trained with transcribed speech audio that has no recording of the signal; language-model-only text, pseudo-labelling and generated signal data excluded. Ledger: 1,526 slot-filled, 23 pattern match (unique studies). Text search: 11 prior hits, 5 included (2015 audio-visual phone recognizer, 2016 lip reader [[3]](#ref-3), two 2022 pretraining models, a 2023 low-resource lip reader), 6 excluded (baselines, LM text, generated visual features, acoustic recognizers). Usual design: no audio-only corpus, 1,255 of 1,260 (1,249 unclassified). sEMG: 0 of 51. Read in full: [[3]](#ref-3), [[6]](#ref-6).

M07, llm-transcript-correction (published table, all years: 119 slot-filled, 382 pattern match, n-gram 78; known-item recall 0.5). Inclusion rule: published rule dated against 2024-03; design of interest a neural or large LM applied to several hypotheses of one or more decoders. Prior counts: any language model or lexicon 339 of 1,260 and n-gram, WFST or Kaldi 124 (mention counts, unclassified); single-decoder neural or LLM rescoring 2 hits, both included, plus [[11]](#ref-11) (design stated by the target, Sec. 4.5); several decoders combined 11 hits, 4 included without an LLM, 0 with an LLM. [concurrent]: GPT2-XL n-best rescoring (2023-11), generative error correction of one ASR N-best (2024-02), lip-conditioned correction (2024-09). Read in full: [[9]](#ref-9), [[10]](#ref-10), [[12]](#ref-12), [[11]](#ref-11), [[4]](#ref-4), [[13]](#ref-13).

M12, emg-text-unseen-sentence-test (published table, all years: 64 pattern match, sentence-disjoint or open vocabulary named in 13; known-item recall 1.0). Inclusion rule: published rule on the sEMG subset, dated against 2024-03. Prior: 11 hits, 3 included (2006, 2011, 2014), 8 excluded (citations, a review, a closed decoding vocabulary); 40 unclassified. Outside the population: [[5]](#ref-5). Read in full: [[5]](#ref-5), [[6]](#ref-6), [[13]](#ref-13).

## References

Numbered by first citation. BibTeX in the same order and keys: [a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition.bib](a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition.bib).

1. <a id="ref-1"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2403.05583](https://doi.org/10.48550/arXiv.2403.05583). arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). Target. [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
2. <a id="ref-2"></a>Ma, S., Zeng, Z., McDuff, D., Song, Y. “Contrastive Learning of Global-Local Video Representations.” *arXiv preprint*, 2021. arXiv:[2104.05418](https://arxiv.org/abs/2104.05418). Prior. [wiki: arxiv-2104.05418](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.05418/article.md)
3. <a id="ref-3"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md)
4. <a id="ref-4"></a>Willett, F. R., Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E., et al. “Brain-to-Text Benchmark '24: Lessons Learned.” *arXiv preprint*, 2024. arXiv:[2412.17227](https://arxiv.org/abs/2412.17227). Later, same group. [later] [wiki: arxiv-2412.17227](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17227/article.md)
5. <a id="ref-5"></a>Chang, O., Liao, H., Serdyuk, D., Shah, A., Siohan, O. “Conformers are All You Need for Visual Speech Recognition.” *arXiv preprint*, 2023. arXiv:[2302.10915](https://arxiv.org/abs/2302.10915). Prior. [wiki: arxiv-2302.10915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.10915/article.md)
6. <a id="ref-6"></a>Lee, J., Lee, J., Lee, K. “GETS: Guiding EMG-to-Speech Synthesis via Silent Speech Recognition.” *Interspeech*, 2026. doi:[10.21437/Interspeech.2026-1938](https://doi.org/10.21437/Interspeech.2026-1938). Later. [later] [wiki: isca-lee26r_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee26r_interspeech/article.md)
7. <a id="ref-7"></a>Gaddy, D. “Voicing Silent Speech.” *PhD thesis, EECS Department, University of California, Berkeley*, 2022. <http://www2.eecs.berkeley.edu/Pubs/TechRpts/2022/EECS-2022-68.html> Prior; the comparator of the target (Table 3).
8. <a id="ref-8"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5(10), 1097-1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Prior, outside the setting (perception). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
9. <a id="ref-9"></a>Prajwal, K. R., Afouras, T., Zisserman, A. “Sub-word Level Lip Reading With Visual Attention.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2022. doi:[10.1109/CVPR52688.2022.00510](https://doi.org/10.1109/CVPR52688.2022.00510). arXiv:[2110.07603](https://arxiv.org/abs/2110.07603). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sub-word-level-lip-reading-with-visual-attention) [wiki: arxiv-2110.07603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2110.07603/article.md) [wiki: cvf-prajwal22-subword-vtp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-prajwal22-subword-vtp/article.md) [wiki: cvpr22-prajwal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvpr22-prajwal/article.md)
10. <a id="ref-10"></a>Sankar, S., Beautemps, D., Elisei, F., Perrotin, O., Hueber, T. “Investigating the dynamics of hand and lips in French Cued Speech using attention mechanisms and CTC-based decoding.” *Interspeech*, 2023. arXiv:[2306.08290](https://arxiv.org/abs/2306.08290). Prior. [wiki: arxiv-2306.08290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.08290/article.md) [wiki: isca-sankar23-cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sankar23-cuedspeech/article.md)
11. <a id="ref-11"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620(7976), 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). Prior, same group (bioRxiv 2023-01). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md)
12. <a id="ref-12"></a>Guo, P., Wang, H., Mu, B., Zhang, A., Chen, P. “The NPU-ASLP System for Audio-Visual Speech Recognition in MISP 2022 Challenge.” *arXiv preprint*, 2023. arXiv:[2303.06341](https://arxiv.org/abs/2303.06341). Prior. [wiki: arxiv-2303.06341](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.06341/article.md)
13. <a id="ref-13"></a>Feghhi, E., Hu, J., Hadidi, N., Kao, J. C. “LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses.” *arXiv preprint*, 2026. arXiv:[2603.14002](https://arxiv.org/abs/2603.14002). Later. [later] [wiki: arxiv-2603.14002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002/article.md)
