Evaluator: a language model separate from the writer

Evaluation of the review of arXiv:1802.05521 (Faisal and Manzoor, 2018), wiki pid arxiv-1802.05521. Date: 2026-12-11.

Sources checked: target text (papers/arxiv-1802.05521/source/text.txt, all pages and the reference list); Borde et al. (arxiv-1407.1165); LipNet (arxiv-1611.01599); LipBengal (pmc-11750490-lipbengal); Baloch et al. (pmc-13527132-urdu); Kannada VGG16 (doi-10.3390-acoustics5010020); Assamese digits (stj-13-1-18-assamese-lip); KanAVNet (ijigsp-2026-kanavnet); the M01 audit and its slug-specific keys; Crossref records for the three journal DOIs. I also ran a keyword sweep of the collection for Indian-language names together with lip-reading terms (46 papers). It found no earlier decoder in the setting beyond Borde et al. Candidates the audit lacks (PRAV corpus, Lipper, a lip-localisation survey, a silent-paralinguistics review) are not decoders on an Indian-language corpus.

Overall: the "no shared measure" standing is correct. No lip-reading accuracy exists on the Urdu corpus: Sec. 6 says "we could not train the model because of CTC loss", and Table 2 is audio-only. The quotes and the numbers for the target, Borde, LipNet and Baloch match their sources. The body is 6,701 characters before the Appendix, and I found no pipeline vocabulary there. The DOIs, volumes and pages match Crossref. The main problems are the choice of the "today" comparators and how the review treats the abstract.

## Findings

1. **Major: the "today" comparators do not fit the declared task, and they are not the best later result in the review's own population.**
   Text: "and today LipNet, the network this paper re-implemented, reaches 84.6% on 500 Bengali words [[3]] while Urdu letter reading reports 81.97% on unseen data [[4]]". The same choice appears in the M01 **State of the art:** line, in the M01 table cell, and in `standing.today`.
   Evidence:
   - `standing.task` defines the task as a small own corpus of "about 10 speakers, about a dozen words".
   - LipBengal does not fit that task. It has 150 speakers and "maximum 503 Bengali words" in "54 unique classes" covering "Bengali phonemes, letters, alphabets, and symbols", recorded under uncontrolled conditions. Its 84.6% is an "overall accuracy", so the review's description "word accuracy ... on 500 Bengali words" is not the source's own definition of the metric.
   - Baloch et al. is a 40-letter task, and the review itself says its split is undefined.
   - Two later studies already in the audit population fit the task better:
     - Kannada VGG16 (Acoustics 2023, doi:10.3390/acoustics5010020): 5 words, 10 subjects, 250 samples, 91.90% from video, partition not stated.
     - Assamese digits (Science and Technology Journal 13(1), 2025, doi:10.22232/stj.2025.13.01.18): digits 0–10, 30 volunteers, 83%.
   - The Kannada study is included in the topic table and has the highest small-corpus figure among the sota candidates. Its partition is unstated, but that did not stop the review from citing the 81.97% Urdu figure, whose split it calls undefined.

   Fix:
   - Either name the closest-shaped later result with its conditions, for example "91.90% from video on 5 Kannada words from 10 subjects, partition not stated [Acoustics 2023]", and the Assamese 83% on 11 digits from 30 speakers, or say plainly that no later result matches the task.
   - Set the M01 State of the art cell to "–" unless it holds a result on the same task and condition.
   - Describe LipBengal by the source's own terms: "84.6% overall accuracy, 54 classes, 150 speakers".
   - Update `standing.today` to match.

2. **Major: the review blames the abstract for a claim it does not make, and misses the paper's actual overclaim.**
   Text: "The abstract states "it is possible to translate lip sequences into meaningful words" and the title promises audio-visual lip reading, yet no visual or audio-visual accuracy appears anywhere". Also in the Verdict: "The audio-visual claim in the title and abstract is therefore unsupported".
   Evidence:
   - The full abstract sentence is "Now-a-days, with the help of deep learning it is possible to translate lip sequences into meaningful words". That is a statement about the field, not about this paper's result.
   - The abstract itself hedges: "we have tried to train two different deep-learning models" and "Our target is to integrate our both models".
   - The claim the evidence does contradict is in Sec. 1: "the first model is LipNet [2], which was trained on GRID dataset we retrained it on our own dataset of Urdu language". Sec. 6 contradicts it ("we could not train the model because of CTC loss"). The review never raises this internal inconsistency.

   Fix:
   - Quote the abstract sentence in full, or drop it.
   - Restrict the overclaim to the title.
   - Add the contradiction between Sec. 1 and Sec. 6 as an internal-inconsistency bullet, and cite it in the Verdict.

3. **Minor: the Verdict's first sentence sets an audio figure against a video figure.**
   Text: "only audio-only word accuracy of 62% (LSTM) on 10 Urdu words (Table 2) [[1]], whereas the closest earlier small-corpus lip reader ... reached 63.88% from video alone".
   Evidence: the "whereas" pairs an audio accuracy with a visual one, so readers will compare them. Under a "no shared measure" standing they are not comparable. The only like-for-like pair available is audio against audio: Borde et al. report 100% audio-only with a 70/30 split, against 62% here with no split.
   Fix: say that the paper has no visual figure to set against the 63.88% visual-only Marathi result. If audio is mentioned at all, contrast it with Borde's 100% audio-only.

4. **Minor: the zero-shot point is overstated, and the authors' own explanation is not credited.**
   Texts: "the English GRID model they ran instead can only emit GRID-grammar sentences [[5]]" (Verdict), and "can only return sentences of six words, because GRID sentences are drawn from a fixed grammar" (claims section).
   Evidence:
   - LipNet is a character-level CTC model. It is decoded by beam search with a "character 5-gram binarised language model" trained on GRID (LipNet appendix, decoder parameters). That biases the output strongly toward six-word GRID strings but does not restrict it to them. "Can only" is therefore an inference stated as fact.
   - The authors give the same explanation themselves in Sec. 6: "this may be because in the GRID dataset, used for training of LipNet, each sentence consists of 6 words. The location of each words is also fixed".

   Fix: credit the explanation to the authors (Sec. 6), and word it as "is biased toward six-word GRID-grammar output by its GRID-trained character language model".

5. **Minor: scope.**
   The brief skips "a dataset with no decoder", and the review's last Verdict sentence ("What remains is a small recorded Urdu corpus with no baseline on its video") sounds close to that case. I nevertheless judge the paper in scope:
   - It implements a lip-reading decoder (Sec. 5).
   - It runs a GRID-trained LipNet on the Urdu clips and reports the outputs (Sec. 6, Fig. 5).
   - It reports its own failure to train the decoder.

   A failed decoder study is still a decoder study, and the project's discovery scope covers lip reading of voiced video.
   Fix: record the scope decision in `verification_status` in one line: decoder implemented and run, no quantitative visual result.

6. **Minor: the M01 count of 1 of 1 is correct, but the verdict rests on one study and the descriptor is trimmed.**
   Text: "that is the design of the one earlier study in this setting (1 of 1, Appendix)". The slots `field` is "Own lab corpus of one language, about 10 speakers, about a dozen words".
   Evidence:
   - The dated population supports the count: Borde et al. 2014 is the only prior study, none is [concurrent], and the target cites no decoder in the setting.
   - The audit's slug-specific usual design ends with "split and visual result stated". The target misses both, as the review itself says.
   - On the full design, then, the target departs from the only prior. It is `standard` rather than `behind` only because the rule needs three earlier studies.

   Fix:
   - Keep the full descriptor in `field`.
   - Change the closing sentence to: "Verdict: standard. The recording design matches the single prior; the missing split and visual result would make it behind if the setting had three earlier studies, but it has one (Appendix)."

7. **Minor: the LipNet "misquote" bullet is imprecise and adds little.**
   Text: "the source reports 95.2% sentence-level accuracy [[5]]".
   Evidence: LipNet's own wording is "95.2% sentence-level word accuracy, in a overlapped speakers split". It is word accuracy on the sentence-level task, not sentence accuracy. The gap between 96% and 95.2% is 0.8 points and undoes none of the paper's conclusions.
   Fix: write "95.2% word accuracy on the sentence-level task, overlapped speakers", or drop the bullet.

8. **Minor: the section heading uses a different slot name from the table.**
   Text: "### M01 Data: Urdu lip-reading corpus". The table row, generated from the slot definitions, reads "M01 Training-time action".
   Fix: rename the heading "### M01 Training-time action: Urdu corpus recording", or use the spec's own wording.

9. **Minor: M03 is marked `not_reported` although the paper reports what it did, and the missing split is counted twice.**
   Text: M03 note "Urdu visual training never ran; audio training and test data not separated in the text." M12 is also `not_reported` for the split.
   Evidence: Secs. 1, 5 and 6 report the training regime for both models: GRID weights run zero-shot, an Urdu training attempt that failed, and audio networks trained on the words and the CSALT digits. The missing split is an evaluation item, and M12 already covers it.
   Fix: give M03 a verdict on the training regime itself, for example `standard`, with a note that GRID weights were applied zero-shot and Urdu training failed (Sec. 6). Keep the split under M12 only.

Count: 9 findings (2 major, 7 minor).
