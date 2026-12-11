# Modality-agnostic decoding of vision and language from fMRI

Mitja Nikolaus, Milad Mozafari, Isabelle Berry, Nicholas Asher, Leila Reddy, Rufin VanRullen. eLife, 2026 (first public as arXiv preprint, 2024). [doi:10.7554/eLife.107933](https://doi.org/10.7554/eLife.107933) · [arXiv:2403.11771](https://arxiv.org/abs/2403.11771)

## Verdict

At first public (March 2024) the paper [[1]](#ref-1) was the first decoder of its kind (Appendix), so no earlier result shares its task: one ridge decoder trained on fMRI responses to both COCO images and their captions identified held-out stimuli of either modality at a pairwise accuracy of 0.88 (ViLT features, 140 test stimuli, chance 0.5), and no later study reports a result on its data (Appendix), so the same holds today. The training component (M03) is ahead as a first demonstration: the closest earlier designs train on one stimulus modality and test on another [[2]](#ref-2), decode two categories [[3]](#ref-3), or average presentation formats that all show the written word [[4]](#ref-4) (Appendix). The claim that joint training beats a caption-only decoder on captions is not evidence for modality-invariant decoding, because the joint decoder also receives the image trials and no run equalises the amount of training data; the authors themselves attribute the gain to the larger training set. The imagery result rests on three imagined scenes per subject and a 2.45-point margin<!--calc-->, too thin to show that joint training suits imagery. Perception-to-imagery transfer itself (M04) is standard.

## Against the field, component by component

### M03 Training: one decoder on two stimulus modalities

**Usual approach:** 4 of 5 earlier decoders evaluated across stimulus modalities train on one modality and test on the other, from word-picture category identification [[5]](#ref-5), [[6]](#ref-6) to a story decoder applied to silent films [[2]](#ref-2); the fifth averages each concept's responses over three presentation formats, each of which shows the written word [[4]](#ref-4). The paper instead pools separate image trials and caption trials into one regression (Methods).

**State of the art:** No later decoder reports a result on SemReps-8K. The nearest later design (2025) transfers semantic decoders across stimulus modalities by functional alignment, not joint training [[7]](#ref-7); a 2025 brain-to-text router uses three fMRI datasets with one stimulus modality each [[8]](#ref-8).

Ahead under the first-demonstration rule. None of the 5 earlier studies trains one decoder on separate trials of two stimulus modalities and scores individual items in each (Appendix), and the authors state they know of no such work (author response to Reviewer 1). Simanova et al. trained and tested across four modalities, but on two categories [[3]](#ref-3); Pereira et al. decode individual concepts, but every format includes the written word and the formats are averaged before training [[4]](#ref-4). [Concurrent] MEG work decodes words and pictures at the concept level [[9]](#ref-9).

The demonstration holds; the advantage attributed to it does not. The first public version claims only parity with the decoder trained on the correct modality (Sec. 3.1). The version of record adds a caption gain and explains it in its Introduction: the joint decoder "can leverage the additional training data from the other image modality". Until a joint decoder is trained on as many trials as the caption-only one, the gain belongs to more trials, not invariant features. Image decoding shows no significant gain (Fig. 5).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Viewing images and reading captions in alternation, cross-modal one-back task | Passive viewing or reading of one stimulus modality | – | standard |
| M02 Training-only supervision | Pretrained vision, language or vision-language features as regression targets | Pretrained model features as decoding targets | – | standard |
| M03 Training and adaptation | One ridge decoder trained jointly on image trials and caption trials | Trained on one stimulus modality, tested on another (4) | No result on the same data or task | ahead |
| M04 Use-time action | Perception of images and captions; three imagined scenes per subject | Perception-trained decoder applied to imagery | – | standard |
| M05 Sensors | 3T fMRI, whole-brain beta values, six subjects | Whole-brain or regional fMRI patterns | – | standard |
| M06 Processing and decoding | Linear ridge regression to features, cosine retrieval | Linear regression to model features | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Identity of the stimulus among candidates | Retrieval or identification | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | COCO image-caption pairs define the match | Stimulus labels | – | standard |
| M12 Evaluation | Pairwise accuracy on 140 test stimuli; feature variant chosen by best score | Held-out test set with selection on training data | – | standard |
| M13 Device and cost | Offline | Offline | – | not applicable |

## Where the claims outrun the evidence

- The average advantage, 81.86% for joint against 78.15% and 72.52% for single-modality training (Fig. 4), compares unequal training sets; the authors say it "can be attributed to the large training dataset", yet the Discussion presents it as evidence of modality-invariant decoding.
- Extraction variants were chosen "leading to best performance" from tables of joint-decoder pairwise accuracy (Appendix 2) with no validation split named, so the choice probably used the test stimuli and favours the joint decoder<!--calc-->.
- Imagery uses three scenes per subject, chosen by the subjects (Fig. 1C), with predictions standardised over three items; the joint decoder's 72.47% against 70.02% is tested with ANOVAs that pool all feature models of six subjects as observations.
- The best joint score of the version of record, ImageBind 0.857 (Appendix 2), is below the 0.88 of the first public version (Sec. 3.1) after a change of GLM and surface projection; the paper does not reconcile the two.
- The cross-modal one-back task (Fig. 1A) may itself spread information across modalities, as the authors concede (Limitations); the searchlight map of invariant regions inherits it.

## What the field needs next

- M03: train the caption-only and image-only decoders on as many trials as the joint decoder (or subsample the joint set) and report the caption-decoding difference with its spread across subjects.
- M04: test imagery on tens of scenes not chosen by the subjects.
- M12: select feature-extraction variants and searchlight size on a validation split of the training stimuli.

## Questions for the authors

- How many training trials does each decoder see per subject, and what is the caption-decoding result when the joint decoder is trained on the caption-only decoder's trial count?
- On which stimuli were the extraction variants (Appendix 2) and the 750-vertex searchlight (Appendix 5) chosen?
- Are feature models treated as independent observations in the ANOVAs?
- Why is the best joint accuracy 0.88 in the first public version and 0.857 in the version of record?

## Appendix: literature search

**M03 / semantic-decoder-training-across-stimulus-modalities.** Inclusion rule: decoders of semantic content from neural recordings whose training or test data include responses to the same content in two or more stimulus modalities (images, text, speech, silent video); encoding-only models, decoders whose brain data come from one stimulus modality (even with cross-modal target features), perception-to-imagery tests within one perceptual modality, recording-signal fusion, surveys and non-decoding studies excluded; versions count once; decoders the target cites outside the collection added. Index search over 7,388 unique studies: 57 unique studies by pattern match on the index text (slot-filled 1,526 unique studies); a whole-collection sentence pattern for joint training on two stimulus modalities matches 1 study, the target. After include/exclude decisions on all candidates: 5 prior studies (1 in the collection, Tang et al.; 4 cited by the target outside it: Shinkareva et al., Fairhall and Caramazza, Simanova et al., Pereira et al.), 1 [concurrent] (Dirani and Pylkkänen), 2 [later] (Tang and Huth; an occipito-temporal speech cross-decoding study). Design labels per study (confirmed, unique studies): trained on one modality and tested on another 4 of 5; formats averaged into one training pattern 1 of 5; one decoder trained on separate trials of two modalities and scored per item 0 of 5; category-level output 3 of 5. Read in full: [[2]](#ref-2) (deciding prior, at the matching passage), [[4]](#ref-4) (deciding prior); [[7]](#ref-7) (later design reference); Shinkareva et al., Fairhall and Caramazza, Simanova et al. and Dirani and Pylkkänen labelled from their abstracts. Whole-collection keyword matches for the dataset name SemReps-8K: 1 study, the target. Known-item recall 0.75 (3 of 4 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [modality-agnostic-decoding-of-vision-and-language-from-fmri.bib](modality-agnostic-decoding-of-vision-and-language-from-fmri.bib).

1. <a id="ref-1"></a>Nikolaus, M., Mozafari, M., Berry, I., Asher, N., Reddy, L., VanRullen, R. “Modality-agnostic decoding of vision and language from fMRI.” *eLife*, 2026, 14, RP107933. doi:[10.7554/eLife.107933](https://doi.org/10.7554/eLife.107933). arXiv:[2403.11771](https://arxiv.org/abs/2403.11771). Target. First public as arXiv 2403.11771v1 (ICLR 2024 Re-Align workshop, 2024-03-18, five authors); bioRxiv 10.1101/2025.06.08.658221 (2025-06-08); eLife reviewed preprints 2025-09-03 and 2025-12-03; version of record 2026-04-17. [wiki: pmc-13090028-semreps](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13090028-semreps/article.md) [wiki: arxiv-2403.11771](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.11771/article.md)
2. <a id="ref-2"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26(5), 858-866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). Prior (bioRxiv 2022-09); cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md)
3. <a id="ref-3"></a>Simanova, I., Hagoort, P., Oostenveld, R., van Gerven, M. A. J. “Modality-independent decoding of semantic information from the human brain.” *Cerebral Cortex*, 2014, 24(2), 426-434. doi:[10.1093/cercor/bhs324](https://doi.org/10.1093/cercor/bhs324). Prior (online 2012-10-12); cited by the target.
4. <a id="ref-4"></a>Pereira, F., Lou, B., Pritchett, B., Ritter, S., Gershman, S. J., Kanwisher, N., et al. “Toward a universal decoder of linguistic meaning from brain activation.” *Nature Communications*, 2018, 9(1), 963. doi:[10.1038/s41467-018-03068-4](https://doi.org/10.1038/s41467-018-03068-4). Prior; cited by the target.
5. <a id="ref-5"></a>Shinkareva, S. V., Malave, V. L., Mason, R. A., Mitchell, T. M., Just, M. A. “Commonality of neural representations of words and pictures.” *NeuroImage*, 2011, 54(3), 2418-2425. doi:[10.1016/j.neuroimage.2010.10.042](https://doi.org/10.1016/j.neuroimage.2010.10.042). Prior; cited by the target.
6. <a id="ref-6"></a>Fairhall, S. L., Caramazza, A. “Brain regions that represent amodal conceptual knowledge.” *Journal of Neuroscience*, 2013, 33(25), 10552-10558. doi:[10.1523/JNEUROSCI.0051-13.2013](https://doi.org/10.1523/JNEUROSCI.0051-13.2013). Prior; cited by the target.
7. <a id="ref-7"></a>Tang, J., Huth, A. G. “Semantic language decoding across participants and stimulus modalities.” *Current Biology*, 2025, 35(5), 1023-1032.e6. doi:[10.1016/j.cub.2025.01.024](https://doi.org/10.1016/j.cub.2025.01.024). Later. [later] [wiki: pmc-11903136-cub](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11903136-cub/article.md) [wiki: pmc-11903136-crosssemdec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11903136-crosssemdec/article.md) [wiki: pmc-pmc11903136](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc11903136/article.md)
8. <a id="ref-8"></a>Ye, C., Zhang, Y., Sun, J., Li, C., Zhao, Y., Wang, S. “Decoding the Multimodal Mind: Generalizable Brain-to-Text Translation via Multimodal Alignment and Adaptive Routing.” *arXiv preprint*, 2025. arXiv:[2505.10356](https://arxiv.org/abs/2505.10356). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-the-multimodal-mind-generalizable-brain-to-text-translation-via-multimodal-alignment-and-adaptive-routing) [wiki: arxiv-2505.10356](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.10356/article.md)
9. <a id="ref-9"></a>Dirani, J., Pylkkänen, L. “MEG evidence that modality-independent conceptual representations contain semantic and visual features.” *Journal of Neuroscience*, 2024, 44(27), e0326242024. doi:[10.1523/JNEUROSCI.0326-24.2024](https://doi.org/10.1523/JNEUROSCI.0326-24.2024). Concurrent; cited by the target. [concurrent]
