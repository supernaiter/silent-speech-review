# LiP25w: Word-level Lip Reading Web Application for Smart Device

Takeshi Saitoh, Michiko Kubokawa. AVSP 2019 (The 15th International Conference on Auditory-Visual Speech Processing), 2019. doi:[10.21437/AVSP.2019-17](https://doi.org/10.21437/AVSP.2019-17)

## Verdict

LiP25w is the first lip reader opened to the public with logged results, and its figure has no matched predecessor: 69.2% correct (841 correct against 375 wrong) on 25 Japanese words from users' own smart-device uploads [[1]](#ref-1), while the nearest earlier system, the first author's 2011 laptop reader, reached 81% on 50 phrases for three speaker-dependent users, one of them the author [[2]](#ref-2); today the closest field figure is a [later] bedside phone app's 43% on the first attempt and 67% within three, 652 transactions by 16 laryngectomy patients [[3]](#ref-3). The one changed component, the operating context, is ahead: none of the 8 earlier implemented lip-reading systems was released to people outside its development group with logged results (Appendix). The headline 73.4% (Abstract, Conclusion) is the male share of trials, not an accuracy (§4). With 13 corpus speakers among the 162 users and about half of the trials from laboratory members (§4), accuracy on unseen speakers is not shown.

## Against the field, component by component

### M13 Operating context: public web deployment

**Usual approach:** an implemented lip reader was tested with its developers or recruited speakers, live in a laboratory or offline on recorded data: 6 of 8 earlier implemented systems, the other 2 reporting no user evaluation (Appendix). The 2011 system ran live on a laptop for three speakers including the author [[2]](#ref-2); the IBM laptop prototype recorded subjects in their own offices but scored offline [[4]](#ref-4); the robot recognizer was a laboratory prototype [[5]](#ref-5); the 2018 online lip reader reports latency and benchmark accuracy, not use by people [[6]](#ref-6). LiP25w departs by serving the recognizer behind a web page that any phone or tablet browser can reach, and by logging every outcome for 200 days (§3.1, §4).

**State of the art:** no later lip reader reports logged public use on this vocabulary. The nearest [later] field figures, from a commercial phone app at the bedside (2026), are 43% on the first attempt and 67% within three over 652 transactions by 16 laryngectomy patients, with an earlier feasibility study of the same app at 74% to 86% as that paper reports [[3]](#ref-3). Users, phrases and scoring differ, so these bound rather than rank the 69.2%.

The ahead verdict rests on the first-demonstration rule: the closest earlier designs were read and none was handed to outside users with results logged, which agrees with the authors' own related-work claim (§2). User confirmation of the result and spoken output are not new; the 2011 system had both [[2]](#ref-2). What the deployment adds is uncontrolled input at scale, 1,264 trials across five video resolutions and many devices (§4); the authors themselves ask for a reshoot prompt for unsuitable uploads (§5). The demonstration holds; "highly practical" (Abstract) rests on 69.2% over 25 words with most trials on the authors' own iPad Pro (§4), and no response time is reported although server-side computation is the stated reason for the web design (§3.1).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Words spoken by users into a phone or tablet camera; silent clips accepted | Voiced speech of a recorded corpus | – | standard |
| M02 Training-only supervision | Word labels from the corpus prompt list | Word labels from the prompt | – | standard |
| M03 Training and adaptation | GRU trained on the authors' 36,000-clip smart-device corpus (48 speakers) | Supervised training on the authors' own recorded corpus | – | standard |
| M04 Use-time action | 25 isolated Japanese words (10 digits, 15 greetings), user-chosen | Small closed vocabulary of isolated words or digits | – | standard |
| M05 Sensors | Users' own smart-device cameras, five resolutions; most trials on the authors' iPad Pro | Fixed camera in a controlled setting | – | standard |
| M06 Processing and decoding | 68 dlib landmarks, frame differences of 20 lip points (40 dimensions), GRU; motion stream of the authors' 2017 method | Pixel or hand-crafted lip features with a recurrent or HMM back-end | – | standard |
| M07 Lexicon and LM | None (closed-set word classification) | None for isolated-word lip reading | – | not applicable |
| M08 Output | One of 25 words, top two candidates shown, synthesised speech output | Word class | – | standard |
| M09 Confirmation | Two candidates displayed with spoken output; user answers whether the result is correct | Result display; user confirmation in the authors' 2011 system | – | standard |
| M10 Correction | None beyond uploading a new clip | None | – | not applicable |
| M11 Reference construction | User's own correctness answer, uploads checked visually | Prompted word as reference | – | standard |
| M12 Evaluation | Field trials: 1,264 trials, 162 users; accuracy not split by user group or device | Held-out test split of a recorded corpus | – | not reported |
| M13 Device and cost | Public web application on users' smart devices, server-side recognition, 200 days of logged use | Laboratory or recruited-speaker evaluation of an implemented system (5) | 43% first attempt, 67% within three, bedside phone app, 16 laryngectomy patients (2026) [[3]](#ref-3) | ahead |

## Where the claims outrun the evidence

- **The headline number.** The only accuracy the paper computes is 69.2% over correct and wrong results (§4, Table 2); over all 1,264 trials, including detection failures and rejected videos, it is 66.5%<!--calc-->. The 73.4% of the Abstract and Conclusion appears in §4 as the share of trials by male users.
- **Unseen users.** The Conclusion states that the users are not corpus speakers, but §4 counts 13 of 162 as corpus speakers and attributes about half of the trials to laboratory members. Accuracy is not split by user group or device (§4), so the field figure mixes training speakers, practised insiders and the public.
- **Untested recognizer.** Recognizer evaluation is deferred to the earlier two-stream method (§4), but only its motion stream is deployed (§3.4), so the deployed model has no offline accuracy to set against the field figure.
- **Labels.** Correctness is the user's own answer, with uploads checked visually (§4).

## What the field needs next

- M12: report field accuracy for users outside the training corpus and the laboratory, with a confidence interval over users.
- M13: log server response time per trial, since latency motivates server-side recognition.
- M06: test the deployed single-stream recognizer offline on a speaker split of the corpus, to measure the drop from laboratory to field.

## Questions for the authors

- How many of the 841 correct and 375 wrong trials came from laboratory members, from the 13 corpus speakers, and from other users?
- How many trials ended without a correctness answer, and how were they counted?
- What is the offline accuracy of the motion-only GRU on the corpus, with which speaker split?

## Appendix: literature search

**M13 lip-reading-application-use-outside-the-lab.** Inclusion rule: machine lip-reading decoders (visual-only or audio-visual) first public before 2019-02 whose main text describes an implemented recognition system that a person operates (real-time or online demonstrator, laptop, phone, robot or in-car system), taken from the keyword matches on system or device terms within the camera lip-reading records, plus every such system the target cites; each labelled by who used it and how it was scored. Device mentions in motivation only, front-ends without a recognition result, corpora, talking heads, perception studies and audio-only recognizers are excluded.

- Counts (unique studies): 6,075 slot-filled; 1,106 keyword matches on a camera-based lip-reading record; 127 of these records up to 2020 match the system or device keywords in the main text (across the whole collection, 1,894 further records match only through the keywords).
- Dated population: 8 prior systems (6 with source text, 2 cited by the target without source text), 3 [concurrent] lip-reading networks aimed at mobile or real-time use, 4 [later] mobile systems named; 115 further keyword-matched records excluded (device terms in motivation or recording setup only, perception studies, corpora, talking heads, front-ends without recognition, audio-only recognizers, or first public after 2020-02). Window: prior before 2019-02; [concurrent] 2019-02 to 2020-02.
- Design labels (prior, confirmed): released to people outside the development group with logged results 0 of 8; laboratory or recruited-speaker evaluation, live or offline, 6 of 8 (the 2011 laptop system [[2]](#ref-2), the office and in-car laptop prototype [[4]](#ref-4), the robot prototype and its companion Interspeech paper [[5]](#ref-5), and two systems cited by the target: a speaker-specific laptop system of 2013 and a Korean in-car audio-visual recognizer of 2011, both described there as speaker-specific or demonstrated by the developers); implementation without a user evaluation 2 of 8 (the online lip reader [[6]](#ref-6) and a 1994 face-tracking prototype).
- Usual design: laboratory or recruited-speaker evaluation, 6 of 8.
- Papers read: the target [[1]](#ref-1); priors [[2]](#ref-2), [[6]](#ref-6), [[4]](#ref-4), [[5]](#ref-5); [later] state of the art [[3]](#ref-3).
- State of the art: [later] bedside phone app, 43% first attempt and 67% within three attempts, 652 transactions, 16 laryngectomy patients [[3]](#ref-3).
- Recall sample: 30 keyword matches outside the camera lip-reading records read at the matching passage, 0 lip-reading systems released to outside users; the five earlier lip-reading records labelled as deployed in the collection are offline studies or benchmarks. Known-item recall: 2 of 2 (the same-author 2011 system and the earlier online lip reader), recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [lip25w-word-level-lip-reading-web-application-for-smart-device.bib](lip25w-word-level-lip-reading-web-application-for-smart-device.bib).

1. <a id="ref-1"></a>Saitoh, T., Kubokawa, M. “LiP25w: Word-level Lip Reading Web Application for Smart Device.” *The 15th International Conference on Auditory-Visual Speech Processing (AVSP 2019)*, 2019, 84-88. doi:[10.21437/AVSP.2019-17](https://doi.org/10.21437/AVSP.2019-17). Target; AVSP 2019, Melbourne, 10-11 August 2019. [wiki: isca-saitoh19_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saitoh19_avsp/article.md)
2. <a id="ref-2"></a>Saitoh, T. “Development of Communication Support System using Lip Reading.” *International Conference on Auditory-Visual Speech Processing (AVSP 2011)*, 2011, 117-122. <https://www.isca-archive.org/avsp_2011/saitoh11_avsp.html> Prior; same author; live laptop system, 50 phrases, three speakers including the author (Sec. 4). [wiki: isca-saitoh11_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saitoh11_avsp/article.md)
3. <a id="ref-3"></a>Fassler, C. A., Krishnapura, S. G., Sharbel, D., Rosenthal, E., Netterville, J., Mannion, K., et al. “Utility of a Novel Mobile Lip-Reading Application for Patients After Total Laryngectomy.” *Otolaryngology-Head and Neck Surgery*, 2026, 174(2), 582-586. doi:[10.1002/ohn.70098](https://doi.org/10.1002/ohn.70098). Later; phone app used at the bedside by 16 laryngectomy patients (Results). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/utility-of-a-novel-mobile-lip-reading-application-for-patients-after-total-laryngectomy) [wiki: pmc-12860178-lrapp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12860178-lrapp/article.md) [wiki: pmc-12860178-sravi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12860178-sravi/article.md) [wiki: pmc-12860178-sravi-tl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12860178-sravi-tl/article.md) [wiki: doi-10.1002-ohn.70098](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-ohn.70098/article.md)
4. <a id="ref-4"></a>Potamianos, G., Neti, C. “Audio-Visual Speech Recognition in Challenging Environments.” *8th European Conference on Speech Communication and Technology (Eurospeech 2003)*, 2003, 1293-1296. doi:[10.21437/Eurospeech.2003-410](https://doi.org/10.21437/Eurospeech.2003-410). Prior; laptop prototype recordings in subjects' offices and in cars, scored offline (Sec. 2). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-in-challenging-environments) [wiki: isca-potamianos03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_eurospeech/article.md)
5. <a id="ref-5"></a>Yoshida, T., Nakadai, K. “Audio-Visual Speech Recognition System for a Robot.” *International Conference on Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/yoshida10_avsp.html> Prior; robot recognizer implemented as a laboratory prototype (Sec. 5). [wiki: isca-yoshida10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yoshida10_avsp/article.md)
6. <a id="ref-6"></a>Afouras, T., Chung, J. S., Zisserman, A. “Deep Lip Reading: a comparison of models and an online application.” *Proc. Interspeech 2018*, 2018. doi:[10.21437/Interspeech.2018-1943](https://doi.org/10.21437/Interspeech.2018-1943). arXiv:[1806.06053](https://arxiv.org/abs/1806.06053). Prior; online lip reading with latency and benchmark accuracy, no user evaluation (Abstract). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-lip-reading-a-comparison-of-models-and-an-online-application) [wiki: isca-afouras18b-deeplip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras18b-deeplip/article.md) [wiki: isca-afouras18b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras18b_interspeech/article.md) [wiki: isca-afouras18b_deeplipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras18b_deeplipread/article.md) [wiki: arxiv-1806.06053](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1806.06053/article.md)
