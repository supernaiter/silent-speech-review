# Continuous Speech Recognition Using Articulatory Data

Alan A. Wrench, Korin Richmond. ICSLP 2000 (6th International Conference on Spoken Language Processing), vol. 4, 145-148, 2000. [doi:10.21437/ICSLP.2000-772](https://doi.org/10.21437/ICSLP.2000-772)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | MOCHA: 2 speakers, 460 TIMIT sentences each | Small single-speaker articulatory corpora |  | ● Standard (Corpus later shared by the follow-up work on this task.) |
| M02 Teacher signal | Phone labels from an automatic keyword dictionary | Phone or word labels |  | ● Standard (5-10% estimated transcription error (Sec. 2.1).) |
| M03 Train / calibrate | Speaker-dependent, five-fold sentence jackknife | Speaker-dependent training |  | ● Standard (Decoding weights tuned on the first test fold (Sec. 2.2).) |
| M04 Use-time act | Read speech, overt; MLP estimate from acoustics | Overt read speech |  | ● Standard (Estimated articulation gave no gain (Sec. 5).) |
| M05 Sensing | EMA, EPG and laryngograph appended to MFCCs | Articulators appended to acoustics, isolated words | 3 of 3 | ▲ Ahead (First gain from measured tongue, velum and palate data on continuous sentences; about 6% error reduction.) |
| M06 Decoding | Two-stage PCA fusion; triphone HMM | Concatenation with HMM |  | ● Standard (Two-stage PCA, which the authors call crude; later found to degrade EMA recognition.) |
| M07 Runtime aids | Phone bigram on all 460 sentences | Phone bigram |  | ● Standard (Bigram includes the test sentences (Sec. 2.2).) |
| M08 Output | Phone sequence | Phone or word text |  | ● Standard (NIST phone accuracy.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Automatic phonemic transcriptions | Dictionary-derived labels |  | ● Standard (Authors concede label errors depress all scores.) |
| M12 Evaluation | Accuracy over all 460 sentences, 95% limits | One score per system |  | ● Standard (Limit computation not described; msak0 limits for one mixture count only.) |
| M13 Hardware & limits | None | None |  | – Not applicable (No real-time or device claim.) |

</details>

## Verdict

When it appeared, this was the first continuous-sentence phone recognizer to gain from measured internal articulation (tongue, velum and palate contact by EMA and EPG, with laryngograph voicing) over an acoustic baseline on the same recordings, by about 2% in accuracy and about 6% in error [[1]](#ref-1); the three earlier gains, among them 89.4% to 96.9% [[2]](#ref-2) and 44.6% to 83% [[3]](#ref-3), were all on isolated nonsense words (Appendix), and today the same corpus shows a 25% relative cut, 30.0% to 22.5% phone error for speaker msak0 [[4]](#ref-4) [later]. The sensing component is ahead as a first demonstration on continuous speech; the PCA fusion that carries it is standard and the weak link. The main claim holds for two speakers, speaker-dependent. Later work without PCA suggests that the parameterisation, more than the signal, holds the articulatory-only system at 55% [[5]](#ref-5) [later]. The "state-of-the-art" label for the baseline is not supported: its decoding weights were tuned on the first test fold and its phone bigram saw every test sentence (Sec. 2.2).

## Against the field, component by component

### M05 Sensors: measured articulation added to acoustic input

**Usual approach:** All 3 earlier studies with measured internal articulation and an acoustic baseline append articulatory channels to acoustic features and score isolated nonsense words (Appendix): EMA tongue and jaw coils on 165 German words, speaker-dependent [[2]](#ref-2), the same design speaker-independent [[6]](#ref-6), and EPG, lip, jaw and oral pressure on 1536 CVCV words from one speaker [[3]](#ref-3). The paper moves to 460 read TIMIT sentences per speaker and adds the velum coil, full-palate EPG and laryngograph voicing (Sec. 2.1, 3).

**State of the art:** Canevari et al. [[4]](#ref-4) [later] (2015) re-report their group's msak0 result: 30.0% phone error with acoustic features, 22.5% with measured EMA added, a 25% relative cut, against about 6% here<!--calc-->.

Against prior work the sensors are partly new; the decisive step is showing that they help on coarticulated sentences against a recognizer tuned for acoustics alone, repeated in both speakers (Sec. 4, Figs. 3-4). Lip images had already cut errors on continuous spelling, by 30% on clean audio [[7]](#ref-7), and served continuous audio-visual recognition [[8]](#ref-8), which the target cites (Sec. 6.4); what the paper adds is tongue, velum and palate data. In the same lab, Frankel et al. [[9]](#ref-9) [concurrent] saw the same direction in phone classification with given segments (65% for cepstra, 68% with real EMA), while Wrench and Hardcastle [[10]](#ref-10) [concurrent] report the articulatory vector alone below the acoustic one. The verdict is ahead, by first demonstration; the closest prior capability is isolated-word recognition [[2]](#ref-2).

The fusion is the weak link. The paper merges 42 EMA dimensions, 4 EPG components and voicing energy by two rounds of PCA (Sec. 3.4, 4), which the authors call "convenient but fairly crude" (Sec. 6.2). Uraga and Hain [[5]](#ref-5) [later] found PCA degraded recognition on MOCHA EMA; without it, EMA, EPG and voicing reached 29.9% phone error against 30.0% for MFCCs on fsew0, though EMA alone still trailed at 36.2% (Table 3). Molina et al. [[11]](#ref-11) [later] gained 53.1% to 61% from a weaker baseline. The fusion step (M06) is standard for its time and short of what later work drew from the corpus.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | MOCHA: 2 speakers, 460 TIMIT sentences each | Small single-speaker articulatory corpora | – | standard |
| M02 Training-only supervision | Phone labels from an automatic keyword dictionary | Phone or word labels | – | standard |
| M03 Training and adaptation | Speaker-dependent, five-fold sentence jackknife | Speaker-dependent training | – | standard |
| M04 Use-time action | Read speech, overt; MLP estimate from acoustics | Overt read speech | – | standard |
| M05 Sensors | EMA, EPG and laryngograph appended to MFCCs | Articulators appended to acoustics, isolated words (3) | 22.5% PER, msak0, acoustics + measured EMA [[4]](#ref-4) | ahead |
| M06 Processing and decoding | Two-stage PCA fusion; triphone HMM | Concatenation with HMM | – | standard |
| M07 Lexicon and LM | Phone bigram on all 460 sentences | Phone bigram | – | standard |
| M08 Output | Phone sequence | Phone or word text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Automatic phonemic transcriptions | Dictionary-derived labels | – | standard |
| M12 Evaluation | Accuracy over all 460 sentences, 95% limits | One score per system | – | standard |
| M13 Device and cost | None | None | – | not applicable |

## Where the claims outrun the evidence

- "a state-of-the-art speaker-dependent continuous-speech ASR system" (Sec. 7): Sec. 1 promised "a baseline speaker independent continuous speech recognition system tuned to provide state-of-the-art performance", but every test is speaker-dependent; the decoding weights were optimised on the first jackknife test set and the bigram trained on all 460 sentences (Sec. 2.2). Both arms share these settings, so the gain stands, but absolute accuracies are optimistic.
- "about 2%" (Sec. 7) is not said to be absolute; with "an error reduction of about 6%", it implies a baseline error near 33%<!--calc-->. The authors place the gain at the size of moving from 2 to 6 Gaussian mixtures (Sec. 6).
- "shown to be significant" (Sec. 6) rests on 95% limits whose computation is not described, drawn for msak0 only for the six-mixture case (Fig. 4 caption).

## What the field needs next

- M05: the same comparison speaker-independently, which the authors name as untested (Sec. 1) and which MOCHA was built to allow.
- M06: discriminant or learned fusion of the articulatory streams on the paper's jackknife folds, against PCA, to show how much of the later 25% relative cut [[4]](#ref-4) is fusion and how much is the recognizer.
- M04: estimated articulation that keeps the gain; the paper's MLP estimate gave none (Sec. 5), with no account of whether the estimator saw the test folds.

## Questions for the authors

- Is the 2% gain absolute or relative, and what are the exact baseline and combined accuracies per speaker?
- How were the 95% confidence limits in Figs. 3 and 4 computed?
- Was each PCA (articulatory, and acoustic plus articulatory) fitted on training folds only?
- Which data trained the MLP articulatory estimator, and was it kept apart from each recognition test fold?

## Appendix: literature search

Target first public 2000-10 (ICSLP 2000, Beijing). Prior: first public before 2000-04; [concurrent]: 2000-04 to 2001-04; [later]: after 2001-04. One population serves the topic.

- M05, topic measured-articulation-added-to-acoustic-recognition. Inclusion rule: recognizers of phones or words that take directly measured internal-articulator signals at test (EMA, EPG, laryngograph or other flesh-point tracking), alone or appended to acoustic features, and report a score against an acoustic-only baseline on the same recordings; versions merged by real title; every work the target cites decided. Excluded: articulatory features estimated from acoustics (inversion, pseudo-articulatory features), articulation used only in training, silent-speech recognizers without an acoustic baseline, lip-image audio-visual recognizers (Duchnowski et al. 1994, Meier et al. 1997, Dupont and Luettin 1998: lips are not internal articulators), synthesis, phonetics, corpora and surveys.
- Counts: slot-filled 7,329 unique studies in the collection; keyword matches (MOCHA, articulograph, electropalatograph or laryngograph in the main text, 708 records; 221 of them with recognition-score wording), all 1997-2000 records on articulation, palatography or recognition, lip-image recognizers before the target, and the target reference list: 210 unique candidates after merging. Included: 3 prior ([[2]](#ref-2), [[6]](#ref-6) from the target's account, [[3]](#ref-3)), 2 [concurrent] ([[9]](#ref-9), [[10]](#ref-10)), 4 [later] ([[5]](#ref-5), [[11]](#ref-11), [[12]](#ref-12), [[4]](#ref-4)), and the target; 200 excluded (among them Kirchhoff 1998, pseudo-articulatory features; Neiberg and colleagues 2009, articulation in training only)<!--calc-->.
- Usual design before the target (confirmed, unique studies): measured channels appended to acoustic features with an HMM recognizer, scored on isolated words, 3 of 3; continuous sentences 0 of 3. No record from 1997 to early 2000 in the collection is a recognizer with measured internal articulation.
- State of the art: 22.5% phone error, MOCHA msak0, acoustic features plus measured EMA, as re-reported in [[4]](#ref-4); next 23.7% [[12]](#ref-12) (32.2% without EMA).
- Read: [[2]](#ref-2), [[3]](#ref-3), [[10]](#ref-10) (abstract), [[9]](#ref-9), [[5]](#ref-5), [[11]](#ref-11), [[12]](#ref-12), [[4]](#ref-4). Known-item recall: 1 of 1 recognizer with measured articulation that the target cites and that has a record in the collection (1.0).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wrench, A. A., Richmond, K. “Continuous Speech Recognition Using Articulatory Data.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 4, 145-148. doi:[10.21437/ICSLP.2000-772](https://doi.org/10.21437/ICSLP.2000-772). Target. [wiki: isca-wrench00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wrench00_icslp/article.md)
2. <a id="ref-2"></a>Zlokarnik, I. “Experiments with an articulatory speech recognizer.” *3rd European Conference on Speech Communication and Technology (Eurospeech 1993)*, 1993, 2215-2218. doi:[10.21437/Eurospeech.1993-497](https://doi.org/10.21437/Eurospeech.1993-497). Prior; speaker-dependent recognition of 165 German nonsense words with EMA tongue and jaw coils added to acoustics (Table 1).
3. <a id="ref-3"></a>Soquet, A., Saerens, M., Lecuit, V. “Complementary cues for speech recognition.” *Proceedings of the 14th International Congress of Phonetic Sciences (ICPhS 1999)*, 1999, 1645-1648. <https://www.internationalphoneticassociation.org/icphs-proceedings/ICPhS1999/papers/p14_1645.pdf> Prior; one speaker, 1536 CVCV words, speaker-dependent HMM (Sec. 3).
4. <a id="ref-4"></a>Canevari, C., Badino, L., Fadiga, L. “A new Italian dataset of parallel acoustic and articulatory data.” *Interspeech 2015*, 2015, 2152-2156. doi:[10.21437/Interspeech.2015-485](https://doi.org/10.21437/Interspeech.2015-485). Later; Table 3 re-reports the group's earlier msak0 result with measured EMA added to acoustic features. [later] [wiki: isca-canevari15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-canevari15_interspeech/article.md)
5. <a id="ref-5"></a>Uraga, E., Hain, T. “Automatic Speech Recognition Experiments with Articulatory Data.” *Interspeech 2006 - ICSLP*, 2006, 353-356. doi:[10.21437/Interspeech.2006-120](https://doi.org/10.21437/Interspeech.2006-120). Later; MOCHA fsew0 phone recognition from EMA, EPG and EGG against MFCC. [later] [wiki: isca-uraga06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uraga06_interspeech/article.md)
6. <a id="ref-6"></a>Zlokarnik, I. “Adding articulatory features to acoustic features for automatic speech recognition.” *Journal of the Acoustical Society of America (129th ASA Meeting abstract 1aSC38)*, 1995, 97(5 Suppl.), 3246. doi:[10.1121/1.411699](https://doi.org/10.1121/1.411699). Prior; speaker-independent isolated-word recognition, values from the target's account (Sec. 1).
7. <a id="ref-7"></a>Duchnowski, P., Meier, U., Waibel, A. “See me, hear me: integrating automatic speech recognition and lip-reading.” *3rd International Conference on Spoken Language Processing (ICSLP 1994)*, 1994, 547-550. doi:[10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139). Prior; lip images added to acoustics on continuous spelling. [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
8. <a id="ref-8"></a>Dupont, S., Luettin, J. “Using the multi-stream approach for continuous audio-visual speech recognition: experiments on the M2VTS database.” *5th International Conference on Spoken Language Processing (ICSLP 1998)*, 1998. doi:[10.21437/ICSLP.1998-276](https://doi.org/10.21437/ICSLP.1998-276). Prior; continuous audio-visual recognition, cited by the target (Sec. 6.4). [wiki: isca-dupont98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-dupont98_icslp/article.md)
9. <a id="ref-9"></a>Frankel, J., Richmond, K., King, S., Taylor, P. “An automatic speech recognition system using neural networks and linear dynamic models to recover and model articulatory traces.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 4, 254-257. doi:[10.21437/ICSLP.2000-799](https://doi.org/10.21437/ICSLP.2000-799). Concurrent; same corpus, phone classification with real EMA and cepstra. [concurrent] [wiki: isca-frankel00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-frankel00_icslp/article.md)
10. <a id="ref-10"></a>Wrench, A. A., Hardcastle, W. J. “A multichannel articulatory speech database and its application for automatic speech recognition.” *5th Seminar on Speech Production: Models and Data*, 2000, 305-308. <https://www.phonetik.uni-muenchen.de/institut/veranstaltungen/SPS5/abstracts/03_abs.html> Concurrent; same group, articulatory-only phone recognition on MOCHA, below the acoustic vector, no fusion. [concurrent]
11. <a id="ref-11"></a>Molina, C., Lee, S., Narayanan, S., Becerra Yoma, N. “A study of the effectiveness of articulatory strokes for phonemic recognition.” *Interspeech 2011*, 2011, 2513-2516. doi:[10.21437/Interspeech.2011-643](https://doi.org/10.21437/Interspeech.2011-643). Later; MOCHA phoneme recognition with EMA-derived features appended to MFCC. [later] [wiki: isca-molina11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-molina11_interspeech/article.md)
12. <a id="ref-12"></a>Canevari, C., Badino, L., Fadiga, L., Metta, G. “Relevance-weighted-reconstruction of articulatory features in deep-neural-network-based acoustic-to-articulatory mapping.” *Interspeech 2013*, 2013, 1297-1301. doi:[10.21437/Interspeech.2013-346](https://doi.org/10.21437/Interspeech.2013-346). Later; MOCHA msak0 DNN-HMM phone recognition with MFCC plus measured EMA. [later] [wiki: isca-canevari13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-canevari13_interspeech/article.md)

## Materials

Data behind this review. Full texts of the papers are not included.

- [`review.md`](review.md): the review text (source)
- [`refs.bib`](refs.bib): references (BibTeX)
- [`slots.json`](slots.json): for each of the 13 components: this paper's choice, field practice, number of matching papers, verdict
- [`figures.json`](figures.json): figure definitions
- [`evaluation.md`](evaluation.md): independent evaluation by a second reviewer
- [`triage.md`](triage.md): how each evaluation finding was checked against the sources and resolved
- [`process/log.json`](process/log.json): process record: each step, who did it (reader, script, writer, evaluator), when, the checks run and the input versions
- [`process/notes.json`](process/notes.json): reading notes on the target and comparator papers: claims, numbers, conditions and what is not stated, with locations
- [`process/plan.json`](process/plan.json): plan: which components the paper changes and the topics it is compared on
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M05/measured-articulation-added-to-acoustic-recognition.csv`](../../components/M05/measured-articulation-added-to-acoustic-recognition.csv): M05 topic "measured-articulation-added-to-acoustic-recognition", every candidate paper with its decision (7329 slot-filled, 210 pattern match, usual design in 3, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Adaptation for Soft Whisper Recognition Using a Throat Microphone](../adaptation-for-soft-whisper-recognition-using-a-throat-microphone/) (2004). Paired-channel training data and stacked adaptation are standard; the evaluation is behind: quiet room only, about 420 test words, recipe chosen on test.
- [Session Independent Non-Audible Speech Recognition Using Surface Electromyography](../session-independent-non-audible-speech-recognition-using-surface-electromyography/) (2005). Held-out-session sEMG testing with session pooling and adaptation is ahead for its time; the audible vs non-audible test is new but confounded with recording block.
- [Towards Continuous Speech Recognition Using Surface Electromyography](../towards-continuous-speech-recognition-using-surface-electromyography/) (2006). Continuous phone HMMs and a trigram LM are new to sEMG but standard; one speaker, one session (evaluation, behind); 86.8% to 32.0% WER mixes features with a test-tuned delay.
- [A Wireless Brain-Machine Interface for Real-Time Speech Synthesis](../a-wireless-brain-machine-interface-for-real-time-speech-synthesis/) (2009). Closed-loop formant decoding and F1/F2 output are standard: gesture-driven formant synthesis came first; one user learns vowels; hit rate lacks a chance level; no speech measured.
- [Decoding spoken words using local field potentials recorded from the cortical surface](../decoding-spoken-words-using-local-field-potentials-recorded-from-the-cortical-surface/) (2010). Micro-ECoG closed-set word decoding departs from 2009 intracortical formant decoding and clinical grids but stays standard: one patient, one split, selection on test data.
- [Classification of intended phoneme production from chronic intracortical microelectrode recordings in speech-motor cortex](../classification-of-intended-phoneme-production-from-chronic-intracortical-microelectrode-recordings-i/) (2011). 38-phoneme intracortical classification is standard: isolated-phoneme sets preceded it in EMG, one participant, no repetition; bins, not trials, were split into folds.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
