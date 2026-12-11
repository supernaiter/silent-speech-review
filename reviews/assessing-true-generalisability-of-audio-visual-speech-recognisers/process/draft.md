# Assessing True Generalisability of Audio-Visual Speech Recognisers

Lin, Z., Petridis, S., Pantic, M., Harte, N. · Interspeech 2026 · 2026 · [doi:10.21437/Interspeech.2026-2583](https://doi.org/10.21437/Interspeech.2026-2583) · [arXiv:2606.07259](https://arxiv.org/abs/2606.07259)

## Verdict

At first public (June 2026) this was the first audio-visual test set matched to the LRS3 test distribution (Appendix): the best released recogniser, Auto-AVSR, went from 0.95% WER on LRS3 to 14.0 ± 0.3% [[1]](#ref-1), against 19.1% to 38.6% visual-only on the closest prior, WildVSR [[2]](#ref-2), and no other system has been reported on the set since (Appendix). The changed component is the evaluation (M12), and it is ahead: none of the 6 earlier out-of-domain tests of trained lip-reading or audio-visual recognisers (Appendix) matched a test set to a benchmark distribution or redrew it. The claim that LRS3 WER overstates generalisation holds; the diagnosis of adaptive overfitting does not, because matching seven attributes leaves source, reference labeller and segmentation different, as §9.3 concedes and the Conclusion ignores. Duration is named the primary driver (§9.2), yet with duration matched every model sits at 14.0-23.5% (Table 1), so the leave-one-out shows what long clips do in the new pool, not what caused the drop. Auto-AVSR's top rank, stability and visual gain are confounded with AVSpeech training data that shares video IDs with the test pool; no overlap check is reported. The audio-only advantage holds for 3 of 5 models and extends the authors' own earlier finding that recognisers underuse video [[3]](#ref-3).

## Against the field, component by component

### M12 Evaluation: unseen test set matched to the benchmark distribution

**Usual approach:** before June 2026, 4 of the 6 earlier out-of-domain tests of trained lip-reading or audio-visual recognisers (Appendix) report visual-only WER on WildVSR [[2]](#ref-2), built by repeating the LRS3 curation; 2 test audio-visual models, under Lombard speech [[4]](#ref-4) and on cocktail-party video [[5]](#ref-5). The paper instead draws, five times, a MultiVSR subset whose seven attributes match the LRS3 test set, and frees one attribute at a time.

**State of the art:** the only result on an LRS3-matched audio-visual set (2026) is this paper's Auto-AVSR at 14.0 ± 0.3%, 13.05 points and 14.7 times above its LRS3 WER<!--calc-->; WildVSR's visual-only gap for the same checkpoint was 19.5 points but 2.0 times<!--calc-->.

Repeating the LRS3 pipeline gave WildVSR 5.3 times the duration and 3 times the vocabulary of the LRS3 test set (4.8 h against 0.9 h; 6,040 against 1,997 words [[2]](#ref-2))<!--calc-->, and its authors concede that the distribution gap remains the main explanation [[2]](#ref-2). Matching measured attributes, with audio, is the step that design lacked. The cocktail-party study scored released LRS2/LRS3 checkpoints zero-shot in all three input modes [[5]](#ref-5), but on a deliberately harder condition, so it measures robustness, not benchmark fitting. The five draws spread by 0.3 to 1.0 points (Table 1), below every rank gap the paper interprets, and the 10x set keeps the ranking (Table 2). Verdict: ahead, by design, repeated over five draws and five models.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Checkpoints' voiced training corpora | Voiced speech | – | standard |
| M02 Training-only supervision | Checkpoints' text and pseudo-labels | Text labels | – | standard |
| M03 Training and adaptation | Five released checkpoints, no adaptation | Supervised or self-supervised training | – | standard |
| M04 Use-time action | Voiced speech | Produced speech | – | standard |
| M05 Sensors | Face video and microphone | Camera and microphone | – | standard |
| M06 Processing and decoding | Five released decoders | Released decoders | – | standard |
| M07 Lexicon and LM | Decoder LMs inside checkpoints | Decoder LM | – | standard |
| M08 Output | Word transcript | Word transcript | – | standard |
| M09 Confirmation | None | Offline study | – | not applicable |
| M10 Correction | None | Offline study | – | not applicable |
| M11 Reference construction | WhisperX transcripts, 1-h check | Human-annotated test transcripts | [[6]](#ref-6) [concurrent]: human-annotated transcripts | standard |
| M12 Evaluation | LRS3-matched unseen AV set, 5 draws, leave-one-factor-out | Visual-only WER on WildVSR (4) | [[1]](#ref-1): Auto-AVSR 14.0% AV WER on MV2LRS3 | ahead |
| M13 Device and cost | None | Hardware or cost | – | not applicable |

## Where the claims outrun the evidence

- "Current AVSR models fail to generalise as robustly as image classifiers and VSR models" (§9.1) rests on a slope of 10.4 fitted over an LRS3 range of 0.73 points<!--calc--> against WildVSR's 1.31 over visual-only WERs tens of points wide [[2]](#ref-2). In absolute points the audio-visual drop is the smaller one; the authors blame saturation (§9.1), which makes the slope a property of the scale.
- The Conclusion calls the drop "adaptive overfitting"; §9.3 concedes unobserved confounders (accent, speaking style, occlusion). References are WhisperX output checked on one hour at 2.3% WER (§2.1), about three times the best LRS3 WER of 0.77%<!--calc-->, cut at transcript punctuation. Even words shared with the LRS3 test vocabulary rise from 0.8% to 8.5% IWER for Auto-AVSR (Table 5): a shift in signal or reference, not lexicon.
- "Duration is the primary driver" (§9.2): freeing duration admits 20 s clips and lowers WER (Table 3), but the lowest value, 9.9%, still exceeds every LRS3 WER<!--calc-->; Llama-AVSR's 32-token cap (§5.1) confounds its column.
- Auto-AVSR "proves to be the most stable and reliable model" (§5.1) and "gains advantage from using the visual modality" (§7): MultiVSR reuses AVSpeech's video IDs (§2.1), on which Auto-AVSR trained with Whisper pseudo-labels (§3), and the references are Whisper output too. The authors flag domain familiarity for the ranking (§4.1) yet draw the stability conclusion without an overlap audit.
- "This is not observed on LRS3" (§7): Whisper-Flamingo is better audio-only there too, 0.85% against 0.86% (Table 6). "Almost all" (§9.4) means three models; USR's 0.5-point gap<!--calc--> is near its draw spread, AV-HuBERT ties and Auto-AVSR gains 2.4 points with video<!--calc-->.
- Balance is checked by eye (§2.3); no balance statistic is given.

## What the field needs next

- M12: the same matching on TED talks outside LRS3; WER near LRS3 values would make the MultiVSR gap a source shift, not benchmark fitting.
- M12: an overlap audit of MultiVSR validation videos against AVSpeech, with Auto-AVSR re-scored on the clean part.
- M11: human-checked references for the whole set, as in the [concurrent] conversational benchmark [[6]](#ref-6).
- M06: audio-only and audio-visual results from one checkpoint per model, with stated decoding limits.

## Questions for the authors

- Were the LRS3 WERs in Table 1 re-run or copied from the source papers?
- How many utterances do the five draws share?
- Which decoding settings did each model use, and how were hypotheses and references normalized?

## Appendix: literature search

- M12 cross-corpus-avsr-generalization (topic table). Inclusion rule for this review: studies that score a trained visual-only or audio-visual sentence recognizer on a corpus or recording condition outside its training domain and report WER; unseen speakers within one corpus, synthetic noise on in-domain data, language or modality transfer, word-level classification, synthesis models, reviews and work that only cites such tests are excluded; versions count once; prior means first public before 2025-12, [concurrent] 2025-12 to 2026-12. Topic table: slot-filled 6,960 unique studies; keyword matches 75 unique studies. Candidates for this review: 464 records, 325 unique studies (topic-table keyword population plus a whole-collection keyword population), each with an include or exclude decision; 6 prior unique studies included. Design labels among the 6: visual-only WER on WildVSR 4 [[2]](#ref-2); audio-visual WER outside the training condition 2 [[4]](#ref-4) [[5]](#ref-5); audio-only, visual-only and audio-visual WER on one out-of-domain set 1 [[5]](#ref-5); unseen set built by repeating a benchmark curation 1; test set matched to a benchmark test distribution on measured attributes 0; repeated draws of the out-of-domain set 0; factor-wise leave-one-out matching 0. Whole-collection keyword search for matched or replicated test sets: 3 unique studies, none prior (this paper, the first author's doctoral-consortium summary of it, and a duration-matched EEG test). Papers read at the passages holding the cited values: [[2]](#ref-2), [[5]](#ref-5), [[3]](#ref-3), [[4]](#ref-4), [[6]](#ref-6). Known-item recall 0.57 (7 known items); earlier topic-table value 0.5.

## References

Numbered by first citation. BibTeX in the same order and keys: [assessing-true-generalisability-of-audio-visual-speech-recognisers.bib](assessing-true-generalisability-of-audio-visual-speech-recognisers.bib).

1. <a id="ref-1"></a>Lin, Z., Petridis, S., Pantic, M., Harte, N. “Assessing True Generalisability of Audio-Visual Speech Recognisers.” *Interspeech 2026*, 2026. doi:[10.21437/Interspeech.2026-2583](https://doi.org/10.21437/Interspeech.2026-2583). arXiv:[2606.07259](https://arxiv.org/abs/2606.07259). Target. Read as arXiv v2; v1 gives the same table values. [wiki: arxiv-2606-07259-genvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606-07259-genvsr/article.md) [wiki: arxiv-2606.07259](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.07259/article.md) [wiki: arxiv-2606.07259-mv2lrs3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.07259-mv2lrs3/article.md) [wiki: isca-lin26m_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lin26m_interspeech/article.md)
2. <a id="ref-2"></a>Djilali, Y. A. D., Narayan, S., Le Bihan, E., Boussaid, H., Almazrouei, E., Debbah, M. “Do VSR Models Generalize Beyond LRS3?.” *arXiv preprint*, 2023. doi:[10.48550/arXiv.2311.14063](https://doi.org/10.48550/arXiv.2311.14063). arXiv:[2311.14063](https://arxiv.org/abs/2311.14063). Prior; deciding prior for M12. [wiki: arxiv-2311.14063](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.14063/article.md)
3. <a id="ref-3"></a>Lin, Z., Harte, N. “Uncovering the Visual Contribution in Audio-Visual Speech Recognition.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2412.17129](https://doi.org/10.48550/arXiv.2412.17129). arXiv:[2412.17129](https://arxiv.org/abs/2412.17129). Prior; same group; visual contribution in audio-visual recognisers. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/uncovering-the-visual-contribution-in-audio-visual-speech-recognition) [wiki: arxiv-2412.17129](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17129/article.md)
4. <a id="ref-4"></a>Ma, P., Petridis, S., Pantic, M. “Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition.” *arXiv preprint*, 2019. doi:[10.48550/arXiv.1906.02112](https://doi.org/10.48550/arXiv.1906.02112). arXiv:[1906.02112](https://arxiv.org/abs/1906.02112). Prior; audio-visual test under a speaking-style mismatch (M12). [wiki: arxiv-1906.02112](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1906.02112/article.md)
5. <a id="ref-5"></a>Nguyen, T., Pham, N. Q., Waibel, A. “Cocktail-Party Audio-Visual Speech Recognition.” *Interspeech 2025*, 2025. doi:[10.21437/Interspeech.2025-676](https://doi.org/10.21437/Interspeech.2025-676). arXiv:[2506.02178](https://arxiv.org/abs/2506.02178). Prior; deciding prior for M12 (zero-shot audio-visual test of released checkpoints). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/cocktail-party-audio-visual-speech-recognition) [wiki: arxiv-2506.02178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02178/article.md) [wiki: isca-nguyen25b-cocktail](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nguyen25b-cocktail/article.md) [wiki: isca-nguyen25b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nguyen25b_interspeech/article.md)
6. <a id="ref-6"></a>Kwak, D., Choi, J., Lee, S., Chung, J. S. “LRS-VoxMM: A benchmark for in-the-wild audio-visual speech recognition.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2604.27866](https://doi.org/10.48550/arXiv.2604.27866). arXiv:[2604.27866](https://arxiv.org/abs/2604.27866). Concurrent; human-annotated conversational test set (M11, M12). [concurrent] [wiki: arxiv-2604-27866-lrsvoxmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604-27866-lrsvoxmm/article.md) [wiki: arxiv-2604.27866](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.27866/article.md) [wiki: arxiv-2604.27866-lrsvoxmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.27866-lrsvoxmm/article.md)
