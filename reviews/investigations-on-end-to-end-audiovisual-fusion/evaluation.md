Evaluator: a language model separate from the writer

# Evaluation: investigations-on-end-to-end-audiovisual-fusion (arxiv-1804.11127)

Checked against the target (`papers/arxiv-1804.11127/source/text.txt`, Tables 1-4, Secs. 1-6), Wand & Schmidhuber 2020 (`isca-wand20-fusionarch`, Table 1, Sec. 4), Petridis et al. 2017 (`arxiv-1709.04343`), WLAS (`arxiv-1611.05358`, Sec. 3.3, Table 5), Wand et al. 2016 (`arxiv-1601.08188`), Gergen et al. 2016 (`isca-gergen16-streamw`), Abdelaziz & Kolossa 2014 (`isca-abdelaziz14-streamw`), Dr. SHAP-AV (`arxiv-2603.12046`), and the M06 audit population. DOIs for [1]-[4], [8] and [10] all match their titles, pages and years in the DOI registry. Body length 6,800 characters (inside the limit). No banned words found before the Appendix.

Checked and correct: 86.9% vs 74.4% at -5 dB (Table 3, single-level training; 48.8% error reduction checks); 96.2% vs 95.3% clean; Table 4 saliencies (1.87/2.05 audio, 5.37/6.27 video, all-level) and the ratios 2.87 and 3.06; 13 evaluation speakers (#22-#34); 3,200 pixels (80x40); 2020 Table 1 (clean-audio training, evaluation speakers): intermediate fusion 97.3%, fixed-weight 97.9%, two-step 98.0%, untrained noise 63.1% vs 85.8%; Wand 2016 79.6% on speakers 10-19; the 7 joint networks in the population (arxiv-1611.02879, WLAS, Sanabria, Tian & Ji, Chao 2016, Miao 2016, Petridis 2017), none cited in the target's Sec. 2; Petridis et al. labelled prior (arXiv v1 12 Sep 2017, AVSP 25 Aug 2017; more than 6 months before the target's April 2018 first public date).

## Findings

1. **Major: the standing basis is factually wrong; earlier audio-visual GRID results under babble exist, and the target cites them.**
   Text at fault: Verdict "no earlier audio-visual result existed for speaker-dependent 51-word GRID recognition under babble"; `standing.basis` "No earlier study reports audio-visual accuracy on GRID words under babble"; `short` "No earlier audio-visual result on this GRID word task".
   Evidence: Gergen et al., Interspeech 2016 (the target's ref. [15], in the review's own population as `isca-gergen16-streamw`): GRID, "speaker-dependent models ... 51 single-stream left-to-right word HMMs", NOISEX babble at 0-15 dB, audio-visual turbo decoding accuracy 88.43% (fixed weights) and 92.81% (dynamic weights) at 0 dB babble (Table 3). Abdelaziz & Kolossa, Interspeech 2014 (`isca-abdelaziz14-streamw`): GRID, speaker-dependent word HMMs, NOISEX babble 0-15 dB, AV accuracy with MLP-estimated weights 0.8513 at 0 dB babble. Abdelaziz et al. 2015 (the target's ref. [4]) uses the same setup. These are connected-sentence recognition with an HMM grammar, a different babble source, 0 dB as the lowest SNR and a different train/test split, while the target classifies pre-segmented words, so "no shared measure" can still stand, but not for the reason given. The target at 0 dB reaches 90.9%, the nearest number to compare.
   Fix: keep "no shared measure", but replace the reason in Verdict, `standing.basis` and `short` with: "earlier speaker-dependent GRID audio-visual results under babble (Gergen et al. 2016: 92.81% at 0 dB with dynamic stream weights; Abdelaziz and Kolossa 2014) decode connected sentences with word HMMs at 0-15 dB SNR, while this paper classifies pre-segmented words at -5 to 5 dB, so the numbers do not compare." Cite Gergen 2016 as a reference. Rewrite `short` so it no longer claims there is no earlier result.

2. **Major: M06 `ahead` rests on an analysis rather than a decoder component, and the analysis's finding was shown earlier on the same corpus and noise.**
   Text at fault: Verdict "Measuring that reliance by input-gradient saliency is ahead by design: none of the 92 earlier studies measured it"; M06 "Verdict: ahead, by design, for the analysis"; M06 table cell `ahead`.
   Evidence: (a) M06 is processing and decoding. The decoder itself is judged standard by the review (7 of 92 earlier joint networks, Petridis et al. eight months earlier), so the only thing earning `ahead` is a post hoc diagnostic that does not change recognition. Writer lessons: "A novel component shown once is 'standard'". (b) The substantive finding, that the recognizer leans more on video as babble rises, was shown earlier on GRID with babble through stream weights. In Gergen et al. 2016 Table 1 the oracle audio/video weight ratio falls from 4.00 (clean) to 0.06 at 0 dB babble, and Fig. 2 plots per-frame audio and video weights under babble. Abdelaziz & Kolossa 2014 estimate those weights from reliability measures. The inclusion rule's choice to count stream weights as "fusion design" is defensible for the count, but the review never tells the reader that earlier work already established the effect. (c) WLAS Sec. 3.3: "we observe that the audio signal dominates" is an earlier, informal observation of modality reliance in a jointly trained network, and the review quotes it without weighing it against "none measures". (d) The review itself says audio and video saliencies do not share a scale and that the adaptation claim outruns the evidence. Credit as a first demonstration is weak when the review rejects the demonstration's own conclusion.
   Fix: either set M06 to `standard` (joint network standard; saliency is a first post hoc attribution for an implicit-fusion recognizer, noted as such without earning `ahead`), or keep `ahead` only with an explicit sentence justifying why a diagnostic counts as a decoder component. Either way, add to the M06 section: "That noisier audio shifts reliance to video was shown earlier with explicit stream weights on GRID babble (Gergen et al. 2016, Table 1: audio/video weight ratio 4.00 clean to 0.06 at 0 dB); the paper's novelty is measuring it in a network without explicit weights." Update the Verdict, `short` and verdict.json `position` to match.

3. **Minor: the adaptation critique omits the significant video rises in the all-level network and overstates the audio rise.**
   Text at fault: "audio saliency rises with noise as video saliency does (1.87 to 2.05 against 5.37 to 6.27, clean to -5 dB, Table 4)"; "there the video-to-audio saliency ratio moves from 2.87 to 3.06".
   Evidence: Table 4 (all-level) audio values are 1.87, 1.89, 1.88, 2.05, flat until -5 dB. Video values are 5.37, 5.54*, 5.65*, 6.27*, with every step starred as significant. So within one network, video saliency does rise significantly at each step. The authors themselves state that the "acoustic saliencies, however, behave differently" (Sec. 5) and that they "did not obtain a consistent result on the audio saliency" (Sec. 6).
   Fix: "In the all-level network video saliency rises significantly at every step (5.37 to 6.27, Table 4), but audio saliency is flat to 0 dB and then also rises (1.88 to 2.05), so the ratio moves only from 2.87 to 3.06<!--calc-->; a rise in both gradients is also what a less confident network would show, and no removal test separates the two." Credit the authors' statement that audio saliency behaves differently.

4. **Minor: "the clean-audio gain is untested" is stated as fact.**
   Text at fault: Verdict "as the clean-audio gain is untested"; Claims "Sec. 6 tests only noisy conditions".
   Evidence: Sec. 6 says statistical tests are performed "where appropriate" and that "all improvements on noisy audio data are significant". The Table 3 caption marks significant improvements with *, and the clean rows carry none. Whether the clean gain was tested and found not significant, or not tested, is not stated.
   Fix: "the clean-audio gain carries no significance mark (Table 3)".

5. **Minor: between-speaker standard deviation is used as if it were a significance test.**
   Text at fault: "within speaker standard deviations of 1.7-2.5 points (Table 3)".
   Evidence: the authors use paired t-tests across speakers. A 0.9-point paired gain can be significant even when it is smaller than the between-speaker SD.
   Fix: drop the SD comparison, or word it as "smaller than the spread across speakers, and not marked significant".

6. **Minor: "a re-implementation of this paper's network" is an inference beyond the source.**
   Text at fault: Verdict and `standing.today` "a re-implementation of this paper's network reaches 97.3%".
   Evidence: 2020 Sec. 4: "Intermediate fusion (figure 2a) is our baseline from [3]". It is the same group's 2018 network, rerun as the baseline (97.3% vs 96.2% in 2018, a gap the 2020 paper does not explain).
   Fix: "the 2018 network, rerun as the 2020 baseline, reaches 97.3%".

7. **Minor: wrong location for the Petridis babble experiment.**
   Text at fault: "under NOISEX babble eight months earlier (Sec. 1 of [[4]])".
   Evidence: the babble experiments are in Sec. 5.2 (OuluVS2, NOISEX babble 0-20 dB, Table 4 of [4]). Sec. 1 only mentions noise in general.
   Fix: "(Sec. 5.2 of [4])".

8. **Minor: the early-fusion result is presented as the paper's own transferable result, though the authors present it as confirming earlier work.**
   Text at fault: "The layer search adds one transferable result: input-level fusion is substantially worse than fusion after modality-specific layers (Sec. 4.2)".
   Evidence: Sec. 4.2: "gives substantially worse results than fusion at higher levels in the neural network, confirming the related observation in ref. [14]" (Meutzner et al. 2017).
   Fix: "The layer search confirms, as the authors note, the earlier observation of Meutzner et al. (2017) that input-level fusion is substantially worse ... (Sec. 4.2)."

9. **Minor: one "next" item was already done on this split.**
   Text at fault: "M03: the joint network against late fusion and modality-dropout training on the same split."
   Evidence: [2] already compares this network with fixed-weight late fusion and trainable fusion on the same speakers (Table 1 of [2]).
   Fix: limit it to modality-dropout training, or to late fusion under babble training, which [2] does not run.

10. **Minor: the M06 state-of-the-art cell omits the deciding conditions.**
    Text at fault: table cell "98.0% clean audio, same split [[2]]".
    Evidence: the 98.0% comes from clean-audio training and clean test, 13 evaluation speakers, with no babble training. The paper's headline condition (-5 dB trained babble) has no later result.
    Fix: "98.0%, clean-audio training and test, 13 evaluation speakers [2]; no later result with babble training".

Count: 10 findings (2 major, 8 minor).
