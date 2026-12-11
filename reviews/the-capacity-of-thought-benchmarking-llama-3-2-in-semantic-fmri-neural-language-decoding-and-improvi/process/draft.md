# The Capacity of Thought: Benchmarking Llama 3.2 in Semantic fMRI Neural Language Decoding and Improving the Huth Encoding-Model Baseline

Suvakovic M, Marhoefer D, Grant-Richards G, Pinero A. arXiv preprint, 2026. [arXiv:2607.12079](https://arxiv.org/abs/2607.12079)

## Verdict

On subject UTS03 the improved ridge decoder [[1]](#ref-1) reaches METEOR 0.144 with one fixed configuration (0.149 with the configuration picked per test story) on three stories no other study scored, so it has no shared measure at publication or today; on the dataset's standard test story the same subject was already at 0.1703 with the decoder it improves [[2]](#ref-2) and at 0.2180 with BrainLLM [[3]](#ref-3). The direct route (M06), gated cross-attention into a frozen Llama-3.2-1B, is behind: it does not beat its own zero-fMRI control (§4.2), whereas three earlier decoders of the same recordings beat a brain-free or permuted-input reference [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4). The proposal-model swap (M07) is standard: 10 of 13 earlier fMRI language decoders already use a pretrained neural language model (Appendix). Its blind control is a useful warning, stated by the authors (§5), but permuted and noise inputs were in use before [[3]](#ref-3), [[5]](#ref-5). Evaluation (M12) is behind and undoes the claimed stronger linear baseline: one subject per pipeline, a headline chosen on the test stories, and no brain-free null for the ridge outputs.

## Against the field, component by component

### M06 Decoding: gated cross-attention into a frozen Llama

**Usual approach:** 10 of 13 earlier fMRI decoders of language stimuli put a pretrained language model in the decoding loop (Appendix): 5 score its candidates with a brain model [[2]](#ref-2), 5 condition it on brain features, as BrainLLM, which prompts a frozen Llama-2 with fMRI and generates per 2-s frame of the same recordings [[3]](#ref-3), and BP-GPT [[6]](#ref-6). None uses gated cross-attention (Appendix); that is the only departure, as the per-window framing is BrainLLM's.

**State of the art:** BrainLLM (2023) [[3]](#ref-3), full-story METEOR 0.2180 for S3 on the standard test story.

With fMRI zeroed, 1-in-100 ranking stays near 43% against 42.86%, and story-level scores do not move (§4.2), as the authors report (§5). On the same recordings BrainLLM beats its permuted-input control, BLEU-1 0.1899 against 0.1668 (FDR < 0.05) [[3]](#ref-3); Tang et al. beat a null of 200 language-model sequences in all three subjects [[2]](#ref-2); MapGuide scores against 200 random sequences [[4]](#ref-4). Verdict: behind against the best comparable work, BrainLLM. Related work (§2) cites neither BrainLLM nor BP-GPT.

### M07 Lexicon and LM: GPT-2 medium proposals

**Usual approach:** 10 of 13 earlier fMRI language decoders decode with a pretrained neural language model (Appendix); BrainLLM already compared GPT-2 sizes, GPT-2-medium included, with Llama-2 7B [[3]](#ref-3). The paper swaps GPT-1 for GPT-2 medium as proposal model only (§3.3).

**State of the art:** BrainLLM (2023) with Llama-2 7B, METEOR 0.2180 for S3 on the standard test story [[3]](#ref-3).

On UTS03 the swap moves average METEOR from 0.140 to 0.144 (Table 1), a gain of 0.004<!--calc-->, while quietfire falls from 0.159 to 0.145, a loss of 0.014 on one story that exceeds the average gain<!--calc-->. Verdict: standard.

### M12 Evaluation: one subject per pipeline, no null for the ridge decoder

**Usual approach:** 3 of the 4 earlier decoders of these recordings cited here report every subject against a brain-free or permuted-input reference (Appendix): a language-model null in three subjects [[2]](#ref-2), permuted input in eight participants [[3]](#ref-3), random-sequence z-scores in three subjects [[4]](#ref-4).

**State of the art:** BrainLLM's (2023) permuted-input comparison, BLEU-1 0.1899 against 0.1668 [[3]](#ref-3).

Ridge results come from UTS03 only and LLM results from UTS01 only (Tables 1-2), despite the claimed comparison on identical data splits (§1). The headline 11% gain (0.134 to 0.149, §6) uses the per-story-optimal mix, chosen on the test stories (Table 1 caption); with one configuration it is 0.134 to 0.144, about 7.5%<!--calc-->. No null is computed on the three stories; on their own test story Tang et al.'s null already scores METEOR 0.1323 and BLEU-1 0.1908 [[2]](#ref-2), near the replication's 0.134 and 0.195 on other stories. Verdict: behind against the best comparable work, Tang et al.; it undoes "a stronger linear decoding floor" (§6).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Passive story listening | Passive story listening | – | standard |
| M02 Training-only supervision | Transcripts only | None | – | standard |
| M03 Training and adaptation | Per-subject ridge; per-subject LLM adapters | Per-subject models | – | standard |
| M04 Use-time action | Perceived speech | Perceived speech | – | standard |
| M05 Sensors | 3T BOLD; 15,000 voxels | 10,000 voxels [[2]](#ref-2) | – | standard |
| M06 Processing and decoding | Gated cross-attention into frozen Llama-3.2-1B | LM in the decoding loop, of 13 earlier fMRI language decoders (10) | METEOR 0.2180, S3, standard test story [[3]](#ref-3) | behind |
| M07 Lexicon and LM | GPT-2 medium proposals | Pretrained neural LM, of 13 earlier fMRI language decoders (10) | METEOR 0.2180 with Llama-2 7B [[3]](#ref-3) | standard |
| M08 Output | Word sequence; one word per window | Word sequence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Story transcripts | Story transcripts | – | standard |
| M12 Evaluation | One subject per pipeline; no ridge null | All subjects, brain-free reference, of 4 earlier decoders of this dataset (3) | Permuted-input control [[3]](#ref-3) | behind |
| M13 Device and cost | Laboratory fMRI; GPU training | Laboratory fMRI | – | standard |

## Where the claims outrun the evidence

- The quietfire peak of 0.159 is called competitive with the 0.16-0.17 reported on a different story (§6); the authors call it approximate (Table 1 caption).
- Table 1 gives the source decoder's WER as a score of about -0.92; Tang et al. report WER 0.9243 for this subject [[2]](#ref-2), about 0.08 under the paper's higher-is-better convention<!--calc-->. §4.2 states "WER = 0.960" where Table 2 lists 0.960 as a score.
- "The cross-modal pathway is functional" (§4.2) rests on an untested marginal drop; the data show only that fMRI adds nothing.

## What the field needs next

- M12: both decoders on the same subjects, all of the dataset, on the standard and new test stories against a brain-free null, with repeated runs.
- M06: gated cross-attention against BrainLLM-style prompting on the same subjects, with permuted- and zero-input controls.

## Questions for the authors

- Which stories train and test each subject, and why ridge on UTS03 but the LLM route on UTS01?
- Was the 15,000-voxel selection fitted on training stories only?
- What does a brain-free null score on buck, quietfire and cautioneating?
- Is the WER column 1 minus WER?

## Appendix: literature search

M06, fmri language decoder with pretrained language model. Inclusion rule: fMRI decoders of language stimuli (heard, read or imagined words, sentences or stories) whose output is multi-word language: generated word sequences, language-model candidates selected by a brain model, or retrieval of sentences or captions; prior = first public before 2026-01, [concurrent] 2026-01 to 2027-01 (target first public 2026-07). Excluded: decoders of image- or video-evoked activity into captions; EEG, MEG and intracranial decoders; encoding-only and neuroscience studies, commentaries, reviews, theses and datasets; versions merged; works the target cites screened by the same rule (Sato and Kobayashi 2025, cited for predicting brain responses from Llama-3 and OPT states, is an encoding study and is excluded). Candidates: study records naming fMRI with language decoding, reconstruction or generation terms, 47 unique studies (slot-filled M06 records across the collection: 7,345 unique studies), plus 39 records from main-text keyword matches for fMRI near decoding or generation of text or language. Decisions: 13 included prior studies, 6 merged versions, 70 excluded, 4 [concurrent], 2 target records. Designs among the 13 (slot-filled, unique studies, each classified by its recorded design): candidates scored by a brain model 5; language model conditioned on brain features 5 (prompt or prefix 3, encoder input 1, steering 1); retrieval or identification of fixed sentences, passages or captions 3; gated cross-attention into a frozen language model 0. Read at the deciding passages: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[6]](#ref-6). Known-item recall: 1.0 over four seed studies.

M07, fmri language decoder use time language model. Inclusion rule: the M06 population (13 prior studies; slot-filled M07 records across the collection: 119 unique studies). Pretrained neural language model at decoding time 10 of 13; none 3 of 13 (slot-filled, unique studies). Read: [[2]](#ref-2), [[3]](#ref-3), [[6]](#ref-6). Known-item recall: 1.0.

M12, fmri language decoder brain free control. Inclusion rule: the M06 population (slot-filled M12 records across the collection: 6,960 unique studies). The 4 prior decoders of the same listening data, read at the evaluation passage: 3 of 4 report every subject against a brain-free or permuted-input reference, BP-GPT states none (confirmed, unique studies); the other 9 prior studies are not classified for this design. Also read: [[5]](#ref-5) (EEG, outside the population). Known-item recall: 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [the-capacity-of-thought-benchmarking-llama-3-2-in-semantic-fmri-neural-language-decoding-and-improvi.bib](the-capacity-of-thought-benchmarking-llama-3-2-in-semantic-fmri-neural-language-decoding-and-improvi.bib).

1. <a id="ref-1"></a>Suvakovic, M., Marhoefer, D., Grant-Richards, G., Pinero, A. “The Capacity of Thought: Benchmarking Llama 3.2 in Semantic fMRI Neural Language Decoding and Improving the Huth Encoding-Model Baseline.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2607.12079](https://doi.org/10.48550/arXiv.2607.12079). arXiv:[2607.12079](https://arxiv.org/abs/2607.12079). Target, arXiv v1. [wiki: arxiv-2607.12079](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.12079/article.md) [wiki: arxiv-2607.12079-fmrifla](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.12079-fmrifla/article.md)
2. <a id="ref-2"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26(5), 858-866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). Prior; source of the ridge pipeline and dataset; bioRxiv 10.1101/2022.09.29.509744. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md)
3. <a id="ref-3"></a>Ye, Z., Ai, Q., Liu, Y., de Rijke, M., Zhang, M., Lioma, C., et al. “BrainLLM: Generative Language Decoding from Brain Recordings.” *arXiv preprint*, 2023. arXiv:[2311.09889](https://arxiv.org/abs/2311.09889). Prior; v1 2023-11, values from v6 (2025-11). [wiki: arxiv-2311.09889](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.09889/article.md)
4. <a id="ref-4"></a>Zhao, X., Sun, J., Wang, S., Ye, J., Zhang, X., Zong, C. “MapGuide: A Simple yet Effective Method to Reconstruct Continuous Language from Brain Activities.” *arXiv preprint*, 2024. arXiv:[2403.17516](https://arxiv.org/abs/2403.17516). Prior. [wiki: arxiv-2403.17516](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.17516/article.md)
5. <a id="ref-5"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2025. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Prior; first public as arXiv 2405.06459. [wiki: doi-10.1038-s41598-025-29587-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-29587-x/article.md) [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md)
6. <a id="ref-6"></a>Chen, X., Du, C., Liu, C., Wang, Y., He, H. “Open-vocabulary Auditory Neural Decoding Using fMRI-prompted LLM.” *arXiv preprint*, 2024. arXiv:[2405.07840](https://arxiv.org/abs/2405.07840). Prior. [wiki: arxiv-2405.07840](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.07840/article.md)
