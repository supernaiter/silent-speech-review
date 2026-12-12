Evaluator: a language model separate from the writer

# Evaluation: Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments (isca-chao16-spktarget, doi:10.21437/Interspeech.2016-599)

Checks I ran: the target text (wiki papers/isca-chao16-spktarget/source/text.txt, which is the Interspeech 2016 article, pp. 2120-2124) against every number and section reference. The priors were Shao and Barker 2006 Table 3, Kristjansson 2006 Table 3, Barker and Shao 2007, Nakadai 2003, Khan 2013 and Khan 2015 (wiki texts), Nguyen 2025 Table 1, and Shi et al. 2022 Table 2 (arxiv-2201.01763). I checked all ten DOIs and both arXiv ids against Crossref and arXiv. All match their titles, venues and years. Nguyen arXiv v1 is 2025-06-02 and Chao arXiv is 2019-06-13, so the dating is right. check_review.py gives 0 FAIL, 0 WARN, body 6,781 characters.

These numbers match the paper: 26.3 / 4.4 / 3.6 / 4.0 / 3.9 / 4.4 / 3.4 (Table 2), 31 speakers, 34-dim one-hot (Sec. 3.2.3), 4 vs 5 layers of 2,048 (Sec. 3.3), 540 test utterances, 83% relative<!--calc-->, about 26 of 3,240 words<!--calc-->, Shao 49.63 / 76.44 / 73.09, Kristjansson SG 10 / DG 9 at 0 dB, and Nguyen AV1 3.5% (one interferer, 0 dB) with the 1526 h added set.

## Findings

1. **Major: the M06 population wrongly excludes two earlier AV separation-then-recognition studies.**
   - Text at fault (Appendix): "Excluded: four audio-visual separation records without a recogniser". Also "Prior population 3", "3 of 3" and "0 of 3", and in the body "all 3 earlier audio-visual recognisers of simultaneous talkers".
   - Evidence: Khan and Milner, "Speaker Separation Using Visual Speech Features and Single-channel Audio" (Interspeech 2013, doi:10.21437/Interspeech.2013-723, wiki isca-khan13-vissep) transcribes the separated target. It runs "an unconstrained monophone speech recogniser … 44 monophone HMMs" over two-talker mixtures at -10 to 20 dB SIR, and its accuracy table covers NSS and H1-H4.
   - Khan, Milner and Le-Goff, "Using audio and visual information for single channel speaker separation" (Interspeech 2015, doi:10.21437/Interspeech.2015-360, wiki isca-khan15-avsep), also transcribes the target. It uses GRID, a male target and a female masker at 0 dB. Recognition is "a whole word speech recogniser trained on the GRID database", with "an accuracy of 72% – in clean conditions recognition accuracy for the target speaker is 94%".
   - Both meet the review's own inclusion rule ("transcribe at least one named talker, with visual input from the talkers"). Both are AV separation followed by ASR, which is exactly the design family the caller asked about.
   - Journal versions outside the wiki should also be listed, and merged or counted:
     - Nakadai et al., Speech Communication 44 (2004) 97-112, doi:10.1016/j.specom.2004.10.010
     - Shao and Barker, Speech Communication 50 (2008) 337-353, doi:10.1016/j.specom.2007.11.002 (GRID multi-speaker stream-weight AVSR)
     - Barker and Shao, IEEE TASLP 17 (2009) 446-458, doi:10.1109/TASL.2008.2011534 (AV fragment decoding, energetic and informational masking)
   - Fix: make the population 5 distinct prior designs (Nakadai 2003, Shao and Barker 2006, Barker and Shao 2007, Khan 2013, Khan 2015), with the 2004/2008/2009 journal versions merged as versions. Then:
     - Usual design: separation before recognition 3 of 5 (Nakadai, Khan 2013, Khan 2015); clean-trained stream weighting or fragment selection 2 of 5.
     - Trained on mixtures with target lips: 0 of 5.
     - Update the M06 table count, slots.json n/matched, the audit, and the Verdict sentence "none of the 3 earlier …".
     - Name Khan 2015 (GRID, 0 dB, AV separation then GRID recogniser, 72% word accuracy, one fixed speaker pair) in the standing as a second nearest prior.
   - The `ahead` verdict survives on 0 of 5.

2. **Major: "train on clean speech" is wrong for Nakadai 2003.**
   - Text at fault: "all 3 earlier audio-visual recognisers of simultaneous talkers train on clean speech and handle the competing talker outside the acoustic model". Also the table cell "Recogniser trained on clean speech; …".
   - Evidence (Nakadai 2003, Sec. 4): "To create training datasets for acoustic models, each speech is separated from recorded data (single, double and triple) by the ADPF … The separated speeches are clustered by speaker and direction. As a result, 51 data sets". The DS-dependent acoustic models are trained on separator output from real simultaneous-talker recordings, not on clean speech. Khan 2015 likewise only applies a clean-trained recogniser after separation.
   - Fix: "two of the earlier recognisers are trained on clean speech (Shao 2006, Barker 2007). The others recognise separator output, one with acoustic models trained on separated mixtures (Nakadai 2003). None takes the target's lips as a direct input to a recogniser trained on the raw mixture."

3. **Major: the M06 `ahead` argument misses the audio-only mixture-trained DNN precedent on the same GRID two-talker task.**
   - Text at fault: "Verdict: ahead. Training on the mixture lets the network learn which energy goes with the target's mouth." Also the bullet "26.3% is not the attainable audio-only level", which cites only the 2006 challenge systems.
   - Evidence: Weng, Yu, Seltzer and Droppo, "Deep Neural Networks for Single-Channel Multi-Talker Speech Recognition", IEEE/ACM TASLP 23(10):1670-1679, 2015, doi:10.1109/TASLP.2015.2444659 (preceded by ICASSP 2014). It trains DNN acoustic models directly on two-talker mixtures of the Speech Separation Challenge GRID data, without separation, and gives the network a target cue (higher/lower energy talker).
   - So training a hybrid DNN on the mixture was already prior in 2015, and an audio-only mixture-trained recogniser with a target cue already existed for this very corpus. What is new is only feeding the target's lips (and identity) into such a network.
   - Fix:
     - Word the `ahead` as a first demonstration of target-lip input to a recogniser trained on the raw mixture, against 0 of 5 AV priors.
     - Credit mixture training to Weng 2015 [prior, audio-only].
     - Mark "lets the network learn…" as an inference ("presumably").
     - In the baseline bullet, cite Weng 2015's mixture-trained, target-cued audio-only DNN as the reference that 26.3% should have been compared with. Take its 0 dB figure from the paper itself; it is not in the wiki.

4. **Major: the "today" figure is not the best one-interfering-talker result, and the LRS2 restriction is not justified.**
   - Text at fault (Verdict): "single-target recognition with one interfering talker at 0 dB now reaches 3.5% WER on LRS2 [3]". Also the M06 "State of the art: … the best single-target result is 3.5% WER with one interfering talker at 0 dB on LRS2".
   - Evidence: the 3.5% is correctly read from Nguyen 2025 Table 1 (AV1, 1 interferer, 0 dB). However, Shi, Hsu and Mohamed, "Robust Self-Supervised Audio-Visual Speech Recognition" (arXiv 2201.01763, Interspeech 2022, doi:10.21437/Interspeech.2022-227), Table 2, reports 2.9% WER at 0 dB for the "speech" condition. There "a secondary speech utterance is randomly mixed into the primary one", one interfering talker, on LRS3 with 433 h labelled data.
   - That result is earlier (2022) and lower. Since the review already compares across corpora (GRID vs LRS2), choosing LRS2 over LRS3 is arbitrary.
   - Nguyen's 3.5% also uses a 1526 h added set. Note too that Shi et al. footnote that LRS2 was unavailable to them, so the two cannot be put on one corpus.
   - Fix: state "today" as the best one-interfering-talker 0 dB result with its corpus and conditions. For example: 2.9% WER on LRS3 (Shi et al. 2022, AV-HuBERT, 433 h labelled; [later]) and 3.5% on LRS2 (Nguyen 2025, 1526 h added set), both open-vocabulary, against GRID's command grammar. Or justify LRS2 explicitly. Add the reference. Also check later LRS3 speech-interferer results before calling either the best.

5. **Minor: verdict.json `standing.today` is null while the Verdict prose gives a today figure.**
   - Text at fault: `"today": null` next to "now reaches 3.5% WER on LRS2".
   - Fix: fill `today` with the corrected figure from finding 4 and its conditions.

6. **Minor: the extra hidden layer is attached to the wrong comparison.**
   - Text at fault (Verdict): "The ranking of identity ahead of vision rests on 3.6% against 4.4% … with an extra hidden layer in the targeted audio-visual models (Sec. 3.3)". Also the bullet "Size and training. Targeted audio-visual models have 5 hidden layers against 4".
   - Evidence: Sec. 3.3 says "The number of hidden layers for audio-only models and speaker-independent audio-visual models is 4, while it is 5 for speaker-targeted and speaker-dependent audio-visual models". The 3.6% identity result is reached by the targeted audio-only model B, which has 4 layers, the same as the 4.4% audio-visual model. The extra layer is no confound for identity vs vision. The real confound there is the extra adaptation training (Sec. 2.2).
   - The extra layer instead bears on the authors' capacity explanation (Sec. 3.4): the targeted AV model has more capacity yet gains nothing.
   - Fix: replace "with an extra hidden layer in the targeted audio-visual models" with "with the identity models trained further from the speaker-independent ones (Sec. 2.2)". Rewrite the bullet to say the 5-layer targeted AV models still do not beat 4-layer targeted audio-only ones, which weakens the authors' capacity explanation.

7. **Minor: the paper's own analogy is misquoted.**
   - Text at fault: "the code is the audio-only speaker code the paper cites (Sec. 1)".
   - Evidence (Sec. 1, last paragraph): "We complement the acoustic features with information of the target speaker's identity in embeddings similar to i-vectors in [4]". Speaker codes [7]-[10] are cited separately.
   - Fix: "the code is an identity input like the i-vector [4] and speaker-code [7]-[10] inputs to audio-only DNNs that the paper cites (Sec. 1)".

8. **Minor: the M03 `standard` does not address the first-demonstration route.**
   - Text at fault: "Verdict: standard." for M03.
   - Evidence: a single network trained on mixtures and conditioned on a target-identity input, to pick which talker to transcribe, is the target-speaker ASR idea that later work develops with enrolment embeddings (e.g. SpeakerBeam-style target-speaker recognition, 2017-2018 [later]). The review shows that known identity already selected speaker-dependent models [4], [5]. It does not say why identity *as an input to one shared mixture-trained network* is not a first demonstration.
   - Fix: add one sentence. For example: identity as an input picking the target in a mixture-trained recogniser appears here first among AV recognisers. But the one-hot over enrolled speakers is functionally the speaker-dependent selection of [4], [5], so it stays standard. Or move to `ahead` if the writer judges the first-demonstration rule to apply.

9. **Minor: the M06 known-item recall is circular.**
   - Text at fault (Appendix): "Known-item recall 1.0 (3 of 3)".
   - Evidence: the audit seeds are the three population members themselves ("seeds: the three earlier studies of the dated population"). The same search returned Khan 2013/2015 and then excluded them wrongly (finding 1).
   - Fix: recompute recall with seeds that do not define the population, for example the target's reference list plus the journal versions in finding 1, and report it.

10. **Minor: an inference is stated as fact.**
    - Text at fault: "Equal-weight mixing with the mixture cut to the target's length (Sec. 3.1) leaves only length to tell which talker is wanted."
    - Evidence: Sec. 3.1 states the mixing and length rule only. That the network relies on length is the reviewer's inference. The point itself is sound.
    - Fix: "… presumably leaves only length …".

Not at fault:
- The "no shared measure" standing holds. No earlier or later work in the wiki, or among the papers citing the target (Rose 2021, Yu 2020, Nguyen 2025, Liu 2023, CHiME-9 system), transcribes GRID two-talker mixtures with this split and scoring. The challenge scores letter and digit, and Shao 2006 uses gender-fixed maskers.
- The Kristjansson 9% and 10% are correctly restricted to different- and same-gender pairs; Chao excludes same-talker masking.
- Format, language, slot codes in `short`, M12 handling and state-of-the-art cells are fine.

Count: 10 findings (4 major, 6 minor).
