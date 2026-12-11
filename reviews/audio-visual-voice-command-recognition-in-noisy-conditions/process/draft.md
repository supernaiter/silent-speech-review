# Audio-visual voice command recognition in noisy conditions

Josef Chaloupka, Jan Nouza, Jindrich Zdansky. AVSP 2008 (International Conference on Auditory-Visual Speech Processing), 2008, pp. 25-30. [ISCA Archive](https://www.isca-archive.org/avsp_2008/chaloupka08_avsp.html)

## Verdict

There is no shared measure to rank this paper on: its headline, 67% audio-visual against 5% audio-only accuracy on 20 Czech commands at -4 dB segmental SNR in white or babble noise [[1]](#ref-1), comes from the authors' own set, used by no other work, and the closest earlier design, a ten-command recognizer with weights chosen per NOISEX noise type and SNR, already beat both single streams in nearly all conditions [[2]](#ref-2). The one changed component, two-stream HMM weights stored per segmental SNR (M06), is standard: 19 of 39 earlier audio-visual recognizers made stream weights depend on the noise (Appendix). Evaluation is behind the best comparable work (M12): the weights were picked for the best recognition rate on "the test part" of the database (§6), whereas 5 earlier recognizers chose them on separate data [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5). Even so, fused accuracy falls below the paper's own 79% lip-only models from 11 dB down in white noise and from 4 dB down in babble (Table 1), which the authors report without resolving (§7). What stands is that a webcam lip stream rescues a 20-word command set in strong noise; the size of the gain holds only as an upper bound.

## Against the field, component by component

### M06 Fusion: stream weights stored per segmental SNR

**Usual approach:** Of 39 earlier audio-visual recognizers (Appendix), 27 weight the streams and 19 make the weights depend on the noise: 11 keep one weight per known SNR, as here, and 8 estimate it from stream reliability at test time; Miyajima et al. already estimated one weight per SNR and assumed the SNR is measured at test time [[4]](#ref-4). The paper differs only in keeping separately trained models per SNR, picked by an SNR estimate (§7).

**State of the art:** No later work reports on this command set. For the design, learned fusion beat oracle stream weighting in 2022: on LRS2 under additive noise, 16.09% average WER against 17.10% for oracle dynamic weights and 27.83% audio-only [[6]](#ref-6), a large-vocabulary task whose numbers do not transfer.

The closest prior, Gurbuz et al. [[2]](#ref-2), recognized ten device commands under eight NOISEX noises with a weight per noise type and level, applied to other noise segments, and its fusion exceeded "either individual subsystem" in nearly all cases. The target does not cite it (reference list). Against that yardstick the fusion here is weak: white noise gives 76% at 11 dB and 67% from 8 dB down, where the chosen audio weight is 0; babble gives 78% at 4 dB and 67% from 0 dB down (Table 1), all below the 79% visual-only models (§6), so switching to those models would gain 12 points<!--calc-->. The authors state the gap; retraining with audio weight 0 reached at most 69% (§7), pointing to the two-stream training rather than the weights. Verdict: standard.

### M12 Evaluation: where the stream weights were chosen

**Usual approach:** Of 27 earlier stream-weighted recognizers (Appendix), 5 chose the weights on data apart from the test: a development set [[3]](#ref-3), noisy training data [[4]](#ref-4), a held-out set [[5]](#ref-5), other noise segments [[2]](#ref-2); 3 tuned them on the test set, one calling the result "an upper-limit on performance" [[7]](#ref-7); 19 do not say in the passages matched.

**State of the art:** Since 2022 oracle weighting is a ceiling that learned fusion passes [[6]](#ref-6).

Section 6 contradicts itself: one sentence assigns 5 speakers to "finding of the weights", the next adds noise to "the test part" and picks the weights per SNR by "the best recognition rate", sweeping two exponents from 0 to 3 in steps of 0.1. Read as written, every audio-visual cell of Table 1 is the best of 961 weight pairs on the scored data<!--calc-->. The test size is not stated: with one utterance per word and speaker it holds 100 tokens, and the 2 to 4 point gains at 20 dB (Table 1) are 2 to 4 utterances<!--calc-->. This undoes the measured size of the visual benefit, the paper's first stated aim (Abstract). Five earlier works meet the condition; the best comparable, Gurbuz et al., validated its weights on unseen noise. Verdict: behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Own Czech set: 35 speakers x 20 commands, web camera; 25 speakers train the models | Own small audio-visual corpus | – | standard |
| M02 Training-only supervision | Whole-word labels | Word or phone labels | – | standard |
| M03 Training and adaptation | Whole-word two-stream HMMs, 14 states, 1 mixture (HTK) | HMM recognizers | – | standard |
| M04 Use-time action | Voiced commands; six NOISEX noises added at 21 to -4 dB segmental SNR, three reported | Clean recordings with additive noise | – | standard |
| M05 Sensors | Web camera, 30 fps, 640 x 460; 8 kHz microphone | Frontal camera and microphone | – | standard |
| M06 Processing and decoding | Two-stream HMM weights stored per segmental SNR and noise type; model bank selected by an SNR estimate | Noise-dependent stream weights (19) | – | standard |
| M07 Lexicon and LM | Isolated words, no language model | – | – | not applicable |
| M08 Output | One of 20 commands, toggling a device | Word class | – | standard |
| M09 Confirmation | None (offline evaluation) | – | – | not applicable |
| M10 Correction | None (offline evaluation) | – | – | not applicable |
| M11 Reference construction | Prompted command words | Prompted transcripts | – | standard |
| M12 Evaluation | Weights picked for the best rate on the test part; 5 test speakers; token count not stated | Weights chosen on separate data (5) | – | behind |
| M13 Device and cost | Feature extraction 1.5 s per second of speech on a 3.4 GHz PC | – | – | not reported |

## Where the claims outrun the evidence

- Real-time use. Feature extraction alone takes about 1.5 s per second of speech, from which the authors conclude the recognizer works "in real conditions" (§7); that is slower than real time before decoding.
- Noise-specific weights. Table 1 tunes weights separately for white, babble and car noise, but the deployed module uses the babble weights for all noise (§7), so the white and car columns do not describe it.

## What the field needs next

- M12: fix the weights on the 5 weight-finding speakers, score the other 5, and give token counts with binomial intervals.
- M06: compare the per-SNR model bank with one model whose weight is estimated per utterance from stream reliability, and require fused accuracy to reach the better single stream at every SNR [[2]](#ref-2).
- M04: record the commands in the household noises the use case names (television, heating) instead of adding NOISEX noise.

## Questions for the authors

- Were the Table 1 weights chosen on the 5 weight-finding speakers or on the 5 test speakers?
- How many utterances per word and speaker does the test set hold?
- What does the deployed module, with babble weights, reach in white and car noise?
- Why do two-stream models with audio weight 0 stay 10 or more points below the visual-only models?

## Appendix: literature search

**M06 avsr-stream-fusion-and-weighting** (topic table, appended). Inclusion rule: audio-visual speech recognizers (camera and microphone, a recognizer scored on speech, both streams combined), dated against the target's 2008-09 (prior before 2008-03, [concurrent] 2008-03 to 2009-03); candidates are the 332 records dated up to 2009 whose title or record names lip reading, speechreading, visual, audio-visual, bimodal or multimodal speech, plus the earlier populations of this topic table; perception, synthesis, corpus-only, enhancement-only, speaker-identification and lip-only recognizers excluded; versions count once. Topic table counts: slot-filled 7,345 unique studies, pattern match 349. This review's population: 39 prior and 4 [concurrent] studies included, every candidate with an include or exclude decision. Designs, labelled from keyword matches read at the matching passage (pattern match, upper bounds, related-work mentions can count): stream-weighted fusion 27 of 39; noise-dependent weights 19 of 39 (per-SNR weight with the SNR known 11, estimated from stream reliability at test time 8). Known-item recall of the noise-dependent label: 1.0 (5 of 5 earlier studies known to adapt weights to noise). Read in full or at the deciding passage: [[2]](#ref-2), [[4]](#ref-4), [[3]](#ref-3), [[5]](#ref-5), [[7]](#ref-7); state of the art [[6]](#ref-6).

**M12 avsr-stream-weight-selection-data** (new topic). Inclusion rule: the 27 prior stream-weighted recognizers of the M06 population above, labelled by the data on which the weights were chosen (separate development, held-out or training data or other noise segments; the scored test set; not stated in the matched passages); versions count once. Counts (pattern match, unique studies): population 27; separate data 5; test set 3; not stated 19. Read: as for M06.

## References

Numbered by first citation. BibTeX in the same order and keys: [audio-visual-voice-command-recognition-in-noisy-conditions.bib](audio-visual-voice-command-recognition-in-noisy-conditions.bib).

1. <a id="ref-1"></a>Chaloupka, J., Nouza, J., Zdansky, J. “Audio-visual voice command recognition in noisy conditions.” *International Conference on Auditory-Visual Speech Processing (AVSP 2008)*, 2008, 25-30. <https://www.isca-archive.org/avsp_2008/chaloupka08_avsp.html> Target. [wiki: isca-chaloupka08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chaloupka08_avsp/article.md)
2. <a id="ref-2"></a>Gurbuz, S., Patterson, E. K., Tufekci, Z., Gowdy, J. N. “Lip-reading from parametric lip contours for audio-visual speech recognition.” *Eurospeech 2001*, 2001. doi:[10.21437/Eurospeech.2001-308](https://doi.org/10.21437/Eurospeech.2001-308). Prior; closest earlier design; not cited by the target. [wiki: isca-gurbuz01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gurbuz01_eurospeech/article.md)
3. <a id="ref-3"></a>Dupont, S., Luettin, J. “Using the multi-stream approach for continuous audio-visual speech recognition: experiments on the M2VTS database.” *ICSLP 1998*, 1998. doi:[10.21437/ICSLP.1998-276](https://doi.org/10.21437/ICSLP.1998-276). Prior; weights optimized on a development set per test condition. [wiki: isca-dupont98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-dupont98_icslp/article.md)
4. <a id="ref-4"></a>Miyajima, C., Tokuda, K., Kitamura, T. “Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights.” *ICSLP 2000*, 2000. doi:[10.21437/ICSLP.2000-446](https://doi.org/10.21437/ICSLP.2000-446). Prior; per-SNR stream weights estimated on training data. [wiki: isca-miyajima00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miyajima00_icslp/article.md)
5. <a id="ref-5"></a>Potamianos, G., Neti, C. “Audio-visual speech recognition in challenging environments.” *Eurospeech 2003*, 2003. doi:[10.21437/Eurospeech.2003-410](https://doi.org/10.21437/Eurospeech.2003-410). Prior; stream exponent on a held-out set. [wiki: isca-potamianos03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_eurospeech/article.md)
6. <a id="ref-6"></a>Yu, W., Zeiler, S., Kolossa, D. “Reliability-based large-vocabulary audio-visual speech recognition.” *Sensors*, 2022, 22(15), 5501. doi:[10.3390/s22155501](https://doi.org/10.3390/s22155501). Later; first public as arXiv 2109.04894. [later] [wiki: doi-10.3390-s22155501](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22155501/article.md)
7. <a id="ref-7"></a>Barker, J., Shao, X. “Audio-visual speech fragment decoding.” *International Conference on Auditory-Visual Speech Processing (AVSP 2007)*, 2007. <https://www.isca-archive.org/avsp_2007/barker07_avsp.html> Prior; baseline weights tuned on the test set, stated as an upper limit. [wiki: isca-barker07-avsfd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-barker07-avsfd/article.md)
