Evaluator: a language model separate from the writer

# Evaluation: Lu and Li 2019, "Automatic Lip-Reading System Based on Deep CNN and Attention-Based LSTM" (doi-10.3390-app9081599)

Work dir: /home/user/lw/automatic-lip-reading-system-based-on-deep-convolutional-neural-network-and-attention-based-long-sho/ (the mount refuses new files).

What I checked: the target text (wiki sc_text.txt, MDPI v2 PDF, sha256 d70e6f1b...; it is the published article itself), Parekh et al. 2018 (arXiv v1), Petridis et al. 2018 and 2017, Chung et al. 2017 (WAS), Walawalkar et al. 2018, Aripin and Setiawan 2024, and Noda et al. 2014. I compared the topic audit (134 candidates; 18 prior and 17 concurrent included) with these published topic tables in silent-speech-review origin/main: M06 ten-phrase-lipreading-temporal-model-and-test-split, M06 word-lipreading-temporal-frame-weighting, M06 self-recorded-word-lipreading-attention, M12 self-recorded-word-lipreading-test-separation, M12 lipreading-speaker-dependence-protocol and M02 word-lipreading-phonetic-auxiliary-targets. I checked the DOIs and arXiv ids against Crossref and arXiv. On a copy of the work dir, check_review.py gives 0 FAIL, 0 WARN, with 6,782 body characters.

## Findings

1. **Major: the held-out-speaker standing names the wrong best prior.**
   - Text at fault (Verdict sentence 1; also the M01 "State of the art" line, the M01 table cell, and `standing.prior_best` in verdict.json): "while the best held-out ten-digit result was 68.0% over ten runs [3]".
   - Evidence: the review cites a better result itself. Petridis et al. 2017 [6], Table 2, gives 78.6% on CUAVE ten digits with 18 held-out test subjects. The M06 State-of-the-art line of the review quotes this figure, so the review contradicts itself. The same Table 2 also lists "Visemic AAM + HMM [26] 83.0" on CUAVE digits, held-out speakers with 6-fold cross-validation. That is a traditional, non-deep method, and it beats both 68.0% and 78.6%. It also matters for the target's claim of being "superior to the traditional lip-reading recognition methods". The 68.0% figure is the best only on the iBUG 13-speaker protocol.
   - Fix: say that held-out-speaker ten-digit accuracy before the target ranged from 68.0% (iBUG, 13 test speakers, mean of ten runs [3]) to 78.6% (CUAVE, 18 test speakers [6]), and that a traditional AAM+HMM system reached 83.0% on CUAVE (as listed in [6], Table 2). Change the M01 state-of-the-art cell and `standing.prior_best` to match.

2. **Major: M12 is raised to undo conclusions, but the evidence for that is borrowed, and the count does not measure the fault.**
   - Text at fault (M12): "This undoes two conclusions. ... rests on 88.2% against 84.9% from one split, while ten-digit accuracy varies with a standard deviation of 2.1 points over ten runs, under a speaker-held-out protocol [3]". Also the Verdict: "less than twice the run spread known for ten-digit recognition".
   - Evidence, part 1 (the borrowed spread):
     - The 2.1-point s.d. comes from a different corpus with 13 unseen test speakers and 650 test utterances.
     - The target's test set is a random 20% of clips from seen speakers. The run spread under that protocol is unknown, and is probably smaller.
     - Both arms of the attention comparison use the same split (Sec. 3.2, Fig. 7). So the random clip split does not bias that comparison. Only the missing repeated runs and the missing selection rule ("When the epochs were around 15 times", Sec. 3.2) weaken it. That is an M12 "no seeds" point, and the "undoes" step rests on an inference from another protocol.
   - Evidence, part 2 (what the count measures):
     - The behind count, "15 of 18 earlier studies meet the condition the paper lacks", counts test separation. It includes 6 fixed benchmark splits (LRW), which a self-recorded corpus cannot have by construction. This counts the M01 corpus choice a second time.
     - Seen-speaker evaluation was in ordinary use: 2 studies seen-only, plus Parekh et al.'s MSD arm. Parekh et al.'s MSD split is itself a random per-speaker repetition split ("8 random occurrences of all words for each speaker in the training set", Sec. 3.1). The published table M12/lipreading-speaker-dependence-protocol records both protocols as "in common use".
     - What actually sets the target apart is that it has no validation set, one run, and no external baseline. None of these is counted.
   - Behind is still supportable: held-out speakers in 9 of 18 studies, and three read studies with held-out speakers and validation data [2] [3] [6].
   - Fix:
     - Rest M12 behind on held-out speakers (9 of 18) plus validation data, with the count stated.
     - Also count how many of the 18 report a validation or development set and repeated runs.
     - Word the run-spread point as an inference: the lead "is not shown to exceed run-to-run variation; the only ten-digit run spread on record, 2.1 points under a held-out-speaker protocol [3], would cover it" <!--calc-->. Say "leaves unsupported", not "undoes".
     - Keep "superior to traditional methods" as undone by the missing baseline. That is a legitimate M12 point, but it rests on the missing baseline, not on the split.

3. **Major: known priors listed in published topic tables are dropped from the population, so all three design counts are understated.**
   - Text at fault (Appendix): "Labels, prior (18 unique studies; ...)", "all 134 candidates decided", and "Known-item recall 0.71 (5 of 7 ...)".
   - Evidence, part 1 (missing priors):
     - The published table M02/word-lipreading-phonetic-auxiliary-targets includes two prior word-level decoders that this population lacks: Chung and Zisserman, "Learning to lip read words by watching videos" (CVIU 2018, first public 2018-02, LRW), and "Lip reading in profile" (BMVC 2017; OuluVS2 phrases, multi-view). Both are listed there without source text.
     - The writer lessons say: "Do not drop known studies listed in published tables just because no source text exists."
     - Other well-known 2016-2018 OuluVS2 recognizers are absent from the collection: Saitoh et al. 2016 (concatenated frame images, CNN), Lee et al. 2016 (multi-view CNN-LSTM) and Fung and Mak 2018 (maxout CNN-LSTM, ICASSP).
   - Evidence, part 2 (narrow recall check): recall was tested against one OuluVS2 table only. The LRW and M02 tables would have caught the two Chung and Zisserman studies.
   - As far as I know, none of the missing studies uses attention over frames, so "WAS is the only prior with frame attention" stands, and so do the M06 standard and M12/M01 behind verdicts. The denominators (18; 17 of 18; 15 of 18; 18 of 18) are not.
   - Evidence, part 3 (a related boundary): the published M06/word-lipreading-temporal-frame-weighting table counts Afouras et al. 2018 (arXiv 1806.06053, attention decoder) among the LRW priors with frame weighting, which makes 2 attention priors before 2018-10. The review excludes it as sentence-level. I confirmed that 1806.06053 reports no LRW word accuracy (LRW is used only for front-end pre-training, Sec. 3), so the exclusion is right, but the Appendix should state it.
   - Fix:
     - Add the two Chung and Zisserman studies, decided on how published tables describe them, labelled as having no source text. Recount (expect about 20 prior: 1 with attention; held-out or benchmark split about 17).
     - State the 1806.06053 exclusion.
     - Run known-item recall against the LRW/M02 table as well.

4. **Minor: the window start excludes a directly matching earlier design.**
   - Text at fault: "public corpus 18 of 18, private 0" and the M01 claim "all 18 earlier recognizers report on public corpora". The window starts at 2016-01 with no stated reason.
   - Evidence: Noda et al. 2014 (Interspeech, in the collection as isca-noda14-cnnlip) is a deep CNN isolated-word lip-reader on a six-speaker corpus of 300 Japanese words drawn from an author-group audio-visual dataset (Yoshida et al. 2009), evaluated with the same speakers. The published M12/self-recorded-word table also shows the target as the earliest self-recorded deep word classifier in the collection.
   - Fix: justify the 2016-01 start in the Appendix, or extend it. If extended, report private-corpus priors (Noda 2014) and soften "all ... public" to the true count. M01 behind still holds on the 2016-2018 majority.

5. **Minor: the attention precedent is misnamed.**
   - Text at fault: "The exception, WLAS, attends over the visual frames ... and reached 23.8% word error on LRW".
   - Evidence: in Chung et al. 2017, Table 8, the 23.8% LRW row is "WAS (ours)", the video-only Watch, Attend and Spell model. The audit and extra.json also say "WLAS".
   - Fix: "The exception, the video-only Watch, Attend and Spell model (WAS), ...". Apply the same change in the Appendix and JSON.

6. **Minor: the VGG-LSTM baseline is attributed to the wrong work.**
   - Text at fault (Verdict and M06): "per-frame pretrained VGGNet features feeding LSTMs were a 2016 baseline [2]" and "were the 2016 baseline of Parekh et al. [2]".
   - Evidence: Parekh et al. (Sec. 4.1, ref. [4]) describe the design as Garg, Noyola and Bagadia, "Lip reading using CNN and LSTM", a 2016 Stanford CS231n report using frozen face-pretrained VGGNet. Parekh et al. adapted it in 2018 as their baseline.
   - Fix: "per-frame features from a pretrained VGGNet fed to an LSTM were already used by Garg et al. in 2016, as Parekh et al. describe [2]".

7. **Minor: the target's reference list is misdescribed.**
   - Text at fault (M12): "the reference list cites no earlier deep lip-reading recognizer (Sec. 3.2; References)". The audit inclusion rule also says "every decoder the target cites was checked (it cites none)".
   - Evidence: the target cites the deep audio-visual recognizer of Thanda and Venkatesan 2017 (ref. 4, arXiv 1701.02477). It also cites traditional lip-reading recognizers: Hassanat 2014 (ref. 3), Chitu et al. 2010 (ref. 9), Luettin et al. 1996 (ref. 10), Shaikh et al. 2010 (ref. 11) and Puviarasan and Palanivel 2011 (ref. 12). It compares against none of them.
   - Fix: "the paper cites traditional lip-reading recognizers (refs. 9-12) and one deep audio-visual recognizer (ref. 4) but reports no result from any of them". In the audit, decide Thanda and Venkatesan 2017 explicitly (probably excluded as audio-visual or phone-level).

8. **Minor: a cross-corpus gap is presented as a gap, and the state-of-the-art cell is not like-for-like.**
   - Text at fault (M06): "95.42% ... 7.2 points above the paper on another corpus<!--calc-->". Also the M06 table cell "95.42% ten self-recorded words, seen speakers [4]".
   - Evidence:
     - Aripin and Setiawan use Indonesian words, 8 speakers and an 80:10:10 split. The numbers (95.42%, LRCN, no attention) check out against the abstract and Sec. 3.
     - It is a different corpus and language, and the review itself says there is "no shared measure". A 7.2-point gap across corpora is not a comparison.
     - The rules allow state-of-the-art cells only for the same task and condition.
   - Fix: drop the "7.2 points above" clause. Present 95.42% as the closest later design, not as a gap. Set the M06 state-of-the-art cell to "–", or name it "closest design, other corpus".

9. **Minor: a quote is cut and recapitalised.**
   - Text at fault (M12): "Superior to the traditional lip-reading recognition methods" (Abstract).
   - Evidence: the Abstract reads "Therefore, our proposed method is superior to the traditional lip-reading recognition methods and the general neural networks."
   - Fix: quote the full sentence, in its original case.

10. **Minor: the components table renders the counts twice.**
    - Text at fault: "Public corpora: prior deep isolated-unit recognizers (18) (18)"; also "(18) (17)" and "(18) (15)".
    - Evidence: the `field` strings in slots.json already contain "(18)", and the renderer appends the matched count.
    - Fix: drop "(18)" from the `field` strings, or reword them so the cell reads as "17 of 18".

11. **Minor: the M01 label is inconsistent.**
    - Text at fault: the section heading "### M01 Corpus: private six-speaker digit set" against the table row "M01 Training-time action".
    - Fix: use the spec name in the heading, for example "M01 Training-time action: private six-speaker digit set".

Checked and correct:
- Target figures: 88.2%, 84.9%, 3.3 points, six speakers (3 male, 3 female), up to 100 repetitions, random 80/20 split, batch 50, rate 0.001, 4096 × 10 features, frames 3/4/7/8. The quotes are verbatim apart from finding 9.
- Comparator figures:
  - Parekh et al.: 98% MSD (Table 4) and 63.22% MSI as a mean of 15 folds (Table 5), from v1 (2018-05), so prior.
  - Petridis et al. 2018: 68.0 (s.d. 2.1), 30/10/13 participants, ten runs (Sec. 4.2, Table 1).
  - Petridis et al. 2017: 78.6% (Table 2).
  - WAS: 23.8% against 38.9% (Table 8).
  - Walawalkar et al.: "around 4%" (Sec. 1). Labelled [concurrent], correctly: arXiv 2018-12 against a target first public 2019-04-17.
- All 8 DOIs and arXiv ids match their titles, venues, years and pages.
- English only. No banned words appear before the Appendix. `short` has no slot codes.

Count: 11 findings (3 major, 8 minor).
