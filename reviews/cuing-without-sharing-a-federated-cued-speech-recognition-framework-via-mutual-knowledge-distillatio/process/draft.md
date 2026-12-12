# Cuing Without Sharing: A Federated Cued Speech Recognition Framework via Mutual Knowledge Distillation

Yuxuan Zhang, Lei Liu, Li Liu. ACM Multimedia (MM '23), 2023 (arXiv preprint August 2023). [doi:10.1145/3581783.3612134](https://doi.org/10.1145/3581783.3612134) · [arXiv:2308.03432](https://arxiv.org/abs/2308.03432)

## Verdict

On the Mandarin four-cuer cued speech set, the paper's 14.8% phoneme-level character error rate (CER) [[1]](#ref-1) was the lowest reported when it appeared, against 24.5% for the only earlier system on that set [[2]](#ref-2), and no later system reports lower on a sentence-disjoint split (Appendix); yet its own federated-averaging baseline with the same model already reaches 17.8% (Table 2), so 6.7 of the 9.7 points do not come from the proposed method<!--calc-->. The change is in training (M03): one client per cuer and two-way distillation with a server-side text model, ahead by design, since all 9 earlier cued speech recognisers train on pooled data (Appendix). Its gain over the strongest federated baseline is small, 0.6 to 2.4 points in Table 2 and 2.0 points on held-out cuers (Table 5), from one run each<!--calc-->. The claim to beat centralized training by 9.7 points does not hold (M12, Table 1): the centralized rows equal another paper's published values, obtained under its split and schedule. Privacy is asserted rather than measured: the server keeps every training transcript and collects every client's test videos (Sec. 5.1).

## Against the field, component by component

### M03 Training: federated training across cuers

**Usual approach:** All 9 earlier cued speech recognisers train one model on pooled data (Appendix), as the authors note (Sec. 1); the closest training-side prior distils from an audio teacher, still pooled [[3]](#ref-3). Here each cuer's videos stay on a client, visual-model updates are averaged, and distillation alternates between the clients' visual models and a server-side text model.

**State of the art:** no other federated cued speech recogniser has appeared (Appendix). On the same set the concurrent centralized transformer from the same group reports 22.2% CER (2024) with a 4:1 split "without repeated sentences" [[4]](#ref-4), against 14.8% here.

In Table 2 every row uses the same visual model, that of [[2]](#ref-2). Against federated averaging the method lowers CER by 3.0, 2.7 and 2.5 points at one, three and five local epochs<!--calc-->. Table 4 splits the three-epoch gain: an extra CTC term on the text model's output, without distillation, already gives 18.3% against 20.0%, and both distillation terms bring it to 17.3%, so distillation contributes 1.0 of the 2.7 points<!--calc-->. The authors report that linguistic-to-visual distillation alone does "not bring improvements" (Sec. 5.7.2). Verdict: ahead by design, 0 of 9 earlier recognisers (Appendix), with the ranking repeated over three local-epoch settings and four held-out cuers; with no repeated runs, the 0.6-point lead over FedBN at three epochs is not established.

### M12 Evaluation: the centralized comparison

**Usual approach:** The one earlier system on this set split sentences 4:1 without stating whether a sentence's four recordings stay on one side, and tested no held-out cuer [[2]](#ref-2) (Appendix). This paper states a sentence-disjoint 80/20 split per cuer and adds a leave-one-cuer-out test (Table 5).

**State of the art:** on a held-out cuer, 28.63% phoneme error (2025) [[5]](#ref-5), against this paper's 32.6% average; with folds over videos that share sentences, 3.50% [[5]](#ref-5).

Table 1's centralized rows equal the multi-cuer column of Table 2 in [[2]](#ref-2) digit for digit (24.5/54.5, 68.2/98.1, 38.8/78.6), obtained under a 4:1 split and a 50-epoch schedule, so "the same model and parameter setting are applied for all comparisons" (Sec. 5.4) does not describe Table 1. Federated averaging of the same model beats that centralized row by 6.7 points<!--calc-->; pooled training of the same model on the same data has no client drift to overcome, so this gap reflects split or schedule, not federation<!--calc-->. The concurrent same-group paper still lists 24.5% as the previous best on this set [[4]](#ref-4). The leave-one-cuer-out test predates the later result described as "the first such result in the literature" [[5]](#ref-5). Verdict: standard; the split is stated more fully than in the one prior, but the missing centralized control undoes the headline comparison.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Recorded cuers | Recorded cuers | – | standard |
| M02 Training-only supervision | Sentence-level labels; server text model on training transcripts | Sentence-level labels | – | standard |
| M03 Training and adaptation | Federated training, one client per cuer, two-way distillation with a server text model | Pooled training at one site (9) | – | ahead |
| M04 Use-time action | Mandarin, four cuers; held-out cuer | Mandarin multi-cuer set of the same group | – | standard |
| M05 Sensors | RGB video | RGB video | – | standard |
| M06 Processing and decoding | Codebook cross-attention fusion (earlier same-group model) | Earlier same-group model | – | standard |
| M07 Lexicon and LM | None at decoding | None | – | standard |
| M08 Output | Phoneme sequence | Phoneme sequence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Corpus transcriptions | Corpus transcriptions | – | standard |
| M12 Evaluation | Sentence-disjoint 80/20 per cuer; leave-one-cuer-out; centralized rows equal to another paper's published values | 4:1 sentence split, overlap not stated (1) | 28.63% PER, held-out cuer [[5]](#ref-5) | standard |
| M13 Device and cost | Not reported | Not reported | – | not reported |

## Where the claims outrun the evidence

- "Without sharing private information" (Abstract): the server holds the training sentences and "collects the rest 20% data from each client as the global test set" (Sec. 5.1); no leakage test, traffic or client cost is reported.
- "achieving 9.7% performance improvement for character error rate" (Abstract) is an absolute difference (40% relative<!--calc-->) against a Table 1 row from another protocol; the matched gain over federated averaging is 3.0 points.
- Algorithm 1 has clients upload text-model parameters; Sec. 4.3 says visual-model gradients.
- Only training and test sets are defined (Sec. 5.1), yet loss weights and local epochs are compared on the test set (Tables 2-4).

## What the field needs next

- M12: train the same model centrally on the same per-cuer split, with repeated runs, to separate the cost of federation from the split.
- M13: measure what uploaded updates reveal about a cuer's face and hands, report traffic per round, and keep test videos on the clients.
- M03: federated training tested on unseen sentences and unseen cuers together, with more than four cuers.

## Questions for the authors

- Were the centralized rows of Table 1 retrained on your split or taken from the earlier paper?
- How many communication rounds and runs underlie Tables 2-5?
- Which data selected the loss weights and the local-epoch count?

## Appendix: literature search

**M03 / cued-speech-federated-training.** Inclusion rule: automatic cued speech recognisers (hand cues, lips or both, from video to phonemes, syllables, characters or words) first public before 2023-02, classified by where training happens: one model trained on data pooled at one site, or federated training with one client per data owner and only parameters or gradients exchanged; cue synthesis, perception and neuroimaging studies, segmentation without recognition and system definitions excluded; versions count once; first public within six months of 2023-08 is concurrent. Every work in the collection whose main text matches federated or decentralised was also decided. Counts: slot-filled 1,526 unique studies; keyword matches 44 unique studies on cued speech (main text) plus 152 further entries matching cued speech, federated or decentralised; 214 candidates, each with an include or exclude decision. Usual design (confirmed): pooled training 9 of 9 prior systems; federated 0 of 9; concurrent [[4]](#ref-4) and two others, and five later systems, all pooled. Of the 214 decided candidates, none besides this paper trains a decoder across clients: the federated matches are outlook statements, references or venue names; one concurrent review recommends federated storage without an experiment. Target references without source text, excluded from the count: Heracleous et al. 2010 and 2012, Liu et al. 2018 and 2019, Papadimitriou and Potamianos 2021. Read: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5). Known-item recall 1.0 (6 of 6 cited recognisers found); recall sample 30 of 30 checked, none federated.

**M12 / cued-speech-mandarin-split-protocol.** Inclusion rule (topic table): systems evaluated on the Mandarin four-cuer corpus (1,000 sentences, 4,000 videos), classified by whether the split keeps sentences disjoint and whether a held-out-cuer test is reported; population as above with the table's own date bounds. Counts: slot-filled 6,960 unique studies; keyword matches 44 unique studies (main text). At this paper's date: 1 prior system on the corpus [[2]](#ref-2), sentence-disjoint split not stated, no held-out-cuer test; concurrent [[4]](#ref-4), 4:1 without repeated sentences; later [[5]](#ref-5), folds over videos and a held-out-cuer split. Read: [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5).

## References

Numbered by first citation. BibTeX in the same order and keys: [cuing-without-sharing-a-federated-cued-speech-recognition-framework-via-mutual-knowledge-distillatio.bib](cuing-without-sharing-a-federated-cued-speech-recognition-framework-via-mutual-knowledge-distillatio.bib).

1. <a id="ref-1"></a>Zhang, Y., Liu, L., Liu, L. “Cuing Without Sharing: A Federated Cued Speech Recognition Framework via Mutual Knowledge Distillation.” *Proceedings of the 31st ACM International Conference on Multimedia (MM '23)*, 2023, 8781-8789. doi:[10.1145/3581783.3612134](https://doi.org/10.1145/3581783.3612134). arXiv:[2308.03432](https://arxiv.org/abs/2308.03432). [wiki: arxiv-2308.03432](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.03432/article.md)
2. <a id="ref-2"></a>Liu, L., Liu, L. “Cross-Modal Mutual Learning for Cued Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2023)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10095271](https://doi.org/10.1109/ICASSP49357.2023.10095271). arXiv:[2212.01083](https://arxiv.org/abs/2212.01083). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/cross-modal-mutual-learning-for-cued-speech-recognition) [wiki: arxiv-2212.01083-cmlcsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.01083-cmlcsr/article.md)
3. <a id="ref-3"></a>Wang, J., Tang, Z., Li, X., Yu, M., Fang, Q., Liu, L. “Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition.” *Interspeech 2021*, 2021, 2986-2990. doi:[10.21437/Interspeech.2021-432](https://doi.org/10.21437/Interspeech.2021-432). arXiv:[2106.13686](https://arxiv.org/abs/2106.13686). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/cross-modal-knowledge-distillation-method-for-automatic-cued-speech-recognition) [wiki: arxiv-2106.13686-cmkdcs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.13686-cmkdcs/article.md)
4. <a id="ref-4"></a>Liu, L., Liu, L., Li, H. “Computation and Parameter Efficient Multi-Modal Fusion Transformer for Cued Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2024, 32, 1559-1572. doi:[10.1109/TASLP.2024.3363446](https://doi.org/10.1109/TASLP.2024.3363446). arXiv:[2401.17604](https://arxiv.org/abs/2401.17604). [concurrent] [wiki: arxiv-2401.17604](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.17604/article.md)
5. <a id="ref-5"></a>Papadimitriou, K., Potamianos, G. “A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition.” *Interspeech 2025*, 2025, 4543-4547. doi:[10.21437/Interspeech.2025-2195](https://doi.org/10.21437/Interspeech.2025-2195). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition) [wiki: isca-papadimitriou25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-papadimitriou25_interspeech/article.md)
