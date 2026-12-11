# Mind captioning: Evolving descriptive text of mental content from human brain activity

Tomoyasu Horikawa. Science Advances 11(45), eadw1464 (2025), first public as a bioRxiv preprint (2024). [DOI 10.1126/sciadv.adw1464](https://doi.org/10.1126/sciadv.adw1464) · [bioRxiv 10.1101/2024.04.23.590673](https://doi.org/10.1101/2024.04.23.590673)

## Verdict

When it appeared (bioRxiv, 2024-04) mind captioning had no earlier result to beat: text generated from fMRI picked the viewed video out of 100 candidates about 50% of the time and, for proficient subjects, the recalled video nearly 40% of the time (chance 1%) [[1]](#ref-1); today a [later] study on the same 72 test clips scores the method at 0.642 pairwise semantic identification against 0.951 for nearest-caption retrieval from the training captions [[2]](#ref-2), so plain retrieval is ahead on that scorer. The text search (M07) is ahead by design: none of 35 earlier brain-to-language decoders builds a sentence by masked-language-model edits scored against brain-decoded sentence features (Appendix). Decoding recalled visual content into free text with a decoder trained on viewing (M04) is ahead as a first demonstration; 0 of the 35 earlier decoders did it (Appendix). The strongest confound is the recall cue: subjects read one of the video's captions before each recall, and that caption is among the scoring references (Methods). The claim to surpass existing approaches rests on discriminability and on feature correlation in the space the search optimises; the author states that both re-run baselines score higher on BLEU (fig. S6).

## Against the field, component by component

### M07 Text production: iterative masked-LM edit search against decoded features

**Usual approach:** 18 of 35 earlier brain-to-language decoders train a token decoder on brain data and 9 of 35 classify among stimulus sentences (Appendix). The earlier decoders of visual content feed decoded features to a caption decoder [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), retrieve the nearest of 3.1 million captions [[6]](#ref-6), or score language-model proposals with an encoding model [[7]](#ref-7). Mind captioning edits a sentence from an empty start for 100 iterations, keeping candidates whose features best match the decoded ones.

**State of the art:** on the same 72 clips, nearest-training-caption retrieval with the same kind of linear decoders reaches 0.951 pairwise semantic identification (chance 0.5) against 0.642 for the iterative method [[2]](#ref-2) ([later], 2026; another scorer than the paper's).

Scoring text against brain-decoded features was not new: 2 of the 35 earlier decoders rank language-model proposals by their match to decoded word embeddings [[8]](#ref-8), [[9]](#ref-9), as does the [concurrent] MapGuide [[10]](#ref-10). New is the bidirectional edit search over whole-sentence features with no caption corpus or trained captioner; with an untrained masked language model the same search falls short (fig. S3B). Ahead by design, but it buys interpretability, not accuracy: the database search it beats used about 4.1 million external captions (Methods), whereas the retrieval that later beat it used the dataset's own training captions [[2]](#ref-2).

### M04 Use-time task: recall of visual content decoded into text

**Usual approach:** 31 of 35 earlier decoders decode perceived or produced language and 4 of 35 decode viewed images (Appendix). The closest prior is a listening-trained decoder tested on imagined story telling, which is language production, and on silent films [[7]](#ref-7).

**State of the art:** this paper (2024), nearly 40% recalled-video identification among 100 for proficient subjects on five-repetition averages (Fig. 4B); no later study reports text from visual recall (Appendix).

Viewing-trained decoders transfer to recall, even single-trial (Fig. 4F): ahead as a first demonstration. The link to non-verbal imagery is supported but not closed: decoding the cue-reading period stays near chance for most subjects except S2 (fig. S12D), which the author offers against a cue effect while conceding the cue may have influenced imagery activity [[1]](#ref-1).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Viewing silent natural videos | Perceived or produced language | – | standard |
| M02 Training-only supervision | None beyond feature regression | None | – | standard |
| M03 Training and adaptation | Per-subject ridge, 2,108 videos | Per-subject training | – | standard |
| M04 Use-time action | Viewing and cued recall of videos | Perceived or produced language (31) | Nearly 40% of 100, recall, this paper [[1]](#ref-1) | ahead |
| M05 Sensors | 3T whole-brain fMRI | fMRI, EEG or MEG | – | standard |
| M06 Processing and decoding | Linear map to all-layer LM features | Trained deep decoder | – | standard |
| M07 Lexicon and LM | Masked-LM edit search on decoded features | Token decoder trained on brain data (18) | 0.951 pairwise identification, retrieval, same 72 clips [[2]](#ref-2) | ahead |
| M08 Output | Free English sentence | Text output | – | standard |
| M09 Confirmation | None (offline) | Confirmation step | – | not applicable |
| M10 Correction | None (offline) | Correction loop | – | not applicable |
| M11 Reference construction | Crowd captions, twenty per video | Stimulus transcript or caption | – | standard |
| M12 Evaluation | Identification among 100 by feature correlation | Overlap or error metrics | – | standard |
| M13 Device and cost | Offline, no deployment | Offline model | – | standard |

## Where the claims outrun the evidence

- **Superiority depends on the metric.** The 50% figure is stated only for feature correlation (Fig. 2E), computed with the model whose features the search maximises; against the two re-run baselines the paper reports higher discriminability while the author states they reach higher raw BLEU [[1]](#ref-1).
- **Recall scored against the cue.** Cue descriptions were taken from each video's twenty captions, and identification compares the output with all twenty [[1]](#ref-1); no score without the cue caption is reported.
- **"Non-verbal thought" and aphasia.** All six subjects were healthy and every recall was prompted by a sentence [[1]](#ref-1); the aphasia claim rests on a language-network ablation in healthy brains (Fig. 3H).
- **Pipeline tuned on a pre-exposed subject.** Parameters were set on a pilot with S1, who had seen the stimuli several times; S1 stays in every average [[1]](#ref-1).

The author's own caveats deserve credit: the output is framed as an interpretive interface, not a reconstruction, and success may rest on biases toward typical scenes [[1]](#ref-1).

## What the field needs next

- M04 and M11: recall with non-verbal cues, or scoring without the cue caption, on the same 72 videos.
- M07: the iterative search, in-domain retrieval and a captioner under one scorer independent of the search features, plus human ratings.
- M07: controlled role-reversed and atypical scenes, the author's own proposed next step (Discussion).

## Questions for the authors

- What is identification among 100 with BERTScore or CIDEr instead of feature correlation?
- How much does recall identification fall when the cue caption is removed from the references?
- How much do results vary across the five random restarts, and how do the averages change without S1?

## Appendix: literature search

Population for both topics: brain-signal decoders with multi-word language output, any recording modality and task, versions merged, first public before 2023-10: the 32 prior studies of the brain-signal language-decoder population plus the three prior visual-caption decoders cited by the target [[6]](#ref-6), [[5]](#ref-5), [[4]](#ref-4), 35 studies, one label per study and topic. Timing: prior = first public before 2023-10; [concurrent] 2023-10 to 2024-10 (target first public 2024-04, bioRxiv v1); [later] after 2024-10.

**M07 / iterative-masked-lm-text-search-against-decoded-features.** Inclusion rule: the population above; design compared is the step that turns brain-derived representations into text; candidates scored against decoded embeddings count as decoded-feature scoring even with autoregressive proposals; a language model used only for training targets does not count. Counts: 119 unique studies slot-filled; 688 unique keyword matches for the population. Design labels (of 35): token decoder trained on brain data 18; closed-set classification 9; caption or language decoder conditioned on decoded features 4; proposals scored against decoded embeddings 2; proposals scored by an encoding model 1; caption-corpus retrieval 1; iterative masked-LM edit search 0. Main-text keyword matches for masked-LM edit search over the whole collection: versions of the target only; recall sample of 5 keyword matches outside the population, none with the design. Read at the deciding passage: Tang et al. [[7]](#ref-7), Wang et al. [[9]](#ref-9), Brain2Word [[8]](#ref-8), Doerig et al. [[6]](#ref-6), Ferrante et al. [[5]](#ref-5) (prior); EmoMind [[2]](#ref-2) (state of the art). Known-item recall: 6 of 6 (1.0).

**M04 / recalled-visual-content-to-text.** Inclusion rule: the same population; label is the use-time task whose brain activity is decoded; imagined story telling counts as language production; visual imagery decoded only into object categories is outside the population. Counts: 119 unique studies slot-filled; 688 unique keyword matches. Design labels (of 35): perceived or produced language 31 (one with a silent-film test); viewing images 4; recall of visual content 0. Read at the deciding passage: Tang et al. [[7]](#ref-7) and Huang et al. [[3]](#ref-3) (prior). Known-item recall: 6 of 6 (1.0).

**Standing check.** The first public version (bioRxiv v1, 2024-04-26) states the same viewed and recalled identification values and compares only with the database search; the captioning-model baseline and the image-dataset comparison (figs. S6, S7) were added in later versions.

## References

Numbered by first citation. BibTeX in the same order and keys: [mind-captioning-evolving-descriptive-text-of-mental-content-from-human-brain-activity.bib](mind-captioning-evolving-descriptive-text-of-mental-content-from-human-brain-activity.bib).

1. <a id="ref-1"></a>Horikawa, T. “Mind captioning: Evolving descriptive text of mental content from human brain activity.” *Science Advances*, 2025, 11(45), eadw1464. doi:[10.1126/sciadv.adw1464](https://doi.org/10.1126/sciadv.adw1464). bioRxiv 10.1101/2024.04.23.590673, v1 posted 2024-04-26; values from v3 (2025-06-19), headline values identical in v1 [wiki: doi-10.1101-2024.04.23.590673-mindcaption](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.04.23.590673-mindcaption/article.md) [wiki: pmc-12588295-mindcap](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12588295-mindcap/article.md) [wiki: doi-10.1126-sciadv.adw1464](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1126-sciadv.adw1464/article.md)
2. <a id="ref-2"></a>Mohammed, B. A., Gu, L., Fang, R. “EmoMind: Decoding Affective Captions from Human Brain fMRI.” *arXiv preprint*, 2026. arXiv:[2605.16739](https://arxiv.org/abs/2605.16739). values from v3 [later] [wiki: arxiv-2605.16739](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.16739/article.md)
3. <a id="ref-3"></a>Huang, W., Yan, H., Cheng, K., Wang, Y., Wang, C., Li, J., et al. “A dual-channel language decoding from brain activity with progressive transfer training.” *Human Brain Mapping*, 2021, 42(15), 5089–5100. doi:[10.1002/hbm.25603](https://doi.org/10.1002/hbm.25603). [wiki: doi-10.1002-hbm.25603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-hbm.25603/article.md)
4. <a id="ref-4"></a>Huang, W., Yan, H., Cheng, K., Wang, C., Li, J., Wang, Y., et al. “A neural decoding algorithm that generates language from visual activity evoked by natural images.” *Neural Networks*, 2021, 144, 90–100. doi:[10.1016/j.neunet.2021.08.006](https://doi.org/10.1016/j.neunet.2021.08.006).
5. <a id="ref-5"></a>Ferrante, M., Ozcelik, F., Boccato, T., VanRullen, R., Toschi, N. “Brain Captioning: Decoding human brain activity into images and text.” *arXiv preprint*, 2023. arXiv:[2305.11560](https://arxiv.org/abs/2305.11560).
6. <a id="ref-6"></a>Doerig, A., Kietzmann, T. C., Allen, E., Wu, Y., Naselaris, T., Kay, K., et al. “Semantic scene descriptions as an objective of human vision.” *arXiv preprint*, 2022. arXiv:[2209.11737](https://arxiv.org/abs/2209.11737). arXiv v1 2022-09-23; later versions retitled "Visual representations in the human brain are aligned with large language models"
7. <a id="ref-7"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26(5), 858–866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). bioRxiv 10.1101/2022.09.29.509744, 2022-09-29 [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md)
8. <a id="ref-8"></a>Affolter, N., Egressy, B., Pascual, D., Wattenhofer, R. “Brain2Word: Decoding Brain Activity for Language Generation.” *arXiv preprint*, 2020. arXiv:[2009.04765](https://arxiv.org/abs/2009.04765). [wiki: arxiv-2009.04765](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.04765/article.md)
9. <a id="ref-9"></a>Wang, B., Xu, X., Zhang, L., Xiao, B., Wu, X., Chen, J. “Semantic reconstruction of continuous language from MEG signals.” *arXiv preprint*, 2023. arXiv:[2309.07701](https://arxiv.org/abs/2309.07701). [wiki: arxiv-2309.07701](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.07701/article.md)
10. <a id="ref-10"></a>Zhao, X., Sun, J., Wang, S., Ye, J., Zhang, X., Zong, C. “MapGuide: A Simple yet Effective Method to Reconstruct Continuous Language from Brain Activities.” *arXiv preprint*, 2024. arXiv:[2403.17516](https://arxiv.org/abs/2403.17516). [concurrent] [wiki: arxiv-2403.17516](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.17516/article.md)
