# Automatic Computer Lip-Reading Using Fuzzy Set Theory

James F. Baldwin, Trevor P. Martin, Mehreen Saeed. Auditory-Visual Speech Processing (AVSP 1999), 1999. [ISCA Archive](https://www.isca-archive.org/avsp_1999/baldwin99_avsp.html)

## Verdict

On speaker-independent Tulips1 digit lip-reading (four words, 12 held-out speakers, 96 test utterances), the paper's 92.71% [[1]](#ref-1) was two utterances below the best earlier result, 94.8% from word HMMs on normalised mouth pixels [[2]](#ref-2)<!--calc-->, and no later matched result in the Appendix exceeds it; the best later one is 92.7% (2007) [[3]](#ref-3). The one changed component, the decoder (M06), replaces the HMM with per-class grids of fuzzy time and feature labels; it is standard, because fuzzy lip readers came first [[4]](#ref-4), [[5]](#ref-5) and the grid is the group's own general Fril learner transferred to lip features, so only the time-by-feature grid and its speaker-independent test are new (Appendix). The Tulips1 comparison is not matched: the paper's features come from hand-marked mouth and lip corners (Sec. 4.2), while the 90.6% it quotes from Luettin and Thacker [[6]](#ref-6) was first reported with automatically tracked lip contours [[7]](#ref-7), so its lead of 89 against 87 correct utterances<!--calc--> credits the classifier with input it did not extract. The single-speaker gain from word-position information, 52.29% to 62.32% on test phonemes (Table 1), comes with a different consonant class set and does not isolate the effect of position. Robustness to "different ethnic origins" rests on 12 speakers, four words and the best of three settings scored on the held-out speakers (Table 2).

## Against the field, component by component

### M06 Decoder: fuzzy time-by-feature grids

**Usual approach:** 13 of the 29 earlier lip-reading decoders (Appendix) are HMM-family word or unit models including both Tulips1 systems the paper is measured against [[7]](#ref-7), [[2]](#ref-2). The paper drops the state sequence: per class and feature, a grid of fuzzy feature labels against a few stretched time labels (Sec. 3.2), supports averaged over features (Sec. 3.1).

**State of the art:** 94.8% on Tulips1 (1998) [[2]](#ref-2), from input normalisation before a word HMM; the best [later] matched result is 92.7% (2007) [[3]](#ref-3), whose 95% interval, 87.5% to 95.83%, spans every Tulips1 figure from 90.6% to 94.8%.

Fuzzy lip readers predate the paper: Soeda et al. classified polygonal mouth shapes by degree of fuzzy similarity [[4]](#ref-4), and Kabré trained fuzzy shape filters on lip-opening features before a network [[5]](#ref-5); 2 of the 23 earlier lip readers with a known decoder use fuzzy sets, none a time-by-feature grid, and none of the 7 earlier Tulips1 systems (Appendix). The learner is the group's general Fril and mass-assignment framework (its references 2 to 4 and 6), and the feature extractor comes from its facial-expression work (Sec. 2.1). What is new is narrow: per-class fuzzy grids over time and feature, scored on held-out speakers. The 44 phonemes are scored as viseme groups (Table A1), at 52.29% on test (Table 1).

On accuracy the design is level with the field: 7 errors against 9 for the cited HMM and 5 for the best prior HMM<!--calc-->, with the concurrent diffusion network at 91.7% [[8]](#ref-8). Standard: earlier fuzzy lip readers and the group's own learner came first, and on Tulips1 the grid trails the best HMM by two utterances<!--calc-->; its claimed interpretability and low cost (Sec. 5) come without a rule shown or a time measured.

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
- Table 2 scores three fuzzy-set settings on the held-out speakers (91.67%, 91.67%, 92.71%) and Table 4 carries the best, with no validation data named; the worst setting, 88 of 96<!--calc-->, leaves both comparisons unchanged.
- The position condition changes the class set: 11 consonant groups instead of 8<!--calc-->, with all non-initial t, d, n, l, s, z merged into one, "(t, d, n, l, s, z)&" (Table A1), while vowels barely move (54.58% to 55%, Table 1). The 10-point overall gain<!--calc--> mixes position information, taken from the manual segmentation (Sec. 4.1), with a coarser grouping of the commonest consonants, so it does not isolate the effect behind "Clearly the accuracy for consonant classification is improved considerably" (Sec. 4.1).
- Expert human lip-readers at 30% on nonsense words (Sec. 4.1) do open identification, not viseme-group classification of hand-segmented phonemes; the authors note that no machine system used the same sequences (Sec. 4.1).
- Two of the 12 speakers score 6 of 8 (Table 3); "different ethnic origins" is not described further.

## What the field needs next

- M06: the Fril grids and a word HMM on the same automatically extracted features and the same 12 folds, with a paired test over the 96 utterances.
- M06 with M05: a grey-level extractor so that Tulips1 runs end to end without hand-marked points.
- M08: one fixed viseme class set in both conditions, word position as an input feature, automatic segmentation, several speakers.

## Questions for the authors

- How were six feature and two time fuzzy sets chosen, and were other settings tried?
- How many viseme classes does each condition of Table 1 have, and what is the chance level of each?
- Can you show a learned rule for one digit?

## Appendix: literature search

Population: visual or audio-visual speech recognisers first public before 1999-02. Candidates: 112 collection records whose title or component text names lip reading, speechreading, visual or audio-visual speech, visemes, the mouth or Tulips1, dated 1999 or earlier or undated (real year checked), plus the paper's 13 references, the earlier entries of the topic table outside the collection, and the earlier Tulips1 recognisers listed by the [concurrent] Movellan and Mineiro paper, merged by real title. Decisions: 15 collection records included; 97 excluded (perception, clinical, synthesis, articulatory modelling, tracking, speaker identification, [later], three [concurrent] recognisers, the target). Of the 13 references, 5 are recognisers and included (Goldschen 1993; Luettin and Thacker 1997, merged with Luettin's thesis; Movellan 1995; Petajan et al. 1988; Silsbee and Bovik 1996), 8 excluded (theory, textbooks, the group's facial-expression paper, perception). With 9 further outside-collection works, among them the fuzzy lip readers [[4]](#ref-4) and [[5]](#ref-5), the prior population is 29. Dated against the paper (1999-08): prior before 1999-02, [concurrent] 1999-02 to 2000-02, [later] after.

**M06, lipreading-temporal-model-and-feature-learning.** Topic table counts: 7,345 slot-filled unique studies, 975 unique keyword matches of the record pattern. Inclusion rule for this review: each of the 29 prior decoders labelled by decoder family, fuzzy-set method, Tulips1 use and stated partition. Design labels (confirmed, unique studies): HMM family 13, non-recurrent network 7, other classifier 2 (template matching; fuzzy similarity), deterministic recurrent network 1, not stated 6. Fuzzy-set method: 2 of the 23 with a known decoder (fuzzy-similarity classifier; fuzzy filters before a network); fuzzy time-by-feature grid: 0. Tulips1: 7 of 29, leave-one-speaker-out stated for 4, not stated for 3, fuzzy method in none. Absence check over the whole collection, main text: 107 records name "fuzzy" together with lip reading or visual speech recognition; the 4 first public before 1999-02 were read at the matching passage (three perception studies, and fuzzy scores as a fusion option in [[9]](#ref-9)); none is a fuzzy-set decoder, and the collection holds neither earlier fuzzy lip reader (the pattern also covers "fuzzy similarity" and "fuzzy filter"). Known-item recall: 4 of 4 (1.0). State of the art: [[2]](#ref-2); [later] [[3]](#ref-3); [concurrent] [[8]](#ref-8).

Papers read besides the target: [[2]](#ref-2), [[7]](#ref-7); [[3]](#ref-3), [[8]](#ref-8), [[9]](#ref-9) and [[5]](#ref-5) read at the matching passage; [[4]](#ref-4) labelled from its title.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Baldwin, J. F., Martin, T. P., Saeed, M. “Automatic Computer Lip-Reading Using Fuzzy Set Theory.” *Proc. Auditory-Visual Speech Processing (AVSP 1999)*, 1999. <https://www.isca-archive.org/avsp_1999/baldwin99_avsp.html> Target. [wiki: isca-baldwin99_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-baldwin99_avsp/article.md)
2. <a id="ref-2"></a>Vanegas, O., Tanaka, A., Tokuda, K., Kitamura, T. “HMM-based visual speech recognition using intensity and location normalization.” *Proc. 5th International Conference on Spoken Language Processing (ICSLP 1998)*, 1998. doi:[10.21437/ICSLP.1998-270](https://doi.org/10.21437/ICSLP.1998-270). Prior; best earlier Tulips1 leave-one-speaker-out result (94.8%). [wiki: isca-vanegas98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-vanegas98_icslp/article.md)
3. <a id="ref-3"></a>Makkook, M. A. “A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition.” *MASc thesis, University of Waterloo*, 2007. <http://hdl.handle.net/10012/3065> Later; best later matched Tulips1 result (92.7%) with 95% intervals (Table 5.7). [later] [wiki: oa-W2257285929](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2257285929/article.md)
4. <a id="ref-4"></a>Soeda, M., Furuta, M., Zhang, Q., Kurosu, K. “Lip Reading using Polygonal Approximation of Mouth-Shape and Degree of Fuzzy Similarity.” *Journal of Japan Society for Fuzzy Theory and Systems*, 1994, 6(5), 991–999. doi:[10.3156/jfuzzy.6.5_991](https://doi.org/10.3156/jfuzzy.6.5_991). Prior; fuzzy-similarity classification of mouth shapes.
5. <a id="ref-5"></a>Kabré, H. “Audiovisual speech recognition using the fuzzy shape filters model.” *Proc. 4th European Conference on Speech Communication and Technology (Eurospeech 1995)*, 1995, 307–310. doi:[10.21437/Eurospeech.1995-83](https://doi.org/10.21437/Eurospeech.1995-83). Prior; fuzzy filters on lip-opening and acoustic features with network fusion.
6. <a id="ref-6"></a>Luettin, J., Thacker, N. A. “Speechreading using Probabilistic Models.” *Computer Vision and Image Understanding*, 1997, 65(2), 163–178. doi:[10.1006/cviu.1996.0570](https://doi.org/10.1006/cviu.1996.0570). Prior; the target's source for the 90.6% Tulips1 HMM.
7. <a id="ref-7"></a>Luettin, J., Thacker, N. A., Beet, S. W. “Speechreading using shape and intensity information.” *Proc. 4th International Conference on Spoken Language Processing (ICSLP 1996)*, 1996. doi:[10.21437/ICSLP.1996-15](https://doi.org/10.21437/ICSLP.1996-15). Prior; HMMs on automatically tracked lip shape and intensity, 90.6% on Tulips1. [wiki: isca-luettin96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-luettin96_icslp/article.md)
8. <a id="ref-8"></a>Movellan, J. R., Mineiro, P. “A Diffusion Network Approach to Visual Speech Recognition.” *Proc. Auditory-Visual Speech Processing (AVSP 1999)*, 1999. <https://www.isca-archive.org/avsp_1999/movellan99_avsp.html> Concurrent; Tulips1 diffusion network, 91.7%. [concurrent] [wiki: avsp99-movellan99_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/avsp99-movellan99_avsp/article.md) [wiki: isca-movellan99_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-movellan99_avsp/article.md)
9. <a id="ref-9"></a>André-Obrecht, R., Jacob, B., Parlangeau, N. “Audio visual speech recognition and segmental master slave HMM.” *Proc. Auditory-Visual Speech Processing (AVSP 1997)*, 1997. <https://www.isca-archive.org/avsp_1997/andreobrecht97_avsp.html> Prior; fuzzy scores named only as an option for combining two HMM scores. [wiki: isca-andreobrecht97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-andreobrecht97_avsp/article.md)
