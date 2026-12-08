# Brain-computer interface with language model-electroencephalography fusion for locked-in syndrome

Barry S. Oken, Umut Orhan, Brian Roark, Deniz Erdogmus, Andrew Fowler, Aimee Mooney, Betts Peters, Meghan Miller, Melanie B. Fried-Oken. *Neurorehabilitation and Neural Repair*, 28(4):387–394, 2014. [doi:10.1177/1545968313516867](https://doi.org/10.1177/1545968313516867)

## Verdict

The paper [[1]](#ref-1) presents EEG and character language-model fusion (M07) as new for spelling in locked-in syndrome (LIS), but it is the group's 2012 RSVP Keyboard [[2]](#ref-2), which had already typed online with one locked-in user, and 9 of 29 earlier spelling studies fused an n-gram model into the letter decision (Appendix); M07 is standard. What it adds is a cohort: six people with LIS completed copy-spelling at home, against one locked-in user among 15 earlier language-assisted BCI spellers (Appendix). Evaluation (M12) is behind: 12 of those 15 measured a condition without the language model [[3]](#ref-3), 4 online, one of them counterbalanced [[4]](#ref-4); this paper has none. Its Discussion credits low error at the lower levels to "the strong contribution of the language model", so 1.8 correct characters per minute for LIS users at level 1 (Table 2) measures the fused system, not the fusion.

## Against the field, component by component

### M07 Lexicon and language model: n-gram fused into the letter decision

**Usual approach:** Of 29 spelling studies first public before 2013-06-26, 9 fused an n-gram model into the letter decision, 6 offered word completion, prediction or dictionary selection, 5 are unclassified (Appendix). Speier et al. fused a trigram model by naive Bayes [[5]](#ref-5); the group's prototype fused a 6-gram model from NY Times Gigaword text [[2]](#ref-2). The target reuses that model and fusion (ref. 26).

**State of the art:** Speier et al. (2017) [later]: 6 × 6 P300 matrix, particle-filter language model, five ALS patients at home, none fully locked in, 9.90 characters per minute online at 95.64% accuracy [[6]](#ref-6). The target's LIS completers reached 1.8 correct characters per minute at level 1, where each target letter is at least 5 times as likely as the next (Table 2). Display and users differ, so the gap does not measure the fusion (inference).

The Abstract says no BCI for LIS had "incorporated a statistical language model during text generation", and the Introduction cites only word completion after the classifier decision (ref. 22) [[4]](#ref-4); Speier et al. [[5]](#ref-5) and 7 further fused systems in Table 1 of [[3]](#ref-3) go uncited. The Discussion's "For the first time, we have demonstrated the utility of fusion" in LIS is met by its own ref. 26, where "two healthy subjects and one locked-in subject typed some sentences" in real time [[2]](#ref-2) (Appendix). Verdict: standard; the fusion is the most common prior design, and the cohort extends one locked-in user to six.

### M12 Evaluation: no condition without the language model

**Usual approach:** Of 15 language-assisted BCI spellers first public before 2013-06-26 (Table 1 of [[3]](#ref-3)), 12 report an improvement over a method without a language model, 4 online (Appendix). Ryan et al. had 24 able-bodied users copy one 58-character sentence with and without prediction, counterbalanced: 12 min 43 s against 20 min 20 s [[4]](#ref-4).

**State of the art:** Speier et al. (2017) [later], same six patients offline: language-model classifier 10.38 against 7.53 characters per minute without it [[6]](#ref-6). The group's [concurrent] offline analysis found the 0-gram (EEG only) model worst in two healthy users [[7]](#ref-7).

Mastery levels confound predictability with order, word set and survivors. AUC and error "include only participants who successfully completed a given level" (Table 2), so the LIS fall from 1.8 to 0.4 correct characters per minute over levels 1 to 3 mixes predictability with who remained (6, 4, then 2). Mastery phrases came from the corpus that trained the model (§ Methods). The authors name the gap: comparing "with and without fused language models" is future work (§ Discussion). Verdict: behind, against the best comparable work: 12 of 15 earlier studies meet the condition (Appendix), and the best, Ryan et al., was read and ran it online.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Attend a cued target letter in RSVP | Cued target attention | – | standard |
| M02 Training-only supervision | Target and non-target labels | Target and non-target labels | – | standard |
| M03 Training and adaptation | Per-session calibration, 75 sequences | Per-session calibration | – | standard |
| M04 Use-time action | RSVP, 28 symbols at 2.5 per s, 1 to 4 sequences | RSVP Keyboard (2012 prototype) | – | standard |
| M05 Sensors | 16-channel scalp EEG, active electrodes | Scalp EEG | – | standard |
| M06 Processing and decoding | RDA scores fused with the prior, threshold stopping | Naive Bayes fusion with dynamic stopping | – | standard |
| M07 Lexicon and LM | 6-gram character model fused as prior | n-gram model fused into the letter decision (confirmed 9) | P300 matrix with a language model, ALS at home, 9.90 characters/min online (2017) [[6]](#ref-6) | standard |
| M08 Output | Letters of a copied target word | Letters | – | standard |
| M09 Confirmation | Decision screen, 1 s, no confirmation | Selection shown without confirmation | – | standard |
| M10 Correction | Delete symbol | Delete or backspace symbol | – | standard |
| M11 Reference construction | Target words graded by predictability, 5 levels | Copy-spelling of given text | – | standard |
| M12 Evaluation | No condition without the language model | Condition without the language model (confirmed 12) | Language model vs none, same patients offline, 10.38 vs 7.53 characters/min (2017) [[6]](#ref-6) | behind |
| M13 Device and cost | Home sessions, 45 min set-up | Laboratory sessions in read priors | – | standard |

## Where the claims outrun the evidence

- The Discussion calls correct characters per minute "not markedly different than those reported in other systems" (§ Discussion) without a value or a reference.
- Table 3 gives the LIS mean maximum AUC as .71, below the level-1 mean of .73 in Table 2 for the same six participants (inference: a mean of maxima is at least the mean of one value each).
- "Only 1-4 target letter presentations" (§ Discussion) is the configured range, not a measured one.
- The Conclusions single out incomplete LIS, but Table 1 types all nine enrolled, not the six completers; the authors list medication, ventilators and small samples as open confounds (§ Discussion).

## What the field needs next

- M07, M12: online sessions in LIS users with the language model on and off on the same words, counterbalanced, as Ryan et al. ran in able-bodied users [[4]](#ref-4).
- M07: the authors' proposed model from the user's own text, tested outside the training corpus.
- M04: the newer version showing only likely characters (§ Discussion) against full 28-symbol sequences.
- M11: mastery levels in randomised order.

## Questions for the authors

- What threshold and maximum sequence count were used, and was the prior flattened as in 2012?
- What sequences per letter and correct characters per minute did each participant reach, and which LIS types completed?
- Were mastery phrases or their source sentences in the training text?

## Appendix: literature search

Setting, the same for both topics and for the published spelling-language-assistance table: text entry by spelling, any signal type, systems built or tested; reviews excluded; versions merged by title. Target first public 2013-12 (online 2013-12-26); prior = first public before 2013-06-26; [concurrent] 2013-06-26 to 2014-06-26; [later] after. Candidates: the published curated list; a term search of each paper's text for speller terms and language-model terms (language model, n-gram, trigram, bigram, predictive text or spelling, word prediction, word completion, autocomplete, Bayesian fusion, prior probability, dictionary-driven, T9), 693 folders (525 unique studies), 261 with language-model terms; all 40 dated up to 2015 decided: target 1, included 6 (spelled-letter recognition from lip video), excluded 33 (reviews or surveys 11, speech-synthesis, phoneme, word or perception decoders 9, speech or lip recognizers, corpora and tracking 7, other non-spelling studies 4, [later] spellers 2); the target's reference list (Ryan 2011 and Orhan 2012, read; Farwell 1988, Blankertz 2006, Krusienski 2008, Treder 2010, Brunner 2010 and Roark 2013, a same-group switch-scanning keyboard, without text); and Table 1 of [[3]](#ref-3) (12 further prior studies, without text). Prior population: 29 studies, 11 with text, 18 without. No language-assisted BCI speller in the collection has text and a date before 2013-06-26 (term search above). [Concurrent] language-assisted spellers, not counted as prior: 6, among them [[7]](#ref-7).

- M07 spelling-language-assistance (published table, appended). Inclusion rule: the setting above; design compared: use-time language assistance. Slot-filled 119 unique studies (published table). Prior designs, of 29: n-gram model in the letter decision 9 (read: [[5]](#ref-5), [[2]](#ref-2)); word completion, prediction or dictionary selection 6 (read: [[4]](#ref-4)); language model in switch scanning 1 (title); recognizer language model or lexicon 2; none found 6; unclassified 5. Locked-in users among the 15 language-assisted BCI spellers: 1. Known-item recall of the published table: 1.0. State of the art read: [[6]](#ref-6).
- M12 spelling-language-model-contribution-test. Inclusion rule: language-assisted BCI spellers in the setting above, first public before 2013-06-26; design compared: a condition without the language model, online or offline. Slot-filled 6960; study-record term search 19 unique studies; text term search 104 further folders; all 12 dated up to 2014 decided (target 1, 11 speech or lip recognizers excluded); known-item recall 1.0 over 4 later language-assisted spellers. Prior population 15 (3 read), 0 unclassified: comparison reported 12 (online 4, offline 8), none 3. Of 30 excerpts drawn from the text term search, 0 show a spelling system. Read: [[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2), [[3]](#ref-3), [[6]](#ref-6).

## References

Numbered by first citation. BibTeX in the same order and keys: [brain-computer-interface-with-language-model-electroencephalography-fusion-for-locked-in-syndrome.bib](brain-computer-interface-with-language-model-electroencephalography-fusion-for-locked-in-syndrome.bib).

1. <a id="ref-1"></a>Oken, B. S., Orhan, U., Roark, B., Erdogmus, D., Fowler, A., Mooney, A., et al. “Brain-computer interface with language model-electroencephalography fusion for locked-in syndrome.” *Neurorehabilitation and Neural Repair*, 2014, 28(4), 387–394. doi:[10.1177/1545968313516867](https://doi.org/10.1177/1545968313516867). Target. [wiki: pmc-3989447-rsvpkbci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3989447-rsvpkbci/article.md)
2. <a id="ref-2"></a>Orhan, U., Hild, K. E., Erdogmus, D., Roark, B., Oken, B., Fried-Oken, M. “RSVP Keyboard: An EEG based typing interface.” *Proceedings of the IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2012, 645–648. doi:[10.1109/ICASSP.2012.6287966](https://doi.org/10.1109/ICASSP.2012.6287966). Prior, same group; RSVP Keyboard with a 6-gram character model fused into the letter decision; two healthy subjects and one locked-in subject typing online; target ref. 26.
3. <a id="ref-3"></a>Speier, W., Arnold, C., Pouratian, N. “Integrating language models into classifiers for BCI communication: a review.” *Journal of Neural Engineering*, 2016, 13(3), 031002. doi:[10.1088/1741-2560/13/3/031002](https://doi.org/10.1088/1741-2560/13/3/031002). Later review; Table 1 lists 28 language-assisted BCI spelling studies with subjects, online or offline, and the improvement over a method without a language model. [later] [wiki: pmc-5495144-lmbci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5495144-lmbci/article.md)
4. <a id="ref-4"></a>Ryan, D. B., Frye, G. E., Townsend, G., Berry, D. R., Mesa-G, S., Gates, N. A., et al. “Predictive spelling with a P300-based brain-computer interface: increasing the rate of communication.” *International Journal of Human-Computer Interaction*, 2011, 27(1), 69–84. doi:[10.1080/10447318.2011.535754](https://doi.org/10.1080/10447318.2011.535754). Prior; P300 speller with and without word prediction, 24 able-bodied users online, counterbalanced; target ref. 22.
5. <a id="ref-5"></a>Speier, W., Arnold, C., Lu, J., Taira, R. K., Pouratian, N. “Natural language processing with dynamic classification improves P300 speller accuracy and bit rate.” *Journal of Neural Engineering*, 2012, 9(1), 016004. doi:[10.1088/1741-2560/9/1/016004](https://doi.org/10.1088/1741-2560/9/1/016004). Prior; trigram character model fused into the P300 letter decision by naive Bayes, compared offline with a uniform prior, six healthy users.
6. <a id="ref-6"></a>Speier, W., Chandravadia, N., Roberts, D., Pendekanti, S., Pouratian, N. “Online BCI typing using language model classifiers by ALS patients in their homes.” *Brain-Computer Interfaces*, 2017, 4(1-2), 114–121. doi:[10.1080/2326263X.2016.1252143](https://doi.org/10.1080/2326263X.2016.1252143). Later; P300 6 x 6 matrix with a particle-filter language model, six patients (five ALS) at home, five online; offline comparison without the language model. [later]
7. <a id="ref-7"></a>Orhan, U., Erdogmus, D., Roark, B., Oken, B., Fried-Oken, M. “Offline analysis of context contribution to ERP-based typing BCI performance.” *Journal of Neural Engineering*, 2013, 10(6), 066003. doi:[10.1088/1741-2560/10/6/066003](https://doi.org/10.1088/1741-2560/10/6/066003). Concurrent, same group; offline comparison of language-model orders including a 0-gram (EEG only) model, two healthy users. [concurrent]
