# Improvement to a NAM-captured whisper-to-speech system

Viet-Anh Tran, Gérard Bailly, Hélène Lœvenbruck, Tomoki Toda. Speech Communication 52(4):314-326, 2010 (first public as the Interspeech 2008 paper of the same title). [doi:10.1016/j.specom.2009.11.005](https://doi.org/10.1016/j.specom.2009.11.005)

## Verdict

At publication the paper gave the best F0 estimate for converting NAM-captured whisper on the only corpus with an earlier figure, 9.15% mean normalized F0 difference against 10.90% for the same group's earlier system on the same French speaker (Table 2) [[1]](#ref-1), [[2]](#ref-2), and no later study reports this measure (Appendix), so it has no comparator today. Both changed components are ahead of the seven earlier converters of unvoiced or silent speech (Appendix): a 450 ms F0 input window (M06) where earlier ones used 90 ms [[3]](#ref-3), and face motion added to whisper (M05), which none used [[4]](#ref-4), [[5]](#ref-5). The F0 gain belongs to the window, not to LDA: at equal window LDA moves the error from 9.17% to 9.15%, which the authors call not significant (Sec. 4.5.1). The visual gain is robust only for the spectrum, 5.99 dB to 5.77 dB cepstral distortion, while the voicing and F0 gains depend on a weight picked on the 40 test sentences (Tables 4 and 5). The listening test does not show what the text says: consonant identification of 36.21% against 23.84% is called significant with F = 1.23, p < 0.303 (Sec. 5.3.4).

## Against the field, component by component

### M06 Processing: F0 and voicing from unvoiced input

**Usual approach:** Of 7 earlier converters of unvoiced or silent speech to audible speech, 2 predict F0 from the input, both with a GMM over a 90 ms PCA segment: one joint F0 and voicing model [[3]](#ref-3), and the authors' own split into a voicing network and a voiced-only F0 model [[2]](#ref-2) [concurrent]; the other 5 predict no F0 or take it as input (Appendix).

**State of the art:** No later study reports F0 difference on whispered input (Appendix). The best later voicing figure (2022) is above 91% accuracy for unseen speakers, scored on the central 50% of each phoneme only [[6]](#ref-6) [later], not the target's all-frame protocol.

PCA at the 450 ms window already reaches 9.17%, and the 450 ms rows beat the 90 ms rows at all four mixture counts for both reductions (Table 2), while the mixture count moves the error within a row by at most 0.48 points<!--calc-->. The gain rests on one speaker and 70 test utterances (Sec. 4.1). The window helps F0 only: cepstral distortion rises from 6.83 dB to 7.34 dB (LDA, 16 mixtures, Table 3). Verdict ahead, by result on the same speaker and by design, since neither earlier F0-predicting converter used more than 90 ms (Appendix). The voicing network is not new here: the same 6.8% against 9.2% voicing error and the same listening statistics (F = 23.41 and 74.89) appeared four months earlier [[2]](#ref-2) [concurrent].

### M05 Sensors: face motion added to whispered input

**Usual approach:** 6 of 7 earlier converters use one sensing channel, the unvoiced acoustic signal [[3]](#ref-3) or articulatory and lip signals with no acoustic input [[4]](#ref-4); the seventh maps face and tongue motion plus measured pitch [[5]](#ref-5). None of the 7 adds face motion to an unvoiced acoustic input (Appendix). The paper adds 142 glued face beads (Sec. 5.1).

**State of the art:** The only later converter with this input is the same group's 2009 system on the same corpus: 5.99 to 5.77 dB with a GMM and 6.58 to 6.4 dB with HMMs [[7]](#ref-7) [later].

The nearest earlier design, a joint GMM of lip and audio features, enhanced noisy voiced speech [[8]](#ref-8); the [concurrent] segmental vocoder uses lips without acoustics [[9]](#ref-9). Verdict ahead as a first demonstration that face motion lowers the conversion error of whispered speech; the 2008 version, with 120 training and 25 test sentences, showed the same direction (5.69 dB to 5.56 dB, Table 3a). The gain is small and uneven: voicing error is 8.45% at weight 0.75, above the 8.05% audio-only figure (Table 4), and weight 0.25 raises cepstral distortion to 7.01 dB (Table 5). The authors call their bead capture "accurate but unpractical" (2008 version, Sec. 4).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Paired whisper and modal read sentences | Paired unvoiced and modal read speech | – | standard |
| M02 Training-only supervision | Aligned modal speech; phone and F0-class labels | Aligned modal speech | – | standard |
| M03 Training and adaptation | Speaker-dependent GMMs and voicing network | Speaker-dependent training | – | standard |
| M04 Use-time action | Whisper captured by a NAM microphone | Murmur or whisper, body-conducted | – | standard |
| M05 Sensors | NAM microphone plus 142 face beads (Japanese corpus) | One sensing channel, of 7 prior (6) | 5.77 dB, same corpus, 2009 [[7]](#ref-7) | ahead |
| M06 Processing and decoding | GMM; voicing network; F0 from 450 ms LDA segment | GMM F0 from a 90 ms segment, of 7 prior (2) | – | ahead |
| M07 Lexicon and LM | None | None in frame mapping | – | not applicable |
| M08 Output | STRAIGHT-vocoded speech; synthetic face video | Vocoded speech audio | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Modal speech of the same speaker and sentence | Modal speech of the same utterance | – | standard |
| M12 Evaluation | F0, voicing and cepstral errors; ABX and VCV tests | Listener tests plus spectral distance | – | standard |
| M13 Device and cost | Offline; glued beads; one speaker per corpus | Offline laboratory setup | – | standard |

## Where the claims outrun the evidence

- Sec. 5.3.4 calls all visual conditions "significantly higher" than audio alone with F = 1.23, p < 0.303, and says visual information "significantly helps" bilabials (11.67% to 39.83%) with F = 2.62, p < 0.079; Sec. 7 then calls the visual gains "very significant".
- Sec. 4.2 calls the 6.8% against 9.2% voicing error a "significant improvement" with no test; the same authors called it a "slight improvement" [[2]](#ref-2).
- Sec. 7 credits LDA with improving "all parametric streams", but Sec. 4.5 tests only F0 and spectrum, and Sec. 4.5.1 finds no significant F0 gain at equal window.
- Video-only F0 error is 12.95% in Table 5 but 36.31% in the 2008 version (Table 3c), unexplained.

## What the field needs next

- M06: F0 difference on several speakers with run-to-run spread, window and LDA varied separately.
- M05: face input from a wearable camera on murmur, with the visual weight set on held-out data.
- M12: a listening test on words or sentences reporting its design.

## Questions for the authors

- Which microphone recorded the Japanese whisper of the audiovisual corpus (Sec. 5.1)?
- Were the visual weight and dimension chosen on the 40 test sentences?
- Which factors and degrees of freedom produce F = 1.23 and F = 2.62?

## Appendix: literature search

**M05, whisper-conversion-visual-input.** Inclusion rule: systems that generate audible speech from unvoiced or silent speech signals (non-audible murmur, whispered or other unvoiced body-conducted speech, or articulatory measurements such as ultrasound, lip or face video or motion capture, EMA, EMG, neural recordings), by frame mapping or by recognition followed by synthesis; recognizers without speech output, input with an artificial voiced source, noisy voiced-speech enhancement, talking heads, inversion, analyses and corpora excluded; versions merged by title; prior = first public before 2008-03 plus the authors' Speech Prosody paper of 2008-05, [concurrent] 2008-03 to 2009-03. Counts: 7,345 unique studies slot-filled for M06 in the earlier topic table; 78 unique candidates (keyword matches over titles and study descriptions plus the earlier topic table and the target's reference list, merged by title), each with an include or exclude decision; 42 included (7 prior, 1 [concurrent], 34 [later]). Usual design: one sensing channel, 6 of 7 prior (confirmed): unvoiced acoustic only 3 (Toda 2005, Nakagiri 2006, Tran 2008), articulatory or lip signals only 3 (Kaburagi 1998, Ouisper 2007, Toda, Black and Tokuda 2008, the last with no source text); Engwall 2005 adds measured pitch. Unvoiced acoustic plus face motion: 0 of 7. Main-text keyword search (murmur or whisper or silent speech, with lip or visual or video, with conversion or synthesis) over papers dated up to 2009: 279 matches; all 11 unique matches dated before 2008-03 checked, none converts an unvoiced acoustic signal with visual input. Known-item recall: 0.8 (4 of 5 converters cited by the target; Toda 2005 added from its reference list). Papers read: [[4]](#ref-4), [[5]](#ref-5), [[8]](#ref-8), [[9]](#ref-9) (prior or [concurrent]); [[7]](#ref-7) (state of the art, [later]).

**M06, whisper-conversion-f0-and-voicing.** Inclusion rule: same population as M05; design compared: how F0 and voicing of the output are obtained (joint model, separate voicing classifier and F0 regressor, not predicted, or given as input) and the input span used for F0; whisper output counts as no prediction. Counts: 78 unique candidates, 7 prior included. F0 predicted from the input: 2 of 7 (joint GMM 1, separate voicing classifier 1), both over a 90 ms PCA segment (confirmed); input span above 90 ms for F0: 0 of 2; no F0 prediction or F0 given as input: 4; not classified: 1. Known-item recall: 0.8 (as for M05). Papers read: [[3]](#ref-3), [[2]](#ref-2), [[9]](#ref-9) (prior or [concurrent]); [[6]](#ref-6) (state of the art, [later]).

## References

Numbered by first citation. BibTeX in the same order and keys: [improvement-to-a-nam-captured-whisper-to-speech-system.bib](improvement-to-a-nam-captured-whisper-to-speech-system.bib).

1. <a id="ref-1"></a>Tran, V., Bailly, G., Lœvenbruck, H., Toda, T. “Improvement to a NAM-captured whisper-to-speech system.” *Speech Communication*, 2010, 52(4), 314-326. doi:[10.1016/j.specom.2009.11.005](https://doi.org/10.1016/j.specom.2009.11.005). Target. First public as the Interspeech 2008 paper of the same title (doi:10.21437/Interspeech.2008-422, 22 September 2008; authors Tran, Bailly, Loevenbruck, Jutten); journal version online November 2009. [wiki: doi-10.1016-j.specom.2009.11.005](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.11.005/article.md) [wiki: isca-tran08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tran08_interspeech/article.md)
2. <a id="ref-2"></a>Tran, V., Bailly, G., Loevenbruck, H., Toda, T. “Predicting F0 and voicing from NAM-captured whispered speech.” *Proc. Speech Prosody 2008*, 2008, 107-110. doi:[10.21437/SpeechProsody.2008-25](https://doi.org/10.21437/SpeechProsody.2008-25). Concurrent, same authors; separate voicing network and voiced-only F0 GMM on the same French corpus (M06). [concurrent] [wiki: doi-10.21437-speechprosody.2008-25](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-speechprosody.2008-25/article.md)
3. <a id="ref-3"></a>Toda, T., Shikano, K. “NAM-to-Speech Conversion with Gaussian Mixture Models.” *Proc. Interspeech 2005*, 2005, 1957-1960. doi:[10.21437/Interspeech.2005-611](https://doi.org/10.21437/Interspeech.2005-611). Prior; joint F0 and voicing GMM from NAM (M06). [wiki: isca-toda05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toda05_interspeech/article.md)
4. <a id="ref-4"></a>Hueber, T., Chollet, G., Denby, B., Stone, M., Zouari, L. “Ouisper: Corpus Based Synthesis Driven by Articulatory Data.” *Proc. 16th International Congress of Phonetic Sciences (ICPhS)*, 2007, 2193-2196. <https://www.neurones.espci.fr/Articles_PS/ICPHS2007.pdf> Prior; ultrasound and lip video drive synthesis with no acoustic input (M05). [wiki: icphs2007-hueber-ouisper](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icphs2007-hueber-ouisper/article.md)
5. <a id="ref-5"></a>Engwall, O. “Articulatory synthesis using corpus-based estimation of line spectrum pairs.” *Proc. Interspeech 2005*, 2005, 1909-1912. doi:[10.21437/Interspeech.2005-599](https://doi.org/10.21437/Interspeech.2005-599). Prior; face and tongue motion plus measured pitch mapped to spectra (M05). [wiki: isca-engwall05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-engwall05_interspeech/article.md)
6. <a id="ref-6"></a>Ardaillon, L., Henrich Bernardoni, N., Perrotin, O. “Voicing decision based on phonemes classification and spectral moments for whisper-to-speech conversion.” *Proc. Interspeech 2022*, 2022, 2253-2257. doi:[10.21437/Interspeech.2022-10675](https://doi.org/10.21437/Interspeech.2022-10675). Later; voicing decision from whisper, unseen speakers (M06). [later] [wiki: isca-ardaillon22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ardaillon22_interspeech/article.md) [wiki: isca-ardaillon22-whisperdec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ardaillon22-whisperdec/article.md)
7. <a id="ref-7"></a>Tran, V., Bailly, G., Lœvenbruck, H., Toda, T. “Multimodal HMM-based NAM-to-speech conversion.” *Proc. Interspeech 2009*, 2009, 656-659. doi:[10.21437/Interspeech.2009-230](https://doi.org/10.21437/Interspeech.2009-230). Later, same group; face-motion input with GMM and HMM conversion on the same corpus (M05). [later] [wiki: doi-10.21437-interspeech.2009-230](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2009-230/article.md)
8. <a id="ref-8"></a>Milner, B., Almajai, I. “Noisy audio speech enhancement using Wiener filters derived from visual speech.” *Proc. Auditory-Visual Speech Processing (AVSP 2007)*, 2007. <https://www.isca-archive.org/avsp_2007/milner07_avsp.html> Prior, outside the setting; joint GMM of lip and audio features for noisy voiced speech (M05). [wiki: isca-milner07_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-milner07_avsp/article.md) [wiki: isca-milner07-viswien](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-milner07-viswien/article.md) [wiki: isca-milner07-vwiener](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-milner07-vwiener/article.md)
9. <a id="ref-9"></a>Hueber, T., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Towards a Segmental Vocoder Driven by Ultrasound and Optical Images of the Tongue and Lips.” *Proc. Interspeech 2008*, 2008, 2028-2031. doi:[10.21437/Interspeech.2008-527](https://doi.org/10.21437/Interspeech.2008-527). Concurrent; lips and tongue without acoustics, F0 smoothed (M05, M06). [concurrent] [wiki: isca-hueber08_segvocoder](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08_segvocoder/article.md) [wiki: isca-hueber08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08_interspeech/article.md)
