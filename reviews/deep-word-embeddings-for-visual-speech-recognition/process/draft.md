# Deep word embeddings for visual speech recognition

Themos Stafylakis, Georgios Tzimiropoulos. ICASSP 2018, pp. 4974-4978 (arXiv October 2017). [doi:10.1109/ICASSP.2018.8461347](https://doi.org/10.1109/ICASSP.2018.8461347) · [arXiv:1710.11201](https://arxiv.org/abs/1710.11201)

## Verdict

At first public (October 2017) the headline 11.92% top-1 error on LRW [[1]](#ref-1) (88.08% accuracy) was a new best, but only with test-time word boundaries that no earlier LRW system used; without them the gain over the best prior, ResNet-LSTM at 17.03% [[2]](#ref-2), is 1.36 points (15.67%), and today SyncVSR reaches 95.0% with and 93.2% without boundaries [[3]](#ref-3)<!--calc-->. Two components are ahead: the boundary indicator (M07), absent from all 3 earlier LRW decoders (Appendix), which carries 3.75 of the claimed 5.11 points, and low-shot enrolment (M03), the first lip-video test of words outside the training vocabulary identified from a few examples (Appendix)<!--calc-->. The back end (M06) is standard: its no-boundary gain mixes five simultaneous changes, ablated only on 350 words. The main overreach is the abstract's "beyond state-of-the-art" 11.92%, which sets oracle boundaries against systems given none. The low-shot result holds as feasibility, but PLDA meets no simpler scoring baseline, the held-out words are unspecified, and the network that saw them stays 5.4 to 9.5 points better (Table 4)<!--calc-->.

## Against the field, component by component

### M07 Auxiliary input: word-boundary indicator

**Usual approach:** none of the 3 earlier LRW decoders gives the recognizer boundary information (Appendix): the VGG-M baseline [[4]](#ref-4), WAS [[5]](#ref-5) and ResNet-LSTM, which works "without using information about word boundaries during training or testing" [[2]](#ref-2). The paper concatenates a binary in/out flag to every frame feature (Sec. 2.1.2).

**State of the art:** SyncVSR ([later], 2024) gains 1.8 points from the same indicator (93.2% to 95.0%, mean of three runs) [[3]](#ref-3), against 3.75 points here (15.67% to 11.92% error, Table 3)<!--calc-->.

The matched rows support the gain: same data, labels and back end, boundaries on or off (N5 against N6, Tables 2 and 3). Flagging rather than cutting frames is argued, not tested (Sec. 2.1.2). Later work by the same group shows why flagging helps: out-of-boundary frames alone give 88.86% misclassification against 99.80% for chance [[6]](#ref-6), so context carries word identity. Verdict: ahead by design and by matched result; but the indicator is oracle information continuous lip reading lacks, so its 3.75 points belong to the protocol, not the recognizer (Table 3).

### M03 Training and adaptation: low-shot enrolment of unseen words

**Usual approach:** none of the 11 earlier camera-modality texts matching low-shot or out-of-vocabulary terms enrolls words from examples (Appendix). The closest prior, Vid2speech, held two GRID digits out of training and had listeners identify them from reconstructed audio: 51.6% against 93.4% when trained and 10.0% chance, one speaker [[7]](#ref-7).

**State of the art:** no later result on the same 150 held-out words; one-shot lipreading for one patient (2021) reaches 83.2% top-5 against 62.6% for comparable methods [[8]](#ref-8), a different measure.

From one example per word, top-1 error over 150 unseen words is 43.8% against 99.33% for chance; from 16 it is 17.3%, and word-matching EER falls from 6.11% to 3.03% (Table 4)<!--calc-->. Verdict: ahead as a first demonstration (Appendix), across five enrolment sizes and two tasks, on one dataset with no repeated runs.

### M06 Processing: pooled BiLSTM embedding

**Usual approach:** 2 of the 3 earlier LRW decoders put a recurrent back end after a CNN (Appendix); ResNet-LSTM already had 3D convolution, a ResNet and concatenated BiLSTM stacks, with a softmax at every time step [[2]](#ref-2). New here: average pooling into one 512-dimensional embedding, dropout, batch normalization, ResNet-18 and Adam.

**State of the art:** 93.2% without boundaries (2024) [[3]](#ref-3), against 84.33% here<!--calc-->.

On 350 words, pooling beats the last time step by 0.86 points and batch normalization adds 1.38 (Table 2)<!--calc-->; neither is repeated on 500 words. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | BBC TV speech (LRW) | Benchmark broadcast speech | – | standard |
| M02 Training-only supervision | Word labels, cross-entropy | Word-class labels | – | standard |
| M03 Training and adaptation | PLDA on embeddings; 1-16 examples per unseen word | No enrolment of unseen words before the target (Appendix) | No result on the same held-out words; one-shot, one patient, 83.2% top-5 [[8]](#ref-8) | ahead |
| M04 Use-time action | Pre-cut 1.16 s word clips | Pre-cut word clips | – | standard |
| M05 Sensors | Grayscale mouth crops | Mouth crops | – | standard |
| M06 Processing and decoding | 3D conv, ResNet-18, BiLSTM pooled into one embedding | CNN front end with recurrent back end, 2 of 3 earlier LRW decoders (2) | 93.2% without boundaries, audio-token targets [[3]](#ref-3) | standard |
| M07 Lexicon and LM | Binary in/out boundary indicator per frame | No boundary input, 3 of 3 earlier LRW decoders (3) | 95.0% with, 93.2% without boundaries [[3]](#ref-3) | ahead |
| M08 Output | 500-word argmax; PLDA likelihood for new words | Closed-set word class | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | LRW labels and boundaries | Benchmark labels | – | standard |
| M12 Evaluation | Top-1/top-5 error, EER; one run each | Top-1 on LRW test | – | standard |
| M13 Device and cost | Parameter count only | Not addressed | – | not applicable |

## Where the claims outrun the evidence

- Sec. 3.1.3 claims "an absolute improvement equal to 5.11%" over ResNet-LSTM, which used no boundaries; 3.75 of those points are the indicator (Table 3)<!--calc-->. The authors give the matched 1.36 points themselves.
- The Abstract says the embeddings suppress "speaker, pose and illumination" variability; Sec. 3 reports no split that tests it.
- LRW holds 23 singular-plural noun pairs [[2]](#ref-2), and the paper does not say how the 150 held-out words were chosen (Secs. 3, 3.2). We infer that a held-out word whose inflection is among the 350 training words would inflate the low-shot result.
- No cosine or nearest-neighbour scoring of the same embeddings is reported (Sec. 3.2), so what PLDA adds is unknown.

## What the field needs next

- M07: report LRW with and without boundaries side by side, and count only the no-boundary figure as lip reading.
- M03: a published held-out-word split of LRW without inflection pairs, with cosine, nearest-neighbour and PLDA scoring.
- M06: the pooling and normalization ablation on 500 words without boundaries, with repeated runs.

## Questions for the authors

- How were the 150 held-out words chosen, and do any share a stem with training words?
- Why was PLDA fitted on LRW test-set instances of the 350 training words?
- How much of the 1.36-point gain remains when ResNet-LSTM is retrained with Adam?

## Appendix: literature search

- M07 lrw-word-boundary-input. Inclusion rule: English LRW 500-word word-recognition decoders, visual-only or audio-visual, merged by real title, plus every work the target cites, re-dated to this target (prior before 2017-04; [concurrent] 2017-04 to 2018-04); each classified by how word boundaries enter the recognizer at test. Counts: 119 unique studies slot-filled, 155 unique studies keyword matches (main text); 3 prior decoders included (Chung and Zisserman 2016, Chung et al. 2017, Stafylakis and Tzimiropoulos 2017), 3 of 3 with no boundary input (confirmed), 0 with frame removal or an indicator; frame removal first appears in [concurrent] work (February 2018). Read in full: [[2]](#ref-2), [[5]](#ref-5), [[3]](#ref-3), the target. Known-item recall 1.0 (3 of 3 LRW decoders cited by the target).
- M06 word-lipreading-temporal-backend. Inclusion rule: the same LRW population, classified by how the back end turns frame features into one word decision. Counts: 7,345 unique studies slot-filled, 156 keyword matches; prior 3: recurrent back end 2 (confirmed), whole-clip CNN 1, per-time-step loss 1, attention decoder 1, pooled clip embedding 0. Read in full: [[2]](#ref-2), [[3]](#ref-3). Known-item recall 1.0 (3 of 3).
- M03 few-shot-user-vocabulary-enrollment. Inclusion rule: non-acoustic speech decoders that recognize training-unseen words from a few enrolled examples; topic table (1,526 unique studies slot-filled, 30 keyword matches, all first public after 2018-04 except one 2002 fusion study, excluded) plus a search for the terms (low-shot, few-shot, one-shot, zero-shot, unseen words, out-of-vocabulary, query by example, PLDA, same-different, word embedding; main text) over 967 camera-modality texts first public up to 2018 or undated: 88 matches, 11 earlier than the target, each checked at the matching passage, 0 with the same design (confirmed). Read in full: [[7]](#ref-7), [[8]](#ref-8). Known-item recall 1.0 (2 of 2 later one-shot lipreading studies).

## References

Numbered by first citation. BibTeX in the same order and keys: [deep-word-embeddings-for-visual-speech-recognition.bib](deep-word-embeddings-for-visual-speech-recognition.bib).

1. <a id="ref-1"></a>Stafylakis, T., Tzimiropoulos, G. “Deep Word Embeddings for Visual Speech Recognition.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2018)*, 2018, 4974-4978. doi:[10.1109/ICASSP.2018.8461347](https://doi.org/10.1109/ICASSP.2018.8461347). arXiv:[1710.11201](https://arxiv.org/abs/1710.11201). Target. [wiki: arxiv-1710.11201](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.11201/article.md)
2. <a id="ref-2"></a>Stafylakis, T., Tzimiropoulos, G. “Combining Residual Networks with LSTMs for Lipreading.” *Proc. Interspeech 2017*, 2017, 3652-3656. doi:[10.21437/Interspeech.2017-85](https://doi.org/10.21437/Interspeech.2017-85). arXiv:[1703.04105](https://arxiv.org/abs/1703.04105). Prior, same authors; best earlier LRW result. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/combining-residual-networks-with-lstms-for-lipreading) [wiki: isca-stafylakis17-resnetlstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17-resnetlstm/article.md) [wiki: isca-stafylakis17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17_lipread/article.md) [wiki: isca-stafylakis17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17_interspeech/article.md) [wiki: arxiv-1703.04105](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1703.04105/article.md)
3. <a id="ref-3"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Proc. Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). State of the art for visual-only LRW. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md)
4. <a id="ref-4"></a>Chung, J. S., Zisserman, A. “Lip Reading in the Wild.” *Asian Conference on Computer Vision (ACCV)*, 2016. doi:[10.1007/978-3-319-54184-6_6](https://doi.org/10.1007/978-3-319-54184-6_6). Prior; LRW benchmark. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-in-the-wild) [wiki: w2594690981-lrw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2594690981-lrw/article.md)
5. <a id="ref-5"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md) [wiki: cvf-chung17-lipreadwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-chung17-lipreadwild/article.md)
6. <a id="ref-6"></a>Stafylakis, T., Khan, M. H., Tzimiropoulos, G. “Pushing the boundaries of audiovisual word recognition using Residual Networks and LSTMs.” *Computer Vision and Image Understanding*, 2018, 176-177, 22-32. doi:[10.1016/j.cviu.2018.10.003](https://doi.org/10.1016/j.cviu.2018.10.003). arXiv:[1811.01194](https://arxiv.org/abs/1811.01194). Later, same group. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/pushing-the-boundaries-of-audiovisual-word-recognition-using-residual-networks-and-lstms) [wiki: arxiv-1811.01194](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1811.01194/article.md)
7. <a id="ref-7"></a>Ephrat, A., Peleg, S. “Vid2speech: Speech Reconstruction from Silent Video.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2017)*, 2017, 5095-5099. doi:[10.1109/ICASSP.2017.7953127](https://doi.org/10.1109/ICASSP.2017.7953127). arXiv:[1701.00495](https://arxiv.org/abs/1701.00495). Prior; held-out digits reconstructed from video. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vid2speech-speech-reconstruction-from-silent-video) [wiki: arxiv-1701.00495](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1701.00495/article.md)
8. <a id="ref-8"></a>Sen, B., Agarwal, A., Mukhopadhyay, R., Namboodiri, V., Jawahar, C. V. “Personalized One-Shot Lipreading for an ALS Patient.” *British Machine Vision Conference (BMVC)*, 2021. arXiv:[2111.01740](https://arxiv.org/abs/2111.01740). Later; one-shot lipreading of new words for one patient. [later] [wiki: arxiv-2111.01740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2111.01740/article.md)
