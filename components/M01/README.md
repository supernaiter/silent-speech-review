# M01 Training-time act

Topics searched for this component across the whole field, and the confirmed papers. Each table lists every candidate found in the ledgers and full texts, read and marked include or exclude.

## letter-lipreading-corpus

- Table: [`letter-lipreading-corpus.csv`](letter-lipreading-corpus.csv) (3882 slot-filled, 53 pattern match, usual design in 17, 4 read in full)
- Inclusion rule: Isolated-letter lip-reading decoders (video input, visual-only or audio-visual, one letter class per clip) reporting a letter-recognition result, merged by real title; candidates are records whose title, component text or main text (reference list removed) names AVLetters / AVLetters2, alphabet or letter lip reading, plus every letter decoder the target cites. Excluded: surveys, corpora without a letter result, related-work mentions, sentence-level systems with character targets, non-video sensors. Dates: target first public 2026-06-14; prior before 2025-12-14, [concurrent] to 2026-12-14.
- Used in: [Lip reading systems for Urdu alphabets in diverse environments](../../reviews/lip-reading-systems-for-urdu-alphabets-in-diverse-environments/)

| Paper | Year | Evidence |
| --- | --- | --- |
| isca-matthews96_icslp |  |  |
| isca-matthews98_avsp |  |  |
| isca-lucey01_eurospeech |  |  |
| isca-cox08_avsp |  |  |
| w2076462394-ngiamavsr |  |  |
| isca-bear15b_avsp |  |  |
| doi-10.1109-icassp.2016.7472088 |  |  |
| arxiv-1601.05861 |  |  |
| arxiv-1710.01288 |  |  |
| arxiv-1710.01093 |  |  |
| arxiv-1709.00572 |  |  |
| arxiv-1805.02934 |  |  |
| arxiv-1805.02948 |  |  |
| arxiv-1810.03414 |  |  |
| w2812118123-iasiss |  |  |
| arxiv-1904.01954 |  |  |
| w2944749979-turkishcnn |  |  |
| w3082193865-hahncnn |  |  |
| w3197091557-microcontent |  |  |
| doi-10.23939-mmc2025.01.090 |  |  |
| pmc-12196818-lipfinger |  |  |
| t:george2014lipmotion |  |  |
| t:cruz2018filipino |  |  |
| t:aljohani2023aqand |  |  |
| bguir-2026-makarvsr |  |  |

## lombard-speech-in-recognizer-training-data

- Table: [`lombard-speech-in-recognizer-training-data.csv`](lombard-speech-in-recognizer-training-data.csv) (3882 slot-filled, 1075 pattern match, usual design in 41, 2 read in full)
- Inclusion rule: The same 41 prior lip-reading or audio-visual recognizers as the M04 topic, dated against 2010-09, classified by whether the training set contains speech produced while the talker hears noise (Lombard or multi-style training). Boundary: noise added to recorded audio is not Lombard training; audio-only and body-conducted recognizers are outside the population but the same group's earlier Lombard training for a body-conducted microphone (eurasip2007-heracleous-tissue-conductive) is named as a same-group prior; versions count once.
- Used in: [Investigating the role of the Lombard reflex in visual and audiovisual speech recognition](../../reviews/investigating-the-role-of-the-lombard-reflex-in-visual-and-audiovisual-speech-recognition/)

## silent-reading-decoding-per-reader-data-volume

- Table: [`silent-reading-decoding-per-reader-data-volume.csv`](silent-reading-decoding-per-reader-data-volume.csv) (3882 slot-filled, 22 pattern match, usual design in 16, 7 read in full)
- Inclusion rule: Studies that decode word or sentence identity (closed set, retrieval or text generation) from scalp EEG, MEG or OPM recorded while participants silently read, including decoders the target cites; first public before 2026-02 for the prior population; versions and further reports of one study merged. Excluded: reading aloud or other overt speech, imagined or attempted speech, listening-only decoders, datasets without a decoder, category-level neuroscience analyses, spellers and fMRI. Design compared: silent-reading recording volume per reader available for training, and whether decoding is reported as a function of within-reader training volume.
- Used in: [Decoding silent reading from non-invasive EEG](../../reviews/decoding-silent-reading-from-non-invasive-eeg/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding |  |  |
| Bridging Brain Signals and Language: A Deep Learning Approach to EEG-to-Text Decoding |  |  |
| EEG2TEXT-CN: An Exploratory Study of Open-Vocabulary Chinese Text-EEG Alignment via Large Language Model and Contrastive Learning on ChineseEEG |  |  |
| Decoding non-invasive brain activity with novel deep-learning approaches |  |  |
| Towards decoding individual words from non-invasive brain recordings | 2025 |  |
| Evaluating EEG-to-text models through noise-based performance analysis | 2025 |  |
| Towards decoding inner speech from EEG and MEG | 2025 |  |
| Towards decoding individual words from non-invasive brain recordings | 2025 |  |
| Towards decoding individual words from non-invasive brain recordings | 2025 |  |
| Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification |  |  |
| EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer |  |  |
| On Creating A Brain-To-Text Decoder |  |  |
| Decoding the Multimodal Mind: Generalizable Brain-to-Text Translation via Multimodal Alignment and Adaptive Routing |  |  |
| DELTA: Language Diffusion-based EEG-to-Text Architecture | 2025 |  |
| How are visual words represented? Insights from EEG-based visual word decoding, feature derivation and image reconstruction | 2019 |  |
| Evaluating EEG-to-text models through noise-based performance analysis | 2025 |  |
| Evaluating EEG-to-text models through noise-based performance analysis | 2025 |  |

## vietnamese-audio-visual-speech-recognition

- Table: [`vietnamese-audio-visual-speech-recognition.csv`](vietnamese-audio-visual-speech-recognition.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Sentence-level lip-reading, VSR and AVSR decoders with text output trained or tested on in-the-wild Vietnamese speech, found by the study-record term 'vietnam' and the source-text term 'Vietnamese' over the whole collection, plus the language coverage of the 28 prior cross-language decoders of the M02 entry for this target; boundary: datasets without a decoder, perception, prosody, articulatory, audio-only and sign-language studies are excluded; versions merged by real title.
- Used in: [ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition](../../reviews/vicocktail-automated-multi-modal-data-collection-for-vietnamese-audio-visual-speech-recognition/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations | 2025 |  |
| A Novel Sentence-Level Visual Speech Recognition System for Vietnamese Language Using ResNet3D and Zipformer | 2025 |  |
