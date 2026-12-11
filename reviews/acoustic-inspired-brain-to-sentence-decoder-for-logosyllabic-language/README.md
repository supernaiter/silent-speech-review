# Acoustic inspired brain-to-sentence decoder for logosyllabic language

Feng, Cao, Wu, Zhang, Wang, Jiang, Zhou, Chen, Wu, Lin, Hou, Lin, Zhu, Yang, Sawan, Zhang. bioRxiv (2023); Cyborg and Bionic Systems 6, 0257 (2025). [doi:10.1101/2023.11.05.562313](https://doi.org/10.1101/2023.11.05.562313) · [doi:10.34133/cbsystems.0257](https://doi.org/10.34133/cbsystems.0257)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt syllables in a carrier sentence | Cued overt production |  | ● Standard (407 characters covering the Mandarin syllables.) |
| M02 Teacher signal | NAR to F0 / F1-F3, training only | Labels only, of 7 prior | 5 of 7 | ● Standard (2 of 7 classified priors, plus Komeiji 2022, use audio targets; no sentence-level NAR ablation.) |
| M03 Train / calibrate | Per-participant CNNs | Per-participant |  | ● Standard (Channel selection contrasts PSD after and before acoustic onset.) |
| M04 Use-time act | Overt, one character at a time | Overt or attempted |  | ● Standard (1.5 to 2 s per character.) |
| M05 Sensing | Clinical sEEG | Clinical intracranial |  | ● Standard (4 epilepsy patients; 63, 36, 30 and 66 selected channels.) |
| M06 Decoding | Initial, tone, final-cluster models | Tone-only, of 5 prior | 2 of 5 | ● Standard (Cascaded tone stream in lip reading 2019; none of the 5 is intracranial.) |
| M07 Runtime aids | Initial-tone 5-gram, Pinyin API, 7B LLM | Word n-gram, of 7 prior | 5 of 7 | ● Standard (Neural LM rescoring in 1 prior decoder; stages not ablated.) |
| M08 Output | Chinese characters | Text |  | ● Standard (Character conversion is part of M07.) |
| M09 Confirmation | Automatic selection | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompted text | Prompted text |  | ● Standard (100 sentences, list not given.) |
| M12 Evaluation | Test segmentation not stated | No unit-level audio boundaries, of 7 prior | 7 of 7 | ✕ Not reported (Test timing source not stated; paced reading fixes the character count.) |
| M13 Hardware & limits | Offline, ward | Offline clinical |  | ● Standard (Authors call online and cross-day tests open.) |

</details>

## Verdict

The paper changes three components of a Mandarin sEEG sentence decoder [[1]](#ref-1): audio-derived training targets (M02), separate initial, tone and final-cluster classifiers (M06), and an initial-tone 5-gram with Pinyin conversion and LLM selection (M07). Each has a precedent, for M07 only outside implants, so all three are standard. None of the 7 prior intracranial sentence decoders handles a tonal language (Appendix). Test-time segmentation is not stated (M12, Methods §Preprocessing of audio signal). The NAR and language-model gains are not isolated at sentence level.

## Against the field, component by component

### M02 Training-only supervision: acoustic targets

**Usual approach:** 5 of the 7 classified prior intracranial sentence decoders train on output labels alone, e.g. [[2]](#ref-2); 2 add audio-derived targets used only in training, an MFCC auxiliary loss [[3]](#ref-3) and MFCC and articulatory regularizers [[4]](#ref-4) (Appendix). Komeiji et al. 2022, described in [[5]](#ref-5) [concurrent], also train an 8-participant overt ECoG decoder on MFCCs. NAR (Methods §Tone and final cluster prediction model) is a new loss on the same idea.

**State of the art:** Brain2Char 2020 [[4]](#ref-4): in its ablation, MFCC plus articulatory targets improve WER by 15 points absolute for one participant; [[5]](#ref-5) [concurrent] keep MFCC targets for covert speech.

The NAR control is shuffled acoustic labels in bioRxiv Fig. 3i and no NAR in journal Fig. 3I; neither version ablates NAR at sentence level. The authors note that NAR needs recorded speech and propose text-to-speech targets (Discussion). Verdict: standard.

### M06 Decoding: separate initial, tone and final-cluster classifiers

**Usual approach:** Of 5 prior decoders that address lexical tone, from any signal, 2 classify tone alone and 1 cascades a tone stream into segmental decoding (Mandarin lip reading [[6]](#ref-6)); none is intracranial (Appendix). Liu et al. [[7]](#ref-7) [concurrent] decode tone and syllable in separate ECoG streams.

**State of the art:** Qian et al. 2025 [[8]](#ref-8) [later]: median 69.1% four-tone accuracy (chance 25%) over 394 syllables, one participant, 256-channel ECoG, no language model, against 38.48-52.75% for the paper's 4 participants (Fig. 3I).

Qian used 30 to 60 repetitions per syllable against 3 to 5 here, so the gap of at least 16.35 points<!--calc--> is not like for like. In Zhang et al. [[9]](#ref-9) [concurrent], a decoder trained on eight monosyllables fell to 32% on natural tonal sentences against 58% for a context-using decoder; paced reading here limits how far this transfers<!--calc-->. Verdict: standard.

### M07 Language model: initial-tone 5-gram, Pinyin conversion, LLM selection

**Usual approach:** 5 of the 7 prior decoders use a word-level n-gram with a lexicon, e.g. [[2]](#ref-2); [[10]](#ref-10) adds DistilGPT-2 rescoring; none uses a pinyin LM (Appendix). Decoding through pinyin before characters has a precedent in lip reading [[6]](#ref-6).

**State of the art:** Yuan et al. 2026 [[11]](#ref-11) [later] (sEEG, toneless pinyin into a 7B LLM): best CER 14.71% on sentences from 22 or 66 toneless syllables. Qian et al. 2025 [[8]](#ref-8) [later]: 73.1% character accuracy (61.5% without LM), 3-gram trained on the task sentences.

Participant 1 averages 66.62% character accuracy (CER 33.38%)<!--calc--> over 100 test sentences of 2 to more than 10 characters, open-domain: competitive, not ahead. Unlike [[12]](#ref-12) (WER 60.5% without and 25.6% with the LM), it reports no sentence accuracy without the 5-gram or LLM. Verdict: standard.

### M12 Evaluation: test-time unit boundaries

**Usual approach:** None of the 7 prior decoders uses unit-level audio boundaries at test: continuous Viterbi or CTC decoding [[13]](#ref-13), [[4]](#ref-4), [[2]](#ref-2), sentence start and end only [[3]](#ref-3), neural detection [[14]](#ref-14), [[12]](#ref-12), or cue-paced 2.5-s windows after a detected attempt [[10]](#ref-10) (Appendix). The paper cuts signals "according to task annotations" (Methods §Preprocessing of neural signal), audio or cue times unstated.

**State of the art:** Yuan et al. 2026 [[11]](#ref-11) [later]: best CER 14.71% with fixed 2-s windows per cued character, no audio; Qian et al. 2025 [[8]](#ref-8) [later] and Zhang et al. [[9]](#ref-9) [concurrent] take onsets from audio.

If test segments are audio-anchored, as the 100-ms pre-acoustic window suggests (Fig. 4E), the paper matches Qian<!--calc-->. One window per character, which rules out insertions and deletions, comes from the paced task, as in [[10]](#ref-10). Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt syllables in a carrier sentence | Cued overt production | – | standard |
| M02 Training-only supervision | NAR to F0 / F1-F3, training only | Labels only, of 7 prior (confirmed 5) | [[4]](#ref-4) (2020): 15-point WER gain | standard |
| M03 Training and adaptation | Per-participant CNNs | Per-participant | – | standard |
| M04 Use-time action | Overt, one character at a time | Overt or attempted | – | standard |
| M05 Sensors | Clinical sEEG | Clinical intracranial | – | standard |
| M06 Processing and decoding | Initial, tone, final-cluster models | Tone-only, of 5 prior (confirmed 2) | [[8]](#ref-8) (2025): 69.1% four tones | standard |
| M07 Lexicon and LM | Initial-tone 5-gram, Pinyin API, 7B LLM | Word n-gram, of 7 prior (confirmed 5) | [[11]](#ref-11) (2026): best CER 14.71% | standard |
| M08 Output | Chinese characters | Text | – | standard |
| M09 Confirmation | Automatic selection | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted text | Prompted text | – | standard |
| M12 Evaluation | Test segmentation not stated | No unit-level audio boundaries, of 7 prior (confirmed 7) | [[11]](#ref-11) (2026): best CER 14.71%, fixed cue windows | not reported |
| M13 Device and cost | Offline, ward | Offline clinical | – | standard |

## Where the claims outrun the evidence

- "Full character set" (Abstract): 100 sentences, list not given; in Fig. 1H the language model picks the character, so it tests homophone choice<!--calc-->.
- The LM corpus is a random 20% of CLUECorpus2020 (Methods §Language model) or "encyclopedia-style question–answer dialogues" (Results §decoder design).
- "Viable for practical applications" (Fig. 1F): one test day, offline (Discussion).
- The bioRxiv abstract claims to be "the first"; the journal drops this and adds EEGNet and sentence baselines, 5-fold CV and a contamination check (Methods §Experimental setup).

## What the field needs next

- M12: unpaced sentence reading with alignment-free decoding and a CER that counts insertions and deletions.
- M07: sentence accuracy for neural top-1, 5-gram only and 5-gram plus LLM, corpus filtered against test sentences.
- M02: a sentence-level NAR ablation.

## Questions for the authors

- Were test syllables cut at audio onsets or at cue times?
- Which corpus trained the 5-gram, and how does the final cluster enter character conversion?
- Which 100 sentences were used, and what is sentence accuracy without NAR?

## Appendix: literature search

Target first public 2023-11 (bioRxiv); prior means first public before 2023-05, [concurrent] 2023-05 to 2024-05. The tone topic covers every signal, as in its published table. Training supervision, the language model and test-time segmentation are compared over intracranial sentence decoders, because these practices are set by implanted sentence decoding; the any-signal precedent that decides the M06 verdict is named. Versions merged by title.

- Intracranial sentence-decoder population (shared by the M02, M07 and M12 topics). Inclusion rule: human intracranial (ECoG, sEEG, depth or intracortical) decoders that output a multi-word or multi-character sequence from produced or attempted speech, first public before 2023-05; isolated-unit and single-word classifiers, synthesis-only and perception-only decoders, reviews, datasets and non-speech BCIs excluded. Ledger pattern (intracranial and speech terms): 618 unique studies pattern match, plus 1 known item. Decisions over 906 entries (versions counted separately): 17 included, merged into 7 studies ([[13]](#ref-13), [[14]](#ref-14), [[3]](#ref-3), [[4]](#ref-4), [[12]](#ref-12), [[10]](#ref-10), [[2]](#ref-2), bioRxiv 2023-01); 365 excluded as not a sentence decoder, 1 word-level reconstruction, 9 [concurrent], 102 first public in 2024, 408 in 2025 or later, 4 target versions. Komeiji et al. 2022 (ICASSP, overt ECoG sentences, MFCC targets) is a prior known from [[5]](#ref-5); it is counted for M02 only. No prior decoder handles a tonal language. Same group: no earlier speech decoder; Wu et al. [[15]](#ref-15) [concurrent] classify tones from sEEG. The target cites 6 of the 7 priors, not [[4]](#ref-4).
- M02, intracranial-sentence-decoder-acoustic-training-target. Inclusion rule as above; design compared: audio-derived feature targets used only in training versus output labels alone. Slot-filled M02 31 unique studies. Prior designs: output labels only 5, acoustic or articulatory feature targets 2, 3 with Komeiji 2022. Full-text mentions over the 618 (all years, upper bounds): acoustic feature target 224. Read in full: [[3]](#ref-3), [[4]](#ref-4), [[12]](#ref-12), [[10]](#ref-10), [[2]](#ref-2). Known-item recall 0.5 (2 seeds).
- M06, lexical-tone-decoding (published table). Inclusion rule: decoders from production signals whose own decoder addresses lexical tone explicitly. 343 unique studies pattern match; slot-filled M06 7,345. No included decoder is first public between 2022-12 and 2023-05, so the prior set is the published 5: tone-only classification 2, separate tone stream 1, joint tonal units 1, tone implicit 1; none intracranial. [Concurrent]: [[7]](#ref-7), Lu et al. 2023 (ECoG pairwise tone decoding), [[15]](#ref-15), [[9]](#ref-9) (bioRxiv 2024-03). Read in full: [[6]](#ref-6), [[8]](#ref-8), [[9]](#ref-9), [[11]](#ref-11). Known-item recall 1.0.
- M07, intracranial-decoder-use-time-language-model (published table). Inclusion rule: the population above, 618 unique studies pattern match; slot-filled M07 119. Prior designs: word-level n-gram with a lexicon 5, neural LM rescoring 1, closed utterance set with a context prior 1, none 1, sub-word or pinyin LM 0. Read in full: [[4]](#ref-4), [[12]](#ref-12), [[10]](#ref-10), [[2]](#ref-2), [[11]](#ref-11), [[8]](#ref-8). Known-item recall 1.0.
- M12, intracranial-sentence-test-unit-boundaries. Inclusion rule as above; design compared: how test sequences are delimited. Slot-filled M12 6,960 unique studies. Prior designs: continuous Viterbi or CTC 3, sentence start and end only 1, neural detection 2, cue-paced windows after neural detection 1, unit-level audio boundaries 0. Full-text mentions over the 618 (all years, upper bounds): audio-derived boundaries 185, neural speech detection 94, alignment-free decoding 90. Read in full: [[13]](#ref-13), [[3]](#ref-3), [[4]](#ref-4), [[12]](#ref-12), [[10]](#ref-10), [[2]](#ref-2), [[11]](#ref-11), [[8]](#ref-8). Known-item recall 1.0 (3 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Feng, C., Cao, L., Wu, D., Zhang, E., Wang, T., Jiang, X., et al. “Acoustic inspired brain-to-sentence decoder for logosyllabic language.” *Cyborg and Bionic Systems*, 2025, 6, 0257. doi:[10.34133/cbsystems.0257](https://doi.org/10.34133/cbsystems.0257). Target. First public as bioRxiv preprint 10.1101/2023.11.05.562313 (2023-11); the journal version lists 14 authors. [wiki: doi-10.1101-2023.11.05.562313](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2023.11.05.562313/article.md) [wiki: doi-10.34133-cbsystems.0257](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.34133-cbsystems.0257/article.md) [wiki: pmc-12038182-logo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12038182-logo/article.md) [wiki: pmc-12038182-seeg-mandarin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12038182-seeg-mandarin/article.md)
2. <a id="ref-2"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620(7976), 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). First public as bioRxiv preprint 10.1101/2023.01.21.524489 (2023-01). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md)
3. <a id="ref-3"></a>Makin, J. G., Moses, D. A., Chang, E. F. “Machine translation of cortical activity to text with an encoder-decoder framework.” *Nature Neuroscience*, 2020, 23(4), 575-582. doi:[10.1038/s41593-020-0608-8](https://doi.org/10.1038/s41593-020-0608-8). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/machine-translation-of-cortical-activity-to-text-with-an-encoder-decoder-framework) [wiki: doi-10.1038-s41593-020-0608-8](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-020-0608-8/article.md) [wiki: pmc-10560395-makin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10560395-makin/article.md)
4. <a id="ref-4"></a>Sun, P., Anumanchipalli, G. K., Chang, E. F. “Brain2Char: a deep architecture for decoding text from brain recordings.” *Journal of Neural Engineering*, 2020, 17(6), 066015. doi:[10.1088/1741-2552/abc742](https://doi.org/10.1088/1741-2552/abc742). arXiv:[1909.01401](https://arxiv.org/abs/1909.01401). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain2char-a-deep-architecture-for-decoding-text-from-brain-recordings) [wiki: doi-10.1088-1741-2552-abc742](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-abc742/article.md) [wiki: pmc-9591243-brain2char](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9591243-brain2char/article.md)
5. <a id="ref-5"></a>Komeiji, S., Mitsuhashi, T., Iimura, Y., Suzuki, H., Sugano, H., Shinoda, K., et al. “Feasibility of decoding covert speech in ECoG with a Transformer trained on overt speech.” *Scientific Reports*, 2024, 14, 12446. doi:[10.1038/s41598-024-62230-9](https://doi.org/10.1038/s41598-024-62230-9). Describes the authors' earlier overt-speech ECoG sentence decoder (ICASSP 2022) trained with MFCC targets. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/feasibility-of-decoding-covert-speech-in-ecog-with-a-transformer-trained-on-overt-speech) [wiki: doi-10.1038-s41598-024-62230-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-024-62230-9/article.md)
6. <a id="ref-6"></a>Zhao, Y., Xu, R., Song, M. “A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading.” *Proceedings of the ACM Multimedia Asia (MMAsia '19)*, 2019, 1-6. doi:[10.1145/3338533.3366579](https://doi.org/10.1145/3338533.3366579). arXiv:[1908.04917](https://arxiv.org/abs/1908.04917). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cascade-sequence-to-sequence-model-for-chinese-mandarin-lip-reading) [wiki: doi-10.1145-3338533.3366579](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3338533.3366579/article.md) [wiki: arxiv-1908.04917](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.04917/article.md)
7. <a id="ref-7"></a>Liu, Y., Zhao, Z., Xu, M., Yu, H., Zhu, Y., Zhang, J., et al. “Decoding and synthesizing tonal language speech from brain activity.” *Science Advances*, 2023, 9(23), eadh0478. doi:[10.1126/sciadv.adh0478](https://doi.org/10.1126/sciadv.adh0478). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-and-synthesizing-tonal-language-speech-from-brain-activity) [wiki: doi-10.1126-sciadv.adh0478](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1126-sciadv.adh0478/article.md) [wiki: pmc-10256166-tonal-synth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10256166-tonal-synth/article.md) [wiki: pmc-10256166-tonaldecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10256166-tonaldecode/article.md)
8. <a id="ref-8"></a>Qian, Y., Liu, C., Yu, P., Ran, X., Li, S., Yang, Q., et al. “Real-time decoding of full-spectrum Chinese using brain-computer interface.” *Science Advances*, 2025, 11(45), eadz9968. doi:[10.1126/sciadv.adz9968](https://doi.org/10.1126/sciadv.adz9968). [later] [wiki: pmc-12588286-chinesebci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12588286-chinesebci/article.md) [wiki: pmc-12588286-cnfullspec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12588286-cnfullspec/article.md) [wiki: pmc-12588286-cnrtbc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12588286-cnrtbc/article.md) [wiki: pmc-12588286-fullspec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12588286-fullspec/article.md) [wiki: pmc-12588286-mandarin-ecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12588286-mandarin-ecog/article.md) [wiki: doi-10.1126-sciadv.adz9968](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1126-sciadv.adz9968/article.md)
9. <a id="ref-9"></a>Zhang, D., Wang, Z., Qian, Y., Zhao, Z., Liu, Y., Hao, X., et al. “A brain-to-text framework for decoding natural tonal sentences.” *Cell Reports*, 2024, 43(11), 114924. doi:[10.1016/j.celrep.2024.114924](https://doi.org/10.1016/j.celrep.2024.114924). [concurrent] [wiki: doi-10.1016-j.celrep.2024.114924](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.celrep.2024.114924/article.md) [wiki: doi-10.1101-2024.03.16.585337](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.03.16.585337/article.md)
10. <a id="ref-10"></a>Metzger, S. L., Liu, J. R., Moses, D. A., Dougherty, M. E., Seaton, M. P., Littlejohn, K. T., et al. “Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis.” *Nature Communications*, 2022, 13, 6510. doi:[10.1038/s41467-022-33611-3](https://doi.org/10.1038/s41467-022-33611-3). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa) [wiki: doi-10.1038-s41467-022-33611-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-022-33611-3/article.md) [wiki: pmc-9643551-bravospell](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9643551-bravospell/article.md) [wiki: pmc-9643551-bravospelling](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9643551-bravospelling/article.md)
11. <a id="ref-11"></a>Yuan, Z., Yang, Y., Zhang, G., Cheng, B., Wu, Z., Xu, Y., et al. “Towards unified brain-to-text decoding across speech production and perception.” *arXiv preprint*, 2026. arXiv:[2603.12628](https://arxiv.org/abs/2603.12628). [later] [wiki: arxiv-2603.12628](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.12628/article.md) [wiki: arxiv-2603.12628-ub2t](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.12628-ub2t/article.md)
12. <a id="ref-12"></a>Moses, D. A., Metzger, S. L., Liu, J. R., Anumanchipalli, G. K., Makin, J. G., Sun, P. F., et al. “Neuroprosthesis for decoding speech in a paralyzed person with anarthria.” *New England Journal of Medicine*, 2021, 385(3), 217-227. doi:[10.1056/NEJMoa2027540](https://doi.org/10.1056/NEJMoa2027540). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria) [wiki: doi-10.1056-nejmoa2027540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2027540/article.md) [wiki: pmc-8972947-nejmspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8972947-nejmspeech/article.md)
13. <a id="ref-13"></a>Herff, C., Heger, D., de Pesters, A., Telaar, D., Brunner, P., Schalk, G., et al. “Brain-to-text: decoding spoken phrases from phone representations in the brain.” *Frontiers in Neuroscience*, 2015, 9, 217. doi:[10.3389/fnins.2015.00217](https://doi.org/10.3389/fnins.2015.00217). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain-to-text-decoding-spoken-phrases-from-phone-representations-in-the-brain) [wiki: doi-10.3389-fnins.2015.00217](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2015.00217/article.md) [wiki: pmc-4464168-brain2text](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4464168-brain2text/article.md) [wiki: pmc-4464168-brain2text15](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4464168-brain2text15/article.md)
14. <a id="ref-14"></a>Moses, D. A., Leonard, M. K., Makin, J. G., Chang, E. F. “Real-time decoding of question-and-answer speech dialogue using human cortical activity.” *Nature Communications*, 2019, 10, 3096. doi:[10.1038/s41467-019-10994-4](https://doi.org/10.1038/s41467-019-10994-4). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-decoding-of-question-and-answer-speech-dialogue-using-human-cortical-activity) [wiki: doi-10.1038-s41467-019-10994-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-019-10994-4/article.md) [wiki: pmc-6667454-qa](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qa/article.md) [wiki: pmc-6667454-qadialogue](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qadialogue/article.md) [wiki: pmc-6667454-qadecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qadecode/article.md)
15. <a id="ref-15"></a>Wu, H., Cai, C., Ming, W., Chen, W., Zhu, Z., Feng, C., et al. “Investigation of contributions from cortical and subcortical brain structures for speech decoding.” *bioRxiv*, 2023. doi:[10.1101/2023.11.12.566678](https://doi.org/10.1101/2023.11.12.566678). [concurrent] [wiki: doi-10.1101-2023.11.12.566678](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2023.11.12.566678/article.md)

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
- [`components/M02/intracranial-sentence-decoder-acoustic-training-target.csv`](../../components/M02/intracranial-sentence-decoder-acoustic-training-target.csv): M02 topic "intracranial-sentence-decoder-acoustic-training-target", every candidate paper with its decision (31 slot-filled, 618 pattern match, usual design in 5, 5 read in full)
- [`components/M06/lexical-tone-decoding.csv`](../../components/M06/lexical-tone-decoding.csv): M06 topic "lexical-tone-decoding", every candidate paper with its decision (7345 slot-filled, 0 pattern match, usual design in 2, 7 read in full)
- [`components/M07/intracranial-decoder-use-time-language-model.csv`](../../components/M07/intracranial-decoder-use-time-language-model.csv): M07 topic "intracranial-decoder-use-time-language-model", every candidate paper with its decision (119 slot-filled, 618 pattern match, usual design in 18, 5 read in full)
- [`components/M12/intracranial-sentence-test-unit-boundaries.csv`](../../components/M12/intracranial-sentence-test-unit-boundaries.csv): M12 topic "intracranial-sentence-test-unit-boundaries", every candidate paper with its decision (6960 slot-filled, 618 pattern match, usual design in 7, 8 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A low-latency neural inference framework for real-time handwriting recognition from EEG signals on an edge device](../a-low-latency-neural-inference-framework-for-real-time-handwriting-recognition-from-eeg-signals-on-a/) (2025). First imagined-handwriting EEG decoder run on an edge board (88.84% at 202.62 ms per letter), but each letter was recorded as one block and the split is undisclosed, so accuracy is unproven.
- [An instantaneous voice-synthesis neuroprosthesis](../an-instantaneous-voice-synthesis-neuroprosthesis/) (2025). Closed-loop sentence voice from intracortical arrays holds for one participant; the design is standard, forced-choice and proxy-target metrics overstate intelligibility.
- [Brain-to-Text Decoding: A Non-invasive Approach via Typing](../brain-to-text-decoding-a-non-invasive-approach-via-typing/) (2025). Executed typing as the decoded action was ahead for MEG/EEG in 2025; keystroke-locked decoding and an n-gram LM are standard, and decoding needs known keystroke times.
- [Decoding Handwriting Trajectories from Intracortical Brain Signals for Brain-to-Text Communication](../decoding-handwriting-trajectories-from-intracortical-brain-signals-for-brain-to-text-communication/) (2025). First decoder of attempted Chinese handwriting into text (91.1% in a closed 1000-character library, offline); open-vocabulary output reaches 52.2%; code selects checkpoints on the test character.
- [Distinct Theta Synchrony across Speech Modes: Perceived, Spoken, Whispered, and Imagined](../distinct-theta-synchrony-across-speech-modes-perceived-spoken-whispered-and-imagined/) (2025). Exploratory comparison of EEG theta-band functional connectivity across perceived, spoken, whispered and imagined speech in ten healthy subjects; no recognition performance is measured.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
