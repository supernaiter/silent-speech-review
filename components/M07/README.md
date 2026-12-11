# M07 Runtime aids

Topics searched for this component across the whole field, and the confirmed papers. Each table lists every candidate found in the ledgers and full texts, read and marked include or exclude.

## articulatory-signal-recognizer-vocabulary-and-language-model

- Table: [`articulatory-signal-recognizer-vocabulary-and-language-model.csv`](articulatory-signal-recognizer-vocabulary-and-language-model.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Recognizers that output phones, words or sentences as text from non-acoustic speech-production signals measured on the speaker (ultrasound tongue imaging with or without lip video, surface EMG, EMA, permanent-magnet sensing, EPG with a laryngograph, EEG, ECoG and intracortical recordings, as in the articulatory-signal recognizer population of the published Hueber et al. 2010 review) and report a recognition score; classified by scoring unit (phones, isolated words, sentences scored by words), decoding vocabulary size and the use-time language constraint named in the main text. Boundary: recognizers that take an acoustic signal at test (audio-visual recognition with audio, non-audible-murmur and other tissue-conducted microphones, ultrasonic Doppler added to audio, acoustic recognizers aided by articulatory training data; murmur dictation reached 93.9% word accuracy at 20k words, Heracleous and Hagita 2010 citing Heracleous et al. 2004), lip-video-only recognizers (visual-only large-vocabulary recognition of voiced video, 10,400 words, Potamianos et al. 2001, is outside), speech synthesis or synthesizer control without a recognizer, acquisition, phonetic and perception studies, neuroscience studies and reviews are excluded; versions and multiple reports of the same experiment merged; candidates merged from the topic tables on articulatory-signal and ultrasound recognizers, silent-speech language models and the Silent Speech Challenge, plus a whole-collection title and slot-text search for papers up to 2012 or undated and a modality search (EEG, ECoG, intracortical, MEG) over titles up to 2012; every work the target cites is decided, its 2009 thesis as a study with no source text; dated against the target first public 2011-08 (prior before 2011-02; [concurrent] 2011-02 to 2012-02; [later] after 2012-02).
- Used in: [Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface Employing a Language Model](../../reviews/recognition-and-real-time-performances-of-a-lightweight-ultrasound-based-silent-speech-interface/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface |  |  |
| Phone Recognition from Ultrasound and Optical Video Sequences for a Silent Speech Interface |  |  |
| Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface |  |  |
| Impact of Lack of Acoustic Feedback in EMG-based Silent Speech Recognition |  |  |
| Impact of Different Speaking Modes on EMG-based Speech Recognition |  |  |
| A Spectral Mapping Method for EMG-based Recognition of Silent Speech |  |  |
| Automatic Speech Recognition Experiments with Articulatory Data |  |  |
| Brain wave recognition of words |  |  |
| Continuous Electromyographic Speech Recognition with a Multi-Stream Decoding Architecture |  |  |
| Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips |  |  |
| Continuous Speech Recognition Using Articulatory Data |  |  |
| Development of a silent speech interface driven by ultrasound and optical images of the tongue and lips |  |  |
| Disordered Speech Recognition Using Acoustic and sEMG Signals |  |  |
| Evaluation of a Silent Speech Interface Based on Magnetic Sensing |  |  |
| Hidden Markov Model Classification of Myoelectric Signals in Speech |  |  |
| Modeling Coarticulation in EMG-based Continuous Speech Recognition |  |  |
| Session-Independent EMG-Based Speech Recognition |  |  |
| Session Independent Non-Audible Speech Recognition Using Surface Electromyography |  |  |
| Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face |  |  |
| Speech Recognition Using EMG; Mime Speech Recognition |  |  |
| Sub-Word Unit based Non-Audible Speech Recognition using Surface Electromyography |  |  |
| Towards a Segmental Vocoder Driven by Ultrasound and Optical Images of the Tongu |  |  |
| Towards Continuous Speech Recognition Using Surface Electromyography |  |  |
| Towards Speaker-Adaptive Speech Recognition Based on Surface Electromyography |  |  |
| Wavelet-based Front-End for Electromyographic Speech Recognition |  |  |
| Multi resolution discriminative models for subvocalic speech recognition |  |  |
| Mutual Information Analysis for Feature and Sensor Subset Selection in Surface Electromyography Based Speech Recognition |  |  |
| Reconstitution de la parole par imagerie ultrasonore et video de l appareil vocal (doctoral thesis, Hueber) |  |  |
| Decoding spoken words using local field potentials recorded from the cortical surface |  |  |

## avsr-rover-system-combination

- Table: [`avsr-rover-system-combination.csv`](avsr-rover-system-combination.csv) (119 slot-filled, 5 pattern match, 2 read in full)
- Inclusion rule: AVSR decoders of the shared lip-reading population (257 unique AVSR studies, target excluded), classified by whether the full text names ROVER (recogniser output voting) to combine the outputs of several recognisers at use time; prior and [concurrent] hits read and classified as used or mentioned. Boundary: single-system and combined scores are kept apart; system membership not stated is recorded as not stated; related-work mentions alone do not count as use.
- Used in: [MLCA-AVSR: Multi-Layer Cross Attention Fusion based Audio-Visual Speech Recognition](../../reviews/mlca-avsr-multi-layer-cross-attention-fusion-based-audio-visual-speech-recognition/)

## brain-to-text-benchmark-language-model

- Table: [`brain-to-text-benchmark-language-model.csv`](brain-to-text-benchmark-language-model.csv) (119 slot-filled, 14 pattern match, usual design in 4, 2 read in full)
- Inclusion rule: Sentence decoders from intracortical recordings scored on the Brain-to-Text '24 or '25 hidden-label holdouts, or the benchmark baseline scored there, first public before 2025-05 (prior to the target's ±6-month window); reviews, competition descriptions, non-invasive, synthesis-only and analysis papers are excluded; versions of one study count once. Boundary: cross-subject and cross-species foundation models for motor decoding (NDT, POYO, cited in Sec. 2 of the target) and the concurrent POSSM decode no sentences on this benchmark, so the topic compares designs on the same task and test set. Design compared: the use-time language model (n-gram, LLM rescoring of n-gram hypotheses, LLM merging of a seed ensemble, or none).
- Used in: [A cross-species neural foundation model for end-to-end speech decoding](../../reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition |  |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models | 2024 |  |
| Brain-to-Text Decoding with Context-Aware Neural Representations and Large Language Models |  |  |
| Brain-to-Text Benchmark '24: Lessons Learned |  |  |
| A high-performance speech neuroprosthesis | 2023 |  |

## brain-to-text-benchmark-use-time-language-model

- Table: [`brain-to-text-benchmark-use-time-language-model.csv`](brain-to-text-benchmark-use-time-language-model.csv) (119 slot-filled, 19 pattern match, usual design in 15, 3 read in full)
- Inclusion rule: Text decoders (sentence output) from intracortical attempted-speech recordings of the Brain-to-Text benchmark participants: the '24 T12 data (Willett 2023) and the '25 T15 data (Card 2024), any decoder design, online or offline. Excluded: voice synthesis and cursor control from the same recordings, reviews, and studies matched only by full text that do not use the benchmark recordings. Versions of one study count once. Timing by first-public month against the target (2026-11): prior before 2026-05, [concurrent] 2026-05 to 2027-05. Design compared: language information applied at use time outside the neural decoder: an n-gram or WFST graph with a lexicon, external LLM rescoring or LLM merging of several hypotheses, or none (the decoder's own language model only). Boundary: a study counts under every design its full text names (upper bound).
- Used in: [MAS-BIT: A multi-agent system for end-to-end brain-to-text decoding](../../reviews/mas-bit-a-multi-agent-system-for-end-to-end-brain-to-text-decoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition |  |  |
| Brain-to-Text Decoding with Context-Aware Neural Representations and Large Language Models |  |  |
| Brain-to-Text Benchmark '24: Lessons Learned |  |  |
| Time-Masked Transformers with Lightweight Test-Time Adaptation for Neural Speech Decoding |  |  |
| A cross-species neural foundation model for end-to-end speech decoding |  |  |
| BrainWhisperer: Leveraging Large-Scale ASR Models for Neural Speech Decoding |  |  |
| LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses |  |  |
| LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses | 2026 |  |
| ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis |  |  |
| iPhoneme: Brain-to-Text Communication for ALS Using ConformerXL Decoding | 2026 |  |
| iPhoneme: Brain-to-Text Communication for ALS Using ConformerXL Decoding | 2026 |  |
| MoDAl: Self-Supervised Neural Modality Discovery via Decorrelation for Speech Neuroprosthesis | 2026 |  |
| MoDAl: Self-Supervised Neural Modality Discovery via Decorrelation for Speech Neuroprosthesis | 2026 |  |
| End-to-End Intracortical Speech Decoding from Neural Activity | 2026 |  |
| Phoneme- vs. Character-Level Targets and Selective State-Space Models for Intracortical Brain-to-Text | 2026 |  |
| Phoneme- vs. Character-Level Targets and Selective State-Space Models for Intracortical Brain-to-Text |  |  |
| Phoneme- vs. Character-Level Targets and Selective State-Space Models for Intracortical Brain-to-Text | 2026 |  |
| Jev Matches 7B Language Models for Speech-Neuroprosthesis Rescoring | 2026 |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| Neural decoding of speech using deep neural ensembles | 2026 |  |
| Diffusion Latent Representations for Neural Decoding | 2026 |  |
| LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses | 2026 |  |
| End-to-End Intracortical Speech Decoding from Neural Activity | 2026 |  |
| Long-term independent use of an intracortical brain–computer interface for speech and cursor control | 2026 |  |
| An Accurate and Rapidly Calibrating Speech Neuroprosthesis | 2024 |  |
| Plug-and-Play Stability for Intracortical Brain-Computer Interfaces | 2023 |  |
| Plug-and-Play Stability for Intracortical Brain-Computer Interfaces | 2023 |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models | 2024 |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models | 2024 |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models | 2024 |  |
| On Creating A Brain-To-Text Decoder | 2025 |  |
| Cross-subject decoding of human neural data for speech brain computer interfaces | 2026 |  |
| Cross-subject decoding of human neural data for speech brain computer interfaces | 2026 |  |
| Decoding the decoder: Contextual sequence-to-sequence modeling for intracortical speech decoding | 2026 |  |
| A generalizable speech neuroprosthesis | 2026 |  |
| A generalizable speech neuroprosthesis | 2026 |  |
| Cross-brain transfer of high-performance intracortical speech and handwriting decoders |  |  |
| Teaching Wav2Vec2 the language of the brain | 2025 |  |

## emg-recognition-grammar-and-language-model

- Table: [`emg-recognition-grammar-and-language-model.csv`](emg-recognition-grammar-and-language-model.csv) (119 slot-filled, 64 pattern match, usual design in 21, 2 read in full)
- Inclusion rule: Surface-EMG decoders scored with WER or CER (the 64-study population of the M12 unseen-sentence table), classified by the use-time linguistic constraint their full text names: hand-written or rule grammar, n-gram language model, neural or large language model, or no language model. Boundary: a study counts under every design its text names, related-work mentions included (upper bound); versions once; acoustic-only ASR excluded.
- Used in: [Development of sEMG sensors and algorithms for silent speech recognition](../../reviews/development-of-semg-sensors-and-algorithms-for-silent-speech-recognition/), [Session-Independent EMG-Based Speech Recognition](../../reviews/session-independent-emg-based-speech-recognition/), [Silent Speech Recognition as an Alternative Communication Device for Persons with Laryngectomy](../../reviews/silent-speech-recognition-as-an-alternative-communication-device-for-persons-with-laryngectomy/), [Towards a Practical Silent Speech Recognition System](../../reviews/towards-a-practical-silent-speech-recognition-system/), [Towards Continuous Speech Recognition Using Surface Electromyography](../../reviews/towards-continuous-speech-recognition-using-surface-electromyography/), [Towards Real-life Application of EMG-based Speech Recognition by using Unsupervised Adaptation](../../reviews/towards-real-life-application-of-emg-based-speech-recognition-by-using-unsupervised-adaptation/)

## intracortical-communication-language-assistance

- Table: [`intracortical-communication-language-assistance.csv`](intracortical-communication-language-assistance.csv) (119 slot-filled, 33 pattern match, usual design in 6, 2 read in full)
- Inclusion rule: Same 33-study intracortical text-entry population as the M06 topic; the design compared is use-time language assistance: a language model, or word prediction / word completion / autocomplete. Boundary: full-text pattern counts with the reference list removed (upper bound; a paper that names a language model only to exclude it or in related work counts); the target is included because it names word completion and prediction while excluding them.
- Used in: [High performance communication by people with paralysis using an intracortical brain-computer interface](../../reviews/high-performance-communication-by-people-with-paralysis-using-an-intracortical-brain-computer-interf/)

## intracranial-decoder-use-time-language-model

- Table: [`intracranial-decoder-use-time-language-model.csv`](intracranial-decoder-use-time-language-model.csv) (119 slot-filled, 618 pattern match, usual design in 18, 5 read in full)
- Inclusion rule: Same population as M06 intracranial-continuous-speech-sequence-decoder (human intracranial decoders of speech content, any task); design of interest: language information applied at use time: none, a word-level n-gram with a dictionary, a phoneme-level n-gram, or LLM rescoring. Boundary: a study counts under every design its full text names (upper bound); closed-set classifiers count as no LM unless the text names one; usual approach judged on the 20 decoders first public before 2016-02.
- Used in: [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../../reviews/acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/), [Neural speech recognition: continuous phoneme decoding using spatiotemporal representations of human cortical activity](../../reviews/neural-speech-recognition-continuous-phoneme-decoding-using-spatiotemporal-representations-of-human/)

## large-vocabulary-lm-for-neural-speech

- Table: [`large-vocabulary-lm-for-neural-speech.csv`](large-vocabulary-lm-for-neural-speech.csv) (119 slot-filled, 1162 pattern match, usual design in 152, 4 read in full)
- Inclusion rule: Neural speech decoders that constrain output with a vocabulary of at least 1,000 words via an n-gram or neural language model at use time. Boundary: 50-word or command sets are counted as small vocabulary; LLM rescoring counts.
- Used in: [A cross-species neural foundation model for end-to-end speech decoding](../../reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/), [A high-performance neuroprosthesis for speech decoding and avatar control](../../reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control/), [A high-performance speech neuroprosthesis](../../reviews/a-high-performance-speech-neuroprosthesis/), [Brain-to-text: decoding spoken phrases from phone representations in the brain](../../reviews/brain-to-text-decoding-spoken-phrases-from-phone-representations-in-the-brain/), [High-performance brain-to-text communication via handwriting](../../reviews/high-performance-brain-to-text-communication-via-handwriting/), [iPhoneme: Brain-to-Text Communication for ALS Using ConformerXL Decoding](../../reviews/iphoneme-brain-to-text-communication-for-als-using-conformerxl-decoding/), [Neuroprosthesis for decoding speech in a paralyzed person with anarthria](../../reviews/neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria/)

## lip-reader-text-guidance-for-video-to-speech

- Table: [`lip-reader-text-guidance-for-video-to-speech.csv`](lip-reader-text-guidance-for-video-to-speech.csv) (119 slot-filled, 165 pattern match, usual design in 150, 7 read in full)
- Inclusion rule: The 165-study video-to-speech population (pattern of components/M06/video-to-speech-one-to-many-decoder), classified from the full text (reference list removed) by whether text predicted from the video by a lip reader is used at inference to condition or guide speech synthesis, whether a classifier or ASR guides a diffusion sampler, and whether a lip-reader-to-TTS cascade is named. Boundary: a study counts under every design its text names (upper bound, related-work mentions included); text used only as a training loss or as an evaluation reference does not count as use-time text; versions once.
- Used in: [Beyond Intelligibility: Minute-Long Lip-to-Speech](../../reviews/beyond-intelligibility-minute-long-lip-to-speech/), [LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading](../../reviews/lipvoicer-generating-speech-from-silent-videos-guided-by-lip-reading/)

## llm-transcript-correction

- Table: [`llm-transcript-correction.csv`](llm-transcript-correction.csv) (119 slot-filled, 382 pattern match, usual design in 78, 4 read in full)
- Inclusion rule: Text-producing speech decoders from non-acoustic or neural signals (surface EMG, EEG, MEG, ECoG, intracortical, ultrasound, articulography, lip video, fMRI) whose ledger mentions a use-time language model, lexicon, beam search or rescoring. The design compared is the use-time language prior: an n-gram or lexicon-constrained beam search, neural language-model rescoring, or a large language model that rescores or rewrites the decoded transcript. Boundary: language models used only to build training targets or stimuli do not count; acoustic-only ASR is excluded; versions of one study count once.
- Used in: [A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition](../../reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition/), [EEG-to-Voice Decoding of Spoken and Imagined speech Using Non-Invasive EEG](../../reviews/eeg-to-voice-decoding-of-spoken-and-imagined-speech-using-non-invasive-eeg/), [From Silent Signals to Natural Language: A Dual-Stage Transformer-LLM Approach](../../reviews/from-silent-signals-to-natural-language-a-dual-stage-transformer-llm-approach/)

## lrw-word-boundary-input

- Table: [`lrw-word-boundary-input.csv`](lrw-word-boundary-input.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: English LRW (500-word) word-recognition decoders, visual-only or audio-visual, merged by real title, plus every decoder the target cites; each is classified by how target-word boundaries enter the recognizer at test: a binary in/out indicator concatenated to the features, removal of out-of-boundary frames, or no boundary input. Boundary: other-language LRW variants, keyword spotting, synthesis, enhancement, separation, forgery detection and surveys are excluded; corpus boundaries used only to cut clips do not count.
- Used in: [Pushing the boundaries of audiovisual word recognition using Residual Networks and LSTMs](../../reviews/pushing-the-boundaries-of-audiovisual-word-recognition-using-residual-networks-and-lstms/)

## multilingual-output-language-selection

- Table: [`multilingual-output-language-selection.csv`](multilingual-output-language-selection.csv) (119 slot-filled, 0 pattern match, usual design in 16, 4 read in full)
- Inclusion rule: Setting (one definition for both topics): decoders, recognizers or synthesizers of speech content, and classifiers of the language spoken, from non-acoustic or audio-visual input in the wiki whose own experiments decode two or more languages or transfer a decoder across languages; speech production only (attempted, mimed, silent, overt or read-aloud speech, lip video); decoders of listened speech are excluded as perception studies. Listened-speech decoders are excluded because the target claims articulatory representations in attempted speech; counted with them, the neural cross-language priors add Correia 2015 (in the ledger) and Correia 2014 (target ref. 68), with no verdict change. Acoustic-only systems are outside the ledger; acoustic language recognition already scores parallel language-dependent decoders with language models (PPRLM; Gauvain 2004, isca-gauvain04_interspeech). Boundary: acoustic-only input, perception or neuroscience studies without a decoder, reviews, datasets without a multilingual decoder, and mentions (term at most twice outside title and abstract) are excluded; versions counted once; target versions excluded; prior means first public before 2023-11-20, [concurrent] 2023-11-20 to 2024-11-20 (target first public 2024-05-20). Design compared: how the output language is set at use time: given by the test set or a language-specific model, a joint model over shared units with no explicit choice, explicit language identification from the signal, output language fixed by a translation task, or competition between language-specific decoders scored by language models. A study counts under every design it uses.
- Used in: [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../../reviews/a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/), [Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations](../../reviews/zero-avsr-zero-shot-audio-visual-speech-recognition-with-llms-by-learning-language-agnostic-speech-r/)

| Paper | Year | Evidence |
| --- | --- | --- |
| AudioVSR: Enhancing Video Speech Recognition with Audio Data | 2024 |  |
| Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing | 2024 |  |
| Synchronous Bidirectional Learning for Multilingual Lip Reading |  |  |
| An Attention Self-supervised Contrastive Learning based Three-stage Model for Hand Shape Feature Representation in Cued Speech |  |  |
| Perception Point: Identifying Critical Learning Periods in Speech for Bilingual Networks |  |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading |  |  |
| Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction | 2022 |  |
| Visual Speech Recognition for Multiple Languages in the Wild |  |  |
| A Multimodal German Dataset for Automatic Lip Reading Systems and Transfer Learning |  |  |
| Exploiting Cross-domain And Cross-Lingual Ultrasound Tongue Imaging Features For Elderly And Dysarthric Speech Recognition |  |  |
| Kaggle Competition: Cantonese Audio-Visual Speech Recognition for In-car Commands |  |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation |  |  |
| MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition |  |  |
| Learning Cross-Lingual Visual Speech Representations | 2023 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge |  |  |
| Visual Speech Recognition for Languages with Limited Labeled Data using Automatic Labels from Whisper |  |  |
| End-to-End Lip Reading in Romanian with Cross-Lingual Domain Adaptation and Lateral Inhibition | 2023 |  |
| End-to-End Lip Reading in Romanian with Cross-Lingual Domain Adaptation and Lateral Inhibition |  |  |
| Intuitive Multilingual Audio-Visual Speech Recognition with a Single-Trained Model |  |  |
| AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation |  |  |
| Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation |  |  |
| Comparison of Conventional Hybrid and CTC/Attention Decoders for Continuous Visual Speech Recognition |  |  |
| Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing |  |  |
| XLAVS-R: Cross-Lingual Audio-Visual Speech Representation Learning for Noise-Robust Speech Perception |  |  |
| Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer |  |  |
| ViSpeR: Multilingual Audio-Visual Speech Recognition |  |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation |  |  |
| Tailored Design of Audio-Visual Speech Recognition Models using Branchformers |  |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition | 2023 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| A V2A V: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation | 2024 |  |
| Visual Speech Recognition for Multiple Languages in the Wild | 2022 |  |
| Towards optimizing electrode configurations for silent speech recognition based on high-density surface electromyography | 2021 |  |
| Early language dissociation in the bilingual mind: Sensor-level MEG evidence | 2023 |  |
| A Silent Password Recognition Framework Based on Lip Analysis | 2020 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading | 2022 |  |
| Visual Speech Recognition for Multiple Languages in the Wild | 2022 |  |
| Improvement of Acoustic Models Fused with Lip Visual Information for Low-Resource Speech | 2023 |  |
| Spanish Lipreading in Realistic Scenarios: the LLEER project | 2022 |  |
| Interleaved Audio/Audiovisual Transfer Learning for AV-ASR in Low-Resourced Languages | 2024 |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation | 2024 |  |
| Now you’re speaking my language: Visual language identiﬁcation | 2020 |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation | 2023 |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation | 2023 |  |
| Exploiting Cross-Domain And Cross-Lingual Ultrasound Tongue Imaging Features For Elderly And Dysarthric Speech | 2023 |  |
| Interleaved Audio/Audiovisual Transfer Learning for AV-ASR in Low-Resourced Languages | 2024 |  |
| Interleaved Audio/Audiovisual Transfer Learning for AV-ASR in Low-Resourced Languages | 2024 |  |
| Speech Recognition Models are Strong Lip-readers | 2024 |  |
| Speech Recognition Models are Strong Lip-readers |  |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation | 2024 |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation | 2024 |  |
| Hush-Hush Speak: Speech Reconstruction Using Silent Videos | 2019 |  |
| Hush-Hush Speak: Speech Reconstruction Using Silent Videos |  |  |
| A Multimodal German Dataset for Automatic Lip Reading Systems and Transfer Learning | 2022 |  |
| Comparing Speaker Adaptation Methods for Visual Speech Recognition for Continuous Spanish | 2023 |  |
| LRWR: Large-Scale Benchmark for Lip Reading in Russian language |  |  |
| LipLearner: Customizable Silent Speech Interactions on Mobile Devices | 2023 |  |
| LipLearner: Customizable Silent Speech Interactions on Mobile Devices | 2023 |  |
| LipLearner: Customizable Silent Speech Interactions on Mobile Devices |  |  |

## neural-sentence-decoding-use-time-constraint

- Table: [`neural-sentence-decoding-use-time-constraint.csv`](neural-sentence-decoding-use-time-constraint.csv) (119 slot-filled, 929 pattern match, usual design in 2, 4 read in full)
- Inclusion rule: Brain-signal studies (ECoG, sEEG, intracortical, scalp EEG, MEG, fNIRS) whose ledger text names a sentence, phrase or utterance and decoding, classification or recognition. Included: a decoder whose output is a multi-word utterance (closed-set sentence or phrase identity, or a word or phone sequence decoded from continuous utterances), whether the speech was heard, read or produced. Excluded: isolated-unit decoders (phonemes, vowels, syllables, single words), acoustic reconstruction, attention or partner decoding, studies without a decoder, reviews, non-brain signals. Versions and further reports of one experiment merged. prior = first public before 2017-07; [concurrent] 2017-07 to 2018-07 (target accepted manuscript online 2018-01); later after 2018-07.
- Used in: [Real-time classification of auditory sentences using evoked cortical activity in humans](../../reviews/real-time-classification-of-auditory-sentences-using-evoked-cortical-activity/)

| Paper | Year | Evidence |
| --- | --- | --- |
| doi-10.3389-fnins.2015.00217 |  |  |
| Invariance between subjects of brain wave representations of language | 1999 |  |
| Neural speech recognition: Continuous phoneme decoding using spatiotemporal representations of human cortical activity | 2016 |  |

## noninvasive-language-decoding-lm-prior

- Table: [`noninvasive-language-decoding-lm-prior.csv`](noninvasive-language-decoding-lm-prior.csv) (119 slot-filled, 335 pattern match, usual design in 112, 4 read in full)
- Inclusion rule: Language, text or semantic decoding studies whose ledger names a non-invasive recording (fMRI/BOLD, fNIRS, MEG or scalp EEG): decoding words, sentences, stories or meaning from perceived, read, imagined or produced language. Boundary: encoding-only or activation-mapping studies and reviews are matched by the ledger pattern but are not deciding priors; versions of one study count once. The design compared is the use-time language prior: pretrained neural language model (GPT, BART, Llama), n-gram model, beam search; a model used only to produce training features also matches the pattern (upper bound).
- Used in: [Semantic reconstruction of continuous language from non-invasive brain recordings](../../reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings/)

## noninvasive-text-decoding-language-model

- Table: [`noninvasive-text-decoding-language-model.csv`](noninvasive-text-decoding-language-model.csv) (119 slot-filled, 1458 pattern match, usual design in 169, 1 read in full)
- Inclusion rule: Language or text decoding studies whose ledger names scalp EEG or MEG. The design compared is the use-time language prior: n-gram or character language model with beam search, neural or large language model rescoring or generation, or none. Boundary: a language model used only to build stimuli or embeddings for training targets does not count; closed candidate-set ranking counts as none.
- Used in: [Brain-to-Text Decoding: A Non-invasive Approach via Typing](../../reviews/brain-to-text-decoding-a-non-invasive-approach-via-typing/), [Continuous Silent Speech Recognition using EEG](../../reviews/continuous-silent-speech-recognition-using-eeg/)

## open-vocabulary-silent-speech-use-time-language-model

- Table: [`open-vocabulary-silent-speech-use-time-language-model.csv`](open-vocabulary-silent-speech-use-time-language-model.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Text recognizers of silently articulated speech, or of speech sensed without a microphone at the articulators (surface EMG, ultrasound or MRI of the vocal tract, depth, throat strain, acoustic or radio sensing), scored by word error rate on sentence-level material. Boundary: recognizers of voiced or whispered audio or audio-visual input, lip reading of voiced video, speech-synthesis decoders without text output, brain-signal decoders, closed command sets, neuroscience studies and reviews are excluded; versions once. The design compared is the use-time language prior (none named; n-gram, grammar or lexicon; a large or neural language model that rescores or rewrites the output). prior = first public before 2026-04; [concurrent] 2026-04 to 2027-04 (target first public 2026-10-11, arXiv:2610.15671v1); [later] after 2027-04; a year without a month in 2026 is date unresolved.
- Used in: [Synthesizing Ultrasonic Echo Profiles from Text for Open-Vocabulary Silent Speech Recognition](../../reviews/synthesizing-ultrasonic-echo-profiles-from-text-for-open-vocabulary-silent-speech-recognition/)

## reference-speaker-conditioning-at-inference

- Table: [`reference-speaker-conditioning-at-inference.csv`](reference-speaker-conditioning-at-inference.csv) (119 slot-filled, 165 pattern match, usual design in 21, 3 read in full)
- Inclusion rule: Video-to-speech studies (the 165-study population of the M06 video-to-speech-synthesis table), classified by the speaker information supplied at use time: a speaker embedding from reference audio, a speaker embedding derived from the face or lip video, or none. Boundary: embeddings used only in training or only to score speaker similarity are not use-time conditioning; a study counts under every design its full text names (upper bound); versions count once.
- Used in: [Lip-to-Speech Synthesis in the Wild with Multi-task Learning](../../reviews/lip-to-speech-synthesis-in-the-wild-with-multi-task-learning/), [NaturalL2S: End-to-End High-quality Multispeaker Lip-to-Speech Synthesis with Differential Digital Signal Processing](../../reviews/naturall2s-end-to-end-high-quality-multispeaker-lip-to-speech-synthesis-with-differential-digita/), [RESOUND: Speech Reconstruction from Silent Videos via Acoustic-Semantic Decomposed Modeling](../../reviews/resound-speech-reconstruction-from-silent-videos-via-acoustic-semantic-decomposed-modeling/), [SVTS: Scalable Video-to-Speech Synthesis](../../reviews/svts-scalable-video-to-speech-synthesis/), [VCVTS: Multi-Speaker Video-to-Speech Synthesis via Cross-Modal Knowledge Transfer from Voice Conversion](../../reviews/vcvts-multi-speaker-video-to-speech-synthesis-via-cross-modal-knowledge-transfer-from-voice-conversion/), [Zero-Shot Personalized Lip-to-Speech Synthesis with Face Image Based Voice Control](../../reviews/zero-shot-personalized-lip-to-speech-synthesis-with-face-image-based-voice-control/)

## spelling-language-assistance

- Table: [`spelling-language-assistance.csv`](spelling-language-assistance.csv) (119 slot-filled, 0 pattern match, usual design in 4, 2 read in full)
- Inclusion rule: Setting (one definition for all four topics): text entry by spelling, in any signal type in the wiki (neural, EMG, EOG, EPG, video, ultrasound and others): studies whose full text, reference list removed, names a speller, letter-by-letter entry, or spelling out words, letters or sentences. Boundary: acoustic-only systems are out of scope; mentions in related work, reviews and unrelated uses of 'spelling' enter, so every count is an upper bound (pattern match); versions are counted once; the target's three versions are excluded; the usual approach is counted at the target's time (ledger year 2022 or earlier, target first public 2022-11). Design compared: use-time language assistance in the speller: a language model (n-gram, bigram, trigram, GPT), vocabulary or lexicon constraint, word prediction or completion, beam search, neural language-model rescoring. A study counts under every design its text names.
- Used in: [Brain-computer interface with language model-electroencephalography fusion for locked-in syndrome](../../reviews/brain-computer-interface-with-language-model-electroencephalography-fusion-for-locked-in-syndrome/), [Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis](../../reviews/generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa/)

## task-context-prior-from-decoded-utterance

- Table: [`task-context-prior-from-decoded-utterance.csv`](task-context-prior-from-decoded-utterance.csv) (119 slot-filled, 1274 pattern match, usual design in 341, 5 read in full)
- Inclusion rule: Brain-signal (ECoG, sEEG, intracortical, EEG, MEG) speech or language decoders whose ledger text names a speech unit and decoding or classification; the design of interest is the use-time prior over outputs: language model, grammar or finite-state network, pronunciation lexicon, or a context prior derived from another decoded utterance (for example a decoded question constraining the answer). A study counts under every design its full text names (upper bound); priors used only in training do not count; versions once.
- Used in: [Real-time decoding of question-and-answer speech dialogue using human cortical activity](../../reviews/real-time-decoding-of-question-and-answer-speech-dialogue-using-human-cortical-activity/)

## use-time-language-model-visual-speech

- Table: [`use-time-language-model-visual-speech.csv`](use-time-language-model-visual-speech.csv) (119 slot-filled, 633 pattern match, usual design in 143, 4 read in full)
- Inclusion rule: The same sentence-level lip-reading / VSR population as M06/sentence-lipreading-sequence-objective, classified by the use-time language information its full text names: an n-gram language model (character or word level), a neural language model or LLM rescoring, or an explicit statement that no external language model is used; a grammar, lexicon or dictionary constraint is counted separately for the period before the target. M07 is slot-filled for about 1% of the wiki, so every count here is pattern match (an upper bound); a study counts under every design its text names; versions count once by key.
- Used in: [Audio-Visual Speech Recognition with a Hybrid CTC/Attention Architecture](../../reviews/audio-visual-speech-recognition-with-a-hybrid-ctc-attention-architecture/), [Comparing Phonemes and Visemes with DNN-based Lipreading](../../reviews/comparing-phonemes-and-visemes-with-dnn-based-lipreading/), [Deep Lip Reading: a comparison of models and an online application](../../reviews/deep-lip-reading-a-comparison-of-models-and-an-online-application/), [End-to-End Audio-Visual Speech Recognition with Conformers](../../reviews/end-to-end-audio-visual-speech-recognition-with-conformers/), [Large-Scale Visual Speech Recognition](../../reviews/large-scale-visual-speech-recognition/), [Lip Reading Sentences Using Deep Learning With Only Visual Cues](../../reviews/lip-reading-sentences-using-deep-learning-with-only-visual-cues/), [LipNet: End-to-End Sentence-level Lipreading](../../reviews/lipnet-end-to-end-sentence-level-lipreading/), [Phoneme-Level Visual Speech Recognition via Point-Visual Fusion and Language Model Reconstruction](../../reviews/phoneme-level-visual-speech-recognition-via-point-visual-fusion-and-language-model-reconstruction/), [Read My Lips: Context-aware Lip Reading Using Language and Audio-Visual Models](../../reviews/read-my-lips-context-aware-lip-reading-using-language-and-audio-visual-models/), [VALLR: Visual ASR Language Model for Lip Reading](../../reviews/vallr-visual-asr-language-model-for-lip-reading/)

## wearable-silent-speech-llm-output-expansion

- Table: [`wearable-silent-speech-llm-output-expansion.csv`](wearable-silent-speech-llm-output-expansion.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Silent-speech or impaired-speech decoders that read body-worn non-acoustic articulatory sensors (surface or intramuscular EMG, skin strain, vibration or triboelectric sensors, magnetic articulography, electropalatography), merged by real title, plus every such decoder the target cites; candidates are the records whose modality is one of these sensors and whose title or component text names silent, mouthed, subvocal or impaired speech, and the target reference list. Boundary: reviews, datasets without a decoder, kinematic or perception studies, implanted neural interfaces, contactless radar and records whose date cannot be settled are excluded; works without source text are decided on the citing paper's description. Classified by use-time language model: none or n-gram/lexicon, a large language model that corrects or rescores the decoded text, or a large language model that expands the decoded words into a longer sentence with added context.
- Used in: [Wearable intelligent throat enables natural speech in stroke patients with dysarthria](../../reviews/wearable-intelligent-throat-enables-natural-speech-in-stroke-patients-with-dysarthria/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Digital Voicing of Silent Speech |  |  |
| An Improved Model for Voicing Silent Speech |  |  |
| Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language |  |  |
| Knowledge Distilled Ensemble Model for sEMG-based Silent Speech Interface |  |  |
| Ultrasensitive Textile Strain Sensors Redefine Wearable Silent Speech Interfaces with High Machine Learning Efficiency |  |  |
| A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition |  |  |
| Diff-ETS: Learning a Diffusion Probabilistic Model for Electromyography-to-Speech Conversion |  |  |
| Wireless Silent Speech Interface Using Multi-Channel Textile EMG Sensors Integrated into Headphones |  |  |
| From Silent Signals to Natural Language: A Dual-Stage Transformer-LLM Approach |  |  |
| emg2speech: synthesizing speech from electromyography using self-supervised speech models |  |  |
| Speaking Without Sound: Multi-speaker Silent Speech Voicing with Facial Inputs Only |  |  |
| EMG-to-Speech with Fewer Channels |  |  |
| SilentWear: an Ultra-Low Power Wearable System for EMG-based Silent Speech Recognition |  |  |
| Affect Decoding in Phonated and Silent Speech Production from Surface EMG |  |  |
| Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading |  |  |
| Soft Active EMG Interface for Machine Learning-Enabled Silent Speech Recognition |  |  |
| Multi-Subject Pretraining Enables Short-Calibration Personalization for Closed-Corpus Surface EMG Speech Decoding |  |  |
| MYOCODEC: A Streaming Neural Codec for Electromyography |  |  |
| Soft Active Electromyography Interface for Machine Learning-Enabled Silent Speech Recognition |  |  |
| Towards an Intraoral-based Silent Speech Restoration System for Post-Laryngectomy Voice Replacement |  |  |
| A silent speech system based on permanent magnet articulography and direct synthesis |  |  |
| doi-10.1016-j.jvoice.2024.10.024 |  |  |
| A Real-Time Silent Speech System for Voice Restoration after Total Laryngectomy |  |  |
| A silent speech interface with machine learning recognition model using microneedle array electrodes and polymer-based strain sensors |  |  |
| Decoding lip language using triboelectric sensors with deep learning |  |  |
| All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics |  |  |
| doi-10.1044-2021_jslhr-20-00257 |  |  |
| MagTrack: A Wearable Tongue Motion Tracking System for Silent Speech Interfaces |  |  |
| Towards optimizing electrode configurations for silent speech recognition based on high-density surface electromyography |  |  |
| Large-scale training data enhances silent speech decoding with around-ear EEG |  |  |
| Speaker-Independent Silent Speech Recognition from Flesh-Point Articulatory Movements Using an LSTM Neural Network |  |  |
| Silent Speech Recognition as an Alternative Communication Device for Persons with Laryngectomy |  |  |
| Myo-Speech: A System for Recognizing Word Utterances of the Speech Impaired |  |  |
| doi-10.1145-3491102.3502015 |  |  |
| Subvocal Speech Recognition via Close-Talk Microphone and Surface Electromyogram Using Deep Learning |  |  |
| Determining an Optimal Set of Flesh Points on Tongue, Lips, and Jaw for Continuous Silent Speech Recognition |  |  |
| Permanent Magnetic Articulograph (PMA) vs Electromagnetic Articulograph (EMA) in Articulation-to-Speech Synthesis for Silent Speech Interface |  |  |
| Metric-Based Few-Shot Learning Framework for User-Defined Vocabulary Registration in Electromyography-Based Silent Speech Interfaces |  |  |
| EMG Based Silent Speech Recognition |  |  |
| Personalizing Myoelectric Silent Speech Interfaces via Cross-Speaker Training and Voice Timbre Control |  |  |
| Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph |  |  |
| A novel silent speech recognition approach based on parallel inception convolutional neural network and Mel frequency spectral coefficient |  |  |
| Frame-Based Phone Classification Using EMG Signals |  |  |
| Silent Speech Decoding Using Spectrogram Features Based on Neuromuscular Activities |  |  |
| Electrospun Surface-Modified Epidermal Strain Sensors Enable Silent Speech and Hand Gesture Recognition for Virtual Reality Interaction |  |  |
| Machine Learning Methods for Automatic Silent Speech Recognition Using a Wearable Graphene Strain Gauge Sensor |  |  |
| Wireless Mouth Motion Recognition System Based on EEG-EMG Sensors for Severe Speech Impairments |  |  |
| Electrode Setup for Electromyography-Based Silent Speech Interfaces: A Pilot Study |  |  |
| A Wearable Silent Text Input System Using EMG and Piezoelectric Sensors |  |  |
| Sentence-Level Silent Speech Recognition Using a Wearable EMG/EEG Sensor System with AI-Driven Sensor Fusion and Language Model |  |  |
| Soft Multiaxial Strain Mapping Interface with AI-Driven Decoding for Silent Speech in Noise |  |  |
| A Spectral Mapping Method for EMG-based Recognition of Silent Speech |  |  |
| Towards a Silent Speech Interface for Portuguese: Surface Electromyography and the nasality challenge |  |  |
| Silent Speech Recognition by Surface Electromyography |  |  |
| Adaptive Phone-Wise Weighted Loss for Silent Speech Restoration in Continuous Spanish |  |  |
| Real-time Control of a DNN-based Articulatory Synthesizer for Silent Speech Conversion: a Pilot Study |  |  |
| Investigating Speech Reconstruction for Laryngectomees for Silent Speech Interfaces |  |  |
| Data Augmentation for End-to-end Silent Speech Recognition for Laryngectomees |  |  |
| Disordered Speech Recognition Using Acoustic and sEMG Signals |  |  |
| Towards a Practical Silent Speech Recognition System |  |  |
| Enhancing Multimodal Silent Speech Interfaces with Feature Selection |  |  |
| Analysis of Phonetic Similarity in a Silent Speech Interface based on Permanent Magnetic Articulography |  |  |
| Evaluation of a Silent Speech Interface based on Magnetic Sensing and Deep Learning for a Phonetically Rich Corpus |  |  |
| Evaluation of a Silent Speech Interface Based on Magnetic Sensing |  |  |
| Speech Synthesis Parameter Generation for the Assistive Silent Speech Interface MVOCA |  |  |
| Performance of the MVOCA Silent Speech Interface Across Multiple Speakers |  |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface |  |  |
| A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations |  |  |
| Impact of Lack of Acoustic Feedback in EMG-based Silent Speech Recognition |  |  |
| Multiview Representation Learning via Deep CCA for Silent Speech Recognition |  |  |
| Articulatory Feature Prediction from Surface EMG during Speech Production |  |  |
| GETS: Guiding EMG-to-Speech Synthesis via Silent Speech Recognition |  |  |
| Enhancing EMG-to-Speech via Silent-Voiced Representation Alignment |  |  |
| Hybrid Silent Speech Interface Through Fusion of Electroencephalography and Electromyography |  |  |
| Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face |  |  |
| The MUTE Silent Speech Recognition System |  |  |
| Multi resolution discriminative models for subvocalic speech recognition |  |  |
| Spanish Phone Confusion Analysis for EMG-Based Silent Speech Interfaces |  |  |
| isca-sridhar10 |  |  |
| isca-toth09_interspeech |  |  |
| Emergence of Phonetic Representations in EMG-based Silent Speech Interfaces |  |  |
| Wavelet-based Front-End for Electromyographic Speech Recognition |  |  |
| isca-wand09_interspeech |  |  |
| Whole-Word Recognition from Articulatory Movements for Silent Speech Interfaces |  |  |
| Across-speaker Articulatory Normalization for Speaker-independent Silent Speech Recognition |  |  |
| Speaker-Independent Silent Speech Recognition with Across-Speaker Articulatory Normalization and Speaker Adaptive Training |  |  |
| nano-16-00520-silentgesture |  |  |
| A Continuous Silent Speech Recognition System for AlterEgo, a Silent Speech Interface |  |  |
| A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction |  |  |
| Silent Speech Eyewear Interface: Silent Speech Recognition Method Using Eyewear and an Ear-Mounted Sensor |  |  |
| TENG-Based Self-Powered Silent Speech Recognition Interface: from Assistive Communication to Immersive AR/VR Interaction |  |  |
| Soft Multiaxial Strain Mapping Interface with AI-Driven Decoding for Silent Speech in Noisy Environments |  |  |
| An in-sensor communication electronic textile for imperceptible and ultrarobust silent speech |  |  |
| Noninvasive Speech Restoration After Total Laryngectomy Using Surface Electromyography: Pilot Study |  |  |
| An epidermal sEMG tattoo-like patch as a new human-machine interface for patients with loss of voice |  |  |
| Ultrathin crystalline-silicon-based strain gauges with deep learning algorithms for silent speech interfaces |  |  |
| Force-induced ion generation in zwitterionic hydrogels for a sensitive silent-speech sensor |  |  |
| Decoding Silent Speech Based on High-Density Surface Electromyogram Using Spatiotemporal Neural Network |  |  |
| Mixed-modality speech recognition and interaction using a wearable artificial throat |  |  |
| Speaking without vocal folds using a machine-learning-assisted wearable sensing-actuation system |  |  |
| Tackling speaking mode varieties in EMG-based speech recognition |  |  |
| Bioinspired dual-channel speech recognition using graphene-based electromyographic and mechanical sensors |  |  |
