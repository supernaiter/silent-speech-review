# LiP25w: Word-level Lip Reading Web Application for Smart Device

Takeshi Saitoh, Michiko Kubokawa. AVSP 2019 (The 15th International Conference on Auditory-Visual Speech Processing), 2019. doi:[10.21437/AVSP.2019-17](https://doi.org/10.21437/AVSP.2019-17)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Words spoken by users into a phone or tablet camera; silent clips accepted | Voiced speech of a recorded corpus |  | ● Standard |
| M02 Teacher signal | Word labels from the corpus prompt list | Word labels from the prompt |  | ● Standard |
| M03 Train / calibrate | GRU trained on the authors' 36,000-clip smart-device corpus (48 speakers) | Supervised training on the authors' own recorded corpus |  | ● Standard |
| M04 Use-time act | 25 isolated Japanese words (10 digits, 15 greetings), user-chosen | Small closed vocabulary of isolated words or digits |  | ● Standard |
| M05 Sensing | Users' own smart-device cameras, five listed image sizes; many trials on the authors' iPad Pro | Fixed camera in a controlled setting |  | ● Standard |
| M06 Decoding | 68 dlib landmarks, frame differences of 20 lip points (40 dimensions), GRU; motion stream of the authors' 2017 method | Pixel or hand-crafted lip features with a recurrent or HMM back-end |  | ● Standard |
| M07 Runtime aids | None (closed-set word classification) | None for isolated-word lip reading |  | – Not applicable |
| M08 Output | One of 25 words, top two candidates shown, synthesised speech output | Word class |  | ● Standard |
| M09 Confirmation | Two candidates displayed with spoken output; user answers whether the result is correct | Result display; user confirmation in the authors' 2011 system |  | ● Standard |
| M10 Correction | None beyond uploading a new clip | None |  | – Not applicable |
| M11 Eval reference | User's own correctness answer, uploads checked visually | Prompted word as reference |  | ● Standard |
| M12 Evaluation | Field trials: 1,264 trials by 162 users, user-confirmed correctness, one pooled accuracy | Held-out test split of a recorded corpus |  | ● Standard (Valid-trial accuracy 69.2%; headline 73.4% is the male share of trials; no split by user group) |
| M13 Hardware & limits | Public web application on users' smart devices, server-side recognition, 200 days of logged use (first two months closed beta) | Laboratory or recruited-speaker evaluation of an implemented system | 4 of 6 | ▲ Ahead |

</details>

## Verdict

LiP25w is the first lip reader opened to the public with logged results, and its figure has no matched predecessor: 69.2% correct (841 correct against 375 wrong) on 25 Japanese words from users' own smart-device uploads [[1]](#ref-1), while the nearest earlier system, the first author's 2011 laptop reader, reached 81% on 50 phrases for three speaker-dependent users, one of them the author [[2]](#ref-2); today the closest field figures are [later] ones for a bedside tablet app, 43% on the first attempt and 67% within three over 652 transactions by 16 laryngectomy patients [[3]](#ref-3) and 28.8% over 468 critical-care recordings [[4]](#ref-4). The one changed component, the operating context, is ahead: none of the 6 earlier implemented lip-reading systems was released to people outside its development group with logged results (Appendix). The headline 73.4% (Abstract, Conclusion) is the male share of trials, not an accuracy (§4). With 13 corpus speakers among the 162 users and about half of the trials from laboratory members (§4), accuracy on unseen speakers is not shown.

## Against the field, component by component

### M13 Operating context: public web deployment

**Usual approach:** an implemented lip reader was tested with its developers or recruited speakers, live in a laboratory or offline on recorded data: 4 of 6 earlier implemented systems, the other 2 reporting no user evaluation (Appendix). The 2011 laptop system served three speakers including the author [[2]](#ref-2); the IBM laptop prototype recorded subjects in their offices but scored offline [[5]](#ref-5); the robot recognizer stayed a laboratory prototype [[6]](#ref-6); the 2018 online lip reader reports latency and benchmark accuracy only [[7]](#ref-7). LiP25w departs by serving the recognizer behind a web page that any phone or tablet browser can reach, and by logging every outcome for 200 days, the first two months a laboratory-only closed beta (§3.1, §4).

**State of the art:** none reports logged public use on this vocabulary; the nearest [later] field figures come from one commercial tablet app at the bedside: 43% on the first attempt and 67% within three over 652 transactions by 16 laryngectomy patients (2026) [[3]](#ref-3), and 28.8% over 468 recordings in critical care [[4]](#ref-4). Users, phrases and scoring differ, so these bound, not rank, the 69.2%.

The ahead verdict rests on the first-demonstration rule: the closest earlier designs were read and none was handed to outside users with results logged, as the authors' related work also says (§2). User confirmation and spoken output are not new; the 2011 system had both [[2]](#ref-2). What the deployment adds is uncontrolled input at scale: 1,264 trials, five listed image sizes (the text says four) and several devices (§4); the authors themselves ask for a reshoot prompt for unsuitable uploads (§5). The demonstration holds; "highly practical" (Abstract) rests on 69.2% over 25 words with many trials on the authors' own iPad Pro (§4), and no response time is reported although server-side computation is the stated reason for the web design (§3.1).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Words spoken by users into a phone or tablet camera; silent clips accepted | Voiced speech of a recorded corpus | – | standard |
| M02 Training-only supervision | Word labels from the corpus prompt list | Word labels from the prompt | – | standard |
| M03 Training and adaptation | GRU trained on the authors' 36,000-clip smart-device corpus (48 speakers) | Supervised training on the authors' own recorded corpus | – | standard |
| M04 Use-time action | 25 isolated Japanese words (10 digits, 15 greetings), user-chosen | Small closed vocabulary of isolated words or digits | – | standard |
| M05 Sensors | Users' own smart-device cameras, five listed image sizes; many trials on the authors' iPad Pro | Fixed camera in a controlled setting | – | standard |
| M06 Processing and decoding | 68 dlib landmarks, frame differences of 20 lip points (40 dimensions), GRU; motion stream of the authors' 2017 method | Pixel or hand-crafted lip features with a recurrent or HMM back-end | – | standard |
| M07 Lexicon and LM | None (closed-set word classification) | None for isolated-word lip reading | – | not applicable |
| M08 Output | One of 25 words, top two candidates shown, synthesised speech output | Word class | – | standard |
| M09 Confirmation | Two candidates displayed with spoken output; user answers whether the result is correct | Result display; user confirmation in the authors' 2011 system | – | standard |
| M10 Correction | None beyond uploading a new clip | None | – | not applicable |
| M11 Reference construction | User's own correctness answer, uploads checked visually | Prompted word as reference | – | standard |
| M12 Evaluation | Field trials: 1,264 trials by 162 users, user-confirmed correctness, one pooled accuracy | Held-out test split of a recorded corpus | – | standard |
| M13 Device and cost | Public web application on users' smart devices, server-side recognition, 200 days of logged use (first two months closed beta) | Laboratory or recruited-speaker evaluation of an implemented system (4) | – | ahead |

## Where the claims outrun the evidence

- **The headline number.** The only accuracy the paper computes is 69.2% over correct and wrong results (§4, Table 2); over all 1,264 trials, including detection failures and rejected videos, it is 66.5%<!--calc-->. The 73.4% of the Abstract and Conclusion appears in §4 as the share of trials by male users.
- **Unseen users.** The Conclusion says the subjects "include not only laboratory members but also high school students and the ordinary people" and that "these subjects are not included in the speakers of the SSSD"; read as all users, this cannot be squared with §4, which counts 13 of 162 as corpus speakers and about half of the trials as laboratory members. With no split by user group (§4), the field figure mixes training speakers, insiders and the public.
- **Untested recognizer.** Recognizer evaluation is deferred to the earlier two-stream method (§4), but only its motion stream is deployed (§3.4), so the deployed model has no offline accuracy to set against the field figure.
- **Labels.** Correctness is the user's own answer, with uploads checked visually (§4).

## What the field needs next

- M12: report field accuracy for users outside the training corpus and the laboratory, with a confidence interval over users.
- M13: log server response time per trial, since latency motivates server-side recognition.
- M06: test the deployed single-stream recognizer offline on a speaker split of the corpus, to measure the drop from laboratory to field.

## Questions for the authors

- How many of the 841 correct and 375 wrong trials came from laboratory members, from the 13 corpus speakers, and from other users?
- What is the offline accuracy of the motion-only GRU on the corpus, with which speaker split?

## Appendix: literature search

**M13 lip-reading-application-use-outside-the-lab.** Inclusion rule: machine lip-reading decoders (visual-only or audio-visual) first public before 2019-02 whose main text describes an implemented recognition system that a person operates (real-time or online demonstrator, laptop, phone, robot or in-car system), taken from the keyword matches on system or device terms within the camera lip-reading records, plus every such system the target cites; each labelled by who used it and how it was scored. Device mentions in motivation only, front-ends without a recognition result, corpora, talking heads, perception studies and audio-only recognizers are excluded.

- Counts (unique studies): 6,075 slot-filled; 1,106 keyword matches on a camera-based lip-reading record; 127 of these records up to 2020 match the system or device keywords in the main text (across the whole collection, 1,894 further records match only through the keywords).
- Dated population: 6 prior systems, versions merged (5 with source text, 1 cited by the target without source text), 3 [concurrent] lip-reading networks aimed at mobile or real-time use, 4 [later] mobile systems named; 115 further keyword-matched records excluded (device terms in motivation or recording setup only, perception studies, corpora, talking heads, front-ends without recognition, audio-only recognizers, or first public after 2020-02). Window: prior before 2019-02; [concurrent] 2019-02 to 2020-02.
- Design labels (prior, confirmed): released to people outside the development group with logged results 0 of 6; laboratory or recruited-speaker evaluation, live or offline, 4 of 6 (the 2011 laptop system with its 2013 journal version [[2]](#ref-2), the office and in-car laptop prototype [[5]](#ref-5), the robot prototype with its companion Interspeech paper [[6]](#ref-6), and a Korean in-car audio-visual recognizer of 2011 that the target cites as demonstrated by its developers); implementation without a user evaluation 2 of 6 (the online lip reader [[7]](#ref-7) and a 1994 face-tracking prototype).
- Usual design: laboratory or recruited-speaker evaluation, 4 of 6.
- Papers read: the target [[1]](#ref-1); priors [[2]](#ref-2), [[7]](#ref-7), [[5]](#ref-5), [[6]](#ref-6); [later] state of the art [[3]](#ref-3), [[4]](#ref-4).
- State of the art: [later] bedside tablet app, 43% first attempt and 67% within three attempts, 652 transactions, 16 laryngectomy patients [[3]](#ref-3); 28.8% over 468 critical-care recordings [[4]](#ref-4).
- Recall sample: 30 keyword matches outside the camera lip-reading records read at the matching passage, 0 lip-reading systems released to outside users; the five earlier lip-reading records labelled as deployed in the collection are offline studies or benchmarks. Known-item recall: 2 of 2 (the same-author 2011 system and the earlier online lip reader), recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Saitoh, T., Kubokawa, M. “LiP25w: Word-level Lip Reading Web Application for Smart Device.” *The 15th International Conference on Auditory-Visual Speech Processing (AVSP 2019)*, 2019, 84-88. doi:[10.21437/AVSP.2019-17](https://doi.org/10.21437/AVSP.2019-17). Target; AVSP 2019, Melbourne, 10-11 August 2019. [wiki: isca-saitoh19_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saitoh19_avsp/article.md)
2. <a id="ref-2"></a>Saitoh, T. “Development of Communication Support System using Lip Reading.” *International Conference on Auditory-Visual Speech Processing (AVSP 2011)*, 2011, 117-122. <https://www.isca-archive.org/avsp_2011/saitoh11_avsp.html> Prior; same author; live laptop system, 50 phrases, three speakers including the author (Sec. 4). [wiki: isca-saitoh11_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saitoh11_avsp/article.md)
3. <a id="ref-3"></a>Fassler, C. A., Krishnapura, S. G., Sharbel, D., Rosenthal, E., Netterville, J., Mannion, K., et al. “Utility of a Novel Mobile Lip-Reading Application for Patients After Total Laryngectomy.” *Otolaryngology-Head and Neck Surgery*, 2026, 174(2), 582-586. doi:[10.1002/ohn.70098](https://doi.org/10.1002/ohn.70098). Later; tablet app used at the bedside by 16 laryngectomy patients (Methods, Results). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/utility-of-a-novel-mobile-lip-reading-application-for-patients-after-total-laryngectomy) [wiki: pmc-12860178-lrapp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12860178-lrapp/article.md) [wiki: pmc-12860178-sravi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12860178-sravi/article.md) [wiki: pmc-12860178-sravi-tl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12860178-sravi-tl/article.md) [wiki: doi-10.1002-ohn.70098](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-ohn.70098/article.md)
4. <a id="ref-4"></a>McClintock, C., Connolly, B., McAuley, D. F., McConnell, R., Blackwood, B. “Exploring the acceptability of a lip-reading app in acute and critical care: perspectives from patients with tracheostomies, relatives and healthcare professionals.” *Intensive and Critical Care Nursing*, 2027, 98, 104579. doi:[10.1016/j.iccn.2026.104579](https://doi.org/10.1016/j.iccn.2026.104579). Later; same app in acute and critical care, 468 recordings (Results). [later] [wiki: doi-10.1016-j.iccn.2026.104579](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.iccn.2026.104579/article.md)
5. <a id="ref-5"></a>Potamianos, G., Neti, C. “Audio-Visual Speech Recognition in Challenging Environments.” *8th European Conference on Speech Communication and Technology (Eurospeech 2003)*, 2003, 1293-1296. doi:[10.21437/Eurospeech.2003-410](https://doi.org/10.21437/Eurospeech.2003-410). Prior; laptop prototype recordings in subjects' offices and in cars, scored offline (Sec. 2). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-in-challenging-environments) [wiki: isca-potamianos03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_eurospeech/article.md)
6. <a id="ref-6"></a>Yoshida, T., Nakadai, K. “Audio-Visual Speech Recognition System for a Robot.” *International Conference on Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/yoshida10_avsp.html> Prior; robot recognizer implemented as a laboratory prototype (Sec. 5). [wiki: isca-yoshida10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yoshida10_avsp/article.md)
7. <a id="ref-7"></a>Afouras, T., Chung, J. S., Zisserman, A. “Deep Lip Reading: a comparison of models and an online application.” *Proc. Interspeech 2018*, 2018. doi:[10.21437/Interspeech.2018-1943](https://doi.org/10.21437/Interspeech.2018-1943). arXiv:[1806.06053](https://arxiv.org/abs/1806.06053). Prior; online lip reading with latency and benchmark accuracy, no user evaluation (Abstract). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-lip-reading-a-comparison-of-models-and-an-online-application) [wiki: isca-afouras18b-deeplip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras18b-deeplip/article.md) [wiki: isca-afouras18b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras18b_interspeech/article.md) [wiki: isca-afouras18b_deeplipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras18b_deeplipread/article.md) [wiki: arxiv-1806.06053](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1806.06053/article.md)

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
- [`components/M13/lip-reading-application-use-outside-the-lab.csv`](../../components/M13/lip-reading-application-use-outside-the-lab.csv): M13 topic "lip-reading-application-use-outside-the-lab", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading](../a-cascade-sequence-to-sequence-model-for-chinese-mandarin-lip-reading/) (2019). Explicit tone stage is new in Mandarin lip reading but standard: no repeated runs, and its 1.59-point CER margin bundles tone with video attention; tone without video is worse (42.23%).
- [Alternative Visual Units for an Optimized Phoneme-Based Lipreading System](../alternative-visual-units-for-an-optimized-phoneme-based-lipreading-system/) (2019). Level with the best only by repeating the authors' 2016 result (0.09-0.10 word correctness, 12 RMAV speakers); its larger phoneme-network gain mixes phoneme and word scores.
- [Automatic Detection of the Temporal Segmentation of Hand Movements in British English Cued Speech](../automatic-detection-of-the-temporal-segmentation-of-hand-movements-in-british-english-cued-speech/) (2019). First British English cued speech hand-position result (65.38%, four positions, one cuer); the diphthong timing adds about 2 points, with constants apparently fitted on the full dataset.
- [Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory](../automatic-lip-reading-system-based-on-deep-convolutional-neural-network-and-attention-based-long-sho/) (2019). No shared measure: 88.2% on a private six-speaker digit set split at random by clip. Attention over frames had a 2016 precedent, and its 3.3-point lead rests on one run.
- [Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition](../investigating-the-lombard-effect-influence-on-end-to-end-audio-visual-speech-recognition/) (2019). First speaker-independent lip-reading results on Lombard speech (25.0% vs 27.8% word error with Lombard training); it misstates the sign of the plain-trained Lombard result.
- [Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading](../learning-spatio-temporal-features-with-two-stream-deep-3d-cnns-for-lipreading/) (2019). Deep 3D and flow each had priors, only their pairing was new; Kinetics pre-training is new and carries the gain, unrepeated; the margin over the published 83.0% is 1.07.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
