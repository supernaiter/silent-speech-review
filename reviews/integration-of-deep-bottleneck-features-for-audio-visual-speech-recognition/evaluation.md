# Evaluation: Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition

Evaluator: a language model separate from the writer

Scope: the review, claim table, slot and verdict records, references, extra record, plan, and the three appended topic-table entries, checked against the target (Interspeech 2015, pp. 563-567), the CENSREC-1-AV corpus paper, Noda et al. 2015, Papandreou et al. 2009, Potamianos and Neti 2000, Miyajima et al. 2000, Dean et al. 2007, Whisper-Flamingo, Serdyuk et al. 2022, USR 2.0, and the published Noda and Petridis-Pantic reviews.

Checks that passed:
- Dating: target first public 2015-09; prior before 2015-03, [concurrent] 2015-03 to 2016-03. Noda et al. online 2014-12 (prior); Mroueh et al. arXiv 2015-01 (prior); Takashima et al. released 2015-07-27 ([concurrent]). Labels and denominators match the appended dated counts: 82 prior AVSR, 42 multi-stream or stream-weight mentions, 37 concatenation, 3 learned deep features in a multi-stream HMM (1 on reading, Noda); 130 prior lip-reading, VSR and AVSR decoders, bottleneck named 1 (an audio denoising autoencoder), speech-unit bottleneck 0. All are labelled pattern match or mention counts.
- Arithmetic: 39.3 - 36.1 = 3.2 points, 8.9% relative; (39.3 - 18.9)/39.3 = 51.9%; (60.3 - 18.9)/60.3 = 68.7%; (35.9 - 18.9)/35.9 = 47.4%; (6.1 - 2.9)/6.1 = 52%. The 8.9% and 52% are labelled as inference.
- Weight selection: Sec. 5 reads "The stream weights were set manually, with best performance under all the test conditions demonstrated when the audio stream was weighted at 0.8 and the visual stream at 0.2." The quoted fragment is exact.
- Priors for M12: Potamianos and Neti (2000) estimate exponents on a held-out set; Miyajima et al. (2000) train weights by GPD with a speaker jackknife; Papandreou et al. (2009) search the audio weight per noise level on a reserved experiment repetition. All three precede 2015-03 and were read. The M12 "behind" verdict matches the published Noda review (behind, the same three kinds of prior).
- Corpus: CENSREC-1-AV training data are clean, and its test speakers are not in the training set (corpus Sec. 2.2-2.3, Table 1). Its baseline is a two-stream HMM on 39-dimensional MFCC and 30-dimensional eigenface features, with weights chosen as the best of 11 values per noise condition (Sec. 3.3-3.5). The missing-control claim is correct: Tables 4-6 of the target have no multi-stream run on MFCC and eigenface features.
- Mismatched sets: the mismatched sets add music to city or expressway noise, and all three noise types are in training (Sec. 4.1, Table 1). The review states this correctly.
- Table 6 against Table 5: 18.9% lies above both 8.5% and 17.3%. Labelled as inference.
- State of the art: Whisper-Flamingo Table 3 lists VIT 3D with NoiseX at 6.1% audio-only and 2.9% audio-visual noisy WER, with babble at 0 dB. The caption warning about non-comparable noise sets is quoted exactly.
- Later CENSREC-1-AV reports: no later AVSR decoder in the population reports CENSREC-1-AV WER, which is plausible. The later papers that name the corpus are surveys, a voice-conversion study, a disordered-speech AVSR paper that cites the target, and a same-group lip-reading paper on its own optical and depth corpus.
- Published tables: all three tables are append-only on origin/main. Every published key is unchanged, and the read-entry and used-by lists only add new items at the end.
- DOIs checked (target, Noda, Takashima, Potamianos and Neti, Miyajima, Papandreou, Mroueh) resolve to the cited works. No banned wording, process notes, tool or model names, or CJK characters appear in the writer's files, including the JSON fields, the plan, the appended entries and the Appendix.

Counts: 0 critical, 1 major, 10 minor.

---

## 1. Major: the 68.7% headline rests on an MFCC baseline far weaker than the corpus's own audio-only baseline

- Location: Verdict ("the 68.7% headline is against MFCC audio-only") and M06 discussion.
- Evidence: the corpus paper's clean-trained audio-only HMM (Table 2) reaches word accuracies of 80.92-99.60% on city-road noise and 58.05-99.66% on expressway noise, from -5 to 20 dB. That is WER of at most about 19% and 42% at the worst SNR, and averages of about 4.7% and 10.2% over the six SNRs. The target's multi-condition-trained MFCC system averages 39.3% WER on its matched sets (Table 6) and 60.3% overall (Table 4). The matched sets add clean speech and the authors' own music noise to the same car-noise sets. Even if every music set scored 100% WER, a set-count mean over clean speech, the corpus's car-noise WERs and music would come to only about 36% (inference). The review notes that the baseline is "MFCC audio-only" but not that it sits far below the corpus's published audio-only numbers. That gap matters more for the headline than the missing multi-stream control.
- Fix: add one labelled clause to the Verdict. For example: "an MFCC baseline far weaker than the corpus's own clean-trained audio-only HMM (about 5-10% average WER on its car-noise sets [4], inference; averaging differs)". To stay within budget, shorten the M06 sentence on Dean et al.

## 2. Minor: Table 6 does not reconcile for any row, not only the multi-stream row

- Location: Verdict; "Where the claims outrun the evidence", third bullet; Questions.
- Evidence: Table 1 has 19 matched sets (clean, plus 6 SNRs each of city, expressway and music) and 12 mismatched sets. Set-count means of the Table 6 columns are 11.9% for multi-stream (Table 5: 18.9%), 51.1% for MFCC (Table 4: 60.3%) and 23.8% for DBAF (Table 4: 36.1%) (inference). Only the multi-stream average falls outside its two columns, but none of the rows matches a mean over the 31 sets. This conflicts with "the average of 31 test data experiments" (Sec. 5).
- Fix: replace "The averaging rule is not stated" with "no row matches a mean over the 31 sets (multi-stream 11.9%, inference)". The length is about the same.

## 3. Minor: the M06 state-of-the-art line cites a secondary tabulation and omits deciding conditions

- Location: M06 state of the art; table row M06; reference 9; extra record M06 state of the art.
- Evidence: the 6.1% to 2.9% result is Serdyuk et al., Interspeech 2022 (doi:10.21437/Interspeech.2022-10920), which is in the wiki and has a published review. Its text gives 6.1% audio-only at 0 dB babble against 3.1% (VGG) and 2.9% (ViT) audio-visual. Whisper-Flamingo only repeats the row. The line also leaves out the conditions that decide the result: open vocabulary, about 90k hours of training video, and offline decoding.
- Fix: cite Serdyuk et al. as the source of the result, add "open vocabulary, 90k h, offline", and drop "Whisper-Flamingo's (2024) Table 3" from the sentence. The length is about the same.

## 4. Minor: the appended tally entries under this review's key contradict the review

- Location: the three published topic tables, in the tally entry keyed to this review.
- Evidence: each of these entries copies the table's base values instead of this review's values.
  - M06 fusion table: usual approach 26 of 55 (the review uses 42 of 82).
  - M06 bottleneck table: usual approach 96 of 122, and an AVLetters accuracy as state of the art (the review uses 101 of 130 and the LRS3 babble result).
  - M12 table: usual approach 183 of 349, and clean LRS3 WER of 0.76% as state of the art (the review uses 65 of 82 and USR 2.0).
  - The read-prior lists in these entries include the target itself and Takashima et al. 2016, a later paper.
  The usual-approach and state-of-the-art entries keyed to this review are correct, so the published table contradicts itself. The entry for the Mroueh et al. review shows the tally can carry review-specific values.
- Fix: regenerate the three tally entries from this review's usual-approach and state-of-the-art entries, and remove the target and later papers from the read-prior lists. Append-only rules are unaffected, because these keys are new.

## 5. Minor: the M12 comparison treats one global weight pair as the same as per-condition oracle weights

- Location: M12 discussion ("as do Noda et al. [2] and the corpus baseline").
- Evidence: the target fixes one pair, 0.8/0.2, for all 31 test sets, "set manually" (Sec. 5). Noda et al. and the corpus baseline take the best pair for each condition. The target's choice is test-tuned but less optimistic. The review itself notes that 0.8 matches Dean et al.'s independent 80% audio. The rule for "behind" also asks for the best prior to be named, and the review lists three priors without picking one.
- Fix: write "takes one pair, set manually, 'with best performance under all the test conditions' (Sec. 5); Noda et al. and the corpus baseline pick per condition". End with "Verdict: behind (three read priors; best, Papandreou et al., tunes on a reserved repetition)". Shorten the USR 2.0 sentence to compensate.

## 6. Minor: the authors' own caveats are not credited

- Location: M06 discussion.
- Evidence: in Sec. 5 and Fig. 5, the authors warn that the average hides SNR-dependent crossovers. In their words, "we can see a significant difference between the system using only DBAFs and the systems which applied initial integration when we compare word error rates at different SNR levels", with DBAVF better at low SNR and DBAF better at high SNR. They also state that "In a future study we will need to investigate the optimum number of dimensions for DBNFs." The first caveat bears directly on the review's argument from averages (39.3% against 36.1%).
- Fix: add "as the authors note, averages hide SNR crossovers (Sec. 5, Fig. 5)" after the 8.9% sentence, and cut "(Tables 4-6)" from the preceding sentence.

## 7. Minor: one claim is quoted partially, and two quotes change the source's case

- Location: "Where the claims outrun the evidence", first and second bullets.
- Evidence: the source reads "the most effective approach for integrating DBNFs for AVSR tasks is our proposed method" (Sec. 6) and "worked robustly under both matched and mismatched conditions" (Sec. 5), both in lower case. The rules require claims to be quoted in full and exactly.
- Fix: quote Sec. 6 in full and keep the source's lower case. Move the sentence capital outside the quotation marks.

## 8. Minor: the target's own nearest prior for per-stream speech-unit features is missing from the body

- Location: M06 usual approach ("0 take bottleneck features from a network trained on speech units").
- Evidence: the target cites Huang and Kingsbury (ICASSP 2013, target ref. [9]) for "combining mid-level features obtained from single modality DBNs" (Sec. 1). That design is the closest cited precedent for per-modality network features in AVSR. It is outside the population and appears only in the Appendix list.
- Fix: add one labelled clause to M06, for example: "nearest cited precedent: per-modality DBN mid-level features (Huang and Kingsbury 2013, target ref. [9], Sec. 1), not a bottleneck". To compensate, shorten "the new step is the audio tandem bottleneck in both streams".

## 9. Minor: the same-group concurrent follow-up on CENSREC-1-AV is not named

- Location: Appendix, dating and population; extra record, same-group concurrent work.
- Evidence: Tamura et al., AVSP 2017 (in the wiki), lists as its ref. [6] Tamura et al., "Audio-visual speech recognition using deep bottleneck features and high-performance lipreading", APSIPA ASC 2015 (December 2015). That paper also concatenates audio and visual DBNFs and uses multi-stream HMMs. It is a same-group [concurrent] extension on the same corpus. The review names only Ukai et al. 2015.
- Fix: name it in the Appendix as a same-group [concurrent] paper, citing it as ref. [6] of Tamura et al. 2017. Body length is unchanged.

## 10. Minor: the missing degraded-video test omits that the corpus supplies degraded video

- Location: "Where the claims outrun the evidence", second bullet; "What the field needs next", M12.
- Evidence: CENSREC-1-AV includes gamma-distorted test video simulating a driving car (corpus Sec. 2.3, Table 1). The target uses only clean video.
- Fix: change "no degraded video are tested" to "the corpus's gamma-distorted video [4] is unused". The length is about the same.

## 11. Minor: two judgements need a short justification

- Location: table row M03; Appendix M06 and M12 counts.
- Evidence:
  - M03 is judged "standard" for multi-condition training, but only 1 of the 82 prior AVSR decoders names multi-condition training in the appended M12 counts. The verdict is defensible, because the audio corpora the corpus follows (CENSREC-1, AURORA-2J) define multi-condition training sets, but no reason is given.
  - The published Noda review counts 26 of 55 prior AVSR decoders with multi-stream HMMs before 2014-06. This review counts 42 of 82 before 2015-03. The jump in the population over nine months comes from a different population definition (title pattern there, a filtered lip-reading decoder population here), which is not stated.
- Fix: in the M03 slot note, write "multi-condition training sets are standard in CENSREC-1/AURORA-2J audio ASR". In the Appendix, add one clause saying that the population definition differs from the Noda review's and that the counts are not comparable across the two.
