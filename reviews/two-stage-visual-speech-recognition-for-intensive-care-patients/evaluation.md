Evaluator: a language model separate from the writer

# Evaluation: Two-stage visual speech recognition for intensive care patients

Work dir: /home/user/lw/two-stage-visual-speech-recognition-for-intensive-care-patients/ (the project-files mount refuses new files). Target source: wiki doi-10.1038-s41598-022-26155-5 (PMC9844948 JATS, Scientific Reports 13:928, published 2023-01-17). It is the target article. check_review.py result on the current files: 0 FAIL, 1 WARN (read budget), body 6,974 characters.

What I checked and found to hold:
- Numbers against the target: Table 2 (GRID 4.6/5.1 WER with/without spell model; VSRICU 6.3), Table 1 (6916 videos, 6 speakers, two near-frontal views), the text's 6900 videos, the 13% vs 5.5% Mel/MFCC CER, LipNet on VSRICU 7.2%/12.7%, the random 10% split, the "26 characters of the English alphabet" sentence, and the Conclusion quotes. All are exact.
- Own arithmetic: 6916/(6x238) = 4.84 recordings per speaker and sentence; 5.059/1.011 = 5.0 and 11.4/4.8 = 2.4. Both are correct and marked <!--calc-->.
- Best prior seen-speaker GRID WER: Jeon et al. reach 1.011% WER (overlapped speakers, LipNet split; Sensors 22(1):72, online 2021-12-23, more than 6 months before 2023-01). It is the best prior result I could find. Lower earlier figures did not hold up: arxiv-1906.12170 has 1.3% at word level, "Ai et al." has 1.1 (as listed in the SIFLip table), LipSound has 2.525% with LibriSpeech pre-training, and LipSound2 has 1.5% with LM and 1.9% without. A WER scan of the GRID texts in the collection turned up no prior figure below 1.011%. The "prior" label is right.
- The spell model really does draw on the whole dataset: "performing a word-for-word correction of the source sentence based on the total dataset's corpus" and "selects the word with the highest likelihood of occurring in the entire corpus of the current dataset" (Methods). The review's statement "test sentences included" is correct. See finding 6 for the wording of the related question.
- M12 rule: the review quotes a named conclusion ("The fully trained system achieves a word error rate of 6.3%, which we assume to be sufficient ... for speech-impaired patients", Conclusion). A random video split with no held-out speaker does undo that conclusion for unseen patients. The `behind` verdict meets the rule: 13 of 28 earlier GRID decoders report a held-out-speaker result (13 ≥ 3), and the best one, Jeon et al., was read. The M12 section exists only because of this, not because of seeds. It is acceptable.
- LipSound comparison: LipSound-NoLM gets 4.215% WER. Its recognizer was trained on mel spectrograms generated from GRID video, with no LibriSpeech pre-training and no LM, and tested on 255 random sentences per speaker from 33 speakers (speaker-dependent). The target gets 5.1% WER with no LM and the STT fine-tuned on predicted MFCCs, tested on a random 10% of videos. On the conditions that decide the result (same route, GRID-only training data, no LM, seen speakers) the two match. The test draws and test fractions differ, and neither reports a spread (finding 2).
- DOIs and ids: target 10.1038/s41598-022-26155-5; Jeon 10.3390/s22010072 (Sensors 22(1), 72, online 2021-12-23); LipSound 10.21437/Interspeech.2019-1393 (pp. 2768-2772); LipSound2 10.1109/TNNLS.2022.3191677 (TNNLS 35(2), 2772-2782, 2024) and arXiv 2112.04748; LipNet arXiv 1611.01599; SIFLip arXiv 2506.07572 v1 (2025-06-09, "Learning Speaker-Invariant Visual Features for Lipreading"). All titles, venues and years match.

## Findings

1. **Major. The "today" standing is wrong: a later, lower GRID WER was missed.**
   Text at fault (Verdict sentence 1 and the `standing.today` field in verdict.json): "still the lowest labelled as WER ([later] SIFLip lists 0.79 under a CER label [3])"; "1.011% WER remains the lowest figure labelled as WER".
   Evidence: LinProVSR (AAAI-26, wiki aaai-38133-linprovsr) reports GRID WER 0.99%, labelled WER in both the table and the text: "it reaches a 0.99% WER, a 1.49% reduction from CALLip" (Table 3 and Comparison Experiments). Its GRID split is 24,750 training and 8,250 test sentences (Table 2). That proportion looks like a seen-speaker split, but the speaker condition is not named. CFLip (2025, listed in the same table) reports 1.01%. This review's own topic table already records LinProVSR 0.99% under the dysarthria and DualLip keys.
   Fix: write "today about 1% is the floor on seen speakers: 1.011% on LipNet's overlapped split [2], [later] LinProVSR 0.99% WER with the speaker condition unnamed, [later] SIFLip 0.79 under a CER label [3]". Add LinProVSR as a [later] reference and update `standing.today` to match. The standing itself does not change: 4.6% is still about 4.5 times the floor<!--calc-->.

2. **Minor. The LipSound comparison is called "matched" without the split difference or any spread.**
   Text at fault (M06): "The matched comparison is LipSound without external audio (GRID only, no language model, seen speakers): it reaches 4.215% WER [4]; this paper's fine-tuned system without its spell model reaches 5.1% (Table 2)"; "with a higher GRID error than its matched figure".
   Evidence: LipSound "randomly select 255 sentences from each speaker used for evaluation" from 33 speakers, which is about a quarter of the data. The target holds out 10% of videos at random and lists 34 speakers and 34,000 videos (Table 1), so the test draws and training fractions differ. Neither paper reports a run spread, so the 0.9-point gap is not shown to exceed run-to-run variation. The `standard` verdict does not depend on the gap, so this does not change the verdict. The wording does.
   Fix: say "on the same speaker condition with different random test draws (LipSound 255 sentences per speaker, the target a random 10% of videos) and no reported spread". Replace "higher GRID error than its matched figure" with "no better than".

3. **Minor. The same-route state-of-the-art figure leaves out its condition.**
   Text at fault (M06 State of the art and the M06 table cell): "through generated speech, LipSound2 reaches 1.9% (2021)".
   Evidence: In LipSound2 Table VI, 1.9% is speaker-dependent without an LM, and "LipSound2 + LM" reaches 1.5%. The recognizer is pre-trained on LibriSpeech.
   Fix: "LipSound2 1.9% WER without LM (1.5% with LM; LibriSpeech-pretrained recognizer)".

4. **Minor. The M12 table cell and slots.json show the minority design as the usual approach and contradict each other.**
   Text at fault: the table cell "Held-out-speaker GRID result: 13 of 28 earlier decoders (13)"; in slots.json, `field` is "Overlapped-speaker GRID test" while `usual` is "Held-out-speaker GRID result ...".
   Evidence: The section itself says the usual design is "15 of 28 ... test only speakers seen in training ..., as this paper does".
   Fix: make the table cell "No held-out-speaker test: 15 of 28 earlier GRID decoders (13 hold speakers out)". Set slots `field`/`usual` to that design with matched=15, n=28, or keep 13 and label it explicitly as the better design.

5. **Minor. A stronger leakage route is missed: two camera views of the same take.**
   Text at fault (M12): "about 4.8 recordings per speaker and sentence, so a random 10% test set almost certainly holds no sentence and no speaker absent from training".
   Evidence: Table 1 lists "View angles: Near frontal × 2 (approx. 20° left and right of center)". If each camera's video counts separately, the 4.8 videos per speaker and sentence are about 2.4 takes × 2 views<!--calc-->. A random video split would then often put the other view of the same take, with the same audio target, in training.
   Fix: add the point as an inference. Add to the Questions: "Is each camera view a separate video, and can two views of one take fall on both sides of the split?"

6. **Minor. One question is already answered by the paper; it should be a statement.**
   Text at fault (Questions): "Was the spell model's corpus restricted to training sentences?"
   Evidence: Methods says "based on the total dataset's corpus" and "the entire corpus of the current dataset". The review itself states this in M12 and in the M07 note.
   Fix: replace it with a question the paper leaves open, for example "What is the VSRICU WER with the spell model's word list built from training videos only?"

7. **Minor. The Verdict states an inference as fact.**
   Text at fault (Verdict): "On the new corpus the 6.3% measures 238 known sentences from known faces".
   Evidence: The paper does not state the per-sentence composition of the split. The M12 section words the same point correctly ("almost certainly"), and extra.json lists it as inferred.
   Fix: "On the new corpus the 6.3% almost certainly measures sentences and faces already seen in training".

8. **Minor. A changed component has no section, and the authors' "first" claim goes unchallenged.**
   Text at fault: extra.json `changed: ['M06','M01']`, yet M01 has no ### section and appears only in the last Verdict sentence. The review never tests the Abstract claim "this is the first approach to bring visual speech recognition into an intensive care setting".
   Evidence: Ma, Petridis and Pantic (arXiv 2202.13084, first public 2022-02; its Liopa reference accessed 2021-11-24) describe the Liopa VSR app "currently being trialled in UK NHS hospitals" for speech-impaired people (Discussion). The laryngectomy study of the same app (wiki pmc-12860178-lrapp) states that "SRAVI was primarily utilized in intensive care unit patients" before that study. This is a fixed-phrase VSR system used in ICUs before the target.
   Fix: add a short M01/M04 ### section, or a bullet under "Where the claims outrun the evidence": the "first ... intensive care" claim has a prior clinical VSR deployment (SRAVI), and the corpus is new in content but standard in design. Cite Ma et al. 2022 as the source.

9. **Minor. Some boundary inclusions in the 28-study population are doubtful.**
   Text at fault (Appendix): "Population: 28 prior decoders; held-out-speaker result 13 ..., no held-out-speaker test 15."
   Evidence from the audit decisions:
   - isca-chao16-spktarget (audio-visual two-talker mixtures) and arxiv-1805.12371 (a five-speaker word-level subset) are counted as GRID sentence decoders.
   - arxiv-2003.03983 is labelled held-out-speaker although its basis reads "no split stated in the text".
   Dropping all three gives 12 of 25<!--calc-->. That does not change the verdict.
   Fix: justify these inclusions in the inclusion rule, or drop them and recount.

Count: 9 findings (1 major, 8 minor).
