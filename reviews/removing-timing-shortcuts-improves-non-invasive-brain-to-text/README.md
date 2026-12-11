# Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text

Jayalath D, Parker Jones O. arXiv preprint, 2026. [arXiv:2609.40359](https://arxiv.org/abs/2609.40359)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | L i s t e n i n g   t o   a u d i o b o o k s ,   p o d c a s t s   a n d   s e n t e n c e s | Listening or reading |  | ● Standard (Public LibriBrain100 recordings.) |
| M02 Teacher signal | T 5 - l a r g e   w o r d   e m b e d d i n g s ,   D - S i g L I P | d'Ascoli line |  | ● Standard (Kept from [@dascoli2025].) |
| M03 Train / calibrate | O n e   p a r t i c i p a n t ;   t e m p e r a t u r e   a n d   L M   w e i g h t   o n   v a l i d a t i o n   a n d   5 0   d e v e l o p m e n t   s e n t e n c e s | Per-participant training |  | ● Standard (Five training seeds.) |
| M04 Use-time act | P e r c e i v e d   s p e e c h | Perception |  | ● Standard (No imagined or attempted speech, as the authors state.) |
| M05 Sensing | 3 0 6 - c h a n n e l   M E G ,   5 0   H z | MEG or EEG |  | ● Standard (LibriBrain100 subject 0.) |
| M06 Decoding | E a c h   3 - s   w o r d   w i n d o w   s c o r e d   a l o n e ;   u p   t o   f i v e   r e s p o n s e s   p e r   w o r d   c o m b i n e d | Each window or trial scored alone (of 41) | 23 of 41 | ● Standard (Default design; the margin over the joint decoder follows from the M12 finding (authors' re-run, one participant, five seeds).) |
| M07 Runtime aids | F r o z e n   Q w e n 3 - 8 B   b e a m   o v e r   9 2   w o r d s ,   c l i n i c a l   p r o m p t | Language-model rescoring in the same group's line |  | ● Standard (Domain prompt worth 18.6 points.) |
| M08 Output | S e n t e n c e s   o v e r   a   9 2 - w o r d   v o c a b u l a r y ,   l e n g t h   g i v e n | Word labels or generated text |  | ● Standard (Positions and length known.) |
| M09 Confirmation | N o n e | None |  | – Not applicable (Offline study.) |
| M10 Correction | N o n e | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | S e n t e n c e s   a s s e m b l e d   f r o m   h e l d - o u t   w o r d   o c c u r r e n c e s | Transcripts of the heard stimulus |  | ● Standard (Not clinically validated, as the authors state.) |
| M12 Evaluation | O v e r l a p - k e e p i n g   s y n t h e t i c   s i g n a l ,   t i m i n g - o n l y ,   n o i s e ,   s h u f f l e   a n d   L M - o n l y   c o n t r o l s ;   f i v e   s e e d s | No no-brain input control (of 41) | 32 of 41 | ▲ Ahead (Overlap-keeping signal is new; train-and-test noise controls existed [@jo2025noise].) |
| M13 Hardware & limits | L a b o r a t o r y   M E G | Laboratory |  | – Not applicable (No device claim.) |

</details>

## Verdict

The paper [[1]](#ref-1) introduces its own 92-word clinical sentence benchmark (one listening-MEG participant, word onsets and sentence length given), so no earlier result exists; against the authors' re-run of the joint-window decoder [[2]](#ref-2) with the same rescoring it reaches 65.6% against 77.3% WER with one response per word and 36.6% against 79.4% with five, and against the language model alone (73.8%) the one-response gain is 8.2 points<!--calc-->. On the field's word-level measure (balanced top-1 among 50 words) the isolated decoder stays below the joint one, 9.5% against 22.3%, a gap the paper's control attributes to timing. That control (M12) is ahead: train-and-test noise controls existed [[3]](#ref-3), but none of the 8 earlier no-brain controls among 41 perception decoders keeps the shared samples of neighbouring windows (Appendix), and a signal with no brain data reaches 22.0%. Scoring each window alone (M06) is the field's usual design and standard; its margin follows from the control rather than from a new decoder.

## Against the field, component by component

### M12 Evaluation: a no-brain control that keeps the window structure

**Usual approach:** 32 of 41 earlier perception decoders from scalp EEG or MEG run no no-brain control and 8 run one (Appendix). Jo et al. trained and tested EEG-to-text models on noise and found scores comparable to EEG [[3]](#ref-3); others feed Gaussian noise at test [[4]](#ref-4), [[5]](#ref-5), and the authors' own earlier work used matched-variance noise and jittered the word alignment of real MEG, which left 6.5% top-10 against 4.0% chance [[6]](#ref-6). None describes a no-brain signal that keeps the shared samples of neighbouring windows (Appendix). The paper does not cite the first three.

**State of the art:** The paper's synthetic signal (2026) is the reference: 22.0% without brain data against 22.3% on real MEG, 5.8% once windows stop sharing samples (Sec. 2.3; chance 2%). [concurrent] In 2026, signal-blind noise reaches 66.3% Rank@1 in MEG-to-audio retrieval when window length varies [[7]](#ref-7).

It holds on 32 further LibriBrain100 subjects (synthetic 23.5% against 20.7% for MEG, Appendix A.3) and two more listening datasets (Appendix A.4), and it leaves a typing decoder near chance (6.8% against 34.9%, Appendix A.7). It removes most of the joint-decoding gain of [[2]](#ref-2) on the three listening datasets tested, matching their null result on two fixed-timing reading datasets (Discussion). Verdict: ahead by design, for the overlap-keeping signal and the timing-only input.

### M06 Decoding: each word window scored alone

**Usual approach:** 23 of 41 earlier perception decoders score each window or trial alone, as in [[8]](#ref-8); 15 generate text with a sentence model over whole segments or non-overlapping word-aligned features [[9]](#ref-9); 3 encode fixed-length overlapping windows at word onsets jointly, all in the d'Ascoli line [[2]](#ref-2), [[6]](#ref-6), [[10]](#ref-10) (Appendix). The paper drops joint context altogether, keeping the d'Ascoli per-window CNN, targets and loss and dropping its sentence transformer (200 to 20 million parameters, Sec. 3.1).

**State of the art:** No published result on the benchmark exists before or after the paper (2026); the comparator is the authors' re-run of the joint decoder [[2]](#ref-2): 77.3% and 79.4% WER at one and five responses (Table 1).

Both sides share training sessions, targets, loss and rescoring; a joint decoder retrained without overlap stays at 79.2% (Table 6). The margins, 11.7 and 42.8 points<!--calc-->, come from one participant over five seeds, on sentences assembled from separately recorded words, which remove the joint decoder's window overlap by construction (Sec. 3.3). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to audiobooks, podcasts and sentences | Listening or reading | – | standard |
| M02 Training-only supervision | T5-large word embeddings, D-SigLIP | d'Ascoli line | – | standard |
| M03 Training and adaptation | One participant; temperature and LM weight on validation and 50 development sentences | Per-participant training | – | standard |
| M04 Use-time action | Perceived speech | Perception | – | standard |
| M05 Sensors | 306-channel MEG, 50 Hz | MEG or EEG | – | standard |
| M06 Processing and decoding | Each 3-s word window scored alone; up to five responses per word combined | Each window or trial scored alone (of 41) (23) | – | standard |
| M07 Lexicon and LM | Frozen Qwen3-8B beam over 92 words, clinical prompt | Language-model rescoring in the same group's line | – | standard |
| M08 Output | Sentences over a 92-word vocabulary, length given | Word labels or generated text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Sentences assembled from held-out word occurrences | Transcripts of the heard stimulus | – | standard |
| M12 Evaluation | Overlap-keeping synthetic signal, timing-only, noise, shuffle and LM-only controls; five seeds | No no-brain input control (of 41) (32) | – | ahead |
| M13 Device and cost | Laboratory MEG | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- With one response per word the decoder beats the language model alone by 8.2, 15.5 and 12.1 points on Core, Expanded and Full (Table 1)<!--calc-->; noise and shuffled-brain inputs (97.1%, 88.3%, Table 2b) fall below that floor. At five responses brain-only (74.3%) is level with it (73.8%), and the 36.6% needs five responses per word, given onsets and sentence length, and a domain prompt worth 18.6 points over a generic one (Table 2c)<!--calc-->.
- Test sessions were chosen to supply five occurrences per core word position (Appendix B.1); a user would produce each word five times, an interface proposed but untested (Discussion).
- "WERs much closer to that landmark invasive result" (Discussion) sets 36.6% beside the 25.6% median WER of Moses et al. [[11]](#ref-11), with one attempt per word; the comparable figure is 65.6%.
- Sec. 1 says non-invasive methods "have so far struggled" to use language-model priors; a listening-MEG decoder used a language-model beam [[12]](#ref-12), and fMRI decoding a language-model prior with beam search [[13]](#ref-13), which the paper cites.

## What the field needs next

- M12: the overlap-keeping control for every word-aligned decoder, first the joint models [[10]](#ref-10), [[6]](#ref-6).
- M04 and M06: imagined or attempted words with detected onsets, with WER per number of repetitions.
- M07 and M11: language-model-only and generic-prompt rows beside every rescored result.

## Questions for the authors

- Which decoder produced the 5.8% isolated-synthetic result, and what keeps it 3.8 points above chance<!--calc-->?
- What is the word-level chance on the benchmark given the 92-word vocabulary and the known sentence length?
- Was the clinical prompt fixed before the benchmark sentences were written?

## Appendix: literature search

- M06 noninvasive-perceived-word-decoder-architecture. Inclusion rule: decoders of words, speech segments or sentences from scalp EEG or MEG during language perception (listening or reading), any decoder type; production-only tasks, reviews, datasets without a decoder of their own, neurophysiology, acoustic or envelope reconstruction, attention decoding, sub-word units, captioning, spellers and other signals excluded; versions merged. Prior = first public before 2026-03-30; [concurrent] 2026-03-30 to 2027-03-30; [later] after; year-only 2026 dates unresolved. Design compared: fixed-length overlapping windows at word onsets encoded jointly, a sentence model over non-overlapping inputs, or each window scored alone. Slot-filled 7,345 unique studies; keyword matches 503 unique studies; decisions by entry: include 41 (41 unique studies), [concurrent] 59, target 4 (one study), merged 11, excluded 538, date unresolved 42; the topic-table screen re-dated to the day, plus DeWave and Ridge and Parker Jones 2024; the LibriBrain dataset paper excluded (word results reproduced from [[6]](#ref-6)). Among the 41 prior: overlapping word-onset windows encoded jointly 3 ([[2]](#ref-2), [[6]](#ref-6), [[10]](#ref-10)); sentence-level text generation over non-overlapping inputs 15; each window or trial alone 23; scoring rule: text generation 16, closed-set classifier 13, retrieval by similarity 10, match/mismatch 2. Read in full: [[2]](#ref-2), [[8]](#ref-8), [[6]](#ref-6), [[10]](#ref-10), [[12]](#ref-12), [[9]](#ref-9), [[3]](#ref-3); production-setting precedent read: [[14]](#ref-14). Known-item recall 1.0 (4 of 4 prior perception decoders the target cites).
- M12 noninvasive-perceived-word-evaluation. Inclusion rule: the same population and window as M06. Design compared: whether a no-brain input control is run and whether it keeps the window structure of the real input. Slot-filled 6,960 unique studies; keyword matches 503 unique studies; the same decisions, plus two excluded same-group works (speech detection; source-space speech presence). Among the 41 prior: no-brain or shuffled-correspondence control 8 (1 trained and tested on noise), of which described as keeping shared window samples 0; none 32 (including a language-model-only null [[12]](#ref-12) and an alignment-jitter test on real MEG [[6]](#ref-6)); unclassified 1 (DeWave, no source text). Term search over the 41 (noise input, noise baseline, shuffled or permuted input, surrogate, synthetic signal, null or chance model, jitter): surrogate and permutation matches are significance tests. Whole-collection term search (no-brain terms within 150 characters of overlap, word onset, word duration, window length or timing): 29 entries, 26 studies; all 25 besides the target read at the matching passage, none an overlap-keeping no-brain control; [concurrent] [[7]](#ref-7) not matched. Read in full: [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[12]](#ref-12), [[8]](#ref-8), [[15]](#ref-15), [[16]](#ref-16), [[11]](#ref-11). Known-item recall 1.0 (4 of 4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Jayalath, D., Parker Jones, O. “Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text.” *arXiv preprint*, 2026. arXiv:[2609.40359](https://arxiv.org/abs/2609.40359). [wiki: arxiv-2609-40359-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-shortcuts/article.md) [wiki: arxiv-2609.40359](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359/article.md) [wiki: arxiv-2609-40359-timingshort](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-timingshort/article.md) [wiki: arxiv-2609.40359-b2t-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359-b2t-shortcuts/article.md)
2. <a id="ref-2"></a>d'Ascoli, S., Bel, C., Rapin, J., Banville, H., Benchetrit, Y., Pallier, C., et al. “Towards decoding individual words from non-invasive brain recordings.” *Nature Communications*, 2025, 16, 10521. doi:[10.1038/s41467-025-65499-0](https://doi.org/10.1038/s41467-025-65499-0). arXiv:[2412.17829](https://arxiv.org/abs/2412.17829). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings) [wiki: pmc-12658044-word-meg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-word-meg/article.md) [wiki: pmc-12658044-worddec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-worddec/article.md) [wiki: doi-10.1038-s41467-025-65499-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-65499-0/article.md)
3. <a id="ref-3"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2025, 16, 350. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md)
4. <a id="ref-4"></a>Yang, Y., Duan, Y., Zhang, Q., Jo, H., Zhou, J., Lee, W. H., et al. “NeuSpeech: Decode Neural signal as Speech.” *arXiv preprint*, 2024. arXiv:[2403.01748](https://arxiv.org/abs/2403.01748). [wiki: arxiv-2403.01748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.01748/article.md)
5. <a id="ref-5"></a>Yang, Y., Jo, H., Duan, Y., Zhang, Q., Zhou, J., Hu, X., et al. “MAD: Multi-Alignment MEG-to-Text Decoding.” *arXiv preprint*, 2024. arXiv:[2406.01512](https://arxiv.org/abs/2406.01512). [wiki: arxiv-2406.01512](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.01512/article.md)
6. <a id="ref-6"></a>Jayalath, D., Landau, G., Parker Jones, O. “Unlocking Non-Invasive Brain-to-Text.” *ICML 2025 Workshop on Generative AI and Biology*, 2025. arXiv:[2505.13446](https://arxiv.org/abs/2505.13446). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unlocking-non-invasive-brain-to-text) [wiki: arxiv-2505.13446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13446/article.md)
7. <a id="ref-7"></a>Zhang, X., Liu, S., Lu, R., Woolgar, A., Wang, L. “What Are We Actually Decoding? Source Attribution for Non-Invasive Brain-to-Language Retrieval.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2605.24524](https://doi.org/10.48550/arXiv.2605.24524). arXiv:[2605.24524](https://arxiv.org/abs/2605.24524). [concurrent] [wiki: arxiv-2605.24524-srcattr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.24524-srcattr/article.md) [wiki: arxiv-2605.24524](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.24524/article.md)
8. <a id="ref-8"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5(10), 1097-1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Prior; same group as d'Ascoli et al. 2025. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
9. <a id="ref-9"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022, 36(5), 5350-5358. doi:[10.1609/aaai.v36i5.20472](https://doi.org/10.1609/aaai.v36i5.20472). arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification) [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
10. <a id="ref-10"></a>Jayalath, D., Parker Jones, O. “MEG-XL: Data-Efficient Brain-to-Text via Long-Context Pre-Training.” *International Conference on Machine Learning (ICML)*, 2026. doi:[10.48550/arXiv.2602.02494](https://doi.org/10.48550/arXiv.2602.02494). arXiv:[2602.02494](https://arxiv.org/abs/2602.02494). Prior; same authors as the target. [wiki: arxiv-2602.02494](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.02494/article.md)
11. <a id="ref-11"></a>Moses, D. A., Metzger, S. L., Liu, J. R., Anumanchipalli, G. K., Makin, J. G., Sun, P. F., et al. “Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria.” *New England Journal of Medicine*, 2021, 385(3), 217-227. doi:[10.1056/NEJMoa2027540](https://doi.org/10.1056/NEJMoa2027540). Prior; intracranial comparator cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria) [wiki: doi-10.1056-nejmoa2027540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2027540/article.md) [wiki: pmc-8972947-nejmspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8972947-nejmspeech/article.md)
12. <a id="ref-12"></a>Wang, B., Xu, X., Zhang, L., Xiao, B., Wu, X., Chen, J. “Semantic reconstruction of continuous language from MEG signals.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 2190-2194. doi:[10.1109/ICASSP48485.2024.10448281](https://doi.org/10.1109/ICASSP48485.2024.10448281). arXiv:[2309.07701](https://arxiv.org/abs/2309.07701). Prior (arXiv 2023-09); not cited by the target. [wiki: arxiv-2309.07701](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.07701/article.md)
13. <a id="ref-13"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26, 858–866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). Prior; fMRI. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md)
14. <a id="ref-14"></a>Jia, Z., Wang, H., Shen, Y., Hu, F., An, J., Shu, K., et al. “Magnetoencephalography (MEG) based non-invasive Chinese speech decoding.” *Journal of Neural Engineering*, 2025, 22(6), 066014. doi:[10.1088/1741-2552/ae1ea2](https://doi.org/10.1088/1741-2552/ae1ea2). arXiv:[2506.12817](https://arxiv.org/abs/2506.12817). Prior; reading aloud (production), outside the perception population. [wiki: doi-10.1088-1741-2552-ae1ea2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ae1ea2/article.md)
15. <a id="ref-15"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “Understanding effect of speech perception in EEG based speech recognition systems.” *arXiv preprint*, 2020. arXiv:[2006.01261](https://arxiv.org/abs/2006.01261). Prior; CTC recognition from listening EEG with an external language model. [wiki: arxiv-2006.01261-eegsep](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2006.01261-eegsep/article.md)
16. <a id="ref-16"></a>Yang, Y., Duan, Y., Jo, H., Zhang, Q., Xu, R., Parker Jones, O., et al. “NeuGPT: Unified multi-modal Neural GPT.” *arXiv preprint*, 2024. arXiv:[2410.20916](https://arxiv.org/abs/2410.20916). Prior. [wiki: arxiv-2410.20916](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2410.20916/article.md)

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
- [`components/M06/noninvasive-perceived-word-decoder-architecture.csv`](../../components/M06/noninvasive-perceived-word-decoder-architecture.csv): M06 topic "noninvasive-perceived-word-decoder-architecture", every candidate paper with its decision (7345 slot-filled, 503 pattern match, usual design in 11, 7 read in full)
- [`components/M12/noninvasive-perceived-word-evaluation.csv`](../../components/M12/noninvasive-perceived-word-evaluation.csv): M12 topic "noninvasive-perceived-word-evaluation", every candidate paper with its decision (6960 slot-filled, 503 pattern match, usual design in 11, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
