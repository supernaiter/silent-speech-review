# Cross-Lingual Compositional Learning for Code-Switched Lip Reading

Jeonghyeon Joo, Jiyoung Lee. Proc. Interspeech 2026, 2026. [doi:10.21437/Interspeech.2026-1163](https://doi.org/10.21437/Interspeech.2026-1163)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read-aloud sentences (CSLR); YouTube clips (MultiVSR) | Recorded voiced speech |  | ● Standard (Public corpora; no new recording.) |
| M02 Teacher signal | Transcripts; automatic labels (MultiVSR); concatenated labels | Human or automatic transcripts |  | ● Standard (Composed labels follow the clip order.) |
| M03 Train / calibrate | LoRA on pretrained multilingual model; CSLR plus composed clips | One language per utterance; of 33 prior | 31 of 33 | ▲ Ahead (Ahead by design; composition raises CSLR MER (Table 2).) |
| M04 Use-time act | Voiced speech video, visual input only | Voiced speech video |  | ● Standard (As in the field.) |
| M05 Sensing | Grayscale mouth crops, 96x96, 25 fps | Mouth crops from face video |  | ● Standard (MultiVSR preprocessing.) |
| M06 Decoding | 3D-CNN and VTP front end, Transformer encoder-decoder | Visual front end with sequence decoder |  | ● Standard (MultiVSR architecture with shared adapters.) |
| M07 Runtime aids | Beam search, width 20; no external language model | Beam search |  | ● Standard (As in the backbone.) |
| M08 Output | Mixed Chinese-character and English-word transcript | Text transcript |  | ● Standard (Same output as the CSLR benchmark.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | CSLR, MultiVSR and LRS2 transcripts | Corpus transcripts |  | ● Standard (As in the field.) |
| M12 Evaluation | CER, WER, MER; CSLR split and runs not given | Same metrics on the benchmark's split |  | ✕ Not reported (Table 1 and Table 3 shared rows disagree.) |
| M13 Hardware & limits | 4 GPUs; trainable parameters not given | Parameter count when efficiency is claimed |  | ✕ Not reported (Efficiency argued without a count.) |

</details>

## Verdict

On the Chinese-English code-switched lip-reading benchmark CSLR, the system [[1]](#ref-1) reaches 16.48% mixture error rate (MER) against 37.54% for the best earlier system, LR-MoE CTC [[2]](#ref-2), a 56% relative reduction<!--calc-->, and no later CSLR result has appeared (Appendix), so it is the best at publication and today. Table 2 shows that the gain does not come from the composed clips the title names, as the authors acknowledge (Sec. 4.4): on CSLR alone the same adapted model reaches 12.00% MER, and adding composed clips raises it to 16.48%. We infer that the pretrained multilingual lip reader [[3]](#ref-3) carries it; no control separates pretraining from the decoder. Composing mixed-language clips is new in lip reading (Appendix) but has an acoustic precedent [[4]](#ref-4), and buys partial retention of monolingual ability. That retention is not the abstract's "negligible degradation": Chinese character error rate (CER) on MultiVSR rises from 67.03% for the unadapted backbone to 84.21% (Table 1). The headline comparison also rests on an unstated test split.

## Against the field, component by component

### M03 Training and adaptation: composed clips on a pretrained multilingual lip reader

**Usual approach:** 31 of 33 earlier multilingual lip-reading and audio-visual text decoders in the collection use utterances that are each in one language, pooled with a language token [[5]](#ref-5), transferred, or trained per language; 2 record mixed-language material, such as Cantonese commands containing English words [[6]](#ref-6), as do the CSLR systems [[2]](#ref-2); none composes it from monolingual clips (Appendix). The paper concatenates one whole Mandarin and one whole English clip (Sec. 3.2) and adapts, with rank-32 LoRA, the released MultiVSR model [[3]](#ref-3) (corpus of 843K English and 41K Chinese clips, of which 540K and 26K were accessible for composition, Sec. 4.1); the earlier CSLR systems train on CSLR alone [[2]](#ref-2).

**State of the art:** this paper (2026), 16.48% MER on CSLR (Table 1); best earlier 37.54%, LR-MoE CTC (2024) [[2]](#ref-2).

The component is ahead by design: no earlier lip-reading study composes mixed-language clips (Appendix). It is not ahead on result: the 21-point lead over LR-MoE CTC<!--calc--> is matched neither in pretraining, since only the target starts from MultiVSR's automatically labelled multilingual clips, nor in split, and composition itself raises CSLR MER from 12.00% by 4.48 points or 37% relative<!--calc-->; the 1:2 mix reaches 19.12% (Table 2). It is not new as an idea: acoustic recognition built Arabic-English test sets by concatenating monolingual utterances, noting the speaker change at the junction [[4]](#ref-4), and a wearable lip-motion decoder was trained on sentences concatenated from words, segmented at each junction [[7]](#ref-7). The paper cites neither.

Such junctions switch language between sentences, with the speaker and recording changing at the same frame, and composed clips are longer than CSLR's fixed 3-second clips (Sec. 3.2, 4.1). A third of CSLR's clips switch inside a sentence, the rest are monolingual [[2]](#ref-2), the distinction Ali et al. draw for audio [[4]](#ref-4). We infer that composed clips teach boundary and length cues that real code-switching lacks, consistent with Table 2. Composition does deliver retention: LRS2 word error rate (WER) falls from 98.97% to 55.51% against CSLR-only training, but no control adds the same clips unconcatenated, so composition and plain rehearsal cannot be told apart (Table 2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read-aloud sentences (CSLR); YouTube clips (MultiVSR) | Recorded voiced speech | – | standard |
| M02 Training-only supervision | Transcripts; automatic labels (MultiVSR); concatenated labels | Human or automatic transcripts | – | standard |
| M03 Training and adaptation | LoRA on pretrained multilingual model; CSLR plus composed clips | One language per utterance; of 33 prior (31) | [[1]](#ref-1) 16.48% CSLR MER; prior best 37.54% [[2]](#ref-2) | ahead |
| M04 Use-time action | Voiced speech video, visual input only | Voiced speech video | – | standard |
| M05 Sensors | Grayscale mouth crops, 96x96, 25 fps | Mouth crops from face video | – | standard |
| M06 Processing and decoding | 3D-CNN and VTP front end, Transformer encoder-decoder | Visual front end with sequence decoder | – | standard |
| M07 Lexicon and LM | Beam search, width 20; no external language model | Beam search | – | standard |
| M08 Output | Mixed Chinese-character and English-word transcript | Text transcript | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | CSLR, MultiVSR and LRS2 transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | CER, WER, MER; CSLR split and runs not given | Same metrics on the benchmark's split | – | not reported |
| M13 Device and cost | 4 GPUs; trainable parameters not given | Parameter count when efficiency is claimed | – | not reported |

## Where the claims outrun the evidence

- "Negligible degradation" (Abstract) does not fit Table 1: Chinese CER rises 26% relative<!--calc-->, while LRS2 WER improves from 58.71% to 55.51%. The authors concede that CSLR-only training gives the best CSLR accuracy (Sec. 4.4).
- The test set is not shown to match. The paper describes CSLR as about 5K utterances from 60 speakers (Sec. 1, 4.1); CSLR holds 85,560 clips from 62 speakers, 21,224 of them test files, built from 300 designed sentences [[2]](#ref-2). Unless test sentences are unseen, an autoregressive decoder (Sec. 4.2) can exploit that closed set more than CTC baselines, a risk the authors' note on repeated patterns implies (Sec. 1).
- "The shared adapter consistently outperforms language-specific multiple adapters" (Sec. 4.4): the Table 1 and Table 3 shared rows disagree (WER 16.23% vs 17.85%, MER 16.48% vs 17.39%). On WER the 1.62-point disagreement exceeds the 1.36-point advantage over language-specific adapters (19.21%)<!--calc-->; on MER and CER the advantage (2.10 and 3.13 points) exceeds it<!--calc-->, so only the WER part of "consistently" fails. The authors call the rationale a speculation (Sec. 3.4).

## What the field needs next

- M03: a rehearsal control (same clips, unconcatenated) and same-speaker composition with smoothed junctions, as in [[7]](#ref-7).
- M03: the CSLR systems [[2]](#ref-2) retrained from the same backbone.
- M12: results on CSLR's 21,224-file test folder with speaker- and sentence-disjoint splits and repeated runs.
- M13: trainable parameters against language-specific adapters; the efficiency argument (Sec. 1) has no count.

## Questions for the authors

- Which CSLR files form the test set, and are its speakers and sentences disjoint from training?
- Are Table 1 and the Table 3 shared row the same configuration, and why do their WER values differ?
- How many parameters are trained, including the fully fine-tuned front end (Sec. 3.3)?

## Appendix: literature search

Target first public 2026-09 (Interspeech 2026 proceedings); prior means first public before 2026-03, [concurrent] 2026-03 to 2027-03. One population for this topic, versions and duplicate reports merged by title.

- M03, code-switched-lip-reading-training-data. Inclusion rule: text decoders of lip video or audio-visual speech whose own experiments decode utterances in two or more languages, labelled by how mixed-language material is obtained (one language per utterance; recorded mixed-language utterances; composed from monolingual clips). Lip-to-speech, audio-only and classification-only systems (command, viseme) are excluded; code-switching named only as a limitation does not count. Counts: slot-filled 1,526 unique studies; keyword matches 152 unique studies in the main text (multilingual, cross-lingual, code-switching and bilingual terms), plus 19 records matched only by code-switching terms in the main text; every one of the 208 candidates, keyword matches and decoders the target cites, received a decision. Population: 33 prior unique studies; one language per utterance 31, recorded mixed-language utterances 2 (CI-AVSR with its competition overview; LIP DECODER on HT2K), composed from monolingual clips 0. [concurrent]: 3 studies (MTC-AVSR and an e-commerce lip-reading study, one language per utterance; a Kazakh audio-visual recognizer whose data contain Kazakh-Russian mixed utterances). Code-switching, concatenation, splicing and mixed-language terms in the main text of all candidates yield no further evaluated or composed mixed-language visual data; the bilingual ECoG speech decoder decodes English or Spanish per sentence and names code-switching as future work. Outside this collection: CSLR [[2]](#ref-2) (recorded intra-sentential switches, read in full) and MultiVSR [[3]](#ref-3) (one language per utterance, as the target describes it); cross-signal concatenation precedents [[4]](#ref-4) (acoustic, read at the matching passage) and [[7]](#ref-7). Known-item recall 1.0 (5 known items). Read in full: [[6]](#ref-6), [[5]](#ref-5).
- Same-group priors: none in the collection.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Joo, J., Lee, J. “Cross-Lingual Compositional Learning for Code-Switched Lip Reading.” *Proc. Interspeech 2026*, 2026, 2450-2455. doi:[10.21437/Interspeech.2026-1163](https://doi.org/10.21437/Interspeech.2026-1163). [wiki: doi-10.21437-interspeech.2026-1163](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2026-1163/article.md) [wiki: isca-joo26-codeswitch](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-joo26-codeswitch/article.md) [wiki: isca-joo26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-joo26_interspeech/article.md)
2. <a id="ref-2"></a>Zhang, X., Zhang, C., Lao, M., Zhao, P., Tang, J., Guo, Y., et al. “Language Without Borders: A Dataset and Benchmark for Code-Switching Lip Reading.” *Advances in Neural Information Processing Systems 37 (Datasets and Benchmarks Track)*, 2024, 30727-30739. doi:[10.52202/079017-0967](https://doi.org/10.52202/079017-0967).
3. <a id="ref-3"></a>Prajwal, K. R., Hegde, S., Zisserman, A. “Scaling Multilingual Visual Speech Recognition.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10890395](https://doi.org/10.1109/ICASSP49660.2025.10890395).
4. <a id="ref-4"></a>Ali, A., Chowdhury, S. A., Hussein, A., Hifny, Y. “Arabic Code-Switching Speech Recognition Using Monolingual Data.” *Proc. Interspeech 2021*, 2021, 3475-3479. doi:[10.21437/Interspeech.2021-2231](https://doi.org/10.21437/Interspeech.2021-2231).
5. <a id="ref-5"></a>Kim, M., Yeo, J. H., Park, S. J., Rha, H., Ro, Y. M. “Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation.” *Proc. 32nd ACM International Conference on Multimedia*, 2024, 1311-1320. doi:[10.1145/3664647.3681221](https://doi.org/10.1145/3664647.3681221). arXiv:[2401.09802](https://arxiv.org/abs/2401.09802). [wiki: arxiv-2401.09802](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.09802/article.md)
6. <a id="ref-6"></a>Dai, W., Cahyawijaya, S., Yu, T., Barezi, E. J., Xu, P., Yiu, C. T. S., et al. “CI-AVSR: A Cantonese Audio-Visual Speech Dataset for In-car Command Recognition.” *Proc. 13th Conference on Language Resources and Evaluation (LREC 2022)*, 2022, 6786-6793. arXiv:[2201.03804](https://arxiv.org/abs/2201.03804). [wiki: lrec22-ciavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/lrec22-ciavsr/article.md) [wiki: arxiv-2201.03804](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.03804/article.md)
7. <a id="ref-7"></a>Liu, S., Fawden, T., Zhu, R., Malliaras, G. G., Bance, M. “A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction.” *Science Advances*, 2024, 10(26), eado9576. doi:[10.1126/sciadv.ado9576](https://doi.org/10.1126/sciadv.ado9576). [wiki: pmc-11204283-liplang-wearable](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11204283-liplang-wearable/article.md) [wiki: doi-10.1126-sciadv.ado9576](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1126-sciadv.ado9576/article.md)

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
- [`components/M03/code-switched-lip-reading-training-data.csv`](../../components/M03/code-switched-lip-reading-training-data.csv): M03 topic "code-switched-lip-reading-training-data", every candidate paper with its decision (1526 slot-filled, 152 pattern match, usual design in 33, 2 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Robust and Integrated Speech Recognition Tool for Dysarthria Patients Using Lip Movement Recognition](../a-robust-and-integrated-speech-recognition-tool-for-dysarthria-patients-using-lip-movement-recog/) (2026). Its 98.29% GRID lip-reading accuracy has no test split or error rate to compare; the T5 text corrector is never run on the lip reader's output, and no dysarthric speaker is tested.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
