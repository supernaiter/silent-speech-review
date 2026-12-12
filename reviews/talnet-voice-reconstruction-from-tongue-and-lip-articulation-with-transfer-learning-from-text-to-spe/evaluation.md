Evaluator: a language model separate from the writer

# Evaluation: TaLNet (doi-10.1609-aaai.v35i16.17693)

Checked against the target's source text (AAAI PDF, sha256 ebbcd166...), the TaL corpus paper (arXiv 2011.09804 v1), Zheng et al. (arXiv 2304.05574), Lip2Wav (arXiv 2005.08209), LipSound (Interspeech 2019), Csapó et al. 2020 (arXiv 2008.03152), Zainkó et al. 2021 (arXiv 2107.12051), Angrick et al. 2019 (J. Neural Eng.), Mira et al. 2021 (arXiv 2104.13332), the M03/M06 audits, and Crossref/arXiv for every DOI and arXiv id.

Numbers verified correct against the sources: 36.5±10.8 and 55.9±9.9 WER for TaLNet and TaLNet*, 53.6±11.8 for the BLSTM baseline (Table 1); 54.3±10.6 for w/o ss (Table 3); 34.4 audible and 77.3 silent WER (Table 4); Table 2 values 62.6→41.1 (1 speaker) and 33.7→17.5 (75 speakers), all on test speaker 70ms; 460 h and 1150 LibriTTS speakers; 20 listeners; 1800 test utterances (24 per speaker for 75 speakers); TaL corpus Table 6 Tongue+Lips TaL80 53.5±11.7 WER with the ESPnet recognizer; Zheng et al. Table 1 TaLNet 26.890 → 17.309 (vocalized) and 59.960 → 43.114 (silent), scored with the iFLYTEK API. Own arithmetic checks: 53.5−36.5 = 17.0, 17.0/53.5 = 31.8%; (53.6−36.5)/53.6 = 31.9%; (55.9−36.5)/55.9 = 34.7%; 55.9−36.5 = 19.4. All DOIs and arXiv ids resolve to the stated titles; venues, years and pages match (target: Crossref online date 2021-05-18, 35(16) 14402-14410). No arXiv version of the target was found.

Answers to the four focus points:
(1) Concurrency of Ribeiro et al.: arXiv v1 is dated 2020-11-19. That is about 2.5 months before the 2021-02 conference date and about 6 months minus one day before the 2021-05-18 online date, so the [concurrent] label holds under either date. The chosen date does matter for Csapó et al. 2020 (see finding 3).
(2) M03 "ahead": no measured articulatory or video system first public before 2020-08 trains or transfers its mel or acoustic decoder from an outside speech corpus. Lip2Wav, Vougioukas, Michelsanti, Lipper, LipSound, Gosztolya and the Csapó ultrasound papers before 2020-08 all train on paired data only. Kim et al. 2021 and Mira et al. 2021 are later or concurrent, and Michelsanti's overview is a review. So decoder transfer is a first. Two counterexamples hold at the vocoder level, though: Angrick et al. 2019 (finding 2) and, under the other date choice, Csapó et al. 2020 (finding 3).
(3) M06 "standard" is right. Lip2Wav does adapt the Tacotron 2 decoder and gradually decays teacher forcing (Secs. 4.4–4.5, Table 9). LipSound 2019 is a second earlier precedent (finding 4).
(4) All numbers listed above are correct. The problem is the conclusion drawn from 54.3% (finding 1).

## Findings

1. **Major.** Text at fault (Verdict, also echoed in the "main overreach" framing): "The main overreach: transfer helps only with scheduled sampling; without it, transfer gives 54.3% (Table 3)."
   Evidence: the paper defines TaLNet* as "the same as the proposed method except that the transfer learning strategy was not used", so TaLNet* (55.9%) is trained with scheduled sampling. "w/o ss" (54.3%) keeps transfer and drops scheduled sampling. The cell with neither transfer nor scheduled sampling is not reported. The review admits this itself in "Where the claims outrun the evidence" ("TaLNet* without scheduled sampling is not reported") and asks for it under Questions. So the data cannot show that transfer helps *only* with scheduled sampling. Without scheduled sampling, the untransferred model could be far worse than 54.3%. The review presents an inference as a finding, and it contradicts the review's own caveat.
   Fix: "The main overreach: the 19.4-point gain needs both parts of the recipe. Removing transfer (TaLNet*, 55.9%) or scheduled sampling (54.3%, Table 3) each brings WER back to the baseline level, and the model with neither is not reported."<!--calc--> The `short` line ("its gain also needs scheduled sampling") is supported and can stay.

2. **Major.** Text at fault (Verdict): "none of the 35 earlier neural articulatory- or video-to-speech systems trains its speech generator on an external speech corpus". Also the Appendix: "decoder or vocoder from an external speech corpus 0".
   Evidence: the topic's own inclusion rule (M03 audit, `inclusion_rule`) covers "video, ultrasound, EMG, articulography, neural recordings". This review's population drops neural recordings and gives no reason. Rules say a narrower boundary must be justified explicitly. Inside the dropped part is Angrick et al. 2019 (J. Neural Eng.; bioRxiv 2018), a prior. It maps ECoG to log-mel and then uses "a separate dataset for training our Wavenet model. The LJ-Speech corpus ..." (Sec. 2.5). That is a speech-generating component trained on an outside speech corpus, in a non-acoustic-signal-to-speech system, well before the target. The decoder-transfer first survives, because Angrick et al. transfer only a vocoder. But the claim about the "speech generator" and the vocoder count of 0 depend on an unjustified boundary.
   Fix: either justify the narrower boundary in the Appendix (for example: production signals measured at the articulators, with neural recordings left out because …), or keep the topic boundary and count Angrick et al. 2019 as a prior with an external-corpus vocoder only. In both cases, narrow the Verdict claim to the decoder: "none of the earlier systems transfers an acoustic decoder trained on an external speech corpus; external pre-trained vocoders appear earlier only in brain-to-speech work [Angrick 2019] and concurrently in ultrasound work [10]."

3. **Minor.** Text at fault (Appendix): "first public 2015-01 to 2020-07 (prior to the target's 2021-02)". JSON verification_status: "First public date taken as the AAAI-21 conference (2021-02); the proceedings appeared online 2021-05-18."
   Evidence: the date choice is defensible, since AAAI-21 was held in early February 2021 and the papers were available at the conference, but two labels depend on it. Csapó et al. 2020 (arXiv v1 2020-08-06) is concurrent only under the 2021-02 date, and only just. Under 2021-05-18 it becomes a prior, and its "WaveGlow ... pretrained model trained on the LJSpeech database" (Sec. 2.2) would then be an earlier external-corpus vocoder in ultrasound-to-speech, against the vocoder count of 0. Gaddy and Klein 2020 (arXiv 2020-10-06) would likewise become a prior. Ribeiro et al. is unaffected.
   Fix: say in the Appendix that the conference date is used and which labels would change under the online date. Phrasing the novelty claim at the decoder level, as in finding 2, makes the verdict robust to this choice.

4. **Minor.** Text at fault (M06): "Lip2Wav already conditioned a Tacotron 2 decoder on video ..." and in the Appendix "cross-signal prior [[4]]" (one prior).
   Evidence: LipSound (Qu, Weber, Wermter, Interspeech 2019; isca-qu19_interspeech, already in this review's M03 population as a prior) uses a mel generator "similar to the Tacotron2 system" with location-sensitive attention, an autoregressive decoder and teacher-forcing training, driven by lip video. That makes two earlier cross-signal sequence-decoder precedents.
   Fix: add LipSound 2019 to the M06 paragraph and the Appendix ("cross-signal priors 2: [4], LipSound 2019"), and cite it in the reference list (doi:10.21437/Interspeech.2019-1393, confirmed via Crossref).

5. **Minor.** Text at fault (M06): "The architecture alone adds nothing measurable: TaLNet* reaches 55.9% WER against 53.6% for the BLSTM decoder (Table 1)".
   Evidence: the two systems also differ in output features and vocoder (STRAIGHT MCC/F0 against mel spectrogram plus Parallel WaveGAN), as the review itself notes in the claims section. The across-speaker SDs are about 10 to 12 points. So the comparison does not isolate the architecture.
   Fix: "Without transfer, the sequence decoder does not beat the BLSTM baseline (55.9% against 53.6% WER, Table 1), though the two also differ in vocoder."

6. **Minor.** Text at fault (Verdict): "TaLNet [[1]] gave the first multi-speaker result for open-vocabulary voice reconstruction from ultrasound and lip video on the 75 TaL80 speakers".
   Evidence: the TaL corpus paper reported a multi-speaker Tongue+Lips result on the same split and recognizer (53.5%) in arXiv v1 on 2020-11-19, before the target was public on either candidate date. A standing of "first of its kind" is allowed because that result is concurrent, but the sentence as written makes a false claim about which came first.
   Fix: "TaLNet [[1]] gave the first transfer-based multi-speaker result ... : 36.5% ASR WER (Table 1) against 53.5% for the [concurrent] corpus baseline ...". Alternatively: "the first result beyond the [concurrent] corpus baseline".

7. **Minor.** Text at fault (claims section): ""Significantly outperformed all baselines" (Abstract)".
   Evidence: the source reads "Speech reconstructed using our proposed method significantly outperformed all baselines (DNN, BLSTM and without transfer learning) in terms of both naturalness and intelligibility." The quote changes the case of the first letter and drops the qualifying clause.
   Fix: quote the full sentence as written.

8. **Minor.** Text at fault (Verdict and `position`): "lowers a speaker-independent TaLNet re-run from 26.890% to 17.309% vocalized WER".
   Evidence: in Zheng et al. (Sec. 4.2), "speaker-independent" means "without speaker-dependent finetuning". The test speakers are still training speakers, the vocalized test set has one utterance per speaker, and scoring uses the iFLYTEK API. Read next to the review's own point that "multi-speaker means pooled training, not unseen speakers", the label suggests unseen speakers.
   Fix: "lowers a TaLNet re-run without per-speaker fine-tuning from 26.890% to 17.309% vocalized WER (one test utterance per speaker, commercial recognizer)".

9. **Minor.** Text at fault (Appendix, M03): "[concurrent] (2020-08 to 2021-08): 5 studies".
   Evidence: Mira et al., "End-to-End Video-To-Speech Synthesis using GANs" (arXiv 2104.13332, 2021-04; in the collection), falls in the window and is not listed. Zainkó et al. [[7]] name it as one of the few end-to-end precedents. It trains its generator on paired GRID/LRW data and uses a pre-trained PASE model only inside a loss, so it does not change the verdict.
   Fix: list it among the concurrent studies (6, none with an external-corpus decoder besides [[7]]).

10. **Minor.** Gate state of the files as delivered: `check_review.py` on this work dir reports 3 FAIL ("deciding prior arxiv-2005.08209 / arxiv-2112.04748 / isca-uttam19-hushhush was read but is not cited") plus the read-budget WARN. Body length is 6,936 characters, within limits.
   Evidence: in `<slug>.json` the references' `pid` fields hold joined strings ("cvf-prajwal20-lip2wav; arxiv-2005.08209", "arxiv-2112.04748; doi-10.1109-tnnls...", "isca-uttam19-hushhush; isca-uttam19_interspeech"), so the gate does not see the read pids as cited, although [[4]], [[9]] and [[6]] are cited.
   Fix: store the pids in the form the gate matches (one primary pid per reference, or the read pid first), then rerun until it shows 0 FAIL.

No problems found in these checks: no banned or process vocabulary in the body, JSON or `short`; English only; no slot codes in `short`; no M12 section; state-of-the-art cells are "–" throughout, which is correct because no same-task, same-condition later result exists; counts give denominators (31 of 35; 10 of 16); and the authors' own caveats (silent model untrained on silent data; forced attention needed to converge) are credited to them.

Count: 10 findings (2 major, 8 minor).
