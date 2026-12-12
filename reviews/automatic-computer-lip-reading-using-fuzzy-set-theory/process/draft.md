# Automatic Computer Lip-Reading Using Fuzzy Set Theory

James F. Baldwin, Trevor P. Martin, Mehreen Saeed. Auditory-Visual Speech Processing (AVSP 1999), 1999. [ISCA Archive](https://www.isca-archive.org/avsp_1999/baldwin99_avsp.html)

## Verdict

On speaker-independent Tulips1 digit lip-reading (four words, 12 held-out speakers, 96 test utterances), the paper's 92.71% [[1]](#ref-1) was two utterances below the best earlier result, 94.8% from word HMMs on normalised mouth pixels [[2]](#ref-2)<!--calc-->, and no later matched result in the Appendix exceeds it; the best later one is 92.7% (2007) [[3]](#ref-3). The one changed component, the decoder (M06), replaces the HMM with per-class grids of fuzzy time and feature labels, which none of the 21 earlier lip readers with a known decoder uses (Appendix); it stays standard: no accuracy gain over HMMs, and the promised "glass box" rules (Sec. 1) are not shown for any learned model. The Tulips1 comparison is not matched: the paper's features come from hand-marked mouth and lip corners (Sec. 4.2), while the 90.6% HMM it cites tracks the lip contours automatically [[4]](#ref-4), so its lead of 89 against 87 correct utterances<!--calc--> credits the classifier with input it did not extract. The single-speaker gain from word-position information, 52.29% to 62.32% on test phonemes (Table 1), comes with a different set of viseme classes and is no evidence that position helps. Robustness to "different ethnic origins" rests on 12 speakers, four words and the best of three settings scored on the held-out speakers (Table 2).

## Against the field, component by component

### M06 Decoder: fuzzy time-by-feature grids

**Usual approach:** 13 of the 27 earlier lip-reading decoders (Appendix) are HMM-family word or unit models including both Tulips1 systems the paper is measured against [[4]](#ref-4), [[2]](#ref-2). The paper drops the state sequence: per class and feature, a grid of fuzzy feature labels against a few fuzzy time labels stretched to the utterance (Sec. 3.2), with supports averaged over features (Sec. 3.1).

**State of the art:** 94.8% on Tulips1 (1998) [[2]](#ref-2), from intensity and location normalisation in front of an unchanged word HMM; the best [later] matched result is 92.7% (2007) [[3]](#ref-3), whose 95% interval of 87.5% to 95.83% contains every Tulips1 figure from 90.6% to 94.8%.

Among earlier lip-reading work, fuzzy scores appear only as one option for combining the scores of two HMMs [[5]](#ref-5), and none of the 21 earlier lip readers with a known decoder uses a fuzzy-set classifier (Appendix). The learner is the group's general Fril and mass-assignment framework (its references 2 to 4 and 6), and the feature extractor comes from its facial-expression work (Sec. 2.1): a transfer, not a new learning method. With two time labels per word (Table 2), each grid keeps little more than an early and a late value per feature, and averaging supports drops the joint behaviour of the features<!--calc-->; enough for four digits, weak for the 44-phoneme task, where test accuracy is 52.29% (Table 1).

On accuracy the design is level with the field: 7 errors against 9 for the cited HMM and 5 for the best prior HMM<!--calc-->, with the concurrent diffusion network at 91.7% [[6]](#ref-6), all inside the interval a later study reports for 92.7% [[3]](#ref-3). Standard: a new decoder for lip reading whose claimed advantages, interpretability and low cost (Sec. 5), come without a rule shown or a time measured.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Tulips1 (12 speakers, four digits); one speaker, 310 words | Small read-word corpora of the time | – | standard |
| M02 Training-only supervision | Word labels; hand-segmented phonemes mapped to visemes | Word or unit labels only | – | standard |
| M03 Training and adaptation | Grids filled with membership products, no iterative training | Per-word maximum-likelihood models | – | standard |
| M04 Use-time action | Voiced speech; only the video is used | Voiced speech, video only | – | standard |
| M05 Sensors | Grey mouth video (Tulips1); colour face video (one speaker) | Mouth-region camera video | – | standard |
| M06 Processing and decoding | Fuzzy time-by-feature grids per class, supports averaged | HMM-family word or unit models (13) | 94.8% Tulips1, HMM on normalised mouth pixels [[2]](#ref-2) | standard |
| M07 Lexicon and LM | Closed set of words or viseme groups | Closed-set decision | – | standard |
| M08 Output | Digit word; viseme group, with or without word position | Isolated words or units | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Tulips1 labels; manual phoneme boundaries | Corpus labels | – | standard |
| M12 Evaluation | Leave-one-speaker-out, best of three settings; one word split for one speaker | Leave-one-speaker-out on Tulips1, no interval | – | standard |
| M13 Device and cost | Called efficient; no timing | Not usually reported | – | not reported |

## Where the claims outrun the evidence

- The abstract has rules "used for automatic feature extraction from video sequences", but the Tulips1 numbers use hand-marked corners (Sec. 4.2); Tulips1 is grey-scale and the extractor classifies normalised RGB pixels (Sec. 2.1), so the automatic front end is untested on the speaker-independent task.
- Table 2 scores three fuzzy-set settings on the held-out speakers (91.67%, 91.67%, 92.71%) and Table 4 carries the best; the paper names no validation data for that choice.
- The position condition regroups the phonemes: non-initial t, d, n, l, s and z share one class, "(t, d, n, l, s, z)&", while the plain grouping keeps s and z apart from t, d, n, l (Table A1). Fewer, larger classes raise accuracy without new information, and position comes from the manual segmentation (Sec. 4.1), so the 10-point test gain<!--calc--> does not support "Clearly the accuracy for consonant classification is improved considerably" (Sec. 4.1).
- Expert human lip-readers at 30% on nonsense words (Sec. 4.1) do open identification, not classification of hand-segmented phonemes into viseme groups; the authors themselves note that no machine system used the same sequences (Sec. 4.1).
- Two of the 12 speakers score 6 of 8 (Table 3); "different ethnic origins" is not described further.

## What the field needs next

- M06: the Fril grids and a word HMM on the same automatically extracted features and the same 12 folds, with a paired test over the 96 utterances.
- M06 with M05: a grey-level extractor so that Tulips1 runs end to end without hand-marked points.
- M08: one fixed viseme class set in both conditions, word position as an input feature, automatic segmentation, several speakers.

## Questions for the authors

- How were six feature and two time fuzzy sets chosen, and were other settings tried?
- How many viseme classes does each condition of Table 1 have, and what is the chance level of each?
- Who marked the Tulips1 corners, and with what agreement between markers?
- Can you show a learned rule for one digit?

## Appendix: literature search

Population: visual or audio-visual speech recognisers first public before 1999-02. Candidates: 112 collection records whose title or component text names lip reading, speechreading, visual or audio-visual speech, visemes, the mouth or Tulips1, dated 1999 or earlier or undated (real year checked), plus the paper's 13 references, the earlier entries of the topic table outside the collection, and the earlier Tulips1 recognisers listed by the [concurrent] Movellan and Mineiro paper, merged by real title. Decisions: 15 collection records included; 97 excluded (perception, clinical, synthesis, articulatory modelling, tracking, speaker identification, [later], three [concurrent] recognisers, the target). Of the 13 references, 5 are recognisers and included (Goldschen 1993; Luettin and Thacker 1997, merged with Luettin's thesis; Movellan 1995; Petajan et al. 1988; Silsbee and Bovik 1996), 8 excluded (theory, textbooks, the group's facial-expression paper, perception). With 7 further outside-collection works the prior population is 27. Dated against the paper (1999-08): prior before 1999-02, [concurrent] 1999-02 to 2000-02, [later] after.

**M06, lipreading-temporal-model-and-feature-learning.** Topic table counts: 7,345 slot-filled unique studies, 975 unique keyword matches of the record pattern. Inclusion rule for this review: each of the 27 prior decoders labelled by decoder family, Tulips1 use and stated partition. Design labels (confirmed, unique studies): HMM family 13, non-recurrent network 6, template classifier 1, deterministic recurrent network 1, not stated 6; fuzzy-set or rule-based classifier 0 of the 21 with a known decoder. Tulips1: 7 of 27, leave-one-speaker-out stated for 4, not stated for 3. Absence check over the whole collection, main text: 107 records name "fuzzy" together with lip reading or visual speech recognition; the 4 first public before 1999-02 were read at the matching passage (three perception studies, and fuzzy scores as a fusion option in [[5]](#ref-5)); none is a fuzzy-set decoder. Known-item recall: 4 of 4 (1.0). State of the art: [[2]](#ref-2); [later] [[3]](#ref-3); [concurrent] [[6]](#ref-6).

Papers read besides the target: [[2]](#ref-2), [[4]](#ref-4); [[3]](#ref-3), [[6]](#ref-6) and [[5]](#ref-5) read at the matching passage.

## References

Numbered by first citation. BibTeX in the same order and keys: [automatic-computer-lip-reading-using-fuzzy-set-theory.bib](automatic-computer-lip-reading-using-fuzzy-set-theory.bib).

1. <a id="ref-1"></a>Baldwin, J. F., Martin, T. P., Saeed, M. “Automatic Computer Lip-Reading Using Fuzzy Set Theory.” *Proc. Auditory-Visual Speech Processing (AVSP 1999)*, 1999. <https://www.isca-archive.org/avsp_1999/baldwin99_avsp.html> Target. [wiki: isca-baldwin99_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-baldwin99_avsp/article.md)
2. <a id="ref-2"></a>Vanegas, O., Tanaka, A., Tokuda, K., Kitamura, T. “HMM-based visual speech recognition using intensity and location normalization.” *Proc. 5th International Conference on Spoken Language Processing (ICSLP 1998)*, 1998. doi:[10.21437/ICSLP.1998-270](https://doi.org/10.21437/ICSLP.1998-270). Prior; best earlier Tulips1 leave-one-speaker-out result (94.8%). [wiki: isca-vanegas98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-vanegas98_icslp/article.md)
3. <a id="ref-3"></a>Makkook, M. A. “A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition.” *MASc thesis, University of Waterloo*, 2007. <http://hdl.handle.net/10012/3065> Later; best later matched Tulips1 result (92.7%) with 95% intervals (Table 5.7). [later] [wiki: oa-W2257285929](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2257285929/article.md)
4. <a id="ref-4"></a>Luettin, J., Thacker, N. A., Beet, S. W. “Speechreading using shape and intensity information.” *Proc. 4th International Conference on Spoken Language Processing (ICSLP 1996)*, 1996. doi:[10.21437/ICSLP.1996-15](https://doi.org/10.21437/ICSLP.1996-15). Prior; HMMs on automatically tracked lip shape and intensity, 90.6% on Tulips1. [wiki: isca-luettin96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-luettin96_icslp/article.md)
5. <a id="ref-5"></a>André-Obrecht, R., Jacob, B., Parlangeau, N. “Audio visual speech recognition and segmental master slave HMM.” *Proc. Auditory-Visual Speech Processing (AVSP 1997)*, 1997. <https://www.isca-archive.org/avsp_1997/andreobrecht97_avsp.html> Prior; fuzzy scores named only as an option for combining two HMM scores. [wiki: isca-andreobrecht97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-andreobrecht97_avsp/article.md)
6. <a id="ref-6"></a>Movellan, J. R., Mineiro, P. “A Diffusion Network Approach to Visual Speech Recognition.” *Proc. Auditory-Visual Speech Processing (AVSP 1999)*, 1999. <https://www.isca-archive.org/avsp_1999/movellan99_avsp.html> Concurrent; Tulips1 diffusion network, 91.7%. [concurrent] [wiki: avsp99-movellan99_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/avsp99-movellan99_avsp/article.md) [wiki: isca-movellan99_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-movellan99_avsp/article.md)
