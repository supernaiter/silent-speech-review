# Brain-computer interface with language model-electroencephalography fusion for locked-in syndrome

Barry S. Oken, Umut Orhan, Brian Roark, Deniz Erdogmus, Andrew Fowler, Aimee Mooney, Betts Peters, Meghan Miller, Melanie B. Fried-Oken. *Neurorehabilitation and Neural Repair*, 28(4):387–394, 2014. [doi:10.1177/1545968313516867](https://doi.org/10.1177/1545968313516867)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Attend a cued target letter in RSVP | Cued target attention |  | ● Standard (Calibration targets shown before each sequence.) |
| M02 Teacher signal | Target and non-target labels | Target and non-target labels |  | ● Standard (No auxiliary training target.) |
| M03 Train / calibrate | Per-session calibration, 75 sequences | Per-session calibration |  | ● Standard (Same scheme as the 2012 prototype; selection data for the threshold not stated.) |
| M04 Use-time act | RSVP, 28 symbols at 2.5 per s, 1 to 4 sequences | P300 matrix; RSVP in the group's prototype |  | ● Standard (Gaze-independent single-letter display carried over from the group's prototype.) |
| M05 Sensing | 16-channel scalp EEG, active electrodes | Scalp EEG |  | ● Standard (Home recordings; blink handling offline only.) |
| M06 Decoding | RDA scores fused with the prior, threshold stopping | Naive Bayes fusion with dynamic stopping |  | ● Standard (Same fusion as the 2012 prototype; threshold and maximum sequences not stated.) |
| M07 Runtime aids | 6-gram character model fused as prior | n-gram model fused into the letter decision | 10 of 33 | ● Standard (10 of 33 prior spelling studies fuse an n-gram model into the decision, the group's own among them.) |
| M08 Output | Letters of a copied target word | Letters |  | ● Standard (Copy-spelling only.) |
| M09 Confirmation | Decision screen, 1 s, no confirmation | Selection shown without confirmation |  | ● Standard (Same as the prototype.) |
| M10 Correction | Delete symbol | Delete or backspace symbol |  | ● Standard (Errors corrected by the user.) |
| M11 Eval reference | Target words graded by predictability, 5 levels | Copy-spelling of given text |  | ● Standard (Levels drawn from the training corpus and confounded with order and survivors.) |
| M12 Evaluation | No condition without the language model | Condition without the language model | 12 of 18 | ▼ Behind (12 of 18 prior language-assisted BCI spellers report it, 4 online; Ryan 2011 and Orhan 2011 read.) |
| M13 Hardware & limits | Home sessions, 45 min set-up | Home use by single ALS users in prior work |  | ● Standard (Six LIS completers at home; one ALS user at home for 2.5 years before.) |

</details>

## Verdict

The paper [[1]](#ref-1) presents EEG and character language-model fusion (M07) as new for spelling in locked-in syndrome (LIS), but the group's 2012 RSVP Keyboard [[2]](#ref-2) had already typed online with one locked-in user, and 10 of 33 earlier spelling studies fused an n-gram model into the letter decision (Appendix); M07 is standard. What it adds is cohort size: six people with LIS, which the target defines by function, completed copy-spelling with fusion at home, where earlier language-assisted spellers report one such user (Appendix) and home BCI use had been shown in one man with ALS [[3]](#ref-3). Evaluation (M12) is behind: 12 of 18 earlier language-assisted BCI spellers measured a condition without the language model, 4 online, including a counterbalanced test [[4]](#ref-4); the group's own 2011 test compared fusion with EEG alone [[5]](#ref-5); this paper has none. Its Discussion credits low error at the lower levels to "the strong contribution of the language model", so 1.8 correct characters per minute for LIS users at level 1 (Table 2) measures the fused system, not the fusion.

## Against the field, component by component

### M07 Lexicon and language model: n-gram fused into the letter decision

**Usual approach:** Of 33 spelling studies first public before 2013-06-26, 10 fused an n-gram model into the letter decision, 7 offered word completion, prediction or dictionary selection, 5 are unclassified (Appendix). Speier et al. fused a trigram model by naive Bayes [[6]](#ref-6); the group's prototype fused a 6-gram model from NY Times Gigaword text [[2]](#ref-2). The target reuses that model and fusion (refs 26, 30).

**State of the art:** Any signal: Jude et al. (2026) [later], intracortical attempted typing with a 5-gram model, 110 characters per minute at 1.6% word error, one participant with spinal cord injury (47 with ALS) [[7]](#ref-7). LIS-type user: Metzger et al. (2022) [later], ECoG, 1,152-word vocabulary, 29.4 characters per minute at 6.13% character error after pontine stroke [[8]](#ref-8). Non-invasive, ALS at home: 9.90 selections per minute at 95.64% accuracy [[9]](#ref-9). The target's LIS completers reached 1.8 correct characters per minute at level 1, where each target letter is at least 5 times as likely as the next (Table 2).

The Introduction says current systems "do not integrate a language model with signal detection" and cites only word completion after the classifier decision (ref. 22) [[4]](#ref-4); Speier et al. [[6]](#ref-6), first public two years earlier, goes uncited. The Discussion's "For the first time, we have demonstrated the utility of fusion" in LIS is met by its own ref. 26, where "two healthy subjects and one locked-in subject typed some sentences" in real time [[2]](#ref-2) (Appendix). Verdict: standard; fusion was published at least 10 times before (Appendix).

### M12 Evaluation: no condition without the language model

**Usual approach:** Of 18 language-assisted BCI spellers first public before 2013-06-26, 12 report an improvement over a method without a language model, 4 online (Appendix; 9 only from Table 1 of [[10]](#ref-10)). Ryan et al. had 24 able-bodied users copy one 58-character sentence with and without prediction, counterbalanced: 12 min 43 s against 20 min 20 s [[4]](#ref-4).

**State of the art:** Mainsah et al. (2015) [later]: online, order randomised, ten ALS participants, dynamic stopping with and without a language model: 76.39% against 75.40% accuracy, not significant [[11]](#ref-11).

Completers fell from 6 to 4 to 2 over levels 1 to 3 (Table 2), so the drop from 1.8 to 0.4 correct characters per minute mixes predictability with order, word set and who remained; the rate's denominator is not stated. Mastery phrases came from the corpus that trained the model (§ Methods). The authors name the gap: comparing "with and without fused language models" is future work (§ Discussion). Verdict: behind: 12 of 18 earlier studies meet the condition (Appendix); those read include Ryan et al. online and the group's own offline test against a 0-gram (EEG only) model [[5]](#ref-5).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Attend a cued target letter in RSVP | Cued target attention | – | standard |
| M02 Training-only supervision | Target and non-target labels | Target and non-target labels | – | standard |
| M03 Training and adaptation | Per-session calibration, 75 sequences | Per-session calibration | – | standard |
| M04 Use-time action | RSVP, 28 symbols at 2.5 per s, 1 to 4 sequences | P300 matrix; RSVP in the group's prototype | – | standard |
| M05 Sensors | 16-channel scalp EEG, active electrodes | Scalp EEG | – | standard |
| M06 Processing and decoding | RDA scores fused with the prior, threshold stopping | Naive Bayes fusion with dynamic stopping | – | standard |
| M07 Lexicon and LM | 6-gram character model fused as prior | n-gram model fused into the letter decision (confirmed 10) | Intracortical typing with a 5-gram model, 110 characters/min (2026) [[7]](#ref-7) | standard |
| M08 Output | Letters of a copied target word | Letters | – | standard |
| M09 Confirmation | Decision screen, 1 s, no confirmation | Selection shown without confirmation | – | standard |
| M10 Correction | Delete symbol | Delete or backspace symbol | – | standard |
| M11 Reference construction | Target words graded by predictability, 5 levels | Copy-spelling of given text | – | standard |
| M12 Evaluation | No condition without the language model | Condition without the language model (confirmed 12) | Online, randomised order, ten ALS users: no significant gain from the language model (2015) [[11]](#ref-11) | behind |
| M13 Device and cost | Home sessions, 45 min set-up | Home use by single ALS users in prior work | – | standard |

## Where the claims outrun the evidence

- The Discussion calls correct characters per minute "not markedly different than those reported in other systems" (§ Discussion) without a value or a reference.
- "Only 1-4 target letter presentations" (§ Discussion) is the configured range, not a measured one.
- The Abstract's Conclusions single out incomplete LIS, but Table 1 types all nine enrolled, not the six completers; the authors list medication, ventilators and small samples as open confounds (§ Discussion).

## What the field needs next

- M07, M12: online sessions in LIS users with the language model on and off on the same words, counterbalanced, as Ryan et al. ran in able-bodied users [[4]](#ref-4).
- M04: the newer version showing only likely characters (§ Discussion) against full 28-symbol sequences.
- M11: mastery levels in randomised order.

## Questions for the authors

- What threshold and maximum sequence count were used, and was the prior flattened as in 2012?
- Over whom are correct characters per minute averaged in Table 2, and are AUCs weighted by session or by participant?
- What did each participant reach, and which LIS types completed?
- Were mastery phrases or their source sentences in the training text?

## Appendix: literature search

Setting, the same for both topics and for the published spelling-language-assistance table: text entry by spelling, any signal type, systems built or tested; reviews and corpora excluded; versions merged by title, and the two 2013 Ulas and Cetin reports, with the same subjects and result, merged as one experiment. LIS as the target defines it, by function; users with LIS or ALS are counted together. Target first public 2013-12 (online 2013-12-26); prior = first public before 2013-06-26; [concurrent] 2013-06-26 to 2014-06-26; [later] after. Candidates: the published curated list; a term search of each paper's text for speller terms and language-model terms (language model, n-gram, trigram, bigram, predictive text or spelling, word prediction, word completion, autocomplete, Bayesian fusion, prior probability, dictionary-driven, T9), 525 unique studies, 261 study records with language-model terms; all 40 dated up to 2015 decided: target 1, included 5 (spelled-letter recognition from lip video), excluded 34 (reviews or surveys 11, speech-synthesis, phoneme, word or perception decoders 9, speech or lip recognizers, corpora and tracking 8, other non-spelling studies 4, [later] spellers 2); the target's reference list (Ryan 2011, Orhan 2012, Farwell 1988, Blankertz 2006, Krusienski 2008, Treder 2010, Brunner 2010, and Roark 2013, a same-group switch-scanning keyboard); Table 1 and Section 1 of [[10]](#ref-10) (11 further studies after merging, plus Volosyak 2009 and Höhne 2011); the reference list of Orhan 2012 (Orhan 2011 and Hild 2011, same group); and that of Ryan 2011 (Sellers 2010 and Vaughan 2006, home use). Prior population: 33 studies. [Concurrent] language-assisted spellers, not counted as prior: 6, among them [[12]](#ref-12).

- M07 spelling-language-assistance (published table, appended). Inclusion rule: the setting above; design compared: use-time language assistance. Slot-filled 119 unique studies (published table). Prior designs, of 33: n-gram model in the letter decision 10 (read: [[6]](#ref-6), [[2]](#ref-2), [[5]](#ref-5); Hild 2011 is the first RSVP Keyboard demonstration); word completion, prediction or dictionary selection 7 (read: [[4]](#ref-4), [[13]](#ref-13)); letter-frequency layout 1 (Volosyak 2009); language model in switch scanning 1 (Roark 2013); recognizer language model or lexicon 2; none found or stated 7 (five lip-video letter recognizers; home BCI use in [[3]](#ref-3) and Vaughan 2006); unclassified 5 (Farwell 1988, Blankertz 2006, Krusienski 2008, Treder 2010, Brunner 2010). Users with LIS or ALS among the 18 language-assisted BCI spellers: 1 [[2]](#ref-2); Ryan et al. state that predictive spellers had been used in-home with ALS patients, without a source. Known-item recall of the published table: 1.0. State of the art: the published table's [[7]](#ref-7); also read: [[8]](#ref-8), [[9]](#ref-9).
- M12 spelling-language-model-contribution-test. Inclusion rule: language-assisted BCI spellers in the setting above, first public before 2013-06-26; design compared: a condition without the language model, online or offline. Slot-filled 6960; study-record term search 19 unique studies; text term search 104 further study records; all 12 dated up to 2014 decided (target 1, 11 speech or lip recognizers excluded); known-item recall 1.0 over 4 later language-assisted spellers. Prior population 18 (5 read), 2 unclassified (Volosyak 2009, Hild 2011): comparison reported 12 (online 4, offline 8; read: Ryan 2011, Speier 2012, Orhan 2011), none 4 (Lee 2011, D'albis 2012, Orhan 2012, and Höhne 2011, whose gain is estimated, not measured). Of 30 excerpts drawn from the text term search, 0 show a spelling system. State of the art read: [[11]](#ref-11), [[9]](#ref-9).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Oken, B. S., Orhan, U., Roark, B., Erdogmus, D., Fowler, A., Mooney, A., et al. “Brain-computer interface with language model-electroencephalography fusion for locked-in syndrome.” *Neurorehabilitation and Neural Repair*, 2014, 28(4), 387–394. doi:[10.1177/1545968313516867](https://doi.org/10.1177/1545968313516867). Target. [wiki: pmc-3989447-rsvpkbci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3989447-rsvpkbci/article.md)
2. <a id="ref-2"></a>Orhan, U., Hild, K. E., Erdogmus, D., Roark, B., Oken, B., Fried-Oken, M. “RSVP Keyboard: An EEG based typing interface.” *Proceedings of the IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2012, 645–648. doi:[10.1109/ICASSP.2012.6287966](https://doi.org/10.1109/ICASSP.2012.6287966). Prior, same group; RSVP Keyboard with a 6-gram character model fused into the letter decision; two healthy subjects and one locked-in subject typing online; target ref. 26.
3. <a id="ref-3"></a>Sellers, E. W., Vaughan, T. M., Wolpaw, J. R. “A brain-computer interface for long-term independent home use.” *Amyotrophic Lateral Sclerosis*, 2010, 11(5), 449–455. doi:[10.3109/17482961003777470](https://doi.org/10.3109/17482961003777470). Prior; P300 BCI used at home by one man with ALS for over 2.5 years.
4. <a id="ref-4"></a>Ryan, D. B., Frye, G. E., Townsend, G., Berry, D. R., Mesa-G, S., Gates, N. A., et al. “Predictive spelling with a P300-based brain-computer interface: increasing the rate of communication.” *International Journal of Human-Computer Interaction*, 2011, 27(1), 69–84. doi:[10.1080/10447318.2011.535754](https://doi.org/10.1080/10447318.2011.535754). Prior; P300 speller with and without word prediction, 24 able-bodied users online, counterbalanced; target ref. 22.
5. <a id="ref-5"></a>Orhan, U., Erdogmus, D., Roark, B., Purwar, S., Hild, K. E., Oken, B., et al. “Fusion with language models improves spelling accuracy for ERP-based brain computer interface spellers.” *Annual International Conference of the IEEE Engineering in Medicine and Biology Society (EMBC)*, 2011, 5774–5777. doi:[10.1109/IEMBS.2011.6091429](https://doi.org/10.1109/IEMBS.2011.6091429). Prior, same group; offline comparison of n-gram orders including a 0-gram (EEG only) model, two healthy subjects; cited by target ref. 26.
6. <a id="ref-6"></a>Speier, W., Arnold, C., Lu, J., Taira, R. K., Pouratian, N. “Natural language processing with dynamic classification improves P300 speller accuracy and bit rate.” *Journal of Neural Engineering*, 2012, 9(1), 016004. doi:[10.1088/1741-2560/9/1/016004](https://doi.org/10.1088/1741-2560/9/1/016004). Prior; trigram character model fused into the P300 letter decision by naive Bayes, compared offline with a uniform prior, six healthy users.
7. <a id="ref-7"></a>Jude, J. J., Levi-Aharoni, H., Acosta, A. J., Allcroft, S. B., Nicolas, C., Lacayo, B. E., et al. “Restoring rapid natural bimanual typing with a neuroprosthesis after paralysis.” *Nature Neuroscience*, 2026, 29(10), 2613–2622. doi:[10.1038/s41593-026-02218-y](https://doi.org/10.1038/s41593-026-02218-y). Later; state of the art of the published spelling-language-assistance table: intracortical attempted typing with a 5-gram language model. [later] [wiki: pmc-13633126-bitype](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13633126-bitype/article.md)
8. <a id="ref-8"></a>Metzger, S. L., Liu, J. R., Moses, D. A., Dougherty, M. E., Seaton, M. P., Littlejohn, K. T., et al. “Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis.” *Nature Communications*, 2022, 13, 6510. doi:[10.1038/s41467-022-33611-3](https://doi.org/10.1038/s41467-022-33611-3). Later; ECoG spelling with a language model by a participant with anarthria after pontine stroke. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa) [wiki: pmc-9643551-bravospelling](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9643551-bravospelling/article.md)
9. <a id="ref-9"></a>Speier, W., Chandravadia, N., Roberts, D., Pendekanti, S., Pouratian, N. “Online BCI typing using language model classifiers by ALS patients in their homes.” *Brain-Computer Interfaces*, 2017, 4(1-2), 114–121. doi:[10.1080/2326263X.2016.1252143](https://doi.org/10.1080/2326263X.2016.1252143). Later; P300 6 x 6 matrix with a particle-filter language model, six patients (five ALS) at home, five online; offline comparison without the language model. [later]
10. <a id="ref-10"></a>Speier, W., Arnold, C., Pouratian, N. “Integrating language models into classifiers for BCI communication: a review.” *Journal of Neural Engineering*, 2016, 13(3), 031002. doi:[10.1088/1741-2560/13/3/031002](https://doi.org/10.1088/1741-2560/13/3/031002). Later review; Table 1 lists 28 language-assisted BCI spelling studies with subjects, online or offline, and the improvement over a method without a language model. [later] [wiki: pmc-5495144-lmbci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5495144-lmbci/article.md)
11. <a id="ref-11"></a>Mainsah, B. O., Collins, L. M., Colwell, K. A., Sellers, E. W., Ryan, D. B., Caves, K., et al. “Increasing BCI communication rates with dynamic stopping towards more practical use: an ALS study.” *Journal of Neural Engineering*, 2015, 12(1), 016013. doi:[10.1088/1741-2560/12/1/016013](https://doi.org/10.1088/1741-2560/12/1/016013). Later; online, randomised order, ten ALS participants, dynamic stopping with and without a language model. [later]
12. <a id="ref-12"></a>Orhan, U., Erdogmus, D., Roark, B., Oken, B., Fried-Oken, M. “Offline analysis of context contribution to ERP-based typing BCI performance.” *Journal of Neural Engineering*, 2013, 10(6), 066003. doi:[10.1088/1741-2560/10/6/066003](https://doi.org/10.1088/1741-2560/10/6/066003). Concurrent, same group; offline comparison of language-model orders including a 0-gram (EEG only) model, two healthy users. [concurrent]
13. <a id="ref-13"></a>Höhne, J., Schreuder, M., Blankertz, B., Tangermann, M. “A novel 9-class auditory ERP paradigm driving a predictive text entry system.” *Frontiers in Neuroscience*, 2011, 5, 99. doi:[10.3389/fnins.2011.00099](https://doi.org/10.3389/fnins.2011.00099). Prior; auditory ERP speller with T9 word prediction, twelve healthy users online.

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
- [`components/M07/spelling-language-assistance.csv`](../../components/M07/spelling-language-assistance.csv): M07 topic "spelling-language-assistance", every candidate paper with its decision (119 slot-filled, 0 pattern match, usual design in 4, 2 read in full)
- [`components/M12/spelling-language-model-contribution-test.csv`](../../components/M12/spelling-language-model-contribution-test.csv): M12 topic "spelling-language-model-contribution-test", every candidate paper with its decision (6960 slot-filled, 19 pattern match, usual design in 12, 8 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Across-speaker Articulatory Normalization for Speaker-independent Silent Speech Recognition](../across-speaker-articulatory-normalization-for-speaker-independent-silent-speech-recognition/) (2014). Speaker-independent tongue-and-lip tracking reached near speaker-dependent accuracy (95.90% on 12 phrases) with no earlier match on this task, but the speech was audible and the baseline unmatched.
- [Decoding spectrotemporal features of overt and covert speech from the human cortex](../decoding-spectrotemporal-features-of-overt-and-covert-speech-from-the-human-cortex/) (2014). Overt-trained ECoG decoding of covert reading, spectral outputs and the overt-recording covert reference are standard; DTW-aligned rest reaches r 0.30 vs covert 0.34.
- [Direct classification of all American English phonemes using signals from functional speech motor cortex](../direct-classification-of-all-american-english-phonemes-using-signals-from-functional-speech-motor-co/) (2014). Phoneme-onset events within words are ahead as a protocol; full-inventory classification predates it (Brumberg 2011); the 36% headline is consonants only, on hand-labelled onsets.
- [Joint Spatial-Spectral Feature Space Clustering for Speech Activity Detection from ECoG Signals](../joint-spatial-spectral-feature-space-clustering-for-speech-activity-detection-from-ecog-signals/) (2014). First ECoG detector scored against the timing of spoken speech (98.8%, one patient); the figure is a speech-window hit rate with no false-alarm rate, and every setting was picked on the scored folds.
- [Neural decoding of single vowels during covert articulation using electrocorticography](../neural-decoding-of-single-vowels-during-covert-articulation-using-electrocorticography/) (2014). Covert isolated-vowel decoding, per-electrode SVM maps and uncorrected tests are standard; the one robust Broca beta result contradicts the abstract.
- [Robust Articulatory Speech Synthesis using Deep Neural Networks for BCI Applications](../robust-articulatory-speech-synthesis-using-deep-neural-networks-for-bci-applications/) (2014). Trailed a GMM baseline on phones and matched it for listeners on clean EMA, but degraded far less under added input noise, a first; one speaker and synthetic noise only.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
