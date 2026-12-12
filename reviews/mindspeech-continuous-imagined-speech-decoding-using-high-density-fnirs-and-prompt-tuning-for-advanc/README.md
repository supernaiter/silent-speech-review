# MindSpeech: Continuous Imagined Speech Decoding using High-Density fNIRS and Prompt Tuning for Advanced Human-AI Interaction

S. Zhang, E. Alam, J. Baber, F. Bianco, E. Turner, M. Chamanzar, H. Dehghani. arXiv preprint, 2024. [arXiv:2408.05362](https://arxiv.org/abs/2408.05362)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued imagined sentences (topic word plus keyword) | Imagined words, yes/no or memorised text |  | ● Standard (Cue topics from an fMRI reading set.) |
| M02 Teacher signal | Typed sentence; squared-error pretraining to mean embedding | Class labels |  | ● Standard (As in [@ye2023brainllm].) |
| M03 Train / calibrate | Per participant; pooled ridge alignment, 100-trial fine-tuning | Per-participant training |  | ● Standard (Pooling lifts the control too.) |
| M04 Use-time act | Imagined sentence, offline | Offline imagined or perceived items |  | ● Standard (Real-time left to future work.) |
| M05 Sensing | Whole-head fNIRS, 388 channels, HbO and HbR | fNIRS, HbO and HbR |  | ● Standard (Montage of [@zhang2024mindgpt].) |
| M06 Decoding | Brain encoder prompts a frozen Llama2-7b (prompt tuning) | Of 9 prior: classification into fixed classes | 7 of 9 | ● Standard (Design of [@ye2023brainllm]; lead 0.002-0.055 BLEU-1.) |
| M07 Runtime aids | Frozen language model given the true first half of the sentence | None |  | ● Standard (Context alone beats brain alone.) |
| M08 Output | Text continuation | Class label |  | ● Standard (First free-text output from fNIRS (Appendix).) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Sentence typed after each three-sentence block | Presented stimulus |  | ● Standard (Recalled reference, as in [@tang2023semantic].) |
| M12 Evaluation | 200 held-out sentences; 28 uncorrected t-tests | Of 9 prior: closed class set | 8 of 9 | ● Standard (Corrected: BLEU-1 in two participants.) |
| M13 Hardware & limits | Offline; four healthy adults | Offline, healthy participants |  | ● Standard (Sample size conceded (Sec. 5.1).) |

</details>

## Verdict

MindSpeech is the first fNIRS decoder to generate free text, as language-model sentence continuations: none of 9 earlier and none of 3 later fNIRS language decoders does (Appendix), so its BLEU-1 of 0.191 to 0.308 against 0.189 to 0.253 for permuted brain input (four participants, Table 2) [[1]](#ref-1) has no matched comparison then or now. The decoder (M06) is standard: it is the BrainLLM prompt-tuning design [[2]](#ref-2), credited in Sec. 4, and imagined speech had been decoded into text from fMRI [[3]](#ref-3). The brain contribution is small: the lead over the permuted control is 0.002 to 0.055 BLEU-1, and brain input alone scores below context-only output for every participant, as the authors concede (Sec. 5.1)<!--calc-->. Evaluation (M12) undoes the headline "three out of four participants" under a Bonferroni correction over the seven metrics the paper tests, which leaves only the BLEU-1 lead of participants 1 and 2<!--calc-->. "Open-vocabulary" is not shown: the decoder completes a sentence whose true opening it is given, and the test split is not reported at the topic level.

## Against the field, component by component

### M06 Decoding: language-model text generation

**Usual approach:** 7 of 9 earlier fNIRS language decoders classify into fixed classes [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7); one regresses onto word embeddings [[8]](#ref-8), one matches by similarity [[9]](#ref-9) (Appendix). The paper prompts a frozen Llama2-7b with brain embeddings (Sec. 2.5).

**State of the art:** in 2024 and today the paper's values are the only fNIRS text-generation result (Appendix). Across signals, the adapted design reached 0.3333 BLEU-1 against 0.3249 for its permuted control on fMRI reading (2023, arXiv v1), with unseen test stimuli and false-discovery correction [[2]](#ref-2).

The leads over the permuted control are 0.041, 0.055, 0.002 and 0.024 BLEU-1, 18%, 22%, 1% and 12% of the control<!--calc-->, against 0.008 to 0.023 (3% to 14%) across the three fMRI datasets of the original<!--calc-->. The larger fNIRS leads do not show a better decoder: the original holds test stimuli out of training, and this paper does not say whether it does. Brain input alone gives 0.097, 0.12, 0.073 and 0.142 BLEU-1, below 0.179, 0.17, 0.166 and 0.179 from context alone (Table 2). Verdict: standard. The design existed across signals [[2]](#ref-2) and imagined-speech text decoding existed with fMRI [[3]](#ref-3).

### M12 Evaluation: test items and tests

**Usual approach:** 8 of 9 earlier fNIRS language decoders test on a closed class set; 1 of 9 holds out words [[8]](#ref-8) (Appendix). The paper holds out 200 sentences and t-tests brain against permuted input on seven metrics (Sec. 2.5.4, Table 2).

**State of the art:** in 2024 no fNIRS study held out sentences (Appendix); the fMRI original (2023) splits by stimulus and corrects for false discovery [[2]](#ref-2).

This undoes the claim of significant gains "for three out of four participants" (Abstract). Table 2 holds 28 uncorrected tests; 7 are marked significant, where 1.4 are expected by chance<!--calc-->. At 0.05/7 per participant, the seven metrics the paper tests, participant 4 drops out, and the multi-participant claim keeps participant 3 only (Table 4)<!--calc-->. Restricted to the two metrics the abstract names (0.05/2), participant 4 still holds on one BERT P test (p = 0.01)<!--calc-->. Context-only output uses no brain data, yet its BLEU-1 moves from 0.179 to 0.194 (participant 1) and from 0.166 to 0.148 (participant 3) between Tables 2 and 4<!--calc-->. That spread exceeds participant 3's brain lead and approaches participant 4's<!--calc-->. Each topic yields three sentences in one block (Sec. 2.2), and the 200 test trials have no stated topic boundary (Sec. 2.5.4); a decoder that recognised only the block would then still beat a permutation that mostly pairs sentences from other topics. Verdict: standard. Held-out sentences and a brain-free control improve on fNIRS practice.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagined sentences (topic word plus keyword) | Imagined words, yes/no or memorised text | – | standard |
| M02 Training-only supervision | Typed sentence; squared-error pretraining to mean embedding | Class labels | – | standard |
| M03 Training and adaptation | Per participant; pooled ridge alignment, 100-trial fine-tuning | Per-participant training | – | standard |
| M04 Use-time action | Imagined sentence, offline | Offline imagined or perceived items | – | standard |
| M05 Sensors | Whole-head fNIRS, 388 channels, HbO and HbR | fNIRS, HbO and HbR | – | standard |
| M06 Processing and decoding | Brain encoder prompts a frozen Llama2-7b (prompt tuning) | Of 9 prior: classification into fixed classes (7) | BLEU-1 0.191-0.308 vs 0.189-0.253 permuted, fNIRS imagined sentences (this paper, 2024) | standard |
| M07 Lexicon and LM | Frozen language model given the true first half of the sentence | None | – | standard |
| M08 Output | Text continuation | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Sentence typed after each three-sentence block | Presented stimulus | – | standard |
| M12 Evaluation | 200 held-out sentences; 28 uncorrected t-tests | Of 9 prior: closed class set (8) | – | standard |
| M13 Device and cost | Offline; four healthy adults | Offline, healthy participants | – | standard |

## Where the claims outrun the evidence

- "Open-vocabulary, continuous decoder" (Sec. 6): the context input is the first part of the participant's own typed sentence (Sec. 2.5.1), so the system completes the remainder of sentences averaging 9.34 words (Table 1). The authors concede that context "plays a key role" and brain signals alone are "not sufficient" (Sec. 5.1).
- The enhancements "significantly improve" decoding, and the FIR delay "produced better results" than 8 s (Sec. 4): no table compares 6 s with 8 s, or the encoder with the original one.
- Pooling participants "enhances the decoder performance" (Abstract; Table 4): no test compares the settings, and the control rises too; participant 1's pooled permuted BLEU-1, 0.289, exceeds the individual brain score, 0.265 (Table 2).
- The 10% gain in imagined speech against rest (Sec. 4) compares different datasets, and the authors note that keyword highlighting may add visual activation (Sec. 4).

## What the field needs next

- M12: a split holding out whole topics, corrected tests, and repeated training runs (none reported).
- M06 and M07: decoding without the true sentence opening.
- M06: an ablation of delay and encoder against the unmodified prompt-tuning model.

## Questions for the authors

- Do test sentences share a topic or block with training sentences?
- Are the t-tests paired?
- Where is each sentence split, and which time samples of the 7 s window belong to the continuation?
- Why do context-only scores differ between Tables 2 and 4: different test trials, or sampling?

## Appendix: literature search

Window: prior = first public before 2024-01; [concurrent] 2024-01 to 2025-01 (target first public 2024-07, arXiv v1); [later] after 2025-01. Both topics use the population of the topic table: decoders of language content (words, sentences, speech segments, phonemes or semantic categories) from fNIRS or diffuse optical signals, alone or with EEG, under any task, including decoders the target cites; versions merged. Excluded: reviews, datasets without a decoder, activation or connectivity studies, attention decoding, environmental-sound or movie-clip identification, motor or mental-arithmetic BCIs. Candidates: the 128 records of the topic table, 6 more from this review's main-text keyword scan for fNIRS or diffuse optical within 250 characters of language model, LLM, text generation, prompt tuning, GPT or Llama, and 1 from the target's reference list ([[4]](#ref-4)); 135 records, each included or excluded, unclassified 0. Keyword-scan recall sample: the 11 matching records outside the sensor-field match, all read at the matching passage, are reviews, surveys or a commentary; none is a decoder. Prior population: 9 unique studies: [[10]](#ref-10), [[9]](#ref-9), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[11]](#ref-11), [[8]](#ref-8), [[12]](#ref-12), [[4]](#ref-4). [Concurrent]: [[13]](#ref-13). [Later]: [[14]](#ref-14), [[15]](#ref-15), [[16]](#ref-16). Known-item recall 1.0 (5 of 5). Papers read: [[2]](#ref-2) at Table II and the split protocol of arXiv v1, and Table 1 of the journal version; [[3]](#ref-3) at the imagined speech test; [[13]](#ref-13) at the decoder methods.

- M06, fnirs-language-decoder-training-objective. Inclusion rule: the population above; design compared: classification into fixed classes, regression onto a pretrained embedding, similarity matching, contrastive alignment, or open-vocabulary text generation. Slot-filled: 7,345 unique studies; keyword match: 45 unique studies. Prior designs (of 9, screened study by study): classification 7; regression onto an embedding 1; similarity matching 1; text generation 0. Later designs (of 3): classification 1; regression 1; contrastive 1; text generation 0. State of the art: the target.
- M12, fnirs-language-decoder-test-vocabulary. Inclusion rule: the population above; design compared: closed class set or held-out items. Slot-filled: 7,345 unique studies; keyword match: 45 unique studies. Prior designs (of 9, screened study by study): closed class set 8; held-out words 1 ([[8]](#ref-8)); held-out sentences 0. State of the art: the target.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhang, S., Alam, E., Baber, J., Bianco, F., Turner, E., Chamanzar, M., et al. “MindSpeech: Continuous imagined speech decoding using high-density fNIRS and prompt tuning for advanced human-AI interaction.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2408.05362](https://doi.org/10.48550/arXiv.2408.05362). arXiv:[2408.05362](https://arxiv.org/abs/2408.05362). Target. arXiv v1, submitted 25 July 2024; no later version. [wiki: arxiv-2408.05362](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2408.05362/article.md)
2. <a id="ref-2"></a>Ye, Z., Ai, Q., Liu, Y., de Rijke, M., Zhang, M., Lioma, C., et al. “Generative language reconstruction from brain recordings.” *Communications Biology*, 2025, 8, 346. doi:[10.1038/s42003-025-07731-7](https://doi.org/10.1038/s42003-025-07731-7). arXiv:[2311.09889](https://arxiv.org/abs/2311.09889). Prior; BrainLLM, brain embeddings as an LLM prompt, fMRI reading and listening. arXiv v1 title: "Language generation from human brain activities"; BLEU-1 values cited from arXiv v1 Table II. [wiki: arxiv-2311.09889](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.09889/article.md)
3. <a id="ref-3"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26, 858-866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). Prior; fMRI language decoder, including imagined stories; bioRxiv 2022-09. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md)
4. <a id="ref-4"></a>Naseer, N., Hong, M. J., Hong, K. “Online binary decision decoding using functional near-infrared spectroscopy for the development of brain-computer interface.” *Experimental Brain Research*, 2014, 232(2), 555-564. doi:[10.1007/s00221-013-3764-1](https://doi.org/10.1007/s00221-013-3764-1). Prior; online yes/no decision classification.
5. <a id="ref-5"></a>Rezazadeh Sereshkeh, A., Yousefi, R., Wong, A. T., Chau, T. “Online classification of imagined speech using functional near-infrared spectroscopy signals.” *Journal of Neural Engineering*, 2019, 16(1), 016005. doi:[10.1088/1741-2552/aae4b9](https://doi.org/10.1088/1741-2552/aae4b9). arXiv:[1809.00395](https://arxiv.org/abs/1809.00395). Prior; online imagined yes/no classification. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/online-classification-of-imagined-speech-using-functional-near-infrared-spectroscopy-signals) [wiki: arxiv-1809.00395](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.00395/article.md) [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
6. <a id="ref-6"></a>Kamavuako, E. N., Sheikh, U. A., Gilani, S. O., Jamil, M., Niazi, I. K. “Classification of overt and covert speech for near-infrared spectroscopy-based brain computer interface.” *Sensors*, 2018, 18(9), 2989. doi:[10.3390/s18092989](https://doi.org/10.3390/s18092989). Prior; overt and covert word classification. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/classification-of-overt-and-covert-speech-for-near-infrared-spectroscopy-based-brain-computer-interf) [wiki: doi-10.3390-s18092989](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s18092989/article.md)
7. <a id="ref-7"></a>Liu, Y., Ayaz, H. “Speech recognition via fNIRS based brain signals.” *Frontiers in Neuroscience*, 2018, 12, 695. doi:[10.3389/fnins.2018.00695](https://doi.org/10.3389/fnins.2018.00695). Prior; story-segment classification. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-recognition-via-fnirs-based-brain-signals) [wiki: doi-10.3389-fnins.2018.00695](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2018.00695/article.md) [wiki: pmc-6189799-fnirs-speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6189799-fnirs-speech/article.md) [wiki: pmc-6189799-fnirsspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6189799-fnirsspeech/article.md)
8. <a id="ref-8"></a>Cao, L., Huang, D., Zhang, Y., Jiang, X., Chen, Y. “Brain decoding using fNIRS.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2021, 35(14), 12602-12611. doi:[10.1609/aaai.v35i14.17493](https://doi.org/10.1609/aaai.v35i14.17493). Prior; ridge regression from fNIRS to word embeddings, held-out words.
9. <a id="ref-9"></a>Zinszer, B. D., Bayet, L., Emberson, L. L., Raizada, R. D. S., Aslin, R. N. “Decoding semantic representations from functional near-infrared spectroscopy signals.” *Neurophotonics*, 2018, 5(1), 011003. doi:[10.1117/1.NPh.5.1.011003](https://doi.org/10.1117/1.NPh.5.1.011003). Prior; representational similarity decoding of words.
10. <a id="ref-10"></a>Chaudhary, U., Xia, B., Silvoni, S., Cohen, L. G., Birbaumer, N. “Brain-computer interface-based communication in the completely locked-in state.” *PLOS Biology*, 2017, 15(1), e1002593. doi:[10.1371/journal.pbio.1002593](https://doi.org/10.1371/journal.pbio.1002593). Prior; yes/no classification in locked-in patients. [wiki: pmc-5283652-clisfnirs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5283652-clisfnirs/article.md)
11. <a id="ref-11"></a>Rybář, M., Poli, R., Daly, I. “Decoding of semantic categories of imagined concepts of animals and tools in fNIRS.” *Journal of Neural Engineering*, 2021, 18(4), 046035. doi:[10.1088/1741-2552/abf2e5](https://doi.org/10.1088/1741-2552/abf2e5). Prior; two-category classification.
12. <a id="ref-12"></a>Cooney, C., Folli, R., Coyle, D. “A bimodal deep learning architecture for EEG-fNIRS decoding of overt and imagined speech.” *IEEE Transactions on Biomedical Engineering*, 2022, 69(6), 1983-1994. doi:[10.1109/TBME.2021.3132861](https://doi.org/10.1109/TBME.2021.3132861). Prior; EEG-fNIRS word classification.
13. <a id="ref-13"></a>Zhang, S., Alam, E., Baber, J., Bianco, F., Turner, E., Chamanzar, M., et al. “MindGPT: Advancing human-AI interaction with non-invasive fNIRS-based imagined speech decoding.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2408.05361](https://doi.org/10.48550/arXiv.2408.05361). arXiv:[2408.05361](https://arxiv.org/abs/2408.05361). Concurrent, same group; sentence classification from fNIRS. [concurrent] [wiki: arxiv-2408.05361](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2408.05361/article.md)
14. <a id="ref-14"></a>Posso-Murillo, S., Sanchez-Giraldo, L. G., Bae, J. “Semantic reconstruction from fNIRS using recurrent neural networks.” *2025 IEEE 22nd International Symposium on Biomedical Imaging (ISBI)*, 2025, 1-5. doi:[10.1109/ISBI60581.2025.10981123](https://doi.org/10.1109/ISBI60581.2025.10981123). Later; recurrent regression onto word embeddings. [later]
15. <a id="ref-15"></a>Hons, M., Kober, S. E., Wriessnegger, S. C., Wood, G. “Hybrid EEG-fNIRS phoneme classification based on imagined and perceived speech.” *Frontiers in Neuroergonomics*, 2026, 7, 1696865. doi:[10.3389/fnrgo.2026.1696865](https://doi.org/10.3389/fnrgo.2026.1696865). Later; hybrid phoneme classification. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/hybrid-eeg-fnirs-phoneme-classification-based-on-imagined-and-perceived-speech) [wiki: doi-10.3389-fnrgo.2026.1696865](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnrgo.2026.1696865/article.md) [wiki: pmc-12929534-fnirs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12929534-fnirs/article.md) [wiki: pmc-12929534-hybrideegfnirs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12929534-hybrideegfnirs/article.md)
16. <a id="ref-16"></a>Posso-Murillo, S., Palladino, N., Pyykkonen, B., Han, D., Sanchez-Giraldo, L. G., Bae, J. “Towards semantic reconstruction of individual words from fNIRS using CLIP loss.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2610.07120](https://doi.org/10.48550/arXiv.2610.07120). arXiv:[2610.07120](https://arxiv.org/abs/2610.07120). Later; contrastive word retrieval. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-semantic-reconstruction-of-individual-words-from-fnirs-using-clip-loss) [wiki: arxiv-2610-07120-fnirsclip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2610-07120-fnirsclip/article.md)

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
- [`components/M06/fnirs-language-decoder-training-objective.csv`](../../components/M06/fnirs-language-decoder-training-objective.csv): M06 topic "fnirs-language-decoder-training-objective", every candidate paper with its decision (7345 slot-filled, 45 pattern match, usual design in 7, 5 read in full)
- [`components/M12/fnirs-language-decoder-test-vocabulary.csv`](../../components/M12/fnirs-language-decoder-test-vocabulary.csv): M12 topic "fnirs-language-decoder-test-vocabulary", every candidate paper with its decision (7345 slot-filled, 45 pattern match, usual design in 8, 5 read in full)


## More reviews in Other sensors

- [Electrode Setup for Electromyography-Based Silent Speech Interfaces: A Pilot Study](../electrode-setup-for-electromyography-based-silent-speech-interfaces-a-pilot-study/) (2025). Level with the group's earlier phone accuracy (48.42% vs best 50.54%), but channels are ranked singly on one speaker and the final eight-channel set is not tested in this paper.
- [Exploring Language Dependency in Ultrasound-to-Speech Synthesis](../exploring-language-dependency-in-ultrasound-to-speech-synthesis/) (2025). The only second-language test of an ultrasound-to-speech system: English mel error was 5-43% higher, but English was the speakers' non-native language and no listening test was run.
- [Feature Generation with Genetic Algorithms for Imagined Speech Electroencephalogram Signal Classification](../feature-generation-with-genetic-algorithms-for-imagined-speech-eeg-signal-classification/) (2025). 96% on two imagined Spanish words shares no measure with earlier yes/no results (85.2% pooled; 69.3% online); overlapping windows of one trial can fall on both sides of the split.
- [Deep Speech Synthesis from MRI-Based Articulatory Representations](../deep-speech-synthesis-from-mri-based-articulatory-representations/) (2023). No earlier ASR score to compare: the first learned MRI-to-speech model fed tracked contours, at 69.2% character error on one speaker; later systems do far better. Contours never tested against images.
- [Force-induced ion generation in zwitterionic hydrogels for a sensitive silent-speech sensor](../force-induced-ion-generation-in-zwitterionic-hydrogels-for-a-sensitive-silent-speech-sensor/) (2023). No matched prior: 95% on 26 Morse-coded letters is a two-pulse switch task, not speech, with its test cohort unstated; the hydrogel's fivefold sensitivity is never tested in recognition.
- [An in-sensor communication electronic textile for imperceptible and ultrarobust silent speech](../an-in-sensor-communication-electronic-textile-for-imperceptible-and-ultrarobust-silent-speech/) (2026). No shared benchmark with earlier neck-worn or radio-frequency speech sensors (98.7% on five phrases); its surface-wave textile is new, but no aphasic user was tested.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
