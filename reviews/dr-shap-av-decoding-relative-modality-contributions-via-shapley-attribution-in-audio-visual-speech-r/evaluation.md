Evaluator: a language model separate from the writer

# Evaluation: Dr. SHAP-AV review (arxiv-2603-12046-drshapav)

Sources checked: target v1 text (wiki arxiv-2603-12046-drshapav, sha256 6521e4a6…, arXiv v1 2026-03-12) and v2 (arxiv-2603.12046; Finding/Sec. 4.1 numbers unchanged); Wand 2018 (arxiv-1804.11127, Table 2 and Sec. 5); Lin & Harte (arxiv-2412.17129, Sec. IV.A); Dai 2024 (arxiv-2403.04245); Buitrago (arxiv-2609.31961, Sec. 4.4); the M06 audit (150 candidates); arXiv API first-public dates; a web search for earlier Shapley AVSR work (none found before the target, so the first-of-kind claim stands). Gate rerun: check_review.py 0 FAIL / 0 WARN, body 6,779 characters.

## Findings

1. **major. The standing anchor misdescribes Wand 2018.**
   Text at fault (Verdict sentence 1; also verdict.json `standing.prior_best`, `short`, M06 section, linkedin.txt): "the best earlier measurement, gradient saliency on one GRID word classifier, had already shown the same shift (audio saliency 1.50 to 1.19, video 4.00 to 6.05 from clean to -5 dB babble)" and "Its central finding, a shift toward video under noise, replicates the 2018 result across architectures."
   Evidence: Wand Table 2, left half, is "Training on single noise level": a separate fusion system is trained for each noise level. All experiments are also speaker-dependent, and the values are averaged over the development speakers (Sec. 2; Table 2 caption). So 1.50→1.19 / 4.00→6.05 compares different trained systems, not one classifier tested at different SNRs. The matched condition is one model tested across SNR, which is what the target does with each checkpoint. That is Table 2's right half, "Training on all noise levels": there, audio saliency *rises* from 1.49 to 1.61 while video rises from 5.45 to 6.20. Wand himself writes that "the acoustic saliencies, however, behave differently" (Sec. 5). The values are also unnormalized absolute gradients, not shares. As a share, audio goes from 21.5% to 20.6% in the one-model condition<!--calc-->, against 27.3% to 16.4% across the separate systems<!--calc-->.
   Fix: describe the prior as "gradient saliency of speaker-dependent GRID word classifiers". State that video saliency rose with noise in both training regimes, but audio saliency fell only across separately trained systems; in one model trained on all noise levels it rose (1.49 to 1.61) (Table 2). Then replace "replicates the 2018 result" with: the target is the first to show, within single trained models, a falling audio share under noise, which Wand's one-model condition did not show. Make the same change in `standing`, `short` ("it repeats a 2018 finding") and linkedin.txt.

2. **major. The state-of-the-art paper is later, not concurrent.**
   Text at fault: "the closest [concurrent] work (2026) [[6]]"; reference 6 "[concurrent]"; Appendix "4 [concurrent]", "Concurrent: … gradient attribution 1 [[6]]", "later: none"; verdict.json `today` "the closest concurrent study"; also "No later study measures modality shares…".
   Evidence: arXiv API: 2609.31961 v1 first public 2026-09-25. The target's v1 is 2026-03-12, so the ±6-month window ends on 2026-09-12. Buitrago falls 13 days after that. The audit's month-level cutoff ("2025-09 to 2026-09") hides this, and its candidate row also gives a wrong year (2025).
   Fix: label [6] [later]. Change the Appendix to 3 concurrent and 1 later (gradient attribution [6]). Write the State-of-the-art line as "The only later attribution study, [later] 2026 [6], applies Integrated Gradients to two variants of one model…", and update `standing.today` to match.

3. **major. The "upper bound" inference about absolute values is unsupported and stated as fact.**
   Text at fault: "so the 39-46% bounds useful reliance from above and the audio bias of Finding 1 is partly harmful influence<!--calc-->." (claims section). The linkedin.txt line "the 'persistent audio bias' partly reflects that" repeats it.
   Evidence: Eq. 6 takes absolute values in both the numerator and the denominator, for audio and video alike (Sec. 2.3.1). Video features with negative φ are counted too. Without signed values, the signed audio share could be higher or lower than the absolute share, so 39-46% is not an upper bound on anything. The paper reports no signed attributions, so "partly harmful influence" is a hypothesis, not a result.
   Fix: "At -10 dB, audio features that lower the token probability count toward the audio share as fully as helpful ones, so the 39-46% does not show how much of the audio attribution is helpful; signed shares, which the paper does not report, are needed before Finding 1 can be read as reliance." Soften linkedin.txt in the same way ("may partly reflect").

4. **minor. Lin & Harte's result is misquoted.**
   Text at fault: "Lin and Harte had proposed effective SNR gain as the visual-contribution measure to report alongside WER and found Auto-AVSR lowest, at 2.5 dB on LRS3 [[5]]".
   Evidence: Sec. IV.A gives Auto-AVSR "the lowest effective SNR gain of 3.7 dB on LRS2 and 2.5 dB on LRS3", but then AV-RelScore "achieves … the lowest of 2.3 dB on LRS3". On LRS3, Auto-AVSR is not lowest. The metric also comes from their ref. [8]; Lin & Harte re-base it at the 0 dB audio-only WER and recommend reporting it.
   Fix: "Lin and Harte recommended reporting effective SNR gain (re-based at 0 dB) alongside WER and measured 2.5 dB for Auto-AVSR on LRS3, the lowest of three systems on LRS2 (3.7 dB) [5]."

5. **minor. `<!--calc-->` marks sentences that contain no arithmetic.**
   Text at fault: Verdict "…as contribution (Sec. 2.3.1)<!--calc-->."; "…partly harmful influence<!--calc-->."; "…not validity<!--calc-->."
   Evidence: rule 8 reserves the marker for the review's own arithmetic. These sentences are inferences. Only "video 27-37%" (100−73, 100−63) is arithmetic.
   Fix: remove the marker from those three sentences, and word each as the reviewer's inference where it is not in the paper.

6. **minor. An author-stated property is presented as the review's finding.**
   Text at fault: "The shares measure output sensitivity, not how much accuracy depends on a modality, and the two results are not reconciled."
   Evidence: the authors say this themselves. Shapley values are "performance-agnostic: they quantify how models utilize inputs based solely on prediction behavior, not on whether the output is correct" (Sec. 1; again in Sec. 2.1).
   Fix: credit it: "The authors define the shares as performance-agnostic (Secs. 1, 2.1), yet they offer them as a diagnostic beside a drop-modality test (Fig. 1) that they never relate to the shares." The point that the two results are not reconciled stays as the review's finding.

7. **minor. The mechanism explanations are cited at the wrong location.**
   Text at fault: "The attention, MLP-fusion and pre-training explanations (Sec. 4.1; the first offered by the authors as a conjecture) have no ablation."
   Evidence: the pre-training explanation is in Sec. 4.2 ("likely reflects its self-supervised pre-training"). The duration explanations in Sec. 4.5 are worded "We attribute" and "We hypothesize". The MoE explanation in Sec. 4.1 is hedged "likely".
   Fix: cite Secs. 4.1, 4.2 and 4.5, and note that the authors hedge all of them ("conjecture", "likely", "hypothesize").

8. **minor. An internal inconsistency in the paper is not noted.**
   Evidence: the Sec. 1 Summary of Findings (Finding 1) gives "38-46%" at -10 dB, while Sec. 4.1 gives "39-46% for most models". The Summary also omits the "most models" qualifier, although Auto-AVSR stays near 57% at every SNR (Sec. 4.1) and Whisper-Flamingo stays at 88.3% at -10 dB on LRS2 (Table 1).
   Fix: one clause in the claims section: the headline range in Sec. 1 drops the "most models" qualifier that Sec. 4.1 needs (Auto-AVSR ~57%; Whisper-Flamingo 88.3% on LRS2).

9. **minor. linkedin.txt carries findings 1 and 3, and its labelling is unclear.**
   Text at fault: "a 2018 gradient-saliency study on GRID words already showed audio saliency falling and video rising as babble grew"; "the 'persistent audio bias' partly reflects that". "Review:" also opens both the first and the last line.
   Fix: "a 2018 gradient-saliency study on GRID words already showed video saliency rising with babble (audio saliency fell only across separately trained systems)". Soften the absolute-value line as in finding 3. Start the first line with the paper title instead of "Review:". The other numbers (63-73%, 39-46%, Fig. 1, masking and babble differences) match the paper.

10. **minor. Reference [5] has no DOI.**
    Evidence: arXiv 2412.17129 records DOI 10.1109/ICASSP49660.2025.10888423 (ICASSP 2025). The remaining identifiers check out: 2603.12046, 1804.11127 (ICASSP 2018, pp. 3041-3045), 2312.10088, 2403.04245 (CVPR 2024, pp. 27445-27455, authors match the source) and 2609.31961 all match their titles.
    Fix: add the DOI to the md, bib and json for [5].

Checked without finding a problem: the `ahead` verdict for M06 holds by design as a first demonstration. No earlier Shapley attribution of an AVSR model was found in the collection or on the web, and the result repeats across six models and two datasets. Every other quoted number (39-46%, 63-73%, ~57%, 39% versus 40%, 2.90/1.70, 20 longest utterances, the NOISEX/MUSAN split, the masking points) matches v1. The format, length (6,779), banned-word and table checks pass. Table rows other than M06 show "–" in the state-of-the-art column.

Count: 10 findings (3 major, 7 minor).
