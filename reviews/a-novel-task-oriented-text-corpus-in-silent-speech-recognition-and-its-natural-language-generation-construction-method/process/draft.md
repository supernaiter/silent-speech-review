# A Novel Task-Oriented Text Corpus in Silent Speech Recognition and its Natural Language Generation Construction Method

Cao, D., Zhang, D., Chen, H. · NLPIR 2019 (ACM), pp. 30–33 · 2019 · [doi:10.1145/3342827.3342838](https://doi.org/10.1145/3342827.3342838) · [arXiv:1905.01974](https://arxiv.org/abs/1905.01974)

## Verdict

The paper [[1]](#ref-1) changes one component, the prompt text a silent speech recognizer would be trained and tested on (M11): life-support sentences from a frequency-ranked slot lexicon and subject–predicate–object templates, expanded by a neural generator. Choosing prompt text for a user's daily needs is standard: sixty daily-life and AAC phrases [[2]](#ref-2), five basic-needs EEG words [[3]](#ref-3) and the ten OuluVS2 everyday phrases [[4]](#ref-4) preceded it, each with recognition results. The neural expansion has no precedent among the 182 prior decoder studies (pattern match, Appendix), but the paper gives no corpus size, generated sample or release, so the departure earns no credit. The central claim, that the hybrid method outperforms template-only and neural-only generation in an SSR experiment (Abstract, §4), has no test set, participant, metric or value behind it, and no EEG recording is described (M12: not reported).

## Against the field, component by component

### M11 Reference construction: task-oriented prompt text

**Usual approach:** Of 182 prior non-acoustic speech decoder studies (first public before 2018-10; pattern match, Appendix), 46 name a closed word or command set, 41 a standard read corpus, 23 GRID-type grammar sentences and 5 a set chosen for daily use or users' needs; none generates its prompt text automatically (Appendix). The paper departs from the closed-set default toward needs-oriented sentences, a step 5 priors had taken (Appendix).

**State of the art:** Moses et al. (2021) [later] used 50 common words "relevant to caregiving and words requested by the participant" and 50 sentences from them; one participant with anarthria, ECoG, 48 sessions, real-time median WER 25.6% with a language model, 60.5% without, chance 92.1% [[5]](#ref-5). The paper has no number on this scale.

Wang et al. recognised 60 phrases "frequently used in daily life by healthy people and AAC" users online from three talkers at 96.67–100%, speaker-dependent, against chance 1.7% (inference) [[2]](#ref-2). Mohanchandra and Saha chose five basic-needs words ("water", "help" ...) for EEG subvocalization: three subjects, 60–92% accuracy, chance 20% (inference) [[3]](#ref-3). Petridis et al. prompted the OuluVS2 phrases ("Excuse me", "Goodbye", "Hello" and seven more) in silent mode: 64.4% (SD 2.3) over 10 runs on 11 unseen test speakers, chance 10% (inference) [[4]](#ref-4). The life-support focus repeats a design in use since 2014, and the slot lexicon of Fig. 1 (who, want, action, food, drink, location ...) under a subject–predicate–object rule (§3.3) has the structure of GRID-type sentences (23 prior studies, pattern match, mentions included).

Hueber et al., the paper's own reference 7, give the criterion this paper lacks: prompt text "must be phonetically balanced" and cover the diphone space, hence CMU-Arctic, 1132 sentences [[6]](#ref-6). Here selection rests on word frequency in unnamed scenes and manual judgement (§3.2 step 4), with no coverage, lexicon or corpus size. A [concurrent] thesis measures what the paper proposes: a 20-word basic-needs vocabulary, 200 generated sentences sharing few bigrams, 50 held out, 14.8% WER without and 10.7% with a language model, tested right after training-data collection [[7]](#ref-7). Its bigram rule ties generation to what the decoder must learn; the "high diversity" sought here (§3.2 step 7) is undefined. Neural expansion is absent from the 182 prior and 22 [concurrent] studies (pattern match, Appendix), but a step with no measured effect and no repetition cannot be ahead. Verdict: standard.

### M12 Evaluation: the claimed SSR experiment

**Usual approach:** The needs-oriented priors report recognition with speakers and condition: three talkers, speaker-dependent [[2]](#ref-2); three subjects [[3]](#ref-3); 11 unseen test speakers, 10 runs [[4]](#ref-4). The paper reports none of this (§4).

**State of the art:** Moses et al. (2021) [later]: median WER 25.6% (95% CI 17.1–37.1) against 92.1% chance [[5]](#ref-5).

§4 is one sentence: "analysis results show" the hybrid model "outperforms the pure method", with no table. Test set, participants, signal, metric and chance are absent; §3.1 puts EEG collection in the future. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | No recording | – | – | not applicable |
| M02 Training-only supervision | No training labels used | – | – | not applicable |
| M03 Training and adaptation | No SSR model trained | – | – | not applicable |
| M04 Use-time action | Not stated | – | – | not applicable |
| M05 Sensors | EEG named, nothing recorded | – | – | not applicable |
| M06 Processing and decoding | BERT plus BiLSTM text generator | – | – | not applicable |
| M07 Lexicon and LM | None | – | – | not applicable |
| M08 Output | Generated text corpus | – | – | not applicable |
| M09 Confirmation | None | – | – | not applicable |
| M10 Correction | None | – | – | not applicable |
| M11 Reference construction | Life-support sentences: slot lexicon, templates, neural expansion | Closed word or command set, of 182 prior (pattern match 46) | [[5]](#ref-5) (2021): median WER 25.6%, chance 92.1% | standard |
| M12 Evaluation | Superiority asserted, no number | Recognition with speakers and runs | [[5]](#ref-5) (2021): WER 25.6% (95% CI 17.1–37.1) | not reported |
| M13 Device and cost | Life-support use case | – | – | not applicable |

## Where the claims outrun the evidence

- "Linguistic quality and high diversity" (Abstract, §4) are asserted, not measured; the authors concede the generated corpus "may not necessarily meet the requirements in some cases" (§3.2 step 7).
- The corpus has no size, no sample beyond seven example sentences (§3.3), no release and no stated language; Fig. 1 shows Chinese items with English glosses.
- EEG is called "the most promising" SSR input (§1), citing the paper's references 7–11: ultrasound and optical imaging, magnetic sensing, an EMG review, an oral interface and auditory-cortex recordings, none an EEG recognizer.
- The motivation, no "consensus text corpus" (§1), is not met by an unreleased corpus, and a public needs-oriented phrase set with silent recordings existed [[4]](#ref-4).

## What the field needs next

- M11: release needs-oriented prompt sets with lexicon size, sentence count, phonetic coverage and generation rule, as the bigram rule in [[7]](#ref-7).
- M11 and M12: record the same users on template-only, neural-only and hybrid sentence sets and compare recognition on held-out sentences, with chance and confidence intervals as in [[5]](#ref-5).
- M12: report how a narrow task corpus changes language-model gain (60.5% to 25.6% WER in [[5]](#ref-5)).

## Questions for the authors

- Which SSR experiment underlies §4: signal, participants, sessions, test sentences, metric?
- How many sentences do the seed and generated corpora hold, in which language, and will they be released?
- Who judged seed-corpus quality (§3.2 step 4), and how?
- How is diversity measured, and what ends step 7?

## Appendix: literature search

- M11, silent-speech-prompt-text-selection (new). Inclusion rule: non-acoustic speech recognition or decoding studies with any signal whose body text names silent, imagined, inner or lip-read speech and reports a recognition or decoding metric, classified by how the prompted text was chosen (closed word or command set; standard read corpus; grammar or template sentences; a set chosen for daily use or users' needs, own use confirmed from the snippet; automatic text generation); reviews, perception studies and studies without a recognition metric excluded; a study counts under every design its body text names; versions count once; prior means first public before 2018-10, [concurrent] 2018-10 to 2019-10. Ledger: 234 unique studies slot-filled for M11; 1,689 unique studies pattern match on the ledger, plus 26 full-text-only folders. Included: 182 prior, 22 [concurrent], 40 date unresolved (unique studies). Prior designs (pattern match): closed word or command set 46, standard read corpus 41, grammar or template sentences 23 (mentions included), daily-use or needs set 5 ([[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4) and two earlier OuluVS2 phrase studies by the same group), automatic text generation 0; [concurrent]: needs set 5, automatic text generation 0. The 26 full-text-only hits for generated prompt text are later work, reference-list entries or surveys. Read in full: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[6]](#ref-6), [[7]](#ref-7), [[5]](#ref-5). Known-item recall 0.83 (6 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [a-novel-task-oriented-text-corpus-in-silent-speech-recognition-and-its-natural-language-generation-construction-method.bib](a-novel-task-oriented-text-corpus-in-silent-speech-recognition-and-its-natural-language-generation-construction-method.bib).

1. <a id="ref-1"></a>Cao, D., Zhang, D., Chen, H. “A Novel Task-Oriented Text Corpus in Silent Speech Recognition and its Natural Language Generation Construction Method.” *Proceedings of the 2019 3rd International Conference on Natural Language Processing and Information Retrieval (NLPIR 2019)*, 2019, 30-33. doi:[10.1145/3342827.3342838](https://doi.org/10.1145/3342827.3342838). arXiv:[1905.01974](https://arxiv.org/abs/1905.01974). Target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-novel-task-oriented-text-corpus-in-silent-speech-recognition-and-its-natural-language-generation-construction-method) [wiki: arxiv-1905.01974](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1905.01974/article.md)
2. <a id="ref-2"></a>Wang, J., Samal, A., Green, J. R. “Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph.” *Proceedings of the 5th Workshop on Speech and Language Processing for Assistive Technologies (SLPAT)*, 2014, 38-45. doi:[10.3115/v1/W14-1906](https://doi.org/10.3115/v1/W14-1906). Prior; deciding prior for M11 (sixty daily-life and AAC phrases). [wiki: doi-10.3115-v1-w14-1906](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3115-v1-w14-1906/article.md)
3. <a id="ref-3"></a>Mohanchandra, K., Saha, S. “A Communication Paradigm Using Subvocalized Speech: Translating Brain Signals into Speech.” *Augmented Human Research*, 2016, 1(1). doi:[10.1007/s41133-016-0001-z](https://doi.org/10.1007/s41133-016-0001-z). Prior; deciding prior for M11 (five basic-needs words, EEG). [wiki: doi-10.1007-s41133-016-0001-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s41133-016-0001-z/article.md)
4. <a id="ref-4"></a>Petridis, S., Shen, J., Cetin, D., Pantic, M. “Visual-Only Recognition of Normal, Whispered and Silent Speech.” *2018 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018, 6219-6223. doi:[10.1109/ICASSP.2018.8461596](https://doi.org/10.1109/ICASSP.2018.8461596). arXiv:[1802.06399](https://arxiv.org/abs/1802.06399). Prior; deciding prior for M11 (OuluVS2 everyday phrases in silent mode). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-only-recognition-of-normal-whispered-and-silent-speech) [wiki: arxiv-1802.06399](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1802.06399/article.md) [wiki: doi-10.1109-icassp.2018.8461596](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2018.8461596/article.md)
5. <a id="ref-5"></a>Moses, D. A., Metzger, S. L., Liu, J. R., Anumanchipalli, G. K., Makin, J. G., Sun, P. F., et al. “Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria.” *New England Journal of Medicine*, 2021, 385(3), 217-227. doi:[10.1056/NEJMoa2027540](https://doi.org/10.1056/NEJMoa2027540). State of the art for M11 and M12. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria) [wiki: doi-10.1056-nejmoa2027540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2027540/article.md)
6. <a id="ref-6"></a>Hueber, T., Benaroya, E., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Development of a silent speech interface driven by ultrasound and optical images of the tongue and lips.” *Speech Communication*, 2010, 52(4), 288-300. doi:[10.1016/j.specom.2009.11.004](https://doi.org/10.1016/j.specom.2009.11.004). Prior; cited by the target as [7]; phonetically balanced prompt text. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/development-of-a-silent-speech-interface-driven-by-ultrasound-and-optical-images-of-the-tongue-and-l) [wiki: doi-10.1016-j.specom.2009.11.004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.11.004/article.md)
7. <a id="ref-7"></a>Wadkins, E. J. “A Continuous Silent Speech Recognition System for AlterEgo, a Silent Speech Interface.” *Master of Engineering thesis, Massachusetts Institute of Technology*, 2019. <https://dspace.mit.edu/handle/1721.1/123121> Basic-needs vocabulary with generated sentences and held-out sentence test. [concurrent] [wiki: oa-W2992647453](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2992647453/article.md)
