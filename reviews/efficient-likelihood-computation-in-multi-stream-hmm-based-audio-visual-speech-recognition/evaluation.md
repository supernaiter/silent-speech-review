Evaluator: a language model separate from the writer

# Evaluation: Efficient Likelihood Computation in Multi-Stream HMM based Audio-Visual Speech Recognition (isca-marcheret04-interspeech)

Date: 2026-12-12. Sources checked: the wiki text of the target (`papers/isca-marcheret04-interspeech/source/text.txt`, ISCA published version, the article itself), the source passages of [3] JSALT 2000 (oa-W3099202502), [4] Dupont & Luettin 1998, [5] Dupont & Luettin 2000 (sc_text), [7] Potamianos et al. 2001, every DOI checked against Crossref, and two web searches for earlier cross-stream Gaussian selection in multi-stream or multi-band ASR. check_review.py (re-run read-only): 0 FAIL, 0 WARN, body 6,979 characters.

What checks out: every number in the Verdict and the M06 section matches the paper. 853 -> 45 visual Gaussians per frame on average and 56 at 8.5 dB (Table 2); 12.06% vs 12.12% at 8.5 dB (Table 1, AVf+VI Co. vs Ind.); 14.10% -> 16.03% and 8.97% -> 9.57% (AU+VI); AVf alone 15.98%; the 50-70% share (§3) and the time-linear-in-Gaussians remark (§1). The own arithmetic is right and marked <!--calc-->: 543+853 = 1,396 and 543+45 = 588, a 57.9% cut; 588/543 = +8.3%; (15.98-12.06)/15.98 = 24.5%; (16.03-14.10)/14.10 = 13.7%; 0.58 x 0.5-0.7 = 29-41%. The prior/[concurrent] window (prior before 2004-04, concurrent 2004-04 to 2005-04, target 2004-10) is right. Kolossa 2010 is correctly labelled [later]. All seven DOIs resolve to the stated titles, venues, years and pages. The "first audio-visual recognizer" claim held up: two web searches and the 35-study AV population found no earlier cross-stream Gaussian selection. The only matches were the target and IBM's own later patents on the same method (US 7,480,617 / US 8,121,840, filed 2004-09).

## Findings

1. **Major. The usual-approach claim misstates the design of the population and of the target's own baseline.**
   Text: "all 35 earlier audio-visual recognizers score the visual stream in full at every frame (Appendix)". Table cell: "Visual stream scored in full at every frame, of 35 earlier recognizers (35)".
   Evidence: the Appendix label (d) is "none". It means that no cost reduction is described. It does not mean full scoring. Most of those systems are HTK-style beam-search decoders, which compute output probabilities only for active states (the paper's own §2 "lazy method"). The target's independent baseline does not score in full either: it runs hierarchical labeling on the VI stream and evaluates 853 visual Gaussians per frame, with an absolute cutoff (§5.2, Fig. 3B), out of the 3.2K-Gaussian models (§5.1). "In full" is the reviewer's inference, and the papers do not state it.
   Fix: write "none of the 35 earlier audio-visual recognizers selects visual Gaussians or states from another stream's scores; 32 of 35 describe no reduction of visual-stream likelihood cost (Appendix)". Make the same change in the table cell and in the audit's `usual_approach.design`.

2. **Major. The deciding prior [3] (JSALT 2000) is mischaracterized in the Verdict and in M06.**
   Text: "let audio-generated lattices limit what the audio-visual models scored [3]" and "audio decides which hypotheses the audio-visual models see [3]". The text also calls it "the closest earlier cost measure".
   Evidence: in the JSALT report (§2, decoding strategy), the noisy audio-visual fusion experiments rescore the "NAVLat" lattices, which are "based on the IBM system with noisy audio-visual features, using the HiLDA feature fusion technique". Only the clean-audio case rescored audio-only lattices. The reason the report gives is the "HTK large memory and speed requirements for LVCSR decoding, and in order to allow fast experimentation". It is an experimental shortcut and is not offered as a decoder cost-reduction method. Potamianos 2001 [7] does say that "most" JSALT AV results came from audio-only lattices, so the description is half right.
   Fix: write "rescored lattices from a separate audio-only (clean) or HiLDA audio-visual (noisy) first pass, an experimental shortcut adopted for HTK's memory and speed demands [3]". Drop "audio decides" for the noisy case. "Ahead by design" does not depend on this prior and stands.

3. **Major. The M06 state-of-the-art table cell compares a different task and measure.**
   Text: the M06 cell "No later result on Gaussians evaluated; GPU coupled-HMM decoding up to 32x faster with all Gaussians scored, 2010 [2]".
   Evidence: the review itself says "the measures do not rank". Kolossa 2010 uses a different corpus and task, a coupled HMM rather than a multi-stream HMM, and reports a wall-clock speed-up over sequential execution. Rule 4 allows state-of-the-art cells only for the same task and condition, otherwise "–".
   Fix: set the cell to "–" and keep Kolossa only as context in the prose. The `standing.today` field can keep it as "nearest later cost result, different measure".

4. **Minor. The authors' broad novelty claim is endorsed on an audio-visual-only search.**
   Text: "the authors' claim that no earlier technique used the parallel streams this way (§1) holds".
   Evidence: the authors claim this for multi-stream HMMs in general, including multi-band and static/dynamic streams (§1, refs [2], [3]). The Appendix population is audio-visual recognizers only. The 15 keyword studies are excluded only as non-AV, so no multi-band or multi-codebook (semi-continuous, multiple feature streams) ASR was examined. Web searches found no counterexample, but the review's own evidence covers AV only.
   Fix: bound the sentence: "holds for audio-visual recognition (Appendix); no earlier multi-band or multi-codebook system in the search does it either". Otherwise keep the claim AV-only, as the Verdict already does.

5. **Minor. One of the two category-(c) priors is not clean.**
   Text: "2 note that multi-stream decoding costs more without reducing it [4], [5]".
   Evidence: Dupont & Luettin 1998 [4], end of §3, says: "In the next Section, we will propose a method that would allow to reduce the computational load". The available text and PDF end at the start of §4 (Conclusions), so that method cannot be seen. The same paper (§2) also describes "generat[ing] an N-best list for one of the two streams, [computing] the score of these best hypothesis for the other stream" as an alternative. That is an earlier one-stream-restricts-the-other scheme at hypothesis level than [3], although the paper does not adopt it.
   Fix: write "1 notes the extra cost without a reduction [5] and 1 announces an unspecified reduction [4]". Add [4]'s §2 N-best alternative next to [3] as an earlier hypothesis-level analogue.

6. **Minor. The 853 baseline is called a cap.**
   Text: "The 853 baseline is a labeler cap (§5.2, Fig. 3B)."
   Evidence: §5.2 says only that "the sharp rise of the histogram at the trailing edge of (B) is due to absolute cutoffs on number of Gaussians permitted to be evaluated in the hierarchical labeler". 853 is the mean. Part of the distribution sits at the cutoff, so the cutoff limits the mean, but the mean is not the cap.
   Fix: write "The 853 mean is itself held down by the labeler's absolute cutoff (§5.2, Fig. 3B), so the independent baseline is already pruned."

7. **Minor. The cross-modal case is called a failure across the board.**
   Text: "Selection from audio to video, the cross-modal case, is not made to work."
   Evidence: in Table 1, AU+VI (Co.) beats Ind. at 19.5 dB (1.46% vs 1.61%) and loses only at 11.5 and 8.5 dB. The AU master's Gaussian counts are not reported. The authors call it "a degradation ... at higher noise" (§5.2).
   Fix: write "Audio-to-video selection degrades WER in both noisy conditions (9.57% vs 8.97%, 16.03% vs 14.10%), the conditions where the visual stream matters".

8. **Minor. M13 is marked "not reported" while the cell reports a cost measure.**
   Text: the M13 row "Gaussians evaluated per frame; no decoding time | – | – | not reported".
   Evidence: the checklist bars `not_reported` beside a filled cell. The paper reports a compute proxy (Table 2, Fig. 3), so the cost is partly reported. Timing, hardware and real-time factor are what is missing.
   Fix: keep "not reported" but word the cell as "Decoding time, hardware and real-time factor not given; only Gaussians evaluated per frame". Alternatively set "standard" with the timing gap kept in "claims outrun".

9. **Minor. The [5] (Dupont & Luettin 2000) reference was patched after build_refs.**
   Evidence: the custom build.sh sets `pid: doi-10.1109-6046.865479` in `<slug>.refs.json` after build_refs. That folder has only `source/sc_text.txt` and `paper.pdf`, with no `article.md`, so the .md reference carries no page link while the JSON carries a pid. The citation itself is genuine. [5] is the target's own reference [4], and the review uses its Sec. III statement that the duration model "can only be applied at the expense of an important increase of the computational requirements" (notes p2) as a real (c) datum. So the patch makes the JSON consistent with notes p2 and is not window-dressing. The md and JSON still disagree, and the reason is recorded only in `verification_status`.
   Fix: accept as is. Optionally state in `verification_status` that the pid is set only so that notes entry p2 resolves, and that no page link exists.

10. **Minor. The Appendix contains a pipeline phrase.**
    Text: "two same-group works outside the collection".
    Evidence: writer lessons ban "folders" and collection-scope wording in published text. "Outside the collection" is process scope.
    Fix: write "The target's reference list adds two same-group works, cited for ...".

Count: 10 findings (3 major, 7 minor).
