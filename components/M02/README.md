# M02 Teacher signal

Topics searched for this component across the whole field, and the confirmed papers. Each table lists every candidate found in the ledgers and full texts, read and marked include or exclude.

## adversarial-loss-non-acoustic-to-speech

- Table: [`adversarial-loss-non-acoustic-to-speech.csv`](adversarial-loss-non-acoustic-to-speech.csv) (31 slot-filled, 400 pattern match, usual design in 129, 3 read in full)
- Inclusion rule: Include studies that generate speech (waveform, spectrogram or vocoder features) from a non-acoustic speech signal (ultrasound, EMA, PMA, EMG, lip or face video, radar, intracranial recordings) and train the mapping network itself with an adversarial (discriminator or critic) loss, alone or added to a regression loss. Boundary: exclude a GAN vocoder (HiFi-GAN, MelGAN, Parallel WaveGAN) trained only on audio and used off the shelf, domain-adversarial or gradient-reversal training against speaker or session, acoustic-input conversion (whisper, NAM) and reviews; the pattern match is an upper bound; versions count once by key.
- Used in: [Effectiveness of Generative Adversarial Network for Non-Audible Murmur-to-Whisper Speech Conversion](../../reviews/effectiveness-of-generative-adversarial-network-for-non-audible-murmur-to-whisper-speech-conversion/), [End-to-End Video-to-Speech Synthesis Using Generative Adversarial Networks](../../reviews/end-to-end-video-to-speech-synthesis-using-generative-adversarial-networks/), [Improving Neural Silent Speech Interface Models by Adversarial Training](../../reviews/improving-neural-silent-speech-interface-models-by-adversarial-training/), [Lip to Speech Synthesis with Visual Context Attentional GAN](../../reviews/lip-to-speech-synthesis-with-visual-context-attentional-gan/), [Whispered-to-voiced Alaryngeal Speech Conversion with Generative Adversarial Networks](../../reviews/whispered-to-voiced-alaryngeal-speech-conversion-with-generative-adversarial-networks/)

## articulatory-inversion-acoustic-training-signal

- Table: [`articulatory-inversion-acoustic-training-signal.csv`](articulatory-inversion-acoustic-training-signal.csv) (31 slot-filled, 83 pattern match, usual design in 65, 9 read in full)
- Inclusion rule: Studies whose system estimates articulatory parameters, trajectories or vocal-tract shapes from the acoustic speech signal (with or without video), by supervised regression, codebook or analysis-by-synthesis search, or training on synthesizer-generated pairs. Excluded: forward articulatory-to-acoustic synthesis only, non-acoustic inputs (EMA, ultrasound, MRI, video, EMG, EEG), speech-to-EMG, phoneme- or text-driven articulation, inversion used only as a front end for recognition, verification, conversion or analysis, corpora without an inversion system, reviews and neuroscience studies; versions merged by title.
- Used in: [Evaluating the Intelligibility-Articulatory Fidelity Trade-Off in Speaker-Dependent Articulatory Copy Synthesis](../../reviews/evaluating-the-intelligibility-articulatory-fidelity-trade-off-in-speaker-dependent-articulatory-cop/)

| Paper | Year | Evidence |
| --- | --- | --- |
| DNN-based Acoustic-to-Articulatory Inversion using Ultrasound Tongue Imaging | 2019 |  |
| Articulatory-WaveNet: Autoregressive Model For Acoustic-to-Articulatory Inversion |  |  |
| Acoustic-to-articulatory Speech Inversion with Multi-task Learning |  |  |
| Speaker-Independent Acoustic-to-Articulatory Speech Inversion |  |  |
| Towards Streaming Speech-to-Avatar Synthesis |  |  |
| An Audio-textual Diffusion Model For Converting Speech Signals Into Ultrasound Tongue Imaging Data |  |  |
| Coding Speech through Vocal Tract Kinematics | 2024 |  |
| Speaker-Independent Acoustic-to-Articulatory Inversion through Multi-Channel Attention Discriminator |  |  |
| Tracking Articulatory Dynamics in Speech with a Fixed-Weight BiLSTM-CNN Architecture |  |  |
| Reconstruction of the Complete Vocal Tract Contour Through Acoustic to Articulatory Inversion Using Real-Time MRI Data |  |  |
| AURORA Model of Formant-to-Tongue Inversion for Didactic and Clinical Applications | 2026 |  |
| ArtBoost: Synthetic Articulatory Data Augmentation for Acoustic-to-Articulatory Inversion |  |  |
| Modelling the uncertainty in recovering articulation from acoustics | 2003 |  |
| Precisely Controllable Neural Speech Synthesis | 2025 |  |
| Unsupervised Acoustic-to-Articulatory Inversion Neural Network Learning Based on Deterministic Policy Gradient | 2021 |  |
| Speaker-Adaptive Acoustic-Articulatory Inversion using Cascaded Gaussian Mixture Regression | 2015 |  |
| Acoustic-Articulatory Mapping for Speaker Adaptation: The Joint Gaussian Mixture Regression (J-GMR) | 2017 |  |
| Articulatory Copy Synthesis Based on the Speech Synthesizer VocalTractLab and Convolutional Recurrent Neural Networks | 2024 |  |
| A generalized smoothness criterion for acoustic-to-articulatory inversion | 2010 |  |
| Acoustic-to-Articulatory Inversion based on Local Regression | 2010 |  |
| isca-badino17_interspeech |  |  |
| Unsupervised vocal-tract length estimation through model-based acoustic-to-articulatory inversion | 2013 |  |
| Recovering vocal tract shapes from MFCC parameters | 1998 |  |
| Introducing visual cues in acoustic-to-articulatory inversion | 2005 |  |
| isca-gao19e_interspeech |  |  |
| Estimation of articulatory gesture patterns from speech acoustics | 2009 |  |
| Analysis of inter-articulator correlation in acoustic-to-articulatory inversion using generalized smoothness criterion | 2011 |  |
| Information theoretic acoustic feature selection for acoustic-to-articulatory inversion | 2013 |  |
| Acoustic-to-articulatory inverse mapping using an HMM-based speech production model | 2002 |  |
| Teaching a vocal tract simulation to imitate stop consonants | 2005 |  |
| Learning to imitate adult speech with the KLAIR virtual infant | 2013 |  |
| Cross-speaker Acoustic-to-Articulatory Inversion using Phone-based Trajectory HMM for Pronunciation Training | 2012 |  |
| Speaker Adaptation of an Acoustic-Articulatory Inversion Model using Cascaded Gaussian Mixture Regressions | 2013 |  |
| isca-illa18_interspeech |  |  |
| isca-illa19_interspeech |  |  |
| Palate-referenced articulatory features for acoustic-to-articulator inversion | 2014 |  |
| Estimation of vocal-tract shape from speech spectrum and speech resynthesis based on a generative model | 2014 |  |
| Reconstructing Tongue Movements from Audio and Video | 2006 |  |
| Modeling sensory-to-motor mappings using neural nets and a 3D articulatory speech synthesizer | 2006 |  |
| LPC-based inversion of the DRM articulatory model | 1999 |  |
| Self-Supervised Solution to the Control Problem of Articulatory Synthesis | 2023 |  |
| Design of hypercube codebooks for the acoustic-to-articulatory inversion respecting the non-linearities of the articulatory-to-acoustic mapping | 1999 |  |
| Towards Acoustic-to-Articulatory Inversion for Pronunciation Training | 2023 |  |
| Vocal Tract Area Function Inversion by Linear Regression of Cepstrum | 2005 |  |
| Can we retrieve vocal tract dynamics that produced speech? Toward a speaker articulatory strategy model | 2005 |  |
| Formant Trajectories for Acoustic-to-Articulatory Inversion | 2009 |  |
| Independent and Automatic Evaluation of Speaker-Independent Acoustic-to-Articulatory Reconstruction | 2020 |  |
| Using phonetic constraints in acoustic-to-articulatory inversion | 2005 |  |
| A robust variational method for the acoustic-to-articulatory problem | 2009 |  |
| Training an articulatory synthesizer with continuous acoustic data | 2013 |  |
| A Comparison of Acoustic Features for Articulatory Inversion | 2007 |  |
| Articulatory inversion of American English /r/ by conditional density modes | 2010 |  |
| Estimation studies of vocal tract shape trajectory using a variable length and lossy Kelly-Lochbaum model | 2010 |  |
| Method for Speech Inversion with Large Scale Statistical Evaluation | 2011 |  |
| A trajectory mixture density network for the acoustic-articulatory inversion mapping | 2006 |  |
| A Multitask Learning Perspective on Acoustic-Articulatory Inversion | 2007 |  |
| Preliminary inversion mapping results with a new EMA corpus | 2009 |  |
| On the Evaluation of Inversion Mapping Performance in the Acoustic Domain | 2013 |  |
| Estimating velum height from acoustics during continuous speech | 1999 |  |
| Recovering gestures from speech signals: a preliminary study for nasal vowels | 1998 |  |
| isca-seneviratne18_interspeech |  |  |
| Multi-corpus Acoustic-to-articulatory Speech Inversion |  |  |
| Inference of Critical Articulator Position for Fricative Consonants | 2012 |  |
| isca-shahrebabaki19_interspeech |  |  |
| Articulatory analysis using a codebook for articulatory based low bit-rate speech coding | 1998 |  |
| On improving the decision algorithm for articulatory codebook search | 1999 |  |
| Vocal tract length normalization for speaker independent acoustic-to-articulatory speech inversion |  |  |
| Analysis of acoustic-to-articulatory speech inversion across different accents and languages | 2017 |  |
| Speech Inversion and Re-Synthesis | 2005 |  |
| Sparse smoothing of articulatory features from Gaussian mixture model based acoustic-to-articulatory inversion: benefit to speech recognition | 2014 |  |
| isca-sun22b_interspeech |  |  |
| Unsupervised Inference of Physiologically Meaningful Articulatory Trajectories with VocalTractLab | 2022 |  |
| Determination of articulatory positions from speech acoustics by applying dynamic articulatory constraints | 1998 |  |
| Acoustic-to-Articulatory Inversion Mapping based on Latent Trajectory Gaussian Mixture Model |  |  |
| Acoustic-to-articulatory inversion mapping with Gaussian mixture model | 2004 |  |
| A Support Vector Approach to the Acoustic-to-Articulatory Mapping | 2005 |  |
| Enhancing Acoustic-to-EPG Mapping with Lip Position Information | 2007 |  |
| Predicting Tongue Positions from Acoustics and Facial Features | 2011 |  |
| Statistical Acoustic-to-Articulatory Mapping Unified with Speaker Normalization Based on Voice Conversion | 2015 |  |
| Prediction of the articulatory movements of unseen phonemes of a speaker using the speech structure of another speaker |  |  |
| Acoustic-to-articulatory mapping based on mixture of probabilistic canonical correlation analysis | 2017 |  |
| isca-udupa21_interspeech |  |  |
| Deep Architectures for Articulatory Inversion | 2012 |  |
| Generalized Variable Parameter HMMs Based Acoustic-to-articulatory Inversion | 2015 |  |
| Deep Neural Network Based Acoustic-to-articulatory Inversion Using Phone Sequence Information |  |  |
| Combining language corpora in a Japanese electromagnetic articulography database for acoustic-to-articulatory inversion |  |  |
| Acoustic-to-articulatory inversion using speech recognition and trajectory formation based on phoneme hidden Markov models | 2009 |  |
| Acoustic-to-articulatory inversion in speech based on statistical models | 2010 |  |
| Toward a multi-speaker visual articulatory feedback system | 2011 |  |
| Articulatory Movement Prediction Using Deep Bidirectional Long Short-Term Memory Based Recurrent Neural Networks and Word/Phone Embeddings | 2015 |  |
| Toward a speaker-independent visual articulatory feedback system | 2011 |  |
| Adaptation of a Gaussian Mixture Regressor to a New Input Distribution: Extending the C-GMR Framework | 2017 |  |

## asr-labels-for-non-english-lip-reading

- Table: [`asr-labels-for-non-english-lip-reading.csv`](asr-labels-for-non-english-lip-reading.csv) (31 slot-filled, 327 pattern match, usual design in 27, 6 read in full)
- Inclusion rule: Machine text decoders of lip video or audio-visual speech that recognise continuous speech (sentences or phrase sequences, open or closed set) in a language other than English, first public before 2023-03-15 (prior to the target, first public 2023-09-15, by first-public day); versions and duplicate reports merged by title. Each included study is labelled by where its target-language training labels come from: human-provided (prompted scripts, broadcast subtitles or manual transcripts), or transcripts generated by an automatic speech recogniser from the video's own audio. Boundary: isolated-unit classification (words, digits, phonemes, fixed commands, including the CI-AVSR in-car command set) is excluded because its labels are the prompted vocabulary; lip-to-speech synthesis, perception and neuroscience studies, surveys and English-only decoders are excluded; automatic transcripts of English video added to a non-English system count as English labels, not target-language labels; machine-translated targets (MuAViC) are not recognition labels. Every keyword candidate, every candidate added by a title scan, and every decoder in the target's reference list that sits in the collection gets a decision.
- Used in: [Visual Speech Recognition for Languages with Limited Labeled Data using Automatic Labels from Whisper](../../reviews/visual-speech-recognition-for-languages-with-limited-labeled-data-using-automatic-labels-from-whisper/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Modality Attention for End-to-End Audio-visual Speech Recognition | 2018 |  |
| A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading | 2019 |  |
| Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers | 2019 |  |
| Visual Speech Recognition for Multiple Languages in the Wild | 2022 |  |
| OLKAVS: An Open Large-Scale Korean Audio-Visual Speech Dataset | 2023 |  |
| A Multi-Purpose Audio-Visual Corpus for Multi-Modal Persian Speech Recognition: the Arman-AV Dataset | 2023 |  |
| LipFormer: Learning to Lipread Unseen Speakers based on Visual-Landmark Transformers | 2023 |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation | 2023 |  |
| MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition | 2023 |  |
| Learning Cross-Lingual Visual Speech Representations | 2023 |  |
| Speaker-Adapted End-to-End Visual Speech Recognition for Continuous Spanish | 2022 |  |
| MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition | 2023 |  |
| Visual Speech Recognition for Multiple Languages in the Wild | 2022 |  |
| LipFormer: Learning to Lipread Unseen Speakers based on Visual-Landmark Transformers | 2023 |  |
| A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading | 2019 |  |
| Understanding Pictograph with Facial Features: End-to-End Sentence-Level Lip Reading of Chinese | 2019 |  |
| Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers | 2020 |  |
| Accuracy increase for automatic visual Russian speech recognition: optimization of viseme classes | 2018 |  |
| Visual Speech Recognition for Multiple Languages in the Wild | 2022 |  |
| A Novel Task-Oriented Approach Toward Automated Lip-Reading System Implementation | 2021 |  |
| Spanish Lipreading in Realistic Scenarios: the LLEER project | 2022 |  |
| Speaker-Adapted End-to-End Visual Speech Recognition for Continuous Spanish | 2022 |  |
| Using Lip Reading Recognition to Predict Daily Mandarin Conversation | 2022 |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation | 2023 |  |
| Audio-Visual Speech Recognition in MISP2021 Challenge: Dataset Release and Deep Analysis | 2022 |  |
| 3D lip-tracking for audio-visual speech recognition in real applications | 2004 |  |
| Development and Testing of New Combined Visual Speech Parameterization | 2007 |  |
| Speaker Adaptation for Lip-reading Using Visual Identity Vectors | 2019 |  |
| SPIIRAS/U-Aizu/UWB CHMM-based audio-visual Russian speech recognizer with viseme-dependent stream weights | 2010 |  |
| Semi-supervised Cross-domain Visual Feature Learning for Audio-Visual Broadcast Speech Transcription | 2018 |  |
| LIP-RTVE: An Audiovisual Database for Continuous Spanish in the Wild | 2022 |  |
| Multi-Speaker Audio-Visual Corpus RUSAVIC: Russian Audio-Visual Speech in Cars | 2022 |  |
| Two-stage visual speech recognition for intensive care patients | 2023 |  |
| Audio-Visual Speech Recognition in MISP2021 Challenge: Dataset Release and Deep Analysis | 2022 |  |
| UWB-05-HSCAVC: A Czech audio-visual corpus for evaluation of visual speech parameterizations | 2005 |  |
| The NPU-ASLP System for Audio-Visual Speech Recognition in MISP 2022 Challenge | 2023 |  |

## asr-transcribed-unlabelled-video-training

- Table: [`asr-transcribed-unlabelled-video-training.csv`](asr-transcribed-unlabelled-video-training.csv) (31 slot-filled, 1049 pattern match, usual design in 45, 4 read in full)
- Inclusion rule: Studies whose ledger text names lip reading, visual speech recognition (VSR), AVSR or audio-visual speech recognition, classified from the full text (reference list removed) by the training-label source for unlabelled video: transcripts produced by an audio ASR model or other automatic labeller (pseudo-labels), self-supervised pretraining, or cross-modal teacher distillation. Boundary: a study counts under every design its text names, mentions in related work included (upper bound); papers that only cite or reuse Auto-AVSR as a checkpoint or scorer stay in the population; video-to-speech synthesis is in the population only when its ledger names VSR or AVSR; versions counted once.
- Used in: [ASR is all you need: cross-modal distillation for lip reading](../../reviews/asr-is-all-you-need-cross-modal-distillation-for-lip-reading/), [Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels](../../reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels/), [Large-Scale Visual Speech Recognition](../../reviews/large-scale-visual-speech-recognition/), [Recurrent Neural Network Transducer for Audio-Visual Speech Recognition](../../reviews/recurrent-neural-network-transducer-for-audio-visual-speech-recognition/), [Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs](../../reviews/unified-speech-recognition-a-single-model-for-auditory-visual-and-audiovisual-inputs/)

## audio-as-training-only-cue-for-visual-speech

- Table: [`audio-as-training-only-cue-for-visual-speech.csv`](audio-as-training-only-cue-for-visual-speech.csv) (31 slot-filled, 91 pattern match, usual design in 12, 5 read in full)
- Inclusion rule: Speech recognizers (visual-only or audio-visual) that report recognition results on AVLetters, AVLetters2 or CUAVE, merged by real title, plus every speech decoder the target cites that has a record in the collection; candidates are the records whose title or component text names AVLetters or CUAVE and every record whose main text names them. Boundary: speaker identification, voice activity detection, mouth tracking, annotation tools, surveys, theses and works that name the corpora only in related work or references are excluded. Prior = first public before 2010-12, [concurrent] 2010-12 to 2011-12, [later] after (target first public 2011-06, ICML 2011).
- Used in: [Listening With Your Eyes: Towards a Practical Visual Speech Recognition System Using Deep Boltzmann Machines](../../reviews/listening-with-your-eyes-towards-a-practical-visual-speech-recognition-system-using-deep-boltzma/), [Multimodal Deep Learning](../../reviews/multimodal-deep-learning/)

| Paper | Year | Evidence |
| --- | --- | --- |
| See me, hear me: integrating automatic speech recognition and lip-reading |  |  |
| Lipreading Using Shape, Shading and Scale |  |  |
| An Investigation of HMM Classifier Combination Strategies for Improved Audio-Visual Speech Recognition |  |  |
| Problems associated with current area-based visual speech feature extraction techniques |  |  |
| Improved speech reading through a free-parts representation |  |  |
| An Extension 2DPCA based Visual Feature Extraction Method for Audio-Visual Speech Recognition |  |  |
| Continuous Pose-Invariant Lipreading |  |  |
| The challenge of multispeaker lip-reading |  |  |
| Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition |  |  |
| Information Theoretic Feature Extraction for Audio-Visual Speech Recognition |  |  |
| Comparison of human and machine-based lip-reading |  |  |
| Space-time audio-visual speech recognition with multiple multi-class probabilistic Support Vector Machines |  |  |
| Efficient Face Model for Lip Reading |  |  |
| Visual Speech Recognition using Histogram of Oriented Displacements |  |  |
| Speaker-independent machine lip-reading with speaker-dependent viseme classifiers |  |  |
| Deep Complementary Bottleneck Features for Visual Speech Recognition |  |  |
| Manifold-Kernels Comparison in MKPLS for Visual Speech Recognition |  |  |
| Auxiliary Multimodal LSTM for Audio-visual Speech Recognition and Lipreading |  |  |
| Deep Multimodal Representation Learning from Temporal Data |  |  |
| XFlow: Cross-modal Deep Neural Networks for Audiovisual Classification |  |  |
| Which phoneme-to-viseme maps best improve visual-only computer lip-reading? |  |  |
| Phoneme-to-viseme mappings: the good, the bad, and the ugly |  |  |
| Comparing heterogeneous visual gestures for measuring the diversity of visual speech signals |  |  |
| Dense Multimodal Fusion for Hierarchically Joint Representation |  |  |
| Lip-Reading via Deep Neural Networks Using Hybrid Visual Features |  |  |
| Lip Reading Using Convolutional Neural Networks with and without Data Augmentation |  |  |
| Lip Reading with Hahn Convolutional Neural Networks |  |  |
| End-to-End Visual Speech Recognition for Small-Scale Datasets |  |  |
| Dynamical predictive coding with reservoir computing performs noise-robust multi-sensory speech recognition |  |  |
| Automatic lipreading using convolutional neural networks and orthogonal moments |  |  |
| Neural Network Based on Convolutional, Recurrent Layers and an Attention Mechanism for Visual Speech Recognition |  |  |

## audio-derived-speech-activity-labels

- Table: [`audio-derived-speech-activity-labels.csv`](audio-derived-speech-activity-labels.csv) (31 slot-filled, 119 pattern match, usual design in 22, 2 read in full)
- Inclusion rule: Same population as M06/non-acoustic-speech-activity-detection; classify where the speech/non-speech training labels come from: an acoustic VAD or energy on the synchronized audio, forced alignment of the audio, or manual annotation. Boundary: papers that only use audio VAD for preprocessing match the pattern (upper bound).
- Used in: [Voice Activity Detection for Ultrasound-based Silent Speech Interfaces using Convolutional Neural Networks](../../reviews/voice-activity-detection-for-ultrasound-based-silent-speech-interfaces-using-convolutional-neural-networks/)

## audio-knowledge-transfer-to-video

- Table: [`audio-knowledge-transfer-to-video.csv`](audio-knowledge-transfer-to-video.csv) (31 slot-filled, 54 pattern match, usual design in 40, 8 read in full)
- Inclusion rule: Include lip-reading and video-to-speech studies that take only lip or face video at test and use paired audio or a speech model during training to enrich the visual model, by knowledge distillation, regression of audio features, or a learned memory of audio representations recalled from video. Boundary: exclude audio-visual models that need audio at test and talking-head generation; full-text design counts are pattern matches (upper bounds, mentions included); count versions of one study once.
- Used in: [AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model](../../reviews/akvsr-audio-knowledge-empowered-visual-speech-recognition-by-compressing-audio-knowledge-of-a-pretrained-model/), [AlignVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition](../../reviews/alignvsr-audio-visual-cross-modal-alignment-for-visual-speech-recognition/), [AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations](../../reviews/av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ/), [Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading](../../reviews/distinguishing-homophenes-using-multi-head-visual-audio-memory-for-lip-reading/), [GLip: A Global-Local Integrated Progressive Framework for Robust Visual Speech Recognition](../../reviews/glip-a-global-local-integrated-progressive-framework-for-robust-visual-speech-recognition/), [Improving Speech Recognition Performance in Noisy Environments by Enhancing Lip Reading Accuracy](../../reviews/improving-speech-recognition-performance-in-noisy-environments-by-enhancing-lip-reading-accuracy/), [Jointly Learning Visual and Auditory Speech Representations from Raw Data](../../reviews/jointly-learning-visual-and-auditory-speech-representations-from-raw-data/), [Lip-Listening: Mixing Senses to Understand Lips using Cross Modality Knowledge Distillation for Word-Based Models](../../reviews/lip-listening-mixing-senses-to-understand-lips-using-cross-modality-knowledge-distillation-for-word/), [Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge](../../reviews/lip-reading-for-low-resource-languages-by-learning-and-combining-general-speech-knowledge-and-langua/), [LiRA: Learning Visual Speech Representations from Audio through Self-supervision](../../reviews/lira-learning-visual-speech-representations-from-audio-through-self-supervision/), [MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition](../../reviews/mixspeech-cross-modality-self-learning-with-audio-visual-stream-mixup-for-visual-speech-translation/), [Multi-modality Associative Bridging through Memory: Speech Sound Recollected from Face Video](../../reviews/multi-modality-associative-bridging-through-memory-speech-sound-recollected-from-face-video/), [Multi-Temporal Lip-Audio Memory for Visual Speech Recognition](../../reviews/multi-temporal-lip-audio-memory-for-visual-speech-recognition/), [SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization](../../reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat/)

## audio-only-pretraining-for-visual-speech-generation

- Table: [`audio-only-pretraining-for-visual-speech-generation.csv`](audio-only-pretraining-for-visual-speech-generation.csv) (31 slot-filled, 165 pattern match, usual design in 9, 2 read in full)
- Inclusion rule: Include the video-to-speech population of components/M06/video-to-speech-one-to-many-decoder (speech synthesized from lip or face video, audio muted at test) and count, from full text with the reference list removed, studies that pretrain the speech generator on audio without video before training with paired video, and studies that denoise or enhance the training target audio. Boundary: a study counts under every design its text names (upper bound, mentions and vocoder-only pretraining included); audio-visual enhancement with noisy audio at test is counted only if it is in that population; versions counted once.
- Used in: [LipDiffuser: Lip-to-Speech Generation with Conditional Diffusion Models](../../reviews/lipdiffuser-lip-to-speech-generation-with-conditional-diffusion-models/)

## audio-teacher-distillation-for-speech-activity-detection

- Table: [`audio-teacher-distillation-for-speech-activity-detection.csv`](audio-teacher-distillation-for-speech-activity-detection.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: The same audio-visual speech-activity detector population as M06/audio-visual-speech-activity-fusion (13 prior, 2 [concurrent], 2 [later]; dated against 2021-08), labelled for training-only supervision from a separately trained audio-only teacher (teacher-student training, knowledge distillation, KL divergence to teacher posteriors). A student only initialised from a pre-trained audio network, without a teacher loss, does not count; distillation in lip reading or recognition is outside the population and checked as the nearest design.
- Used in: [Audio-Visual Information Fusion Using Cross-modal Teacher-Student Learning for Voice Activity Detection in Realistic Environments](../../reviews/audio-visual-information-fusion-using-cross-modal-teacher-student-learning-for-voice-activity-detect/)

| Paper | Year | Evidence |
| --- | --- | --- |
| arxiv-1604.02946 |  |  |
| Robust Active Speaker Detection in Noisy Environments |  |  |
| On the improvement of multimodal voice activity detection | 2013 |  |
| Attention-based cross-modal fusion for audio-visual voice activity detection in musical video streams | 2021 |  |
| Real-time audio-visual voice activity detection for speech recognition in noisy environments | 2010 |  |
| Target Active Speaker Detection with Audio-visual Cues | 2023 |  |
| Noise-Tolerant Self-Supervised Learning for Audio-Visual Voice Activity Detection | 2021 |  |
| isca-kim21b_interspeech |  |  |
| Preventing an External Acoustic Noise from being Misrecognized as a Speech Recognition Object by Confirming the Lip Movement Image Signal | 2007 |  |
| Fast lip tracking for speech/nonspeech detection | 2007 |  |
| Fast lip tracking for speech/nonspeech detection | 2007 |  |
| Voice activity detection based on fusion of audio and visual information | 2009 |  |
| Decision fusion by boosting method for multi-modal voice activity detection | 2010 |  |
| isca-tamura10c |  |  |
| A Robust Audio-visual Speech Recognition Using Audio-visual Voice Activity Detection | 2010 |  |
| Improving Boundary Estimation in Audiovisual Speech Activity Detection Using Bayesian Information and Dynamic Programming | 2016 |  |
| Improving Boundary Estimation in Audiovisual Speech Activity Detection Using Bayesian Information Criterion |  |  |
| Bimodal Recurrent Neural Network for Audiovisual Voice Activity Detection | 2017 |  |
| Bimodal Recurrent Neural Network for Audiovisual Voice Activity Detection | 2017 |  |
| isca-tao17_interspeech |  |  |
| Audiovisual Speech Activity Detection with Advanced Long Short-Term Memory | 2018 |  |
| Audiovisual Speech Activity Detection with Advanced Long Short-Term Memory | 2018 |  |
| Audiovisual Speech Activity Detection with Advanced Long Short-Term Memory |  |  |
| Two-Layered Audio-Visual Integration in Voice Activity Detection and Automatic Speech Recognition | 2010 |  |
| isca-yoshida10_avsp |  |  |
| isca-hou21_interspeech |  |  |

## audio-visual-synchronization-loss-video-to-speech

- Table: [`audio-visual-synchronization-loss-video-to-speech.csv`](audio-visual-synchronization-loss-video-to-speech.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Video-to-speech synthesizers (population of components/M06/video-to-speech-synthesis, 165 unique studies, pattern match; redrawn at the target date to 14 prior and 6 [concurrent]), compared by whether training adds an audio-visual synchronization objective that uses the paired audio only in training: a contrastive or SyncNet-style loss between audio and video features, or a loss on the timing of the generated audio against the video. Boundary: synchronization used only as an evaluation metric (LSE, SyncNet offset) does not count; speech-to-lip generation (talking heads) is outside the population; versions once. Boundary reason: the authors take the contrastive synchronization idea from SyncNet (target Sec. 3.2), and synchronization objectives already existed outside speech synthesis (SyncNet offset detection, UltraSync for ultrasound, a sync-expert loss in speech-to-video generation), so novelty is claimed only for video-to-speech synthesizers; the whole-wiki full-text check through 2021 finds no speech synthesizer from any signal with such a loss.
- Used in: [Lip to Speech Synthesis with Visual Context Attentional GAN](../../reviews/lip-to-speech-synthesis-with-visual-context-attentional-gan/), [On the Audio-visual Synchronization for Lip-to-Speech Synthesis](../../reviews/on-the-audio-visual-synchronization-for-lip-to-speech-synthesis/)

## auxiliary-phoneme-loss-in-speech-synthesis

- Table: [`auxiliary-phoneme-loss-in-speech-synthesis.csv`](auxiliary-phoneme-loss-in-speech-synthesis.csv) (31 slot-filled, 34 pattern match, usual design in 10, 3 read in full)
- Inclusion rule: Speech synthesis from a non-acoustic signal (EMG, ultrasound, articulography, video, neural) whose training adds a phoneme, phone-state, CTC or text classification loss on a shared encoder that is discarded or used only as guidance at synthesis time. Boundary: recognition-only models, cascaded recognize-then-TTS systems, and regression-only auxiliary targets are excluded; versions counted once.
- Used in: [An Improved Model for Voicing Silent Speech](../../reviews/an-improved-model-for-voicing-silent-speech/), [emg2speech: Synthesizing speech from electromyography using self-supervised speech models](../../reviews/emg2speech-synthesizing-speech-from-electromyography-using-self-supervised-speech-models/), [Enhancing Listened Speech Decoding from EEG via Parallel Phoneme Sequence Prediction](../../reviews/enhancing-listened-speech-decoding-from-eeg-via-parallel-phoneme-sequence-prediction/), [Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language](../../reviews/sequence-to-sequence-voice-reconstruction-for-silent-speech-in-a-tonal-language/), [Towards Voice Reconstruction from EEG during Imagined Speech](../../reviews/towards-voice-reconstruction-from-eeg-during-imagined-speech/), [Vocoder-Based Speech Synthesis from Silent Videos](../../reviews/vocoder-based-speech-synthesis-from-silent-videos/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language | 2021 | Sec. III-D |

## auxiliary-representation-prediction

- Table: [`auxiliary-representation-prediction.csv`](auxiliary-representation-prediction.csv) (31 slot-filled, 104 pattern match, usual design in 8, 6 read in full)
- Inclusion rule: Include visual or biosignal speech-recognition studies whose training adds a loss that predicts or regresses representations produced by a pretrained audio or visual encoder (cross-modal distillation, feature regression), whether as pretraining or as a joint auxiliary task. Boundary: exclude targets generated by the model itself (masked cluster prediction, EMA self-distillation); exclude output-posterior distillation with no representation target; count versions of one study once.
- Used in: [Decoding speech perception from non-invasive brain recordings](../../reviews/decoding-speech-perception-from-non-invasive-brain-recordings/), [Visual Speech Recognition for Multiple Languages in the Wild](../../reviews/visual-speech-recognition-for-multiple-languages-in-the-wild/)

## auxiliary-speech-feature-regression

- Table: [`auxiliary-speech-feature-regression.csv`](auxiliary-speech-feature-regression.csv) (31 slot-filled, 16 pattern match, usual design in 5, 3 read in full)
- Inclusion rule: Text or speech-unit decoders from a non-acoustic signal (neural, EMG, articulography, ultrasound, video) whose training adds a loss that regresses acoustic or articulatory features of the paired produced speech (MFCC, mel spectrogram, kinematic trajectories) from an intermediate layer, discarded at use time. Boundary: exclude decoders whose output is the acoustic feature (synthesis); exclude targets taken from a pretrained speech encoder (counted under auxiliary-representation-prediction); count versions once.
- Used in: [Brain2Char: a deep architecture for decoding text from brain recordings](../../reviews/brain2char-a-deep-architecture-for-decoding-text-from-brain-recordings/), [Machine translation of cortical activity to text with an encoder-decoder framework](../../reviews/machine-translation-of-cortical-activity-to-text-with-an-encoder-decoder-framework/), [Speech decoding from a small set of spatially segregated minimally invasive intracranial EEG electrodes with a compact and interpretable neural network](../../reviews/speech-decoding-from-a-small-set-of-spatially-segregated-minimally-invasive-intracranial-eeg-electro/)

## auxiliary-ssl-loss-in-neural-fine-tuning

- Table: [`auxiliary-ssl-loss-in-neural-fine-tuning.csv`](auxiliary-ssl-loss-in-neural-fine-tuning.csv) (31 slot-filled, 40 pattern match, usual design in 37, 0 read in full)
- Inclusion rule: Neural-signal decoders (EEG, MEG, intracranial) that start from a checkpoint pretrained on large neural corpora (the 40-study neural foundation-model population) and, during supervised fine-tuning, add a training-only self-supervised loss (signal-transformation prediction, reconstruction, contrastive or pretext targets) to the task loss. Boundary: pretraining objectives used only before fine-tuning are excluded; use-time updates are M03; versions of one study count once; full-text pattern hits are an upper bound.
- Used in: [NeuroTTT: Bridging Pretrain–Downstream Task Misalignment in EEG Foundation Models via Test-Time Training](../../reviews/neurottt-bridging-pretraining-downstream-task-misalignment-in-eeg-foundation-models-via-test-tim/)

## avse-visual-embedding-training-target

- Table: [`avse-visual-embedding-training-target.csv`](avse-visual-embedding-training-target.csv) (0 slot-filled, 80 pattern match, usual design in 30, 6 read in full)
- Inclusion rule: Population: AV speech enhancement, separation and target-speaker extraction systems (audio plus lip or face video in, speech out) first public before 2021-04: index rows whose title, output or processing record names speech enhancement, separation, extraction or denoising with a camera, plus abstracts of camera papers with two or more such terms; versions merged by title. Dated against the target (arXiv:2009.09561 v1, 2020-09): prior before 2020-03, [concurrent] 2020-03 to 2021-03. 37 prior, 14 [concurrent], 29 excluded (perception, recognition with text output, surveys, localisation, detection). Cited by the target but outside the collection: Girin et al. 1995 and 2001, Fisher et al. 2001, Goecke et al. 2002, Hershey and Casey 2002, Gabbay et al. 2018 (Seeing through noise), Ideli et al. 2019 (prior, word-level front end per the target), Wang et al. 2020 and Iuzzolino and Koishida 2020 ([concurrent]). Each prior study labelled by what trains its visual representation: hand-crafted features with no learned speech-unit target; a front end learned only through the enhancement loss; a pre-trained face-recognition embedding; a front end pre-trained on word-level lip reading; one pre-trained on frame-level phone targets; one pre-trained on articulatory or viseme classes. Boundary: landmarks used only to crop the mouth do not count; an optional pre-trained front end counts as pre-trained.
- Used in: [Correlating Subword Articulation with Lip Shapes for Embedding Aware Audio-Visual Speech Enhancement](../../reviews/correlating-subword-articulation-with-lip-shapes-for-embedding-aware-audio-visual-speech-enhancement/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Audio-visual speech enhancement with AVCDCN |  |  |
| Audio-visual speech sources separation: exploiting audio-visual coherence |  |  |
| Further experiments on audio-visual speech source separation |  |  |
| Audiovisual speech enhancement based on the association between speech envelope and video features |  |  |
| Audiovisual speech source separation: a regularization method based on visual voice activity detection |  |  |
| Noisy audio speech enhancement using Wiener filters derived from visual speech |  |  |
| Effective visually-derived Wiener filtering for audio-visual speech processing |  |  |
| Enhancing audio speech using visual speech features |  |  |
| Bimodal coherence based scale ambiguity cancellation for target speech extraction and enhancement |  |  |
| Inventory-based audio-visual speech enhancement |  |  |
| Using twin-HMM-based audio-visual speech enhancement as a front-end for robust AVSR |  |  |
| Speaker separation using visual speech features and single-channel audio |  |  |
| Speaker separation using visually-derived binary masks |  |  |
| Using audio and visual information for single channel speaker separation |  |  |
| Introducing the turbo-twin-HMM for audio-visual speech enhancement |  |  |
| Using visual speech information in masking methods for audio speaker separation |  |  |
| Audio-visual speech enhancement using multimodal deep convolutional neural networks |  |  |
| Visual speech enhancement |  |  |
| Looking to listen at the cocktail party |  |  |
| The conversation: deep audio-visual speech enhancement |  |  |
| DNN driven speaker independent audio-visual mask estimation for speech separation |  |  |
| Lip-reading driven deep learning approach for speech enhancement |  |  |
| Contextual audio-visual switching for speech enhancement in real-world environments |  |  |
| Face landmark-based speaker-independent audio-visual speech enhancement in multi-talker environments |  |  |
| On training targets and objective functions for deep-learning-based AVSE |  |  |
| Effects of Lombard reflex on deep-learning-based AVSE |  |  |
| Time domain audio visual speech separation |  |  |
| An analysis of speech enhancement and recognition losses in limited resources multi-talker single channel AV ASR |  |  |
| Deep-learning-based AVSE in presence of Lombard effect |  |  |
| My lips are concealed: audio-visual speech enhancement through obstructions |  |  |
| Audio-visual speech enhancement using conditional variational auto-encoders |  |  |
| Audio-visual speech separation and dereverberation with a two-stage multimodal network |  |  |
| Multimodal SpeakerBeam: single channel target speech extraction with audio-visual speaker clues |  |  |
| Evaluating audiovisual source separation in the context of video conferencing |  |  |
| Robust unsupervised AVSE using a mixture of variational autoencoders |  |  |
| Audio-visual target speaker enhancement on multi-talker environment using event-driven cameras |  |  |
| Mixture of inference networks for VAE-based audio-visual speech enhancement |  |  |
| FaceFilter: audio-visual speech separation using still images |  |  |
| Lite audio-visual speech enhancement |  |  |
| CSLNSpeech: speech separation with Chinese sign language |  |  |
| Deep variational generative models for audio-visual speech separation |  |  |
| Improved lite audio-visual speech enhancement |  |  |
| Listen, watch and understand at the cocktail party: audio-visual-contextual speech separation |  |  |
| Visual speech in real noisy environments (VISION) |  |  |
| An empirical study of visual features for DNN based AVSE in multi-talker environments |  |  |
| Audio-visual speech separation with adversarially disentangled visual representation |  |  |
| VisualVoice: audio-visual speech separation with cross-modal consistency |  |  |
| Multi-layer feature fusion convolutional network for AVSE |  |  |
| Soft-threshold attention based AVSE network |  |  |
| Switching variational auto-encoders for noise-agnostic AVSE |  |  |
| Audio-visual speech separation using cross-modal correspondence loss |  |  |

## avsr-silent-visible-speaker-supervision

- Table: [`avsr-silent-visible-speaker-supervision.csv`](avsr-silent-visible-speaker-supervision.csv) (31 slot-filled, 349 pattern match, usual design in 181, 4 read in full)
- Inclusion rule: AVSR decoders of the shared population (273 unique studies; prior before 2024-12: 183), classified from the paper text by whether training includes a visible face that does not speak: silent or inactive faces, active-speaker selection among several face tracks, distractor or multiple faces; every hit decided on reading. Boundary: active-speaker detection used only to curate data or only at test does not count; visual speech detection without a recognizer lies outside the population and is reported separately. Shared population: audio-visual speech recognition decoders (lip-reading/VSR/AVSR population rule of the published LRS2 overlapped-speech review, AVSR subset), versions merged by title, surveys, datasets without a decoder, perception, separation-only and synthesis studies removed; CHiME-9 MCoRec and MISP 2021 AVSR system papers kept as decoders; dated by first public month against 2025-06: prior before 2024-12, [concurrent] 2024-12 to 2025-12; target excluded. 269 unique studies: prior 182, [concurrent] 31, date unresolved 8, [later] 48.
- Used in: [Cocktail-Party Audio-Visual Speech Recognition](../../reviews/cocktail-party-audio-visual-speech-recognition/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Restoring Speaking Lips from Occlusion for Audio-Visual Speech Recognition | 2024 |  |
| Visual Hallucination Elevates Speech Recognition |  |  |
| Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition | 2023 |  |
| AudioVSR: Enhancing Video Speech Recognition with Audio Data | 2024 |  |
| MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens | 2025 |  |
| Recognition of Isolated Words using Zernike and MFCC features for Audio Visual Speech Recognition |  |  |
| Deep Multimodal Learning for Audio-Visual Speech Recognition |  |  |
| Audio Visual Speech Recognition using Deep Recurrent Neural Networks (2016) |  |  |
| Lip Reading Sentences in the Wild | 2017 |  |
| arxiv-1611.06986 |  |  |
| Auxiliary Multimodal LSTM for Audio-visual Speech Recognition and Lipreading (ICASSP 2017) |  |  |
| Deep Multimodal Representation Learning from Temporal Data (CVPRW 2017) |  |  |
| End-to-End Audiovisual Speech Recognition | 2018 |  |
| Resource aware design of a deep convolutional-recurrent neural network for speech recognition through audio-visual sensor fusion |  |  |
| arxiv-1804.11127 |  |  |
| Deep Audio-Visual Speech Recognition |  |  |
| Audio-Visual Speech Recognition With A Hybrid CTC/Attention Architecture |  |  |
| arxiv-1810.03414 |  |  |
| Modality Attention for End-to-End Audio-visual Speech Recognition |  |  |
| An Empirical Analysis of Deep Audio-Visual Models for Speech Recognition |  |  |
| An Analysis of Speech Enhancement and Recognition Losses in Limited Resources Multi-Talker |  |  |
| Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition |  |  |
| Recurrent Neural Network Transducer for Audio-Visual Speech Recognition |  |  |
| Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset | 2020 |  |
| How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition |  |  |
| Audio-visual Multi-channel Recognition of Overlapped Speech |  |  |
| Should we hard-code the recurrence concept or learn it instead? Exploring the Transformer architecture for Audio-Visual Speech Recognition |  |  |
| Multimodal Integration for Large-Vocabulary Audio-Visual Speech Recognition |  |  |
| AV Taris: Online Audio-Visual Speech Recognition |  |  |
| End-to-End Audio-Visual Speech Recognition with Conformers | 2021 |  |
| Fusing information streams in end-to-end audio-visual speech recognition |  |  |
| Large-vocabulary Audio-visual Speech Recognition in Noisy Environments |  |  |
| Audio-Visual Speech Recognition is Worth 32x32x8 Voxels |  |  |
| Robust Self-Supervised Audio-Visual Speech Recognition |  |  |
| CI-AVSR: A Cantonese Audio-Visual Speech Dataset for In-car Command Recognition |  |  |
| Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video |  |  |
| Learning Contextually Fused Audio-visual Representations for Audio-visual Speech Recognition |  |  |
| Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition |  |  |
| AVATAR: Unconstrained Audiovisual Speech Recognition |  |  |
| Kaggle Competition: Cantonese Audio-Visual Speech Recognition for In-car Commands |  |  |
| Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition |  |  |
| VATLM: Visual-Audio-Text Pre-Training with Unified Masked Prediction for Speech Representation Learning |  |  |
| Self-Supervised Audio-Visual Speech Representations Learning by Multimodal Self-Distillation | 2022 |  |
| Leveraging Modality-specific Representations for Audio-visual Speech Recognition via Reinforcement Learning |  |  |
| Audio-Visual Efficient Conformer for Robust Speech Recognition |  |  |
| OLKAVS: An Open Large-Scale Korean Audio-Visual Speech Dataset |  |  |
| AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations |  |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation |  |  |
| The NPU-ASLP System for Audio-Visual Speech Recognition in MISP 2022 Challenge |  |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring |  |  |
| Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition |  |  |
| Prompting the Hidden Talent of Web-Scale Speech Models for Zero-Shot Task Generalization |  |  |
| MAVD: The First Open Large-Scale Mandarin Audio-Visual Dataset with Depth Information |  |  |
| OpenSR: Open-Modality Speech Recognition via Maintaining Multi-Modality Alignment |  |  |
| MIR-GAN: Refining Frame-Level Modality-Invariant Representations with Adversarial Network for Audio-Visual Speech Recognition |  |  |
| Leveraging Visemes for Better Visual Speech Representation and Lip Reading |  |  |
| Improving Audio-Visual Speech Recognition by Lip-Subword Correlation Based Visual Pre-training and Cross-Modal Fusion Encoder |  |  |
| AV-CPL: Continuous Pseudo-Labeling for Audio-Visual Speech Recognition |  |  |
| Intuitive Multilingual Audio-Visual Speech Recognition with a Single-Trained Model |  |  |
| Hourglass-AVSR: Down-Up Sampling-based Computational Efficiency Model for Audio-Visual Speech Recognition |  |  |
| On Robustness to Missing Video for Audiovisual Speech Recognition | 2022 |  |
| Self-Supervised Adaptive AV Fusion Module for Pre-Trained ASR Models |  |  |
| MLCA-AVSR: Multi-Layer Cross Attention Fusion based Audio-Visual Speech Recognition |  |  |
| Multichannel AV-wav2vec2: A Framework for Learning Multichannel Multi-Modal Speech Representation |  |  |
| LCB-net: Long-Context Biasing for Audio-Visual Speech Recognition |  |  |
| It's Never Too Late: Fusing Acoustic Information into Large Language Models for Automatic Speech Recognition |  |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition |  |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation |  |  |
| MSRS: Training Multimodal Speech Recognition Models from Scratch with Sparse Mask Optimization |  |  |
| Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition |  |  |
| Tailored Design of Audio-Visual Speech Recognition Models using Branchformers |  |  |
| SynesLM: A Unified Approach for Audio-visual Speech Recognition and Translation via Language Model and Synthetic Data |  |  |
| Human-Inspired Computing for Robust and Efficient Audio-Visual Speech Recognition |  |  |
| DCIM-AVSR: Efficient Audio-Visual Speech Recognition via Dual Conformer Interaction Module |  |  |
| Large Language Models are Strong Audio-Visual Speech Recognition Learners |  |  |
| Robust Audiovisual Speech Recognition Models with Mixture-of-Experts | 2024 |  |
| AlignVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition |  |  |
| Uncovering the Visual Contribution in Audio-Visual Speech Recognition |  |  |
| Enhancing Audiovisual Speech Recognition through Bifocal Preference Optimization | 2024 |  |
| Listening and Seeing Again: Generative Error Correction for Audio-Visual Speech Recognition |  |  |
| mWhisper-Flamingo for Multilingual Audio-Visual Noise-Robust Speech Recognition |  |  |
| Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models |  |  |
| Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models |  |  |
| MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition |  |  |
| Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs |  |  |
| VALLR: Visual ASR Language Model for Lip Reading |  |  |
| Visual-Aware Speech Recognition for Noisy Scenarios |  |  |
| Chinese-LiPS: A Chinese audio-visual speech recognition dataset with Lip-reading and Presentation Slides |  |  |
| Multi-Task Corrupted Prediction for Learning Robust Audio-Visual Speech Representation |  |  |
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach |  |  |
| RESOUND: Speech Reconstruction from Silent Videos via Acoustic-Semantic Decomposed Modeling | 2026 |  |
| AD-AVSR: Asymmetric Dual-stream Enhancement for Robust Audio-Visual Speech Recognition |  |  |
| Improving Noise Robust Audio-Visual Speech Recognition via Router-Gated Cross-Modal Feature Fusion |  |  |
| Towards Inclusive Communication: A Unified Framework for Generating Spoken Language from Sign, Lip, and Audio |  |  |
| Interpreting the Role of Visemes in Audio-Visual Speech Recognition | 2025 |  |
| AISHELL6-WHISPER: A Chinese Mandarin Audio-Visual Whisper Speech Dataset with Speech Recog |  |  |
| MoME: Mixture of Matryoshka Experts for Audio-Visual Speech Recognition | 2025 |  |
| Two Heads Are Better Than One: Audio-Visual Speech Error Correction with Dual Hypotheses | 2025 |  |
| Mitigating Attention Sinks and Massive Activations in Audio-Visual Speech Recognition with LLMs | 2025 |  |
| Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Lan |  |  |
| Omni-AVSR: Towards Unified Multimodal Speech Recognition with Large Language Models | 2025 |  |
| Scalable Frameworks for Real-World Audio-Visual Speech Recognition |  |  |
| Purification Before Fusion: Toward Mask-Free Speech Enhancement for Robust Audio-Visual Speech Recognition |  |  |
| OCR-Enhanced Multimodal ASR Can Read While Listening |  |  |
| Cross-Modal Bottleneck Fusion for Noise Robust Audio-Visual Speech Recognition | 2026 |  |
| Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition | 2026 |  |
| The USTC-NERCSLIP Systems for the CHiME-9 MCoRec Challenge | 2026 |  |
| Robust LLM-based AVSR with Sparse Modality Alignment and Visual Unit-Guided Refinement | 2026 |  |
| Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning | 2026 |  |
| Dr. SHAP-AV: Decoding Relative Modality Contributions via Shapley Attribution in Audio-Visual Speech Recognition | 2026 |  |
| When AVSR Meets Video Conferencing: Dataset, Degradation, and the Hidden Mechanism Behind Performance Collapse | 2026 |  |
| Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement |  |  |
| Bootstrapping Audiovisual Speech Recognition in Zero-AV-Resource Scenarios | 2026 |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT | 2026 |  |
| Delayed Commitment for Representation Readiness in Stage-wise Audio-Visual Learning | 2026 |  |
| Delayed Perceptual Commitment: Representation Readiness in Stage-wise Audio-Visual Learning | 2026 |  |
| Head-Pose-Aware Visual Speech Recognition with FiLM Modulation |  |  |
| M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR |  |  |
| Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition | 2026 |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition | 2026 |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| From Speech to Interaction: Analyzing Multimodal Systems in Cocktail-Party Scenarios | 2026 |  |
| Curriculum-Based Noise Adaptation for Phoneme-to-Text Reconstruction in Visual Speech Reco |  |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human-Robot Interaction on Edge Hardware | 2026 |  |
| Personalized Korean Lipreading as Visual Speech Recognition: Transfer, Census and Adaptati |  |  |
| Pose Adaptive Dynamic FiLM Modulation for Visual Speech Recognition |  |  |
| AVSRBench: A Multi-Condition AVSR Benchmark | 2026 |  |
| Improving Audiovisual Speech Recognition through Synthetic Visual Data Augmentation | 2025 |  |
| AVFormer: Injecting Vision into Frozen Speech Models for Zero-Shot AV-ASR |  |  |
| Discriminative Multi-modality Speech Recognition |  |  |
| Audio-visual speech recognition using deep learning |  |  |
| An audio-visual corpus for multimodal automatic speech recognition | 2017 |  |
| A Cascade Gray-Stereo Visual Feature Extraction Method For Visual and Audio-Visual Speech Recognition | 2017 |  |
| Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition | 2009 |  |
| Robust Audio-Visual Speech Recognition Under Noisy Audio-Video Conditions | 2014 |  |
| Information Theoretic Feature Extraction for Audio-Visual Speech Recognition | 2009 |  |
| On the Soft Fusion of Probability Mass Functions for Multimodal Speech Processing | 2011 |  |
| Deep Learning-Based Audio-Visual Speech Recognition for Bosnian Digits | 2024 |  |
| MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio-Visual Learning | 2025 |  |
| Integration of Audio video Speech Recognition using LSTM and Feed Forward Convolutional Neural Network | 2021 |  |
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion | 2026 |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition | 2026 |  |
| Stream weight optimization of speech and lip image sequence for audio-visual speech recognition |  |  |
| Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition | 2026 |  |
| MTC-AVSR: Compressed-Token-based Audio-Visual Speech Recognition and Translation with Contrastive Language Alignment | 2026 |  |
| Generative Adversarial Networks (GANs) for Audio-Visual Speech Recognition in Artificial Intelligence IoT | 2023 |  |
| Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition | 2022 |  |
| Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications | 2022 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |
| Improvement of Acoustic Models Fused with Lip Visual Information for Low-Resource Speech | 2023 |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices | 2023 |  |
| Audio-Visual Speech Recognition with a Hybrid SVM-HMM System | 2008 |  |
| Multipose Audio-Visual Speech Recognition | 2012 |  |
| Audio-Visual Speech Recognition Incorporating Facial Depth Information Captured by the Kinect | 2012 |  |
| Adaptive Decision Fusion for Audio-Visual Speech Recognition | 2008 |  |
| Multi-Speaker Audio-Visual Corpus RUSAVIC: Russian Audio-Visual Speech in Cars |  |  |
| Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition | 2024 |  |
| KanAVNet: A CNN-BiLSTM-CTC-Based Audio-Visual Speech Recognition System for Kannada to Assist the Hearing Impaired | 2026 |  |
| Interleaved Audio/Audiovisual Transfer Learning for AV-ASR in Low-Resourced Languages |  |  |
| LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition | 2024 |  |
| Tackling Missing Modalities in Audio-Visual Representation Learning Using Masked Autoencod |  |  |
| Using Twin-HMM-Based Audio-Visual Speech Enhancement as a Front-End for Robust Audio-Visual Speech Recognition | 2013 |  |
| Dynamic Stream Weight Estimation in Coupled-HMM-based Audio-visual Speech Recognition using Multimodal Trajectory Models | 2014 |  |
| Turbo Decoders for Audio-visual Continuous Speech Recognition | 2017 |  |
| Audio visual speech recognition and segmental master slave HMM |  |  |
| The AUVIS System for the CHiME-9 Multi-Modal Context-Aware Recognition (MCoRec) Challenge |  |  |
| Audio-Visual Speech Fragment Decoding |  |  |
| Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments | 2016 |  |
| Audio-Visual Speech Recognition in MISP2021 Challenge: Dataset Release and Deep Analysis | 2022 |  |
| Audio-Visual Multilevel Fusion for Speech and Speaker Recognition | 2008 |  |
| 3D Lip-tracking for Audio-Visual Speech Recognition in Real Applications |  |  |
| Development and Testing of New Combined Visual Speech Parameterization |  |  |
| Evaluation of an Automatically Obtained Shape and Appearance Model For Automatic Audio Visual Speech Recognition |  |  |
| Fused HMM-Adaptation of Multi-Stream HMMs for Audio-Visual Speech Recognition | 2007 |  |
| Weighting and Normalisation of Synchronous HMMs for Audio-Visual Speech Recognition | 2007 |  |
| Audio-visual speech enhancement with AVCDCN (audio-visual codebook dependent cepstral norm |  |  |
| Using the multi-stream approach for continuous audio-visual speech recognition: experiments on the M2VTS database | 1998 |  |
| An Audio-Visual Speech Recognition Framework based on Articulatory Features | 2007 |  |
| Dynamic Stream Weighting for Turbo-Decoding-Based Audiovisual ASR | 2016 |  |
| Lip-Reading from Parametric Lip Contours for Audio-Visual Speech Recognition |  |  |
| Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system |  |  |
| A hybrid ANN/HMM audio-visual speech recognition system | 2001 |  |
| Comparing Audio- and A-Posteriori-Probability-Based Stream Confidence Measures for Audio-Visual Speech Recognition |  |  |
| DCT-based video features for audio-visual speech recognition |  |  |
| Effects of Image Distortions on Audio-Visual Speech Recognition |  |  |
| Investigating the role of the Lombard reflex in visual and audiovisual speech recognition | 2010 |  |
| Improving Audio-Visual Speech Recognition with an Infrared Headset |  |  |
| Discriminatively Trained Features Using fMPE for Multi-Stream Audio-Visual Speech Recognit |  |  |
| isca-huang05e_interspeech |  |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition | 2009 |  |
| DAVIS: Driver’s Audio-Visual Speech Recognition | 2022 |  |
| isca-karpov10 |  |  |
| isca-kolossa09_avsp |  |  |
| Efficient Manycore CHMM Speech Recognition for Audiovisual and Multistream Data | 2010 |  |
| AVICAR: audio-visual speech corpus in a car environment |  |  |
| An Efﬁcient and Noise-Robust Audiovisual Encoder for Audiovisual Speech Recognition | 2023 |  |
| Efficient Noise-Robust Hybrid Audiovisual Encoder with Joint Distillation and Pruning for Audiovisual Speech Recognition | 2025 |  |
| Exploiting Visual Features using Bayesian Gated Neural Networks for Disordered Speech Recognition | 2019 |  |
| Exploiting Cross-Domain Visual Feature Generation for Disordered Speech Recognition | 2020 |  |
| Lip Graph Assisted Audio-Visual Speech Recognition Using Bidirectional Synchronous Fusion | 2020 |  |
| An Investigation of HMM Classifier Combination Strategies for Improved Audio-Visual Speech Recognition |  |  |
| A link between cepstral shrinking and the weighted product rule in audio-visual speech recognition |  |  |
| Problems associated with current area-based visual speech feature extraction techniques | 2005 |  |
| A Unified Approach to Multi-Pose Audio-Visual ASR | 2007 |  |
| Pseudo Labels-based Neural Speech Enhancement for the AVSR Task in the MISP-Meeting Challenge | 2025 |  |
| Unified Audio-Visual Modeling for Recognizing Which Face Spoke When and What in Multi-Talker Overlapped Speech and Video | 2025 |  |
| Unified Audio-Visual Modeling to Recognize Which Face Spoke When and What in Scenarios with On- and Off-Screen Participants | 2026 |  |
| Efficient Likelihood Computation in Multi-Stream HMM based Audio-Visual Speech Recognition |  |  |
| AudioVisual Speech Recognition Using Motion Based Lipreading |  |  |
| Audiovisual speech recognition using multiscale nonlinear image decomposition |  |  |
| Open-Domain Audio-Visual Speech Recognition: A Deep Learning Approach | 2016 |  |
| Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights |  |  |
| Can Audio-Visual Speech Recognition outperform Acoustically Enhanced Speech Recognition in Automotive Environments? | 2011 |  |
| Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition | 2015 |  |
| Feature Based Representation for Audio-Visual Speech Recognition |  |  |
| The NJU-AALAB Systems for the CHiME-9 MCoRec Challenge | 2026 |  |
| Space-time audio-visual speech recognition with multiple multi-class probabilistic Support |  |  |
| Stream confidence estimation for audio-visual speech recognition |  |  |
| Automatic speechreading of impaired speech |  |  |
| Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans |  |  |
| Audio-Visual Speech Recognition in Challenging Environments |  |  |
| End-to-end multi-talker audio-visual ASR using an active speaker attention module | 2022 |  |
| Speaker Adaptive Audio-Visual Fusion for the Open-Vocabulary Section of AVICAR | 2018 |  |
| A New Posterior Based Audio-Visual Integration Method for Robust Speech Recognition | 2005 |  |
| Audio-visual Integration for Robust Speech Recognition Using Maximum Weighted Stream Posteriors | 2007 |  |
| Audio-Visual Speech Recognition in the Presence of a Competing Speaker |  |  |
| A System for Audio-Visual Speech Recognition |  |  |
| Evaluation of Real-time Audio-Visual Speech Recognition |  |  |
| Audio-visual interaction in sparse representation features for noise robust audio-visual s |  |  |
| Semi-supervised Cross-domain Visual Feature Learning for Audio-Visual Broadcast Speech Transcription | 2018 |  |
| The SUSTech AILab System Description for CHiME-9 MCoRec Challenge | 2026 |  |
| Audio-Visual Speech Recognition Using Bimodal-Trained Bottleneck Features for a Person with Severe Hearing Loss | 2016 |  |
| CENSREC-1-AV: an audio-visual corpus for noisy bimodal speech recognition |  |  |
| A Robust Audio-visual Speech Recognition Using Audio-visual Voice Activity Detection |  |  |
| Improving Lip-reading Performance for Robust Audiovisual Speech Recognition using DNNs |  |  |
| HMM-based visual speech recognition using intensity and location normalization | 1998 |  |
| INTERPRETED MULTI-STATE LIP MODELS FOR AUDIO-VISUAL SPEECH RECOGNITION | 1997 |  |
| Fusion Architectures for Word-based Audiovisual Speech Recognition | 2020 |  |
| Medium vocabulary continuous audio-visual speech recognition |  |  |
| An Extension 2DPCA based Visual Feature Extraction Method for Audio-Visual Speech Recognition | 2007 |  |
| Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party |  |  |
| An Improved End-to-End Audio-Visual Speech Recognition Model | 2023 |  |
| Visually-Adaptive Guided Robust Speech Recognition with Parameter-Efficient Adaptation | 2025 |  |
| Speech Recognition on TV Series with Video-Guided Post-ASR Correction | 2026 |  |
| Two-Layered Audio-Visual Integration in Voice Activity Detection and Automatic Speech Recognition | 2010 |  |
| Audio-Visual Speech Recognition System for a Robot |  |  |
| Audio-Visual Speech Recognition Using Lip Movement Extracted from Side-Face Images |  |  |
| Multi-Angle Lipreading with Angle Classification-Based Feature Extraction and Its Application to Audio-Visual Speech Recognition | 2021 |  |
| Developing a Kazakh Audio-Visual Multimodal Speech Recognition Model Based on Hierarchical and Cross-Modal Attention | 2026 |  |
| Research on Robust Audio-Visual Speech Recognition Algorithms | 2023 |  |
| Attention-Guided Audio-Visual Fusion Model for Noise-Robust Speech Recognition | 2026 |  |
| A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition | 2007 |  |
| Audio-visual speech recognition (JSALT 2000 summer workshop final report) | 2000 |  |
| Relationships Between Hearing Status, Cognitive Abilities, and Reliance on Visual and Contextual Cues | 2024 |  |
| Audio-visual speech and gesture recognition by sensors of mobile devices | 2023 |  |

## avsr-training-segmentation-source

- Table: [`avsr-training-segmentation-source.csv`](avsr-training-segmentation-source.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Recognizers that take both audio and mouth video and output words or speech units (perception, synthesis, enhancement, separation, lip-tracking-only and corpus-only studies, and visual-only or audio-only recognizers excluded; versions merged by title; every recognizer the target cites added, and the earlier recognizers listed in the same group's 2001 paper kept with no source text; target excluded), dated against 2000-10 (prior before 2000-04, [concurrent] 2000-04 to 2001-04), each labelled for how the frame, state or segment boundaries used in training were obtained: automatically from an audio-only recognizer or acoustic segmentation, hand segmentation, or not stated. Boundary: hand-placed lip landmarks for a tracker are not training segmentation.
- Used in: [Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system](../../reviews/labeling-audio-visual-speech-corpora-and-training-an-ann-hmm-audio-visual-speech-recognition-system/)

| Paper | Year | Evidence |
| --- | --- | --- |
| On the Integration of Auditory and Visual Parameters in an HMM-based ASR | 1996 |  |
| Stream weight optimization of speech and lip image sequence for audio-visual speech recognition | 2000 |  |
| Audio visual speech recognition and segmental master slave HMM | 1997 |  |
| isca-cox97_avsp | 1997 |  |
| See me, hear me: integrating automatic speech recognition and lip-reading | 1994 |  |
| Using the multi-stream approach for continuous audio-visual speech recognition: experiments on the M2VTS database | 1998 |  |
| isca-jourlin97_avsp | 1997 |  |
| isca-krone97_avsp | 1997 |  |
| Audiovisual speech recognition using multiscale nonlinear image decomposition | 1996 |  |
| isca-matthews98_avsp | 1998 |  |
| PREPROCESSING OF VISUAL SPEECH UNDER REAL WORLD CONDITIONS | 1997 |  |
| Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights | 2000 |  |
| Stream confidence estimation for audio-visual speech recognition | 2000 |  |
| isca-potamianos97_avsp | 1997 |  |
| isca-rogozan97_avsp | 1997 |  |
| INTERPRETED MULTI-STATE LIP MODELS FOR AUDIO-VISUAL SPEECH RECOGNITION | 1997 |  |
| Channel Separability in the Audio-Visual Integration of Speech: A Bayesian Approach | 1996 |  |
| Robust Sensor Fusion: Analysis and Application to Audio Visual Speech Recognition | 1998 |  |
| Audio-visual speech recognition (JSALT 2000 summer workshop final report) | 2000 |  |
| AUDIO-VISUAL SENSORFUSION WITH NEURAL ARCHITECTURES | 1999 |  |
| A neural network lipreading system for improved speech recognition | 1992 |  |
| Bimodal sensor integration on the example of speech-reading | 1993 |  |
| Adaptive bimodal sensor fusion for automatic speechreading | 1996 |  |
| Computer lipreading for improved accuracy in automatic speech recognition | 1996 |  |
| Adaptive fusion of acoustic and visual sources for automatic speech recognition | 1998 |  |
| Comparing models for audiovisual fusion in a noisy-vowel recognition task | 1999 |  |
| Audio-visual speech modeling for continuous speech recognition | 2000 |  |

## avsr-video-temporal-pretext-targets

- Table: [`avsr-video-temporal-pretext-targets.csv`](avsr-video-temporal-pretext-targets.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: AVSR decoders of the shared population (268 unique studies, first public 2024-07 (arXiv:2407.03563 v1, 4 Jul 2024): prior before 2024-01, [concurrent] 2024-01 to 2025-01, [later] after; month from the arXiv id or venue, else year (2024 without a month: [concurrent])) classified by training-only self-supervised targets on the visual stream about temporal structure: order of frames or of audio and video frames, playback direction, playback speed. Boundary: temporal modelling layers, test-time corruptions and recording playback do not count; contrastive or synchronisation alignment between audio and video is recorded as the closest design; the whole collection (all signal types, lip reading included) is searched for the same targets as counterexamples; versions merged; target excluded.
- Used in: [Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition](../../reviews/learning-video-temporal-dynamics-with-cross-modal-attention-for-robust-audio-visual-speech-recogniti/)

## avsr-visual-stream-auxiliary-supervision

- Table: [`avsr-visual-stream-auxiliary-supervision.csv`](avsr-visual-stream-auxiliary-supervision.csv) (31 slot-filled, 349 pattern match, usual design in 84, 7 read in full)
- Inclusion rule: AVSR decoders of the shared population (256 unique studies: prior 86, [concurrent] 9, [later] 161), classified by full-text pattern (mention counts, reference lists removed) for training-only targets attached to the visual stream: facial action units, regression of landmarks or lip shape, any auxiliary or multi-task loss, word-level pre-training of the visual front end, and modality dropout or alternating training; prior and [concurrent] hits read for the design. Boundary: a hybrid CTC/attention objective on the output is not a visual-stream target; landmarks used only to crop the mouth do not count; the whole wiki and the 608-study lip-reading population are searched for action-unit targets as counterexamples; versions once; target excluded.
- Used in: [Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition](../../reviews/cross-modal-global-interaction-and-local-alignment-for-audio-visual-speech-recognition/), [How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition](../../reviews/how-to-teach-dnns-to-pay-attention-to-the-visual-modality-in-speech-recognition/), [Improving Audio-Visual Speech Recognition by Lip-Subword Correlation Based Visual Pre-training and Cross-Modal Fusion Encoder](../../reviews/improving-audio-visual-speech-recognition-by-lip-subword-correlation-based-visual-pre-training-and-c/), [VisG AV-HuBERT: Viseme-Guided AV-HuBERT](../../reviews/visg-av-hubert-viseme-guided-av-hubert/)

## contrastive-alignment-of-non-acoustic-and-audio-latents

- Table: [`contrastive-alignment-of-non-acoustic-and-audio-latents.csv`](contrastive-alignment-of-non-acoustic-and-audio-latents.csv) (31 slot-filled, 55 pattern match, usual design in 1259, 3 read in full)
- Inclusion rule: Text decoders of the setting population that, during training only, align the latent of the non-acoustic signal with a latent of simultaneously or parallel recorded speech audio (or of a speech model run on that audio) through a contrastive loss (InfoNCE, CLIP-style, triplet or supervised contrastive). Boundary: knowledge distillation or regression of audio features without a contrastive term, audio-visual fusion that needs audio at test, and related-work mentions are excluded; versions of one study count once.
- Used in: [A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition](../../reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition/), [Neural Decoding of Overt Speech from ECoG Using Vision Transformers and Contrastive Representation Learning](../../reviews/neural-decoding-of-overt-speech-from-ecog-using-vision-transformers-and-contrastive-representation-l/)

## eeg-heard-speech-decoder-cross-trial-contrastive-objective

- Table: [`eeg-heard-speech-decoder-cross-trial-contrastive-objective.csv`](eeg-heard-speech-decoder-cross-trial-contrastive-objective.csv) (31 slot-filled, 121 pattern match, usual design in 6, 6 read in full)
- Inclusion rule: Neural-network decoders that regress a continuous acoustic feature of heard speech (envelope, mel spectrogram, MFCC or waveform) from scalp EEG recorded during listening; classified by the training-only representation objective added to the regression loss: none, cross-modal EEG-speech contrastive or KL term, nuisance (subject or session) invariance, or contrastive positives formed from repeated EEG responses to the same stimulus. Boundary: linear decoders, match-mismatch and attention classifiers without a regressed output, intracranial, MEG and fMRI, imagery and production tasks, text output, datasets and reviews are excluded; versions of one study are merged by title; works the target cites are screened by the same rule.
- Used in: [Contrastive Learning with Variational Regularization for Multi-Session EEG-to-Speech Decoding](../../reviews/contrastive-learning-with-variational-regularization-for-multi-session-eeg-to-speech-decoding/), [Contrastive representation learning with transformers for robust auditory EEG decoding](../../reviews/contrastive-representation-learning-with-transformers-for-robust-auditory-eeg-decoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG | 2020 |  |
| Toward Fully-End-to-End Listened Speech Decoding from EEG Signals | 2024 |  |
| SSM2Mel: state space model to reconstruct mel spectrogram from the EEG | 2025 |  |
| LE25 |  |  |
| Subject Disentanglement Neural Network for Speech Envelope Reconstruction from EEG | 2025 |  |
| SSM2Mel: State Space Model to Reconstruct Mel Spectrogram from the EEG |  |  |
| DMF2Mel: a dynamic multiscale fusion network for EEG-driven mel spectrogram reconstruction | 2025 |  |
| DMF2Mel: A Dynamic Multiscale Fusion Network for EEG-Driven Mel Spectrogram Reconstruction |  |  |
| DECAF: Dynamic Envelope Context-Aware Fusion for Speech-Envelope Reconstruction from EEG | 2026 |  |
| MindVoice: Reconstructing Intelligible Speech from Non-invasive Neural Signals with Pretrained Priors |  |  |
| MindVoice: Reconstructing Intelligible Speech from Non-invasive Neural Signals with Pretrained Priors |  |  |
| Contrastive Learning with Variational Regularization for Multi-Session EEG-to-Speech Decoding | 2026 |  |
| SENSE: Semantic Neural Speech Synthesis from Brain Dynamics via Spatial Graph Encoding | 2026 |  |
| NEUROTOKEN: Joint Source and Directional AAD with Envelope Decoding via Conditional Flow Matching | 2026 |  |
| NEUROTOKEN: Joint Source and Directional AAD with Envelope Decoding via Conditional Flow Matching | 2026 |  |
| Decoding speech information from EEG data with 4-, 7- and 11-month-old infants: Using convolutional neural network, mutual information-based and backward linear models | 2023 |  |
| Comparison of Two-Talker Attention Decoding from EEG with Nonlinear Neural Networks and Linear Methods | 2019 |  |
| Decoding of the speech envelope from EEG using the VLAAI deep neural network | 2023 |  |
| ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals | 2024 |  |
| Decoding speech information from EEG data with 4-, 7- and 11-month-old infants: Using convolutional neural network, mutual information-based and backward linear models | 2022 |  |
| HFFN-ID: A Hierarchical Feature Fusion Network with Bi-Phase Subject ID Modulation for EEG Mel-Spectrogram Reconstruction | 2026 |  |
| Toward Fully-End-to-End Listened Speech Decoding from EEG Signals |  |  |
| Toward Fully-End-to-End Listened Speech Decoding from EEG Signals |  |  |
| Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction |  |  |
| Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction | 2024 |  |
| EEG-based Short-time Auditory Attention Detection using Multi-task Deep Learning | 2020 |  |
| HappyQuokka System for ICASSP 2023 Auditory EEG Challenge | 2023 |  |
| ConvConcatNet: a deep convolutional neural network to reconstruct mel spectrogram from the EEG | 2024 |  |
| Machine learning for decoding listeners attention from EEG evoked by continuous speech | 2017 |  |
| Cross-Attention-Guided WaveNet for Mel Spectrogram Reconstruction in the ICASSP 2024 Auditory EEG Challenge | 2024 |  |
| An investigation on the speech recovery from EEG signals using transformer (Mizuno et al., APSIPA ASC 2024) | 2024 |  |
| Robust decoding of the speech envelope from EEG recordings through deep neural networks | 2022 |  |
| Decoding auditory EEG responses using an adapted WaveNet | 2023 |  |
| ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG | 2024 |  |
| ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals | 2024 |  |
| Contrastive representation learning with transformers for robust auditory | 2025 |  |
| Comparison of Two-Talker Attention Decoding from EEG with Nonlinear Neural Networks and Linear Methods. |  |  |
| Decoding of the speech envelope from EEG using the VLAAI deep neural network | 2022 |  |
| Contrastive representation learning with transformers for robust auditory EEG decoding | 2025 |  |
| Decoding Listened Speech From Raw EEG Signals Using Subject-Independent Embeddings and Pre-Trained Models | 2026 |  |
| Decoding Listened Speech From Raw EEG Signals Using Subject-Independent Embeddings and Pre-Trained Foundation Models | 2026 |  |

## frozen-speech-model-teachers-for-lip-reading-pretraining

- Table: [`frozen-speech-model-teachers-for-lip-reading-pretraining.csv`](frozen-speech-model-teachers-for-lip-reading-pretraining.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Lip-reading systems whose visual encoder is pre-trained with a self-supervised objective on unlabelled video or audio-visual data and evaluated on visual-only recognition (the M03 population), classified by the source of the pretraining targets (built during pretraining from the same audio-visual corpus by iterated clustering or a momentum teacher; a frozen speech model trained elsewhere; raw acoustic features; contrastive pairing), by student input (visual only or audio-visual) and by teacher count. Boundary: AVSR-only systems and label-supervised distillation are excluded and named separately when they share the teacher design.
- Used in: [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../../reviews/audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/), [LiteVSR: Efficient Visual Speech Recognition by Learning from Speech Representations of Unlabeled Data](../../reviews/litevsr-efficient-visual-speech-recognition-by-learning-from-speech-representations-of-unlabeled-dat/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Perfect match: Improved cross-modal embeddings for audio-visual synchronisation |  |  |
| Contrastive Learning of Global-Local Video Representations |  |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading |  |  |
| Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction | 2022 |  |
| A Single Self-Supervised Model for Many Speech Modalities Enables Zero-Shot Modality Transfer (u-HuBERT) | 2022 |  |
| VATLM: Visual-Audio-Text Pre-Training with Unified Masked Prediction for Speech Representation Learning |  |  |
| Self-Supervised Audio-Visual Speech Representations Learning by Multimodal Self-Distillation | 2022 |  |
| AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations |  |  |
| Learning Cross-Lingual Visual Speech Representations | 2023 |  |
| LiteVSR: Efficient Visual Speech Recognition by Learning from Speech Representations of Unlabeled Data |  |  |
| Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs | 2024 |  |
| arxiv-2510.10069 | 2026 |  |
| SyncLipMAE: Contrastive Masked Pretraining for Audio-Visual Talking-Face Representations | 2025 |  |
| ES3: Evolving Self-Supervised Learning of Robust Audio-Visual Speech Representations | 2024 |  |
| ES3: Evolving Self-Supervised Learning of Robust Audio-Visual Speech Representations | 2024 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading | 2022 |  |
| LiRA: Learning Visual Speech Representations from Audio Through Self-Supervision | 2021 |  |
| LiRA: Learning Visual Speech Representations from Audio through Self-supervision | 2021 |  |
| Research on Robust Audio-Visual Speech Recognition Algorithms | 2023 |  |
| Learning Contextually Fused Audio-visual Representations for Audio-visual Speech Recognition |  |  |
| Jointly Learning Visual and Auditory Speech Representations from Raw Data |  |  |
| Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition |  |  |
| Multi-Task Corrupted Prediction for Learning Robust Audio-Visual Speech Representation |  |  |
| Is Lip Region-of-Interest Sufficient for Lipreading? |  |  |
| Lip2Vec: Efficient and Robust Visual Speech Recognition via Latent-to-Latent Visual to Audio Representation Mapping |  |  |
| Lip2Vec: Efficient and Robust Visual Speech Recognition via Latent-to-Latent Visual to Audio Representation Mapping | 2023 |  |

## future-word-auxiliary-target-brain-to-text

- Table: [`future-word-auxiliary-target-brain-to-text.csv`](future-word-auxiliary-target-brain-to-text.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Brain-signal decoders with multi-word language output (the population of the M06 region-grouped encoder table, any modality, versions merged). Design compared: a training-only loss that makes a brain-signal branch predict words that come after the current time step or window (future or upcoming words), versus no such target. Boundary: a language model's own next-word prediction over decoded text does not count; training-only targets on concurrent speech features (acoustics, articulators) are recorded separately as the closest design. prior = first public before 2023-11; [concurrent] 2023-11 to 2024-11 (target first public 2024-05, arXiv v1); [later] after 2024-11.
- Used in: [Language Reconstruction with Brain Predictive Coding from fMRI Data](../../reviews/language-reconstruction-with-brain-predictive-coding-from-fmri-data/)

## handwriting-decoder-training-targets

- Table: [`handwriting-decoder-training-targets.csv`](handwriting-decoder-training-targets.csv) (31 slot-filled, 32 pattern match, usual design in 6, 5 read in full)
- Inclusion rule: Decoders that turn neural activity (any signal: intracortical, ECoG, EEG) during attempted, imagined or executed handwriting into characters, text or pen kinematics, first public before 2025-09 (target first public 2026-03: prior before 2025-09, [concurrent] 2025-09 to 2026-09). Design compared: what the decoder is trained to output (character labels; 2D pen velocity from the visual cue; the participant's own recorded kinematics; out-of-plane or kinetic pen variables such as z velocity, grip force or pressure recorded from other writers). Reviews, typing, speech, grasp-force and non-decoder studies excluded; versions counted once; the handwriting decoders cited by the target (refs 6-10) and by Xu et al. 2024 are included; three decoders outside the collection (Wang et al. 2024 ICBBE, Yang et al. 2024, Ravishankar and de Sa 2026) are added. Boundary: grasp-force decoding from motor cortex (Rastogi et al. 2020) is a different task and is named, not counted.
- Used in: [Cortical representation of multidimensional handwriting movement and implications for neuroprostheses](../../reviews/cortical-representation-of-multidimensional-handwriting-movement-and-implications-for-neuroprost/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Plug-and-Play Stability for Intracortical Brain-Computer Interfaces: A One-Year Demonstration of Seamless Brain-to-Text Communication |  |  |
| Generalizable, real-time neural decoding with hybrid state-space models | 2025 |  |
| Handwriting Imagery EEG Classification based on Convolutional Neural Networks |  |  |
| Low-Latency Neural Inference on an Edge Device for Real-Time Handwriting Recognition from EEG Signals | 2025 |  |
| Decoding Handwriting Trajectories from Intracortical Brain Signals for Brain-to-Text Communication | 2025 |  |
| High-performance brain-to-text communication via handwriting | 2021 |  |
| Neural Spelling: A Spell-Based BCI System for Language Neural Decoding | 2025 |  |
| Temporal-spatial cross attention network for recognizing imagined characters | 2024 |  |
| Human motor cortex encodes complex handwriting through a sequence of stable neural states | 2025 |  |
| Cross-brain transfer of high-performance intracortical speech and handwriting BCIs | 2026 |  |
| An EEG dataset for handwriting imagery decoding of Chinese character strokes and Pinyin single vowels | 2026 |  |
| Supervised Cross-Subject Adaptation and Low-Latency Confidence-Aware Trie Decoding for EEG-Based Imagined Handwriting Recognition | 2026 |  |
| Online recognition of handwritten characters from scalp-recorded brain activities during handwriting | 2021 |  |
| Handwritten character classification from EEG through continuous kinematic decoding | 2024 |  |
| Tripathi et al., IEEE Trans. Instrum. Meas. 73:2515313 (2024) | 2024 |  |
| Ding et al., Research Square preprint 5350539 (2024) | 2024 |  |
| Neural encoding of multidimensional handwriting movements for brain-computer interfaces | 2024 |  |
| Reconstructing Multi-Stroke Characters From Brain Signals Toward Generalizable Handwriting Brain-Computer Interfaces | 2024 |  |
| Conserved Kinematic Representations enable Zero-Shot Decoding in Handwriting BCIs | 2026 |  |

## imagined-speech-eeg-reconstruction-auxiliary-loss

- Table: [`imagined-speech-eeg-reconstruction-auxiliary-loss.csv`](imagined-speech-eeg-reconstruction-auxiliary-loss.csv) (31 slot-filled, 167 pattern match, usual design in 27, 4 read in full)
- Inclusion rule: Scalp-EEG decoders of imagined, covert or inner speech (ledger pattern), first public before 2023-01 for the at-target-time count; the design compared is a training-only reconstruction objective (autoencoder, VAE or reconstruction loss) beside the class-label loss, against a class-label loss alone. Boundary: full-text pattern counts are upper bounds (a term in related work counts); reviews, datasets without a decoder, intracranial recordings and neural analyses without a decoder are excluded; versions count once.
- Used in: [Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG](../../reviews/diff-e-diffusion-based-learning-for-decoding-imagined-speech-eeg/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Simulation Experiment of BCI Based on Imagined Speech EEG Decoding |  |  |
| Hierarchical Deep Feature Learning For Decoding Imagined Speech From EEG |  |  |
| A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG |  |  |
| The "Sound of Silence" in EEG -- Cognitive voice activity detection |  |  |
| Correlation based Multi-phasal models for improved imagined speech EEG recognition |  |  |
| Voice of Your Brain: Cognitive Representations of Imagined Speech, Overt Speech, and Speech Perception Based on EEG |  |  |
| DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder | 2021 |  |
| DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder |  |  |
| EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech |  |  |
| Decoding Neural Correlation of Language-Specific Imagined Speech using EEG Signals | 2022 |  |
| Decoding Neural Correlation of Language-Specific Imagined Speech using EEG Signals |  |  |
| Inner speech recognition through electroencephalographic signals |  |  |
| Towards Neural Decoding of Imagined Speech based on Spoken Speech |  |  |
| Bimodal pilot study on inner speech decoding reveals the potential of combining EEG and fMRI | 2022 |  |
| The Relative Contribution of High-Gamma Linguistic Processing Stages of Word Production, and Motor Imagery of Articulation in Class Separability of Covert Speech Tasks in EEG Data | 2018 |  |
| Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals | 2020 |  |
| The LightGBM-based classification algorithm for Chinese characters speech imagery BCI system | 2022 |  |
| Multiclass covert speech classification using extreme learning machine | 2020 |  |
| Neural decoding of imagined speech from EEG signals using the fusion of graph signal processing and graph learning techniques |  |  |
| doi-10.1088-1741-2560-7-4-046006 |  |  |
| Decoding Imagined Speech From EEG Using Transfer Learning |  |  |
| Decoding Neural Correlation of Language-Specific Imagined Speech using EEG Signals |  |  |
| EEG-Based Multiword Imagined Speech Classification for Persian Words | 2022 |  |
| Adaptive multi-degree of freedom Brain Computer Interface using online feedback: Towards novel methods and metrics of mutual adaptation between humans and machines for BCI | 2019 |  |
| Inner speech classification based on electroencephalography (EEG) signals and support vector machine (SVM) | 2022 |  |
| Electroencephalogram (EEG) Based Imagined Speech Decoding and Recognition | 2019 |  |
| Linguistic representation of vowels in speech imagery EEG | 2023 |  |
| Rethinking the Methods and Algorithms for Inner Speech Decoding and Making It Reproducible | 2022 |  |
| Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG | 2020 |  |
| Preliminary study for intonation classification of imagined speech for brain-computer interface applications | 2022 |  |
| Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals | 2019 |  |
| Development of a Hybrid BCI Based on Imagined Speech Using EEG and fNIRS (PhD thesis) | 2018 |  |
| Linguistic representation of vowels in speech imagery EEG | 2022 |  |
| Linguistic representation of vowels in speech imagery EEG | 2023 |  |
| Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals | 2020 |  |
| Multiclass covert speech classification using extreme learning machine | 2020 |  |
| Evaluation of hyperparameter optimization in machine and deep learning methods for decoding imagined speech EEG | 2020 |  |
| EEG-Based Multiword Imagined Speech Classification for Persian Words | 2021 |  |
| EEG-Based Multiword Imagined Speech Classification for Persian Words | 2022 |  |
| EEG-Based Multiword Imagined Speech Classification for Persian Words | 2022 |  |
| Decoding covert speech for intuitive control of brain-computer | 2019 |  |
| Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication | 2021 |  |
| Toward Imagined Speech based Smart Communication System: Potential Applications on Metaverse Conditions | 2021 |  |

## in-training-pseudo-label-targets

- Table: [`in-training-pseudo-label-targets.csv`](in-training-pseudo-label-targets.csv) (31 slot-filled, 1048 pattern match, usual design in 2, 4 read in full)
- Inclusion rule: VSR/AVSR studies that make text pseudo-labels for unlabelled video during training with a teacher that tracks the student, labelled by how the targets are built: CTC targets only; CTC and autoregressive attention targets supervised separately; attention targets produced by feeding the teacher CTC output to the decoder. Boundary: feature-regression teachers (self-supervised targets, not text) and citations without the design are excluded; one offline labelling round by a frozen audio model is a different design (counted under the asr-transcribed-unlabelled-video-training topic).
- Used in: [AV-CPL: Continuous Pseudo-Labeling for Audio-Visual Speech Recognition](../../reviews/av-cpl-continuous-pseudo-labeling-for-audio-visual-speech-recognition/), [Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition](../../reviews/pay-attention-to-ctc-fast-and-robust-pseudo-labelling-for-unified-speech-recognition/)

| Paper | Year | Evidence |
| --- | --- | --- |
| arxiv-2309.17395 | 2023 | Sec. 3 |
| arxiv-2411.02256 | 2024 | Sec. 2 |

## intermediate-ctc-supervision-avsr

- Table: [`intermediate-ctc-supervision-avsr.csv`](intermediate-ctc-supervision-avsr.csv) (31 slot-filled, 404 pattern match, usual design in 137, 5 read in full)
- Inclusion rule: The shared population of sentence-level lip-reading, VSR and AVSR decoders (404 unique studies; prior 137, [concurrent] 44, [later] 217, date unresolved 6) classified from the full text by whether training adds CTC losses at intermediate encoder layers (intermediate, Inter or self-conditioned CTC) and, separately, by any other loss attached to intermediate layers. Boundary: a loss on the final output only (CTC, attention, hybrid or transducer), an auxiliary CTC decoder on the final output, and CTC alignment paths do not count; every prior and [concurrent] hit is read; versions count once. The setting is lip reading and AVSR because the target claims the first use for visual speech recognition (Sec. 1); the audio-only ASR designs it adopts (Lee and Watanabe 2021; Nozaki and Komatsu 2021) are named as precedents.
- Used in: [Audio-Visual Efficient Conformer for Robust Speech Recognition](../../reviews/audio-visual-efficient-conformer-for-robust-speech-recognition/), [MLCA-AVSR: Multi-Layer Cross Attention Fusion based Audio-Visual Speech Recognition](../../reviews/mlca-avsr-multi-layer-cross-attention-fusion-based-audio-visual-speech-recognition/)

## intracranial-sentence-decoder-acoustic-training-target

- Table: [`intracranial-sentence-decoder-acoustic-training-target.csv`](intracranial-sentence-decoder-acoustic-training-target.csv) (31 slot-filled, 618 pattern match, usual design in 5, 5 read in full)
- Inclusion rule: Human intracranial (ECoG, sEEG, depth or intracortical) decoders that output a multi-word or multi-character sequence (sentence or phrase, open or closed set) from produced or attempted speech, first public before 2023-05 (target first public 2023-11; [concurrent] 2023-05 to 2024-05). Boundary: isolated-unit or single-word classifiers (including word reconstruction from phoneme classifiers), synthesis-only and perception-only decoders, reviews, datasets and non-speech BCIs (handwriting, typing, cursor) are excluded; versions and repeated reports of one experiment count once; target versions excluded. Design compared: what the decoder is trained against besides the output labels: audio-derived acoustic or articulatory feature targets used only in training (auxiliary loss or regularizer), versus output labels alone (labels may be timed from audio).
- Used in: [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../../reviews/acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| Brain2Char: a deep architecture for decoding text from brain recordings | 2020 |  |
| doi-10.3389-fnins.2015.00217 |  |  |
| Continuous Speech Recognition from ECoG |  |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| Brain-to-text: decoding spoken phrases from phone representations in the brain | 2015 |  |
| Brain-to-text: decoding spoken phrases from phone representations in the brain | 2015 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Brain2Char: a deep architecture for decoding text from brain recordings | 2023 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| Machine translation of cortical activity to text with an encoder-decoder framework | 2020 |  |
| Machine translation of cortical activity to text with an encoder-decoder framework | 2020 |  |

## keyword-query-encoder-supervision

- Table: [`keyword-query-encoder-supervision.csv`](keyword-query-encoder-supervision.csv) (31 slot-filled, 22 pattern match, usual design in 5, 3 read in full)
- Inclusion rule: Same population and prior set as M06/visual-keyword-spotting, each included decoder labelled from its own method section by the supervision that shapes the keyword or word representation: training-only phonetic targets (a pronunciation decoder dropped at use time); pronunciation lexicon or letter-to-sound applied at search or use time; phoneme sequences as query input; grapheme-only or word-class labels; and whether keyword time boundaries are used in training. Boundary: supervision of the visual front end alone does not count; audio-only spotters are excluded.
- Used in: [Zero-shot keyword spotting for visual speech recognition in-the-wild](../../reviews/zero-shot-keyword-spotting-for-visual-speech-recognition-in-the-wild/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Deep word embeddings for visual speech recognition |  |  |
| Zero-shot keyword spotting for visual speech recognition in-the-wild | 2018 |  |
| Zero-shot keyword spotting for visual speech recognition in-the-wild |  |  |
| Seeing wake words: Audio-Visual Keyword Spotting | 2020 |  |
| Seeing wake words: Audio-visual Keyword Spotting |  |  |
| Visual Keyword Spotting with Attention | 2021 |  |
| Visual Keyword Spotting with Attention |  |  |
| Personalized One-Shot Lipreading for an ALS Patient |  |  |
| A Study of Designing Compact Audio-Visual Wake Word Spotting System Based on Iterative Fine-Tuning in Neural Network Pruning | 2022 |  |
| Audio-Visual Wake Word Spotting System for MISP Challenge 2021 | 2022 |  |
| LipLearner: Customizable Silent Speech Interactions on Mobile Devices |  |  |
| VE-KWS: Visual Modality Enhanced End-to-End Keyword Spotting | 2023 |  |
| The DKU Post-Challenge Audio-Visual Wake Word Spotting System for the 2021 MISP Challenge: Deep Analysis | 2023 |  |
| Robust Wake Word Spotting With Frame-Level Cross-Modal Attention Based Audio-Visual Conformer | 2024 |  |
| LipLearner: Customizable Silent Speech Interactions on Mobile Devices | 2023 |  |
| Zero-shot keyword spotting for visual speech recognition in-the-wild | 2018 |  |
| Zero-shot keyword spotting for visual speech recognition in-the-wild | 2018 |  |
| Incorporating visual information for spoken term detection | 2015 |  |
| Audio-Visual Wake Word Spotting in MISP2021 Challenge: Dataset Release and Deep Analysis | 2022 |  |
| Audio-Visual Wake Word Spotting in MISP2021 Challenge: Dataset Release and Deep Analysis | 2022 |  |

## knowledge-distillation-in-speech-decoding

- Table: [`knowledge-distillation-in-speech-decoding.csv`](knowledge-distillation-in-speech-decoding.csv) (31 slot-filled, 22 pattern match, usual design in 46, 1 read in full)
- Inclusion rule: Speech, word or language decoding studies from any non-acoustic or audio-visual signal (EMG, EEG, ECoG, intracortical, lip video, ultrasound, wearable strain or inertial sensors) that train a student model on teacher outputs or representations (knowledge distillation, teacher-student, self-distillation), found by ledger text or full text; design compared: where the teacher comes from (audio/ASR or cross-modal teacher, an ensemble of teachers, a larger same-modality model) and whether distillation is used for model compression. Boundary: full-text counts are pattern matches and include mentions in related work; acoustic-only ASR distillation is out of scope when read; versions count once.
- Used in: [ASR is all you need: cross-modal distillation for lip reading](../../reviews/asr-is-all-you-need-cross-modal-distillation-for-lip-reading/), [Deformation Flow Based Two-Stream Network for Lip Reading](../../reviews/deformation-flow-based-two-stream-network-for-lip-reading/), [Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers](../../reviews/hearing-lips-improving-lip-reading-by-distilling-speech-recognizers/), [Knowledge Distilled Ensemble Model for sEMG-based Silent Speech Interface](../../reviews/knowledge-distilled-ensemble-model-for-semg-based-silent-speech-interface/), [Learning from the Master: Distilling Cross-modal Advanced Knowledge for Lip Reading](../../reviews/learning-from-the-master-distilling-cross-modal-advanced-knowledge-for-lip-reading/), [Towards Practical Lipreading with Distilled and Efficient Models](../../reviews/towards-practical-lipreading-with-distilled-and-efficient-models/)

## lipreading-contrastive-negative-construction

- Table: [`lipreading-contrastive-negative-construction.csv`](lipreading-contrastive-negative-construction.csv) (31 slot-filled, 33 pattern match, usual design in 4, 4 read in full)
- Inclusion rule: Lip-reading text decoders (word or sentence level, video only at test, including the lip-reading results of audio-visual pre-training methods) whose own training uses a contrastive, triplet or metric-learning objective, classified by how the negatives or targets of that objective are built: audio-visual pairing (the matching audio clip is the positive, other clips the negatives); visual instance discrimination (augmented views or momentum encoders); memory-slot or speaker terms (diversity among stored audio slots, speaker triplets); viseme-label metric learning with positives only; visual-text alignment with negatives from randomly substituted transcript labels; negatives built from viseme-confusable text. Boundary: papers that name contrastive learning only in related work, audio-visual recognizers tested with audio, talking-face and video-to-speech generation, synchronisation or speaker-embedding models without a lip-reading decoder, surveys, perception studies and non-visual decoders are excluded; versions count once. Dated against 2026-03: prior before 2025-09, [concurrent] 2025-09 to 2026-09.
- Used in: [LinProVSR: Linguistics-Knowledge Guided Progressive Disambiguation Network for Visual Speech Recognition](../../reviews/linprovsr-linguistics-knowledge-guided-progressive-disambiguation-network-for-visual-speech-recognition/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Contrastive Learning of Global-Local Video Representations |  |  |
| LipLearner: Customizable Silent Speech Interactions on Mobile Devices | 2023 |  |
| LipLearner: Customizable Silent Speech Interactions on Mobile Devices |  |  |
| Improving the Gap in Visual Speech Recognition Between Normal and Silent Speech Based on Metric Learning |  |  |
| Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading |  |  |
| CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization |  |  |
| Learning Speaker-Invariant Visual Features for Lipreading |  |  |
| SyncLipMAE: Contrastive Masked Pretraining for Audio-Visual Talking-Face Representations | 2025 |  |
| Cascade-Free Mandarin Visual Speech Recognition via Semantic-Guided Cross-Representation Alignment | 2026 |  |
| Cascade-Free Mandarin Visual Speech Recognition via Semantic-Guided Cross-Representation Alignment |  |  |
| Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading | 2023 |  |
| NestLipGNN: A Hierarchical Graph Neural Network Framework with Nested Multi-Granularity Learning for Robust Visual Speech Recognition | 2026 |  |
| ES3: Evolving Self-Supervised Learning of Robust Audio-Visual Speech Representations | 2024 |  |
| ES3: Evolving Self-Supervised Learning of Robust Audio-Visual Speech Representations | 2024 |  |
| LipLearner: Customizable Silent Speech Interactions on Mobile Devices | 2023 |  |
| Improving the Gap in Visual Speech Recognition Between Normal and Silent Speech Based on Metric Learning | 2023 |  |
| Improving the Gap in Visual Speech Recognition Between Normal and Silent Speech Based on Metric Learning |  |  |
| Seeing voices and hearing voices: learning discriminative embeddings using cross-modal self-supervision |  |  |
| Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition |  |  |
| Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading |  |  |
| Multi-Temporal Lip-Audio Memory for Visual Speech Recognition |  |  |

## listened-speech-text-decoder-speech-derived-training-target

- Table: [`listened-speech-text-decoder-speech-derived-training-target.csv`](listened-speech-text-decoder-speech-derived-training-target.csv) (7345 slot-filled, 95 pattern match, usual design in 2, 8 read in full)
- Inclusion rule: Decoders of listened (heard) speech from non-invasive recordings (scalp EEG or MEG) whose output is generated language (a word, character or phoneme sequence, including sentence text) or acoustic speech. Boundary: closed-set classification or retrieval of heard items, envelope-only reconstruction, auditory attention and match-mismatch tasks, reading, production, silent or imagined speech, intracranial and fMRI recordings, datasets without a decoder, re-evaluations without a new decoder, reviews and neurophysiology studies are excluded; versions and further reports of one study are merged by title; works the target cites are screened by the same rule, also without source text; candidates with an empty catalogue year are dated from their first public version. prior = first public before 2023-12; [concurrent] 2023-12 to 2024-12 (target arXiv v1, 3 Jun 2024); [later] after 2024-12.
- Used in: [MAD: Multi-Alignment MEG-to-Text Decoding](../../reviews/mad-multi-alignment-meg-to-text-decoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG | 2020 |  |
| Understanding effect of speech perception in EEG based speech recognition systems | 2020 |  |
| Semantic reconstruction of continuous language from MEG signals | 2023 |  |
| NeuSpeech: Decode Neural signal as Speech |  |  |
| Toward Fully-End-to-End Listened Speech Decoding from EEG Signals | 2024 |  |
| NeuGPT: Unified multi-modal Neural GPT |  |  |
| EEG-to-words/sentences decoding: AugVAE-EEG pipeline with EMG-adapted transformer | 2025 |  |
| SSM2Mel: state space model to reconstruct mel spectrogram from the EEG | 2025 |  |
| Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation |  |  |
| arxiv-2501.04844 |  |  |
| SSM2Mel: State Space Model to Reconstruct Mel Spectrogram from the EEG |  |  |
| Decoding the Multimodal Mind: Generalizable Brain-to-Text Translation via Multimodal Alignment and Adaptive Routing |  |  |
| Unlocking Non-Invasive Brain-to-Text |  |  |
| DMF2Mel: a dynamic multiscale fusion network for EEG-driven mel spectrogram reconstruction | 2025 |  |
| DMF2Mel: A Dynamic Multiscale Fusion Network for EEG-Driven Mel Spectrogram Reconstruction |  |  |
| A Penny for Your Thoughts: Decoding Speech from Inexpensive Brain Signals | 2025 |  |
| MindVoice: Reconstructing Intelligible Speech from Non-invasive Neural Signals with Pretrained Priors | 2026 |  |
| MindVoice: Reconstructing Intelligible Speech from Non-invasive Neural Signals with Pretrained Priors | 2026 |  |
| Beyond Parallel Tracking: Interactive Multi-Feature Fusion Drives Semantic Reconstruction from Non-invasive Brain Recordings |  |  |
| Beyond Parallel Tracking: Interactive Multi-Feature Fusion Drives Semantic Reconstruction from Non-invasive Brain Recordings | 2026 |  |
| Joint Text-Audio Alignment for EEG-to-Text Decoding in Chinese Speech Production and Perception | 2026 |  |
| Contrastive Learning with Variational Regularization for Multi-Session EEG-to-Speech Decoding | 2026 |  |
| Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text | 2026 |  |
| Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text | 2026 |  |
| The Semantic Bottleneck: Leveraging Semantic Representations for Non-Invasive Speech Decoding |  |  |
| Integrating Language Models into Listened and Imagined Speech Decoding from MEG | 2026 |  |
| SENSE: Semantic Neural Speech Synthesis from Brain Dynamics via Spatial Graph Encoding | 2026 |  |
| Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text | 2026 |  |
| Non-Invasive Brain-to-Text BCIs: Phoneme-Level Sentence Reconstruction from MEG | 2026 |  |
| HFFN-ID: A Hierarchical Feature Fusion Network with Bi-Phase Subject ID Modulation for EEG Mel-Spectrogram Reconstruction | 2026 |  |
| Decoding imagined, heard, and spoken speech: classification and regression of EEG using a 14-channel dry-contact mobile headset |  |  |
| Toward Fully-End-to-End Listened Speech Decoding from EEG Signals | 2024 |  |
| Toward Fully-End-to-End Listened Speech Decoding from EEG Signals |  |  |
| Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction | 2024 |  |
| Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction | 2024 |  |
| ConvConcatNet: a deep convolutional neural network to reconstruct mel spectrogram from the EEG | 2024 |  |
| Cross-attention-guided WaveNet for mel spectrogram reconstruction in the ICASSP 2024 auditory EEG challenge | 2024 |  |
| Decoding Listened Speech From Raw EEG Signals Using Subject-Independent Embeddings and Pre-Trained Models | 2026 |  |
| Decoding Listened Speech From Raw EEG Signals Using Subject-Independent Embeddings and Pre-Trained Foundation Models | 2026 |  |

## llm-avsr-ot-text-space-alignment

- Table: [`llm-avsr-ot-text-space-alignment.csv`](llm-avsr-ot-text-space-alignment.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Studies whose main text names audio-visual speech recognition (AVSR), one study per real title, the target and surveys excluded; 347 studies, 295 prior and 52 [concurrent] to 2026-07. Each is labelled by whether training adds an auxiliary loss that aligns audio or visual encoder features with text or language-model token embeddings (by optimal transport, contrastive or distance terms) that is not used at inference. Boundary: a projector that maps features into the LLM input space and is trained only through the recognition loss does not count; CTC or forced alignment to transcripts does not count; audio-visual contrastive or distillation losses without a text side do not count; non-recognition studies are labelled on the same rule. Labels: keyword matches (optimal transport, text-space alignment, linguistic transfer and synonyms) read at the matching passage; studies with no match are labelled negative.
- Used in: [Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition](../../reviews/optimal-transport-based-semantic-alignment-for-llm-based-audio-visual-speech-recognition/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Restoring Speaking Lips from Occlusion for Audio-Visual Speech Recognition | 2024 |  |
| Visual Hallucination Elevates Speech Recognition |  |  |
| Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition | 2023 |  |
| M3AV: A Multimodal, Multigenre, and Multipurpose Audio-Visual Academic Lecture Dataset | 2024 |  |
| VHASR: A Multimodal Speech Recognition System With Vision Hotwords | 2024 |  |
| AudioVSR: Enhancing Video Speech Recognition with Audio Data | 2024 |  |
| MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens | 2025 |  |
| MISP-Meeting: A Real-World Dataset with Multimodal Cues for Long-form Meeting Transcription and Summarization | 2025 |  |
| Robust Audio-Visual Speech Recognition in Noisy Clinical Environments | 2025 |  |
| Recognition of Isolated Words using Zernike and MFCC features for Audio Visual Speech Recognition |  |  |
| Deep Multimodal Learning for Audio-Visual Speech Recognition |  |  |
| Audio Visual Speech Recognition using Deep Recurrent Neural Networks (2016) |  |  |
| Lip Reading Sentences in the Wild | 2017 |  |
| arxiv-1611.06986 |  |  |
| Auxiliary Multimodal LSTM for Audio-visual Speech Recognition and Lipreading (ICASSP 2017) |  |  |
| Deep Multimodal Representation Learning from Temporal Data (CVPRW 2017) |  |  |
| End-to-End Audiovisual Speech Recognition | 2018 |  |
| Resource aware design of a deep convolutional-recurrent neural network for speech recognition through audio-visual sensor fusion |  |  |
| arxiv-1804.11127 |  |  |
| arxiv-1807.07860 |  |  |
| LRS3-TED: a large-scale dataset for visual speech recognition | 2018 |  |
| Deep Audio-Visual Speech Recognition |  |  |
| Audio-Visual Speech Recognition With A Hybrid CTC/Attention Architecture |  |  |
| arxiv-1810.03414 |  |  |
| LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild | 2018 |  |
| Modality Attention for End-to-End Audio-visual Speech Recognition |  |  |
| An Empirical Analysis of Deep Audio-Visual Models for Speech Recognition |  |  |
| Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition |  |  |
| Recurrent Neural Network Transducer for Audio-Visual Speech Recognition |  |  |
| arxiv-1912.08639 |  |  |
| Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset | 2020 |  |
| How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition |  |  |
| Audio-visual Multi-channel Recognition of Overlapped Speech |  |  |
| Should we hard-code the recurrence concept or learn it instead? Exploring the Transformer architecture for Audio-Visual Speech Recognition |  |  |
| Multimodal Integration for Large-Vocabulary Audio-Visual Speech Recognition |  |  |
| AV Taris: Online Audio-Visual Speech Recognition |  |  |
| End-to-End Audio-Visual Speech Recognition with Conformers | 2021 |  |
| Fusing information streams in end-to-end audio-visual speech recognition |  |  |
| Large-vocabulary Audio-visual Speech Recognition in Noisy Environments |  |  |
| Audio-Visual Speech Recognition is Worth 32x32x8 Voxels |  |  |
| Robust Self-Supervised Audio-Visual Speech Recognition |  |  |
| CI-AVSR: A Cantonese Audio-Visual Speech Dataset for In-car Command Recognition |  |  |
| Recent Progress in the CUHK Dysarthric Speech Recognition System |  |  |
| Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video |  |  |
| Learning Contextually Fused Audio-visual Representations for Audio-visual Speech Recognition |  |  |
| Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition |  |  |
| Kaggle Competition: Cantonese Audio-Visual Speech Recognition for In-car Commands |  |  |
| Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition |  |  |
| Predict-and-Update Network: Audio-Visual Speech Recognition Inspired by Human Speech Perception |  |  |
| arxiv-2210.13326 |  |  |
| Streaming Audio-Visual Speech Recognition with Alignment Regularization |  |  |
| VATLM: Visual-Audio-Text Pre-Training with Unified Masked Prediction for Speech Representation Learning |  |  |
| Self-Supervised Audio-Visual Speech Representations Learning by Multimodal Self-Distillation | 2022 |  |
| Leveraging Modality-specific Representations for Audio-visual Speech Recognition via Reinforcement Learning |  |  |
| ReVISE: Self-Supervised Speech Resynthesis with Visual Input for Universal and Generalized Speech Enhancement |  |  |
| OLKAVS: An Open Large-Scale Korean Audio-Visual Speech Dataset |  |  |
| A Multi-Purpose Audio-Visual Corpus for Multi-Modal Persian Speech Recognition: the Arman-AV Dataset |  |  |
| AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations |  |  |
| Conformers are All You Need for Visual Speech Recognition |  |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation |  |  |
| The NPU-ASLP System for Audio-Visual Speech Recognition in MISP 2022 Challenge |  |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring |  |  |
| Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition |  |  |
| Prompting the Hidden Talent of Web-Scale Speech Models for Zero-Shot Task Generalization |  |  |
| MAVD: The First Open Large-Scale Mandarin Audio-Visual Dataset with Depth Information |  |  |
| OpenSR: Open-Modality Speech Recognition via Maintaining Multi-Modality Alignment |  |  |
| Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition |  |  |
| MIR-GAN: Refining Frame-Level Modality-Invariant Representations with Adversarial Network for Audio-Visual Speech Recognition |  |  |
| Leveraging Visemes for Better Visual Speech Representation and Lip Reading |  |  |
| A Unified Framework for Modality-Agnostic Deepfakes Detection |  |  |
| Improving Audio-Visual Speech Recognition by Lip-Subword Correlation Based Visual Pre-training and Cross-Modal Fusion Encoder |  |  |
| AV-CPL: Continuous Pseudo-Labeling for Audio-Visual Speech Recognition |  |  |
| Intuitive Multilingual Audio-Visual Speech Recognition with a Single-Trained Model |  |  |
| Do VSR Models Generalize Beyond LRS3? |  |  |
| Hourglass-AVSR: Down-Up Sampling-based Computational Efficiency Model for Audio-Visual Speech Recognition |  |  |
| On Robustness to Missing Video for Audiovisual Speech Recognition | 2022 |  |
| Self-Supervised Adaptive AV Fusion Module for Pre-Trained ASR Models |  |  |
| MLCA-AVSR: Multi-Layer Cross Attention Fusion based Audio-Visual Speech Recognition |  |  |
| Multichannel AV-wav2vec2: A Framework for Learning Multichannel Multi-Modal Speech Representation |  |  |
| LCB-net: Long-Context Biasing for Audio-Visual Speech Recognition |  |  |
| SlideAVSR: A Dataset of Paper Explanation Videos for Audio-Visual Speech Recognition |  |  |
| Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation |  |  |
| Computation and Parameter Efficient Multi-Modal Fusion Transformer for Cued Speech Recognition |  |  |
| It's Never Too Late: Fusing Acoustic Information into Large Language Models for Automatic Speech Recognition |  |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition |  |  |
| XLAVS-R: Cross-Lingual Audio-Visual Speech Representation Learning for Noise-Robust Speech Perception |  |  |
| Learn2Talk: 3D Talking Face Learns from 2D Talking Face |  |  |
| Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer |  |  |
| ViSpeR: Multilingual Audio-Visual Speech Recognition |  |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation |  |  |
| CNVSRC 2023: The First Chinese Continuous Visual Speech Recognition Challenge |  |  |
| MSRS: Training Multimodal Speech Recognition Models from Scratch with Sparse Mask Optimization |  |  |
| arxiv-2407.01034 | 2024 |  |
| Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition |  |  |
| Tailored Design of Audio-Visual Speech Recognition Models using Branchformers |  |  |
| SynesLM: A Unified Approach for Audio-visual Speech Recognition and Translation via Language Model and Synthetic Data |  |  |
| Human-Inspired Computing for Robust and Efficient Audio-Visual Speech Recognition |  |  |
| DCIM-AVSR: Efficient Audio-Visual Speech Recognition via Dual Conformer Interaction Module |  |  |
| Large Language Models are Strong Audio-Visual Speech Recognition Learners |  |  |
| Robust Audiovisual Speech Recognition Models with Mixture-of-Experts | 2024 |  |
| ALIGNVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition | 2024 |  |
| Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs | 2024 |  |
| Uncovering the Visual Contribution in Audio-Visual Speech Recognition |  |  |
| Enhancing Audiovisual Speech Recognition through Bifocal Preference Optimization | 2024 |  |
| Listening and Seeing Again: Generative Error Correction for Audio-Visual Speech Recognition |  |  |
| mWhisper-Flamingo for Multilingual Audio-Visual Noise-Robust Speech Recognition |  |  |
| Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models |  |  |
| Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models |  |  |
| MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition |  |  |
| NaturalL2S: End-to-End High-quality Multispeaker Lip-to-Speech Synthesis with Differential Digital Signal Processing |  |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations |  |  |
| Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs |  |  |
| MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens |  |  |
| VALLR: Visual ASR Language Model for Lip Reading |  |  |
| Visual-Aware Speech Recognition for Noisy Scenarios |  |  |
| Chinese-LiPS: A Chinese audio-visual speech recognition dataset with Lip-reading and Presentation Slides |  |  |
| Multi-Task Corrupted Prediction for Learning Robust Audio-Visual Speech Representation |  |  |
| CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization |  |  |
| The Multimodal Information Based Speech Processing (MISP) 2025 Challenge: Audio-Visual Diarization and Recognition |  |  |
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach |  |  |
| RESOUND: Speech Reconstruction from Silent Videos via Acoustic-Semantic Decomposed Modeling | 2026 |  |
| RESOUND: Speech Reconstruction from Silent Videos via Acoustic-Semantic Decomposed Modeling | 2025 |  |
| CNVSRC 2024: The Second Chinese Continuous Visual Speech Recognition Challenge |  |  |
| Cocktail-Party Audio-Visual Speech Recognition |  |  |
| ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition |  |  |
| ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition | 2025 |  |
| Real-Time Audio-Visual Speech Enhancement Using Pre-trained Visual Representations |  |  |
| AD-AVSR: Asymmetric Dual-stream Enhancement for Robust Audio-Visual Speech Recognition |  |  |
| Improving Noise Robust Audio-Visual Speech Recognition via Router-Gated Cross-Modal Feature Fusion |  |  |
| Towards Inclusive Communication: A Unified Framework for Generating Spoken Language from Sign, Lip, and Audio |  |  |
| Interpreting the Role of Visemes in Audio-Visual Speech Recognition | 2025 |  |
| Interpreting the Role of Visemes in Audio-Visual Speech Recognition |  |  |
| From Coarse to Fine: Recursive Audio-Visual Semantic Enhancement for Speech Separation |  |  |
| AISHELL6-Whisper: A Chinese Mandarin Audio-visual Whisper Speech Dataset with Speech Recognition Baselines |  |  |
| AISHELL6-whisper: A Chinese Mandarin Audio-visual WHISPER SPEECH Dataset with Speech Recognition Baselines | 2025 |  |
| MoME: Mixture of Matryoshka Experts for Audio-Visual Speech Recognition | 2025 |  |
| Two Heads Are Better Than One: Audio-Visual Speech Error Correction with Dual Hypotheses | 2025 |  |
| Mitigating Attention Sinks and Massive Activations in Audio-Visual Speech Recognition with LLMs | 2025 |  |
| Mitigating Attention Sinks and Massive Activations in Audio-Visual Speech Recognition with LLMs | 2025 |  |
| MoME: Mixture of Matryoshka Experts for Audio-Visual Speech Recognition |  |  |
| arxiv-2510.10069 | 2026 |  |
| SyncLipMAE: Contrastive Masked Pretraining for Audio-Visual Talking-Face Representations | 2025 |  |
| Two Heads Are Better Than One: Audio-Visual Speech Error Correction with Dual Hypotheses |  |  |
| Mitigating Attention Sinks and Massive Activations in Audio-Visual Speech Recognition with LLMs |  |  |
| Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models |  |  |
| Omni-AVSR: Towards Unified Multimodal Speech Recognition with Large Language Models | 2025 |  |
| Omni-AVSR: Towards Unified Multimodal Speech Recognition with Large Language Models |  |  |
| Scalable Frameworks for Real-World Audio-Visual Speech Recognition |  |  |
| Scalable Frameworks for Real-World Audio-Visual Speech Recognition | 2025 |  |
| Purification Before Fusion: Toward Mask-Free Speech Enhancement for Robust Audio-Visual Speech Recognition |  |  |
| OCR-Enhanced Multimodal ASR Can Read While Listening |  |  |
| Cross-Modal Bottleneck Fusion for Noise Robust Audio-Visual Speech Recognition | 2026 |  |
| Cross-Modal Bottleneck Fusion For Noise Robust Audio-Visual Speech Recognition |  |  |
| SLD-L2S: Hierarchical Subspace Latent Diffusion for High-Fidelity Lip to Speech Synthesis | 2026 |  |
| Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition | 2026 |  |
| The USTC-NERCSLIP Systems for the CHiME-9 MCoRec Challenge | 2026 |  |
| Robust LLM-based AVSR with Sparse Modality Alignment and Visual Unit-Guided Refinement | 2026 |  |
| Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning | 2026 |  |
| Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning | 2026 |  |
| Dr. SHAP-AV: Decoding Relative Modality Contributions via Shapley Attribution in Audio-Visual Speech Recognition | 2026 |  |
| When AVSR Meets Video Conferencing: Dataset, Degradation, and the Hidden Mechanism Behind Performance Collapse | 2026 |  |
| The USTC-NERCSLIP Systems for the CHiME-9 MCoRec Challenge |  |  |
| Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement |  |  |
| Bootstrapping Audiovisual Speech Recognition in Zero-AV-Resource Scenarios | 2026 |  |
| Dr. SHAP-AV: Decoding Relative Modality Contributions via Shapley Attribution in Audio-Visual Speech Recognition |  |  |
| HumanOmni-Speaker: Identifying Who said What and When |  |  |
| When AVSR Meets Video Conferencing: Dataset, Degradation, and the Hidden Mechanism Behind Performance Collapse |  |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT | 2026 |  |
| LRS-VoxMM: A benchmark for in-the-wild audio-visual speech recognition | 2026 |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT |  |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT | 2026 |  |
| LRS-VoxMM: A benchmark for in-the-wild audio-visual speech recognition |  |  |
| LRS-VoxMM: A benchmark for in-the-wild audio-visual speech recognition | 2026 |  |
| Delayed Commitment for Representation Readiness in Stage-wise Audio-Visual Learning | 2026 |  |
| Delayed Commitment for Representation Readiness in Stage-wise Audio-Visual Learning |  |  |
| Delayed Perceptual Commitment: Representation Readiness in Stage-wise Audio-Visual Learning | 2026 |  |
| M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders? | 2026 |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| Head-Pose-Aware Visual Speech Recognition with FiLM Modulation | 2026 |  |
| M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition |  |  |
| Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders? |  |  |
| The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders? | 2026 |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR | 2026 |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| VSRo-200: A Romanian Visual Speech Recognition Dataset for Studying Supervision and Multimodal Robustness | 2026 |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition | 2026 |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs | 2026 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| From Speech to Interaction: Analyzing Multimodal Systems in Cocktail-Party Scenarios | 2026 |  |
| From Speech to Interaction: Analyzing Multimodal Systems in Cocktail-Party Scenarios | 2026 |  |
| Whisper-Aware LLM: Self-Supervised Uncertainty Learning for Robust Whispered Speech Recognition | 2026 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition |  |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| Candor-LR: A Dyadic Conversational Dataset for Audio-Visual Speech Recognition | 2026 |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human-Robot Interaction on Edge Hardware | 2026 |  |
| AVSRBench: A Multi-Condition AVSR Benchmark | 2026 |  |
| arxiv-2609.10394 |  |  |
| Candor-LR: A Dyadic Conversational Dataset for Audio-Visual Speech Recognition | 2026 |  |
| Curriculum-Based Noise Adaptation for Phoneme-to-Text Reconstruction in Visual Speech Recognition | 2026 |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human–Robot Interaction on Edge Hardware |  |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human-Robot Interaction on Edge Hardware | 2026 |  |
| Personalized Korean Lipreading as Visual Speech Recognition: Transfer, Census and Adaptation on OLKAVS | 2026 |  |
| Personalized Korean Lipreading as Visual Speech Recognition: Transfer, Census and Adaptation on OLKA VS | 2026 |  |
| Pose Adaptive Dynamic FiLM Modulation for Visual Speech Recognition | 2026 |  |
| Improving Audiovisual Speech Recognition through Synthetic Visual Data Augmentation | 2025 |  |
| Align Then Reason: A Multimodal Lip-Sync Judge for Dubbing | 2026 |  |
| Investigating the role of luminance boundaries in visual and audiovisual speech recognition using line drawn faces | 2001 |  |
| Audio-Visual Efficient Conformer for Robust Speech Recognition | 2023 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition | 2024 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition | 2024 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring | 2023 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring | 2023 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring | 2023 |  |
| Discriminative Multi-Modality Speech Recognition | 2020 |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations | 2025 |  |
| ES3: Evolving Self-Supervised Learning of Robust Audio-Visual Speech Representations | 2024 |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition | 2024 |  |
| ES3: Evolving Self-Supervised Learning of Robust Audio-Visual Speech Representations | 2024 |  |
| When AVSR Meets Video Conferencing: Dataset, Degradation, and the Hidden Mechanism Behind Performance Collapse | 2026 |  |
| An audio-visual corpus for multimodal automatic speech recognition | 2017 |  |
| A Cascade Gray-Stereo Visual Feature Extraction Method For Visual and Audio-Visual Speech Recognition | 2017 |  |
| Lipreading and Audiovisual Speech Recognition across the Adult Lifespan: Implications for Audiovisual Integration | 2016 |  |
| Multi-TPC: A Multimodal Dataset for Three-Party Conversations with Speech, Motion, and Gaze | 2026 |  |
| Speech recognition using an english multimodal corpus with integrated image and depth information | 2024 |  |
| Bluetooth Coupling in Hearing Aids: Effect on Audiovisual Speech Recognition and Quality Rating of Compressed Speech in Older Individuals with Sloping Hearing Loss | 2022 |  |
| Audiovisual Speech Recognition in Adult Cochlear Implant Candidates: Relations with Cognitive-Linguistic Abilities | 2026 |  |
| A Deep Neural Network Model of Audiovisual Speech Recognition Reports the McGurk Effect | 2025 |  |
| Multimodal Corpus Design for Audio-Visual Speech Recognition in Vehicle Cabin | 2021 |  |
| Recurrent Neural Network Transducer for Audio-Visual Speech Recognition | 2019 |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring | 2023 |  |
| Large Language Models are Strong Audio-Visual Speech Recognition Learners | 2025 |  |
| Audio-Visual Speech Recognition with a Hybrid CTC/Attention Architecture | 2018 |  |
| Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition | 2009 |  |
| Robust Audio-Visual Speech Recognition Under Noisy Audio-Video Conditions | 2014 |  |
| Deep Audio-Visual Speech Recognition | 2019 |  |
| Information Theoretic Feature Extraction for Audio-Visual Speech Recognition | 2009 |  |
| On the Soft Fusion of Probability Mass Functions for Multimodal Speech Processing | 2011 |  |
| The Effect of Sound Localization on Auditory-Only and Audiovisual Speech Recognition in a Simulated Multitalker Environment | 2023 |  |
| Deep Learning-Based Audio-Visual Speech Recognition for Bosnian Digits | 2024 |  |
| Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition |  |  |
| MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio-Visual Learning | 2025 |  |
| Integration of Audio video Speech Recognition using LSTM and Feed Forward Convolutional Neural Network | 2021 |  |
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion | 2026 |  |
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion | 2026 |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition | 2026 |  |
| Stream weight optimization of speech and lip image sequence for audio-visual speech recognition |  |  |
| Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition | 2026 |  |
| MTC-AVSR: Compressed-Token-based Audio-Visual Speech Recognition and Translation with Contrastive Language Alignment | 2026 |  |
| The Role of Multisensory Temporal Covariation in Audiovisual Speech Recognition in Noise | 2019 |  |
| Multisensory Integration-Attention Trade-Off in Cochlear-Implanted Deaf Individuals | 2021 |  |
| MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio–Visual Learning | 2025 |  |
| Generative Adversarial Networks (GANs) for Audio-Visual Speech Recognition in Artificial Intelligence IoT | 2023 |  |
| Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition | 2022 |  |
| Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications | 2022 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |
| Future Speech Interfaces with Sensors and Machine Intelligence | 2023 |  |
| Improving Speech Recognition Performance in Noisy Environments by Enhancing Lip Reading Accuracy | 2023 |  |
| Improvement of Acoustic Models Fused with Lip Visual Information for Low-Resource Speech | 2023 |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices | 2023 |  |
| The self-advantage in visual speech processing enhances audiovisual speech recognition in noise | 2015 |  |
| A deep neural network model of audiovisual speech recognition reports the McGurk effect | 2025 |  |
| Audio-Visual Speech Recognition with a Hybrid SVM-HMM System | 2008 |  |
| Multipose Audio-Visual Speech Recognition | 2012 |  |
| Audio-Visual Speech Recognition Incorporating Facial Depth Information Captured by the Kinect | 2012 |  |
| Adaptive Decision Fusion for Audio-Visual Speech Recognition | 2008 |  |
| AV@CAR: A Spanish Multichannel Multimodal Corpus for In-Vehicle Automatic Audio-Visual Speech Recognition | 2004 |  |
| Intermodal Timing Cues for Audio-Visual Speech Recognition | 2004 |  |
| Multimodal Integration in Audio-Visual Speech Recognition: How Far Are We From Human-Level Robustness? | 2024 |  |
| Intermodal timing cues for audio-visual speech recognition | 2004 |  |
| Spanish Lipreading in Realistic Scenarios: the LLEER project | 2022 |  |
| Extending LIP-RTVE: Towards A Large-Scale Audio-Visual Dataset for Continuous Spanish in the Wild | 2024 |  |
| Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition | 2024 |  |
| Extending LIP-RTVE: Towards A Large-Scale Audio-Visual Dataset for Continuous Spanish in the Wild | 2024 |  |
| Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition | 2024 |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations | 2025 |  |
| Multimodal Corpus Design for Audio-Visual Speech Recognition in Vehicle Cabin | 2021 |  |
| KanAVNet: A CNN-BiLSTM-CTC-Based Audio-Visual Speech Recognition System for Kannada to Assist the Hearing Impaired | 2026 |  |
| Missingness-resilient Video-enhanced Multimodal Disfluency Detection | 2024 |  |
| LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition | 2024 |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation | 2024 |  |
| Can Real-Time Lipreading Improve Speech Recognition? A Systematic Exploration Using Human-Robot Interaction Data | 2025 |  |
| MTC-AVSR: Compressed-Token-based Audio-Visual Speech Recognition and Translation with Contrastive Language Alignment | 2026 |  |
| Using Twin-HMM-Based Audio-Visual Speech Enhancement as a Front-End for Robust Audio-Visual Speech Recognition | 2013 |  |
| Using Twin-HMM-Based Audio-Visual Speech Enhancement as a Front-End for Robust Audio-Visual Speech Recognition |  |  |
| Dynamic Stream Weight Estimation in Coupled-HMM-based Audio-visual Speech Recognition using Multimodal Trajectory Models | 2014 |  |
| Dynamic Stream Weight Estimation in Coupled-HMM-based Audio-visual Speech Recognition Using Multilayer Perceptrons |  |  |
| Turbo Decoders for Audio-visual Continuous Speech Recognition | 2017 |  |
| Turbo Decoders for Audio-visual Continuous Speech Recognition | 2017 |  |
| NTCD-TIMIT: A New Database and Baseline for Noise-robust Audio-visual Speech Recognition | 2017 |  |
| NTCD-TIMIT: A New Database and Baseline for Noise-Robust Audio-Visual Speech Recognition |  |  |
| NTCD-TIMIT: A New Database and Baseline for Noise-robust Audio-visual Speech Recognition | 2017 |  |
| Audio visual speech recognition and segmental master slave HMM |  |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation | 2023 |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition | 2026 |  |
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach | 2025 |  |
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach | 2025 |  |
| Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments | 2016 |  |
| Audio-Visual Speech Recognition in MISP2021 Challenge: Dataset Release and Deep Analysis | 2022 |  |
| Audio-Visual Speech Recognition in MISP2021 Challenge: Dataset Release and Deep Analysis |  |  |
| CNVSRC 2023: The First Chinese Continuous Visual Speech Recognition Challenge | 2024 |  |
| Audio-Visual Multilevel Fusion for Speech and Speaker Recognition | 2008 |  |
| Tackling Missing Modalities in Audio-Visual Representation Learning Using Masked Autoencoders | 2024 |  |
| 3D lip-tracking for audio-visual speech recognition in real applications | 2004 |  |
| Development and testing of new combined visual speech parameterization | 2007 |  |
| Evaluation of an Automatically Obtained Shape and Appearance Model For Automatic Audio Visual Speech Recognition |  |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition | 2026 |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition | 2026 |  |
| Fused HMM-Adaptation of Multi-Stream HMMs for Audio-Visual Speech Recognition | 2007 |  |
| Weighting and Normalisation of Synchronous HMMs for Audio-Visual Speech Recognition | 2007 |  |
| Using the multi-stream approach for continuous audio-visual speech recognition: experiments on the M2VTS database | 1998 |  |
| MSRS: Training Multimodal Speech Recognition Models from Scratch with Sparse Mask Optimization | 2024 |  |
| isca-gabbay18_interspeech |  |  |
| AVATAR: Unconstrained Audiovisual Speech Recognition | 2022 |  |
| AVATAR: Unconstrained Audiovisual Speech Recognition | 2022 |  |
| An Audio-Visual Speech Recognition Framework based on Articulatory Features | 2007 |  |
| An audio-visual speech recognition framework based on articulatory features | 2007 |  |
| The Multimodal Information Based Speech Processing (MISP) 2025 Challenge: Audio-Visual Diarization and Recognition | 2025 |  |
| Dynamic Stream Weighting for Turbo-Decoding-Based Audiovisual ASR | 2016 |  |
| LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition | 2024 |  |
| LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition | 2024 |  |
| Lip-Reading from Parametric Lip Contours for Audio-Visual Speech Recognition |  |  |
| Real-time Outer Lip Contour Tracking for HCI Applications | 2005 |  |
| Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system |  |  |
| A hybrid ANN/HMM audio-visual speech recognition system | 2001 |  |
| Comparing Audio- and A-Posteriori-Probability-Based Stream Confidence Measures for Audio-Visual Speech Recognition |  |  |
| DCT-based video features for audio-visual speech recognition |  |  |
| Investigating the role of the Lombard reflex in visual and audiovisual speech recognition | 2010 |  |
| Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition | 2022 |  |
| Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition | 2022 |  |
| Optimizing Latency for Online Video Captioning Using Audio-Visual Transformers | 2021 |  |
| isca-huang05e_interspeech |  |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition | 2009 |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition | 2009 |  |
| isca-huang09b_interspeech |  |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition | 2009 |  |
| Language-Guided Contrastive Audio-Visual Masked Autoencoder with Automatically Generated Audio | 2025 |  |
| DAVIS: Driver’s Audio-Visual Speech Recognition | 2022 |  |
| DAVIS: Driver’s Audio-Visual Speech Recognition |  |  |
| The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders? | 2026 |  |
| Cross database training of audio-visual hidden Markov models for phone recognition | 2015 |  |
| Incorporating visual information for spoken term detection | 2015 |  |
| isca-karpov10 |  |  |
| Viseme-Dependent Weight Optimization for CHMM-Based Audio-Visual Speech Recognition | 2010 |  |
| Viseme-Dependent Weight Optimization for CHMM-Based Audio-Visual Speech Recognition | 2010 |  |
| Audio-Visual Signal Processing in a Multimodal Assisted Living Environment | 2014 |  |
| Speech Estimation in Non-Stationary Noise Environments Using Timing Structures between Mouth Movements and Sound Signals | 2010 |  |
| AVCap: Leveraging Audio-Visual Features as Text Tokens for Captioning | 2024 |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition | 2026 |  |
| isca-kolossa09_avsp |  |  |
| Efficient Manycore CHMM Speech Recognition for Audiovisual and Multistream Data | 2010 |  |
| Efficient Manycore CHMM Speech Recognition for Audiovisual and Multistream Data | 2010 |  |
| Inventory-Based Audio-Visual Speech Enhancement | 2012 |  |
| Effects of Natural Variability in Cross-Modal Temporal Correlations on Audiovisual Speech Recognition Benefit |  |  |
| An Efﬁcient and Noise-Robust Audiovisual Encoder for Audiovisual Speech Recognition | 2023 |  |
| An Efficient and Noise-Robust Audiovisual Encoder for Audiovisual Speech Recognition |  |  |
| Interleaved Audio/Audiovisual Transfer Learning for AV-ASR in Low-Resourced Languages | 2024 |  |
| Efficient Noise-Robust Hybrid Audiovisual Encoder with Joint Distillation and Pruning for Audiovisual Speech Recognition | 2025 |  |
| Efficient Noise-Robust Hybrid Audiovisual Encoder with Joint Distillation and Pruning for Audiovisual Speech Recognition |  |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition | 2026 |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers | 2026 |  |
| Exploiting Visual Features using Bayesian Gated Neural Networks for Disordered Speech Recognition | 2019 |  |
| isca-liu19j_interspeech |  |  |
| Exploiting Cross-Domain Visual Feature Generation for Disordered Speech Recognition | 2020 |  |
| Lip Graph Assisted Audio-Visual Speech Recognition Using Bidirectional Synchronous Fusion | 2020 |  |
| Lip Graph Assisted Audio-Visual Speech Recognition Using Bidirectional Synchronous Fusion |  |  |
| Visual Voice Mail to Text on the iPhone/iPad | 2011 |  |
| An Investigation of HMM Classifier Combination Strategies for Improved Audio-Visual Speech Recognition |  |  |
| A link between cepstral shrinking and the weighted product rule in audio-visual speech recognition |  |  |
| Problems associated with current area-based visual speech feature extraction techniques | 2005 |  |
| A Unified Approach to Multi-Pose Audio-Visual ASR | 2007 |  |
| Pseudo Labels-based Neural Speech Enhancement for the AVSR Task in the MISP-Meeting Challenge | 2025 |  |
| Pseudo Labels-based Neural Speech Enhancement for the AVSR Task in the MISP-Meeting Challenge | 2025 |  |
| Investigating the Lombard Effect Inﬂuence on End-to-End Audio-Visual Speech Recognition | 2019 |  |
| isca-ma19b_interspeech |  |  |
| Streaming Audio-Visual Speech Recognition with Alignment Regularization | 2023 |  |
| Streaming Audio-Visual Speech Recognition with Alignment Regularization | 2023 |  |
| Does elderly speech recognition in noise benefit from spectral and visual cues? | 2014 |  |
| Unified Audio-Visual Modeling for Recognizing Which Face Spoke When and What in Multi-Talker Overlapped Speech | 2025 |  |
| Unified Audio-Visual Modeling for Recognizing Which Face Spoke When and What in Multi-Talker Overlapped Speech and Video | 2025 |  |
| Unified Audio-Visual Modeling to Recognize Which Face Spoke When and What in Scenarios with On- and Off-Screen Participants | 2026 |  |
| Efficient Likelihood Computation in Multi-Stream HMM based Audio-Visual Speech Recognition | 2004 |  |
| Audiovisual speech recognition using multiscale nonlinear image decomposition |  |  |
| Investigating the role of luminance boundaries in visual and audiovisual speech recognition using line drawn faces | 2001 |  |
| Investigating the role of luminance boundaries in visual and audiovisual speech recognition using line drawn faces | 2001 |  |
| Open-Domain Audio-Visual Speech Recognition: A Deep Learning Approach | 2016 |  |
| Open-Domain Audio-Visual Speech Recognition: A Deep Learning Approach |  |  |
| Cross-lingual Data Selection Using Clip-level Acoustic Similarity for Enhancing Low-resource Audiovisual | 2025 |  |
| Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights |  |  |
| PRAV: A Phonetically Rich Audio Visual Corpus | 2017 |  |
| Can Audio-Visual Speech Recognition outperform Acoustically Enhanced Speech Recognition in Automotive Environments? | 2011 |  |
| Can Audio-Visual Speech Recognition outperform Acoustically Enhanced Speech Recognition in Automotive Environment? | 2011 |  |
| Cocktail-Party Audio-Visual Speech Recognition | 2025 |  |
| Cocktail-Party Audio-Visual Speech Recognition | 2025 |  |
| ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition | 2025 |  |
| ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition | 2025 |  |
| Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition | 2015 |  |
| Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition |  |  |
| The NJU-AALAB Systems for the CHiME-9 MCoRec Challenge | 2026 |  |
| Lip segmentation using adaptive color space training | 2008 |  |
| Stream confidence estimation for audio-visual speech recognition |  |  |
| Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans |  |  |
| Audio-Visual Speech Recognition in Challenging Environments |  |  |
| End-to-end audio-visual speech recognition for overlapping speech | 2021 |  |
| End-to-end audio-visual speech recognition for overlapping speech |  |  |
| End-to-end multi-talker audio-visual ASR using an active speaker attention module | 2022 |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation | 2024 |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation | 2024 |  |
| Speaker Adaptive Audio-Visual Fusion for the Open-Vocabulary Section of AVICAR | 2018 |  |
| Speaker Adaptive Audio-Visual Fusion for the Open-Vocabulary Section of AVICAR | 2018 |  |
| Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person | 2022 |  |
| Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video | 2022 |  |
| A New Posterior Based Audio-Visual Integration Method for Robust Speech Recognition | 2005 |  |
| Audio-visual Integration for Robust Speech Recognition Using Maximum Weighted Stream Posteriors | 2007 |  |
| Audio-visual Integration for Robust Speech Recognition Using Maximum Weighted Stream Posteriors | 2007 |  |
| Robust Self-Supervised Audio-Visual Speech Recognition | 2022 |  |
| Robust Self-Supervised Audio-Visual Speech Recognition | 2022 |  |
| Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition | 2026 |  |
| Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition | 2026 |  |
| Should we hard-code the recurrence concept or learn it instead ? Exploring the Transformer architecture for Audio-Visual Speech Recognition | 2020 |  |
| isca-sterpu20_interspeech |  |  |
| Semi-supervised Cross-domain Visual Feature Learning for Audio-Visual Broadcast Speech Transcription | 2018 |  |
| isca-su18b_interspeech |  |  |
| Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement | 2026 |  |
| The SUSTech AILab System Description for CHiME-9 MCoRec Challenge | 2026 |  |
| Audio-Visual Speech Recognition Using Bimodal-Trained Bottleneck Features for a Person with Severe Hearing Loss | 2016 |  |
| Audio-Visual Speech Recognition Using Bimodal-Trained Bottleneck Features for a Person with Severe Hearing Loss |  |  |
| A Robust Audio-visual Speech Recognition Using Audio-visual Voice Activity Detection | 2010 |  |
| A French-Spanish Multimodal Speech Communication Corpus Incorporating Acoustic Data, Facial, Hands and Arms Gestures Information | 2018 |  |
| HMM-based visual speech recognition using intensity and location normalization | 1998 |  |
| INTERPRETED MULTI-STATE LIP MODELS FOR AUDIO-VISUAL SPEECH RECOGNITION | 1997 |  |
| An agent-based framework for auditory-visual speech investigation | 2005 |  |
| Fusion Architectures for Word-based Audiovisual Speech Recognition | 2020 |  |
| Fusion Architectures for Word-based Audiovisual Speech Recognition |  |  |
| MAVD: The First Open Large-Scale Mandarin Audio-Visual Dataset with Depth Information | 2023 |  |
| The role of audio-visual integration in the time course of phonetic encoding in self-supervised | 2025 |  |
| Medium vocabulary continuous audio-visual speech recognition |  |  |
| An Extension 2DPCA based Visual Feature Extraction Method for Audio-Visual Speech Recognition | 2007 |  |
| An Extension 2DPCA based Visual Feature Extraction Method for Audio- Visual Speech Recognition | 2007 |  |
| isca-wu07d_interspeech |  |  |
| Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party | 2021 |  |
| Speech Pattern Discovery using Audio-Visual Fusion and Canonical Correlation Analysis | 2012 |  |
| An Improved End-to-End Audio-Visual Speech Recognition Model | 2023 |  |
| An Improved End-to-End Audio-Visual Speech Recognition Model |  |  |
| Visually-Adaptive Guided Robust Speech Recognition with Parameter-Efficient Adaptation | 2025 |  |
| Visually-Adaptive Guided Robust Speech Recognition with Parameter-Efficient Adaptation | 2025 |  |
| Speech Recognition on TV Series with Video-Guided Post-ASR Correction | 2026 |  |
| AFL-Net: Integrating Audio, Facial, and Lip Modalities with a Two-step Cross-attention for Robust Speaker Recognition | 2024 |  |
| Two-Layered Audio-Visual Integration in Voice Activity Detection and Automatic Speech Recognition | 2010 |  |
| Audio-visual Multi-channel Recognition of Overlapped Speech | 2020 |  |
| Audio-Visual Multi-channel Recognition of Overlapped Speech | 2020 |  |
| isca-zhou21_interspeech |  |  |
| Audio-Visual Wake Word Spotting in MISP2021 Challenge: Dataset Release and Deep Analysis | 2022 |  |
| CI-AVSR: A Cantonese Audio-Visual Speech Dataset for In-car Command Recognition | 2022 |  |
| MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio–Visual Learning | 2025 |  |
| Multi-Angle Lipreading with Angle Classification-Based Feature Extraction and Its Application to Audio-Visual Speech Recognition | 2021 |  |
| Developing a Kazakh Audio-Visual Multimodal Speech Recognition Model Based on Hierarchical and Cross-Modal Attention | 2026 |  |
| Research on Robust Audio-Visual Speech Recognition Algorithms | 2023 |  |
| Attention-Guided Audio-Visual Fusion Model for Noise-Robust Speech Recognition | 2026 |  |
| A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition | 2007 |  |
| Audio-visual speech recognition (JSALT 2000 summer workshop final report) | 2000 |  |
| Estimation of speech acoustics from visual speech features: A comparison of linear and non-linear models | 1999 |  |
| Audio-visual recognition of spectrally reduced speech | 2001 |  |
| AUDIO-VISUAL SENSORFUSION WITH NEURAL ARCHITECTURES | 1999 |  |
| The Role of Multisensory Temporal Covariation in Audiovisual Speech Recognition in Noise | 2019 |  |
| Dynamical predictive coding with reservoir computing performs noise-robust multi-sensory speech recognition | 2024 |  |
| Relationships Between Hearing Status, Cognitive Abilities, and Reliance on Visual and Contextual Cues | 2024 |  |
| A Deep Neural Network Model of Audiovisual Speech Recognition Reports the McGurk Effect | 2025 |  |
| A deep neural network model of audiovisual speech recognition reports the McGurk effect | 2026 |  |
| A deep neural network model of audiovisual speech recognition reports the McGurk effect | 2026 |  |
| Audiovisual Speech Recognition in Adult Cochlear Implant Candidates: Relations with Cognitive-Linguistic Abilities | 2026 |  |
| Audiovisual Speech Recognition in Adult Cochlear Implant Candidates: Relations with Cognitive-Linguistic Abilities | 2026 |  |
| Lipreading and Audiovisual Speech Recognition across the Adult Lifespan | 2017 |  |
| Lipreading and Audiovisual Speech Recognition across the Adult Lifespan: Implications for Audiovisual Integration | 2016 |  |
| Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition | 2022 |  |
| Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications | 2022 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild | 2023 |  |
| Improving Speech Recognition Performance in Noisy Environments by Enhancing Lip Reading Accuracy | 2023 |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices | 2023 |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devic | 2023 |  |
| Audio-visual speech and gesture recognition by sensors of mobile devices | 2023 |  |
| Early evoked brain activity underlies auditory and audiovisual speech recognition deficits in schizophrenia | 2021 |  |
| The Natural Statistics of Audiovisual Speech | 2009 |  |
| Audiovisual Speech Recognition With a Cochlear Implant and Increased Perceptual and Cognitive Demands | 2020 |  |
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion | 2026 |  |

## neural-detector-training-label-timing

- Table: [`neural-detector-training-label-timing.csv`](neural-detector-training-label-timing.csv) (31 slot-filled, 22 pattern match, usual design in 7, 10 read in full)
- Inclusion rule: Same population as M06 neural-speech-event-detection, re-dated to this target (first public 2024-08). Design compared: where the per-frame speech/non-speech training labels get their timing: audio-derived (manual annotation, energy VAD or forced alignment of simultaneously recorded audio); fixed windows after the task cue or by task state; copied or paced from another condition (paired overt or heard trial, visual pacing); learned during training from the neural data. Boundary: decoders of other kinds that align training targets with dynamic time warping (silent EMG, imagined EEG) are recorded as boundary priors, not counted; studies whose label timing is only in supplementary material are unclassified.
- Used in: [Iterative alignment discovery of speech-associated neural activity](../../reviews/iterative-alignment-discovery-of-speech-associated-neural-activity/)

| Paper | Year | Evidence |
| --- | --- | --- |
| The "Sound of Silence" in EEG -- Cognitive voice activity detection |  |  |
| Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data | 2024 |  |
| Imagined Speech State Classification for Robust Brain-Computer Interface |  |  |
| SACM: SEEG-Audio Contrastive Matching for Chinese Speech Decoding |  |  |
| LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale | 2025 |  |
| The 2025 PNPL Competition: Speech Detection and Phoneme Classification in the LibriBrain Dataset | 2025 |  |
| Subject-Independent Imagined Speech Detection via Cross-Subject Generalization and Calibration |  |  |
| MEG-to-MEG Transfer Learning and Cross-Task Speech/Silence Detection with Limited Data | 2026 |  |
| MEBM-Speech: Multi-scale Enhanced BrainMagic for Robust MEG Speech Detection | 2026 |  |
| Characterization of Speech Imagery in Scalp EEG and Comparison with Motor Imagery | 2026 |  |
| Characterization of Speech Imagery in Scalp EEG and Comparison with Motor Imagery | 2026 |  |
| LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale | 2026 |  |
| LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale | 2026 |  |
| LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale | 2026 |  |
| Stable Decoding from a Speech BCI Enables Control for an Individual with ALS without Recalibration for 3 Months | 2023 |  |
| doi-10.1016-j.celrep.2024.114924 |  |  |
| Moving beyond the motor cortex: A brain-wide evaluation of target locations for intracranial speech neuroprostheses | 2024 |  |
| Key considerations in designing a speech brain-computer interface | 2017 |  |
| Protocol to perform offline ECoG brain-to-text decoding for natural tonal sentences | 2025 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| doi-10.1038-s41551-024-01207-5 | 2024 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS | 2024 |  |
| Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects | 2024 |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| Iterative alignment discovery of speech-associated neural activity | 2024 |  |
| Implications of shared motor and perceptual activations on the sensorimotor cortex for neuroprosthetic decoding | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: a pilot study with an ALS participant | 2025 |  |
| Implications of shared motor and perceptual activations on the sensorimotor cortex for neuroprosthetic decoding | 2025 |  |
| The Nested Hierarchy of Overt, Mouthed, and Imagined Speech Activity Evident in Intracranial Recordings | 2022 |  |
| doi-10.1101-2024.03.16.585337 |  |  |
| doi-10.1101-2025.04.09.25325542 |  |  |
| doi-10.1101-2025.04.24.25326368 |  |  |
| doi-10.1109-tnsre.2022.3207624 | 2022 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation | 2026 |  |
| doi-10.21437-interspeech.2024-1289 |  |  |
| Electrocorticographic representations of segmental features in continuous speech | 2015 |  |
| Keyword Spotting Using Human Electrocorticographic Recordings | 2019 |  |
| Distributed cortico-subcortical networks enable robust speech state detection from sparse intracranial recordings | 2026 |  |
| NeuroVAD: Real-Time Voice Activity Detection from Non-Invasive Neuromagnetic Signals | 2020 |  |
| doi-10.5075-epfl-thesis-7740 | 2017 |  |
| Probabilistic Modeling of Neural Data for Analysis and Synthesis of Speech | 2012 |  |
| Using articulated speech EEG signals for imagined speech decoding | 2024 |  |
| Using articulated speech EEG signals for imagined speech decoding |  |  |
| The “Sound of Silence” in EEG — Cognitive voice activity detection |  |  |
| Enhancing Syllabic Recognition via Speech-EEG Phase Analysis and Non-Activity State Modeling | 2025 |  |
| Enhancing Syllabic Recognition via Speech-EEG Phase Analysis and Non-Activity State Modeling | 2025 |  |
| MEGConformer: Conformer-Based MEG Decoder for Robust Speech and Phoneme Classification | 2026 |  |
| Stable Decoding from a Speech BCI Enables Control for an Individual with ALS | 2024 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS | 2024 |  |
| Online speech synthesis using a chronically implanted brain-computer interface | 2024 |  |
| Consistent spectro-spatial features of human ECoG successfully decode naturalistic behavioral states | 2024 |  |
| Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects | 2024 |  |
| Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects | 2024 |  |
| Iterative alignment discovery of speech-associated neural activity | 2024 |  |
| Iterative alignment discovery of speech-associated neural activity | 2023 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: A pilot study with an ALS participant | 2024 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals | 2024 |  |
| A bilingual speech neuroprosthesis driven by cortical articulatory representations | 2024 |  |
| Protocol to perform offline ECoG brain-to-text decoding for natural tonal language | 2024 |  |
| Protocol to perform offline ECoG brain-to-text decoding for natural tonal sentences | 2025 |  |
| Protocol to perform offline ECoG brain-to-text decoding for natural tonal sentences | 2025 |  |
| Implications of shared motor and perceptual activations on the sensorimotor | 2025 |  |
| Implications of shared motor and perceptual activations on the sensorimotor cortex for neuroprosthetic decoding | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: a pilot study with an ALS participant | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: a pilot study with an ALS participant | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: a pilot study with an ALS participant | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Real-time decoding of full-spectrum Chinese using brain-computer interface | 2025 |  |
| Distributed cortico-subcortical networks enable robust speech state detection from sparse intracranial recordings | 2026 |  |
| Distributed cortico-subcortical networks enable robust speech state detection from sparse intracranial recordings | 2026 |  |
| Minimally invasive implantation of scalable high-density cortical microelectrode arrays for multimodal neural decoding and stimulation | 2025 |  |
| Minimally invasive implantation of scalable high-density cortical microelectrode arrays for multimodal neural decoding and stimulation | 2025 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| A Fine-grained Spatiotemporal ECoG Dataset during Speech Perception in Tonal Language | 2026 |  |
| Joint Spatial-Spectral Feature Space Clustering for Speech Activity Detection from ECoG Signals | 2014 |  |
| Electrocorticographic representations of segmental features in continuous speech | 2015 |  |
| Electrocorticographic representations of segmental features in continuous speech | 2015 |  |
| Unsupervised Decoding of Long-Term, Naturalistic Human Neural Recordings | 2016 |  |
| Keyword Spotting Using Human Electrocorticographic Recordings. | 2019 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Real-time decoding of question-and-answer speech dialogue using human | 2019 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| NeuroVAD: Real-Time Voice Activity Detection from Non-Invasive Neuromagnetic Signals | 2020 |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages | 2024 |  |
| Imagined Speech detection with EEG and Deep Learning Models | 2026 |  |

## noninvasive-listened-sentence-text-decoding-target

- Table: [`noninvasive-listened-sentence-text-decoding-target.csv`](noninvasive-listened-sentence-text-decoding-target.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Decoders that output text (word sequences or sentences) from non-invasive recordings (scalp EEG, MEG, fMRI, fNIRS) while participants listen to spoken language, scored as text. Boundary: reading, typing, imagery and other production tasks, visual or video stimuli, intracranial recordings, closed-set word or segment classification reported per item, datasets and competitions without a text decoder, re-evaluations without a new decoder, reviews and neurophysiology are excluded; versions and further reports of one study are merged; works the target cites are screened by the same rule, including one without source text in the collection (BrainECHO). Design compared: the representation through which text is produced. prior = first public before 2026-03; [concurrent] 2026-03 to 2027-03 (target arXiv v1, 9 Sep 2026); [later] after 2027-03.
- Used in: [The Semantic Bottleneck: Leveraging Semantic Representations for Non-Invasive Speech Decoding](../../reviews/the-semantic-bottleneck-leveraging-semantic-representations-for-non-invasive-speech-decoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Semantic reconstruction of continuous language from MEG signals | 2023 |  |
| BrainLLM: Generative Language Decoding from Brain Recordings | 2023 |  |
| NeuSpeech: Decode Neural signal as Speech |  |  |
| MapGuide: A Simple yet Effective Method to Reconstruct Continuous Language from Brain Activities |  |  |
| Open-vocabulary Auditory Neural Decoding Using fMRI-prompted LLM | 2024 |  |
| How Many Bytes Can You Take Out Of Brain-To-Text Decoding? |  |  |
| MAD: Multi-Alignment MEG-to-Text Decoding | 2024 |  |
| NeuGPT: Unified multi-modal Neural GPT |  |  |
| Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation |  |  |
| Decoding the Multimodal Mind: Generalizable Brain-to-Text Translation via Multimodal Alignment and Adaptive Routing |  |  |
| Unlocking Non-Invasive Brain-to-Text |  |  |
| Semantic reconstruction of continuous language from non-invasive brain recordings | 2023 |  |
| BrainECHO: Semantic Brain Signal Decoding through Vector-Quantized Spectrogram Reconstruction for Whisper-Enhanced Text Generation |  |  |
| arxiv-1908.05743-eegasr |  |  |
| arxiv-2001.00501-eegtransformer |  |  |
| arxiv-2006.01261-eegsep |  |  |

## noninvasive-perceived-word-training-target

- Table: [`noninvasive-perceived-word-training-target.csv`](noninvasive-perceived-word-training-target.csv) (31 slot-filled, 503 pattern match, usual design in 11, 4 read in full)
- Inclusion rule: Decoders of words, speech segments or sentences from scalp EEG or MEG recorded while participants perceive language (listening to or reading words, sentences or stories), any decoder type. Boundary: a study that also decodes imagined or spoken items counts when it decodes a perception condition; excluded are production-only tasks (imagined, covert, mimed, spoken, typed), reviews, datasets without a decoder, neurophysiology or clinical studies without a language decoder, acoustic or envelope reconstruction, attention decoding, sub-word units only (phonemes, vowels, letters), selection spellers and other signals (fMRI, fNIRS, intracranial). Versions and further reports of one study are merged. Novelty checks use a whole-wiki full-text scan across all signals. prior = first public before 2024-06; [concurrent] 2024-06 to 2025-06 (target first public 2024-12, arXiv:2412.17829); [later] after 2025-06.
- Used in: [HDND: Hierarchical Dynamic Neural Decoding for Multilingual Word/Character Retrieval from Non-Invasive Brain Recordings](../../reviews/hdnd-hierarchical-dynamic-neural-decoding-for-multilingual-word-character-retrieval-from-non-invasive-brain-recordings/), [Margin-Regularized Structured Semantic Alignment for Brain-Language Correspondence](../../reviews/margin-regularized-structured-semantic-alignment-for-brain-language-correspondence/), [Towards decoding individual words from non-invasive brain recordings](../../reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Understanding effect of speech perception in EEG based speech recognition systems | 2020 |  |
| A comparison of oscillatory characteristics in covert speech and speech perception tasks | 2020 |  |
| Voice of Your Brain: Cognitive Representations of Imagined Speech, Overt Speech, and Speech Perception Based on EEG |  |  |
| Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification |  |  |
| Decoding speech perception from non-invasive brain recordings | 2023 |  |
| Semantic reconstruction of continuous language from MEG signals | 2023 |  |
| SI-SD: Sleep Interpreter through awake-guided cross-subject Semantic Decoding | 2023 |  |
| Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding |  |  |
| NeuSpeech: Decode Neural signal as Speech |  |  |
| EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer |  |  |
| MAD: Multi-Alignment MEG-to-Text Decoding | 2024 |  |
| Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data | 2024 |  |
| NeuGPT: Unified multi-modal Neural GPT |  |  |
| Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation |  |  |
| On Creating A Brain-To-Text Decoder |  |  |
| Bridging Brain Signals and Language: A Deep Learning Approach to EEG-to-Text Decoding |  |  |
| Unlocking Non-Invasive Brain-to-Text |  |  |
| EEG2TEXT-CN: An Exploratory Study of Open-Vocabulary Chinese Text-EEG Alignment via Large Language Model and Contrastive Learning on ChineseEEG |  |  |
| Speech recognition from MEG data using covariance filters | 2023 |  |
| Shared and modality-specific brain regions that mediate auditory and visual word comprehension | 2020 |  |
| Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model | 2021 |  |
| Enhancing the EEG Speech Match Mismatch Tasks With Word Boundaries | 2023 |  |
| Decoding the temporal dynamics of spoken word and nonword processing from EEG | 2022 |  |
| Decoding Semantics from Dynamic Brain Activation Patterns: From Trials to Task in EEG | 2024 |  |
| Evaluating EEG-to-text models through noise-based performance analysis | 2025 |  |
| Invariance between subjects of brain wave representations of language | 1999 |  |
| Brain wave recognition of words | 1997 |  |
| EEG decoding of spoken words in bilingual listeners | 2015 |  |
| How are visual words represented? Insights from EEG-based visual word decoding, feature derivation and image reconstruction | 2019 |  |
| arxiv-1908.05743-eegasr |  |  |
| arxiv-2412.06695 |  |  |
| Understanding effect of speech perception in EEG based speech recognition systems | 2020 |  |
| A comparison of oscillatory characteristics in covert speech and speech perception tasks | 2020 |  |
| Voice of Your Brain: Cognitive Representations of Imagined Speech, Overt Speech, and Speech Perception Based on EEG |  |  |
| Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification |  |  |
| Decoding speech perception from non-invasive brain recordings | 2023 |  |
| Semantic reconstruction of continuous language from MEG signals | 2023 |  |
| SI-SD: Sleep Interpreter through awake-guided cross-subject Semantic Decoding | 2023 |  |
| Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding |  |  |
| NeuSpeech: Decode Neural signal as Speech |  |  |
| EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer |  |  |
| MAD: Multi-Alignment MEG-to-Text Decoding | 2024 |  |
| Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data | 2024 |  |
| NeuGPT: Unified multi-modal Neural GPT |  |  |
| Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation |  |  |
| On Creating A Brain-To-Text Decoder |  |  |
| Bridging Brain Signals and Language: A Deep Learning Approach to EEG-to-Text Decoding |  |  |
| Unlocking Non-Invasive Brain-to-Text |  |  |
| EEG2TEXT-CN: An Exploratory Study of Open-Vocabulary Chinese Text-EEG Alignment via Large Language Model and Contrastive Learning on ChineseEEG |  |  |
| Speech recognition from MEG data using covariance filters | 2023 |  |
| Shared and modality-specific brain regions that mediate auditory and visual word comprehension | 2020 |  |
| Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model | 2021 |  |
| Enhancing the EEG Speech Match Mismatch Tasks With Word Boundaries | 2023 |  |
| Decoding the temporal dynamics of spoken word and nonword processing from EEG | 2022 |  |
| Decoding Semantics from Dynamic Brain Activation Patterns: From Trials to Task in EEG | 2024 |  |
| Evaluating EEG-to-text models through noise-based performance analysis | 2025 |  |
| Invariance between subjects of brain wave representations of language | 1999 |  |
| Brain wave recognition of words | 1997 |  |
| EEG decoding of spoken words in bilingual listeners | 2015 |  |
| How are visual words represented? Insights from EEG-based visual word decoding, feature derivation and image reconstruction | 2019 |  |
| arxiv-1908.05743-eegasr |  |  |
| arxiv-2412.06695 |  |  |
| Understanding effect of speech perception in EEG based speech recognition systems | 2020 |  |
| A comparison of oscillatory characteristics in covert speech and speech perception tasks | 2020 |  |
| Voice of Your Brain: Cognitive Representations of Imagined Speech, Overt Speech, and Speech Perception Based on EEG |  |  |
| Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification |  |  |
| Decoding speech perception from non-invasive brain recordings | 2023 |  |
| Semantic reconstruction of continuous language from MEG signals | 2023 |  |
| SI-SD: Sleep Interpreter through awake-guided cross-subject Semantic Decoding | 2023 |  |
| Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding |  |  |
| NeuSpeech: Decode Neural signal as Speech |  |  |
| EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer |  |  |
| MAD: Multi-Alignment MEG-to-Text Decoding | 2024 |  |
| Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data | 2024 |  |
| NeuGPT: Unified multi-modal Neural GPT |  |  |
| Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation |  |  |
| On Creating A Brain-To-Text Decoder |  |  |
| Bridging Brain Signals and Language: A Deep Learning Approach to EEG-to-Text Decoding |  |  |
| Unlocking Non-Invasive Brain-to-Text |  |  |
| EEG2TEXT-CN: An Exploratory Study of Open-Vocabulary Chinese Text-EEG Alignment via Large Language Model and Contrastive Learning on ChineseEEG |  |  |
| Speech recognition from MEG data using covariance filters | 2023 |  |
| Shared and modality-specific brain regions that mediate auditory and visual word comprehension | 2020 |  |
| Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model | 2021 |  |
| Enhancing the EEG Speech Match Mismatch Tasks With Word Boundaries | 2023 |  |
| Decoding the temporal dynamics of spoken word and nonword processing from EEG | 2022 |  |
| Decoding Semantics from Dynamic Brain Activation Patterns: From Trials to Task in EEG | 2024 |  |
| Evaluating EEG-to-text models through noise-based performance analysis | 2025 |  |
| Invariance between subjects of brain wave representations of language | 1999 |  |
| Brain wave recognition of words | 1997 |  |
| EEG decoding of spoken words in bilingual listeners | 2015 |  |
| How are visual words represented? Insights from EEG-based visual word decoding, feature derivation and image reconstruction | 2019 |  |
| arxiv-1908.05743-eegasr |  |  |
| arxiv-2412.06695 |  |  |

## paired-channel-training-data-for-unvoiced-or-body-conducted-recognition

- Table: [`paired-channel-training-data-for-unvoiced-or-body-conducted-recognition.csv`](paired-channel-training-data-for-unvoiced-or-body-conducted-recognition.csv) (31 slot-filled, 155 pattern match, usual design in 3, 5 read in full)
- Inclusion rule: Recognizers of whispered, murmured or body-conducted speech that train or adapt an acoustic model (the population of the M03 table normal-speech-model-transfer-to-unvoiced-or-body-conducted-input), plus conducted-sensor recognizers that feed a recognizer through a feature mapping learned from paired channels; design compared is the training-only supervision: transcribed target-mode utterances only, or simultaneously recorded air and conducted channels used to learn a channel mapping or to simulate target-channel training data. Boundary: a test-time mapping that needs both microphones counts as paired-channel data but not as simulated training data; conversion without a recognizer and reviews are excluded; versions of one study count once.
- Used in: [Adaptation for Soft Whisper Recognition Using a Throat Microphone](../../reviews/adaptation-for-soft-whisper-recognition-using-a-throat-microphone/)

## romanized-and-automatic-label-supervision-multilingual-avsr

- Table: [`romanized-and-automatic-label-supervision-multilingual-avsr.csv`](romanized-and-automatic-label-supervision-multilingual-avsr.csv) (31 slot-filled, 95 pattern match, usual design in 23, 2 read in full)
- Inclusion rule: Setting: VSR and AVSR decoders with text output that share or transfer a model across two or more languages (one model over several languages, a model pretrained or initialised in one language and used in another, or a design for user-chosen languages); separate models trained per benchmark in two languages (e.g., LRW and LRW-1000; SyncVSR, first public as arXiv:2406.12233, prior) are excluded because they test no cross-language step. Translation-only, speech-output and language-label-output systems (VSP-LLM, Whisper-Flamingo, AV2AV, Afouras 2020), reviews, perception and neural studies, datasets without a decoder, cued speech and non-lip sensors are excluded. Sources: the 95 unique studies matching the multilingual lip-reading search terms, the published multilingual lip-reading and output-language tables, and whole-collection term searches; versions merged by real title; one experiment reported twice counts once. Dated against 2025-03: prior before 2024-09 (24 included), [concurrent] 2024-09 to 2025-09 (5 included), [later] after 2025-09 (1 included); 142 excluded, 0 unclassified. Each prior is classified by the source of its target-language training transcripts: human native-script transcripts, automatic transcripts of language-identified unlabelled video, synthetic data, or romanized targets. The romanization terms of the M06 search cover this topic.
- Used in: [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../../reviews/a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/), [Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer](../../reviews/multilingual-audio-visual-speech-recognition-with-hybrid-ctc-rnn-t-fast-conformer/), [Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations](../../reviews/zero-avsr-zero-shot-audio-visual-speech-recognition-with-llms-by-learning-language-agnostic-speech-r/)

| Paper | Year | Evidence |
| --- | --- | --- |
| AudioVSR: Enhancing Video Speech Recognition with Audio Data | 2024 |  |
| Harnessing GANs for Zero-shot Learning of New Classes in Visual Speech Recognition |  |  |
| Synchronous Bidirectional Learning for Multilingual Lip Reading |  |  |
| LRWR: Large-Scale Benchmark for Lip Reading in Russian language |  |  |
| Visual Speech Recognition for Multiple Languages in the Wild |  |  |
| A Multimodal German Dataset for Automatic Lip Reading Systems and Transfer Learning |  |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation |  |  |
| Learning Cross-Lingual Visual Speech Representations | 2023 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge |  |  |
| Visual Speech Recognition for Languages with Limited Labeled Data using Automatic Labels from Whisper |  |  |
| End-to-End Lip Reading in Romanian with Cross-Lingual Domain Adaptation and Lateral Inhibition | 2023 |  |
| End-to-End Lip Reading in Romanian with Cross-Lingual Domain Adaptation and Lateral Inhibition |  |  |
| Intuitive Multilingual Audio-Visual Speech Recognition with a Single-Trained Model |  |  |
| Speaker-Adapted End-to-End Visual Speech Recognition for Continuous Spanish |  |  |
| Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation |  |  |
| XLAVS-R: Cross-Lingual Audio-Visual Speech Representation Learning for Noise-Robust Speech Perception |  |  |
| Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer |  |  |
| ViSpeR: Multilingual Audio-Visual Speech Recognition |  |  |
| Tailored Design of Audio-Visual Speech Recognition Models using Branchformers |  |  |
| mWhisper-Flamingo for Multilingual Audio-Visual Noise-Robust Speech Recognition |  |  |
| MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition |  |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| Visual Speech Recognition for Multiple Languages in the Wild | 2022 |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge | 2023 |  |
| LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading | 2022 |  |
| LipLearner: Customizable Silent Speech Interactions on Mobile Devices | 2023 |  |
| Visual Speech Recognition for Multiple Languages in the Wild | 2022 |  |
| Cross-Lingual Compositional Learning for Code-Switched Lip Reading | 2026 |  |
| doi-10.3390-app13116521 | 2023 |  |
| Speaker-Adapted End-to-End Visual Speech Recognition for Continuous Spanish | 2022 |  |
| Interleaved Audio/Audiovisual Transfer Learning for AV-ASR in Low-Resourced Languages | 2024 |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation | 2023 |  |
| Cross-Lingual Compositional Learning for Code-Switched Lip Reading | 2026 |  |
| Cross-Lingual Compositional Learning for Code-Switched Lip Reading | 2026 |  |
| Interleaved Audio/Audiovisual Transfer Learning for AV-ASR in Low-Resourced Languages | 2024 |  |
| Interleaved Audio/Audiovisual Transfer Learning for AV-ASR in Low-Resourced Languages | 2024 |  |
| Speech Recognition Models are Strong Lip-readers |  |  |
| A Multimodal German Dataset for Automatic Lip Reading Systems and Transfer Learning | 2022 |  |
| Perception Point: Identifying Critical Learning Periods in Speech for Bilingual Networks |  |  |
| Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction | 2022 |  |
| Improvement of Acoustic Models Fused with Lip Visual Information for Low-Resource Speech | 2023 |  |
| Kaggle Competition: Cantonese Audio-Visual Speech Recognition for In-car Commands |  |  |
| Speech Recognition Models are Strong Lip-readers | 2024 |  |
| LipLearner: Customizable Silent Speech Interactions on Mobile Devices | 2023 |  |
| LipLearner: Customizable Silent Speech Interactions on Mobile Devices |  |  |

## semantic-embedding-alignment-in-neural-speech-synthesis

- Table: [`semantic-embedding-alignment-in-neural-speech-synthesis.csv`](semantic-embedding-alignment-in-neural-speech-synthesis.csv) (31 slot-filled, 116 pattern match, usual design in 19, 4 read in full)
- Inclusion rule: Neural-network decoders that regress a continuous acoustic feature of heard speech (speech envelope, mel spectrogram, MFCC or waveform) from scalp EEG recorded while people listen to speech (the population of the M06 topic table eeg-acoustic-feature-regression-backbone, with its include and exclude decisions). Design compared: whether training aligns the EEG latent with a pretrained text or semantic embedding (CLIP, SBERT, CLAP text, word or sentence embeddings) by a contrastive or similarity loss. Boundary: contrastive alignment with the speech audio or envelope is a different design; text-output decoders and brain-to-image work are outside the population and are named only as context; versions merged by title.
- Used in: [SENSE: Semantic Neural Speech Synthesis from Brain Dynamics via Spatial Graph Encoding](../../reviews/sense-semantic-neural-speech-synthesis-from-brain-dynamics-via-spatial-graph-encoding/)

| Paper | Year | Evidence |
| --- | --- | --- |
| State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG | 2020 |  |
| Toward Fully-End-to-End Listened Speech Decoding from EEG Signals | 2024 |  |
| SSM2Mel: state space model to reconstruct mel spectrogram from the EEG | 2025 |  |
| Subject Disentanglement Neural Network for Speech Envelope Reconstruction from EEG | 2025 |  |
| SSM2Mel: State Space Model to Reconstruct Mel Spectrogram from the EEG |  |  |
| DMF2Mel: a dynamic multiscale fusion network for EEG-driven mel spectrogram reconstruction | 2025 |  |
| DMF2Mel: A Dynamic Multiscale Fusion Network for EEG-Driven Mel Spectrogram Reconstruction |  |  |
| DECAF: Dynamic Envelope Context-Aware Fusion for Speech-Envelope Reconstruction from EEG | 2026 |  |
| NEUROTOKEN: Joint Source and Directional AAD with Envelope Decoding via Conditional Flow Matching | 2026 |  |
| Decoding speech information from EEG data with 4-, 7- and 11-month-old infants: Using convolutional neural network, mutual information-based and backward linear models | 2023 |  |
| Decoding of the speech envelope from EEG using the VLAAI deep neural network | 2023 |  |
| ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals | 2024 |  |
| Decoding speech information from EEG data with 4-, 7- and 11-month-old infants: Using convolutional neural network, mutual information-based and backward linear models | 2022 |  |
| HFFN-ID: A Hierarchical Feature Fusion Network with Bi-Phase Subject ID Modulation for EEG Mel-Spectrogram Reconstruction | 2026 |  |
| Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction | 2024 |  |
| EEG-based Short-time Auditory Attention Detection using Multi-task Deep Learning | 2020 |  |
| ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals | 2024 |  |
| Contrastive representation learning with transformers for robust auditory EEG decoding | 2025 |  |
| Decoding Listened Speech From Raw EEG Signals Using Subject-Independent Embeddings and Pre-Trained Models | 2026 |  |
| Decoding Listened Speech From Raw EEG Signals Using Subject-Independent Embeddings and Pre-Trained Foundation Models | 2026 |  |
| LE25 |  |  |
| MindVoice: Reconstructing Intelligible Speech from Non-invasive Neural Signals with Pretrained Priors |  |  |
| MindVoice: Reconstructing Intelligible Speech from Non-invasive Neural Signals with Pretrained Priors |  |  |
| SENSE: Semantic Neural Speech Synthesis from Brain Dynamics via Spatial Graph Encoding |  |  |
| NEUROTOKEN: Joint Source and Directional AAD with Envelope Decoding via Conditional Flow Matching | 2026 |  |
| Comparison of Two-Talker Attention Decoding from EEG with Nonlinear Neural Networks and Linear Methods | 2019 |  |
| Toward Fully-End-to-End Listened Speech Decoding from EEG Signals |  |  |
| Toward Fully-End-to-End Listened Speech Decoding from EEG Signals |  |  |
| Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction |  |  |
| HappyQuokka System for ICASSP 2023 Auditory EEG Challenge | 2023 |  |
| ConvConcatNet: a deep convolutional neural network to reconstruct mel spectrogram from the EEG | 2024 |  |
| Machine learning for decoding listeners attention from EEG evoked by continuous speech | 2017 |  |
| Cross-Attention-Guided WaveNet for Mel Spectrogram Reconstruction in the ICASSP 2024 Auditory EEG Challenge | 2024 |  |
| Robust decoding of the speech envelope from EEG recordings through deep neural networks | 2022 |  |
| Decoding auditory EEG responses using an adapted WaveNet | 2023 |  |
| ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG | 2024 |  |
| Comparison of Two-Talker Attention Decoding from EEG with Nonlinear Neural Networks and Linear Methods. |  |  |
| Decoding of the speech envelope from EEG using the VLAAI deep neural network | 2022 |  |

## sentence-level-neural-voice-synthesis-supervision

- Table: [`sentence-level-neural-voice-synthesis-supervision.csv`](sentence-level-neural-voice-synthesis-supervision.csv) (31 slot-filled, 136 pattern match, usual design in 3, 5 read in full)
- Inclusion rule: Decoders that synthesize speech acoustics (vocoder features, spectrograms, speech units or waveforms) from intracranial recordings (ECoG, sEEG, intracortical arrays) made while the person produces sentences (overt, mimed or attempted speech), and score the synthesized audio by word error rate from transcription (naive listeners or ASR). Boundary: heard-speech reconstruction, isolated words or sounds, text decoding read out by TTS, correlation- or MCD-only evaluations, reviews and tools are excluded; versions of one study are merged by real title and counted once; prior = first public before 2026-01, [concurrent] = 2026-01 to 2027-01.
- Used in: [Brain2voice 2.0: High-performance voice synthesis brain-computer interface](../../reviews/brain2voice-2-0-high-performance-voice-synthesis-brain-computer-interface/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding | 2026 |  |
| Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding | 2026 |  |
| Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding | 2026 |  |
| Speech synthesis from neural decoding of spoken sentences |  |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| An instantaneous voice-synthesis neuroprosthesis |  |  |
| An instantaneous voice synthesis neuroprosthesis | 2024 |  |
| Brain2voice 2.0: High-performance voice synthesis brain-computer interface | 2026 |  |
| Diffusion Latent Representations for Neural Decoding | 2026 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| An instantaneous voice synthesis neuroprosthesis | 2024 |  |
| An instantaneous voice-synthesis neuroprosthesis | 2025 |  |
| An instantaneous voice synthesis neuroprosthesis | 2025 |  |
| Speech synthesis from neural decoding of spoken sentences | 2019 |  |

## silent-articulation-text-label-supervision

- Table: [`silent-articulation-text-label-supervision.csv`](silent-articulation-text-label-supervision.csv) (31 slot-filled, 195 pattern match, usual design in 46, 3 read in full)
- Inclusion rule: Decoders that map silently articulated (mouthed, subvocal) non-acoustic signals to phoneme, word or sentence sequences, classified by the training-only target: text or phoneme labels of the silent utterance alone (HMM or CTC), or targets transferred from a parallel vocalized recording by time alignment (DTW). Any signal qualifies. Boundary: isolated-word closed-set classifiers, train-on-vocalized/test-on-silent studies without silent training data, imagined speech, and synthesis-only studies are outside the design comparison; pattern-match counts are upper bounds; versions count once.
- Used in: [Non-invasive electromyographic speech neuroprosthesis: a geometric perspective](../../reviews/non-invasive-electromyographic-speech-neuroprosthesis-a-geometric-perspective/)

## silent-target-transfer

- Table: [`silent-target-transfer.csv`](silent-target-transfer.csv) (31 slot-filled, 52 pattern match, usual design in 15, 4 read in full)
- Inclusion rule: Include studies that train a decoder or synthesizer on silently articulated (mimed, mouthed) non-acoustic signals using acoustic or label targets transferred from a separate vocalized recording of the same utterance by time alignment (DTW, forced alignment or a learned alignment). Any signal qualifies. Boundary: exclude studies that train only on vocalized data and test on silent data (M04 overt-to-silent transfer), alignment used only to score outputs, whisper or NAM acoustic conversion, and imagined speech; count versions once.
- Used in: [Comparison of sEMG Encoding Accuracy Across Speech Modes Using Articulatory and Phoneme Features](../../reviews/comparison-of-semg-encoding-accuracy-across-speech-modes-using-articulatory-and-phoneme-features/), [Digital Voicing of Silent Speech](../../reviews/digital-voicing-of-silent-speech/), [Impact of Different Speaking Modes on EMG-based Speech Recognition](../../reviews/impact-of-different-speaking-modes-on-emg-based-speech-recognition/), [Multi-view Temporal Alignment for Non-parallel Articulatory-to-Acoustic Speech Synthesis](../../reviews/multi-view-temporal-alignment-for-non-parallel-articulatory-to-acoustic-speech-synthesis/), [Reconstructing Unseen Sentences from Speech-related Biosignals for Open-vocabulary Neural Communication](../../reviews/reconstructing-unseen-sentences-from-speech-related-biosignals-for-open-vocabulary-neural-commun/), [Speech Reconstruction from Silent Tongue and Lip Articulation By Pseudo Target Generation and Domain Adversarial Training](../../reviews/speech-reconstruction-from-silent-tongue-and-lip-articulation-by-pseudo-target-generation-and-domain-adversarial-training/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Digital Voicing of Silent Speech |  |  |
| Speech Reconstruction from Silent Tongue and Lip Articulation By Pseudo Target Generation and Domain Adversarial Training |  |  |
| A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition |  |  |
| Diff-ETS: Learning a Diffusion Probabilistic Model for Electromyography-to-Speech Conversion |  |  |
| From Silent Signals to Natural Language: A Dual-Stage Transformer-LLM Approach |  |  |
| From Silent Signals to Natural Language: A Dual-Stage Transformer-LLM Approach | 2025 |  |
| Speaking Without Sound: Multi-speaker Silent Speech Voicing with Facial Inputs Only | 2025 |  |
| EMG-to-Speech: Direct Generation of Speech from Facial Electromyographic Signals | 2017 |  |
| Digital Voicing of Silent Speech |  |  |
| Adaptive Phone-Wise Weighted Loss for Silent Speech Restoration in Continuous Spanish | 2026 |  |
| TAP-ETS: Time Aligned Phoneme Guiding for EMG-to-Speech Synthesis | 2026 |  |
| GETS: Guiding EMG-to-Speech Synthesis via Silent Speech Recognition | 2026 |  |
| Enhancing EMG-to-Speech via Silent-Voiced Representation Alignment | 2026 |  |
| Emergence of Phonetic Representations in EMG-based Silent Speech Interfaces | 2026 |  |
| isca-wand09_interspeech | 2009 |  |
| Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language | 2022 |  |
| An Improved Model for Voicing Silent Speech | 2021 |  |
| isca-wand09_interspeech |  |  |
| Reconstructing Unseen Sentences from Speech-related Biosignals for Open-vocabulary Neural Communication | 2025 | Sec. III-A; Sec. III-B |

## speech-latent-target

- Table: [`speech-latent-target.csv`](speech-latent-target.csv) (31 slot-filled, 40 pattern match, usual design in 10, 4 read in full)
- Inclusion rule: Include studies that synthesize speech from a non-acoustic signal (articulography, ultrasound, video, EMG, neural recordings) and supervise the signal encoder during training with paired speech, either by direct spectral regression or by matching the latent of a speech encoder or autoencoder that is not used at test time. Boundary: exclude acoustic-input conversion, recognition-only studies and self-generated targets; count versions of one study once; the design of interest is the speech-latent (autoencoder bottleneck or deep feature) target.
- Used in: [A neural speech decoding framework leveraging deep learning and speech synthesis](../../reviews/a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/), [BrainTalker: Low-Resource Brain-to-Speech Synthesis with Transfer Learning using Wav2Vec 2.0](../../reviews/braintalker-low-resource-brain-to-speech-synthesis-with-transfer-learning-using-wav2vec-2-0/), [EMA2S: An End-to-End Multimodal Articulatory-to-Speech System](../../reviews/ema2s-an-end-to-end-multimodal-articulatory-to-speech-system/), [Lip-to-Speech Synthesis for Arbitrary Speakers in the Wild](../../reviews/lip-to-speech-synthesis-for-arbitrary-speakers-in-the-wild/), [Lip2AudSpec: Speech Reconstruction from Silent Lip Movements Video](../../reviews/lip2audspec-speech-reconstruction-from-silent-lip-movements-video/), [Video-Driven Speech Reconstruction using Generative Adversarial Networks](../../reviews/video-driven-speech-reconstruction-using-generative-adversarial-networks/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Lip-to-Speech Synthesis for Arbitrary Speakers in the Wild | 2022 | Sec. 3.2.2-3.2.5 |

## ssl-speech-unit-target

- Table: [`ssl-speech-unit-target.csv`](ssl-speech-unit-target.csv) (31 slot-filled, 54 pattern match, usual design in 11, 2 read in full)
- Inclusion rule: Include studies that synthesize speech from a non-acoustic speech signal and train the signal encoder to predict self-supervised speech representations (HuBERT units, soft units, ContentVec, wav2vec features) derived from paired or aligned audio, instead of or besides spectral targets. Boundary: exclude recognition-only studies, targets the model generates itself, and acoustic-input conversion; count versions once.
- Used in: [Intelligible Lip-to-Speech Synthesis with Speech Units](../../reviews/intelligible-lip-to-speech-synthesis-with-speech-units/), [Let There Be Sound: Reconstructing High Quality Speech from Silent Videos](../../reviews/let-there-be-sound-reconstructing-high-quality-speech-from-silent-videos/), [LTA-L2S: Lexical Tone-Aware Lip-to-Speech Synthesis for Mandarin with Cross-Lingual Transfer Learning](../../reviews/lta-l2s-lexical-tone-aware-lip-to-speech-synthesis-for-mandarin-with-cross-lingual-transfer-lear/), [RobustL2S: Speaker-Specific Lip-to-Speech Synthesis exploiting Self-Supervised Representations](../../reviews/robustl2s-speaker-specific-lip-to-speech-synthesis-exploiting-self-supervised-representations/), [Speaking Without Sound: Multi-speaker Silent Speech Voicing with Facial Inputs Only](../../reviews/speaking-without-sound-multi-speaker-silent-speech-voicing-with-facial-inputs-only/), [VCVTS: Multi-Speaker Video-to-Speech Synthesis via Cross-Modal Knowledge Transfer from Voice Conversion](../../reviews/vcvts-multi-speaker-video-to-speech-synthesis-via-cross-modal-knowledge-transfer-from-voice-conversion/)

## subtitle-aligned-word-labels-for-lip-reading

- Table: [`subtitle-aligned-word-labels-for-lip-reading.csv`](subtitle-aligned-word-labels-for-lip-reading.csv) (31 slot-filled, 371 pattern match, usual design in 131, 3 read in full)
- Inclusion rule: Machine lip-reading recognizers (visual-only or audio-visual) that recognise words, phrases, letters, digits, phones or sentences from lip or face video and report a recognition result, first public up to May 2017, merged by real title, plus every lip-reading corpus or decoder the target cites. Candidates: records with a camera modality whose title or component text names lip reading, speechreading, visual or audio-visual speech recognition, visemes, or a lip-reading corpus (OuluVS, AVLetters, CUAVE, GRID, LRW). Boundary: human speechreading and perception studies, neuroscience, synthesis and animation, enhancement and separation, voice-activity and prominence detection, lip tracking, tongue or ultrasound sensing and surveys are excluded; works with no source text are decided on the target's description. Classified by where the training labels come from: prompts or manual transcripts supplied with a recorded corpus, versus labels derived automatically from broadcast subtitles or captions aligned to the audio. Boundary: forced alignment of a corpus's own prompts to its audio counts as corpus-supplied labels.
- Used in: [Lip Reading in the Wild](../../reviews/lip-reading-in-the-wild/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Lip Localization and Viseme Classification for Visual Speech Recognition (ALiFE) |  |  |
| Recognition of Isolated Words using Zernike and MFCC features for Audio Visual Speech Recognition |  |  |
| Visual Passwords Using Automatic Lip Reading (IJSBAR 2014) |  |  |
| Visual Speech Recognition (InTech book chapter) |  |  |
| Visual Words for Automatic Lip-Reading (PhD thesis, 204pp) |  |  |
| Definition of Visual Speech Element and Research on a Method of Extracting Feature Vector for Korean Lip-Reading |  |  |
| Deep Multimodal Learning for Audio-Visual Speech Recognition |  |  |
| Manifold-Kernels Comparison in MKPLS for Visual Speech Recognition |  |  |
| Lipreading with Long Short-Term Memory (ICASSP 2016) |  |  |
| A three-dimensional approach to Visual Speech Recognition using Discrete Cosine Transforms |  |  |
| LipNet: End-to-End Sentence-level Lipreading (2016) |  |  |
| Audio Visual Speech Recognition using Deep Recurrent Neural Networks (2016) |  |  |
| Lip Reading Sentences in the Wild |  |  |
| arxiv-1611.06986 |  |  |
| Auxiliary Multimodal LSTM for Audio-visual Speech Recognition and Lipreading (ICASSP 2017) |  |  |
| End-To-End Visual Speech Recognition With LSTMs (ICASSP 2017) |  |  |
| Combining Residual Networks with LSTMs for Lipreading (Interspeech 2017) |  |  |
| Deep Multimodal Representation Learning from Temporal Data (CVPRW 2017) |  |  |
| A Diffusion Network Approach to Visual Speech Recognition |  |  |
| An audio-visual corpus for multimodal automatic speech recognition |  |  |
| A Cascade Gray-Stereo Visual Feature Extraction Method For Visual and Audio-Visual Speech Recognition |  |  |
| Development of Novel Lip-Reading Recognition Algorithm |  |  |
| 3D Convolutional Neural Networks for Cross Audio-Visual Matching Recognition |  |  |
| Deep Complementary Bottleneck Features for Visual Speech Recognition |  |  |
| An Investigation Into Features For Multi-View Lipreading |  |  |
| Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition |  |  |
| Robust Audio-Visual Speech Recognition Under Noisy Audio-Video Conditions |  |  |
| Information Theoretic Feature Extraction for Audio-Visual Speech Recognition |  |  |
| On the Soft Fusion of Probability Mass Functions for Multimodal Speech Processing |  |  |
| doi-10.1155-s1110865702206046 |  |  |
| Analysis of Correlation between Audio and Visual Speech Features for Clean Audio Feature Prediction in Noise |  |  |
| Phoneme-to-Viseme Mapping for Visual Speech Recognition |  |  |
| Audio-Visual Speech Recognition with a Hybrid SVM-HMM System |  |  |
| Multipose Audio-Visual Speech Recognition |  |  |
| Audio-Visual Speech Recognition Incorporating Facial Depth Information Captured by the Kinect |  |  |
| Automatic Visual Speech Recognition |  |  |
| Adaptive Decision Fusion for Audio-Visual Speech Recognition |  |  |
| AV@CAR: A Spanish Multichannel Multimodal Corpus for In-Vehicle Automatic Audio-Visual Speech Recognition |  |  |
| Listening With Your Eyes: Towards a Practical Visual Speech Recognition System Using Deep Boltzmann Machines |  |  |
| Visual Units and Confusion Modelling for Automatic Lip-reading |  |  |
| Dynamic Stream Weight Estimation in Coupled-HMM-based Audio-visual Speech Recognition using Multimodal Trajectory Models |  |  |
| Turbo Decoders for Audio-visual Continuous Speech Recognition |  |  |
| NTCD-TIMIT: A New Database and Baseline for Noise-robust Audio-visual Speech Recognition |  |  |
| isca-almajai09_avsp |  |  |
| Audio visual speech recognition and segmental master slave HMM |  |  |
| isca-barker07_avsp |  |  |
| Finding phonemes: improving machine lip-reading |  |  |
| Speaker-independent machine lip-reading with speaker-dependent viseme classifiers |  |  |
| Viseme Comparison Based on Phonetic Cues for Varying Speech Accents |  |  |
| Automatic lips reading for audio-visual speech processing and recognition |  |  |
| Audio-visual voice command recognition in noisy conditions |  |  |
| A multiple deformable template approach for visual speech recognition |  |  |
| Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments |  |  |
| Audio-Visual Multilevel Fusion for Speech and Speaker Recognition |  |  |
| UWB-05-HSCAVC: A Czech audio-visual corpus for evaluation of visual speech parameterizations |  |  |
| isca-cisar05_avsp |  |  |
| Development and Testing of New Combined Visual Speech Parameterization |  |  |
| Fused HMM-Adaptation of Multi-Stream HMMs for Audio-Visual Speech Recognition |  |  |
| Weighting and Normalisation of Synchronous HMMs for Audio-Visual Speech Recognition |  |  |
| Bilingual corpus for AVASR using multiple sensors and depth information |  |  |
| An Audio-Visual Speech Recognition Framework based on Articulatory Features |  |  |
| isca-gan07_avsp |  |  |
| Towards robust lipreading |  |  |
| Dynamic Stream Weighting for Turbo-Decoding-Based Audiovisual ASR |  |  |
| isca-gergen16_interspeech |  |  |
| Lip-Reading from Parametric Lip Contours for Audio-Visual Speech Recognition |  |  |
| Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system |  |  |
| A hybrid ANN/HMM audio-visual speech recognition system |  |  |
| Comparing Audio- and A-Posteriori-Probability-Based Stream Confidence Measures for Audio-Visual Speech Recognition |  |  |
| DCT-based video features for audio-visual speech recognition |  |  |
| isca-heckmann03_avsp |  |  |
| isca-hilder09_avsp |  |  |
| isca-huang05d_interspeech |  |  |
| isca-huang05e_interspeech |  |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition |  |  |
| isca-huang09b_interspeech |  |  |
| isca-hueber08_interspeech |  |  |
| Cross database training of audio-visual hidden Markov models for phone recognition |  |  |
| isca-karpov10 |  |  |
| Viseme-Dependent Weight Optimization for CHMM-Based Audio-Visual Speech Recognition |  |  |
| Audio-Visual Signal Processing in a Multimodal Assisted Living Environment |  |  |
| Efficient Manycore CHMM Speech Recognition for Audiovisual and Multistream Data |  |  |
| isca-lan10_avsp |  |  |
| An Efficient Lipreading Method Using the Symmetry of Lip |  |  |
| Visual Voice Mail to Text on the iPhone/iPad |  |  |
| An Investigation of HMM Classifier Combination Strategies for Improved Audio-Visual Speech Recognition |  |  |
| A link between cepstral shrinking and the weighted product rule in audio-visual speech recognition |  |  |
| Problems associated with current area-based visual speech feature extraction techniques |  |  |
| A Unified Approach to Multi-Pose Audio-Visual ASR |  |  |
| An Extended Pose-Invariant Lipreading System |  |  |
| Continuous Pose-Invariant Lipreading |  |  |
| Patch-based analysis of visual speech from multiple views |  |  |
| isca-lucey08_interspeech |  |  |
| Speechreading using shape and intensity information |  |  |
| isca-marcheret04-interspeech |  |  |
| Efficient Likelihood Computation in Multi-Stream HMM based Audio-Visual Speech Recognition |  |  |
| Speech recognition using motion based lipreading |  |  |
| isca-matthews98_avsp |  |  |
| PREPROCESSING OF VISUAL SPEECH UNDER REAL WORLD CONDITIONS |  |  |
| isca-melenchon07_avsp |  |  |
| Open-Domain Audio-Visual Speech Recognition: A Deep Learning Approach |  |  |
| Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights |  |  |
| isca-movellan99_avsp |  |  |
| Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition |  |  |
| Lipreading using Convolutional Neural Network |  |  |
| isca-pachoud09_avsp |  |  |
| Stream confidence estimation for audio-visual speech recognition |  |  |
| Automatic speechreading of impaired speech |  |  |
| Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans |  |  |
| Audio-Visual Speech Recognition in Challenging Environments |  |  |
| Exploiting lower face symmetry in appearance-based automatic speechreading |  |  |
| isca-potamianos05_avsp |  |  |
| isca-saitoh10_avsp |  |  |
| Development of communication support system using lip reading |  |  |
| isca-scanlon03_avsp |  |  |
| isca-scanlon04-interspeech |  |  |
| Mutual information based visual feature selection for lipreading |  |  |
| Audio-visual Integration for Robust Speech Recognition Using Maximum Weighted Stream Posteriors |  |  |
| isca-shen10_avsp |  |  |
| isca-shen13_avsp |  |  |
| CENSREC-1-AV: an audio-visual corpus for noisy bimodal speech recognition |  |  |
| Lipreading Approach for Isolated Digits Recognition under Whisper and Neutral Speech |  |  |
| isca-thangthai15b_avsp |  |  |
| Improving computer lipreading via DNN sequence discriminative training techniques |  |  |
| INTERPRETED MULTI-STATE LIP MODELS FOR AUDIO-VISUAL SPEECH RECOGNITION |  |  |
| Improving Speaker-Independent Lipreading with Domain-Adversarial Training |  |  |
| Analysing the importance of different visual feature coefficients |  |  |
| Medium vocabulary continuous audio-visual speech recognition |  |  |
| isca-wu06d_interspeech |  |  |
| An Extension 2DPCA based Visual Feature Extraction Method for Audio-Visual Speech Recognition |  |  |
| isca-wu07d_interspeech |  |  |
| Consonant confusion structure based on machine classification of visual features in continuous speech |  |  |
| Automatic Lipreading in the Dutch Language |  |  |
| A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition |  |  |
| Audio-visual speech recognition (JSALT 2000 summer workshop final report) |  |  |
| A Motion Based Approach for Audio-Visual Automatic Speech Recognition |  |  |
| Visual Speech Recognition using Histogram of Oriented Displacements |  |  |
| Multistream Articulatory Feature-Based Models for Visual Speech Recognition |  |  |
| Dictionary-Based Lip Reading Classification |  |  |
| Lip Location Normalized Training for Visual Speech Recognition |  |  |
| Multimodal Deep Learning |  |  |
| Unsupervised random forest manifold alignment for lipreading (Pei, Kim and Zha, ICCV 2013) |  |  |
| A compact representation of visual speech data using latent variables (Zhou et al., IEEE TPAMI 2014) |  |  |
| Lipreading with local spatiotemporal descriptors (Zhao, Barnard and Pietikainen, IEEE TMM 2009) |  |  |
| Deep learning of mouth shapes for sign language (Koller, Ney and Bowden, ICCV Workshops 2015) |  |  |
| Audio-visual speech recognition using deep bottleneck features and high-performance lipreading (Tamura et al., APSIPA 2015) |  |  |
| Classification and feature extraction by simplexization (Fu, Yan and Huang, IEEE TIFS 2008) |  |  |
| OuluVS2: a multi-view audiovisual database for non-rigid mouth motion analysis (Anina et al., FG 2015) |  |  |
| Extraction of visual features for lipreading (Matthews et al., IEEE TPAMI 2002) |  |  |
| AVICAR: audio-visual speech corpus in a car environment (Lee et al., Interspeech 2004) |  |  |
| An audio-visual corpus for speech perception and automatic speech recognition (Cooke et al., JASA 2006) |  |  |
| CUAVE: a new audio-visual database for multimodal human-computer interface research (Patterson et al., ICASSP 2002) |  |  |

## synthetic-speech-target

- Table: [`synthetic-speech-target.csv`](synthetic-speech-target.csv) (31 slot-filled, 56 pattern match, usual design in 8, 2 read in full)
- Inclusion rule: Studies that train a decoder of speech acoustics (or speech units) from a non-acoustic signal using target speech that the user did not produce: text-to-speech output, a reference speaker's recording, or a voice-converted or pre-injury voice, because the user cannot produce intelligible audio. Boundary: exclude targets recorded from the same user during the same or a paired vocalized trial (paired audio, DTW target transfer); exclude text-only targets; count versions of one study once.
- Used in: [An instantaneous voice-synthesis neuroprosthesis](../../reviews/an-instantaneous-voice-synthesis-neuroprosthesis/), [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../../reviews/brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/), [DiffMV-ETS: Diffusion-based Multi-Voice Electromyography-to-Speech Conversion using Speaker-Independent Speech Training Targets](../../reviews/diffmv-ets-diffusion-based-multi-voice-electromyography-to-speech-conversion-using-speaker-independe/), [emg2speech: Synthesizing speech from electromyography using self-supervised speech models](../../reviews/emg2speech-synthesizing-speech-from-electromyography-using-self-supervised-speech-models/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding | 2026 | Sec. 3 |

## text-in-visual-speech-pretraining

- Table: [`text-in-visual-speech-pretraining.csv`](text-in-visual-speech-pretraining.csv) (31 slot-filled, 1157 pattern match, usual design in 262, 2 read in full)
- Inclusion rule: Lip-reading, VSR and AVSR decoders of the shared population (606 unique studies), classified by whether text without a matching recording (unpaired or external text, or text turned into speech or video by synthesis) enters training of the recognizer beyond the transcripts of the recorded data. Boundary: text used only to train an external language model at decoding (M07) is excluded; text that enters through generated video, a text-trained decoding stage or unit targets counts, and text converted to unit targets inside a shared encoder's pre-training is counted apart.
- Used in: [VATLM: Visual-Audio-Text Pre-Training with Unified Masked Prediction for Speech Representation Learning](../../reviews/vatlm-visual-audio-text-pre-training-with-unified-masked-prediction-for-speech-representation-learni/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Harnessing GANs for Zero-shot Learning of New Classes in Visual Speech Recognition |  |  |
| DualLip: A System for Joint Lip Reading and Generation |  |  |
| Lip reading using external viseme decoding |  |  |
| Personalized One-Shot Lipreading for an ALS Patient |  |  |
| SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision |  |  |
| Lip reading of Sentence with combined model of long short-term memory network and temporal |  |  |

## text-supervision-in-video-to-speech-training

- Table: [`text-supervision-in-video-to-speech-training.csv`](text-supervision-in-video-to-speech-training.csv) (31 slot-filled, 165 pattern match, usual design in 31, 4 read in full)
- Inclusion rule: The same 165-study video-to-speech population, classified by training-only text supervision: a CTC or ASR/text loss on the speech generator or its features, and a recognizer trained on noised or diffusion-time-conditioned spectrograms to act as a guidance classifier. Boundary: text used at inference is M07; a pretrained evaluation ASR is not supervision; full-text pattern counts, upper bound; versions once.
- Used in: [Lip-to-Speech Synthesis in the Wild with Multi-task Learning](../../reviews/lip-to-speech-synthesis-in-the-wild-with-multi-task-learning/), [LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading](../../reviews/lipvoicer-generating-speech-from-silent-videos-guided-by-lip-reading/)

## unaligned-neural-sentence-label-timing

- Table: [`unaligned-neural-sentence-label-timing.csv`](unaligned-neural-sentence-label-timing.csv) (31 slot-filled, 154 pattern match, usual design in 64, 4 read in full)
- Inclusion rule: The same 154-study neural text-entry population, classified by how the decoder obtains per-time-step targets for sentence data when the intended output has no observable timing: alignment-free CTC loss, HMM or forced alignment, labels aligned to simultaneously recorded audio or speech onset, time warping, synthetic neural data augmentation, attention sequence-to-sequence. Boundary: a study counts under every design its full text names (upper bound); M03 supervision_kind gives the slot-filled values because M02 is sparse.
- Used in: [High-performance brain-to-text communication via handwriting](../../reviews/high-performance-brain-to-text-communication-via-handwriting/)

## video-to-speech-decomposed-speech-targets

- Table: [`video-to-speech-decomposed-speech-targets.csv`](video-to-speech-decomposed-speech-targets.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: The same 54 video-to-speech systems, classified in the main text by the training targets derived from the paired audio: mel-spectrogram, self-supervised speech units (HuBERT, wav2vec, soft units), pitch or F0, and a speaker embedding; a decomposed design predicts content, pitch and speaker targets separately from video. Boundary: targets the model generates itself and reference audio used only at inference are excluded; a system counts under every target its main text names (upper bound); versions once.
- Used in: [From Faces to Voices: Learning Hierarchical Representations for High-quality Video-to-Speech](../../reviews/from-faces-to-voices-learning-hierarchical-representations-for-high-quality-video-to-speech/), [V2SFlow: Video-to-Speech Generation with Speech Decomposition and Rectified Flow](../../reviews/v2sflow-video-to-speech-generation-with-speech-decomposition-and-rectified-flow/)

## viseme-target-training-of-visual-speech-encoders

- Table: [`viseme-target-training-of-visual-speech-encoders.csv`](viseme-target-training-of-visual-speech-encoders.csv) (12 slot-filled, 638 pattern match, usual design in 298, 5 read in full)
- Inclusion rule: Lip-reading, VSR and AVSR text decoders of one filtered population (index rows with optical-camera input whose title, processing or output record names lip reading, VSR, AVSR or speechreading; titles naming surveys, synthesis, video-to-speech, generation, enhancement, separation, forgery or perception removed; versions merged by real title; the works the target cites added: AV-HuBERT and the Arman-AV dataset paper), target excluded, dated against the target's first public version (arXiv:2307.10157 v1, 2023-07): prior before 2023-01, [concurrent] 2023-01 to 2024-01, [later] after 2024-01. Each prior study is labelled by what trains its visual model: viseme sequences for a sentence-level neural network; viseme classes for another neural network; HMM or other non-neural viseme-class models; viseme-to-text conversion only; viseme named without a viseme training target; no viseme training-target wording. The target's design is a self-supervised audio-visual encoder fine-tuned on viseme sequences and then frozen for another language. Boundary: viseme error rates used only for evaluation, viseme discussion in related work, and human speechreading studies do not count; non-decoders found among the matches are excluded.
- Used in: [Leveraging Visemes for Better Visual Speech Representation and Lip Reading](../../reviews/leveraging-visemes-for-better-visual-speech-representation-and-lip-reading/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Restoring Speaking Lips from Occlusion for Audio-Visual Speech Recognition |  |  |
| Visual Hallucination Elevates Speech Recognition |  |  |
| LinProVSR: Linguistics-Knowledge Guided Progressive Disambiguation Network for Visual Speech Recognition |  |  |
| Indonesian Lip-Reading Detection and Recognition Based on Lip Shape Using Face Mesh and Long-Term Recurrent Convolutional Network |  |  |
| Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition |  |  |
| AudioVSR: Enhancing Video Speech Recognition with Audio Data |  |  |
| MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens |  |  |
| Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing |  |  |
| Robust Audio-Visual Speech Recognition in Noisy Clinical Environments |  |  |
| Lip Localization and Viseme Classification for Visual Speech Recognition (ALiFE) |  |  |
| Recognition of Isolated Words using Zernike and MFCC features for Audio Visual Speech Recognition |  |  |
| Visual Passwords Using Automatic Lip Reading (IJSBAR 2014) |  |  |
| Visual Speech Recognition (InTech book chapter) |  |  |
| Visual Words for Automatic Lip-Reading (PhD thesis, 204pp) |  |  |
| Definition of Visual Speech Element and Research on a Method of Extracting Feature Vector for Korean Lip-Reading |  |  |
| Deep Multimodal Learning for Audio-Visual Speech Recognition |  |  |
| Manifold-Kernels Comparison in MKPLS for Visual Speech Recognition |  |  |
| Lipreading with Long Short-Term Memory (ICASSP 2016) |  |  |
| A three-dimensional approach to Visual Speech Recognition using Discrete Cosine Transforms |  |  |
| LipNet: End-to-End Sentence-level Lipreading (2016) |  |  |
| Audio Visual Speech Recognition using Deep Recurrent Neural Networks (2016) |  |  |
| Lip Reading Sentences in the Wild |  |  |
| Auxiliary Multimodal LSTM for Audio-visual Speech Recognition and Lipreading (ICASSP 2017) |  |  |
| End-To-End Visual Speech Recognition With LSTMs (ICASSP 2017) |  |  |
| Combining Residual Networks with LSTMs for Lipreading (Interspeech 2017) |  |  |
| Towards Estimating the Upper Bound of Visual-Speech Recognition: The Visual Lip-Reading Feasibility Database (FG 2017) |  |  |
| Automatic Viseme Vocabulary Construction to Enhance Continuous Lip-reading (ICCV 2011 study) |  |  |
| Improving Speaker-Independent Lipreading with Domain-Adversarial Training (Wand & Schmidhuber) |  |  |
| End-to-End Multi-View Lipreading (Petridis & Pantic BMVC 2017) |  |  |
| Resolution limits on visual speech recognition (Bear ISVC 2015) |  |  |
| Some observations on computer lip-reading: moving from the dream to the reality (Bear SPIE) |  |  |
| Which phoneme-to-viseme maps best improve visual-only computer lip-reading? (Bear 2014) |  |  |
| Speaker-independent machine lip-reading with speaker-dependent viseme classifiers (FAAVSP 2015) |  |  |
| Finding phonemes: improving machine lip-reading (FAAVSP) |  |  |
| Decoding visemes: improving machine lipreading (ICASSP version) |  |  |
| Decoding visemes: improving machine lipreading (PhD thesis, Bear 2017) |  |  |
| Visual Speech Recognition Using PCA Networks and LSTMs in a Tandem GMM-HMM System |  |  |
| Combining Multiple Views for Visual Speech Recognition |  |  |
| Deep word embeddings for visual speech recognition |  |  |
| Deep Learning for Lip Reading using Audio-Visual Information for Urdu Language |  |  |
| End-to-End Audiovisual Speech Recognition |  |  |
| LCANet: End-to-End Lipreading with Cascaded Attention-CTC |  |  |
| Comparing phonemes and visemes with DNN-based lipreading |  |  |
| Can DNNs Learn to Lipread Full Sentences? |  |  |
| Towards Lipreading Sentences with Active Appearance Models |  |  |
| Lip Reading Using Convolutional Auto Encoders as Feature Extractor |  |  |
| Deep Lip Reading: a comparison of models and an online application |  |  |
| Zero-shot keyword spotting for visual speech recognition in-the-wild |  |  |
| Large-Scale Visual Speech Recognition |  |  |
| LRS3-TED: a large-scale dataset for visual speech recognition |  |  |
| Deep Audio-Visual Speech Recognition |  |  |
| Real-Time Lightweight Chaotic Encryption for 5G IoT Enabled Lip-Reading Driven Secure Hearing-Aid |  |  |
| Perfect match: Improved cross-modal embeddings for audio-visual synchronisation |  |  |
| Audio-Visual Speech Recognition With A Hybrid CTC/Attention Architecture |  |  |
| 3D Feature Pyramid Attention Module for Robust Visual Speech Recognition |  |  |
| LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild |  |  |
| Modality Attention for End-to-End Audio-visual Speech Recognition |  |  |
| Harnessing GANs for Zero-shot Learning of New Classes in Visual Speech Recognition |  |  |
| On the Importance of Video Action Recognition for Visual Lipreading |  |  |
| End-to-End Visual Speech Recognition for Small-Scale Datasets |  |  |
| Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading |  |  |
| MobiVSR: A Visual Speech Recognition Solution for Mobile Devices |  |  |
| Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition |  |  |
| LipReading with 3D-2D-CNN BLSTM-HMM and word-CTC models |  |  |
| A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading |  |  |
| Multi-Grained Spatio-temporal Modeling for Lip-reading |  |  |
| Alternative Visual Units for an Optimized Phoneme-Based Lipreading System |  |  |
| Recurrent Neural Network Transducer for Audio-Visual Speech Recognition |  |  |
| Towards Pose-invariant Lip-Reading |  |  |
| Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers |  |  |
| ASR is all you need: cross-modal distillation for lip reading |  |  |
| Development and Evaluation of Video Recordings for the OLSA Matrix Sentence Test |  |  |
| Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset |  |  |
| Lipreading using Temporal Convolutional Networks |  |  |
| Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition |  |  |
| Pseudo-Convolutional Policy Gradient for Sequence-to-Sequence Lip-Reading |  |  |
| Deformation Flow Based Two-Stream Network for Lip Reading |  |  |
| Mutual Information Maximization for Effective Lip Reading |  |  |
| Synchronous Bidirectional Learning for Multilingual Lip Reading |  |  |
| Should we hard-code the recurrence concept or learn it instead? Exploring the Transformer architecture for Audio-Visual Speech Recognition |  |  |
| SpotFast Networks with Memory Augmented Lateral Transformers for Lipreading |  |  |
| Towards Practical Lipreading with Distilled and Efficient Models |  |  |
| Multimodal Integration for Large-Vocabulary Audio-Visual Speech Recognition |  |  |
| FastLR: Non-Autoregressive Lipreading Model with Integrate-and-Fire |  |  |
| A Study on Lip Localization Techniques used for Lip reading from a Video |  |  |
| Lip-reading with Densely Connected Temporal Convolutional Networks |  |  |
| Learn an Effective Lip Reading Model without Pains |  |  |
| AV Taris: Online Audio-Visual Speech Recognition |  |  |
| Disentangling Homophemes in Lip Reading using Perplexity Analysis |  |  |
| Lip-reading with Hierarchical Pyramidal Convolution and Self-Attention |  |  |
| End-to-End Audio-Visual Speech Recognition with Conformers |  |  |
| Lip reading using external viseme decoding |  |  |
| Fusing information streams in end-to-end audio-visual speech recognition |  |  |
| Interactive decoding of words from visual speech recognition models |  |  |
| Spatio-Temporal Attention Mechanism and Knowledge Distillation for Lip Reading |  |  |
| SimulLR: Simultaneous Lip Reading Transducer with Attention-Guided Adaptive Memory |  |  |
| Large-vocabulary Audio-visual Speech Recognition in Noisy Environments |  |  |
| LRWR: Large-Scale Benchmark for Lip Reading in Russian language |  |  |
| Audio-Visual Speech Recognition is Worth 32x32x8 Voxels |  |  |
| Sub-word Level Lip Reading With Visual Attention |  |  |
| Visual Keyword Spotting with Attention |  |  |
| Personalized One-Shot Lipreading for an ALS Patient |  |  |
| Robust Self-Supervised Audio-Visual Speech Recognition |  |  |
| CI-AVSR: A Cantonese Audio-Visual Speech Dataset for In-car Command Recognition |  |  |
| Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video |  |  |
| Learning Contextually Fused Audio-visual Representations for Audio-visual Speech Recognition |  |  |
| Visual Speech Recognition for Multiple Languages in the Wild |  |  |
| A Multimodal German Dataset for Automatic Lip Reading Systems and Transfer Learning |  |  |
| arxiv-2203.02655 |  |  |
| Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition |  |  |
| Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading |  |  |
| Is Lip Region-of-Interest Sufficient for Lipreading? |  |  |
| Kaggle Competition: Cantonese Audio-Visual Speech Recognition for In-car Commands |  |  |
| arxiv-2207.11094 |  |  |
| Speaker-adaptive Lip Reading with User-dependent Padding |  |  |
| Training Strategies for Improved Lip-reading |  |  |
| arxiv-2210.13326 |  |  |
| Streaming Audio-Visual Speech Recognition with Alignment Regularization |  |  |
| Audio-visual video face hallucination with frequency supervision and cross modality support by speech based lip reading loss |  |  |
| VATLM: Visual-Audio-Text Pre-Training with Unified Masked Prediction for Speech Representation Learning |  |  |
| Self-Supervised Audio-Visual Speech Representations Learning by Multimodal Self-Distillation |  |  |
| Leveraging Modality-specific Representations for Audio-visual Speech Recognition via Reinforcement Learning |  |  |
| Jointly Learning Visual and Auditory Speech Representations from Raw Data |  |  |
| OLKAVS: An Open Large-Scale Korean Audio-Visual Speech Dataset |  |  |
| LipFormer: Learning to Lipread Unseen Speakers based on Visual-Landmark Transformers |  |  |
| AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations |  |  |
| Prompt Tuning of Deep Neural Networks for Speaker-adaptive Visual Speech Recognition |  |  |
| Conformers are All You Need for Visual Speech Recognition |  |  |
| MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation |  |  |
| The NPU-ASLP System for Audio-Visual Speech Recognition in MISP 2022 Challenge |  |  |
| Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring |  |  |
| arxiv-2303.14307 |  |  |
| SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision |  |  |
| arxiv-2303.17480 |  |  |
| Word-level Persian Lipreading Dataset |  |  |
| Deep Learning-based Spatio Temporal Facial Feature Visual Speech Recognition |  |  |
| Multi-Temporal Lip-Audio Memory for Visual Speech Recognition |  |  |
| Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition |  |  |
| Improving the Gap in Visual Speech Recognition Between Normal and Silent Speech Based on Metric Learning |  |  |
| MIR-GAN: Refining Frame-Level Modality-Invariant Representations with Adversarial Network for Audio-Visual Speech Recognition |  |  |
| SparseVSR: Lightweight and Noise Robust Visual Speech Recognition |  |  |
| Lip2Vec: Efficient and Robust Visual Speech Recognition via Latent-to-Latent Visual to Audio Representation Mapping |  |  |
| AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model |  |  |
| Improving Audio-Visual Speech Recognition by Lip-Subword Correlation Based Visual Pre-training and Cross-Modal Fusion Encoder |  |  |
| Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge |  |  |
| Visual Speech Recognition for Languages with Limited Labeled Data using Automatic Labels from Whisper |  |  |
| AV-CPL: Continuous Pseudo-Labeling for Audio-Visual Speech Recognition |  |  |
| End-to-End Lip Reading in Romanian with Cross-Lingual Domain Adaptation and Lateral Inhibition |  |  |
| Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading |  |  |
| Intuitive Multilingual Audio-Visual Speech Recognition with a Single-Trained Model |  |  |
| Scenario-Aware Audio-Visual TF-GridNet for Target Speech Extraction |  |  |
| Analysis of Visual Features for Continuous Lipreading in Spanish |  |  |
| Speaker-Adapted End-to-End Visual Speech Recognition for Continuous Spanish |  |  |
| Do VSR Models Generalize Beyond LRS3? |  |  |
| Hourglass-AVSR: Down-Up Sampling-based Computational Efficiency Model for Audio-Visual Speech Recognition |  |  |
| LiteVSR: Efficient Visual Speech Recognition by Learning from Speech Representations of Unlabeled Data |  |  |
| On Robustness to Missing Video for Audiovisual Speech Recognition |  |  |
| MLCA-AVSR: Multi-Layer Cross Attention Fusion based Audio-Visual Speech Recognition |  |  |
| LCB-net: Long-Context Biasing for Audio-Visual Speech Recognition |  |  |
| The NPU-ASLP-LiAuto System Description for Visual Speech Recognition in CNVSRC 2023 |  |  |
| SlideAVSR: A Dataset of Paper Explanation Videos for Audio-Visual Speech Recognition |  |  |
| Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation |  |  |
| It's Never Too Late: Fusing Acoustic Information into Large Language Models for Automatic Speech Recognition |  |  |
| Cross-Attention Fusion of Visual and Geometric Features for Large Vocabulary Arabic Lipreading |  |  |
| Comparison of Conventional Hybrid and CTC/Attention Decoders for Continuous Visual Speech Recognition |  |  |
| A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition |  |  |
| Landmark-Guided Cross-Speaker Lip Reading with Mutual Information Regularization |  |  |
| JEP-KD: Joint-Embedding Predictive Architecture Based Knowledge Distillation for Visual Speech Recognition |  |  |
| Enhancing Lip Reading with Multi-Scale Video and Multi-Encoder |  |  |
| Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer |  |  |
| ViSpeR: Multilingual Audio-Visual Speech Recognition |  |  |
| Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation |  |  |
| CNVSRC 2023: The First Chinese Continuous Visual Speech Recognition Challenge |  |  |
| SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization |  |  |
| MSRS: Training Multimodal Speech Recognition Models from Scratch with Sparse Mask Optimization |  |  |
| Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition |  |  |
| Tailored Design of Audio-Visual Speech Recognition Models using Branchformers |  |  |
| SynesLM: A Unified Approach for Audio-visual Speech Recognition and Translation via Language Model and Synthetic Data |  |  |
| The NPU-ASLP System Description for Visual Speech Recognition in CNVSRC 2024 |  |  |
| DCIM-AVSR: Efficient Audio-Visual Speech Recognition via Dual Conformer Interaction Module |  |  |
| Personalized Lip Reading: Adapting to Your Unique Lip Movements with Vision and Language |  |  |
| RAL: Redundancy-Aware Lipreading Model Based on Differential Learning with Symmetric Views |  |  |
| Enhancing CTC-Based Visual Speech Recognition |  |  |
| Large Language Models are Strong Audio-Visual Speech Recognition Learners |  |  |
| Robust Audiovisual Speech Recognition Models with Mixture-of-Experts |  |  |
| Quantitative Analysis of Audio-Visual Tasks: An Information-Theoretic Perspective |  |  |
| ALIGNVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition |  |  |
| Uncovering the Visual Contribution in Audio-Visual Speech Recognition |  |  |
| Enhancing Audiovisual Speech Recognition through Bifocal Preference Optimization |  |  |
| GLaM-Sign: Greek Language Multimodal Lip Reading with Integrated Sign Language Accessibility |  |  |
| Integrating Persian Lip Reading in Surena-V Humanoid Robot for Human-Robot Interaction |  |  |
| Evaluation of End-to-End Continuous Spanish Lipreading in Different Data Conditions |  |  |
| Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models |  |  |
| Lightweight Operations for Visual Speech Recognition |  |  |
| Target Speaker Lipreading by Audio-Visual Self-Distillation Pretraining and Speaker Adaptation |  |  |
| Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models |  |  |
| Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations |  |  |
| Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs |  |  |
| VALLR: Visual ASR Language Model for Lip Reading |  |  |
| Lend a Hand: Semi Training-Free Cued Speech Recognition via MLLM-Driven Hand Modeling for Barrier-free Communication |  |  |
| Chinese-LiPS: A Chinese audio-visual speech recognition dataset with Lip-reading and Presentation Slides |  |  |
| SwinLip: An Efficient Visual Speech Encoder for Lip Reading Using Swin Transformer |  |  |
| Transfer Learning from Visual Speech Recognition to Mouthing Recognition in German Sign Language |  |  |
| The Multimodal Information Based Speech Processing (MISP) 2025 Challenge: Audio-Visual Diarization and Recognition |  |  |
| Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach |  |  |
| CNVSRC 2024: The Second Chinese Continuous Visual Speech Recognition Challenge |  |  |
| Leveraging Large Language Models in Visual Speech Recognition: Model Scaling, Context-Aware Decoding, and Iterative Polishing |  |  |
| Cocktail-Party Audio-Visual Speech Recognition |  |  |
| ViCocktail: Automated Multi-Modal Data Collection for Vietnamese Audio-Visual Speech Recognition |  |  |
| Learning Speaker-Invariant Visual Features for Lipreading |  |  |
| TD3Net: A temporal densely connected multi-dilated convolutional network for lipreading |  |  |
| Phoneme-Level Visual Speech Recognition via Point-Visual Fusion and Language Model Reconstruction |  |  |
| InfoSyncNet: Information Synchronization Temporal Convolutional Network for Visual Speech Recognition |  |  |
| Landmark Guided Visual Feature Extractor for Visual Speech Recognition with Limited Resource |  |  |
| Designing Practical Models for Isolated Word Visual Speech Recognition |  |  |
| Improving Noise Robust Audio-Visual Speech Recognition via Router-Gated Cross-Modal Feature Fusion |  |  |
| Interpreting the Role of Visemes in Audio-Visual Speech Recognition |  |  |
| GLip: A Global-Local Integrated Progressive Framework for Robust Visual Speech Recognition |  |  |
| SignBind-LLM: Multi-Stage Modality Fusion for Sign Language Translation |  |  |
| From Hype to Insight: Rethinking Large Language Model Integration in Visual Speech Recognition |  |  |
| AISHELL6-whisper: A Chinese Mandarin Audio-visual WHISPER SPEECH Dataset with Speech Recognition Baselines |  |  |
| MoME: Mixture of Matryoshka Experts for Audio-Visual Speech Recognition |  |  |
| Two Heads Are Better Than One: Audio-Visual Speech Error Correction with Dual Hypotheses |  |  |
| Mitigating Attention Sinks and Massive Activations in Audio-Visual Speech Recognition with LLMs |  |  |
| LRW-Persian: Lip-reading in the Wild Dataset for Persian Language |  |  |
| Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models |  |  |
| Omni-AVSR: Towards Unified Multimodal Speech Recognition with Large Language Models |  |  |
| VALLR-Pin: Uncertainty-Factorized Visual Speech Recognition for Mandarin with Pinyin Guidance |  |  |
| Scalable Frameworks for Real-World Audio-Visual Speech Recognition |  |  |
| MA-LipNet: Multi-Dimensional Attention Networks for Robust Lipreading |  |  |
| Multi-Dimensional Attention Networks for Robust Lipreading |  |  |
| Cross-Modal Bottleneck Fusion for Noise Robust Audio-Visual Speech Recognition |  |  |
| The USTC-NERCSLIP Systems for the CHiME-9 MCoRec Challenge |  |  |
| Robust LLM-based AVSR with Sparse Modality Alignment and Visual Unit-Guided Refinement |  |  |
| Dr. SHAP-AV: Decoding Relative Modality Contributions via Shapley Attribution in Audio-Visual Speech Recognition |  |  |
| Cascade-Free Mandarin Visual Speech Recognition via Semantic-Guided Cross-Representation Alignment |  |  |
| When AVSR Meets Video Conferencing: Dataset, Degradation, and the Hidden Mechanism Behind Performance Collapse |  |  |
| Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement |  |  |
| Bootstrapping Audiovisual Speech Recognition in Zero-AV-Resource Scenarios |  |  |
| HumanOmni-Speaker: Identifying Who said What and When |  |  |
| LRS-VoxMM: A benchmark for in-the-wild audio-visual speech recognition |  |  |
| VisG AV-HuBERT: Viseme-Guided AV-HuBERT |  |  |
| Diffusion Large Language Models for Visual Speech Recognition |  |  |
| Delayed Commitment for Representation Readiness in Stage-wise Audio-Visual Learning |  |  |
| Head-Pose-Aware Visual Speech Recognition with FiLM Modulation |  |  |
| M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition |  |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers |  |  |
| VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition |  |  |
| A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR |  |  |
| Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition |  |  |
| UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition |  |  |
| VSRo-200: A Romanian Visual Speech Recognition Dataset for Studying Supervision and Multimodal Robustness |  |  |
| TVTA: Trajectory-Aware Viseme-Guided Temporal Aggregation for Event-Based Lip Reading |  |  |
| Optimal Transport-based Semantic Alignment for LLM-based Audio-Visual Speech Recognition |  |  |
| DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs |  |  |
| LoopVSR: A Loop Engineering Framework for Automated Repair of Visual Speech Recognition Inference Pipelines |  |  |
| Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition |  |  |
| From Speech to Interaction: Analyzing Multimodal Systems in Cocktail-Party Scenarios |  |  |
| Candor-LR: A Dyadic Conversational Dataset for Audio-Visual Speech Recognition |  |  |
| Curriculum-Based Noise Adaptation for Phoneme-to-Text Reconstruction in Visual Speech Recognition |  |  |
| NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human-Robot Interaction on Edge Hardware |  |  |
| Personalized Korean Lipreading as VSR: Transfer, Census and Adaptation on OLKAVS |  |  |
| Personalized Korean Lipreading as Visual Speech Recognition: Transfer, Census and Adaptation on OLKAVS |  |  |
| Pose Adaptive Dynamic FiLM Modulation for Visual Speech Recognition |  |  |
| AVSRBench: A Multi-Condition AVSR Benchmark |  |  |
| Improving Audiovisual Speech Recognition through Synthetic Visual Data Augmentation |  |  |
| A TensorFlow-Powered Visual Speech Recognition Model for Improving Educational Accessibility |  |  |
| Investigating the role of luminance boundaries in visual and audiovisual speech recognition using line drawn faces |  |  |
| Is it easier to lipread one's own speech gestures than those of somebody else? It seems not! |  |  |
| Selective Adaptation and Recalibration of Auditory Speech by Lipread Information: Dissipation |  |  |
| A Diffusion Network Approach to Visual Speech Recognition |  |  |
| Neural Network Based on Convolutional, Recurrent Layers and an Attention Mechanism for Visual Speech Recognition |  |  |
| Adding sound to lipread lists: the effects on serial recall of adding an auditory pulse train and a pure tone to silently lipread lists |  |  |
| Neuromorphic Lip-reading with signed spiking gated recurrent units |  |  |
| NestLipGNN: A Hierarchical Graph Neural Network Framework with Nested Multi-Granularity Learning for Robust Visual Speech Recognition |  |  |
| Deep Learning-Based Lip-Reading for Vocal Impaired Patient Rehabilitation |  |  |
| A Visual Speech Recognition System for an Ultrasound-based Silent Speech Interface |  |  |
| Hybrid Attention Mechanisms in 3D CNN for Noise-Resilient Lip Reading in Complex Environments |  |  |
| Learning from the Master: Distilling Cross-modal Advanced Knowledge for Lip Reading |  |  |
| Multi-grained Spatio-Temporal Features Perceived Network for Event-based Lip-Reading |  |  |
| Not Only Vision: Evolve Visual Speech Recognition via Peripheral Information |  |  |
| Spatio-Temporal Fusion based Convolutional Sequence Learning for Lip Reading |  |  |
| Visual Lip Reading Dataset in Turkish |  |  |
| Lipreading a naturalistic narrative in a female population: Neural characteristics shared with listening and reading |  |  |
| Utility of a Novel Mobile Lip-Reading Application for Patients After Total Laryngectomy |  |  |
| Development and evaluation of a deep learning algorithm for German word recognition from lip movements |  |  |
| Functional localization of audiovisual speech using near infrared spectroscopy |  |  |
| An audio-visual corpus for multimodal automatic speech recognition |  |  |
| Design, Manufacture, and Acceptance Evaluation of APO: A Lip-syncing Social Robot Developed for Lip-reading Training Programs |  |  |
| Electrophysiological differences and similarities in audiovisual speech processing in CI users with unilateral and bilateral hearing loss |  |  |
| LipBengal: Pioneering Bengali lip-reading dataset for pronunciation mapping through lip gestures |  |  |
| Moderate presbycusis boosts audio-visual integration, but not lip-reading. |  |  |
| Multisensory assessment for hearing phenotypes |  |  |
| A standardised test to evaluate audio-visual speech intelligibility in French |  |  |
| Exploring the acceptability of a lip-reading app in acute and critical care |  |  |
| Visual Units and Confusion Modelling for Automatic Lip-reading |  |  |
| A representation of abstract linguistic categories in the visual system underlies successful lipreading |  |  |
| Cortical circuits for silent speechreading in deaf and hearing people |  |  |
| Recognizing visual speech: Reduced responses in visual-movement regions, but not other speech regions in autism |  |  |
| The relative contributions of speechreading and vocabulary to deaf and hearing children's reading ability |  |  |
| There Goes the Neighborhood: Lipreading and the Structure of the Mental Lexicon |  |  |
| A Cascade Gray-Stereo Visual Feature Extraction Method For Visual and Audio-Visual Speech Recognition |  |  |
| Lipreading and Audiovisual Speech Recognition across the Adult Lifespan: Implications for Audiovisual Integration |  |  |
| Improvements in naturalistic speech-in-noise comprehension in middle-aged and older adults after 3 weeks of computer-based speechreading training |  |  |
| A comprehensive multimodal dataset for contactless lip reading and acoustic analysis |  |  |
| Multi-TPC: A Multimodal Dataset for Three-Party Conversations with Speech, Motion, and Gaze |  |  |
| The GaMMA corpus of Danish polyadic conversations with gaze speech and motion data in quiet and noise |  |  |
| Evidence of visual crossmodal reorganization positively relates to speech outcomes in cochlear implant users |  |  |
| Two-stage visual speech recognition for intensive care patients |  |  |
| Speech recognition using an english multimodal corpus with integrated image and depth information |  |  |
| Facemasks reduce face trustworthiness perceived by deaf individuals |  |  |
| A multistream attention based neural network for visual speech recognition and sign language understanding |  |  |
| Lip reading systems for Urdu alphabets in diverse environments |  |  |
| E-commerce video & content understanding via vision: a comprehensive study on lip reading and visual speech recognition for enhanced shopping experience |  |  |
| Lipreading, Processing Speed, and Working Memory in Younger and Older Adults |  |  |
| Lipreading in School-age Children: The Roles of Age, Hearing Status, and Cognitive Ability |  |  |
| Effects of Context Type on Lipreading and Listening Performance and Implications for Sentence Processing |  |  |
| Speechreading Ability Is Related to Phonological Awareness and Single-Word Reading in Both Deaf and Hearing Children |  |  |
| During Lipreading Training With Sentence Stimuli, Feedback Controls Learning and Generalization to Audiovisual Speech in Noise |  |  |
| Speechreading, Phonological Skills, and Word Reading Ability in Children |  |  |
| Bluetooth Coupling in Hearing Aids: Effect on Audiovisual Speech Recognition and Quality Rating of Compressed Speech in Older Individuals with Sloping Hearing Loss |  |  |
| Intact lip-reading but weaker McGurk effect in individuals with high autistic traits |  |  |
| Lip-reading and eye-gaze discrimination are functionally lateralized across the left and right posterior superior temporal sulci |  |  |
| Predicting Early Literacy: Auditory and Visual Speech Decoding in Deaf and Hard-of-Hearing Children |  |  |
| Teaching Children with Hearing Loss to Recognize Speech: Gains Made with Computer-Based Auditory and/or Speechreading Training |  |  |
| Effect of hearing loss on semantic access by auditory and audiovisual speech in children |  |  |
| Audiovisual Speech Recognition in Adult Cochlear Implant Candidates: Relations with Cognitive-Linguistic Abilities |  |  |
| A Deep Neural Network Model of Audiovisual Speech Recognition Reports the McGurk Effect |  |  |
| Skilled lipreaders read and listen to lips |  |  |
| Development of Novel Lip-Reading Recognition Algorithm |  |  |
| Lip Reading Using Committee Networks With Two Different Types of Concatenated Frame Blocks |  |  |
| Lip Reading Sentences Using Deep Learning With Only Visual Cues |  |  |
| Multimodal Corpus Design for Audio-Visual Speech Recognition in Vehicle Cabin |  |  |
| OXSeg: Multidimensional Attention UNet-Based Lip Segmentation Using Semi-Supervised Lip Contours |  |  |
| Visual Speech-Aware Perceptual 3D Facial Expression Reconstruction from Videos (SPECTRE) |  |  |
| Deep Complementary Bottleneck Features for Visual Speech Recognition |  |  |
| Lipreading with Long Short-Term Memory |  |  |
| An Investigation Into Features For Multi-View Lipreading |  |  |
| Resolution Limits on Visual Speech Recognition |  |  |
| Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition |  |  |
| Robust Audio-Visual Speech Recognition Under Noisy Audio-Video Conditions |  |  |
| Information Theoretic Feature Extraction for Audio-Visual Speech Recognition |  |  |
| The Role of Auditory and Visual Speech in Word Learning at 18 Months and in Adulthood |  |  |
| Speechreading in hearing children can be improved by training |  |  |
| Response Errors in Females' and Males' Sentence Lipreading Necessitate Structurally Different Models for Predicting Lipreading Accuracy |  |  |
| Recognition of asynchronous auditory-visual speech by younger and older listeners: A preliminary study |  |  |
| On the Soft Fusion of Probability Mass Functions for Multimodal Speech Processing |  |  |
| Importance of Visual Support Through Lipreading in the Identification of Words in Spanish Language |  |  |
| Lip reading without awareness |  |  |
| Visual Speech Benefit in Clear and Degraded Speech Depends on the Auditory Intelligibility of the Talker and the Number of Background Talkers |  |  |
| The Effect of Sound Localization on Auditory-Only and Audiovisual Speech Recognition in a Simulated Multitalker Environment |  |  |
| Communication with face masks during the COVID-19 pandemic for adults with hearing loss |  |  |
| How do face masks impact communication amongst deaf/HoH people? |  |  |
| Effective Cerebral Connectivity during Silent Speech Reading Revealed by Functional Magnetic Resonance Imaging |  |  |
| What accounts for individual differences in susceptibility to the McGurk effect? |  |  |
| Visual inputs decrease brain activity in frontal areas during silent lipreading |  |  |
| Sensitivity of occipito-temporal cortex, premotor and Broca’s areas to visible speech gestures in a familiar language |  |  |
| Audio-visual speech-in-noise tests for evaluating speech reception thresholds: A scoping review |  |  |
| Text Extraction and Translation Through Lip Reading using Deep Learning |  |  |
| MEG Activity in Visual and Auditory Cortices Represents Acoustic Speech-Related Information during Silent Lip Reading |  |  |
| The Contribution of Motion-Sensitive Brain Areas to Visual Speech Recognition |  |  |
| Inhibitory TMS over Visual Area V5/MT Disrupts Visual Speech Recognition |  |  |
| Implications of an Oral-Gestural Training Program in the Acquisition of Speechreading Skills |  |  |
| Lipreading in speech-language-hearing forensic analysis: perspectives and challenges |  |  |
| Understanding Pictograph with Facial Features: End-to-End Sentence-Level Lip Reading of Chinese |  |  |
| Effectiveness of remote lipreading training in adults (Skuteczność zdalnego treningu odczytywania mowy z ust u dorosłych) |  |  |
| Deep Learning-Based Audio-Visual Speech Recognition for Bosnian Digits |  |  |
| MultiAVSR: Robust Speech Recognition via Supervised Multi-Task Audio-Visual Learning |  |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading |  |  |
| The First Character-Level Visual Speech Recognition for Bangla: Task, Protocol and Results |  |  |
| Integration of Audio video Speech Recognition using LSTM and Feed Forward Convolutional Neural Network |  |  |
| Visual Speech Recognition using VGG16 Convolutional Neural Network |  |  |
| Lip reading of Sentence with combined model of long short-term memory network and temporal convolutional network |  |  |
| Lip2Text: Sentence-Level Lipreading on English Speakers Using the Deep Learning Approach |  |  |
| Lip Reading with Deep Learning: A Comprehensive Analysis of Model Architectures |  |  |
| Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion |  |  |
| Towards Adaptive and Generalisable Audio-Visual Speech Recognition |  |  |
| Stream weight optimization of speech and lip image sequence for audio-visual speech recognition |  |  |
| Cross-Lingual Compositional Learning for Code-Switched Lip Reading |  |  |
| Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition |  |  |
| MTC-AVSR: Compressed-Token-based Audio-Visual Speech Recognition and Translation with Contrastive Language Alignment |  |  |
| The Role and Significance of Lip-Reading |  |  |
| LIPCOORDNET: A Dual-Stream Deep Learning Architecture for Visual Speech Recognition Using Facial Landmarks |  |  |
| Automatic lipreading using convolutional neural networks and orthogonal moments |  |  |
| SlowFast-TCN: A Deep Learning Approach for Visual Speech Recognition |  |  |
| Assessing Visual Speech Communication Abilities: Cross-situational Consistency in Lipreadability |  |  |
| AUTOMATIC RECOGNITION OF GESTURE IDENTITY AND ONSET OF CUED-SPEECH |  |  |
| Vocabulary depth, vocabulary breadth, and speechreading as predictors of reading comprehension and inference accuracy in deaf adolescents |  |  |
| Lip Reading Using Convolutional Neural Networks |  |  |
| Visual Cortical Entrainment to Motion and Categorical Speech Features during Silent Lipreading |  |  |
| Speech rehabilitation in children with cochlear implants using a multisensory (French Cued Speech) or a hearing-focused (Auditory Verbal Therapy) approach |  |  |
| Multisensory Integration-Attention Trade-Off in Cochlear-Implanted Deaf Individuals |  |  |
| How is the McGurk effect modulated by Cued Speech in deaf and hearing adults? |  |  |
| Comparison of informational vs. energetic masking effects on speechreading performance |  |  |
| Visual speech discrimination and identification of natural and synthetic consonant stimuli |  |  |
| Speechreading in Deaf Adults with Cochlear Implants: Evidence for Perceptual Compensation |  |  |
| A Selective Deficit in Phonetic Recalibration by Text in Developmental Dyslexia |  |  |
| Face Masks Impact Auditory and Audiovisual Consonant Recognition in Children With and Without Hearing Loss |  |  |
| Isolated single sound lip-reading using a frame-based camera and event-based camera |  |  |
| Visual Speech Recognition for Kannada Language Using VGG16 Convolutional Neural Network |  |  |
| doi-10.3390-app13116521 |  |  |
| Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory |  |  |
| Visual and Acoustic Aspects of Face Masks Affect Speech Intelligibility in Listeners with Different Hearing Statuses |  |  |
| Lip-Reading: Advances and Unresolved Questions in a Key Communication Skill |  |  |
| Modality-Specific Perceptual Learning of Vocoded Auditory versus Lipread Speech: Different Effects of Prior Information |  |  |
| Visual Speech Recognition with Lightweight Psychologically Motivated Gabor Features |  |  |
| MVIB-Lip: Multi-View Information Bottleneck for Visual Speech Recognition via Time Series Modeling |  |  |
| Lip Reading by Alternating between Spatiotemporal and Spatial Convolutions |  |  |
| An Effective Conversion of Visemes to Words for High-Performance Automatic Lipreading |  |  |
| End-to-End Sentence-Level Multi-View Lipreading Architecture with Spatial Attention Module Integrated Multiple CNNs and Cascaded Local Self-Attention-CTC |  |  |
| Learning the Relative Dynamic Features for Word-Level Lipreading |  |  |
| Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition |  |  |
| Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications |  |  |
| Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild |  |  |
| Future Speech Interfaces with Sensors and Machine Intelligence |  |  |
| Improving Speech Recognition Performance in Noisy Environments by Enhancing Lip Reading Accuracy |  |  |
| Improvement of Acoustic Models Fused with Lip Visual Information for Low-Resource Speech |  |  |
| A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model |  |  |
| The self-advantage in visual speech processing enhances audiovisual speech recognition in noise |  |  |
| Audiovisual and lexical cues do not additively enhance perceptual adaptation |  |  |
| Investigating Speechreading and Deafness |  |  |
| DeepLip: A Comprehensive Review on Deep Learning Based Lip Reading for Visual Speech Recognition |  |  |
| A Novel Task-Oriented Approach Toward Automated Lip-Reading System Implementation |  |  |
| Phoneme-to-Viseme Mapping for Visual Speech Recognition |  |  |
| Audio-Visual Speech Recognition with a Hybrid SVM-HMM System |  |  |
| Multipose Audio-Visual Speech Recognition |  |  |
| Audio-Visual Speech Recognition Incorporating Facial Depth Information Captured by the Kinect |  |  |
| Automatic Visual Speech Recognition |  |  |
| Adaptive Decision Fusion for Audio-Visual Speech Recognition |  |  |
| AV@CAR: A Spanish Multichannel Multimodal Corpus for In-Vehicle Automatic Audio-Visual Speech Recognition |  |  |
| Intermodal Timing Cues for Audio-Visual Speech Recognition |  |  |
| Korean Lip-Reading: Data Construction and Sentence-Level Lip-Reading |  |  |
| Perceptual dominance during lipreading |  |  |
| Continuous lipreading based on acoustic temporal alignments |  |  |
| Robust Face Frontalization For Visual Speech Recognition |  |  |
| End-to-end Neuromorphic Lip Reading |  |  |
| Multimodal Integration in Audio-Visual Speech Recognition: How Far Are We From Human-Level Robustness? |  |  |
| Spanish Lipreading in Realistic Scenarios: the LLEER project |  |  |
| Extending LIP-RTVE: Towards A Large-Scale Audio-Visual Dataset for Continuous Spanish in the Wild |  |  |
| Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition |  |  |
| Listening With Your Eyes: Towards a Practical Visual Speech Recognition System Using Deep Boltzmann Machines |  |  |
| Using Lip Reading Recognition to Predict Daily Mandarin Conversation |  |  |
| A case of the deaf who was given the early speech therapy by hearing aid and lip reading |  |  |
| A study of the measurement method for hearing aid effect and speech reading ability in cases with hard of hearing |  |  |
| Lip reading using deep learning in Turkish language |  |  |
| A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms |  |  |
| AI for Silent Speech Recognition ( Lip Reading AI ) |  |  |
| KanAVNet: A CNN-BiLSTM-CTC-Based Audio-Visual Speech Recognition System for Kannada to Assist the Hearing Impaired |  |  |
| DeepLip: A Hybrid CNN-RNN-LSTM Framework for End-to-End Visual Speech Recognition using CTC Loss |  |  |
| Missingness-resilient Video-enhanced Multimodal Disfluency Detection |  |  |
| Another Point of View on Visual Speech Recognition |  |  |
| ioa-23430-lipread-f0 |  |  |
| LIP READING MODEL - CONVERT SILENT VIDEO TO TEXT |  |  |
| AI-BASED LIP READING RECOGNITION MODEL USING DEEP LEARNING |  |  |
| Silent2Sound: Visual-to-Sound Audio Speech Reconstruction Using Lip-Reading AI |  |  |
| Can Real-Time Lipreading Improve Speech Recognition? A Systematic Exploration Using Human-Robot Interaction Data |  |  |
| Dynamic Stream Weight Estimation in Coupled-HMM-based Audio-visual Speech Recognition using Multimodal Trajectory Models |  |  |
| Turbo Decoders for Audio-visual Continuous Speech Recognition |  |  |
| NTCD-TIMIT: A New Database and Baseline for Noise-robust Audio-visual Speech Recognition |  |  |
| Synthetic faces as a lipreading support |  |  |
| Audio visual speech recognition and segmental master slave HMM |  |  |
| The influence of the lexicon on visual spoken word recognition |  |  |
| Finding phonemes: improving machine lip-reading |  |  |
| Speaker-independent machine lip-reading with speaker-dependent viseme classifiers |  |  |
| Viseme Comparison Based on Phonetic Cues for Varying Speech Accents |  |  |
| Visual Speech for Obstructive Sleep Apnea Detection |  |  |
| Cross-modal informational masking due to mismatched audio cues in a speechreading task |  |  |
| Speechreading in context: an ERP study |  |  |
| A multiple deformable template approach for visual speech recognition |  |  |
| Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments |  |  |
| Audio-Visual Speech Recognition in MISP2021 Challenge: Dataset Release and Deep Analysis |  |  |
| 3D lip-tracking for audio-visual speech recognition in real applications |  |  |
| Visual lipreading of voicing for French stop consonants |  |  |
| Evaluation of an Automatically Obtained Shape and Appearance Model For Automatic Audio Visual Speech Recognition |  |  |
| Lip-reading based on a fully automatic statistical model |  |  |
| The LIUM-AVS database: a corpus to test lip segmentation and speechreading systems in natural conditions |  |  |
| Fused HMM-Adaptation of Multi-Stream HMMs for Audio-Visual Speech Recognition |  |  |
| Weighting and Normalisation of Synchronous HMMs for Audio-Visual Speech Recognition |  |  |
| TAS: A new test of adult speechreading — deaf people really can be better speechreaders |  |  |
| Enhancing Speech-Driven 3D Facial Animation with Audio-Visual Guidance from Lip Reading Expert |  |  |
| Audiovisual recalibration of vowel categories |  |  |
| AVATAR: Unconstrained Audiovisual Speech Recognition |  |  |
| Evaluation of a Visual-FM System to Enhance Speechreading |  |  |
| An Audio-Visual Speech Recognition Framework based on Articulatory Features |  |  |
| Towards robust lipreading |  |  |
| Dynamic Stream Weighting for Turbo-Decoding-Based Audiovisual ASR |  |  |
| Low Resource Lip Finding and Tracking Algorithm for Embedded Devices |  |  |
| Lip-Reading from Parametric Lip Contours for Audio-Visual Speech Recognition |  |  |
| Limitations of lip-reading advantage by desynchronizing visual and auditory information in speech |  |  |
| Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system |  |  |
| A hybrid ANN/HMM audio-visual speech recognition system |  |  |
| Comparing Audio- and A-Posteriori-Probability-Based Stream Confidence Measures for Audio-Visual Speech Recognition |  |  |
| DCT-based video features for audio-visual speech recognition |  |  |
| Investigating the role of the Lombard reflex in visual and audiovisual speech recognition |  |  |
| Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition |  |  |
| Avatar Therapy: an audio-visual dialogue system for treating auditory hallucinations |  |  |
| Towards a Segmental Vocoder Driven by Ultrasound and Optical Images of the Tongue and Lips |  |  |
| Regional Accent Familiarity and Speechreading Performance |  |  |
| DAVIS: Driver’s Audio-Visual Speech Recognition |  |  |
| Speaker Adaptation for Lip-reading Using Visual Identity Vectors |  |  |
| Viseme-Dependent Weight Optimization for CHMM-Based Audio-Visual Speech Recognition |  |  |
| Speech Estimation in Non-Stationary Noise Environments Using Timing Structures between Mouth Movements and Sound Signals |  |  |
| MobiLipNet: Resource-efﬁcient deep learning based lipreading |  |  |
| MobiLipNet: Resource-Efficient Deep Learning Based Lipreading |  |  |
| Resource-adaptive Deep Learning for Visual Speech Recognition |  |  |
| Effects of Natural Variability in Cross-Modal Temporal Correlations on Audiovisual Speech Recognition Benefit |  |  |
| An Efficient Lipreading Method Using the Symmetry of Lip |  |  |
| An Efﬁcient and Noise-Robust Audiovisual Encoder for Audiovisual Speech Recognition |  |  |
| An Efficient and Noise-Robust Audiovisual Encoder for Audiovisual Speech Recognition |  |  |
| Efficient Noise-Robust Hybrid Audiovisual Encoder with Joint Distillation and Pruning for Audiovisual Speech Recognition |  |  |
| Speechreading essentials: signal, paralinguistic cues, and skill |  |  |
| Lip Graph Assisted Audio-Visual Speech Recognition Using Bidirectional Synchronous Fusion |  |  |
| An Investigation of HMM Classifier Combination Strategies for Improved Audio-Visual Speech Recognition |  |  |
| A link between cepstral shrinking and the weighted product rule in audio-visual speech recognition |  |  |
| An Extended Pose-Invariant Lipreading System |  |  |
| Continuous Pose-Invariant Lipreading |  |  |
| Speechreading using shape and intensity information |  |  |
| Speaker identification by lipreading |  |  |
| Investigating the Lombard Effect Inﬂuence on End-to-End Audio-Visual Speech Recognition |  |  |
| LiRA: Learning Visual Speech Representations from Audio Through Self-Supervision |  |  |
| Unified Audio-Visual Modeling for Recognizing Which Face Spoke When and What in Multi-Talker Overlapped Speech and Video |  |  |
| Efficient Likelihood Computation in Multi-Stream HMM based Audio-Visual Speech Recognition |  |  |
| Speech recognition using motion based lipreading |  |  |
| Open-Domain Audio-Visual Speech Recognition: A Deep Learning Approach |  |  |
| Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights |  |  |
| Can Audio-Visual Speech Recognition outperform Acoustically Enhanced Speech Recognition in Automotive Environments? |  |  |
| Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition |  |  |
| Lipreading using Convolutional Neural Network |  |  |
| Stream confidence estimation for audio-visual speech recognition |  |  |
| Automatic speechreading of impaired speech |  |  |
| Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans |  |  |
| Audio-Visual Speech Recognition in Challenging Environments |  |  |
| Exploiting lower face symmetry in appearance-based automatic speechreading |  |  |
| Speech Recognition Models are Strong Lip-readers |  |  |
| LipSound: Neural Mel-spectrogram Reconstruction for Lip Reading |  |  |
| End-to-end audio-visual speech recognition for overlapping speech |  |  |
| Development of communication support system using lip reading |  |  |
| Speaker Adaptive Audio-Visual Fusion for the Open-Vocabulary Section of AVICAR |  |  |
| Mutual information based visual feature selection for lipreading |  |  |
| MobiVSR: Efficient and Light-weight Neural Network for Visual Speech Recognition on Mobile Devices |  |  |
| isca-su18b_interspeech |  |  |
| The SUSTech AILab System Description for CHiME-9 MCoRec Challenge |  |  |
| Audio-Visual Speech Recognition Using Bimodal-Trained Bottleneck Features for a Person with Severe Hearing Loss |  |  |
| A Robust Audio-visual Speech Recognition Using Audio-visual Voice Activity Detection |  |  |
| Lipreading Approach for Isolated Digits Recognition under Whisper and Neutral Speech |  |  |
| Improving computer lipreading via DNN sequence discriminative training techniques |  |  |
| Building large-vocabulary speaker-independent lipreading systems |  |  |
| INTERPRETED MULTI-STATE LIP MODELS FOR AUDIO-VISUAL SPEECH RECOGNITION |  |  |
| Improving Speaker-Independent Lipreading with Domain-Adversarial Training |  |  |
| Fusion Architectures for Word-based Audiovisual Speech Recognition |  |  |
| MAVD: The First Open Large-Scale Mandarin Audio-Visual Dataset with Depth Information |  |  |
| Lip-reading of Japanese Vowels Using Neural Networks |  |  |
| Medium vocabulary continuous audio-visual speech recognition |  |  |
| Using Aerial and Geometric Features in Automatic Lip-reading |  |  |
| An Extension 2DPCA based Visual Feature Extraction Method for Audio-Visual Speech Recognition |  |  |
| Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party |  |  |
| An Improved End-to-End Audio-Visual Speech Recognition Model |  |  |
| Audio-Visual Multi-channel Recognition of Overlapped Speech |  |  |
| Improved Automatic Lip-Reading Based on the Evaluation of Intensity Level of Speaker’s Emotion |  |  |
| LIP-RTVE: An Audiovisual Database for Continuous Spanish in the Wild |  |  |
| Multi-Speaker Audio-Visual Corpus RUSAVIC: Russian Audio-Visual Speech in Cars |  |  |
| Comparing Speaker Adaptation Methods for Visual Speech Recognition for Continuous Spanish |  |  |
| Improving the Performance of Automatic Lip-Reading Using Image Conversion Techniques |  |  |
| Developing a Kazakh Audio-Visual Multimodal Speech Recognition Model Based on Hierarchical and Cross-Modal Attention |  |  |
| Research on Robust Audio-Visual Speech Recognition Algorithms |  |  |
| A Multi-Speaker Kannada Lip-Reading Video Dataset for Word and Phrase Recognition |  |  |
| Lip Reading to Distinguish Phrases Using Squeezenet |  |  |
| Effectiveness of remote lipreading training in adults |  |  |
| Automatic Lipreading in the Dutch Language |  |  |
| A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition |  |  |
| Relationship of Speechreading Performance and Facial Hair |  |  |
| Audio-visual speech recognition (JSALT 2000 summer workshop final report) |  |  |
| Visual Speech Recognition using Histogram of Oriented Displacements |  |  |
| Mouth and facial informativeness norms for 2276 English words |  |  |
| Auditory cortex encodes lipreading information through spatially distributed activity |  |  |
| Relationships Between Hearing Status, Cognitive Abilities, and Reliance on Visual and Contextual Cues |  |  |
| Neural mechanisms of lipreading in the Polish-speaking population: effects of linguistic complexity and sex differences |  |  |
| Neural mechanisms of lipreading in the Polish-speaking population |  |  |
| Imperfect Captions Paired to Audiovisual Stimuli Improve Speech Recognition but Do Not Reduce Listening-Related Fatigue. |  |  |
| Robust Audio-Visual Speaker Localization in Noisy Aircraft Cabins for Inflight Medical Assistance. |  |  |
| Impaired audio-visual associations in dyslexia: evidence beyond linguistic processing. |  |  |
| The rhythm of sensory input shapes audio-visual temporal processing. |  |  |
| Presenting Features Audiovisually Improves Working Memory for Bindings. |  |  |
| Cents and shenshibility: The role of reward in talker-specific phonetic recalibration. |  |  |
| JMSC: Joint Spatial-Temporal Modeling with Semantic Completion for Audio-Visual Learning. |  |  |
| The right eye for fixations: Eye asymmetries modulate gaze patterns towards speakers. |  |  |
| Visual Implicit Learning and Speech Recognition in Adult Post-Lingual Cochlear Implant Users. |  |  |
| The state of modelling face processing in humans with deep learning. |  |  |
| Reading skills modulate the audiovisual congruency effect in orthographic processing in children: an ERP study. |  |  |
| Relations Between Preferential Looking to Synchronous Audiovisual Speech and Expressive Language in Infants With Autistic and Non-Autistic Siblings. |  |  |
| The effect of lip-reading on primary stream segregation |  |  |
| Superior temporal activation as a function of linguistic knowledge: Insights from deaf native signers who speechread |  |  |
| Spoken word recognition by eye |  |  |
| Experience with a talker can transfer across modalities to facilitate |  |  |
| Comparison of informational vs. energetic masking effects on speechrea |  |  |
| Lip movements entrain the observers’ low-frequency brain oscillations to facilitate speech intelligibility |  |  |
| Lipreading and Audiovisual Speech Recognition across the Adult Lifespan |  |  |
| Activation and Functional Connectivity of the Left Inferior Temporal Gyrus during Visual Speech Priming in Healthy Listeners and Listeners with Schizophrenia |  |  |
| Cross-modal Informational Masking of Lipreading by Babble |  |  |
| Speechreading Ability Is Related to Phonological Awareness and Single- |  |  |
| Lipreading Architecture Based on Multiple Convolutional Neural Networks |  |  |
| Collaborative Research on Mouth Shape and Lyrics in Singing Practice Based on Image Processing |  |  |
| Relations Between the McGurk Effect, Social and Communication Skill, and Autistic Features in Children with and without Autism |  |  |
| End-to-End Lip-Reading Open Cloud-Based Speech Recognition |  |  |
| End-to-End Sentence-Level Multi-View Lipreading Architecture with Spatial Attention |  |  |
| Entwicklung und Evaluation eines Deep-Learning-Algorithmus für die Wor |  |  |
| Lip reading role in the hearing aid fitting process |  |  |
| Isolated single sound lip-reading using a frame-based camera and event |  |  |
| Improving Speech Recognition Performance in Noisy Environments by Enha |  |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices |  |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devic |  |  |
| Some normative data on lip-reading skills |  |  |
| Early evoked brain activity underlies auditory and audiovisual speech recognition deficits in schizophrenia |  |  |
| Experience with a Talker Can Transfer Across Modalities to Facilitate Lipreading |  |  |
| Audiovisual Speech Recognition With a Cochlear Implant and Increased Perceptual and Cognitive Demands |  |  |
| The First Character-Level Visual Speech Recognition for Bangla |  |  |
| Multistream Articulatory Feature-Based Models for Visual Speech Recognition |  |  |
| Analysis of Lip Reading of Assamese Digits using Deep Learning |  |  |
| Underlying factors of speechreading ability among normal-hearing adults |  |  |
| Dictionary-Based Lip Reading Classification |  |  |
| Lip Location Normalized Training for Visual Speech Recognition |  |  |
| Lip Reading in the Wild |  |  |
| Lip-Reading via Deep Neural Networks Using Hybrid Visual Features |  |  |
| Automatic Lip-Reading of Hearing Impaired People |  |  |
| Lip Reading Using Convolutional Neural Networks with and without Data Augmentation |  |  |
| Lip Reading with Hahn Convolutional Neural Networks |  |  |
| Constructed model for micro-content recognition in lip reading based deep learning |  |  |
| Analysis of Lip Movements Based on Lip Reader's Evaluation |  |  |
| An automatic lip reading for short sentences using deep learning nets |  |  |
| Enhanced Speech Recognition via A TensorFlow-Powered Lip Reading Model for Educational Applications |  |  |
| Visual Speech Recognition with CNN and LSTM using Turkish daily words/expressions |  |  |
| Neural Network Based on Convolutional, Recurrent Layers and Attention Mechanism for Visual Speech Recognition |  |  |
| Speech Recognition and Transcription for Hearing Impairments |  |  |
| Effects of talker variability on speechreading |  |  |
| LipSyncLite: An Efficient Lip-movement-based Visual Speech Recognition |  |  |
| Development and Evaluation of a 2D Convolutional Neural Network with Temporal Shift Module for Tagalog Visual Speech Recognition |  |  |
| Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction (AV-HuBERT) |  |  |
| A Multi-Purpose Audio-Visual Corpus for Multi-Modal Persian Speech Recognition: the Arman-AV Dataset |  |  |

## visual-network-frame-training-targets

- Table: [`visual-network-frame-training-targets.csv`](visual-network-frame-training-targets.csv) (31 slot-filled, 975 pattern match, usual design in 8, 4 read in full)
- Inclusion rule: The same filtered lip-reading decoder population, classified by the frame-level training target its full text names for a neural network on visual input: phoneme labels from forced alignment, HMM-state targets, viseme class labels, or clustering pseudo-targets (k-means or other clustering of frames used as labels). Boundary: k-means used only for HMM initialisation, lip segmentation or codebooks is not a training target; a study counts under every design its text names, related-work mentions included (upper bound); versions count once; dated against 2016-03.
- Used in: [Deep Complementary Bottleneck Features for Visual Speech Recognition](../../reviews/deep-complementary-bottleneck-features-for-visual-speech-recognition/)

## whisper-to-normal-training-pairing

- Table: [`whisper-to-normal-training-pairing.csv`](whisper-to-normal-training-pairing.csv) (31 slot-filled, 60 pattern match, usual design in 39, 5 read in full)
- Inclusion rule: Include studies that convert whispered, non-audible-murmur or other unvoiced or alaryngeal speech captured acoustically or by body conduction into voiced, normal-sounding speech audio, and classify how the converter is supervised: time-aligned whisper-normal pairs (parallel, DTW), unpaired or non-parallel data, or synthetic whisper made from normal speech. Boundary: exclude whispered-speech recognition without audio output, normal-to-whisper synthesis, speaker verification, and conversion from non-acoustic signals (EMG, video, neural); count versions of one study once.
- Used in: [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../../reviews/advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/), [NAM-to-Speech Conversion with Multitask-Enhanced Autoregressive Models](../../reviews/nam-to-speech-conversion-with-multitask-enhanced-autoregressive-models/), [WESPER: Zero-shot and Realtime Whisper to Normal Voice Conversion for Whisper-based Speech Interactions](../../reviews/wesper-zero-shot-and-realtime-whisper-to-normal-voice-conversion-for-whisper-based-speech-interactions/)

## word-lipreading-mutual-information-training-objectives

- Table: [`word-lipreading-mutual-information-training-objectives.csv`](word-lipreading-mutual-information-training-objectives.csv) (31 slot-filled, 156 pattern match, usual design in 17, 4 read in full)
- Inclusion rule: Lip-reading, VSR and AVSR decoders of the shared population (610 unique, dated against 2020-03) and its LRW / LRW-1000 subset (99 unique), classified by whether the full text names mutual information, and on reading of the prior and [concurrent] hits by whether MI with the class or word labels is used in training or feature selection, MI is used otherwise (between modalities, between frames, as a feature), or MI is only mentioned. Boundary: MMI sequence-discriminative training counts as a label-MI training criterion; MI used only as an analysis measure does not; reference lists cut; versions merged; target excluded. Full-text step over the whole wiki (all signal types): an MI-objective pattern over 7,388 unique studies, every prior or date-unresolved hit read and classified.
- Used in: [Mutual Information Maximization for Effective Lip Reading](../../reviews/mutual-information-maximization-for-effective-lip-reading/)

## word-lipreading-phonetic-auxiliary-targets

- Table: [`word-lipreading-phonetic-auxiliary-targets.csv`](word-lipreading-phonetic-auxiliary-targets.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Word-level lip-reading decoders (visual-only or audio-visual) that report top-1 accuracy on English LRW or on LRW-1000, merged by real title, plus every decoder the target cites; each is classified by the supervision used in training besides the word label: phonetic units from a pronunciation dictionary (phonemes, visemes or pinyin, as main or auxiliary targets), audio-derived targets (distillation from audio or ASR models, acoustic features, audio tokens, audio memory), or word labels only. Boundary: sentence-level decoders that use LRW only for pre-training, keyword spotting, synthesis, enhancement, separation, forgery detection, other-language corpora and surveys are excluded; works with no source text are decided on the description in the citing paper.
- Used in: [LipGen: Viseme-Guided Lip Video Generation for Enhancing Visual Speech Recognition](../../reviews/lipgen-viseme-guided-lip-video-generation-for-enhancing-visual-speech-recognition/), [NestLipGNN: A Hierarchical Graph Neural Network Framework with Nested Multi-Granularity Learning for Robust Visual Speech Recognition](../../reviews/nestlipgnn-a-hierarchical-graph-neural-network-framework-with-nested-multi-granularity-learning-for/), [Synchronous Bidirectional Learning for Multilingual Lip Reading](../../reviews/synchronous-bidirectional-learning-for-multilingual-lip-reading/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Automatic Lip-Reading with Hierarchical Pyramidal Convolution and Self-Attention for Image Sequences with No Word Boundaries |  |  |
| Lip Reading in the Wild |  |  |
| Lip Reading Sentences in the Wild |  |  |
| Deep word embeddings for visual speech recognition |  |  |
| End-to-End Audiovisual Speech Recognition |  |  |
| Lip Reading Using Convolutional Auto Encoders as Feature Extractor |  |  |
| 3D Feature Pyramid Attention Module for Robust Visual Speech Recognition |  |  |
| LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild |  |  |
| Pushing the boundaries of audiovisual word recognition using Residual Networks and LSTMs |  |  |
| An Empirical Analysis of Deep Audio-Visual Models for Speech Recognition |  |  |
| Spatio-Temporal Fusion based Convolutional Sequence Learning for Lip Reading |  |  |
| Lip Reading with Hahn Convolutional Neural Networks |  |  |
| On the Importance of Video Action Recognition for Visual Lipreading |  |  |
| Learning from Videos with Deep Convolutional LSTM Networks |  |  |
| Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading |  |  |
| MobiVSR: A Visual Speech Recognition Solution for Mobile Devices |  |  |
| Multi-Grained Spatio-temporal Modeling for Lip-reading |  |  |
| Towards Pose-invariant Lip-Reading |  |  |
| Discriminative Multi-modality Speech Recognition |  |  |
| Lipreading using Temporal Convolutional Networks |  |  |
| Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition |  |  |
| Pseudo-Convolutional Policy Gradient for Sequence-to-Sequence Lip-Reading |  |  |
| Deformation Flow Based Two-Stream Network for Lip Reading |  |  |
| Mutual Information Maximization for Effective Lip Reading |  |  |
| Synchronous Bidirectional Learning for Multilingual Lip Reading |  |  |
| SpotFast Networks with Memory Augmented Lateral Transformers for Lipreading |  |  |
| Towards Practical Lipreading with Distilled and Efficient Models |  |  |
| Lip-reading with Densely Connected Temporal Convolutional Networks |  |  |
| Learn an Effective Lip Reading Model without Pains |  |  |
| Lip-reading with Hierarchical Pyramidal Convolution and Self-Attention |  |  |
| LiRA: Learning Visual Speech Representations from Audio through Self-supervision |  |  |
| Learning from the Master: Distilling Cross-modal Advanced Knowledge for Lip Reading |  |  |
| Lip Reading by Alternating between Spatiotemporal and Spatial Convolutions |  |  |
| Spatio-Temporal Attention Mechanism and Knowledge Distillation for Lip Reading |  |  |
| Speaker-adaptive Lip Reading with User-dependent Padding |  |  |
| Learning the Relative Dynamic Features for Word-Level Lipreading |  |  |
| Learning Contextually Fused Audio-visual Representations for Audio-visual Speech Recognition |  |  |
| Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading |  |  |
| Lip-Listening: Mixing Senses to Understand Lips using Cross Modality Knowledge Distillation for Word-Based Models |  |  |
| Training Strategies for Improved Lip-reading |  |  |
| Audio-Visual Efficient Conformer for Robust Speech Recognition |  |  |
| Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading |  |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices |  |  |
| Another Point of View on Visual Speech Recognition |  |  |
| Research on Robust Audio-Visual Speech Recognition Algorithms |  |  |
| Improving Speech Recognition Performance in Noisy Environments by Enhancing Lip Reading Accuracy |  |  |
| Prompt Tuning of Deep Neural Networks for Speaker-adaptive Visual Speech Recognition |  |  |
| Multi-Temporal Lip-Audio Memory for Visual Speech Recognition |  |  |
| SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization |  |  |
| Text Extraction and Translation Through Lip Reading using Deep Learning |  |  |
| Lip2Text: Sentence-Level Lipreading on English Speakers Using the Deep Learning Approach |  |  |
| SlowFast-TCN: A Deep Learning Approach for Visual Speech Recognition |  |  |
| Tailored Design of Audio-Visual Speech Recognition Models using Branchformers |  |  |
| Human-Inspired Computing for Robust and Efficient Audio-Visual Speech Recognition |  |  |
| DCIM-AVSR: Efficient Audio-Visual Speech Recognition via Dual Conformer Interaction Module |  |  |
| RAL: Redundancy-Aware Lipreading Model Based on Differential Learning with Symmetric Views |  |  |
| Uncovering the Visual Contribution in Audio-Visual Speech Recognition |  |  |
| LIPCOORDNET: A Dual-Stream Deep Learning Architecture for Visual Speech Recognition Using Facial Landmarks |  |  |
| MVIB-Lip: Multi-View Information Bottleneck for Visual Speech Recognition via Time Series Modeling |  |  |
| A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model |  |  |
| Lightweight Operations for Visual Speech Recognition |  |  |
| SwinLip: An Efficient Visual Speech Encoder for Lip Reading Using Swin Transformer |  |  |
| TD3Net: A temporal densely connected multi-dilated convolutional network for lipreading |  |  |
| Phoneme-Level Visual Speech Recognition via Point-Visual Fusion and Language Model Reconstruction |  |  |
| InfoSyncNet: Information Synchronization Temporal Convolutional Network for Visual Speech Recognition |  |  |
| Landmark Guided Visual Feature Extractor for Visual Speech Recognition with Limited Resource |  |  |
| End-to-End Audio-Visual Learning for Cochlear Implant Sound Coding Simulations in Noisy Environments |  |  |
| Designing Practical Models for Isolated Word Visual Speech Recognition |  |  |
| SyncLipMAE: Contrastive Masked Pretraining for Audio-Visual Talking-Face Representations |  |  |
| NestLipGNN: A Hierarchical Graph Neural Network Framework with Nested Multi-Granularity Learning for Robust Visual Speech Recognition |  |  |
| The First Character-Level Visual Speech Recognition for Bangla: Task, Protocol and Results |  |  |
| DeepLip: A Hybrid CNN-RNN-LSTM Framework for End-to-End Visual Speech Recognition using CTC Loss |  |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading |  |  |
| Head-Pose-Aware Visual Speech Recognition with FiLM Modulation |  |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers |  |  |
| TVTA: Trajectory-Aware Viseme-Guided Temporal Aggregation for Event-Based Lip Reading |  |  |
| Combining Residual Networks with LSTMs for Lipreading |  |  |
| Learning to lip read words by watching videos (Chung and Zisserman, CVIU 2018) |  |  |
| Visual Speech Recognition with Lightweight Psychologically Motivated Gabor Features |  |  |
| Lip Graph Assisted Audio-Visual Speech Recognition Using Bidirectional Synchronous Fusion |  |  |
| Lip reading in profile (Chung and Zisserman, BMVC 2017), cited [27] |  |  |
| How to use time information effectively? Combining with time shift module for lipreading (Hao et al., ICASSP 2021), cited [29] |  |  |
| The collaboration of 3D convolutions and CRO-TSM in lipreading (Xiang et al., ICASSP 2024), cited [31] |  |  |
