# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | NeuroTalk, Method: "The pre-trained ASR model transforms the voice into text, and calculates the CTC loss for the generator." The frozen HuBERT recognizer is a training loss on the synthesized voice, not only a scorer. | M03 section, M02 usual approach, ref note [lee2023neurotalk], M03 audit candidate reason and read entry, M02 slug keys (counted apart), notes p9, Appendix |
| 2 | accepted | Brain2Char (doi 10.1088/1741-2552/abc742, arXiv 2019-09), baseline DS_1: "freeze the pre-trained layers of DeepSpeech, and only allow the two-BiLSTM neural encoder layers to be learned". Widened keyword search (pretrained recognizers) run; Brain2Char is the only new earlier decoder. | Verdict, M03 section (ImageNet sentence replaced; verdict narrowed to a frozen speech-pretrained extractor on raw ECoG), M03 audit (population 15, pattern, read entry, recall 6 of 6), slots, refs; Dash 2020 removed |
| 3 | accepted | Population now named as intracranial synthesis decoders plus earlier neural decoders naming a speech-pretrained model or recognizer; 10 classifiable of 15, 5 unclassified. | M03 usual approach, Appendix, audit |
| 4 | accepted | arXiv 2501.09459 Abstract: pretrained wav2vec 2.0 behind a trained brain feature extractor, pretrained vs from-scratch vs frozen, best CER 18.54%. Placed behind a trained extractor, so same family, not the same front end; table cell stays "–". | M03 State of the art, Appendix, refs |
| 5 | accepted | Paper gives no objective test count; mispronounced trials removed (Sec. III-A). | Claims section: "about 23 test trials (11 seen, up to 12 unseen)" |
| 6 | accepted | Wording rule. | Appendix: "Keyword matches over the main text of the whole collection" |
| 7 | accepted in part | check_review counted 6,902 before triage (under the cap); after the additions the body reached 7,534 and was trimmed to 6,950. | Body trimmed |
| 8 | accepted | Angrick 2019 Results: 0.69 is participant 5 of six. | Verdict first sentence, verdict.json standing prior_best, linkedin.txt |
