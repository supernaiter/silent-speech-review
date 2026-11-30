# Neural decoding of single vowels during covert articulation using electrocorticography

Ikeda, Shibata, Nakano, Okada, Tsuyuguchi, Ikeda, Kato. Frontiers in Human Neuroscience 8:125, 2014. [doi:10.3389/fnhum.2014.00125](https://doi.org/10.3389/fnhum.2014.00125)

## Verdict

The paper [[1]](#ref-1) uses decoding to map cortex. Its use-time action (M04), covert articulation of three isolated vowels on clinical ECoG, is standard: covert isolated vowels had been screened against rest on ECoG [[2]](#ref-2). Its decoder (M06), one linear SVM per electrode and band, is standard for its time [[3]](#ref-3). Its significance testing (M12) is behind the best comparable work: 22 significant electrode-band results from about 680 uncorrected tests at p<0.05 are fewer than the 34 expected by chance (inference; Fig. 1, Tables 3 and 5), so the maps do not separate from false positives. The Broca's-area conclusion rests on non-significant results at five electrodes in two subjects and on a contrast with an overt-task finding [[3]](#ref-3), and does not hold as stated.

## Against the field, component by component

### M04 Use-time action: isolated covert vowels, no control condition

**Usual approach:** of 7 intracranial speech decoders first public before 2013-09, 5 decode overt or attempted production and 2 covert production: vowels in covert words with an overt condition [[3]](#ref-3), and covert 'oo', 'ah', 'eh', 'ee' against rest [[2]](#ref-2) (Appendix). The target uses one covert vowel per trial, three vowels, 90 trials per subject, without rest or overt trials (Sec. 2.2).

**State of the art:** Zhao et al. (2026) [later] decode imagined syllables from high-density ECoG in nine participants with checks of silence, median 80.4% against 16.7% chance [[4]](#ref-4); the target's best electrode reaches 46.7% against 33.3% (Table 3).

The authors credit EEG vowel imagery [[5]](#ref-5) (via the target's citation) and claim only localization (Sec. 1). What it adds, cross-validated classification among covert isolated vowels (0 of 7 priors, Appendix), comes without a control condition, as the authors concede (Sec. 5); Leuthardt's group recorded rest, Zhao's verified silence. Cue letters differ per class and decoding starts 300 ms after a 200 ms cue (Sec. 2.2, 2.4); a window free of visual information is an assumption, as the authors say (Sec. 5). Repetition: four subjects, one run each. Verdict: standard.

### M06 Decoding: one linear SVM per electrode and band

**Usual approach:** both covert intracranial priors analyse one electrode at a time and report the best location (2 of 2, confirmed, Appendix) [[3]](#ref-3), [[2]](#ref-2). The target keeps this with a linear SVM on 70–110 Hz power, repeated for theta, alpha and beta (Sec. 2.4, 2.5, 4).

**State of the art:** joint multi-electrode input: 80.4% with a ResNet-34 in 2026 [[4]](#ref-4) [later]; five overt vowels at 93% from unit populations in 11 patients [[6]](#ref-6). The target sits 8.9 to 13.4 points above chance, the 2026 decoder 63.7 points with twice the classes (inference).

The band analysis undercuts the map: in beta, Broca's-area electrode 26 of Subject 4 reaches 55.6%, the best accuracy in the paper, and the right amygdala and hippocampus reach 47.8% and 50.0% (Table 5); the amygdala and hippocampus go undiscussed (Sec. 4). Verdict: standard.

### M12 Evaluation: per-electrode tests without correction

**Usual approach:** an uncorrected per-site or best-site threshold, 4 of 7 priors (pattern match, Appendix), as in Pei's bootstrap at the best location [[3]](#ref-3). The target tests each of 170 electrodes (Fig. 1) at p<0.05 in four bands (Sec. 2.5).

**State of the art:** Zhao et al. (2026) [later] select electrodes with Benjamini–Hochberg correction and set chance with shuffled-label models [[4]](#ref-4).

3 of 7 priors correct for multiple tests (Appendix): Bonferroni-corrected binomial tests [[7]](#ref-7) and, the best comparable work, false-discovery-rate control over units and vowels [[6]](#ref-6). For the target, 680 tests at 0.05 give about 34 false positives, 8.5 per band, against 9 reported in high gamma and 22 overall; seven of the nine sit at 42.2%, 38 of 90 trials, the lowest passing count (inference). Fold stratification and seed are not stated (Sec. 2.5). Verdict: behind the best comparable work, not the typical prior.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Same cued covert run as test | No separate training-time action | – | standard |
| M02 Training-only supervision | None; labels from displayed vowel | No training-only signal | – | standard |
| M03 Training and adaptation | Per-subject SVM; z-scores from training trials | Per-subject training | – | standard |
| M04 Use-time action | One covert vowel per trial, 3 vowels, no rest or overt trials | Overt or attempted production; covert in 2 of 7 (pattern match 5) | [[4]](#ref-4) (2026): 80.4% median imagined syllables, HD-ECoG | standard |
| M05 Sensors | Clinical grids, 10 mm, 170 electrodes, 4 patients | Clinical ECoG grids | – | standard |
| M06 Processing and decoding | Linear SVM per electrode and band, FFT power | Per-electrode decoding, best location (covert priors) (confirmed 2) | [[4]](#ref-4) (2026): multi-electrode, 80.4% | standard |
| M07 Lexicon and LM | None; closed three-class set | No LM, closed set | – | standard |
| M08 Output | Vowel class /a/, /i/, /u/ | Class label | – | standard |
| M09 Confirmation | None (offline) | Offline study | – | not applicable |
| M10 Correction | None (offline) | Offline study | – | not applicable |
| M11 Reference construction | Displayed letter as label; no EMG or timing check | Prompt-defined labels | – | standard |
| M12 Evaluation | 15-fold CV, p<0.05 per electrode, uncorrected over 170 electrodes and 4 bands | Uncorrected per-site threshold (pattern match 4) | [[4]](#ref-4) (2026): Benjamini-Hochberg electrode selection | behind |
| M13 Device and cost | Bedside clinical ECoG, offline, no code | Offline clinical recording | – | standard |

## Where the claims outrun the evidence

- "No electrodes over Broca's area" (Abstract) means five electrodes in two subjects, the best at 40.0% with p 0.09 (Table 4); at 90 trials, non-significance at five sites does not show absence of information (inference).
- Pei's Broca's-area result is from the overt task; covert words gave small temporal and frontal foci [[3]](#ref-3). The contrast confounds isolated versus embedded with covert versus overt; the authors concede a within-subject test is needed (Sec. 5).
- "Decoding individual vowels within words ... may be more difficult" (Sec. 4): Pei et al.'s 37.5% for four covert vowel classes against 25% chance [[3]](#ref-3) is 12.5 points above chance, inside the target's range (inference).
- The reference list gives the DaSalla 2009 entry the DOI of Crone 1998 [[5]](#ref-5).

## What the field needs next

- M12: decoding maps with false-discovery-rate or permutation family-wise control over electrodes and bands [[4]](#ref-4).
- M04: isolated and within-word vowels in the same patients, with rest trials and EMG.
- M06: a joint multi-electrode decoder against the best single electrode.

## Questions for the authors

- How many electrodes pass under shuffled labels?
- Were folds stratified by vowel, and with which seed?
- Was covert articulation confirmed by EMG or video?

## Appendix: literature search

- **M04 / intracranial-covert-isolated-vowel-task.** Inclusion rule: ledger text names an intracranial signal and a speech term; population: human intracranial decoders of produced, attempted or imagined speech, hand-screened, versions merged, first public before 2013-09; design of interest: production mode (overt, attempted, covert), isolated vowels versus words, and rest or overt conditions; attempted speech by paralysed participants counts as attempted. Ledger counts: slot-filled 5,595; pattern match 618 unique studies. Prior population: 7 decoders (Guenther 2009, Kellis 2010, Brumberg 2011, Leuthardt 2011, Pei 2011, Tankus 2012, Matthews 2012 thesis); [concurrent] Mugler 2014, Martin 2014, Bouchard 2014; Kanas 2014 date unresolved. Design counts: overt or attempted production only 5 (pattern match); covert production 2, covert isolated vowels 1, cross-validated classification among covert isolated vowels 0, rest condition with covert trials 1, overt condition on the same items 2 (confirmed). Cross-signal precedent outside the ledger, cited by the target: [[5]](#ref-5). All years, full-text mentions over 618: covert production 248, rest or control condition 77, isolated vowels 46. Read in full: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4). Known-item recall 1.0.
- **M06 / intracranial-speech-unit-classification** (published table, reused). Inclusion rule: ledger text names an intracranial signal with phonemes, vowels, consonants or syllables; design of interest: decoding from each electrode separately versus several electrodes jointly. Ledger counts: slot-filled 7,345; pattern match 101 unique studies; published usual approach multi-electrode decoding 2 of 3 studies before 2011. Population above: single-electrode decoding mentioned in 2 of 7, multi-electrode decoding in 2 of 7 (pattern match); per-electrode analysis in 2 of 2 covert priors (confirmed). Read in full: [[3]](#ref-3), [[6]](#ref-6), [[4]](#ref-4). Known-item recall 0.33.
- **M12 / intracranial-electrode-wise-significance-correction.** Inclusion rule: same pattern and population; design of interest: correction for multiple comparisons when decoding or tuning significance is tested across many electrodes, units or classes; a correction discussed and declined counts as uncorrected. Ledger counts: slot-filled 6,960; pattern match 618 unique studies. Population above: correction applied 3 of 7 (Brumberg 2011, Tankus 2012, Matthews 2012 thesis), uncorrected 4 of 7 (Guenther 2009, correction declined; Kellis 2010; Leuthardt 2011; Pei 2011) (pattern match). All years, full-text mentions over 618: multiple-comparison correction 266, permutation or shuffle null 275, binomial or theoretical chance 50. Read in full: [[7]](#ref-7), [[6]](#ref-6), [[3]](#ref-3), [[4]](#ref-4). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [neural-decoding-of-single-vowels-during-covert-articulation-using-electrocorticography.bib](neural-decoding-of-single-vowels-during-covert-articulation-using-electrocorticography.bib).

1. <a id="ref-1"></a>Ikeda, S., Shibata, T., Nakano, N., Okada, R., Tsuyuguchi, N., Ikeda, K., et al. “Neural decoding of single vowels during covert articulation using electrocorticography.” *Frontiers in Human Neuroscience*, 2014, 8, 125. doi:[10.3389/fnhum.2014.00125](https://doi.org/10.3389/fnhum.2014.00125). Target. Published article (PMC3945950). [wiki: pmc-3945950-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3945950-covertvowel/article.md) [wiki: pmc-3945950-covertvowl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3945950-covertvowl/article.md) [wiki: doi-10.3389-fnhum.2014.00125](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2014.00125/article.md)
2. <a id="ref-2"></a>Leuthardt, E. C., Gaona, C., Sharma, M., Szrama, N., Roland, J., Freudenberg, Z., et al. “Using the electrocorticographic speech network to control a brain-computer interface in humans.” *Journal of Neural Engineering*, 2011, 8(3), 036004. doi:[10.1088/1741-2560/8/3/036004](https://doi.org/10.1088/1741-2560/8/3/036004). Prior; deciding prior for M04 and M06 (covert isolated vowels against rest on ECoG). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/using-the-electrocorticographic-speech-network-to-control-a-brain-computer-interface-in-humans) [wiki: doi-10.1088-1741-2560-8-3-036004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-8-3-036004/article.md) [wiki: pmc-3701859-ecognetwork](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3701859-ecognetwork/article.md)
3. <a id="ref-3"></a>Pei, X., Barbour, D. L., Leuthardt, E. C., Schalk, G. “Decoding vowels and consonants in spoken and imagined words using electrocorticographic signals in humans.” *Journal of Neural Engineering*, 2011, 8(4), 046028. doi:[10.1088/1741-2560/8/4/046028](https://doi.org/10.1088/1741-2560/8/4/046028). Prior; deciding prior for M04, M06 and M12 (covert vowels in words, per-electrode decoding). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-vowels-and-consonants-in-spoken-and-imagined-words-using-electrocorticographic-signals-in-h) [wiki: doi-10.1088-1741-2560-8-4-046028](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-8-4-046028/article.md) [wiki: pmc-3772685-vowelcons](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3772685-vowelcons/article.md)
4. <a id="ref-4"></a>Zhao, Z., Wang, Z., Liu, Y., Qian, Y., Yin, Y., Gao, X., et al. “A neural architecture for imagined and overt speech motor dynamics.” *Nature Neuroscience*, 2026. doi:[10.1038/s41593-026-02456-0](https://doi.org/10.1038/s41593-026-02456-0). Later; state of the art for M04, M06 and M12. [later] [wiki: natneuro-02456-motordyn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/natneuro-02456-motordyn/article.md)
5. <a id="ref-5"></a>DaSalla, C. S., Kambara, H., Sato, M., Koike, Y. “Single-trial classification of vowel speech imagery using common spatial patterns.” *Neural Networks*, 2009, 22(9), 1334-1339. doi:[10.1016/j.neunet.2009.05.008](https://doi.org/10.1016/j.neunet.2009.05.008). Prior; scalp EEG classification of imagined vowels, cited by the target (Sec. 1).
6. <a id="ref-6"></a>Tankus, A., Fried, I., Shoham, S. “Structured neuronal encoding and decoding of human speech features.” *Nature Communications*, 2012, 3, 1015. doi:[10.1038/ncomms1995](https://doi.org/10.1038/ncomms1995). Prior; best comparable work for M12 (false-discovery-rate control over units and vowels); overt isolated vowels. [wiki: doi-10.1038-ncomms1995](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-ncomms1995/article.md)
7. <a id="ref-7"></a>Brumberg, J. S., Wright, E. J., Andreasen, D. S., Guenther, F. H., Kennedy, P. R. “Classification of intended phoneme production from chronic intracortical microelectrode recordings in speech-motor cortex.” *Frontiers in Neuroscience*, 2011, 5, 65. doi:[10.3389/fnins.2011.00065](https://doi.org/10.3389/fnins.2011.00065). Prior; M12 (Bonferroni-corrected binomial tests per phoneme); attempted speech, one locked-in participant. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/classification-of-intended-phoneme-production-from-chronic-intracortical-microelectrode-recordings-i) [wiki: doi-10.3389-fnins.2011.00065](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2011.00065/article.md) [wiki: pmc-3096823-phonintent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3096823-phonintent/article.md) [wiki: pmc-3096823-phoneme-intracortical](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3096823-phoneme-intracortical/article.md)
