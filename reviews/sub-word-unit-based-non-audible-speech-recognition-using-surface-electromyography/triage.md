# Triage of the independent evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Jou et al. 2006 Sec. 2.3: 108 decoding words, "35 of which also exist" in the 415-word training vocabulary; 32.0% WER | M06 section sentence on the [concurrent] paper; audit concurrent entry; notes j1-j3 |
| 2 | accept | The published M06/articulatory-signal-speech-recognizer population lists Sugie 1985, Morse 1986, 1989, 1991, Chan 2002 and Kumar 2004 before 2006-03; none tests unseen words | Population 12 (7 whole-word, 4 isolated vowels or phonemes, 1 unresolved), Chan 2002 excluded as EMG-plus-acoustic fusion; setting total 14; text, slots (n 12, matched 7), Appendix, audits, extra.json. Feature counts: 3 stated, 9 unresolved (the extra studies' features are not stated in the sources at hand) |
| 3 | accept | The inclusion rule excludes lip video; voiced lip-video recognition (Potamianos 2001) and murmur-microphone dictation (Heracleous 2004) recognized unseen words | Absence sentence rescoped to silent articulation; boundary cases named in the Appendix and audit decisions |
| 4 | accept | Word accuracy, isolated-phoneme classification and phone accuracy are different measures | Verdict sentence 1 and verdict.json basis now state that no earlier unseen-word score exists and name the closest priors without numbers |
| 5 | accept in part | Sec. 5.1.2 says Table 2 is "shown per speaker", but averages are not the midpoints of the min/max values | "per-speaker" replaced by "min/max ranges"; the inconsistency added to the claims section; question on the range unit; slots M12 note |
| 6 | accept | Table 1: TDC gains per row range 4.8 to 9.7 points | M06 features section, marked as own arithmetic, with the authors' stated 6.5 to 9.6 |
| 7 | accept in part | Jorgensen and Binsted 2005 has no source text at hand; Manabe et al. 2003 (isolated vowels, read) is an equivalent read EMG prior | Manabe 2003 is now the named closest EMG prior in the Verdict and standing basis; Jorgensen and Binsted kept only as an example of isolated-phoneme classification, as reported in the target |
| 8 | accept | Process wording in JSON | open_items reduced to paper gaps; tier notes reworded |
| 9 | accept | Jorgensen 2003 and Betts and Jorgensen 2005 are neural-network word classifiers | "classify whole words (word HMMs or word classes)" |

Counts: 7 accepted, 2 accepted in part, 0 rejected. The standing (first of its kind, 62.4% on 16 unseen words) is unchanged.
