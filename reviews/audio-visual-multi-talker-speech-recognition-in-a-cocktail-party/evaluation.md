Evaluator: a language model separate from the writer

# Evaluation: Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party (isca-wu21e-cocktail)

Date: 2026-12-11. Work dir: /home/user/lw/audio-visual-multi-talker-speech-recognition-in-a-cocktail-party/.
Files evaluated: the review .md, verdict.json, .slots.json, .json, the M06 audit, claims.md, notes.json, plan.json, extra.json, refs.json.
Sources checked: target text (papers/isca-wu21e-cocktail/source/text.txt, first page), Yu et al. 2020 LRS2 (arxiv-2001.01656, Tables 1-3), Rose et al. 2021 (isca-rose21-overlapav), Li and Qian 2020 (isca-li20q-cocktail), Ephrat et al. 2018 (arxiv-1804.03619), Barker and Shao 2007 (isca-barker07_avsp), the DOI records of all eight references and the arXiv records of all five arXiv ids.
Gate rerun: check_review.py 0 FAIL, 0 WARN, body 6,809 characters.

What holds: every Table 1 number quoted (17.49, 17.31, 17.20, 15.49/15.48, 16.30, 16.84, 9.69, 9.47, 9.10) matches the target; the arithmetic is right (48% relative reduction = (17.49-9.10)/17.49; 6.0 points = 15.49-9.47; 0.4 = 9.47-9.10; 1.4 = 16.84-15.48; 0.3 = 17.49-17.20). 10.31% is the best two-talker LRS2 value in Yu et al. 2020 (Table 3 "+concat" AVE row; the best pipelined system in Table 2 is 10.92%), it averages 10, 5, 0 and -5 dB, uses a hybrid LF-MMI TDNN with a 4-gram LM and one target face, so "no shared measure" is a defensible standing and the authors' own caveat is credited correctly. Prior / [concurrent] / [later] labels are correct for all eight references (Rose et al. 2021 is the same conference, 30 August 2021). All DOIs and arXiv ids resolve to the stated titles; pages and author lists match the DOI records.

## Findings

1. **Major. The M06 "ahead by design" leaves out the design's direct precedent, including the authors' own group.**
   Text at fault: "a single encoder takes the mixture and every talker's lip stream, so the faces fix the output order; none of the 3 earlier audio-visual recognizers of overlapped speech did this (Appendix), so the design is ahead" (Verdict); "Ahead by design: 0 of 3 prior designs take all faces in one encoder" (M06 section).
   Evidence: Li and Qian, "Listen, Watch and Understand at the Cocktail Party" (Interspeech 2020, October 2020; the same group, isca-li20q-cocktail) already feed the LRS2 mixture together with both talkers' lip features, taken from the same kind of 512-dimensional pre-trained lip-reading front end, into one network whose outputs are ordered by face: "MA, MB = Net(|Y|, VA, VB)" (Sec. 2, Eq. 3). In Sec. 3.1 the same paper trains a "contextual embedding prediction model" that takes "the spectrum feature of the mixed speech and two speakers' visual representations" and predicts per-talker ASR-encoder embeddings E*A, E*B. That is a speaker-differentiating encoder conditioned on all faces, one step short of transcription. Its Sec. 2 says the architecture extends Afouras et al. 2018 "with both visual streams in the mixed speech". Ephrat et al. 2018 (arxiv-1804.03619) take "visual streams of detected faces" for every speaker and output "a complex spectrogram mask for each speaker" (Fig. 4 caption). The design (mixture plus all faces in one network, with faces fixing the output order) therefore existed before the target. What is new is carrying it into a recognizer that transcribes. The audit drops the same-group work as "no transcription", but the review text never says so, and the rules ask for same-group earlier designs to be named, or for any narrower boundary to be justified explicitly.
   Fix: in the M06 section, name Li and Qian 2020 and Ephrat et al. 2018 as the origin of the all-faces fusion and permutation fixing (prior, separation only). Restate the verdict as ahead under rule (c): the first recognizer of overlapped speech to transcribe with every talker's face in one encoder and face-ordered output, level with the concurrent Rose et al. Say in one sentence why the novelty boundary is recognizers. Credit the face-order idea in the Verdict as carried over from the group's separation work, not as invented here. Add both papers to refs.json and to the Appendix "papers read".

2. **Major. The prior population of 3 earlier overlapped-speech audio-visual recognizers is incomplete, so "3 of 3" and "0 of 3" are wrong denominators.**
   Text at fault: "all 3 earlier audio-visual recognizers of overlapped speech work on one target face per pass (Appendix)"; "3 prior, 1 [concurrent], 12 [later]"; slots.json M06 `"n": 3, "matched": 3`.
   Evidence: Barker and Shao, "Audio-Visual Speech Fragment Decoding" (AVSP 2007; in the collection as isca-barker07-avsfd / isca-barker07_avsp) is a recognizer of a target talker in "simultaneous speaker experiments involving a target speaker and a single masker speaker", evaluated on "an audio-visual version of Pascal Speech Separation Challenge" (Abstract; Sec. 1). It uses the target talker's video, so it is one target face per pass. It is not among the 101 decided candidates. Yu et al., "Audio-visual Multi-channel Integration and Recognition of Overlapped Speech" (arXiv 2011.07755, first public 2020-11-16; IEEE/ACM TASLP 2021) is also prior, has no record in the collection and is not listed as a known study without source text. It is the journal extension of [5], with new integration experiments, so it is a distinct report rather than a version of [5], unless the review merges it explicitly with a reason. Yu et al.'s own statement that "the only previous work in this direction was reported in [23]" (notes p3) missed Barker and Shao too, so it should not be used to bound the population. Neither paper takes all faces, so the verdict direction stands, but the counts are published in the Verdict, the table and the Appendix.
   Fix: add Barker and Shao 2007 (read; one target face) and Yu et al. 2020-11 (one target face; counted as having no source text, or merged with [5] with a stated reason). Update to "4 of 4" or "5 of 5" in the Verdict, the M06 section, slots.json `n`/`matched`, extra.json, the audit's slug-suffixed design counts and the Appendix. Widen the recognizer keyword set (for example "speech fragment decoding", "target speaker", "masker") and record the change in the Appendix.

3. **Minor. Rose et al.'s "first" claim is paraphrased into a narrower claim than they make.**
   Text at fault: "Rose et al. claim to be "the ﬁrst" with all mouth tracks feeding a multi-talker transducer [3] [concurrent]".
   Evidence: the full sentence (notes c1, Sec. 1) is "the paper is the ﬁrst to present techniques for exploiting both audio and visual features for decoding overlapping utterances from multiple speakers". That is a broad priority claim, and Chao et al. 2016 [4], Yu et al. 2020 [2][5] and Barker and Shao 2007 contradict it.
   Fix: quote the sentence in full and add that [4], [2] and [5] predate it. That point favours the review's own argument.

4. **Minor. The Dual Decoder versus Dual Attention point omits that the ranking reverses.**
   Text at fault: "The Dual Decoder over Dual Attention ranking rests on gaps of 0.1 to 0.6 points without spread<!--calc-->".
   Evidence: in Table 1, with the Concat encoder, Dual Attention beats Dual Decoder (16.30% against 16.84% under minimum permutation; 16.31% against 16.87% under fixed order; notes t9). The claims.md calculation uses only the Query Vision and audio-only pairs.
   Fix: "The ranking of Dual Decoder over Dual Attention reverses with the Concat encoder (16.30% against 16.84%), and the gaps run from 0.1 to 0.6 points with no spread reported<!--calc-->."

5. **Minor. The author-list correction for the record is not stated in a form anyone can act on.**
   Text at fault: extra.json / .json `verification_status`: "authors and title from the first page (one record lists a different author set)".
   Evidence: papers/isca-wu21e-cocktail/source/manifest.json, registration.json and article.md (row f-t2) list "Wu, Nishimura, Ogawa, Tawara, Yoshioka". The paper's first page and the DOI record of 10.21437/Interspeech.2021-2128 give Yifei Wu, Chenda Li, Song Yang, Zhongqin Wu, Yanmin Qian. The sibling record isca-wu21e_interspeech is correct. The review's byline, refs.json, .bib and row are correct. Reference [1] links to the isca-wu21e-cocktail page, which shows the wrong authors.
   Fix: replace the entry with "Authors per the paper's first page and the DOI record: Yifei Wu, Chenda Li, Song Yang, Zhongqin Wu, Yanmin Qian; the isca-wu21e-cocktail entry lists Wu, Nishimura, Ogawa, Tawara, Yoshioka and needs correcting". Keep the words "Crossref", "registry" and "metadata" out of the JSON. Pass the same correction to the hand-off, because the wiki is read-only here. Consider listing isca-wu21e_interspeech first in [1].

6. **Minor. `short` claims "First" without the concurrent qualifier.**
   Text at fault: "First recognizer to feed every talker's face to one encoder for two-talker speech: 9.10% WER, half its audio-only baseline."
   Evidence: Rose et al. 2021 [3] [concurrent], at the same conference, also feed all mouth tracks to a multi-talker recognizer (notes c1). The all-face fusion itself predates both (finding 1).
   Fix: for example, "With a same-conference Google system, the first recognizer to transcribe two overlapping talkers from every talker's face in one encoder: 9.10% WER, half its audio-only baseline, but no matched earlier result and no control splitting lip content from face order." Trim to 200 characters.

7. **Minor. The Afouras et al. reference gives the early-access year only.**
   Text at fault: "*IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2018. doi:10.1109/TPAMI.2018.2889052".
   Evidence: the DOI record gives vol. 44, no. 12, pp. 8717-8727, December 2022 (arXiv 1809.02108, 2018-09; online 2018).
   Fix: "IEEE TPAMI 44(12): 8717-8727, 2022 (online 2018)". Keep the 2018 first-public date for the chronology.

8. **Minor. Recognizer strength at the standing is left unstated.**
   Text at fault: "the best earlier LRS2 overlap result, 10.31% ... comes from differently prepared mixtures".
   Evidence: Yu et al.'s recognizer reaches 5.93% audio-visual WER on clean single-talker LRS2 (Table 1 of [2]), and the target reports no single-talker clean result (notes t27). So beyond the mixtures, the back-end strength of the two sides is also unknown.
   Fix: add one clause to the standing basis, or a question for the authors: "What is the clean single-talker LRS2 WER of the back end?"

Count: 8 findings (2 major, 6 minor).
